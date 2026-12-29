#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Safe, deterministic de-AI visual polish pass across curated S+A SVGs.

Converts heavy #0F172A top dashboard banners on light-canvas diagrams into
clean typographic editorial headers (#FFFFFF + 1px #E2E8F0 bottom hairline),
flips banner text and right-side capsule badges to high-contrast light colors,
and softens thick 4-7px left-stripe rects to subtle 3px hairlines.

Skips dark-cockpit, academic-paper, editorial-journal, sketch-handdrawn,
and Big-Tech lab reference paradigms (#230-#234).
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_STYLES = {"dark-cockpit", "academic-paper", "editorial-journal", "sketch-handdrawn"}
SKIP_IDS = {1, 230, 231, 232, 233, 234}

ATTR_RE = re.compile(r'([a-zA-Z_:][a-zA-Z0-9_.:-]*)\s*=\s*"([^"]*)"')
RECT_RE = re.compile(r'<rect\b([^>]*?)(/?)>')
TEXT_RE = re.compile(r'<text\b([^>]*)>')

DARK_BANNER_FILLS = {"#0F172A", "#111827", "#020617", "#1E293B"}


def attrs_dict(attr_str):
    return {k: v for k, v in ATTR_RE.findall(attr_str)}


def fnum(val, default=0.0):
    try:
        return float(re.sub(r'[^0-9.\-]', '', str(val)))
    except ValueError:
        return default


def set_attr(tag_attrs, key, new_val):
    pat = re.compile(rf'(\b{re.escape(key)}\s*=\s*")[^"]*(")')
    if pat.search(tag_attrs):
        return pat.sub(rf'\g<1>{new_val}\g<2>', tag_attrs, count=1)
    return f'{tag_attrs} {key}="{new_val}"'


def humanize_svg(txt):
    # Find the main top dark banner (y <= 45, width >= 800, 50 <= height <= 120)
    banner = None
    for m in RECT_RE.finditer(txt):
        d = attrs_dict(m.group(1))
        y = fnum(d.get("y", "999"))
        w = fnum(d.get("width", "0"))
        h = fnum(d.get("height", "0"))
        fill = d.get("fill", "").upper()
        if y <= 45 and w >= 800 and 50 <= h <= 120 and fill in DARK_BANNER_FILLS:
            banner = (fnum(d.get("x", "0")), y, w, h)
            break

    changed = False
    added_divider = False

    if banner is not None:
        bx, by, bw, bh = banner
        bottom = by + bh

        def repl_rect(m):
            nonlocal changed, added_divider
            attrs, slash = m.group(1), m.group(2)
            d = attrs_dict(attrs)
            x = fnum(d.get("x", "0"))
            y = fnum(d.get("y", "999"))
            w = fnum(d.get("width", "0"))
            h = fnum(d.get("height", "0"))
            fill = d.get("fill", "").upper()

            # Main dark banner or its lower square-corner filler rect
            if (
                fill in DARK_BANNER_FILLS
                and w >= bw * 0.9
                and by - 2 <= y <= bottom - 4
                and y + h <= bottom + 4
            ):
                changed = True
                new_attrs = set_attr(attrs, "fill", "#FFFFFF")
                out = f"<rect{new_attrs}{slash}>"
                if not added_divider and abs((y + h) - bottom) <= 4:
                    added_divider = True
                    out += f'\n<line x1="{bx:g}" y1="{bottom:g}" x2="{bx + bw:g}" y2="{bottom:g}" stroke="#E2E8F0" stroke-width="1"/>'
                return out

            # Right-side dark capsule badge inside banner
            if (
                fill in DARK_BANNER_FILLS
                and by <= y <= bottom
                and x >= bx + bw * 0.52
                and h <= 46
                and w >= 40
            ):
                changed = True
                new_attrs = set_attr(attrs, "fill", "#F8FAFC")
                new_attrs = set_attr(new_attrs, "stroke", "#CBD5E1")
                new_attrs = set_attr(new_attrs, "stroke-width", "1")
                return f"<rect{new_attrs}{slash}>"

            # Soften 4-7px left-stripe accents (skip tiny decorative bars < 35px high)
            if 4 <= w <= 7 and h >= 35 and fill not in {"#FFFFFF", "#F8FAFC", "#FAFAF9", "NONE"}:
                changed = True
                new_attrs = set_attr(attrs, "width", "3")
                new_attrs = set_attr(new_attrs, "rx", "1.5")
                return f"<rect{new_attrs}{slash}>"

            return m.group(0)

        def repl_text(m):
            nonlocal changed
            attrs = m.group(1)
            d = attrs_dict(attrs)
            y = fnum(d.get("y", "999"))
            fill = d.get("fill", "").upper()
            if by <= y <= bottom + 2:
                if fill in {"#FFFFFF", "#F8FAFC", "#F1F5F9"}:
                    changed = True
                    return f'<text{set_attr(attrs, "fill", "#0F172A")}>'
                if fill in {"#CBD5E1", "#94A3B8", "#E2E8F0"}:
                    changed = True
                    return f'<text{set_attr(attrs, "fill", "#64748B")}>'
                if fill in {"#93C5FD", "#BFDBFE", "#BAE6FD", "#6EE7B7", "#FDE68A", "#FCA5A5"}:
                    changed = True
                    return f'<text{set_attr(attrs, "fill", "#475569")}>'
            return m.group(0)

        txt = RECT_RE.sub(repl_rect, txt)
        txt = TEXT_RE.sub(repl_text, txt)
    else:
        # Still soften 4-7px left-stripe accents on light-header diagrams
        def repl_stripe(m):
            nonlocal changed
            attrs, slash = m.group(1), m.group(2)
            d = attrs_dict(attrs)
            w = fnum(d.get("width", "0"))
            h = fnum(d.get("height", "0"))
            fill = d.get("fill", "").upper()
            if 4 <= w <= 7 and h >= 35 and fill not in {"#FFFFFF", "#F8FAFC", "#FAFAF9", "NONE"}:
                changed = True
                new_attrs = set_attr(attrs, "width", "3")
                new_attrs = set_attr(new_attrs, "rx", "1.5")
                return f"<rect{new_attrs}{slash}>"
            return m.group(0)

        txt = RECT_RE.sub(repl_stripe, txt)

    return txt, changed, banner is not None


def main():
    cat = json.loads((ROOT / "docs" / "data" / "catalog_117.json").read_text(encoding="utf-8"))
    modified = 0
    banners_lightened = 0
    for item in cat:
        if item["id"] in SKIP_IDS or item.get("style") in SKIP_STYLES:
            continue
        src = ROOT / item["source"]
        if not src.exists():
            continue
        raw = src.read_text(encoding="utf-8")
        new_txt, changed, had_banner = humanize_svg(raw)
        if changed and new_txt != raw:
            src.write_text(new_txt, encoding="utf-8")
            modified += 1
            if had_banner:
                banners_lightened += 1
    print(f"HUMANIZE DONE: {modified} SVGs polished ({banners_lightened} dark banners converted to clean editorial headers)")


if __name__ == "__main__":
    main()
