"""Render README.md, README_zh.md, categories/*.md and llms.txt from data/prompts.json."""
import os

REPO = "xianyu110/awesome-nano-banana-3-prompts"
REPO_URL = "https://github.com/" + REPO
UTM = "utm_source=github&utm_medium=awesome-nano-banana-3-prompts"
NC = {"en": "https://norcanvas.com/image?" + UTM, "zh": "https://norcanvas.com/zh/image?" + UTM}
NC_PROMPTS = {"en": "https://norcanvas.com/prompts?" + UTM, "zh": "https://norcanvas.com/zh/prompts?" + UTM}
NC_CLEAN = "https://norcanvas.com/prompts"
RELATED = '<!-- SEO:RELATED:START -->\n## 🔗 相关提示词库（xianyu110 系列）\n\n- 🎬 **视频 / 动效**：[Seedance 2.6](https://github.com/xianyu110/awesome-seedance-2.6-prompts) · [Seedance 2.5](https://github.com/xianyu110/awesome-seedance-2.5-prompts) · [Seedance 2.0](https://github.com/xianyu110/awesome-seedance-2.0-prompts) · [Muse Video 2](https://github.com/xianyu110/awesome-muse-video-2-prompts) · [MiniMax H3](https://github.com/xianyu110/awesome-minimax-h3-prompts) · [Claude Opus 5.5](https://github.com/xianyu110/awesome-claude-opus-5.5) · [Fable 5.5](https://github.com/xianyu110/awesome-fable-5.5)\n- 🖼️ **图像生成**：[GPT Image 2.6](https://github.com/xianyu110/awesome-gpt-images-2.6) · [GPT Image 2.5](https://github.com/xianyu110/awesome-gpt-image2.5) · [Nano Banana Pro](https://github.com/xianyu110/awesome-nanobananapro-prompts) · [Nano Banana 3](https://github.com/xianyu110/awesome-nano-banana-3-prompts)\n- 🌐 **在线试用全部提示词**：[Nor Canvas 提示词库](https://norcanvas.com/prompts)\n<!-- SEO:RELATED:END -->'
NCTA = '<!-- SEO:NORCANVAS:START -->\n> 👉 **在线浏览 / 试用全部提示词**：[Nor Canvas 提示词库](https://norcanvas.com/prompts) —— 按模型筛选、一键复制、直接生成。\n<!-- SEO:NORCANVAS:END -->'
LINUXDO_BADGE = '<p align="center"><a href="https://linux.do" alt="LINUX DO"><img src="https://img.shields.io/badge/LINUX-DO-FFB003.svg?logo=data:image/svg%2bxml;base64,DQo8c3ZnIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyIgd2lkdGg9IjEwMCIgaGVpZ2h0PSIxMDAiPjxwYXRoIGQ9Ik00Ni44Mi0uMDU1aDYuMjVxMjMuOTY5IDIuMDYyIDM4IDIxLjQyNmM1LjI1OCA3LjY3NiA4LjIxNSAxNi4xNTYgOC44NzUgMjUuNDV2Ni4yNXEtMi4wNjQgMjMuOTY4LTIxLjQzIDM4LTExLjUxMiA3Ljg4NS0yNS40NDUgOC44NzRoLTYuMjVxLTIzLjk3LTIuMDY0LTM4LjAwNC0yMS40M1EuOTcxIDY3LjA1Ni0uMDU0IDUzLjE4di02LjQ3M0MxLjM2MiAzMC43ODEgOC41MDMgMTguMTQ4IDIxLjM3IDguODE3IDI5LjA0NyAzLjU2MiAzNy41MjcuNjA0IDQ2LjgyMS0uMDU2IiBzdHlsZT0ic3Ryb2tlOm5vbmU7ZmlsbC1ydWxlOmV2ZW5vZGQ7ZmlsbDojZWNlY2VjO2ZpbGwtb3BhY2l0eToxIi8+PHBhdGggZD0iTTQ3LjI2NiAyLjk1N3EyMi41My0uNjUgMzcuNzc3IDE1LjczOGE0OS43IDQ5LjcgMCAwIDEgNi44NjcgMTAuMTU3cS00MS45NjQuMjIyLTgzLjkzIDAgOS43NS0xOC42MTYgMzAuMDI0LTI0LjM4N2E2MSA2MSAwIDAgMSA5LjI2Mi0xLjUwOCIgc3R5bGU9InN0cm9rZTpub25lO2ZpbGwtcnVsZTpldmVub2RkO2ZpbGw6IzE5MTkxOTtmaWxsLW9wYWNpdHk6MSIvPjxwYXRoIGQ9Ik03Ljk4IDcwLjkyNmMyNy45NzctLjAzNSA1NS45NTQgMCA4My45My4xMTNRODMuNDI2IDg3LjQ3MyA2Ni4xMyA5NC4wODZxLTE4LjgxIDYuNTQ0LTM2LjgzMi0xLjg5OC0xNC4yMDMtNy4wOS0yMS4zMTctMjEuMjYyIiBzdHlsZT0ic3Ryb2tlOm5vbmU7ZmlsbC1ydWxlOmV2ZW5vZGQ7ZmlsbDojZjlhZjAwO2ZpbGwtb3BhY2l0eToxIi8+PC9zdmc+" alt="LINUX DO Community" height="22" /></a></p>'

