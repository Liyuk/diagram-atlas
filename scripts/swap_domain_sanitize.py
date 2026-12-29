#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deep domain-swap sanitization for personal/O2O-flavored boards.
Replaces O2O / local-services / former-company vocabulary ONLY inside <text> inner text
with neutral Global Cloud / Enterprise SaaS / FinTech / Developer Platform terms,
preserving exact layout geometry and length budgets.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scripts import svg_qa_check

SRC = ROOT / "sources"

# Ordered longest-first to avoid partial collisions; length-matched where tight
SWAP_RULES = [
    ("内容商铺协同", "生态协同联动"),
    ("主子容器", "插件容器"),
    ("创作者生态", "开发者生态"),
    ("券后价", "实付价"),
    ("外链渠道", "外部渠道"),
    ("秒开率", "首屏率"),
    ("秒开", "快开"),
    ("核销", "结算"),
    ("收银", "计费"),
    ("到店", "落地"),
    ("种草", "触达"),
    ("大促", "峰值"),
    ("货架", "目录"),
    ("开播", "直播"),
    ("裂变", "增长"),
    ("挂件", "插件"),
    ("门店", "站点"),
    ("商铺", "租户"),
    ("商家", "客户"),
    ("创作者", "开发者"),
    ("主端", "桌面"),
    ("MCN", "ISV"),
    ("OTA", "CSP"),
    ("SMB", "SME"),
    ("电商", "商业"),
    ("NativeUI", "CrossUI"),
]


def swap_svg_text_only(svg_text: str) -> tuple[str, int]:
    hits = 0

    def repl(m):
        nonlocal hits
        open_t, inner, close_t = m.group(1), m.group(2), m.group(3)
        new_inner = inner
        for old, new in SWAP_RULES:
            if old in new_inner:
                hits += new_inner.count(old)
                new_inner = new_inner.replace(old, new)
        return f"{open_t}{new_inner}{close_t}"

    return re.sub(r"(<text\b[^>]*>)(.*?)(</text>)", repl, svg_text, flags=re.DOTALL), hits


def main():
    targets = [
        "02-panorama-enhanced.svg",
        "03-swimlane-flowchart.svg",
        "04-er-data-model.svg",
        "05-mapping-matrix.svg",
        "06-diagnostic-funnel.svg",
        "07-growth-flywheel.svg",
        "83-epv-observability-blindspot-flow.svg",
        "84-epv-quarterly-calibration-matrix.svg",
        "85-past-tristate-dense-panorama.svg",
        "87-past-6color-frontend-arch.svg",
        "88-past-metric-value-chain.svg",
        "90-past-review-blueprint-plan.svg",
        "91-past-before-after-arch-upgrade.svg",
    ]
    modified = []
    for fn in targets:
        p = SRC / fn
        orig = p.read_text(encoding="utf-8")
        cleaned, n = swap_svg_text_only(orig)
        if n:
            p.write_text(cleaned, encoding="utf-8")
            ET.parse(p)
            ok, warns = svg_qa_check.lint_one(p)
            print(f"SWAPPED {fn}: {n}x | ok={ok} warns={len(warns)}")
            if warns:
                for w in warns[:3]:
                    print(f"   WARN: {w}")
            modified.append(int(fn.split("-")[0]))
    print(f"MODIFIED IDS ({len(modified)}): {modified}")


if __name__ == "__main__":
    main()
