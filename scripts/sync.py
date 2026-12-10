#!/usr/bin/env python3
"""Sync Nano Banana 3 prompt cases from the sources listed in sources.yml.

- Clones every source (git clone --depth 1) into .cache/sources
- Parses each with a per-source parser; a failing parser is logged and skipped
- Dedupes by X post id, normalized prompt text and near-duplicate similarity
- Adds NEW cases only, merges metadata into existing cases, never wipes data
- Honors data/removed.json (takedown list)
- Regenerates README.md, README_zh.md, categories/*.md and llms.txt

Usage: python3 scripts/sync.py [--no-fetch] [--src DIR]
"""
import datetime, glob, hashlib, json, os, re, subprocess, sys, traceback

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import render  # noqa: E402

DATA = os.path.join(ROOT, "data", "prompts.json")
REMOVED = os.path.join(ROOT, "data", "removed.json")
IMG_DIR = os.path.join(ROOT, "images")
TODAY = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y-%m-%d")
LOG = []


def log(msg):
    LOG.append(msg)
    print(msg, flush=True)


# ---------------------------------------------------------------- sources.yml
def load_sources(path):
    """Tiny YAML subset reader: a list of flat maps ("- key: value" / "  key: value")."""
    out, cur = [], None
    for raw in open(path, encoding="utf-8"):
        line = raw.rstrip("\n")
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^(-\s+|\s+)([A-Za-z_]+):\s*(.*)$", line)
        if not m:
            continue
        if m.group(1).startswith("-"):
            cur = {}
            out.append(cur)
        if cur is not None:
            cur[m.group(2)] = m.group(3).strip().strip('"')
    return out


