# Contributing

- **New source**: add it to `sources.yml` (repo, license, mode, parser) and a `p_<parser>` function in `scripts/sync.py`. Read the source's LICENSE first: use `full` only when prompt text may be redistributed (MIT/CC BY/CC0/Apache without a carve-out for third-party prompts); otherwise `link-only`.
- **Run locally**: `pip install pillow && python3 scripts/sync.py` (clones sources into `.cache/sources`).
- **Takedown / correction**: open an issue with the case id or URL. We add the case id or one of its keys (`x:<post id>`, `fp:<hash>`, `src:<url>`) to `data/removed.json` and it will never be re-imported.
- README.md, README_zh.md, categories/ and llms.txt are generated - edit `scripts/render.py` instead.
