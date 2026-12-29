#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Upgrade #001 Strategic House to a brand-new, high-complexity boardroom SaaS theme
and perform deep text-only sanitization on the remaining 16 user-originated boards.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from design_tokens import TOKENS as T

SRC = ROOT / "sources"
FONT = "PingFang SC, -apple-system, BlinkMacSystemFont, Helvetica Neue, sans-serif"

IND, IND_BG = T["indigo"]["fg"], T["indigo"]["bg"]
TEL, TEL_BG = T["teal"]["fg"], T["teal"]["bg"]
COR, COR_BG = T["coral"]["fg"], T["coral"]["bg"]
AMB, AMB_BG = T["amber"]["fg"], T["amber"]["bg"]
PLM, PLM_BG = T["plum"]["fg"], T["plum"]["bg"]
SLT, SLT_BG = T["slate_a"]["fg"], T["slate_a"]["bg"]


def esc(s) -> str:
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def build_01_strategic_house() -> str:
    W, H = 1600, 1020
    L = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="16" fill="{T["canvas"]}"/>',
        f'<rect x="16" y="16" width="{W-32}" height="{H-32}" rx="14" fill="{T["surface"]}" stroke="{T["border"]}" stroke-width="1.5"/>',
        # Executive header strip
        f'<rect x="16" y="16" width="{W-32}" height="74" rx="14" fill="{T["slate"]}"/>',
        f'<rect x="16" y="56" width="{W-32}" height="34" fill="{T["slate"]}"/>',
        f'<text x="48" y="52" font-family="{FONT}" font-size="23" font-weight="700" fill="#FFFFFF">AI-Native 全球企业级 SaaS 平台 · 2026 战略屋（Strategic House）</text>',
        f'<text x="48" y="75" font-family="{FONT}" font-size="12.5" fill="#CBD5E1">北极星目标公式 · 三大年度战役 · 四大承重支柱 · 跨柱平台横梁 · 战略底线与明确不做</text>',
        f'<rect x="{W-248}" y="36" width="200" height="32" rx="16" fill="#1E293B" stroke="#475569" stroke-width="1.2"/>',
        f'<text x="{W-148}" y="57" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#93C5FD" text-anchor="middle">STRATEGIC HOUSE · #001</text>',
        # Roof Triangle (North Star)
        f'<polygon points="800,104 60,256 1540,256" fill="{IND_BG}" stroke="{IND}" stroke-width="2.2"/>',
        f'<text x="800" y="160" font-family="{FONT}" font-size="12" font-weight="700" fill="{IND}" text-anchor="middle">STRATEGIC NORTH STAR</text>',
        f'<text x="800" y="190" font-family="{FONT}" font-size="22" font-weight="800" fill="{T["ink"]}" text-anchor="middle">成为全球企业级 AI-Native 协作与自动化中枢</text>',
        f'<rect x="440" y="206" width="720" height="36" rx="18" fill="{T["slate"]}"/>',
        f'<text x="800" y="229" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#93C5FD" text-anchor="middle">ARR = (Active Orgs × Seat Expansion × AI Usage) × NDR  |  2026: ARR $120M · NDR ≥ 125% · GM ≥ 74%</text>',
        # Tier 1: 3 Priority Campaigns
        f'<text x="58" y="286" font-family="{FONT}" font-size="12" font-weight="800" fill="{T["ink_muted"]}">三大年度战役</text>',
    ]
    battles = [
        (160, "01 · 北美企业级大单突破（Enterprise GTM）", "目标：新增 80 家 $100K+ 年框客户 · MEDDPICC 赢单率 ≥ 32%", IND, IND_BG),
        (634, "02 · 欧洲主权云合规出海（EU Sovereign）", "目标：法兰克福数据域上线 · SOC2 + GDPR 全绿过审", TEL, TEL_BG),
        (1108, "03 · AI Copilot 商业化变现（Seat + Token）", "目标：付费渗透率 ≥ 38% · AI 收入占比达 30%", COR, COR_BG),
    ]
    for bx, bt, bs, bc, bf in battles:
        L.append(f'<rect x="{bx}" y="268" width="444" height="58" rx="8" fill="{bf}" stroke="{bc}" stroke-width="1.5"/>')
        L.append(f'<rect x="{bx}" y="268" width="6" height="58" rx="3" fill="{bc}"/>')
        L.append(f'<text x="{bx+18}" y="292" font-family="{FONT}" font-size="12.5" font-weight="800" fill="{T["ink"]}">{esc(bt)}</text>')
        L.append(f'<text x="{bx+18}" y="313" font-family="{FONT}" font-size="10.5" font-weight="600" fill="{bc}">{esc(bs)}</text>')

    # Tier 2: 4 High-Density Load-Bearing Pillars
    pillars = [
        ("支柱 A · 产品与 PLG 引擎", "北极星：W4 激活留存 ≥ 48%", IND, [
            ("多智能体工作流编排", "Orchestrator / Swarm 可视化", "端到端自动执行任务"),
            ("零摩擦 PLG 自助激活", "TTFV &lt; 10 分钟 · 模板市场", "免费团队自然裂变"),
            ("实时多人协同画布", "CRDT 无冲突 · 120Hz 渲染", "支持 500+ 节点流畅编辑"),
            ("离线优先与端云同步", "SQLite WASM · Delta 增量", "弱网 0ms 乐观更新"),
        ]),
        ("支柱 B · AI 推理与数据护城河", "北极星：单任务推理成本 -40%", PLM, [
            ("大小模型动态路由", "简单任务走小模型 / 复杂走旗舰", "质量不降前提下省 35% 费"),
            ("企业级 RAG 知识图谱", "混合检索 + 权限 ACL 裁剪", "跨文档溯源引用防幻觉"),
            ("Prompt Cache 前缀复用", "Radix Tree 命中率 &gt; 65%", "TTFT P99 &lt; 450ms"),
            ("在线护栏与离线评测", "LLM-as-Judge 黄金集回归", "高危写操作强制 HITL"),
        ]),
        ("支柱 C · 商业化与 GTM 飞轮", "北极星：LTV/CAC ≥ 4.2×", AMB, [
            ("PLG → Sales Assist 漏斗", "PQL 行为评分触发人工跟进", "转化率提升 2.6×"),
            ("MEDDPICC 大客户作战", "Economic Buyer + Champion", "大单周期压缩 28%"),
            ("生态与集成插件市场", "MCP / Webhook / Slack / 飞书", "生态带来 25% 新线索"),
            ("客户健康度与增购闭环", "绿灯扩席 · 红灯 48h 干预", "年度 NDR ≥ 125%"),
        ]),
        ("支柱 D · 全球合规与云原生底座", "北极星：可用性 99.99%", TEL, [
            ("多法域数据驻留隔离", "US / EU / APAC 独立域与 KMS", "严禁跨区 PII 明文复制"),
            ("安全与企业级认证", "SOC2 Type II + ISO27001", "OAuth 2.1 / ReBAC 细鉴权"),
            ("多活容灾与自动切换", "RPO = 0 · RTO &lt; 30s", "每季 Chaos 断链演练"),
            ("FinOps 算力与云治理", "按租户归因 GPU/存储成本", "毛利预警自动触发优化"),
        ]),
    ]
    pw, pgap, px0, py0, ph = 356, 22, 60, 344, 412
    for i, (pt, pkpi, pcol, subs) in enumerate(pillars):
        px = px0 + i * (pw + pgap)
        L.append(f'<rect x="{px}" y="{py0}" width="{pw}" height="{ph}" rx="12" fill="{T["canvas"]}" stroke="{pcol}" stroke-width="1.8"/>')
        L.append(f'<rect x="{px}" y="{py0}" width="{pw}" height="52" rx="12" fill="{pcol}"/>')
        L.append(f'<rect x="{px}" y="{py0+36}" width="{pw}" height="16" fill="{pcol}"/>')
        L.append(f'<text x="{px+16}" y="{py0+24}" font-family="{FONT}" font-size="13.5" font-weight="800" fill="#FFFFFF">{esc(pt)}</text>')
        L.append(f'<text x="{px+16}" y="{py0+43}" font-family="{FONT}" font-size="10.8" fill="#F1F5F9">{esc(pkpi)}</text>')
        for j, (st, s1, s2) in enumerate(subs):
            sy = py0 + 66 + j * 84
            L.append(f'<rect x="{px+14}" y="{sy}" width="{pw-28}" height="74" rx="8" fill="{T["surface"]}" stroke="{T["border"]}" stroke-width="1.2"/>')
            L.append(f'<rect x="{px+14}" y="{sy}" width="5" height="74" rx="2.5" fill="{pcol}"/>')
            L.append(f'<text x="{px+28}" y="{sy+23}" font-family="{FONT}" font-size="12" font-weight="700" fill="{T["ink"]}">{esc(st)}</text>')
            L.append(f'<text x="{px+28}" y="{sy+42}" font-family="{FONT}" font-size="10.3" font-weight="600" fill="{T["ink_secondary"]}">{s1}</text>')
            L.append(f'<text x="{px+28}" y="{sy+60}" font-family="{FONT}" font-size="9.8" fill="{T["ink_muted"]}">{s2}</text>')

    # Tier 3: Cross-pillar Enabling Beams
    beams = [
        (60, 734, "横梁 1 · 组织与人才飞轮", "IC/M 双通道职级 · 端到端价值流小队 · 9-Box 核心留才 · 谁背 KPI 谁握预算", IND),
        (816, 734, "横梁 2 · 研发效能与稳定性平台", "GitOps 金丝雀渐进发布 · OTel 全链路 Span 追踪 · 30s 自动回滚 · 无指责复盘", TEL),
    ]
    for bx, bw, bt, bs, bc in beams:
        L.append(f'<rect x="{bx}" y="776" width="{bw}" height="72" rx="10" fill="{T["surface"]}" stroke="{bc}" stroke-width="1.6"/>')
        L.append(f'<rect x="{bx}" y="776" width="8" height="72" rx="4" fill="{bc}"/>')
        L.append(f'<text x="{bx+22}" y="805" font-family="{FONT}" font-size="13.5" font-weight="800" fill="{T["ink"]}">{esc(bt)}</text>')
        L.append(f'<text x="{bx+22}" y="831" font-family="{FONT}" font-size="11.5" fill="{T["ink_secondary"]}">{esc(bs)}</text>')

    # Foundation Base: Strategic Guardrails & Explicit Non-Goals
    L.append(f'<rect x="60" y="868" width="1490" height="108" rx="12" fill="{T["slate"]}"/>')
    L.append(f'<text x="86" y="898" font-family="{FONT}" font-size="13" font-weight="800" fill="#93C5FD">战略地基 · 不可妥协的红线护栏与「明确不做」清单（Guardrails &amp; Non-Goals）</text>')
    guards = [
        (86, "底线 1 · 财务与毛利纪律", "综合毛利 ≥ 70% · Burn Multiple ≤ 1.3× · 安全跑道 ≥ 18 个月", TEL),
        (574, "底线 2 · 安全与零信任合规", "零跨租户越权 · 默认 Deny-All · 全量 Tool Call Trace 审计 365 天", IND),
        (1062, "刻意不做 · 聚焦防噪音", "不做 C 端免费个人版 · 不自研基座大模型 · 拒接非标私有化硬定制", COR),
    ]
    for gx, gt, gs, gc in guards:
        L.append(f'<rect x="{gx}" y="912" width="464" height="48" rx="8" fill="#1E293B" stroke="{gc}" stroke-width="1.2"/>')
        L.append(f'<text x="{gx+14}" y="932" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FFFFFF">{esc(gt)}</text>')
        L.append(f'<text x="{gx+14}" y="949" font-family="{FONT}" font-size="10" fill="#CBD5E1">{esc(gs)}</text>')

    L.append("</svg>")
    return "\n".join(L)


