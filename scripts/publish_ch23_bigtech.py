#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Append Chapter 23 (#230-#234 Big-Tech Lab Signature Diagrams) to both Feishu docs,
update boards.json (229 -> 234) and curated_boards.json (141 -> 146, NO private URLs).
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from gen_bigtech_labs_ch23 import JOBS_CH23

CURATED_DOC = "<REDACTED_CURATED_DOC_ID>"
ARCHIVE_DOC = "<REDACTED_ARCHIVE_DOC_ID>"

META_MAP = {
    230: ("AI, LLM & Data", "flow-sequence", "editorial-journal"),
    231: ("Software & Cloud Arch", "hierarchy-topology", "ds-executive"),
    232: ("AI, LLM & Data", "loop-feedback", "isometric-metaphor"),
    233: ("AI, LLM & Data", "loop-feedback", "academic-paper"),
    234: ("Software & Cloud Arch", "hierarchy-topology", "ds-executive"),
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


def extract_tokens(doc_id: str) -> tuple[dict[int, str], str]:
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
    stage = Path("/tmp/feishu_bigtech_ch23")
    stage.mkdir(parents=True, exist_ok=True)
    for bid, fname, _, title in JOBS_CH23:
        _, st, sty = META_MAP[bid]
        staged = stage / fname
        shutil.copy2(ROOT / "sources" / fname, staged)
        h3 = f"#{bid:03d} · [{sty} | {st}] {title}"
        append_xml(doc_id, f'<h3>{h3}</h3><whiteboard type="svg" path="@{staged}"/>')
        print(f"APPENDED #{bid:03d} -> {doc_id}", flush=True)


def main():
    push_suite(CURATED_DOC, "第七章 · Big-Tech Lab Signatures（Anthropic / Apple / DeepMind / OpenAI / Meta 五大厂范式）")
    cur_toks, cur_xml = extract_tokens(CURATED_DOC)
    tm = re.search(r'<title[^>]*id="([^"]+)"', cur_xml)
    if tm:
        cli_json([
            "docs", "+update", "--doc", CURATED_DOC, "--command", "block_replace",
            "--block-id", tm.group(1), "--doc-format", "xml",
            "--content", "<title>飞书原生画板 · 精编展示库（146 张 · S+A 纯 SVG · 含 24 学术 + 5 大厂范式）</title>",
            "--as", "user",
        ])

    cb = json.loads((ROOT / "curated_boards.json").read_text(encoding="utf-8"))
    cb.pop("url", None)
    cb.pop("archive_url", None)
    existing_c = {b["id"] for b in cb["boards"]}
    for bid, fname, _, title in JOBS_CH23:
        dom, st, sty = META_MAP[bid]
        if bid not in existing_c:
            cb["boards"].append({
                "id": bid, "domain": dom, "structure": st, "style": sty,
                "tier": "S", "format": "svg", "source": f"sources/{fname}",
                "token": cur_toks[bid], "title": title,
            })
    cb["curated_count"] = len(cb["boards"])
    (ROOT / "curated_boards.json").write_text(json.dumps(cb, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"WROTE curated_boards.json ({cb['curated_count']} boards, 0 private URLs)")

    push_suite(ARCHIVE_DOC, "第 23 章 · 五大厂视觉范式（Anthropic / Apple / DeepMind / OpenAI / Meta）")
    arc_toks, _ = extract_tokens(ARCHIVE_DOC)
    boards = json.loads((ROOT / "boards.json").read_text(encoding="utf-8"))
    existing_a = {b["id"] for b in boards}
    for bid, fname, _, title in JOBS_CH23:
        if bid not in existing_a:
            boards.append({
                "id": bid, "format": "svg", "token": arc_toks[bid],
                "source": f"sources/{fname}", "title": title,
            })
    (ROOT / "boards.json").write_text(json.dumps(boards, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"WROTE boards.json ({len(boards)} boards)")


if __name__ == "__main__":
    main()
