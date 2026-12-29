#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate, search, preview, and sync local diagram sources to Feishu whiteboards.

Usage:
  python3 sync_to_feishu.py --list
  python3 sync_to_feishu.py --golden [--json]
  python3 sync_to_feishu.py --search "agent mcp" [--json]
  python3 sync_to_feishu.py --validate [1,3,7] [--strict] [--qa]
  python3 sync_to_feishu.py --push 1,3,7
  python3 sync_to_feishu.py --preview 1,7,10
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BOARDS_FILE = ROOT / "boards.json"
CATALOG_FILE = ROOT / "catalog.json"
STAGE_DIR = Path("/tmp/feishu-sync-stage")
PREVIEW_DIR = Path("/tmp/feishu-audit-v2")

# Expected sketch-figure boards (#39..#45) that intentionally use <pattern>/<clipPath>
EXPECTED_SKETCH_IDS = set(range(39, 46))


def load_boards():
    return json.loads(BOARDS_FILE.read_text(encoding="utf-8"))


def load_catalog():
    if CATALOG_FILE.exists():
        return json.loads(CATALOG_FILE.read_text(encoding="utf-8"))
    return load_boards()


def parse_ids(raw, boards):
    if not raw:
        return [b["id"] for b in boards]
    return [int(x.strip()) for x in raw.split(",") if x.strip()]


def validate_svg_file(src: Path, strict: bool = False, skip_sketch_tags: bool = False):
    if not src.exists():
        return False, f"missing source: {src}"
    raw = src.read_text(encoding="utf-8")
    if "ns0:" in raw:
        return False, "XML namespace pollution (ns0: prefix degrades Feishu parser)"
    try:
        tree = ET.parse(src)
    except ET.ParseError as e:
        return False, f"XML parse error: {e}"
    root = tree.getroot()
    issues = []
    if "viewBox" not in root.attrib:
        issues.append("missing viewBox")
    bad_tags = []
    has_opacity = False
    thick_marker = False
    for elem in tree.iter():
        tag = elem.tag.split("}")[-1]
        if tag in ("filter", "clipPath", "mask", "pattern", "foreignObject", "script"):
            if not (skip_sketch_tags and tag in ("clipPath", "pattern")):
                bad_tags.append(tag)
        if "opacity" in elem.attrib and not skip_sketch_tags:
            has_opacity = True
        if "marker-end" in elem.attrib:
            try:
                if float(elem.attrib.get("stroke-width", "1")) > 4:
                    thick_marker = True
            except ValueError:
                pass
    if bad_tags:
        issues.append(f"forbidden SVG tags: {sorted(set(bad_tags))}")
    if has_opacity:
        issues.append("forbidden opacity attribute")
    if thick_marker:
        issues.append("marker-end on stroke-width > 4 (scales into giant arrows in Feishu)")
    if strict:
        for kw in ("TODO", "TBD"):
            if kw in raw:
                issues.append(f"placeholder keyword: {kw}")
    if issues:
        return False, "; ".join(issues)
    return True, "ok"


def validate_one(board, strict: bool = False):
    src = ROOT / board["source"]
    if not src.exists():
        return False, f"missing source: {src}"
    if board["format"] != "svg":
        text = src.read_text(encoding="utf-8").strip()
        if not text:
            return False, "empty file"
        return True, "ok"
    skip_sketch = (not strict) and (board["id"] in EXPECTED_SKETCH_IDS)
    return validate_svg_file(src, strict=strict, skip_sketch_tags=skip_sketch)


def stage_file(src: Path) -> Path:
    STAGE_DIR.mkdir(parents=True, exist_ok=True)
    dst = STAGE_DIR / src.name
    shutil.copy2(src, dst)
    return dst