# Text-only replacement rules (applied ONLY inside <text ...>...</text> inner content)
TEXT_RULES = [
    ("号店一体", "内容商铺协同"),
    ("酒旅、餐饮、票务", "零售、服务、文娱"),
    ("酒旅", "零售"),
    ("餐饮", "服务"),
    ("票务", "文娱"),
    ("达人联盟", "创作者生态"),
    ("达人", "创作者"),
    ("端内", "主端"),
    ("端外", "外链渠道"),
    ("本地生活", "全渠道交易"),
    ("生服", "全渠道"),
    ("直播", "互动"),
]

WORD_RULES = [
    (re.compile(r"\bPOI\b"), "门店"),
    (re.compile(r"\bArk\b"), "CoreSDK"),
]


def sanitize_svg_text_only(svg_text: str) -> tuple[str, int]:
    hits = 0

    def repl_text(m):
        nonlocal hits
        open_tag, inner, close_tag = m.group(1), m.group(2), m.group(3)
        new_inner = inner
        for old, new in TEXT_RULES:
            if old in new_inner:
                hits += new_inner.count(old)
                new_inner = new_inner.replace(old, new)
        for pat, new in WORD_RULES:
            new_inner, n = pat.subn(new, new_inner)
            hits += n
        return f"{open_tag}{new_inner}{close_tag}"

    out = re.sub(r"(<text\b[^>]*>)(.*?)(</text>)", repl_text, svg_text, flags=re.DOTALL)
    return out, hits


