# Contributing to DiagramAtlas

Thank you for helping grow **DiagramAtlas**!

## Development Setup

No external Python packages are required — everything runs on Python 3 stdlib + Node.js (for JS syntax check):

```bash
python3 sync_to_feishu.py --validate
python3 scripts/svg_qa_check.py
python3 scripts/build_gh_pages.py
python3 -m unittest tests/test_kit_integrity.py -v
```

## SVG Compatibility Rules (Required)

1. Pure vector SVG only — **no** `<filter>`, `<clipPath>`, `<mask>`, `<pattern>`, `<foreignObject>`, `<script>`, or `<image>`.
2. **No** `opacity`, `fill-opacity`, or `stroke-opacity`.
3. Use `<polygon>` arrowheads rather than large `marker-end` triangles.
4. Escape XML characters (`&`, `<`, `>`, `"`) inside `<text>` nodes.
5. Never commit private Feishu document URLs or real secrets/emails.

## Pull Request Checklist

- [ ] Updated `catalog.json` / `boards.json` consistently (if adding/modifying a template).
- [ ] Rebuilt `docs/index.html` with `python3 scripts/build_gh_pages.py` (if editing site assets).
- [ ] `python3 -m unittest tests/test_kit_integrity.py -v` passes **9/9**.
- [ ] Zero private doc URLs or secrets introduced.