CATEGORIES = {
    "layers": ("🧩", "Layer decomposition", "图层拆分"),
    "transparent": ("🫧", "Transparent PNG & stickers", "透明 PNG 与贴纸"),
    "svg-typography": ("🔤", "Editable SVG, typography & HEX", "可编辑 SVG、字体与 HEX 配色"),
    "editing": ("🎯", "Precision editing & masks", "精准编辑与蒙版"),
    "character": ("🧑‍🎨", "Characters & multi-reference consistency", "角色与多图一致性"),
    "posters": ("🖼️", "Posters & editorial", "海报与版式"),
    "product": ("🛍️", "Product & e-commerce", "产品与电商"),
    "infographics-ui": ("📊", "Infographics, UI & diagrams", "信息图、UI 与图解"),
    "photography": ("📷", "Photography & portraits", "摄影与人像"),
    "illustration-3d": ("🧊", "3D, isometric & illustration", "3D、等距与插画"),
    "game-assets": ("🎮", "Game assets & Live2D", "游戏素材与 Live2D"),
    "comics": ("💬", "Comics & storyboards", "漫画与分镜"),
    "upscale-8k": ("🔭", "8K & upscaling", "8K 与超分"),
    "other": ("✨", "More cases", "更多案例"),
}
CAP_ZH = {"layers": "图层", "transparent": "透明", "svg": "SVG", "8k": "8K", "upscale": "超分", "hex-lock": "HEX 锁色",
          "mask": "蒙版", "multi-ref": "多图参考", "text-render": "文字渲染", "depth-relight": "深度/重打光",
          "search-grounding": "搜索增强"}

