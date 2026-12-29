#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prune the 56 B-Tier boards from the curated Feishu doc (173 -> 117 S+A pure SVG)."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOC_ID = "<REDACTED_CURATED_DOC_ID>"
CURATED_JSON = ROOT / "curated_boards.json"
CATALOG_JSON = ROOT / "catalog.json"

CHAPTER_HEADINGS = {
    "Strategy & Finance": "第一章 · Strategy &amp; Finance（战略、财务、融资与博弈）（17 张）",
    "Product, Market & Sales": "第二章 · Product, Market &amp; Sales（产品、市场、销售与运营）（22 张）",
    "Software & Cloud Arch": "第三章 · Software &amp; Cloud Arch（软件、云原生、安全与分布式架构）（47 张）",
    "AI, LLM & Data": "第四章 · AI, LLM &amp; Data（大模型、Agent、MLOps 与数据工程）（17 张）",
    "Org, Mgmt & Career": "第五章 · Org, Mgmt &amp; Career（组织、管理、人才与职场决策）（14 张）",
}


def run_cli(args: list[str]) -> dict:
    res = subprocess.run(["lark-cli"] + args, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"lark-cli failed ({res.returncode}): {res.stderr.strip() or res.stdout.strip()}")
    return json.loads(res.stdout)


def fetch_xml() -> str:
    data = run_cli(["docs", "+fetch", "--doc", DOC_ID, "--detail", "with-ids", "--as", "user"])
    return data["data"]["document"]["content"]


def block_delete(block_id: str):
    res = run_cli([
        "docs", "+update", "--doc", DOC_ID,
        "--command", "block_delete",
        "--block-id", block_id,
        "--as", "user",
    ])
    if res.get("data", {}).get("result") != "success":
        raise RuntimeError(f"block_delete failed for {block_id}: {res}")


def block_replace(block_id: str, content: str):
    res = run_cli([
        "docs", "+update", "--doc", DOC_ID,
        "--command", "block_replace",
        "--block-id", block_id,
        "--doc-format", "xml",
        "--content", content,
        "--as", "user",
    ])
    if res.get("data", {}).get("result") != "success":
        raise RuntimeError(f"block_replace failed for {block_id}: {res}")


def parse_entries(xml: str):
    pat = re.compile(
        r'<h3[^>]*id="([^"]+)"[^>]*>(.*?)</h3>|<whiteboard[^>]*id="([^"]+)"[^>]*token="([^"]+)"[^>]*/?>',
        re.S,
    )
    entries = []
    cur = None
    for m in pat.finditer(xml):
        if m.group(1):
            if cur is not None:
                entries.append(cur)
            id_m = re.search(r"#(\d+)", m.group(2))
            bid = int(id_m.group(1)) if id_m else None
            cur = {"bid": bid, "h3_id": m.group(1), "h3_text": m.group(2), "wbs": []}
        else:
            if cur is not None:
                cur["wbs"].append((m.group(3), m.group(4)))
    if cur is not None:
        entries.append(cur)
    return entries


def main():
    catalog = json.loads(CATALOG_JSON.read_text(encoding="utf-8"))
    by_id = {c["id"]: c for c in catalog}
    b_ids = {c["id"] for c in catalog if c.get("curated") and c.get("tier") == "B"}
    sa_ids = {c["id"] for c in catalog if c.get("curated") and c.get("tier") in ("S", "A")}
    print(f"Target keep S+A={len(sa_ids)}, prune B={len(b_ids)}")

    xml = fetch_xml()
    entries = parse_entries(xml)
    print(f"Current doc entries: {len(entries)}")

    to_delete = [e for e in entries if e["bid"] in b_ids]
    print(f"Found {len(to_delete)} B-Tier entries to delete")
    if len(to_delete) != len(b_ids):
        missing = sorted(b_ids - {e["bid"] for e in to_delete})
        print(f"WARNING missing B-Tier in doc: {missing}")

    # Delete whiteboard + heading for each B-Tier entry (reverse order to keep stability)
    deleted_n = 0
    for e in reversed(to_delete):
        for wb_id, _ in e["wbs"]:
            block_delete(wb_id)
        block_delete(e["h3_id"])
        deleted_n += 1
        if deleted_n % 10 == 0 or deleted_n == len(to_delete):
            print(f"DELETED {deleted_n}/{len(to_delete)} (last #{e['bid']:03d})", flush=True)

    # Re-fetch to update title, callout, and 5 h2 chapter headings
    xml = fetch_xml()
    # Title
    tm = re.search(r'<title[^>]*id="([^"]+)"', xml)
    if tm:
        block_replace(tm.group(1), "<title>飞书原生画板 · 精编展示库（117 张 · S+A 纯 SVG · 5 Domain × 4 Structure × 6 Style）</title>")
        print("Updated title")
    # Callout paragraph
    cm = re.search(r'<callout[^>]*>.*?<p[^>]*id="([^"]+)"', xml, re.S)
    if cm:
        callout_xml = (
            '<p><b>精编版 · 三维正交展示库（117 张纯 SVG）</b>：按 <b>5 Domain × 4 Structure × 6 Style</b> 组织，'
            '仅保留 Astra 审计后的 <b>S-Tier 核心骨架 70 张</b>（含 17 张个人招牌结构） + <b>A-Tier 高频垂类变体 47 张</b>，'
            '已移除全部 56 张 B-Tier 冗余换皮 / 纯文字卡片 / Mermaid 语法演示。'
            '全量 205 张历史档案馆：<a href="https://your-org.feishu.cn/docx/<REDACTED_ARCHIVE_DOC_ID>">https://your-org.feishu.cn/docx/<REDACTED_ARCHIVE_DOC_ID></a></p>'
        )
        block_replace(cm.group(1), callout_xml)
        print("Updated callout")
    # H2 chapter headings
    for m in re.finditer(r'<h2[^>]*id="([^"]+)"[^>]*>(.*?)</h2>', xml, re.S):
        hid, htxt = m.group(1), m.group(2)
        for dom, new_txt in CHAPTER_HEADINGS.items():
            if dom.replace("&", "&amp;") in htxt or dom in htxt:
                block_replace(hid, f"<h2>{new_txt}</h2>")
                print(f"Updated H2 -> {dom}")
                break

    # Final verification & rewrite curated_boards.json
    xml = fetch_xml()
    final_entries = parse_entries(xml)
    anomalies = [e for e in final_entries if len(e["wbs"]) != 1 or e["bid"] is None]
    print(f"FINAL VERIFY: h3={len(final_entries)}, whiteboards={sum(len(e['wbs']) for e in final_entries)}, anomalies={len(anomalies)}")
    if len(final_entries) != 117 or anomalies:
        print("ERROR anomalies:", anomalies[:10])
        sys.exit(1)

    new_boards = []
    for e in sorted(final_entries, key=lambda x: x["bid"]):
        c = by_id[e["bid"]]
        new_boards.append({
            "id": e["bid"],
            "domain": c["domain"],
            "structure": c["structure"],
            "style": c["style"],
            "tier": c["tier"],
            "format": c["format"],
            "source": c["source"],
            "token": e["wbs"][0][1],
            "title": c["title"],
        })
    payload = {
        "document_id": DOC_ID,
        "url": f"https://your-org.feishu.cn/docx/{DOC_ID}",
        "archive_url": "https://your-org.feishu.cn/docx/<REDACTED_ARCHIVE_DOC_ID>",
        "curated_count": len(new_boards),
        "boards": new_boards,
    }
    CURATED_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"WROTE {CURATED_JSON} ({len(new_boards)} boards)")


if __name__ == "__main__":
    main()