# ---------------------------------------------------------------- helpers
def norm(text):
    t = (text or "").lower()
    t = re.sub(r"\{argument name=\"[^\"]*\" default=\"([^\"]*)\"\}", r"\1", t)
    t = re.sub(r"[^0-9a-z\u4e00-\u9fff]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def fp(text):
    n = norm(text)
    return hashlib.sha1(n.encode()).hexdigest()[:16] if len(n) >= 20 else None


def shingles(text, k=4):
    words = norm(text).split()
    if len(words) < k:
        return set(words)
    return {" ".join(words[i:i + k]) for i in range(len(words) - k + 1)}


def jaccard(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


STATUS_RE = re.compile(r"(?:x|twitter)\.com/[^/\s]+/status(?:es)?/(\d+)")


def status_id(url):
    m = STATUS_RE.search(url or "")
    return m.group(1) if m else None


def x_author(url):
    m = re.search(r"(?:x|twitter)\.com/([A-Za-z0-9_]+)", url or "")
    if m and m.group(1).lower() not in ("i", "home", "search"):
        return m.group(1)
    return None


def code_block(md):
    m = re.search(r"\x60\x60\x60[^\n]*\n(.*?)\n\x60\x60\x60", md, re.S)
    return m.group(1).strip() if m else None


def gh_blob(src, path):
    return "https://github.com/%s/blob/%s/%s" % (src["repo"], src.get("_branch", "main"), path)


def first(*vals):
    for v in vals:
        if v:
            return v
    return None


def item(src, **kw):
    it = {
        "source": src["id"], "title": None, "title_zh": None, "summary": None, "summary_zh": None,
        "prompt": None, "category_hint": "", "tags": [], "aspect_ratio": None, "resolution": None,
        "author": None, "author_url": None, "source_url": None, "original_url": None,
        "published_at": None, "image_file": None, "image_url": None, "full": src["mode"] == "full",
        "needs_reference": None,
    }
    it.update({k: v for k, v in kw.items() if v is not None})
    if isinstance(it["tags"], str):
        it["tags"] = [it["tags"]]
    return it


def _existing(path):
    """Path if it points at a real file, else None (parsers pass repo-relative guesses)."""
    return path if path and os.path.isfile(path) else None


def raw_url(src, rel):
    """Absolute raw.githubusercontent.com URL for a repo-relative path (images that are linked, not copied)."""
    return "https://raw.githubusercontent.com/%s/%s/%s" % (src["repo"], src.get("_branch", "main"), rel.lstrip("/"))


def abs_image(src, value, base=""):
    """Preview values are either absolute https URLs or repo-relative paths (e.g. assets/previews/c013.gif)."""
    if not value or not isinstance(value, str):
        return None
    if value.startswith("https://"):
        return value
    if value.startswith("http://"):
        return "https://" + value[len("http://"):]
    return raw_url(src, (base + "/" if base else "") + value)


def jload(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def list_in(d, *keys):
    if isinstance(d, list):
        return d
    for k in keys:
        if isinstance(d.get(k), list):
            return d[k]
    for v in d.values():
        if isinstance(v, list) and v and isinstance(v[0], dict):
            return v
    return []


# ---------------------------------------------------------------- parsers
def p_magiccodelab(src, d):
    data = jload(os.path.join(d, "data/prompts.json"))
    for p in list_in(data, "prompts"):
        show = p.get("showcase") or {}
        au = p.get("author") or {}
        yield item(src, title=p.get("title"), title_zh=p.get("title_zh"), summary=p.get("summary"),
                   summary_zh=p.get("summary_zh"), prompt=p.get("prompt"),
                   category_hint=p.get("category", ""), tags=(p.get("capabilities") or []) + (p.get("tags") or []),
                   aspect_ratio=p.get("aspect_ratio"), author=au.get("name") if isinstance(au, dict) else au,
                   author_url=au.get("url") if isinstance(au, dict) else None,
                   source_url=gh_blob(src, "prompts/%s-%s.json" % (p.get("id"), p.get("slug"))),
                   image_file=os.path.join(d, show["path"]) if show.get("path") else None,
                   published_at=p.get("verified_at"), needs_reference=p.get("need_reference_images"))


def p_liamghenry(src, d):
    data = jload(os.path.join(d, "data/prompts.json"))
    for p in list_in(data, "prompts"):
        if not isinstance(p, dict) or not p.get("prompt"):
            continue
        img = p.get("preview_image")
        yield item(src, title=p.get("title_en"), title_zh=p.get("title_zh"), summary=p.get("summary_en"),
                   summary_zh=p.get("summary_zh"), prompt=p.get("prompt"), category_hint=p.get("category", ""),
                   tags=p.get("tags") or [], aspect_ratio=p.get("aspect_ratio"), resolution=p.get("resolution"),
                   author=p.get("author"), source_url=gh_blob(src, "data/prompts/%s.json" % p.get("category")) + "#" + str(p.get("id")),
                   image_file=os.path.join(d, img) if img else None)


def p_xianzhi2023(src, d):
    for p in jload(os.path.join(d, "prompts-full.json")):
        yield item(src, title=p.get("title"), prompt=p.get("prompt"), author="xianzhi2023",
                   source_url=gh_blob(src, "prompts-full.json") + "#" + str(p.get("id")), image_url=p.get("image"))


def p_nexu(src, d):
    for p in jload(os.path.join(d, "data/prompts.json")):
        en, zh, au = p.get("en") or {}, p.get("zh") or {}, p.get("author") or {}
        yield item(src, title=en.get("title"), title_zh=zh.get("title"), summary=en.get("summary"),
                   summary_zh=zh.get("summary"), prompt=re.sub(r"\{argument name=\"[^\"]*\" default=\"([^\"]*)\"\}", r"\1", en.get("prompt") or ""),
                   category_hint=" ".join([p.get("capability", "")] + (p.get("scenes") or [])),
                   tags=[p.get("capability", "")] + (p.get("tags") or []), aspect_ratio=p.get("aspectRatio"),
                   resolution=p.get("resolution"), author=au.get("name"), author_url=au.get("url"),
                   original_url=au.get("url") if status_id(au.get("url")) else None,
                   source_url="https://github.com/%s#%s" % (src["repo"], p.get("slug", "")),
                   image_file=_existing(os.path.join(d, "public", (p.get("image") or "").lstrip("/"))),
                   published_at=p.get("createdAt"), needs_reference=p.get("requiresReferenceImage"))


def p_evolink(src, d):
    base = os.path.join(d, "nano-banana-3")
    layout = jload(os.path.join(base, "data/content-layout.json"))
    for c in layout.get("cases", []):
        path = os.path.join(base, "usecases", c["slug"] + ".md")
        if not os.path.exists(path):
            continue
        md = open(path, encoding="utf-8").read()
        m = re.search(r"## (?:Original prompt|Prompt)\s*\n+(.*)", md, re.S)
        prompt = code_block(m.group(1)) if m else None
        if not prompt or len(prompt) < 25:
            continue
        t = re.search(r"### Case \d+: \[(.*?)\]\(", md)
        yield item(src, title=t.group(1) if t else c["slug"].replace("-", " "), prompt=prompt,
                   category_hint=c.get("category", ""), author="@" + c["handle"] if c.get("handle") else None,
                   author_url=c.get("author"), original_url=c.get("source"),
                   source_url=gh_blob(src, "nano-banana-3/usecases/%s.md" % c["slug"]), published_at=c.get("date"),
                   image_url=abs_image(src, c.get("preview"), "nano-banana-3"))


def p_raphael(src, d):
    for p in list_in(jload(os.path.join(d, "content/templates.json")), "templates", "items"):
        t = p.get("title") or {}
        yield item(src, full=True, title=t.get("en"), title_zh=t.get("zh-CN"), prompt=p.get("prompt"),
                   category_hint=p.get("category", ""), tags=p.get("tags") or [], author="RaphaelAI-OpenLab",
                   source_url="https://github.com/%s#%s" % (src["repo"], p.get("id")))
    for p in list_in(jload(os.path.join(d, "content/cms-materials.json")), "items"):
        title = p.get("title")
        yield item(src, full=False, title=title if not re.search(r"[\u4e00-\u9fff]", title or "") else None,
                   title_zh=title if re.search(r"[\u4e00-\u9fff]", title or "") else None,
                   prompt=p.get("prompt"), category_hint=p.get("category", ""), tags=p.get("tags") or [],
                   author=p.get("author"), author_url=p.get("author_url"),
                   original_url=p.get("source_url") or p.get("post_url"),
                   source_url=gh_blob(src, "cases/%s/README.md" % p.get("id")))


def p_plykit(src, d):
    for p in list_in(jload(os.path.join(d, "data/prompts.json")), "prompts", "items"):
        own = p.get("origin") == "plykit-lab"
        yield item(src, full=own, title=p.get("title_en"), title_zh=p.get("title_zh"), prompt=p.get("prompt"),
                   category_hint=p.get("category", "") + " " + (p.get("mode") or ""), tags=p.get("tags") or [],
                   aspect_ratio=p.get("aspect") if p.get("aspect") not in (None, "auto") else None,
                   resolution=p.get("resolution"), author=p.get("author") or ("Plykit" if own else None),
                   original_url=None if own else p.get("source_url"),
                   source_url="https://github.com/%s#%s" % (src["repo"], p.get("id", "")),
                   published_at=p.get("published_at"))


def p_borealbit(src, d):
    data = jload(os.path.join(d, "data/official-google.json"))
    for p in data.get("entries", []):
        url = p.get("source_url") or ""
        host = url.split("/")[2] if "://" in url else ""
        google_open = host == "ai.google.dev" or url.startswith("https://github.com/google-gemini/")
        lic = "CC-BY-4.0" if host == "ai.google.dev" else ("Apache-2.0" if google_open else None)
        yield item(src, full=google_open, license_override=lic, title=p.get("title"), prompt=p.get("prompt"),
                   category_hint=p.get("feature") or "", tags=[p.get("feature") or ""],
                   author="Google (%s)" % (p.get("source_name") or "official"), author_url=url, original_url=url,
                   source_url="https://github.com/%s#%s" % (src["repo"], (p.get("id") or "").lower()),
                   image_file=next((_existing(os.path.join(d, o)) for o in (p.get("output_images") or [])
                                    if _existing(os.path.join(d, o))), None),
                   needs_reference=bool(p.get("input_images")))


def p_ailingqu(src, d):
    for p in list_in(jload(os.path.join(d, "data/prompts.json")), "items"):
        s = p.get("source") or {}
        au = s.get("author") or {}
        yield item(src, title=p.get("title"), title_zh=p.get("title_zh"), prompt=p.get("prompt"),
                   category_hint=p.get("category", ""), tags=p.get("tags") or [],
                   author="@" + au["handle"] if au.get("handle") else au.get("name"), author_url=au.get("profile_url"),
                   original_url=s.get("url"), source_url="https://github.com/%s#%s" % (src["repo"], p.get("id", "")),
                   published_at=p.get("posted"), needs_reference=p.get("needs_input"))


def p_gptproto(src, d):
    md = open(os.path.join(d, "README.md"), encoding="utf-8").read()
    cat = ""
    parts = re.split(r"\n(?=#{3,4} )", md)
    n = 0
    for part in parts:
        h = re.match(r"(#{3,4}) (.*)", part)
        if not h:
            continue
        if h.group(1) == "###":
            cat = h.group(2)
            continue
        m = re.match(r"(\d+)\.\s+(.*)", h.group(2))
        if not m:
            continue
        prompt = code_block(part)
        if not prompt:
            continue
        n += 1
        srcm = re.search(r"Source:\s*\[([^\]]*)\]\(([^)]+)\)", part)
        aum = re.search(r"Author:\s*\[([^\]]*)\]\(([^)]+)\)", part)
        yield item(src, title=m.group(2).strip(), prompt=prompt, category_hint=cat + " " + part[:400],
                   author=aum.group(1) if aum else None, author_url=aum.group(2) if aum else None,
                   original_url=srcm.group(2) if srcm else None,
                   source_url="https://github.com/%s#case-%s" % (src["repo"], m.group(1)),
                   needs_reference="Needs image input" in part)


def p_beatapi(src, d):
    for p in jload(os.path.join(d, "data/cases.json")):
        yield item(src, title=p.get("title"), title_zh=p.get("titleZh"), prompt=p.get("prompt"),
                   category_hint=(p.get("categoryId") or "") + " " + (p.get("category") or ""), tags=p.get("tags") or [],
                   author=p.get("author"), original_url=p.get("sourceUrl"),
                   source_url=gh_blob(src, "prompts/%s.md" % p.get("slug")) if p.get("slug") else None,
                   published_at=p.get("publishedAt") or None)


def p_freebeatfit(src, d):
    for p in jload(os.path.join(d, "data/prompts.json")):
        if not re.search(r"nano[\s-]*banana[\s-]*3\b|\bnb3\b", str(p.get("model", "")), re.I):
            continue
        yield item(src, title=p.get("title"), prompt=p.get("prompt"), category_hint=p.get("category", ""),
                   aspect_ratio=p.get("aspect_ratio"), author="@" + p["creator"] if p.get("creator") else None,
                   original_url=p.get("post_url"), source_url="https://github.com/%s#%s" % (src["repo"], p.get("id")))


def p_evalcases(src, d):
    for path in sorted(glob.glob(os.path.join(d, "cases", "*.md"))):
        md = open(path, encoding="utf-8").read()
        t = re.search(r"^# (.+)$", md, re.M)
        m = re.search(r"## Prompt\s*\n+(.*)", md, re.S)
        prompt = code_block(m.group(1)) if m else None
        au = re.search(r"\| Author \| \[([^\]]+)\]\(([^)]+)\)", md)
        cat = re.search(r"\| Category \| \[([^\]]+)\]", md)
        orig = re.search(r"\[Original post\]\(([^)]+)\)", md)
        yield item(src, title=t.group(1).strip() if t else None, prompt=prompt,
                   category_hint=cat.group(1) if cat else "", author=au.group(1) if au else None,
                   author_url=au.group(2) if au else None, original_url=orig.group(1) if orig else None,
                   source_url=gh_blob(src, "cases/" + os.path.basename(path)))


def _numbered_sections(src, d, sub=None):
    md = open(os.path.join(d, "README.md"), encoding="utf-8").read()
    for part in re.split(r"\n(?=## )", md):
        h = re.match(r"## (\d+)\.\s+(.+)", part)
        if not h:
            continue
        body = part
        if sub:
            m = re.search(sub + r"\s*\n(.*)", part, re.S)
            body = m.group(1) if m else part
        prompt = code_block(body)
        if not prompt:
            continue
        title = h.group(2).strip()
        anchor = re.sub(r"[^a-z0-9 -]", "", (h.group(1) + ". " + title).lower()).replace(" ", "-")
        yield item(src, title=title, prompt=prompt, category_hint=title,
                   author=src["repo"].split("/")[0], source_url="https://github.com/%s#%s" % (src["repo"], anchor))


def p_kibovrwa(src, d):
    yield from _numbered_sections(src, d)


def p_neshath(src, d):
    yield from _numbered_sections(src, d, sub=r"### Main prompt")


def p_songtianlun(src, d):
    data = jload(os.path.join(d, "docs/data/cases.json"))
    for p in data.get("cases", []):
        if not re.search(r"nano-banana-3\b", str(p.get("model", ""))):
            continue
        t = p.get("title") or {}
        desc = p.get("description") or {}
        s = p.get("source") or {}
        yield item(src, title=t.get("en"), title_zh=t.get("zh"), summary=desc.get("en"), summary_zh=desc.get("zh"),
                   prompt=p.get("prompt"), category_hint=p.get("category", ""), tags=p.get("tags") or [],
                   original_url=s.get("url") if isinstance(s, dict) else None,
                   author=s.get("author") if isinstance(s, dict) else None,
                   source_url="https://github.com/%s#%s" % (src["repo"], p.get("id")))


PARSERS = {k[2:]: v for k, v in globals().items() if k.startswith("p_")}

# ---------------------------------------------------------------- taxonomy
CATEGORIES = render.CATEGORIES
CAT_RULES = [
    ("layers", r"layer|decompos|depth[- ]?layer|parallax"),
    ("transparent", r"transparen|alpha|rgba|cutout|cut-out|sticker|die-cut|透明"),
    ("svg-typography", r"\bsvg\b|typograph|font|lettering|text[- ]render|logo|hex"),
    ("editing", r"\bedit|mask|inpaint|recolou?r|swap|restor|relight|local[- ]selection|keep[- ]clause|object[- ]isolation|retouch"),
    ("character", r"character|consisten|multi[- ]ref|identity|mascot"),
    ("game-assets", r"\bgame|sprite|pixel art|live2d|tileset|rig\b"),
    ("comics", r"comic|manga|storyboard"),
    ("infographics-ui", r"infographic|diagram|\bui\b|dashboard|chart|\bmap\b|knowledge|perception|web\b|landing"),
    ("posters", r"poster|magazine|editorial|cover|\bad\b|advert|billboard|flyer"),
    ("product", r"product|e-?commerce|packag|brand|commercial|perfume|sneaker"),
    ("upscale-8k", r"\b8k\b|upscal|super[- ]resolution|upsampl"),
    ("illustration-3d", r"\b3d\b|isometric|diorama|illustrat|clay|render|anime|panorama"),
    ("photography", r"photo|portrait|realis|cinematic|street|landscape|fashion"),
]
CAP_RULES = {
    "layers": r"layer",
    "transparent": r"transparen|alpha|rgba|cutout|die-cut",
    "svg": r"\bsvg\b|vector",
    "8k": r"\b8k\b",
    "upscale": r"upscal|super[- ]resolution|upsampl",
    "hex-lock": r"#[0-9a-f]{6}\b|\bhex\b",
    "mask": r"\bmask",
    "multi-ref": r"multi[- ]ref|reference images|multiple (input|reference)|consisten",
    "text-render": r"typograph|lettering|text reads|reads \"|headline|caption",
    "depth-relight": r"depth map|normal map|relight",
    "search-grounding": r"grounding|google search",
}


def classify(it):
    hint = (it["category_hint"] + " " + " ".join(it["tags"])).lower()
    title = ((it["title"] or "") + " " + (it["title_zh"] or "")).lower()
    for text in (hint, title, (it["prompt"] or "")[:300].lower()):
        for cat, rx in CAT_RULES:
            if re.search(rx, text):
                return cat
    return "other"


def capabilities(it):
    text = " ".join([it["category_hint"], " ".join(it["tags"]), it["title"] or "", it["prompt"] or ""]).lower()
    return sorted(c for c, rx in CAP_RULES.items() if re.search(rx, text))


# ---------------------------------------------------------------- images
def save_image(path, cid):
    try:
        from PIL import Image
    except ImportError:
        log("  ! Pillow missing; skipping image")
        return None
    out = os.path.join(IMG_DIR, cid + ".webp")
    rel = "images/%s.webp" % cid
    if os.path.exists(out):
        return rel
    try:
        im = Image.open(path)
        im.thumbnail((1024, 1024))
        if im.mode not in ("RGB", "RGBA"):
            im = im.convert("RGBA" if "A" in im.getbands() else "RGB")
        os.makedirs(IMG_DIR, exist_ok=True)
        im.save(out, "WEBP", quality=80, method=6)
        return rel
    except Exception as e:  # noqa: BLE001
        log("  ! image failed %s: %s" % (path, e))
        return None


# ---------------------------------------------------------------- main
def fetch(sources, src_dir, do_fetch):
    os.makedirs(src_dir, exist_ok=True)
    for s in sources:
        d = os.path.join(src_dir, s["repo"].replace("/", "__"))
        s["_dir"] = d
        if s["mode"] == "skip":
            continue
        if do_fetch:
            try:
                if os.path.isdir(os.path.join(d, ".git")):
                    subprocess.run(["git", "-C", d, "fetch", "-q", "--depth", "1", "origin"], check=True, timeout=600)
                    subprocess.run(["git", "-C", d, "reset", "-q", "--hard", "FETCH_HEAD"], check=True)
                else:
                    subprocess.run(["git", "clone", "-q", "--depth", "1", "https://github.com/%s.git" % s["repo"], d],
                                   check=True, timeout=600)
            except Exception as e:  # noqa: BLE001
                log("! fetch failed for %s: %s" % (s["repo"], e))
        try:
            s["_branch"] = subprocess.run(["git", "-C", d, "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True,
                                          text=True).stdout.strip() or "main"
        except Exception:  # noqa: BLE001
            s["_branch"] = "main"


def main():
    args = sys.argv[1:]
    src_dir = args[args.index("--src") + 1] if "--src" in args else os.path.join(ROOT, ".cache", "sources")
    sources = load_sources(os.path.join(ROOT, "sources.yml"))
    fetch(sources, src_dir, "--no-fetch" not in args)

    removed = set(jload(REMOVED)) if os.path.exists(REMOVED) else set()
    db = jload(DATA) if os.path.exists(DATA) else {"cases": []}
    cases = db.get("cases", [])

    items, report = [], {}
    for s in sources:
        if s["mode"] == "skip" or s.get("parser") in (None, "", "none"):
            report[s["id"]] = {"status": "skipped"}
            continue
        fn = PARSERS.get(s["parser"])
        if not fn or not os.path.isdir(s.get("_dir", "")):
            report[s["id"]] = {"status": "error", "error": "parser or checkout missing"}
            log("! %s: parser or checkout missing" % s["id"])
            continue
        try:
            got = [it for it in fn(s, s["_dir"]) if it.get("title") or it.get("title_zh") or it.get("prompt")]
            for it in got:
                it["license"] = it.pop("license_override", None) or s["license"]
                if s["mode"] == "link-only":
                    it["full"] = False
            items.extend(got)
            report[s["id"]] = {"status": "ok", "parsed": len(got)}
            log("%s: parsed %d" % (s["id"], len(got)))
        except Exception as e:  # noqa: BLE001
            report[s["id"]] = {"status": "error", "error": "%s: %s" % (type(e).__name__, e)}
            log("! %s parser failed: %s" % (s["id"], e))
            traceback.print_exc()

    # keys per item
    for it in items:
        it["_fp"] = fp(it["prompt"])
        it["_sh"] = shingles(it["prompt"]) if it["prompt"] else set()
        it["_sid"] = status_id(it["original_url"])

    # union-find clustering
    parent = list(range(len(items)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)

    by_fp, by_sid = {}, {}
    for i, it in enumerate(items):
        if it["_fp"]:
            if it["_fp"] in by_fp:
                union(i, by_fp[it["_fp"]])
            by_fp.setdefault(it["_fp"], i)
        if it["_sid"]:
            by_sid.setdefault(it["_sid"], []).append(i)
    for idx in by_sid.values():
        for a in idx:
            for b in idx:
                if a < b and (not items[a]["_sh"] or not items[b]["_sh"] or jaccard(items[a]["_sh"], items[b]["_sh"]) >= 0.3):
                    union(a, b)
    order = sorted((i for i in range(len(items)) if len(items[i]["_sh"]) >= 8), key=lambda i: len(items[i]["_sh"]))
    for x, a in enumerate(order):
        la = len(items[a]["_sh"])
        for b in order[x + 1:]:
            if len(items[b]["_sh"]) * 0.75 > la:
                break
            if items[a]["source"] == items[b]["source"]:
                continue
            if jaccard(items[a]["_sh"], items[b]["_sh"]) >= 0.8:
                union(a, b)
    clusters = {}
    for i in range(len(items)):
        clusters.setdefault(find(i), []).append(items[i])

    # index existing cases by key
    key_to_case = {}
    for c in cases:
        for k in c.get("keys", []):
            key_to_case.setdefault(k, c)
    added = 0
    src_meta = {s["id"]: s for s in sources}
    for members in clusters.values():
        keys = sorted({("fp:" + m["_fp"]) for m in members if m["_fp"]} | {("x:" + m["_sid"]) for m in members if m["_sid"]}
                      | {("src:" + m["source_url"]) for m in members if m["source_url"]})
        if any(k in removed for k in keys):
            continue
        existing = next((key_to_case[k] for k in keys if k in key_to_case), None)
        # best primary: full with image > full > anything with most metadata
        members.sort(key=lambda m: (not m["full"], not (m["image_file"] or m["image_url"]), -(len(m["prompt"] or "")), m["source"]))
        p = members[0]
        if existing is None:
            cid = hashlib.sha1(keys[0].encode()).hexdigest()[:10] if keys else hashlib.sha1(
                (p["title"] or p["title_zh"] or "").encode()).hexdigest()[:10]
            if cid in removed:
                continue
            existing = {"id": cid, "added_at": TODAY, "keys": []}
            cases.append(existing)
            added += 1
        c = existing
        c["keys"] = sorted(set(c.get("keys", [])) | set(keys))
        for k in c["keys"]:
            key_to_case.setdefault(k, c)
        was_full = c.get("mode") == "full"
        if p["full"] and not was_full or not c.get("source"):
            c["mode"] = "full" if p["full"] else "link-only"
            c["prompt"] = p["prompt"] if p["full"] else None
            c["source"] = {"id": p["source"], "repo": src_meta[p["source"]]["repo"], "url": p["source_url"],
                           "license": p["license"]}
            c["author"] = {"name": p["author"], "url": p["author_url"]}
        c["title"] = c.get("title") or first(*[m["title"] for m in members]) or first(*[m["title_zh"] for m in members])
        c["title_zh"] = c.get("title_zh") or first(*[m["title_zh"] for m in members])
        if c["mode"] == "full":
            c["summary"] = c.get("summary") or first(*[m["summary"] for m in members if m["full"]])
            c["summary_zh"] = c.get("summary_zh") or first(*[m["summary_zh"] for m in members if m["full"]])
        if not c.get("author") or not c["author"].get("name"):
            nm = first(*[m["author"] for m in members])
            c["author"] = {"name": nm, "url": first(*[m["author_url"] for m in members])}
        c["original_url"] = c.get("original_url") or first(*[m["original_url"] for m in members])
        if c["author"].get("name") is None and x_author(c["original_url"]):
            c["author"] = {"name": "@" + x_author(c["original_url"]), "url": "https://x.com/" + x_author(c["original_url"])}
        c["category"] = c.get("category") or classify(p)
        caps = set(c.get("capabilities", []))
        for m in members:
            caps |= set(capabilities(m))
        c["capabilities"] = sorted(caps)
        c["aspect_ratio"] = c.get("aspect_ratio") or first(*[m["aspect_ratio"] for m in members])
        c["resolution"] = c.get("resolution") or first(*[m["resolution"] for m in members])
        c["needs_reference"] = c.get("needs_reference") if c.get("needs_reference") is not None else first(
            *[m["needs_reference"] for m in members if m["needs_reference"] is not None])
        c["published_at"] = c.get("published_at") or first(*[m["published_at"] for m in members])
        if c["mode"] == "full" and not c.get("image"):
            img = next((m["image_file"] for m in members if m["full"] and m["image_file"] and os.path.exists(m["image_file"])), None)
            if img:
                c["image"] = save_image(img, c["id"])
            if not c.get("image"):
                # Linked (not copied) preview: the source note says the image is hosted outside the repo.
                c["image"] = next((m["image_url"] for m in members if m["full"] and m["image_url"]), None)
        also = {(a["source"], a["url"]) for a in c.get("also_in", [])}
        for m in members:
            if m["source"] != c["source"]["id"] and m["source_url"]:
                also.add((m["source"], m["source_url"]))
        c["also_in"] = [{"source": s, "url": u} for s, u in sorted(also)]

    cases = [c for c in cases if c["id"] not in removed and not any(k in removed for k in c.get("keys", []))]
    for c in cases:
        c.setdefault("image", None)
    cases.sort(key=lambda c: (c["added_at"], c["id"]))
    counts = {}
    for c in cases:
        sid = c["source"]["id"]
        counts.setdefault(sid, {"full": 0, "link-only": 0})
        counts[sid][c["mode"]] += 1
    db = {
        "name": "awesome-nano-banana-3-prompts",
        "model": "gemini-nano-banana-3",
        "updated_at": TODAY if added or not db.get("updated_at") else db["updated_at"],
        "count": len(cases),
        "sources": [{k: v for k, v in s.items() if not k.startswith("_")} for s in sources],
        "source_counts": counts,
        "cases": cases,
    }
    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with open(DATA, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=1)
        f.write("\n")
    with open(os.path.join(ROOT, "data", "sync-report.json"), "w", encoding="utf-8") as f:
        json.dump({"added": added, "total": len(cases), "sources": report}, f, ensure_ascii=False, indent=1)
        f.write("\n")
    render.render_all(ROOT, db)
    with open(os.path.join(ROOT, ".sync-summary"), "w") as f:
        f.write("sync: +%d new cases (total %d)" % (added, len(cases)))
    log("added %d, total %d" % (added, len(cases)))


if __name__ == "__main__":
    main()
