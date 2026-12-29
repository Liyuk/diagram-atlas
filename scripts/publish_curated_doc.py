#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publish all 173 curated boards organized by the 5 canonical orthogonal Domains
into the NEW Feishu doc <REDACTED_CURATED_DOC_ID> (leaving old 205-board doc untouched).
Saves all resulting tokens to curated_boards.json.
"""
import html
import json
import re
import shutil
import subprocess
import time
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGE = Path("/tmp/feishu-curated-stage")
DOC_ID = "<REDACTED_CURATED_DOC_ID>"
DOC_URL = f"https://your-org.feishu.cn/docx/{DOC_ID}"
ARCHIVE_URL = "https://your-org.feishu.cn/docx/<REDACTED_ARCHIVE_DOC_ID>"

DOMAIN_ORDER = [
    ("Strategy & Finance", "第一章 · Strategy & Finance（战略、财务、融资与博弈）"),
    ("Product, Market & Sales", "第二章 · Product, Market & Sales（产品、市场、商业与增长）"),
    ("Software & Cloud Arch", "第三章 · Software & Cloud Arch（软件、云原生、内核与安全）"),
    ("AI, LLM & Data", "第四章 · AI, LLM & Data（大模型、多智能体、算力与数据工程）"),
    ("Org, Mgmt & Career", "第五章 · Org, Mgmt & Career（组织、管理、方法论与职场）"),
]


def run_append(xml_text: str, label: str) -> dict:
    p = Path("/tmp/feishu_curated_batch.xml")
    p.write_text(xml_text, encoding="utf-8")
    r = subprocess.run([
        "lark-cli", "docs", "+update",
        "--doc", DOC_ID,
        "--command", "append",
        "--doc-format", "xml",
        "--content", f"@{p}",
        "--as", "user",
    ], capture_output=True, text=True)
    if r.returncode != 0:
        print(f"ERROR {label}: rc={r.returncode} {r.stderr.strip()[:200]}", flush=True)
        return {}
    try:
        data = json.loads(r.stdout)
        res = data.get("data", {}).get("result", "")
        nbs = data.get("data", {}).get("document", {}).get("new_blocks", [])
        wb_count = sum(1 for b in nbs if b.get("block_type") == "whiteboard")
        warns = data.get("data", {}).get("warnings", [])
        print(f"OK {label}: result={res} whiteboards={wb_count} warns={len(warns)}", flush=True)
        if warns:
            print(f"   warns: {warns}", flush=True)
        return data
    except Exception as e:
        print(f"PARSE ERR {label}: {e}", flush=True)
        return {}


def main():
    cat = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    curated = [c for c in cat if c["curated"]]
    if STAGE.exists():
        shutil.rmtree(STAGE)
    STAGE.mkdir(parents=True, exist_ok=True)
    for c in curated:
        src = ROOT / c["source"]
        shutil.copy2(src, STAGE / src.name)

    by_dom = defaultdict(list)
    for c in curated:
        by_dom[c["domain"]].append(c)

    # Opening callout
    intro = (
        f'<callout emoji="✨"><p><b>精编版 · 四维正交索引展示库（{len(curated)} 张）</b>：'
        f'按 <b>5 大正交业务域 (Domain)</b> 组织，每张画板标注 <code>style × pillar × collection</code>。'
        f'已移除 32 张纯教学原语/冗余语法/占位压测图，<b>100% 保留全部 17 张个人招牌结构</b>（已完成深度文本脱敏），'
        f'并重绘高复杂度新版 <b>#001 战略屋（AI-Native 全球企业级 SaaS 平台）</b>。'
        f'全量 205 张历史档案馆：<a href="{ARCHIVE_URL}">{ARCHIVE_URL}</a></p></callout>'
    )
    run_append(intro, "INTRO")
    time.sleep(0.8)

    for dom, heading in DOMAIN_ORDER:
        items = sorted(by_dom[dom], key=lambda x: x["id"])
        run_append(f'<hr/><h2>{html.escape(heading)}（{len(items)} 张）</h2>', f"HEAD:{dom}")
        time.sleep(0.6)
        # Batch 3 boards per append
        for i in range(0, len(items), 3):
            batch = items[i:i + 3]
            parts = []
            for it in batch:
                fname = Path(it["source"]).name
                title = f"#{it['id']:03d} · [{it['style']} | {it['pillar']}] {it['title']}"
                parts.append(f'<h3>{html.escape(title)}</h3>')
                parts.append(f'<whiteboard type="{it["format"]}" path="@{STAGE / fname}"/>')
            label = f"{dom}:{batch[0]['id']:03d}-{batch[-1]['id']:03d}"
            run_append("\n".join(parts), label)
            time.sleep(1.0)

    # Fetch live doc to map exact board_id -> created whiteboard token
    print("Fetching live doc tokens...", flush=True)
    time.sleep(2.0)
    rf = subprocess.run([
        "lark-cli", "docs", "+fetch", "--doc", DOC_ID, "--detail", "with-ids", "--as", "user"
    ], capture_output=True, text=True)
    doc_json = json.loads(rf.stdout)
    content = doc_json["data"]["document"]["content"]
    rev = doc_json["data"]["document"].get("revision_id")

    # Parse pairs of <h3 id="...">(#NNN ...)</h3> followed optionally by <whiteboard ... token="..."></whiteboard>
    pat = re.compile(
        r'<h3 id="([^"]+)">#(\d{3}) · [^<]*</h3>(?:\s*<whiteboard[^>]*token="([^"]+)"[^>]*></whiteboard>)?'
    )
    found = {}
    missing = []
    for hid, num, tok in pat.findall(content):
        bid = int(num)
        if tok:
            found[bid] = tok
        else:
            missing.append((bid, hid))

    print(f"Mapped {len(found)}/{len(curated)} whiteboards (rev={rev}), missing={len(missing)}", flush=True)
    # Retry any missing whiteboards individually via block_insert_after
    cur_map = {c["id"]: c for c in curated}
    for bid, hid in missing:
        it = cur_map[bid]
        fname = Path(it["source"]).name
        wb_xml = f'<whiteboard type="{it["format"]}" path="@{STAGE / fname}"/>'
        rr = subprocess.run([
            "lark-cli", "docs", "+update", "--doc", DOC_ID,
            "--command", "block_insert_after", "--block-id", hid,
            "--doc-format", "xml", "--content", wb_xml, "--as", "user"
        ], capture_output=True, text=True)
        if rr.returncode == 0:
            dj = json.loads(rr.stdout)
            nbs = dj.get("data", {}).get("document", {}).get("new_blocks", [])
            wbs = [b["block_token"] for b in nbs if b.get("block_type") == "whiteboard"]
            if wbs:
                found[bid] = wbs[0]
                print(f"  RETRIED OK #{bid:03d} -> {wbs[0]}", flush=True)
            else:
                print(f"  RETRY EMPTY #{bid:03d}: {rr.stdout[:200]}", flush=True)
        else:
            print(f"  RETRY FAIL #{bid:03d}: {rr.stderr[:200]}", flush=True)
        time.sleep(0.8)

    out_payload = {
        "document_id": DOC_ID,
        "url": DOC_URL,
        "archive_url": ARCHIVE_URL,
        "curated_count": len(found),
        "boards": [
            {
                "id": it["id"],
                "domain": it["domain"],
                "style": it["style"],
                "pillar": it["pillar"],
                "format": it["format"],
                "source": it["source"],
                "token": found.get(it["id"], ""),
                "title": it["title"],
            }
            for it in sorted(curated, key=lambda x: x["id"])
        ],
    }
    (ROOT / "curated_boards.json").write_text(json.dumps(out_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"SAVED curated_boards.json with {len(found)}/{len(curated)} mapped tokens!", flush=True)


if __name__ == "__main__":
    main()