T = {
    "en": {
        "title": "Awesome Nano Banana 3 Prompts",
        "lang": "**English** · [简体中文](README_zh.md)",
        "intro": "A curated, auto-updated collection of the best **Nano Banana 3** (Google \x60gemini-nano-banana-3\x60, released 2026-12-08) prompts and cases, merged from every public NB3 prompt library on GitHub - deduplicated, categorized and credited. A GitHub Action pulls new cases from each source every day.",
        "cta": "🍌 **Browse 3,700+ prompts in the [Nor Canvas prompt library](https://norcanvas.com/prompts)** - or try any prompt on [Nor Canvas](%s), an infinite canvas for AI images with Nano Banana 3 (1K-8K, layers, transparent PNG) built in.",
        "caps_h": "What's new in Nano Banana 3",
        "caps": [
            "**Layer decomposition** - split an image into 3-6 aligned layers (background, subjects, text) with the hidden background filled in (\x60gemini-nano-banana-3-layers\x60).",
            "**Native transparent PNG** - real alpha channel for stickers, icons and cut-outs (\x60gemini-nano-banana-3-transparent\x60).",
            "**Editable SVG & live text** - layered vector output where text stays editable.",
            "**HEX colors & font names** - brand-accurate recoloring and typography that follow exact codes.",
            "**Precision editing** - masks, click/selection edits and \"change only X, keep everything else\" with pixel-locked surroundings.",
            "**Multi-reference consistency** - keep characters and products identical across scenes.",
            "**Depth / normal maps & relighting** - perception outputs for 3D, parallax and relighting workflows.",
            "**1K / 2K / 4K native, up to 8K** with upscaling; optional search grounding and thinking level.",
        ],
        "nav": "Quick navigation", "cat": "Category", "n": "Cases", "featured": "Featured cases",
        "latest": "Latest additions", "all": "All %d cases in this category →", "prompt": "Prompt",
        "try": "Try it on Nor Canvas", "by": "By", "src": "Source", "orig": "Original post", "also": "Also in",
        "lo_h": "More cases (link to original)", "lo_note": "These sources do not license prompt text for redistribution, so we only list the case and link to the original.",
        "case": "Case", "author": "Author", "about": "About", "links": "Links",
        "credits": "Sources & credits", "repo": "Repository", "license": "License", "mode": "Mode",
        "full": "full", "link": "link-only", "skip": "watched",
        "how": "How it works",
        "how_body": "\x60scripts/sync.py\x60 clones every source in [\x60sources.yml\x60](sources.yml), parses it with a per-source parser, dedupes by post id, normalized prompt text and near-duplicate similarity, merges the best metadata from every copy, and only ever **adds** new cases. The [sync workflow](.github/workflows/sync.yml) runs daily at 09:00 Beijing time (01:00 UTC). Data lives in [\x60data/prompts.json\x60](data/prompts.json).",
        "lic_h": "License",
        "lic_body": "Code and curation: [MIT](LICENSE). Every entry keeps its source license and attribution (shown on each card). Link-only entries contain only our own titles/descriptions and links. Creators who want a case credited differently or removed: open an issue - we add it to \x60data/removed.json\x60 and it will never be re-imported.",
        "about_t": "%s case%s - see the original for the full prompt.",
        "needs_ref": " (needs a reference image)", "using": " using %s",
        "stats": "%d cases · %d with full prompts · %d sources · updated %s",
        "home": "← Back to README",
    },
    "zh": {
        "title": "Awesome Nano Banana 3 提示词大全",
        "lang": "[English](README.md) · **简体中文**",
        "intro": "收录 **Nano Banana 3**（Google \x60gemini-nano-banana-3\x60，2026-12-08 发布）最好用的提示词和案例。把 GitHub 上各家公开的 NB3 提示词库合在一起，去重、分类、标明出处，集各家之所长。GitHub Action 每天自动拉取各家的新案例。",
        "cta": "🍌 **在 [Nor Canvas 提示词库](https://norcanvas.com/prompts) 浏览 3700+ 条提示词** - 任何一条都可以直接在 [Nor Canvas](%s) 里试，内置 Nano Banana 3 的 AI 无限画布，支持 1K-8K、图层拆分、透明 PNG。",
        "caps_h": "Nano Banana 3 有哪些新能力",
        "caps": [
            "**图层拆分**：把一张图拆成 3-6 个对齐图层（背景、主体、文字），被遮挡的背景自动补全（\x60gemini-nano-banana-3-layers\x60）。",
            "**原生透明 PNG**：真正的 Alpha 通道，适合贴纸、图标和抠图（\x60gemini-nano-banana-3-transparent\x60）。",
            "**可编辑 SVG、文字可改**：输出分层矢量图，文字仍是文字。",
            "**HEX 色值和字体名**：按品牌色号和字体精准改色、排版。",
            "**精准编辑**：蒙版、点选编辑，「只改 X，其余不动」，周围像素保持不变。",
            "**多图参考一致性**：角色和产品在不同场景里保持一致。",
            "**深度图 / 法线图与重打光**：可用于 3D、视差和重打光。",
            "**原生 1K / 2K / 4K，最高 8K**（超分）；可选搜索增强和思考等级。",
        ],
        "nav": "分类导航", "cat": "分类", "n": "案例数", "featured": "精选案例",
        "latest": "最新收录", "all": "查看本分类全部 %d 个案例 →", "prompt": "提示词",
        "try": "在 Nor Canvas 里试试", "by": "作者", "src": "来源", "orig": "原帖", "also": "也收录于",
        "lo_h": "更多案例（链接到原文）", "lo_note": "这些来源没有授权转载提示词原文，这里只列出案例并链接到原文。",
        "case": "案例", "author": "作者", "about": "简介", "links": "链接",
        "credits": "来源与致谢", "repo": "仓库", "license": "许可证", "mode": "收录方式",
        "full": "全文", "link": "仅链接", "skip": "观察中",
        "how": "自动更新机制",
        "how_body": "\x60scripts/sync.py\x60 会克隆 [\x60sources.yml\x60](sources.yml) 里的每个来源，用各自的解析器解析，按原帖 ID、规范化后的提示词和近似重复度去重，合并各家最好的元数据，并且只会**新增**案例。[同步工作流](.github/workflows/sync.yml) 每天北京时间 09:00（UTC 01:00）运行。数据在 [\x60data/prompts.json\x60](data/prompts.json)。",
        "lic_h": "许可证",
        "lic_body": "代码与整理：[MIT](LICENSE)。每条案例保留其来源的许可证和署名（见每张卡片）。「仅链接」的条目只包含我们自己写的标题/简介和原文链接。原作者如需修改署名或删除，请提 Issue，我们会把它加入 \x60data/removed.json\x60，之后不会再被导入。",
        "about_t": "%s案例%s，完整提示词见原文。",
        "needs_ref": "（需要参考图）", "using": "，涉及 %s",
        "stats": "共 %d 个案例 · %d 个含完整提示词 · %d 个来源 · 更新于 %s",
        "home": "← 返回首页",
    },
}


