#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Append Chapter 22 (#218-#229 Cross-Disciplinary Academic / Paper Figures)
to BOTH Feishu docs and update curated_boards.json (129 -> 141) & boards.json (217 -> 229).
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from gen_academic_paper_ch22 import JOBS_CH22

CURATED_DOC = "<REDACTED_CURATED_DOC_ID>"
ARCHIVE_DOC = "<REDACTED_ARCHIVE_DOC_ID>"

META_MAP = {
    218: ("AI, LLM & Data", "matrix-compare"),
    219: ("AI, LLM & Data", "matrix-compare"),
    220: ("AI, LLM & Data", "matrix-compare"),
    221: ("AI, LLM & Data", "flow-sequence"),
    222: ("Software & Cloud Arch", "matrix-compare"),
    223: ("Software & Cloud Arch", "hierarchy-topology"),
    224: ("AI, LLM & Data", "loop-feedback"),
    225: ("AI, LLM & Data", "hierarchy-topology"),
    226: ("AI, LLM & Data", "flow-sequence"),
    227: ("Org, Mgmt & Career", "flow-sequence"),
    228: ("Strategy & Finance", "matrix-compare"),
    229: ("Strategy & Finance", "hierarchy-topology"),
}


def cli_json(args: list[str]) -> dict:
    res = subprocess.run(["lark-cli"] + args, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"lark-cli failed: {res.stderr.strip() or res.stdout.strip()}")
    return json.loads(res.stdout)


def append_xml(doc_id: str, xml: str):
    res = cli_json([
        "docs", "+update", "--doc", doc_id,
        "--command", "append", "--doc-format", "xml",
        "--content", xml, "--as", "user",
    ])
    if res.get("data", {}).get("result") != "success":
        raise RuntimeError(f"append failed on {doc_id}: {res}")


def extract_new_tokens(doc_id: str) -> tuple[dict[int, str], str]:
    xml = cli_json(["docs", "+fetch", "--doc", doc_id, "--detail", "with-ids", "--as", "user"])["data"]["document"]["content"]
    pat = re.compile(r'<h3[^>]*>(.*?)</h3>|<whiteboard[^>]*token="([^"]+)"[^>]*/?>', re.S)
    toks = {}
    cur_id = None
    for m in pat.finditer(xml):
        if m.group(1):
            idm = re.search(r"#(\d+)", m.group(1))
            cur_id = int(idm.group(1)) if idm else None
        elif cur_id is not None and m.group(2):
            toks[cur_id] = m.group(2)
    return toks, xml


def push_suite(doc_id: str, ch_heading: str):
    append_xml(doc_id, f"<hr/><h2>{ch_heading}</h2>")
    stage = Path("/tmp/feishu_paper_ch22")
    stage.mkdir(parents=True, exist_ok=True)
    for bid, fname, _, title in JOBS_CH22:
        _, st = META_MAP[bid]
        staged = stage / fname
        shutil.copy2(ROOT / "sources" / fname, staged)
        h3 = f"#{bid:03d} · [academic-paper | {st}] {title}"
        append_xml(doc_id, f'<h3>{h3}</h3><whiteboard type="svg" path="@{staged}"/>')
        print(f"APPENDED #{bid:03d} -> {doc_id}", flush=True)


def main():
    push_suite(CURATED_DOC, "第六章 · 扩展（全学科 12 型：雷达/流形/归因/CDF/芯片/机器人/综述/PRISMA/森林/因果）")
    cur_toks, cur_xml = extract_new_tokens(CURATED_DOC)
    print(f"CURATED TOTAL TOKENS: {len(cur_toks)}")
    tm = re.search(r'<title[^>]*id="([^"]+)"', cur_xml)
    if tm:
        cli_json([
            "docs", "+update", "--doc", CURATED_DOC, "--command", "block_replace",
            "--block-id", tm.group(1), "--doc-format", "xml",
            "--content", "<title>飞书原生画板 · 精编展示库（141 张 · S+A 纯 SVG · 含 24 张全学科学术配图）</title>",
            "--as", "user",
        ])
    cm = re.search(r'<callout[^>]*>.*?<p[^>]*id="([^"]+)"', cur_xml, re.S)
    if cm:
        cli_json([
            "docs", "+update", "--doc", CURATED_DOC, "--command", "block_replace",
            "--block-id", cm.group(1), "--doc-format", "xml",
            "--content", (
                '<p><b>精编版 · 三维正交展示库（141 张纯 SVG）</b>：统一为 <b>5 Domain × 4 Structure × 7 Style</b>'
                '（含第 7 风格 <code>academic-paper</code> · Okabe-Ito 色盲友好纯白底，覆盖 <b>24 张全学科学术配图</b>：'
                'AI/ML + Systems/硬件 + 机器人 + Survey 综述 + PRISMA/森林/因果）。包含 <b>S-Tier 核心骨架 94 张</b> + '
                '<b>A-Tier 高频变体 47 张</b>。全量 229 张档案馆：<a href="https://your-org.feishu.cn/docx/<REDACTED_ARCHIVE_DOC_ID>">https://your-org.feishu.cn/docx/<REDACTED_ARCHIVE_DOC_ID></a></p>'
            ),
            "--as", "user",
        ])

    cb = json.loads((ROOT / "curated_boards.json").read_text(encoding="utf-8"))
    existing_c = {b["id"] for b in cb["boards"]}
    for bid, fname, _, title in JOBS_CH22:
        dom, st = META_MAP[bid]
        if bid not in existing_c:
            cb["boards"].append({
                "id": bid, "domain": dom, "structure": st, "style": "academic-paper",
                "tier": "S", "format": "svg", "source": f"sources/{fname}",
                "token": cur_toks[bid], "title": title,
            })
    cb["curated_count"] = len(cb["boards"])
    (ROOT / "curated_boards.json").write_text(json.dumps(cb, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"WROTE curated_boards.json ({cb['curated_count']} boards)")

    push_suite(ARCHIVE_DOC, "第 22 章 · 全学科学术论文配图扩展（218–229 · Okabe-Ito 纯白底）")
    arc_toks, _ = extract_new_tokens(ARCHIVE_DOC)
    boards = json.loads((ROOT / "boards.json").read_text(encoding="utf-8"))
    existing_a = {b["id"] for b in boards}
    for bid, fname, _, title in JOBS_CH22:
        if bid not in existing_a:
            boards.append({
                "id": bid, "format": "svg", "token": arc_toks[bid],
                "source": f"sources/{fname}", "title": title,
            })
    (ROOT / "boards.json").write_text(json.dumps(boards, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"WROTE boards.json ({len(boards)} boards)")


if __name__ == "__main__":
    main()
