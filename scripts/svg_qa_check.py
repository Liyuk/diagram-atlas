#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static SVG Geometry & Safety Linter for Golden 30 templates.

Checks:
  1. XML validity, viewBox presence, zero forbidden tags, zero opacity, zero ns0:
  2. Zero thick-stroke marker-end (>4px)
  3. Heuristic CJK/ASCII text width vs enclosing <rect> width (flags likely overflows)
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import sync_to_feishu as cli

GOLDEN_DIR = ROOT / "golden"


def est_text_width(text: str, font_size: float) -> float:
    w = 0.0
    for ch in text:
        if ord(ch) > 127:
            w += font_size * 1.0
        elif ch in "ilIj.,:;|! ":
            w += font_size * 0.30
        elif ch.isupper():
            w += font_size * 0.65
        else:
            w += font_size * 0.54
    return w


def lint_one(path: Path) -> tuple[bool, list[str]]:
    ok, msg = cli.validate_svg_file(path, strict=False)
    warns = []
    if not ok:
        return False, [f"HARD: {msg}"]
    tree = ET.parse(path)
    root = tree.getroot()
    rects = []
    for e in root.iter():
        if e.tag.split("}")[-1] == "rect":
            try:
                rects.append((
                    float(e.attrib.get("x", 0)),
                    float(e.attrib.get("y", 0)),
                    float(e.attrib.get("width", 0)),
                    float(e.attrib.get("height", 0)),
                ))
            except ValueError:
                pass
    for e in root.iter():
        if e.tag.split("}")[-1] == "text" and (e.text or "").strip():
            txt = e.text.strip()
            if e.attrib.get("transform"):
                continue  # skip rotated axis labels
            try:
                tx = float(e.attrib.get("x", 0))
                ty = float(e.attrib.get("y", 0))
                fs = float(e.attrib.get("font-size", 12))
            except ValueError:
                continue
            ew = est_text_width(txt, fs)
            anchor = e.attrib.get("text-anchor", "start")
            # Find smallest enclosing rect
            enc = [r for r in rects if r[0] - 2 <= tx <= r[0] + r[2] + 2 and r[1] - 2 <= ty <= r[1] + r[3] + 2 and r[2] >= 24 and r[3] >= 16]
            if not enc:
                continue
            rx, ry, rw, rh = min(enc, key=lambda r: r[2] * r[3])
            if anchor == "middle":
                left, right = tx - ew / 2, tx + ew / 2
            elif anchor == "end":
                left, right = tx - ew, tx
            else:
                left, right = tx, tx + ew
            # Allow small 6px visual slack for font metric variance
            if left < rx - 6 or right > rx + rw + 6:
                warns.append(f"OVERFLOW est={ew:.0f}px box={rw:.0f}px: {txt[:32]}")
    return True, warns


def main():
    files = sorted(GOLDEN_DIR.glob("*.svg"))
    hard_fails = 0
    total_warns = 0
    for f in files:
        ok, notes = lint_one(f)
        if not ok:
            hard_fails += 1
            print(f"FAIL {f.name}: {notes}")
        elif notes:
            total_warns += len(notes)
            print(f"WARN {f.name} ({len(notes)}):")
            for n in notes[:4]:
                print(f"   - {n}")
    print(f"ASTRA QA DONE: {len(files)} golden SVGs checked, {hard_fails} hard fails, {total_warns} overflow warnings")
    if hard_fails:
        sys.exit(1)


if __name__ == "__main__":
    main()