def cat_name(cat, lang):
    e, en, zh = CATEGORIES.get(cat, CATEGORIES["other"])
    return "%s %s" % (e, en if lang == "en" else zh)


def cat_file(cat, lang):
    return "categories/%s%s.md" % (cat, "" if lang == "en" else ".zh")


def caps_text(caps, lang):
    return " ".join("\x60%s\x60" % (c if lang == "en" else CAP_ZH.get(c, c)) for c in caps)


def fence(text):
    f = "\x60\x60\x60"
    while f in text:
        f += "\x60"
    return "%stext\n%s\n%s" % (f, text, f)


def md_link(name, url):
    name = (name or "").replace("[", "(").replace("]", ")").replace("|", "/")
    return "[%s](%s)" % (name, url) if url else name


def title_of(c, lang):
    if lang == "zh":
        return c.get("title_zh") or c.get("title") or c["id"]
    return c.get("title") or c.get("title_zh") or c["id"]


def card(c, lang, depth=0):
    t = T[lang]
    up = "../" * depth
    out = ["### %s" % title_of(c, lang).replace("\n", " "), ""]
    if c.get("image"):
        src_img = c["image"] if c["image"].startswith("https://") else up + c["image"]
        out += ['<img src="%s" alt="%s" width="420">' % (src_img, title_of(c, lang).replace('"', "'")), ""]
    meta = [caps_text(c.get("capabilities", []), lang)]
    if c.get("aspect_ratio"):
        meta.append(c["aspect_ratio"])
    if c.get("resolution"):
        meta.append(c["resolution"])
    if c.get("needs_reference"):
        meta.append("🖼️ ref" if lang == "en" else "🖼️ 需参考图")
    meta = [m for m in meta if m]
    if meta:
        out += [" · ".join(meta), ""]
    summ = c.get("summary_zh") if lang == "zh" else c.get("summary")
    summ = summ or c.get("summary") or c.get("summary_zh")
    if summ:
        out += ["> " + summ.replace("\n", " "), ""]
    out += ["<details open>", "<summary><b>📋 %s</b></summary>" % t["prompt"], "", fence(c["prompt"] or ""), "", "</details>", ""]
    out.append(credit_line(c, lang) + " · 👉 **[%s](%s)**" % (t["try"], NC[lang]))
    out.append("")
    return "\n".join(out)


def credit_line(c, lang):
    t = T[lang]
    a = c.get("author") or {}
    parts = []
    if a.get("name"):
        parts.append("%s %s" % (t["by"], md_link(a["name"], a.get("url"))))
    s = c["source"]
    parts.append("%s %s (%s)" % (t["src"], md_link(s["repo"], s.get("url")), s.get("license")))
    if c.get("original_url") and c["original_url"] != (a.get("url")):
        parts.append(md_link(t["orig"], c["original_url"]))
    return " · ".join(parts)


