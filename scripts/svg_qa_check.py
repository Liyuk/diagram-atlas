#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static SVG Geometry, Anti-Slop & Safety Linter.

Default (no args): checks Golden 30 templates in golden/ for backward compatibility.
With --files <svg...>: runs safety + overflow + repeated filler copy + connector checks.
"""
import argparse
import math
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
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


def _parse_points(s: str) -> list[tuple[float, float]]:
    nums = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", s or "")]
    return [(nums[i], nums[i + 1]) for i in range(0, len(nums) - 1, 2)]


def _pt_to_seg(px: float, py: float, x1: float, y1: float, x2: float, y2: float) -> float:
    dx, dy = x2 - x1, y2 - y1
    l2 = dx * dx + dy * dy
    if l2 == 0:
        return math.hypot(px - x1, py - y1)
    t = max(0.0, min(1.0, ((px - x1) * dx + (py - y1) * dy) / l2))
    return math.hypot(px - (x1 + t * dx), py - (y1 + t * dy))


def _pt_to_rect_border(px: float, py: float, rx: float, ry: float, rw: float, rh: float) -> float:
    return min(
        _pt_to_seg(px, py, rx, ry, rx + rw, ry),
        _pt_to_seg(px, py, rx + rw, ry, rx + rw, ry + rh),
        _pt_to_seg(px, py, rx + rw, ry + rh, rx, ry + rh),
        _pt_to_seg(px, py, rx, ry + rh, rx, ry),
    )


def _is_arrowhead(pts: list[tuple[float, float]]) -> bool:
    if len(pts) != 3:
        return False
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    w, h = max(xs) - min(xs), max(ys) - min(ys)
    return 2 <= max(w, h) <= 24 and min(w, h) <= 20


def _arrowhead_tip_and_base(pts: list[tuple[float, float]]) -> tuple[tuple[float, float], tuple[float, float]]:
    best = None
    for idx in range(3):
        a, b = pts[(idx + 1) % 3], pts[(idx + 2) % 3]
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        dist = math.hypot(pts[idx][0] - mx, pts[idx][1] - my)
        da = math.hypot(pts[idx][0] - a[0], pts[idx][1] - a[1])
        db = math.hypot(pts[idx][0] - b[0], pts[idx][1] - b[1])
        if abs(da - db) < 1.5 and (best is None or dist > best[0]):
            best = (dist, pts[idx], (mx, my))
    if best:
        return best[1], best[2]
    return pts[0], ((pts[1][0] + pts[2][0]) / 2, (pts[1][1] + pts[2][1]) / 2)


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
            if left < rx - 6 or right > rx + rw + 6:
                warns.append(f"OVERFLOW est={ew:.0f}px box={rw:.0f}px: {txt[:32]}")
    return True, warns


def check_anti_slop_and_connectors(path: Path) -> list[str]:
    """Check repeated filler copy, orphan arrowheads, and dangling arrow lines."""
    warns = []
    tree = ET.parse(path)
    root = tree.getroot()

    # 1. Repeated filler copy (>=8 chars, >=3 occurrences)
    txt_counter: Counter[str] = Counter()
    rects, circles, big_polys, arrowheads, conns = [], [], [], [], []
    for el in root.iter():
        tag = el.tag.split("}")[-1]
        if tag == "text":
            txt = "".join(el.itertext()).strip()
            if len(txt) >= 12:
                txt_counter[txt] += 1
        elif tag == "rect":
            try:
                rx, ry = float(el.attrib.get("x", 0)), float(el.attrib.get("y", 0))
                rw, rh = float(el.attrib.get("width", 0)), float(el.attrib.get("height", 0))
                if rw > 0 and rh > 0 and rw * rh < 400000:
                    rects.append((rx, ry, rw, rh))
            except ValueError:
                pass
        elif tag == "circle":
            try:
                circles.append((float(el.attrib.get("cx", 0)), float(el.attrib.get("cy", 0)), float(el.attrib.get("r", 0))))
            except ValueError:
                pass
        elif tag == "polygon":
            pts = _parse_points(el.attrib.get("points", ""))
            if _is_arrowhead(pts):
                arrowheads.append(_arrowhead_tip_and_base(pts))
            elif len(pts) >= 3:
                big_polys.append(pts)
        elif tag == "line":
            try:
                x1, y1 = float(el.attrib.get("x1", 0)), float(el.attrib.get("y1", 0))
                x2, y2 = float(el.attrib.get("x2", 0)), float(el.attrib.get("y2", 0))
                if math.hypot(x2 - x1, y2 - y1) > 4:
                    conns.append(("line", [(x1, y1), (x2, y2)]))
            except ValueError:
                pass
        elif tag == "polyline":
            pts = _parse_points(el.attrib.get("points", ""))
            if len(pts) >= 2:
                conns.append(("polyline", pts))

    for txt, cnt in txt_counter.items():
        if cnt >= 3:
            warns.append(f"REPEATED_COPY x{cnt}: {txt[:40]}")

    def dist_shapes(px: float, py: float) -> float:
        best = 1e9
        for rx, ry, rw, rh in rects:
            best = min(best, _pt_to_rect_border(px, py, rx, ry, rw, rh))
        for cx, cy, r in circles:
            best = min(best, abs(math.hypot(px - cx, py - cy) - r))
        for pts in big_polys:
            for k in range(len(pts)):
                a, b = pts[k], pts[(k + 1) % len(pts)]
                best = min(best, _pt_to_seg(px, py, a[0], a[1], b[0], b[1]))
        return best

    def dist_other_conns(px: float, py: float, skip_idx: int) -> float:
        best = 1e9
        for idx, (_, cpts) in enumerate(conns):
            if idx == skip_idx:
                continue
            for k in range(len(cpts) - 1):
                best = min(best, _pt_to_seg(px, py, cpts[k][0], cpts[k][1], cpts[k + 1][0], cpts[k + 1][1]))
        return best

    # 2. Orphan arrowheads
    for tip, base in arrowheads:
        ds = dist_shapes(tip[0], tip[1])
        base_idx = -1
        best_bd = 1e9
        for idx, (_, cpts) in enumerate(conns):
            for ep in (cpts[0], cpts[-1]):
                d = math.hypot(base[0] - ep[0], base[1] - ep[1])
                if d < best_bd:
                    best_bd, base_idx = d, idx
        dc = dist_other_conns(tip[0], tip[1], base_idx if best_bd < 16 else -1)
        if ds > 14 and dc > 14:
            warns.append(f"ORPHAN_ARROWHEAD tip=({tip[0]:.0f},{tip[1]:.0f}) ds={ds:.0f}px")

    # 3. Dangling arrow lines
    for idx, (tag, pts) in enumerate(conns):
        if tag == "line" and abs(pts[0][1] - pts[-1][1]) < 1 and abs(pts[-1][0] - pts[0][0]) > 600:
            continue
        has_ah = any(
            min(math.hypot(ep[0] - b[0], ep[1] - b[1]), math.hypot(ep[0] - t[0], ep[1] - t[1])) < 12
            for ep in (pts[0], pts[-1])
            for t, b in arrowheads
        )
        if not has_ah:
            continue
        for end_name, ep in (("start", pts[0]), ("end", pts[-1])):
            ds = dist_shapes(ep[0], ep[1])
            dc = dist_other_conns(ep[0], ep[1], idx)
            ah_ds = 1e9
            for tip, base in arrowheads:
                if math.hypot(ep[0] - base[0], ep[1] - base[1]) < 12:
                    ah_ds = min(ah_ds, dist_shapes(tip[0], tip[1]), dist_other_conns(tip[0], tip[1], idx))
            if min(ds, dc, ah_ds) > 16:
                warns.append(f"DANGLING_ARROW {tag}.{end_name}=({ep[0]:.0f},{ep[1]:.0f}) d={min(ds, dc, ah_ds):.0f}px")

    return warns


def main():
    parser = argparse.ArgumentParser(description="DiagramAtlas SVG QA linter")
    parser.add_argument("--files", nargs="+", help="Check specific SVG files (includes anti-slop & connector checks)")
    args = parser.parse_args()

    if args.files:
        files = [Path(f) for f in args.files]
        hard_fails = 0
        total_warns = 0
        for f in files:
            ok, notes = lint_one(f)
            if not ok:
                hard_fails += 1
                print(f"FAIL {f.name}: {notes}")
                continue
            extra = check_anti_slop_and_connectors(f)
            all_notes = notes + extra
            if all_notes:
                total_warns += len(all_notes)
                print(f"WARN {f.name} ({len(all_notes)}):")
                for n in all_notes[:8]:
                    print(f"   - {n}")
            else:
                print(f"OK   {f.name}")
        print(f"ASTRA QA (--files): {len(files)} SVGs checked, {hard_fails} hard fails, {total_warns} warnings")
        if hard_fails:
            sys.exit(1)
        return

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
