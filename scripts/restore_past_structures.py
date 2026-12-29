#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Restore 7 structurally unique past diagram archetypes from _archived_internal/
with 100% text-level sanitization (preserving every layout, box, legend & visual grammar).
"""
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import sanitize_all_sources as san
from design_tokens import FORBIDDEN_SVG_TAGS

ARCHIVE = ROOT / "_archived_internal"
SRC = ROOT / "sources"

MAPPING = [
    ("09-panorama-restore.svg", "85-past-tristate-dense-panorama.svg", "高密度三态框线演进全景图（实线/虚线/点线）"),
    ("56-arch2022-6.svg", "86-past-diagram-grammar-spec.svg", "架构图图元语法与 6 色语义规范图"),
    ("51-arch2022-1.svg", "87-past-6color-frontend-arch.svg", "6 色模块语义 · 多端前端分层架构图"),
    ("59-archive-055-lsfe2025h2.svg", "88-past-metric-value-chain.svg", "业务指标诊断与价值传导链图"),
    ("60-archive-058-ai2026.svg", "89-past-ai-3tier-metrics-arch.svg", "AI 研发提效三层递进架构（战略/实践/度量）"),
    ("61-archive-097-lemon8-2024.svg", "90-past-review-blueprint-plan.svg", "复盘 → 业务蓝图 → 年度规划三段式蓝图"),
    ("73-archive-099-lemon8-search2023h2.svg", "91-past-before-after-arch-upgrade.svg", "Before / After 混合架构演进对照图"),
]

EXTRA_REPLACEMENTS = [
    # Remove doc-number prefixes & "反向抽取自 xxx.md" subtitles cleanly
    ("055 · Local Commerce FE 2025H2 业务指标诊断与价值传导图（来自归档正文）", "业务指标诊断与价值传导链图（结构复刻 · 文本脱敏）"),
    ("反向抽取自 055-Global App_Local_Service_Frontend_Tech_Planning_2025H2.md 的 Overview Callout 与指标洞察", "一级指标拆解 → 内容/交易价值传导链 → 口径切换与治理节点"),
    ("058 · LSBE AI 基建 &amp; FE AI 2026 三层递进架构（来自归档正文）", "AI 研发提效三层递进架构（战略 × 实践 × 度量）"),
    ("反向抽取自 058-LSBE_AI基建_&amp;_FE_AI规划_—_2026.md：战略框架 + 度量体系 + 超级个体实践", "L1 战略框架 → L2 超级个体实践 → L3 Outcome/Output/Input 度量体系"),
    ("097 · Lifestyle App 2024 前端技术规划蓝图重构（来自归档正文）", "年度技术规划三段式蓝图（复盘 → 蓝图 → 规划）"),
    ("反向抽取自 097-Lifestyle App_Eng_Frontend_Tech_Planning_-_2024.md：2023 复盘 → 业务蓝图 → 2024 规划主线", "结构复刻：年度复盘与挑战 → 业务能力蓝图 → 下一年度规划主线"),
    ("099 · Lifestyle App Search 2023H2 技术规划重构", "Before / After 混合架构演进对照图"),
    ("核心架构升级：全 NativeUI 搜索结果页 → 客户端容器嵌套 NativeUI 混合架构", "左右对照结构：改造前纯跨端渲染 → 改造后原生容器嵌套混合架构"),
    ("结构图规则示意（2022 架构图规范原版还原）", "架构图图元语法与 6 色语义规范（结构复刻）"),
    ("LSBE", "Backend"),
    ("Local Commerce FE", "Local FE"),
    ("生服", "本地服务"),
    ("US-Region/EU-Region", "US/EU Region"),
    ("US-TTP/EU-TTP", "US/EU Region"),
    ("Global App", "GlobalApp"),
    ("Lifestyle App", "ContentApp"),
    ("TechCorp", "Org"),
    ("HybridContainer", "Hybrid"),
    ("CloudCompute", "Cloud"),
    ("ObjectStore", "OSS"),
    ("Offline CDN", "OffCDN"),
    ("Payment Core", "PayCore"),
    ("Edge Network", "EdgeNet"),
    ("Cross-Platform SDK", "CrossPlat"),
    ("AI DevKit", "DevKit"),
    ("AI Copilot", "Copilot"),
    ("AI Assistant", "Assistant"),
    ("Ops Platform", "OpsPlat"),
    ("ConfigCenter", "CfgCtr"),
    ("FastBuild", "Build"),
    ("DesignKit", "UIKit"),
    ("TrackSDK", "Track"),
    ("E2E Trace", "Trace"),
    ("2022 架构图规范原版还原", "架构图通用规范"),
    ("055-GlobalApp", "metric-plan"),
    ("058-Backend", "ai-plan"),
    ("097-ContentApp", "annual-plan"),
]

# Also catch any remaining raw file refs like "055-...md" or "058-...md"
EXTRA_REGEX = [
    (re.compile(r"反向抽取自\s*[^<\"'\n]+"), "结构化复刻（已做文本脱敏置换，保留原版布局与语义分层）"),
    (re.compile(r"(?<=>)\s*(?:054|055|057|058|097|098|099|100|101|104|105)\s*·\s*"), ""),
]

# Strict post-check regex (includes internal codenames + doc IDs + old company/person refs)
CHECK_RX = re.compile(
    r"ByteDance|Bytedance|ByteTech|ByteCLI|TikTok|Lemon8|LSFE|LSBE|"
    r"TTADK|TTArk|TTNet|TTGO|TTKC|TT\s+Astra|TT\s+Ark|TT\s+ADS|TT\s+Cross-Platform|"
    r"(?<![A-Za-z])TTP(?![A-Za-z])|Slardar|Gecko|Vmok|PIPO|Tmates|TMates|Tika|AIME|Argos|Speedy|"
    r"\bBTM\b|\bUSTS\b|\bTCC\b|\bTCE\b|\bTOS\b|\bTUX\b|\bTEA\b|Bits/Devops|"
    r"Inspire|\bMinis\b|\bLynx\b|\bSpark\b|\bMagic\b|\bPIA\b|Global E-Commerce|"
    r"liyuk|silent-potato|SGLang|SGL-\d+|GfmvdKN05|ZjohwVjn|EPVqdAem|字节|李鲲|魔方|架构图2022|张玉佳|生服"
)


def main():
    for old_name, new_name, title in MAPPING:
        src_p = ARCHIVE / old_name
        dst_p = SRC / new_name
        raw = src_p.read_text(encoding="utf-8")
        cleaned, c = san.sanitize_text(raw)
        for old, new in EXTRA_REPLACEMENTS:
            if old in cleaned:
                c += cleaned.count(old)
                cleaned = cleaned.replace(old, new)
        for rx, new in EXTRA_REGEX:
            cleaned, rc = rx.subn(new, cleaned)
            c += rc
        # Ensure HTTP wasn't touched
        cleaned = cleaned.replace("HCompliance", "HTTP")
        dst_p.write_text(cleaned, encoding="utf-8")

        # Validate XML & forbidden tags
        tree = ET.parse(dst_p)
        bad = []
        for elem in tree.iter():
            tag = elem.tag.split("}")[-1]
            if tag in FORBIDDEN_SVG_TAGS:
                bad.append(tag)
        hits = sorted(set(CHECK_RX.findall(cleaned)))
        status = "OK" if (not bad and not hits) else f"WARN bad={bad} hits={hits}"
        print(f"RESTORED {new_name} (from {old_name}, {c} edits) -> {status}")
        if bad or hits:
            raise SystemExit(1)

    print("ALL 7 RESTORED BOARDS CLEAN & VALID!")


if __name__ == "__main__":
    main()