def score_search(query: str, catalog: list[dict]) -> list[dict]:
    terms = [t for t in query.strip().lower().split() if t]
    if not terms:
        return catalog
    scored = []
    for c in catalog:
        hay = " ".join([
            str(c.get("id", "")),
            c.get("title", ""),
            c.get("domain", ""),
            c.get("structure", ""),
            c.get("style", ""),
            c.get("chapter", ""),
            c.get("use_when", ""),
            " ".join(c.get("tags", [])),
        ]).lower()
        hits = sum(1 for t in terms if t in hay)
        if hits == 0:
            continue
        score = hits * 10
        if hits == len(terms):
            score += 50  # AND match priority
        if c.get("golden_path"):
            score += 8   # Golden boost
        tier = c.get("tier", "B")
        if tier == "S":
            score += 12  # Astra S-Tier boost
        elif tier == "A":
            score += 6   # Astra A-Tier boost
        if query.strip().lower() in c.get("title", "").lower():
            score += 12
        scored.append((score, c["id"], c))
    scored.sort(key=lambda x: (-x[0], x[1]))
    return [x[2] for x in scored]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--golden", action="store_true")
    ap.add_argument("--search", type=str)
    ap.add_argument("--scenario", type=str, help="list | prd | exec | postmortem | content | promo | onboarding")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--qa", action="store_true", help="Also run geometry overflow linter on SVGs during --validate")
    ap.add_argument("--validate", nargs="?", const="ALL")
    ap.add_argument("--push", type=str)
    ap.add_argument("--preview", type=str)
    args = ap.parse_args()

    boards = load_boards()
    by_id = {b["id"]: b for b in boards}

    if args.list:
        if args.json:
            print(json.dumps(boards, ensure_ascii=False, indent=2))
            return
        for b in boards:
            print(f"{b['id']:>3} | {b['format']:<8} | {b['token']} | {b['source']} | {b['title']}")
        return

    if args.golden:
        cat = [c for c in load_catalog() if c.get("golden_path")]
        if args.json:
            print(json.dumps(cat, ensure_ascii=False, indent=2))
            return
        for c in cat:
            print(f"#{c['id']:03d} | {c['domain']:<14} | {c['pillar']:<16} | {c['golden_path']} | {c['title']}")
        return

    if args.scenario is not None:
        scenarios = {
            "prd": {"title": "写飞书文档 / PRD / RFC 一键配活图", "ids": [46, 3, 83, 62, 91, 167]},
            "exec": {"title": "向上汇报 / 季度 OKR / 融资与董事会 Deck", "ids": [191, 1, 2, 174, 119, 118, 183, 184, 175]},
            "postmortem": {"title": "线上故障复盘 & 战情室 (Postmortem)", "ids": [151, 165, 150, 145, 146, 98]},
            "content": {"title": "自媒体 / 博客 / 读书拆解知识卡片", "ids": [177, 178, 179, 180, 181, 182]},
            "promo": {"title": "晋升答辩 / 面试系统设计 / 个人作品集", "ids": [190, 91, 88, 129, 159, 168]},
            "onboarding": {"title": "团队 Onboarding & 活知识库", "ids": [152, 166, 168, 186, 189]},
        }
        key = args.scenario.strip().lower()
        cat_map = {c["id"]: c for c in load_catalog()}
        if key == "list":
            if args.json:
                print(json.dumps(scenarios, ensure_ascii=False, indent=2))
            else:
                for k, v in scenarios.items():
                    print(f"{k:<12} | {v['ids']} | {v['title']}")
            return
        if key not in scenarios:
            print(f"Unknown scenario '{key}'. Choose from: list, {', '.join(scenarios.keys())}")
            sys.exit(2)
        sc = scenarios[key]
        rows = [cat_map[i] for i in sc["ids"] if i in cat_map]
        if args.json:
            print(json.dumps({"scenario": key, "title": sc["title"], "boards": rows}, ensure_ascii=False, indent=2))
        else:
            print(f"=== {key}: {sc['title']} ===")
            for c in rows:
                print(f"  #{c['id']:03d} | {c.get('golden_path') or c['source']} | {c['title']}")
            print("Playbook: playbooks/SCENARIO_PLAYBOOKS.md")
        return

    if args.search is not None:
        hits = score_search(args.search, load_catalog())
        if args.json:
            print(json.dumps(hits, ensure_ascii=False, indent=2))
            return
        for c in hits:
            g = " [GOLDEN]" if c.get("golden_path") else ""
            print(f"#{c['id']:03d}{g} | {c.get('golden_path') or c['source']} | {c['title']}")
        print(f"TOTAL MATCHES: {len(hits)}")
        return

    if args.validate is not None:
        ids = None if args.validate == "ALL" else args.validate
        target_ids = parse_ids(ids, boards)
        ok_n = fail_n = warn_n = 0
        qa_lint = None
        if args.qa:
            sys.path.insert(0, str(ROOT))
            from scripts import svg_qa_check
            qa_lint = svg_qa_check.lint_one
        for bid in target_ids:
            b = by_id[bid]
            ok, msg = validate_one(b, strict=args.strict)
            if ok:
                ok_n += 1
                if qa_lint and b["format"] == "svg":
                    q_ok, notes = qa_lint(ROOT / b["source"])
                    if not q_ok:
                        ok_n -= 1
                        fail_n += 1
                        print(f"FAIL #{bid:03d} {b['source']}: {'; '.join(notes)}")
                    elif notes:
                        warn_n += len(notes)
                        print(f"WARN #{bid:03d} {b['source']} ({len(notes)}): {notes[0]}")
            else:
                fail_n += 1
                print(f"FAIL #{bid:03d} {b['source']}: {msg}")
        extra = f", {warn_n} qa warnings" if args.qa else ""
        print(f"VALIDATE DONE: {ok_n} ok, {fail_n} failed{extra}")
        if fail_n:
            sys.exit(1)

    if args.push:
        target_ids = parse_ids(args.push, boards)
        for bid in target_ids:
            b = by_id[bid]
            staged = stage_file(ROOT / b["source"])
            cmd = [
                "lark-cli", "whiteboard", "+update",
                "--whiteboard-token", b["token"],
                "--input_format", b["format"],
                "--source", f"@{staged}",
                "--overwrite", "--as", "user",
            ]
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode == 0:
                print(f"PUSHED #{bid:03d} ({b['format']}) -> {b['token']}")
            else:
                print(f"PUSH FAIL #{bid:03d}: {res.stderr.strip() or res.stdout.strip()}")
                sys.exit(1)

    if args.preview:
        PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
        target_ids = parse_ids(args.preview, boards)
        for bid in target_ids:
            b = by_id[bid]
            out = PREVIEW_DIR / f"v2_{bid:03d}.jpg"
            if out.exists():
                out.unlink()
            cmd = [
                "lark-cli", "whiteboard", "+export",
                "--whiteboard-token", b["token"],
                "--output-type", "preview",
                "--output", str(out),
                "--as", "user",
            ]
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode == 0:
                print(f"PREVIEW #{bid:03d} -> {out}")
            else:
                print(f"PREVIEW FAIL #{bid:03d}: {res.stderr.strip() or res.stdout.strip()}")


if __name__ == "__main__":
    main()