def main():
    # 1. Rebuild #001
    p01 = SRC / "01-strategic-house.svg"
    svg01 = build_01_strategic_house()
    p01.write_text(svg01, encoding="utf-8")
    ET.parse(p01)
    print(f"UPGRADED #001 -> {p01.name} ({len(svg01)} bytes)")

    # 2. Deep text-only sanitization on remaining 16 personal boards
    targets = [
        "02-panorama-enhanced.svg",
        "03-swimlane-flowchart.svg",
        "04-er-data-model.svg",
        "05-mapping-matrix.svg",
        "06-diagnostic-funnel.svg",
        "07-growth-flywheel.svg",
        "66-ai-native-engineering-system.svg",
        "83-epv-observability-blindspot-flow.svg",
        "84-epv-quarterly-calibration-matrix.svg",
        "85-past-tristate-dense-panorama.svg",
        "86-past-diagram-grammar-spec.svg",
        "87-past-6color-frontend-arch.svg",
        "88-past-metric-value-chain.svg",
        "89-past-ai-3tier-metrics-arch.svg",
        "90-past-review-blueprint-plan.svg",
        "91-past-before-after-arch-upgrade.svg",
    ]
    total_hits = 0
    for fn in targets:
        p = SRC / fn
        orig = p.read_text(encoding="utf-8")
        cleaned, n = sanitize_svg_text_only(orig)
        if n:
            p.write_text(cleaned, encoding="utf-8")
            ET.parse(p)
            print(f"SANITIZED {fn}: {n} replacements")
            total_hits += n
    print(f"DONE: total text replacements across personal boards = {total_hits}")


if __name__ == "__main__":
    main()