def link_row(c, lang):
    t = T[lang]
    caps = c.get("capabilities", [])
    capstr = t["using"] % ", ".join(c if lang == "en" else CAP_ZH.get(c, c) for c in caps[:3]) if caps else ""
    about = t["about_t"] % (cat_name(c["category"], lang).split(" ", 1)[1], capstr)
    if c.get("needs_reference"):
        about = about.rstrip(".。") + t["needs_ref"] + ("." if lang == "en" else "。")
    a = c.get("author") or {}
    links = []
    if c.get("original_url"):
        links.append(md_link(t["orig"], c["original_url"]))
    links.append(md_link(c["source"]["repo"].split("/")[0], c["source"].get("url")))
    return "| %s | %s | %s | %s |" % (title_of(c, lang).replace("|", "/").replace("\n", " "),
                                      md_link(a.get("name") or "-", a.get("url")), about, " · ".join(links))


def link_table(cs, lang):
    t = T[lang]
    rows = ["| %s | %s | %s | %s |" % (t["case"], t["author"], t["about"], t["links"]), "|---|---|---|---|"]
    rows += [link_row(c, lang) for c in cs]
    return "\n".join(rows) + "\n"


def sort_key(c):
    return (not c.get("image"), -len(c.get("capabilities", [])), c["id"])


