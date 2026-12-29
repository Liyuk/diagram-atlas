#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Archive duplicate/internal-only sources, sanitize all kept sources,
and renumber into the clean 8-chapter MECE set (84 boards).
"""
import os
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "sources"
ARCHIVE = ROOT / "_archived_internal"

ARCHIVE_FILES = [
    # Duplicate panoramas
    "02-panorama-architecture.svg",
    "09-panorama-restore.svg",
    # Duplicate Ch3 boards (covered by editorial-figure / EPV matrix)
    "11-matrix-quadrant.svg",
    "14-editorial-compare.svg",
    "15-milestone-roadmap.svg",
    # Internal 2022 historical archive
    "51-arch2022-1.svg",
    "52-arch2022-2.svg",
    "53-arch2022-3.svg",
    "54-arch2022-4.svg",
    "55-arch2022-5.svg",
    "56-arch2022-6.svg",
    "57-arch2022-7.svg",
    # Internal ByteDance planning reconstructions
    "58-archive-054-lsfe2026.svg",
    "59-archive-055-lsfe2025h2.svg",
    "60-archive-058-ai2026.svg",
    "61-archive-097-lemon8-2024.svg",
    "71-archive-057-lsfe2025h1.svg",
    "72-archive-098-lemon8-growth2024.svg",
    "73-archive-099-lemon8-search2023h2.svg",
    "74-archive-100-lemon8-growth2023h2.svg",
    "75-archive-101-lemon8-fe2023h2.svg",
    "76-archive-105-intl-fe2021.svg",
    # Redundant blog Mermaid flowcharts (all 8 Mermaid types already covered)
    "63-blog-config-platform.mmd",
    "64-blog-state-ownership.mmd",
    "65-blog-trace-system.mmd",
    "66-blog-referral-fraud.mmd",
    "67-blog-ai-gateway.mmd",
    "68-blog-model-harness.mmd",
]

# Ordered replacements (longest / most specific first)
REPLACEMENTS = [
    ("ByteTech团队号", "技术博客专栏"),
    ("ByteTech", "TechBlog"),
    ("Bytedance", "TechCorp"),
    ("ByteDance", "TechCorp"),
    ("ByteCLI", "Platform CLI"),
    ("Global E-Commerce", "Global Commerce"),
    ("TikTok Live", "Live Commerce"),
    ("TikTok", "Global App"),
    ("LSFE", "Local Commerce FE"),
    ("Lemon8", "Lifestyle App"),
    ("Spark Lynx &amp; Web", "Hybrid &amp; Web"),
    ("Spark Lynx & Web", "Hybrid & Web"),
    ("TT Cross-Platform", "Cross-Platform SDK"),
    ("TT Astra", "App Shell"),
    ("TTArk", "Core SDK"),
    ("TT Ark", "Core SDK"),
    ("TTADK", "AI DevKit"),
    ("TT ADS", "Ads Platform"),
    ("TTNet", "Edge Network"),
    ("TTGO", "Local Hub"),
    ("TTKC", "Knowledge Hub"),
    ("US-TTP/EU-TTP", "US-Region/EU-Region"),
    ("TEA/Slardar", "RUM/APM"),
    ("Argos/Grafana", "Metrics/Grafana"),
    ("TCE/Serverless", "Cloud/Serverless"),
    ("Bits/Devops", "CI/CD"),
    ("Inspire Pltaform", "Ops Platform"),
    ("Inspire Platform", "Ops Platform"),
    ("TMates", "AI Copilot"),
    ("Tmates", "AI Copilot"),
    ("Slardar", "APM"),
    ("Gecko", "Offline CDN"),
    ("Vmok", "Edge SSR"),
    ("PIPO", "Payment Core"),
    ("AIME", "AI Assistant"),
    ("Tika", "Agent Hub"),
    ("Argos", "Metrics"),
    ("Speedy", "FastBuild"),
    ("BTM", "TrackSDK"),
    ("USTS", "E2E Trace"),
    ("Magic", "LowCode"),
    ("魔方", "页面搭建"),
    ("字节范", "工程价值观"),
    ("字节倡导", "工程文化"),
    ("字节", "平台"),
    ("liyuk.github.io", "Engineering Blog"),
    ("liyuk", "Engineering Blog"),
    ("李鲲", "Author"),
    ("Zero to SGLang", "Inference Runtime"),
    ("SGLang", "Inference Runtime"),
]

# Word-boundary standalone replacements (avoid touching HTTP/HTTPS/TTFT/TTFV/etc.)
REGEX_REPLACEMENTS = [
    (re.compile(r"\bTTP\b"), "Compliance"),
    (re.compile(r"(?<![A-Za-z])TTP监控"), "合规监控"),
    (re.compile(r"(?<![A-Za-z])TTP演练"), "合规演练"),
    (re.compile(r"(?<![A-Za-z])TTP(?![A-Za-z])"), "Compliance"),
    (re.compile(r"\bTCC\b"), "ConfigCenter"),
    (re.compile(r"\bTCE\b"), "CloudCompute"),
    (re.compile(r"\bTOS\b"), "ObjectStore"),
    (re.compile(r"\bTUX\b"), "DesignKit"),
    (re.compile(r"\bTEA\b"), "RUM"),
    (re.compile(r"\bPIA\b"), "Prefetch"),
    (re.compile(r"\bMinis\b"), "MiniApp"),
    (re.compile(r"\bLynx\b"), "NativeUI"),
    (re.compile(r"\bSpark\b"), "HybridContainer"),
]

AUDIT_RX = re.compile(
    r"ByteDance|Bytedance|ByteTech|ByteCLI|TikTok|Lemon8|LSFE|"
    r"TTADK|TTArk|TTNet|TTGO|TTKC|TT\s+Astra|TT\s+Ark|TT\s+ADS|TT\s+Cross-Platform|"
    r"(?<![H])TTP(?![A-Za-z])|Slardar|Gecko|Vmok|PIPO|Tmates|TMates|Tika|AIME|Argos|Speedy|"
    r"\bBTM\b|\bUSTS\b|\bTCC\b|\bTCE\b|\bTOS\b|\bTUX\b|\bTEA\b|Bits/Devops|"
    r"Inspire|\bMinis\b|\bLynx\b|\bSpark\b|\bMagic\b|\bPIA\b|Global E-Commerce|"
    r"liyuk|silent-potato|SGLang|SGL-\d+|GfmvdKN05|ZjohwVjn|字节|李鲲|魔方|架构图2022"
)


def sanitize_text(text: str) -> tuple[str, int]:
    count = 0
    for old, new in REPLACEMENTS:
        if old in text:
            c = text.count(old)
            text = text.replace(old, new)
            count += c
    for rx, new in REGEX_REPLACEMENTS:
        text, c = rx.subn(new, text)
        count += c
    return text, count


def main():
    ARCHIVE.mkdir(parents=True, exist_ok=True)
    moved = 0
    for name in ARCHIVE_FILES:
        src_p = SRC / name
        if src_p.exists():
            shutil.move(str(src_p), str(ARCHIVE / name))
            moved += 1
    print(f"Archived {moved} duplicate/internal files to {ARCHIVE}")

    # Sanitize all remaining files in sources/
    total_repl = 0
    files_changed = 0
    for p in sorted(SRC.iterdir()):
        if not p.is_file() or p.suffix not in (".svg", ".mmd", ".puml"):
            continue
        orig = p.read_text(encoding="utf-8")
        cleaned, c = sanitize_text(orig)
        if c > 0:
            p.write_text(cleaned, encoding="utf-8")
            total_repl += c
            files_changed += 1
            print(f"  SANITIZED {p.name}: {c} replacements")
        # Double-check XML validity for SVGs
        if p.suffix == ".svg":
            ET.parse(p)

    print(f"Sanitized {files_changed} files ({total_repl} total replacements)")

    # Strict verification scan
    remaining = []
    for p in sorted(SRC.iterdir()):
        if not p.is_file() or p.suffix not in (".svg", ".mmd", ".puml"):
            continue
        txt = p.read_text(encoding="utf-8")
        hits = sorted(set(AUDIT_RX.findall(txt)))
        # Ignore legitimate HTTP/HTTPS substring inside URLs or TTFT/TTFV
        if hits:
            remaining.append((p.name, hits))

    if remaining:
        print("ERROR: REMAINING SENSITIVE HITS:")
        for name, hits in remaining:
            print(f"  {name}: {hits}")
        raise SystemExit(1)
    else:
        kept = len([p for p in SRC.iterdir() if p.is_file() and p.suffix in (".svg", ".mmd", ".puml")])
        print(f"VERIFY OK: 0 sensitive hits across all {kept} kept source files!")


if __name__ == "__main__":
    main()