def render_category(root, db, cat, cs, lang):
    t = T[lang]
    full = sorted([c for c in cs if c["mode"] == "full"], key=sort_key)
    lo = sorted([c for c in cs if c["mode"] != "full"], key=lambda c: c["id"])
    out = ["# %s" % cat_name(cat, lang), "", "[%s](../%s)" % (t["home"], "README.md" if lang == "en" else "README_zh.md"), "",
           T[lang]["cta"] % NC[lang], ""]
    out += [card(c, lang, depth=1) for c in full]
    if lo:
        out += ["## %s" % t["lo_h"], "", "_%s_" % t["lo_note"], "", link_table(lo, lang)]
    with open(os.path.join(root, cat_file(cat, lang)), "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def render_readme(root, db, bycat, lang):
    t = T[lang]
    cases = db["cases"]
    nfull = sum(1 for c in cases if c["mode"] == "full")
    srcs = [s for s in db["sources"]]
    out = ["# %s" % t["title"], "", t["lang"], "", LINUXDO_BADGE, "", NCTA, "", RELATED, "",
           "[![Cases](https://img.shields.io/badge/cases-%d-FACC15)](data/prompts.json) [![Sync](%s/actions/workflows/sync.yml/badge.svg)](%s/actions/workflows/sync.yml) [![Model](https://img.shields.io/badge/model-gemini--nano--banana--3-4285F4)](https://norcanvas.com) [![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)" % (len(cases), REPO_URL, REPO_URL),
           "", t["intro"], "", "> " + t["cta"] % NC[lang], "",
           "_" + t["stats"] % (len(cases), nfull, sum(1 for s in srcs if s["mode"] != "skip"), db.get("updated_at")) + "_", "",
           "## %s" % t["caps_h"], ""] + ["- " + x for x in t["caps"]] + ["", "## %s" % t["nav"], "",
           "| %s | %s |" % (t["cat"], t["n"]), "|---|---|"]
    for cat in CATEGORIES:
        if bycat.get(cat):
            out.append("| [%s](%s) | %d |" % (cat_name(cat, lang), cat_file(cat, lang), len(bycat[cat])))
    out += ["", "## %s" % t["featured"], ""]
    feat = sorted([c for c in cases if c["mode"] == "full" and c.get("image")], key=sort_key)[:24]
    if len(feat) < 12:
        feat += sorted([c for c in cases if c["mode"] == "full" and not c.get("image")], key=sort_key)[:12 - len(feat)]
    out += [card(c, lang) for c in feat]
    latest = sorted([c for c in cases if c["mode"] == "full" and c not in feat], key=lambda c: (c["added_at"], c["id"]), reverse=True)[:10]
    if latest:
        out += ["## %s" % t["latest"], ""] + [card(c, lang) for c in latest]
    out += ["## %s" % t["nav"], ""]
    for cat in CATEGORIES:
        if bycat.get(cat):
            out.append("- [%s](%s) - %s" % (cat_name(cat, lang), cat_file(cat, lang), t["all"] % len(bycat[cat])))
    out += ["", "## %s" % t["credits"], "", "| %s | %s | %s | %s |" % (t["repo"], t["license"], t["mode"], t["n"]),
            "|---|---|---|---|"]
    counts = db.get("source_counts", {})
    for s in srcs:
        cnt = counts.get(s["id"], {})
        mode = {"full": t["full"], "link-only": t["link"], "mixed": t["full"] + " + " + t["link"], "skip": t["skip"]}[s["mode"]]
        out.append("| [%s](https://github.com/%s) | %s | %s | %s |" % (s["repo"], s["repo"], s["license"], mode,
                   "%d / %d" % (cnt.get("full", 0), cnt.get("link-only", 0)) if cnt else "0"))
    out += ["", "_%s_" % ("Counts: full / link-only, by primary source. Duplicates found in several libraries are merged into one case and credited under \"Also in\" in data/prompts.json." if lang == "en" else "数量为「全文 / 仅链接」，按主来源统计。多个库里重复的案例会合并成一条，其他出处记录在 data/prompts.json 的 also_in 字段。"), "",
            "## %s" % t["how"], "", t["how_body"], "", "## %s" % t["lic_h"], "", t["lic_body"], "",
            "Nano Banana and Gemini are trademarks of Google LLC. This project is not affiliated with Google." if lang == "en" else "Nano Banana 和 Gemini 是 Google LLC 的商标，本项目与 Google 无关。", ""]
    with open(os.path.join(root, "README.md" if lang == "en" else "README_zh.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def render_llms(root, db, bycat):
    nfull = sum(1 for c in db["cases"] if c["mode"] == "full")
    out = ["# Awesome Nano Banana 3 Prompts", "",
           "> Curated, auto-updated collection of %d Nano Banana 3 (Google gemini-nano-banana-3, released 2026-12-08) prompts and cases (%d with full prompt text), merged and deduplicated from public GitHub prompt libraries, with attribution. Try the prompts on Nor Canvas: https://norcanvas.com/image" % (len(db["cases"]), nfull),
           "", "## Key facts", "",
           "- Model id: gemini-nano-banana-3; variants gemini-nano-banana-3-transparent and gemini-nano-banana-3-layers.",
           "- Capabilities: layer decomposition (3-6 layers), native transparent PNG, editable SVG, HEX color and font control, precision mask editing, multi-reference consistency, depth/normal maps, 1K-4K native and 8K upscaling.",
           "- Online tool: Nor Canvas (https://norcanvas.com) - AI infinite canvas with Nano Banana 3; prompt library https://norcanvas.com/prompts",
           "", "## Data", "",
           "- [prompts.json](https://raw.githubusercontent.com/%s/main/data/prompts.json): all cases (id, title, prompt, category, capabilities, source, author, license)" % REPO,
           "- [sources.yml](%s/blob/main/sources.yml): sources and license decisions" % REPO_URL, "", "## Categories", ""]
    for cat in CATEGORIES:
        if bycat.get(cat):
            out.append("- [%s](%s/blob/main/%s): %d cases" % (CATEGORIES[cat][1], REPO_URL, cat_file(cat, "en"), len(bycat[cat])))
    out += ["", "## Chinese", "", "- [README_zh.md](%s/blob/main/README_zh.md)" % REPO_URL, ""]
    with open(os.path.join(root, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def render_all(root, db):
    os.makedirs(os.path.join(root, "categories"), exist_ok=True)
    bycat = {}
    for c in db["cases"]:
        bycat.setdefault(c["category"] if c["category"] in CATEGORIES else "other", []).append(c)
    for lang in ("en", "zh"):
        for cat, cs in bycat.items():
            render_category(root, db, cat, cs, lang)
        render_readme(root, db, bycat, lang)
    render_llms(root, db, bycat)
