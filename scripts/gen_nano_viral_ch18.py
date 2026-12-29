#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Chapter 18 — 6 Viral Nano Banana Visual Paradigms (#177-#182).

Strict Feishu native-editable SVG rules:
  - Uses Design System v2 TOKENS from design_tokens.py
  - Zero opacity / fill-opacity / stroke-opacity
  - Zero forbidden tags (filter, clipPath, mask, pattern, foreignObject, script)
  - Zero ns0: XML namespace pollution
  - Explicit <polygon> arrowheads (no marker-end on thick strokes)
  - All text XML-escaped via esc()
"""
import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from design_tokens import TOKENS as T

OUT_DIR = ROOT / "sources"
FONT = "PingFang SC, -apple-system, BlinkMacSystemFont, Helvetica Neue, sans-serif"

IND = T["indigo"]["fg"]
IND_BG = T["indigo"]["bg"]
IND_BD = T["indigo"]["border"]
TEL = T["teal"]["fg"]
TEL_BG = T["teal"]["bg"]
TEL_BD = T["teal"]["border"]
COR = T["coral"]["fg"]
COR_BG = T["coral"]["bg"]
COR_BD = T["coral"]["border"]
AMB = T["amber"]["fg"]
AMB_BG = T["amber"]["bg"]
AMB_BD = T["amber"]["border"]
PLM = T["plum"]["fg"]
PLM_BG = T["plum"]["bg"]
PLM_BD = T["plum"]["border"]
SLT = T["slate_a"]["fg"]
SLT_BG = T["slate_a"]["bg"]
SLT_BD = T["slate_a"]["border"]


def esc(s) -> str:
    return (
        str(s)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def header(W, H, title, subtitle, badge):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="16" fill="{T["canvas"]}"/>',
        f'<rect x="16" y="16" width="{W-32}" height="{H-32}" rx="14" fill="{T["surface"]}" stroke="{T["border"]}" stroke-width="1.5"/>',
        f'<rect x="16" y="16" width="{W-32}" height="90" rx="14" fill="{T["slate"]}"/>',
        f'<rect x="16" y="70" width="{W-32}" height="36" fill="{T["slate"]}"/>',
        f'<text x="48" y="56" font-family="{FONT}" font-size="24" font-weight="700" fill="#FFFFFF">{esc(title)}</text>',
        f'<text x="48" y="83" font-family="{FONT}" font-size="13" fill="#CBD5E1">{esc(subtitle)}</text>',
        f'<rect x="{W-268}" y="42" width="220" height="34" rx="17" fill="#1E293B" stroke="#475569" stroke-width="1.2"/>',
        f'<text x="{W-158}" y="64" font-family="{FONT}" font-size="11.5" font-weight="600" fill="#93C5FD" text-anchor="middle">{esc(badge)}</text>',
    ]


def arrow_head(x, y, direction="right", size=7, color=SLT):
    if direction == "right":
        pts = f"{x},{y} {x-size},{y-size*0.65} {x-size},{y+size*0.65}"
    elif direction == "left":
        pts = f"{x},{y} {x+size},{y-size*0.65} {x+size},{y+size*0.65}"
    elif direction == "down":
        pts = f"{x},{y} {x-size*0.65},{y-size} {x+size*0.65},{y-size}"
    else:
        pts = f"{x},{y} {x-size*0.65},{y+size} {x+size*0.65},{y+size}"
    return f'<polygon points="{pts}" fill="{color}"/>'


def save_svg(filename: str, lines: list[str]):
    lines.append("</svg>")
    out = OUT_DIR / filename
    content = "\n".join(lines) + "\n"
    out.write_text(content, encoding="utf-8")
    # Strict XML parse check
    ET.fromstring(content)
    print(f"WROTE {out.name} ({out.stat().st_size:,} bytes)")


# ---------------------------------------------------------------------------
# #177 — Bento Grid 高管一页速查看板 (Market-Product · structure)
# ---------------------------------------------------------------------------
def build_177():
    W, H = 1440, 900
    s = header(
        W, H,
        "Bento Grid 高管一页速查看板（Executive Bento Cheat Sheet）",
        "非对称 12 列模块化栅格：将核心指标、趋势微图、细分矩阵、行动清单与风险警示浓缩至一页高管简报",
        "Market-Product · #177",
    )
    # Grid frame: left=48, top=126, right=1392 (width=1344), gutter=16
    # 12 cols -> col_w = (1344 - 11*16) / 12 = 97.33px; let's use exact px blocks
    # Row 1: y=128, h=238 | Tile A (6 cols=664), Tile B (3 cols=324), Tile C (3 cols=324) => 664+16+324+16+324=1344
    y1, h1 = 128, 238
    # Tile A: Dark Inverse Hero KPI
    s += [
        f'<rect x="48" y="{y1}" width="664" height="{h1}" rx="12" fill="{T["slate"]}" stroke="#1E293B" stroke-width="1.5"/>',
        f'<rect x="48" y="{y1}" width="6" height="{h1}" rx="3" fill="#38BDF8"/>',
        f'<rect x="74" y="{y1+22}" width="118" height="24" rx="12" fill="#1E293B" stroke="#334155" stroke-width="1"/>',
        f'<text x="133" y="{y1+38}" font-family="{FONT}" font-size="11" font-weight="700" fill="#38BDF8" text-anchor="middle">FY26 Q4 SNAPSHOT</text>',
        f'<text x="74" y="{y1+80}" font-family="{FONT}" font-size="14" font-weight="600" fill="#94A3B8">年度经常性收入（ARR · SaaS + AI Usage 混合）</text>',
        f'<text x="74" y="{y1+142}" font-family="{FONT}" font-size="56" font-weight="800" fill="#FFFFFF">$48.6M</text>',
        f'<rect x="310" y="{y1+108}" width="118" height="30" rx="15" fill="#064E3B" stroke="#10B981" stroke-width="1.2"/>',
        f'<text x="369" y="{y1+128}" font-family="{FONT}" font-size="13" font-weight="700" fill="#6EE7B7" text-anchor="middle">▲ +38.4% YoY</text>',
        f'<line x1="74" y1="{y1+168}" x2="686" y2="{y1+168}" stroke="#334155" stroke-width="1"/>',
    ]
    sub_kpis = [
        ("净金额留存 NDR", "124%", "+6pp"),
        ("综合毛利率 GM", "73.2%", "+2.1pp"),
        ("CAC 回收期", "11.4 mo", "-2.8 mo"),
        ("Rule of 40", "51.6", "Top 10%"),
    ]
    for i, (lbl, val, delta) in enumerate(sub_kpis):
        kx = 74 + i * 156
        s += [
            f'<text x="{kx}" y="{y1+192}" font-family="{FONT}" font-size="11" fill="#94A3B8">{esc(lbl)}</text>',
            f'<text x="{kx}" y="{y1+216}" font-family="{FONT}" font-size="19" font-weight="700" fill="#FFFFFF">{esc(val)}</text>',
            f'<text x="{kx+88}" y="{y1+215}" font-family="{FONT}" font-size="11" font-weight="600" fill="#38BDF8">{esc(delta)}</text>',
        ]

    # Tile B: Mini-Bar Trend (6Q Revenue)
    bx = 728
    s += [
        f'<rect x="{bx}" y="{y1}" width="324" height="{h1}" rx="12" fill="{T["surface"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>',
        f'<rect x="{bx}" y="{y1}" width="5" height="{h1}" rx="2.5" fill="{IND}"/>',
        f'<text x="{bx+20}" y="{y1+30}" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">季度增量趋势（$M）</text>',
        f'<text x="{bx+20}" y="{y1+50}" font-family="{FONT}" font-size="11" fill="{T["ink_muted"]}">连续 6 季度加速，AI 附加包贡献 41%</text>',
        f'<line x1="{bx+22}" y1="{y1+196}" x2="{bx+302}" y2="{y1+196}" stroke="{T["border_strong"]}" stroke-width="1.2"/>',
    ]
    bars = [("Q3'25", 28, 52), ("Q4'25", 32, 64), ("Q1'26", 36, 78), ("Q2'26", 40, 92), ("Q3'26", 44, 108), ("Q4'26", 49, 126)]
    for i, (ql, val, bh) in enumerate(bars):
        rx = bx + 28 + i * 45
        ry = y1 + 196 - bh
        col = IND if i == 5 else ("#93C5FD" if i >= 3 else "#CBD5E1")
        s += [
            f'<rect x="{rx}" y="{ry}" width="30" height="{bh}" rx="4" fill="{col}"/>',
            f'<text x="{rx+15}" y="{ry-6}" font-family="{FONT}" font-size="10" font-weight="700" fill="{T["ink"]}" text-anchor="middle">{val}</text>',
            f'<text x="{rx+15}" y="{y1+215}" font-family="{FONT}" font-size="9.5" fill="{T["ink_muted"]}" text-anchor="middle">{ql}</text>',
        ]

    # Tile C: Segment Chip Matrix
    cx = 1068
    s += [
        f'<rect x="{cx}" y="{y1}" width="324" height="{h1}" rx="12" fill="{T["surface"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>',
        f'<rect x="{cx}" y="{y1}" width="5" height="{h1}" rx="2.5" fill="{TEL}"/>',
        f'<text x="{cx+20}" y="{y1+30}" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">核心客群结构矩阵</text>',
        f'<text x="{cx+20}" y="{y1+50}" font-family="{FONT}" font-size="11" fill="{T["ink_muted"]}">按 ARR 占比与留存健康度分级</text>',
    ]
    segs = [
        ("Enterprise", "54% ARR · NDR 132%", TEL_BG, TEL_BD, TEL),
        ("Mid-Market", "31% ARR · NDR 118%", IND_BG, IND_BD, IND),
        ("SMB Self-Serve", "15% ARR · NDR 96%", AMB_BG, AMB_BD, AMB),
    ]
    for i, (name, stat, bg, bd, fg) in enumerate(segs):
        sy = y1 + 68 + i * 52
        s += [
            f'<rect x="{cx+20}" y="{sy}" width="284" height="42" rx="8" fill="{bg}" stroke="{bd}" stroke-width="1.2"/>',
            f'<circle cx="{cx+38}" cy="{sy+21}" r="5" fill="{fg}"/>',
            f'<text x="{cx+52}" y="{sy+19}" font-family="{FONT}" font-size="12" font-weight="700" fill="{T["ink"]}">{esc(name)}</text>',
            f'<text x="{cx+52}" y="{sy+34}" font-family="{FONT}" font-size="10.5" fill="{fg}">{esc(stat)}</text>',
        ]

    # Row 2: y=382, h=238 | Tile D (4 cols=437), Tile E (4 cols=438), Tile F (4 cols=437) => 437+16+438+16+437=1344
    y2, h2 = 382, 238
    # Tile D: 3-Step Action Checklist
    s += [
        f'<rect x="48" y="{y2}" width="437" height="{h2}" rx="12" fill="{T["surface"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>',
        f'<rect x="48" y="{y2}" width="5" height="{h2}" rx="2.5" fill="{IND}"/>',
        f'<text x="68" y="{y2+30}" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">下季度 3 项 P0 决策清单</text>',
        f'<text x="68" y="{y2+50}" font-family="{FONT}" font-size="11" fill="{T["ink_muted"]}">聚焦转化、毛利与续约护城河</text>',
    ]
    checks = [
        ("01", "推出 AI Seat + Token 阶梯包", "目标提升大客户 ARPU +22%", TEL),
        ("02", "推理路由切换小模型分流", "将单位 Token 成本再降 34%", IND),
        ("03", "上线高管 ROI 自动周报", "Enterprise 首年续约率稳在 95%+", PLM),
    ]
    for i, (num, title, desc, col) in enumerate(checks):
        cy = y2 + 68 + i * 52
        s += [
            f'<rect x="68" y="{cy}" width="397" height="42" rx="8" fill="{T["tint"]}" stroke="{T["border"]}" stroke-width="1"/>',
            f'<rect x="78" y="{cy+9}" width="26" height="24" rx="6" fill="{col}"/>',
            f'<text x="91" y="{cy+25}" font-family="{FONT}" font-size="11" font-weight="700" fill="#FFFFFF" text-anchor="middle">{num}</text>',
            f'<text x="114" y="{cy+19}" font-family="{FONT}" font-size="12" font-weight="700" fill="{T["ink"]}">{esc(title)}</text>',
            f'<text x="114" y="{cy+35}" font-family="{FONT}" font-size="10.5" fill="{T["ink_muted"]}">{esc(desc)}</text>',
        ]

    # Tile E: Before vs After Comparison Strip
    ex = 501
    s += [
        f'<rect x="{ex}" y="{y2}" width="438" height="{h2}" rx="12" fill="{T["surface"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>',
        f'<rect x="{ex}" y="{y2}" width="5" height="{h2}" rx="2.5" fill="{PLM}"/>',
        f'<text x="{ex+20}" y="{y2+30}" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">商业模式跃迁对照（Before vs After）</text>',
        f'<text x="{ex+20}" y="{y2+50}" font-family="{FONT}" font-size="11" fill="{T["ink_muted"]}">从纯席位售卖转向价值结果绑定</text>',
        # Before column
        f'<rect x="{ex+20}" y="{y2+68}" width="180" height="148" rx="8" fill="{SLT_BG}" stroke="{SLT_BD}" stroke-width="1"/>',
        f'<text x="{ex+110}" y="{y2+92}" font-family="{FONT}" font-size="12" font-weight="700" fill="{SLT}" text-anchor="middle">BEFORE · 纯席位</text>',
        f'<text x="{ex+34}" y="{y2+120}" font-family="{FONT}" font-size="11" fill="{T["ink_secondary"]}">• 增长受客户人数封顶</text>',
        f'<text x="{ex+34}" y="{y2+146}" font-family="{FONT}" font-size="11" fill="{T["ink_secondary"]}">• 重度 AI 调用亏损毛利</text>',
        f'<text x="{ex+34}" y="{y2+172}" font-family="{FONT}" font-size="11" fill="{T["ink_secondary"]}">• 续约谈判聚焦单价折扣</text>',
        f'<text x="{ex+34}" y="{y2+198}" font-family="{FONT}" font-size="11" font-weight="700" fill="{SLT}">NDR 上限 ~108%</text>',
        # Arrow
        f'<line x1="{ex+204}" y1="{y2+142}" x2="{ex+228}" y2="{y2+142}" stroke="{IND}" stroke-width="2.5"/>',
        arrow_head(ex + 234, y2 + 142, "right", 7, IND),
        # After column
        f'<rect x="{ex+238}" y="{y2+68}" width="180" height="148" rx="8" fill="{TEL_BG}" stroke="{TEL_BD}" stroke-width="1.2"/>',
        f'<text x="{ex+328}" y="{y2+92}" font-family="{FONT}" font-size="12" font-weight="700" fill="{TEL}" text-anchor="middle">AFTER · 混合定价</text>',
        f'<text x="{ex+252}" y="{y2+120}" font-family="{FONT}" font-size="11" fill="{T["ink"]}">• 席位保底 + 用量扩张</text>',
        f'<text x="{ex+252}" y="{y2+146}" font-family="{FONT}" font-size="11" fill="{T["ink"]}">• 边际毛利自动受控保护</text>',
        f'<text x="{ex+252}" y="{y2+172}" font-family="{FONT}" font-size="11" fill="{T["ink"]}">• 续约聚焦业务结果增量</text>',
        f'<text x="{ex+252}" y="{y2+198}" font-family="{FONT}" font-size="11" font-weight="700" fill="{TEL}">NDR 实测 124%</text>',
    ]

    # Tile F: Watchout / Action Alert Card
    fx = 955
    s += [
        f'<rect x="{fx}" y="{y2}" width="437" height="{h2}" rx="12" fill="{COR_BG}" stroke="{COR_BD}" stroke-width="1.4"/>',
        f'<rect x="{fx}" y="{y2}" width="6" height="{h2}" rx="3" fill="{COR}"/>',
        f'<rect x="{fx+20}" y="{y2+20}" width="112" height="22" rx="11" fill="{COR}"/>',
        f'<text x="{fx+76}" y="{y2+35}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">WATCHOUT 警示</text>',
        f'<text x="{fx+20}" y="{y2+68}" font-family="{FONT}" font-size="15" font-weight="700" fill="{T["ink"]}">SMB 渠道流失率偏高（14.2%）</text>',
        f'<text x="{fx+20}" y="{y2+92}" font-family="{FONT}" font-size="11.5" fill="{T["ink_secondary"]}">首月未完成首个自动化工作流的用户，90 天留存</text>',
        f'<text x="{fx+20}" y="{y2+110}" font-family="{FONT}" font-size="11.5" fill="{T["ink_secondary"]}">仅 18%，显著拖累整体回收期与销售效率。</text>',
        f'<rect x="{fx+20}" y="{y2+130}" width="397" height="82" rx="8" fill="{T["surface"]}" stroke="{COR_BD}" stroke-width="1"/>',
        f'<text x="{fx+34}" y="{y2+154}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{COR}">纠偏动作（Owner: Growth VP · Deadline: Q1 W4）</text>',
        f'<text x="{fx+34}" y="{y2+176}" font-family="{FONT}" font-size="11" fill="{T["ink_secondary"]}">1. 上线 3 分钟模板一键启动引导流</text>',
        f'<text x="{fx+34}" y="{y2+196}" font-family="{FONT}" font-size="11" fill="{T["ink_secondary"]}">2. 对 T+7 未激活租户自动触发专家诊断回访</text>',
    ]

    # Row 3: y=636, h=222 | Full-width 12-col synthesis strip with 4 Bento sub-pillars
    y3, h3 = 636, 222
    s += [
        f'<rect x="48" y="{y3}" width="1344" height="{h3}" rx="12" fill="{T["surface"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>',
        f'<rect x="48" y="{y3}" width="5" height="{h3}" rx="2.5" fill="{T["slate"]}"/>',
        f'<text x="68" y="{y3+32}" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">战略健康度四维雷达速评（Executive Scorecard）</text>',
        f'<text x="1370" y="{y3+32}" font-family="{FONT}" font-size="11" font-weight="600" fill="{T["ink_muted"]}" text-anchor="end">Bento 范式：1 屏看完「结果 → 原因 → 动作 → 风险」</text>',
    ]
    pillars = [
        ("增长动能", "92 / 100", "AI 附加包渗透率达 44%，管道覆盖 3.8×", 0.92, TEL),
        ("单位经济", "84 / 100", "推理成本优化带来毛利弹性空间", 0.84, IND),
        ("产品激活", "68 / 100", "SMB 首周 Aha 转化率仍是短板", 0.68, COR),
        ("组织杠杆", "88 / 100", "人均 ARR 升至 $340K（+21% YoY）", 0.88, PLM),
    ]
    for i, (lbl, score, desc, pct, col) in enumerate(pillars):
        px = 68 + i * 328
        pw = 308
        s += [
            f'<rect x="{px}" y="{y3+52}" width="{pw}" height="148" rx="10" fill="{T["tint"]}" stroke="{T["border"]}" stroke-width="1"/>',
            f'<text x="{px+18}" y="{y3+80}" font-family="{FONT}" font-size="13" font-weight="700" fill="{T["ink"]}">{esc(lbl)}</text>',
            f'<text x="{px+pw-18}" y="{y3+80}" font-family="{FONT}" font-size="14" font-weight="800" fill="{col}" text-anchor="end">{esc(score)}</text>',
            f'<rect x="{px+18}" y="{y3+98}" width="{pw-36}" height="14" rx="7" fill="{T["border"]}"/>',
            f'<rect x="{px+18}" y="{y3+98}" width="{int((pw-36)*pct)}" height="14" rx="7" fill="{col}"/>',
            f'<text x="{px+18}" y="{y3+136}" font-family="{FONT}" font-size="11" fill="{T["ink_secondary"]}">{esc(desc)}</text>',
            f'<text x="{px+18}" y="{y3+162}" font-family="{FONT}" font-size="10.5" font-weight="600" fill="{T["ink_muted"]}">状态：{"领先" if pct >= 0.85 else ("稳健" if pct >= 0.75 else "需干预")}</text>',
            f'<rect x="{px+18}" y="{y3+176}" width="72" height="5" rx="2.5" fill="{col}"/>',
        ]
    save_svg("177-nano-bento-executive-cheat-sheet.svg", s)


# ---------------------------------------------------------------------------
# #178 — 等距 3D 爆炸系统解剖图 (Architecture · structure)
# ---------------------------------------------------------------------------
def build_178():
    W, H = 1440, 900
    s = header(
        W, H,
        "等距 3D 爆炸系统解剖图（Isometric Exploded-View System Teardown）",
        "纯平面多边形 30° 等距三面体着色：沿垂直 Z 轴拆解 5 层 AI 基础设施平台，两侧引线精准标注职责与 SLA",
        "Architecture · #178",
    )

    cx = 720
    dx, dy = 210, 82  # isometric diamond half-width & half-height
    thickness = 22

    # Base shadow plate
    base_y = 788
    s.append(
        f'<polygon points="{cx},{base_y-dy-10} {cx+dx+22},{base_y} {cx},{base_y+dy+10} {cx-dx-22},{base_y}" fill="#E2E8F0"/>'
    )
    # Dashed central z-axis behind/through stack
    s.append(f'<line x1="{cx}" y1="150" x2="{cx}" y2="795" stroke="#94A3B8" stroke-width="1.6" stroke-dasharray="5,5"/>')

    # Bottom to top layers so upper slabs overlap cleanly
    layers = [
        {
            "y": 710, "name": "L1 · 网络与安全底座", "en": "NETWORK & ZERO-TRUST",
            "top": "#E2E8F0", "left": "#94A3B8", "right": "#475569", "accent": SLT,
            "side": "left",
            "title": "L1 网络、身份与零信任底座",
            "spec": "SPIFFE/mTLS · VPC 隔离 · WAF/DDoS",
            "kpi": "SLA 99.99% · East-West < 0.8ms",
        },
        {
            "y": 584, "name": "L2 · 存储与向量引擎", "en": "STORAGE & VECTOR DB",
            "top": "#CCFBF1", "left": "#5EEAD4", "right": "#0F8A6C", "accent": TEL,
            "side": "right",
            "title": "L2 湖仓存储与向量检索引擎",
            "spec": "HNSW 索引 · 对象存储 · 分片副本",
            "kpi": "P99 Recall@10 = 96.4% · 12ms",
        },
        {
            "y": 458, "name": "L3 · 算力与 GPU 集群", "en": "COMPUTE & GPU FABRIC",
            "top": "#FEE2E2", "left": "#FCA5A5", "right": "#D9533F", "accent": COR,
            "side": "left",
            "title": "L3 算力调度与 GPU 推理集群",
            "spec": "NVLink / RDMA · PD 分离 · KV 缓存",
            "kpi": "MFU 54% · TTFT < 180ms",
        },
        {
            "y": 332, "name": "L4 · Agent 编排与总线", "en": "AGENT ORCHESTRATION",
            "top": "#EDE9FE", "left": "#C4B5FD", "right": "#6D4DC4", "accent": PLM,
            "side": "right",
            "title": "L4 多智能体编排与 MCP 总线",
            "spec": "工作流状态机 · 上下文记忆 · 工具路由",
            "kpi": "并发 2,400 Tasks · 自动回滚",
        },
        {
            "y": 206, "name": "L5 · 交互与 API 网关", "en": "CLIENT & API GATEWAY",
            "top": "#DBEAFE", "left": "#93C5FD", "right": "#2B5CE6", "accent": IND,
            "side": "left",
            "title": "L5 终端交互与智能 API 网关",
            "spec": "SSE 流式输出 · 语义限流 · 鉴权审计",
            "kpi": "QPS 18K · Edge POP < 25ms",
        },
    ]

    for idx, ly in enumerate(layers):
        cy = ly["y"]
        th = thickness
        top_pts = f"{cx},{cy-dy} {cx+dx},{cy} {cx},{cy+dy} {cx-dx},{cy}"
        left_pts = f"{cx-dx},{cy} {cx},{cy+dy} {cx},{cy+dy+th} {cx-dx},{cy+th}"
        right_pts = f"{cx},{cy+dy} {cx+dx},{cy} {cx+dx},{cy+th} {cx},{cy+dy+th}"
        # Subtle grid lines on top diamond face
        s += [
            f'<polygon points="{left_pts}" fill="{ly["left"]}" stroke="{T["slate"]}" stroke-width="1"/>',
            f'<polygon points="{right_pts}" fill="{ly["right"]}" stroke="{T["slate"]}" stroke-width="1"/>',
            f'<polygon points="{top_pts}" fill="{ly["top"]}" stroke="{ly["accent"]}" stroke-width="1.6"/>',
            f'<line x1="{cx-dx*0.5}" y1="{cy-dy*0.5}" x2="{cx+dx*0.5}" y2="{cy+dy*0.5}" stroke="{ly["accent"]}" stroke-width="0.9" stroke-dasharray="3,3"/>',
            f'<line x1="{cx+dx*0.5}" y1="{cy-dy*0.5}" x2="{cx-dx*0.5}" y2="{cy+dy*0.5}" stroke="{ly["accent"]}" stroke-width="0.9" stroke-dasharray="3,3"/>',
            # Small central isometric module block on top
            f'<polygon points="{cx},{cy-20} {cx+46},{cy-2} {cx},{cy+16} {cx-46},{cy-2}" fill="#FFFFFF" stroke="{ly["accent"]}" stroke-width="1.2"/>',
            f'<text x="{cx}" y="{cy+2}" font-family="{FONT}" font-size="11.5" font-weight="800" fill="{T["ink"]}" text-anchor="middle">L{idx+1}</text>',
            f'<text x="{cx}" y="{cy+36}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{T["ink"]}" text-anchor="middle">{esc(ly["en"])}</text>',
        ]

        # Callout cards left or right
        if ly["side"] == "left":
            ax = cx - dx + 12
            card_x, card_w = 54, 344
            card_y = cy - 42
            elbow_x = 456
            s += [
                f'<polyline points="{ax},{cy} {elbow_x},{cy} {elbow_x},{cy} {card_x+card_w},{cy}" fill="none" stroke="{ly["accent"]}" stroke-width="1.8"/>',
                f'<circle cx="{ax}" cy="{cy}" r="4" fill="{ly["accent"]}"/>',
                f'<circle cx="{card_x+card_w}" cy="{cy}" r="3.5" fill="{ly["accent"]}"/>',
                f'<rect x="{card_x}" y="{card_y}" width="{card_w}" height="88" rx="10" fill="{T["surface"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>',
                f'<rect x="{card_x}" y="{card_y}" width="5" height="88" rx="2.5" fill="{ly["accent"]}"/>',
                f'<text x="{card_x+18}" y="{card_y+27}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{T["ink"]}">{esc(ly["title"])}</text>',
                f'<text x="{card_x+18}" y="{card_y+49}" font-family="{FONT}" font-size="11" fill="{T["ink_secondary"]}">{esc(ly["spec"])}</text>',
                f'<rect x="{card_x+18}" y="{card_y+59}" width="268" height="20" rx="10" fill="{T["tint"]}" stroke="{T["border"]}" stroke-width="0.9"/>',
                f'<text x="{card_x+30}" y="{card_y+73}" font-family="{FONT}" font-size="10.2" font-weight="700" fill="{ly["accent"]}">{esc(ly["kpi"])}</text>',
            ]
        else:
            ax = cx + dx - 12
            card_x, card_w = 1042, 344
            card_y = cy - 42
            elbow_x = 984
            s += [
                f'<polyline points="{ax},{cy} {elbow_x},{cy} {card_x},{cy}" fill="none" stroke="{ly["accent"]}" stroke-width="1.8"/>',
                f'<circle cx="{ax}" cy="{cy}" r="4" fill="{ly["accent"]}"/>',
                f'<circle cx="{card_x}" cy="{cy}" r="3.5" fill="{ly["accent"]}"/>',
                f'<rect x="{card_x}" y="{card_y}" width="{card_w}" height="88" rx="10" fill="{T["surface"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>',
                f'<rect x="{card_x}" y="{card_y}" width="5" height="88" rx="2.5" fill="{ly["accent"]}"/>',
                f'<text x="{card_x+18}" y="{card_y+27}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{T["ink"]}">{esc(ly["title"])}</text>',
                f'<text x="{card_x+18}" y="{card_y+49}" font-family="{FONT}" font-size="11" fill="{T["ink_secondary"]}">{esc(ly["spec"])}</text>',
                f'<rect x="{card_x+18}" y="{card_y+59}" width="268" height="20" rx="10" fill="{T["tint"]}" stroke="{T["border"]}" stroke-width="0.9"/>',
                f'<text x="{card_x+30}" y="{card_y+73}" font-family="{FONT}" font-size="10.2" font-weight="700" fill="{ly["accent"]}">{esc(ly["kpi"])}</text>',
            ]

    # Top Z-axis label & bottom annotation strip
    s += [
        f'<rect x="646" y="128" width="148" height="24" rx="12" fill="{T["slate"]}"/>',
        f'<text x="720" y="144" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">Z-AXIS · 爆炸拆解视图</text>',
        f'<rect x="48" y="828" width="1344" height="36" rx="8" fill="{T["tint"]}" stroke="{T["border"]}" stroke-width="1"/>',
        f'<text x="68" y="851" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{T["ink_secondary"]}">渲染规范：每层采用「浅顶面 / 中左面 / 深右面」三阶实色多边形模拟 3D 体积感，零渐变/零滤镜，飞书白板 100% 原生可拖拽编辑。</text>',
    ]
    save_svg("178-nano-isometric-exploded-teardown.svg", s)


# ---------------------------------------------------------------------------
# #179 — 元素周期表式能力分类图谱 (LLM-AI · structure)
# ---------------------------------------------------------------------------
def build_179():
    W, H = 1440, 900
    s = header(
        W, H,
        "元素周期表式能力分类图谱（Periodic Table of LLM & Agent Engineering）",
        "将 44 个高频 AI 工程核心概念按 6 大正交族编排为周期表矩阵，右上角圆点标识生产成熟度（P0 / Prod / Beta）",
        "LLM-AI · #179",
    )

    # Family legend bar
    families = [
        ("Pr", "提示与上下文", IND, IND_BG, IND_BD),
        ("Ag", "智能体编排", PLM, PLM_BG, PLM_BD),
        ("Rg", "检索与记忆", TEL, TEL_BG, TEL_BD),
        ("In", "推理与算力", COR, COR_BG, COR_BD),
        ("Ev", "评测与护栏", AMB, AMB_BG, AMB_BD),
        ("Fn", "底座与协议", SLT, SLT_BG, SLT_BD),
    ]
    s.append(f'<rect x="48" y="124" width="1344" height="44" rx="10" fill="{T["tint"]}" stroke="{T["border"]}" stroke-width="1"/>')
    for i, (_, label, fg, bg, bd) in enumerate(families):
        lx = 68 + i * 168
        s += [
            f'<rect x="{lx}" y="136" width="20" height="20" rx="5" fill="{bg}" stroke="{bd}" stroke-width="1.4"/>',
            f'<rect x="{lx}" y="136" width="4" height="20" rx="2" fill="{fg}"/>',
            f'<text x="{lx+28}" y="151" font-family="{FONT}" font-size="12" font-weight="700" fill="{T["ink"]}">{esc(label)}</text>',
        ]
    # Maturity dot legend
    for i, (ml, mc) in enumerate([("P0 必备", COR), ("Prod 稳定", TEL), ("Beta 演进", AMB)]):
        mx = 1094 + i * 96
        s += [
            f'<circle cx="{mx}" cy="146" r="5" fill="{mc}"/>',
            f'<text x="{mx+12}" y="150" font-family="{FONT}" font-size="11" font-weight="600" fill="{T["ink_secondary"]}">{ml}</text>',
        ]

    # Grid: 10 cols x 4 rows main table + 1 row foundation/runtime strip at bottom
    # x starts 48, total width=1344 -> cell_w=125, gap=10 (10*125 + 9*10 = 1340)
    cw, ch, gx, gy = 125, 108, 10, 10
    start_x, start_y = 50, 186

    # (col, row, num, sym, name, family_idx, maturity_color)
    # Use classic periodic-table negative space on top row for iconic silhouette
    cells = [
        # Row 0 (top bridges)
        (0, 0, "01", "Sy", "系统提示", 0, COR),
        (1, 0, "02", "Fs", "Few-Shot", 0, TEL),
        (8, 0, "03", "Gr", "安全护栏", 4, COR),
        (9, 0, "04", "Ex", "语义缓存", 3, TEL),
        # Row 1
        (0, 1, "05", "Ct", "上下文预算", 0, COR),
        (1, 1, "06", "Co", "思维链 CoT", 0, TEL),
        (2, 1, "07", "Pl", "规划分解", 1, COR),
        (3, 1, "08", "Rt", "模型路由", 1, COR),
        (4, 1, "09", "Em", "向量嵌入", 2, TEL),
        (5, 1, "10", "Ch", "分块策略", 2, TEL),
        (6, 1, "11", "Kv", "KV Cache", 3, COR),
        (7, 1, "12", "Pd", "PD 分离", 3, AMB),
        (8, 1, "13", "Ev", "离线评测", 4, COR),
        (9, 1, "14", "Tr", "链路追踪", 4, TEL),
        # Row 2
        (0, 2, "15", "So", "结构化输出", 0, COR),
        (1, 2, "16", "Cp", "提示压缩", 0, AMB),
        (2, 2, "17", "Ma", "多体协作", 1, AMB),
        (3, 2, "18", "Hi", "人机审批", 1, COR),
        (4, 2, "19", "Hy", "混合检索", 2, COR),
        (5, 2, "20", "Rr", "重排 Rerank", 2, TEL),
        (6, 2, "21", "Sp", "投机解码", 3, AMB),
        (7, 2, "22", "Qt", "INT4/FP8", 3, TEL),
        (8, 2, "23", "Jg", "LLM 裁判", 4, TEL),
        (9, 2, "24", "Pi", "PII 脱敏", 4, COR),
        # Row 3
        (0, 3, "25", "Cm", "上下文缓存", 0, TEL),
        (1, 3, "26", "Tm", "模板版本", 0, TEL),
        (2, 3, "27", "Sw", "群体编排", 1, AMB),
        (3, 3, "28", "Rl", "重试回滚", 1, COR),
        (4, 3, "29", "Kg", "知识图谱", 2, AMB),
        (5, 3, "30", "Mm", "三层记忆", 2, TEL),
        (6, 3, "31", "Cb", "连续批处理", 3, COR),
        (7, 3, "32", "Lo", "LoRA 适配", 3, TEL),
        (8, 3, "33", "Rt", "红队攻防", 4, AMB),
        (9, 3, "34", "Ab", "灰度实验", 4, TEL),
    ]

    # Iconic center title inside row 0 gap (cols 2..7)
    s += [
        f'<rect x="{start_x + 2*(cw+gx)}" y="{start_y}" width="{6*cw + 5*gx}" height="{ch}" rx="12" fill="{T["surface"]}" stroke="{T["border_strong"]}" stroke-width="1.3" stroke-dasharray="6,4"/>',
        f'<text x="{start_x + 5*cw + 4.5*gx}" y="{start_y + 42}" font-family="{FONT}" font-size="18" font-weight="800" fill="{T["ink"]}" text-anchor="middle">LLM ENGINEERING PERIODIC TABLE</text>',
        f'<text x="{start_x + 5*cw + 4.5*gx}" y="{start_y + 68}" font-family="{FONT}" font-size="12" fill="{T["ink_secondary"]}" text-anchor="middle">按职责正交聚类 · 10 列 × 4 主行 + 10 项底座协议（兰系扩展行）</text>',
        f'<text x="{start_x + 5*cw + 4.5*gx}" y="{start_y + 90}" font-family="{FONT}" font-size="11" font-weight="600" fill="{IND}" text-anchor="middle">建议按「P0 红点」优先补齐生产最小闭环</text>',
    ]

    def draw_cell(x, y, num, sym, name, fidx, mcol):
        _, _, fg, bg, bd = families[fidx]
        s.extend([
            f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="8" fill="{bg}" stroke="{bd}" stroke-width="1.5"/>',
            f'<text x="{x+10}" y="{y+20}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{fg}">{num}</text>',
            f'<circle cx="{x+cw-14}" cy="{y+15}" r="4.5" fill="{mcol}"/>',
            f'<text x="{x+cw/2}" y="{y+64}" font-family="{FONT}" font-size="30" font-weight="800" fill="{T["ink"]}" text-anchor="middle">{esc(sym)}</text>',
            f'<text x="{x+cw/2}" y="{y+90}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{T["ink_secondary"]}" text-anchor="middle">{esc(name)}</text>',
        ])

    for col, row, num, sym, name, fidx, mcol in cells:
        draw_cell(start_x + col * (cw + gx), start_y + row * (ch + gy), num, sym, name, fidx, mcol)

    # Separated bottom lanthanide strip: Foundation & Protocols (35..44)
    fy = start_y + 4 * (ch + gy) + 46
    s += [
        f'<line x1="50" y1="{fy-22}" x2="1390" y2="{fy-22}" stroke="{T["border_strong"]}" stroke-width="1.2" stroke-dasharray="5,4"/>',
        f'<rect x="50" y="{fy-34}" width="218" height="24" rx="12" fill="{T["slate"]}"/>',
        f'<text x="159" y="{fy-18}" font-family="{FONT}" font-size="11" font-weight="700" fill="#FFFFFF" text-anchor="middle">底座与标准协议层（Foundation）</text>',
    ]
    foundations = [
        ("35", "Mc", "MCP 协议", COR),
        ("36", "A2", "A2A 协作", AMB),
        ("37", "Ot", "OpenTel", TEL),
        ("38", "Oa", "OAuth 2.1", COR),
        ("39", "Sb", "容器沙箱", COR),
        ("40", "Vd", "向量库", TEL),
        ("41", "Rq", "消息队列", TEL),
        ("42", "Gt", "模型网关", COR),
        ("43", "Rb", "RBAC 权限", TEL),
        ("44", "Fs", "特征平台", AMB),
    ]
    for i, (num, sym, name, mcol) in enumerate(foundations):
        draw_cell(start_x + i * (cw + gx), fy, num, sym, name, 5, mcol)

    save_svg("179-nano-periodic-table-taxonomy.svg", s)


# ---------------------------------------------------------------------------
# #180 — 冰山模型：显性症状 vs 隐性根因分层剖析图 (Data-MLOps · compare_position)
# ---------------------------------------------------------------------------
def build_180():
    W, H = 1440, 900
    s = header(
        W, H,
        "冰山模型：生产级 AI 显性症状 vs 隐性根因剖析（Iceberg Atlas）",
        "水平面分割「10% 可见演示成本」与「90% 水下工程债」，四层实色深浅递进呈现隐性投入结构",
        "Data-MLOps · #180",
    )

    # Sky band (y=124..286) and 4 stepped solid-fill ocean depth bands (zero opacity/gradients)
    bands = [
        (124, 162, "#F0F9FF", "水面之上 · 10% 显性成本"),
        (286, 140, "#E0F2FE", "浅水层 · 20% 数据与特征"),
        (426, 140, "#BAE6FD", "中水层 · 25% 评测与监控"),
        (566, 140, "#1E3A5F", "深水层 · 25% 治理与合规"),
        (706, 152, "#0F172A", "海沟层 · 20% 架构与组织债"),
    ]
    for by, bh, col, _ in bands:
        s.append(f'<rect x="32" y="{by}" width="{W-64}" height="{bh}" fill="{col}"/>')

    # Crisp waterline datum
    s.append(f'<line x1="32" y1="286" x2="{W-32}" y2="286" stroke="#0284C7" stroke-width="3"/>')
    s.append(f'<rect x="48" y="274" width="150" height="24" rx="12" fill="#0284C7"/>')
    s.append(f'<text x="123" y="290" font-family="{FONT}" font-size="11" font-weight="700" fill="#FFFFFF" text-anchor="middle">WATERLINE · 水平面</text>')

    # Left vertical depth/share ruler
    ruler_x = 112
    s.append(f'<line x1="{ruler_x}" y1="150" x2="{ruler_x}" y2="836" stroke="#64748B" stroke-width="2"/>')
    ticks = [(205, "0–10%", "#0F172A"), (356, "10–30%", "#0F172A"), (496, "30–55%", "#0F172A"), (636, "55–80%", "#E2E8F0"), (782, "80–100%", "#E2E8F0")]
    for ty, lbl, tc in ticks:
        s += [
            f'<line x1="{ruler_x-8}" y1="{ty}" x2="{ruler_x+8}" y2="{ty}" stroke="{tc}" stroke-width="2"/>',
            f'<text x="{ruler_x-14}" y="{ty+4}" font-family="{FONT}" font-size="11" font-weight="700" fill="{tc}" text-anchor="end">{lbl}</text>',
        ]

    # Stylized faceted geometric iceberg (pure solid polygons, zero opacity)
    # Above water peak
    s += [
        '<polygon points="460,152 385,286 460,286" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>',
        '<polygon points="460,152 548,286 460,286" fill="#E2E8F0" stroke="#CBD5E1" stroke-width="1"/>',
        '<polygon points="460,152 418,225 460,248" fill="#F8FAFC"/>',
        '<text x="464" y="256" font-family="PingFang SC, sans-serif" font-size="18" font-weight="800" fill="#0F172A" text-anchor="middle">10%</text>',
        # Below water expanding massive body
        '<polygon points="385,286 248,426 460,426 460,286" fill="#F8FAFC"/>',
        '<polygon points="460,286 460,426 672,426 548,286" fill="#CBD5E1"/>',
        '<polygon points="248,426 208,566 460,566 460,426" fill="#E2E8F0"/>',
        '<polygon points="460,426 460,566 708,566 672,426" fill="#94A3B8"/>',
        '<polygon points="208,566 276,706 460,706 460,566" fill="#CBD5E1"/>',
        '<polygon points="460,566 460,706 646,706 708,566" fill="#64748B"/>',
        '<polygon points="276,706 460,838 460,706" fill="#94A3B8"/>',
        '<polygon points="460,706 460,838 646,706" fill="#475569"/>',
        # Iceberg inner facet highlights
        '<polygon points="385,286 460,360 315,426" fill="#FFFFFF"/>',
        '<polygon points="276,706 378,762 460,706" fill="#CBD5E1"/>',
        '<text x="460" y="512" font-family="PingFang SC, sans-serif" font-size="34" font-weight="800" fill="#0F172A" text-anchor="middle">90%</text>',
        '<text x="460" y="542" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#334155" text-anchor="middle">隐性生产工程债</text>',
    ]

    # Right-side aligned callout cards per stratum
    cards = [
        (146, 118, COR, "显性症状（水面之上 · 10%）", "Demo 惊艳、提示词调优、前端聊天气泡与模型 API 调用费用。", "误区：高估模型能力本身，低估上线后的持续运维成本。", False),
        (304, 104, AMB, "浅水层 · 数据漂移与特征一致性（20%）", "Schema 静默变更、脏数据注入、训练/线上特征穿越（Leakage）。", "对策：Point-in-Time 特征平台 + 入库数据契约强校验。", False),
        (444, 104, IND, "中水层 · 评测盲区与线上可观测（25%）", "幻觉回归无感知、Prompt 改动引发隐蔽退化、长尾延迟失控。", "对策：黄金评测集 CI 门禁 + OpenTelemetry Span 全链路追踪。", False),
        (584, 104, TEL, "深水层 · 安全护栏、权限与合规（25%）", "PII 泄漏、提示注入越权、多租户向量库隔离失效、审计缺失。", "对策：OAuth 2.1 / ReBAC 权限过滤 + 输入输出双向 Guardrails。", True),
        (724, 114, PLM, "海沟层 · 架构耦合与组织债（20%）", "无模型路由锁定单厂商、缺乏自动回滚、业务与算法团队目标割裂。", "对策：统一模型网关解耦 + AI 平台团队产品化赋能闭环。", True),
    ]
    for cy, ch, acc, title, desc, fix, dark_bg in cards:
        line_c = "#93C5FD" if dark_bg else acc
        anchor_x = 520 if cy < 250 else (640 if cy < 420 else (690 if cy < 560 else 650))
        mid_y = cy + ch / 2
        s += [
            f'<line x1="{anchor_x}" y1="{mid_y}" x2="764" y2="{mid_y}" stroke="{line_c}" stroke-width="1.8" stroke-dasharray="4,3"/>',
            f'<circle cx="{anchor_x}" cy="{mid_y}" r="4" fill="{line_c}"/>',
            f'<rect x="764" y="{cy}" width="628" height="{ch}" rx="10" fill="{T["surface"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>',
            f'<rect x="764" y="{cy}" width="6" height="{ch}" rx="3" fill="{acc}"/>',
            f'<text x="786" y="{cy+28}" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{T["ink"]}">{esc(title)}</text>',
            f'<text x="786" y="{cy+54}" font-family="{FONT}" font-size="11.5" fill="{T["ink_secondary"]}">{esc(desc)}</text>',
            f'<rect x="786" y="{cy+68}" width="584" height="26" rx="6" fill="{T["tint"]}"/>',
            f'<text x="798" y="{cy+85}" font-family="{FONT}" font-size="11" font-weight="700" fill="{acc}">{esc(fix)}</text>',
        ]

    save_svg("180-nano-iceberg-hidden-depth.svg", s)


# ---------------------------------------------------------------------------
# #181 — Economist / FT 社论级数据海报 (Strategy · compare_position)
# ---------------------------------------------------------------------------
def build_181():
    W, H = 1440, 900
    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        # Warm newspaper paper canvas
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="12" fill="{T["canvas"]}"/>',
        f'<rect x="16" y="16" width="{W-32}" height="{H-32}" rx="8" fill="{T["surface"]}" stroke="{T["border"]}" stroke-width="1.5"/>',
        # Signature Economist red top masthead bar
        f'<rect x="16" y="16" width="{W-32}" height="8" fill="#DC2626"/>',
        f'<rect x="48" y="38" width="136" height="24" fill="#DC2626"/>',
        f'<text x="116" y="55" font-family="{FONT}" font-size="12" font-weight="800" fill="#FFFFFF" text-anchor="middle">DATA BRIEFING</text>',
        f'<text x="200" y="55" font-family="{FONT}" font-size="12" font-weight="700" fill="{T["ink_muted"]}">STRATEGY · ENTERPRISE AI ECONOMICS · 2022–2027E</text>',
        f'<text x="1392" y="55" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{T["ink_muted"]}" text-anchor="end">Strategy · #181</text>',
        # Thesis headline + deck subtitle
        f'<text x="48" y="106" font-family="{FONT}" font-size="31" font-weight="800" fill="{T["slate"]}">推理成本三年暴跌 92%，企业软件利润池正向「结果编排层」迁移</text>',
        f'<text x="48" y="136" font-family="{FONT}" font-size="15" fill="{T["ink_secondary"]}">单位 Token 价格指数 vs 高价值工作流编排毛利率对照（2022 = 100 基准指数）</text>',
        f'<line x1="48" y1="154" x2="1392" y2="154" stroke="{T["slate"]}" stroke-width="2"/>',
    ]

    # Left column (65%): x=48..912, y=184..740 — Hero multi-series line chart with shaded inflection band
    cx0, cy0, cw, ch = 96, 224, 755, 460
    s += [
        f'<text x="48" y="192" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">基准指数走势（2022 = 100 · 对话式/Agent 场景）</text>',
        # Shaded inflection band 2025-2027E
        f'<rect x="{cx0 + 453}" y="{cy0}" width="302" height="{ch}" fill="#F1F5F9"/>',
        f'<text x="{cx0 + 604}" y="{cy0 + 22}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{SLT}" text-anchor="middle">2025–2027E 商业化拐点区</text>',
    ]
    # Gridlines & Y labels
    y_vals = [140, 120, 100, 80, 60, 40, 20, 0]
    for i, yv in enumerate(y_vals):
        gy = cy0 + i * (ch / 7)
        sw = "1.8" if yv == 0 else "1"
        sc = T["slate"] if yv == 0 else T["border"]
        s += [
            f'<line x1="{cx0}" y1="{gy:.1f}" x2="{cx0+cw}" y2="{gy:.1f}" stroke="{sc}" stroke-width="{sw}"/>',
            f'<text x="{cx0-12}" y="{gy+4:.1f}" font-family="{FONT}" font-size="11" font-weight="600" fill="{T["ink_muted"]}" text-anchor="end">{yv}</text>',
        ]

    years = ["2022", "2023", "2024", "2025", "2026E", "2027E"]
    xs = [cx0 + i * (cw / 5) for i in range(6)]
    for x, yr in zip(xs, years):
        s.append(f'<text x="{x:.1f}" y="{cy0+ch+24}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{T["ink_secondary"]}" text-anchor="middle">{yr}</text>')

    def val_y(v):
        return cy0 + (140 - v) / 140 * ch

    series = [
        ("编排毛利", [54, 62, 74, 92, 114, 132], "#DC2626", 3.5, "132"),
        ("传统 SaaS", [100, 103, 105, 104, 102, 101], T["slate"], 2.8, "101"),
        ("推理成本", [100, 46, 22, 11, 8, 6], "#0284C7", 3.2, "6"),
    ]
    for name, vals, col, sw, end_lbl in series:
        pts = " ".join(f"{x:.1f},{val_y(v):.1f}" for x, v in zip(xs, vals))
        s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{sw}"/>')
        for x, v in zip(xs, vals):
            s.append(f'<circle cx="{x:.1f}" cy="{val_y(v):.1f}" r="4.5" fill="{col}" stroke="#FFFFFF" stroke-width="1.5"/>')
        # Direct end-of-line label (no legend box!)
        ey = val_y(vals[-1])
        s.append(f'<text x="{xs[-1]+10:.1f}" y="{ey+4:.1f}" font-family="{FONT}" font-size="11.5" font-weight="800" fill="{col}">{end_lbl} · {esc(name)}</text>')

    # Callout annotation inside chart
    s += [
        f'<line x1="{xs[3]:.1f}" y1="{val_y(92):.1f}" x2="{xs[3]:.1f}" y2="{val_y(11):.1f}" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="4,3"/>',
        f'<rect x="{xs[2]+10:.1f}" y="{val_y(66):.1f}" width="174" height="44" rx="6" fill="#FFFFFF" stroke="{T["border_strong"]}" stroke-width="1"/>',
        f'<text x="{xs[2]+20:.1f}" y="{val_y(66)+18:.1f}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#DC2626">2025 剪刀差反超</text>',
        f'<text x="{xs[2]+20:.1f}" y="{val_y(66)+34:.1f}" font-family="{FONT}" font-size="10" fill="{T["ink_secondary"]}">推理成本降至 11%，应用毛利扩张</text>',
    ]

    # Right column (35%): x=964..1392 — Pull-quote hero stat + ranked horizontal breakdown
    rx = 980
    rw = 412
    s += [
        f'<line x1="956" y1="178" x2="956" y2="718" stroke="{T["border"]}" stroke-width="1.5"/>',
        # Pull-quote hero stat tile
        f'<rect x="{rx}" y="186" width="{rw}" height="184" fill="{T["tint"]}"/>',
        f'<rect x="{rx}" y="186" width="6" height="184" fill="#DC2626"/>',
        f'<text x="{rx+24}" y="220" font-family="{FONT}" font-size="12" font-weight="700" fill="#DC2626">核心判断 · THE THESIS</text>',
        f'<text x="{rx+24}" y="278" font-family="{FONT}" font-size="52" font-weight="800" fill="{T["slate"]}">-92%</text>',
        f'<text x="{rx+24}" y="310" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{T["ink"]}">三年内每百万 Token 等效推理成本降幅</text>',
        f'<text x="{rx+24}" y="336" font-family="{FONT}" font-size="11.5" fill="{T["ink_secondary"]}">“模型层走向公用事业化，真正具备定价权的是</text>',
        f'<text x="{rx+24}" y="354" font-family="{FONT}" font-size="11.5" fill="{T["ink_secondary"]}">握有私有工作流与评测闭环的应用编排层。”</text>',
        # Ranked horizontal breakdown bars
        f'<text x="{rx}" y="414" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">2027E 企业 AI 利润池份额预测</text>',
        f'<text x="{rx}" y="434" font-family="{FONT}" font-size="11" fill="{T["ink_muted"]}">按技术栈分层毛利总额占比（合计 100%）</text>',
    ]
    ranks = [
        ("行业工作流 / Agent 应用层", "38%", 0.38, "#DC2626"),
        ("私有数据与上下文平台", "26%", 0.26, T["slate"]),
        ("算力基础设施与推理加速", "21%", 0.21, "#0284C7"),
        ("通用基础大模型 API", "15%", 0.15, "#94A3B8"),
    ]
    for i, (lbl, pct_txt, pct, col) in enumerate(ranks):
        by = 456 + i * 64
        bar_max = rw - 54
        s += [
            f'<text x="{rx}" y="{by+16}" font-family="{FONT}" font-size="12" font-weight="700" fill="{T["ink"]}">{esc(lbl)}</text>',
            f'<text x="{rx+rw}" y="{by+16}" font-family="{FONT}" font-size="13" font-weight="800" fill="{col}" text-anchor="end">{pct_txt}</text>',
            f'<rect x="{rx}" y="{by+26}" width="{rw}" height="18" rx="4" fill="{T["tint"]}"/>',
            f'<rect x="{rx}" y="{by+26}" width="{int(rw * pct / 0.42)}" height="18" rx="4" fill="{col}"/>',
        ]

    # Bottom editorial footer strip
    s += [
        f'<line x1="48" y1="742" x2="1392" y2="742" stroke="{T["slate"]}" stroke-width="1.5"/>',
        f'<rect x="48" y="762" width="1344" height="90" rx="8" fill="{T["tint"]}" stroke="{T["border"]}" stroke-width="1"/>',
        f'<rect x="48" y="762" width="5" height="90" rx="2.5" fill="{T["slate"]}"/>',
        f'<text x="72" y="790" font-family="{FONT}" font-size="12" font-weight="800" fill="{T["slate"]}">TAKEAWAY · 战略启示</text>',
        f'<text x="72" y="814" font-family="{FONT}" font-size="12" fill="{T["ink_secondary"]}">1. 避免在通用基座模型上做重资产同质化竞争，优先投资行业数据闭环与 MCP 工具生态；</text>',
        f'<text x="72" y="834" font-family="{FONT}" font-size="12" fill="{T["ink_secondary"]}">2. 将定价锚点从 Seat 席位切换为「基础平台费 + 业务结果计量」，享受推理成本下降带来的毛利红利。</text>',
        f'<text x="1370" y="834" font-family="{FONT}" font-size="10.5" font-weight="600" fill="{T["ink_muted"]}" text-anchor="end">数据口径：公开基准与内部测算综合指数（脱敏）</text>',
    ]
    save_svg("181-nano-economist-editorial-poster.svg", s)


# ---------------------------------------------------------------------------
# #182 — 六格漫画分镜 / 视觉笔记叙事板 (Management · flow)
# ---------------------------------------------------------------------------
def build_182():
    W, H = 1440, 900
    s = header(
        W, H,
        "六格漫画分镜 / 视觉笔记叙事板（Sketchnote Comic Storyboard）",
        "3×2 蛇形阅读分镜：将枯燥的事故复盘 / 变革管理手册转化为「编号 + 几何简笔 + 对话气泡」高记忆故事板",
        "Management · #182",
    )

    pw, ph = 416, 304
    gx, gy = 48, 34
    start_x, start_y = 48, 134

    panels = [
        ("01", "深夜告警爆发", "P0 支付网关错误率飙至 18%", "“又双叒叕是发版后半夜报警！”", COR_BG, COR, "alert"),
        ("02", "止血优先于排因", "ICS 指挥官立即冻结发布并回滚", "“先恢复流量，复盘明天再开！”", AMB_BG, AMB, "stop"),
        ("03", "无指责事实复盘", "拉通时间线与 Span 关键路径", "“对事不对人，把盲区画出来。”", IND_BG, IND, "timeline"),
        ("04", "定位根因与缺口", "发现配置变更绕过金丝雀门禁", "“原来缺少 1% 灰度自动熔断。”", PLM_BG, PLM, "search"),
        ("05", "固化护栏与自动化", "补齐 GitOps 门禁与 SLO 告警", "“让系统自己拦住同类故障！”", TEL_BG, TEL, "shield"),
        ("06", "飞轮沉淀进组织", "更新 Runbook 并同步新同学演练", "“每一次故障都换来更强韧性。”", TEL_BG, TEL, "loop"),
    ]

    # Snake reading grid positions: row 0 L->R (0,1,2), row 1 R->L? Standard comic 3x2 L->R with crisp return connector
    positions = [
        (start_x + 0 * (pw + gx), start_y),
        (start_x + 1 * (pw + gx), start_y),
        (start_x + 2 * (pw + gx), start_y),
        (start_x + 0 * (pw + gx), start_y + ph + gy),
        (start_x + 1 * (pw + gx), start_y + ph + gy),
        (start_x + 2 * (pw + gx), start_y + ph + gy),
    ]

    def draw_doodle(kind, x, y, col):
        cx, cy = x + pw / 2, y + 144
        if kind == "alert":
            return [
                f'<polygon points="{cx},{cy-42} {cx+46},{cy+30} {cx-46},{cy+30}" fill="{COR_BG}" stroke="{COR}" stroke-width="3"/>',
                f'<line x1="{cx}" y1="{cy-16}" x2="{cx}" y2="{cy+8}" stroke="{COR}" stroke-width="4"/>',
                f'<circle cx="{cx}" cy="{cy+20}" r="3.5" fill="{COR}"/>',
            ]
        if kind == "stop":
            return [
                f'<circle cx="{cx}" cy="{cy-4}" r="38" fill="{AMB_BG}" stroke="{AMB}" stroke-width="3"/>',
                f'<rect x="{cx-16}" y="{cy-20}" width="11" height="32" rx="3" fill="{AMB}"/>',
                f'<rect x="{cx+5}" y="{cy-20}" width="11" height="32" rx="3" fill="{AMB}"/>',
            ]
        if kind == "timeline":
            return [
                f'<line x1="{cx-90}" y1="{cy+6}" x2="{cx+90}" y2="{cy+6}" stroke="{IND}" stroke-width="3"/>',
                f'<circle cx="{cx-65}" cy="{cy+6}" r="7" fill="{IND}"/>',
                f'<circle cx="{cx}" cy="{cy+6}" r="7" fill="{COR}"/>',
                f'<circle cx="{cx+65}" cy="{cy+6}" r="7" fill="{TEL}"/>',
                f'<rect x="{cx-86}" y="{cy-28}" width="44" height="20" rx="5" fill="{IND_BG}" stroke="{IND}" stroke-width="1.4"/>',
                f'<rect x="{cx-22}" y="{cy-38}" width="44" height="28" rx="5" fill="{COR_BG}" stroke="{COR}" stroke-width="1.4"/>',
                f'<rect x="{cx+43}" y="{cy-28}" width="44" height="20" rx="5" fill="{TEL_BG}" stroke="{TEL}" stroke-width="1.4"/>',
            ]
        if kind == "search":
            return [
                f'<circle cx="{cx-8}" cy="{cy-10}" r="28" fill="{PLM_BG}" stroke="{PLM}" stroke-width="3.5"/>',
                f'<line x1="{cx+12}" y1="{cy+10}" x2="{cx+38}" y2="{cy+36}" stroke="{PLM}" stroke-width="5"/>',
                f'<rect x="{cx-22}" y="{cy-22}" width="28" height="22" rx="3" fill="#FFFFFF" stroke="{PLM}" stroke-width="1.5"/>',
                f'<line x1="{cx-16}" y1="{cy-12}" x2="{cx}" y2="{cy-12}" stroke="{COR}" stroke-width="2.5"/>',
            ]
        if kind == "shield":
            return [
                f'<polygon points="{cx},{cy-40} {cx+38},{cy-24} {cx+30},{cy+16} {cx},{cy+38} {cx-30},{cy+16} {cx-38},{cy-24}" fill="{TEL_BG}" stroke="{TEL}" stroke-width="3"/>',
                f'<polyline points="{cx-14},{cy} {cx-2},{cy+12} {cx+18},{cy-12}" fill="none" stroke="{TEL}" stroke-width="4"/>',
            ]
        # loop
        return [
            f'<circle cx="{cx}" cy="{cy-4}" r="34" fill="none" stroke="{TEL}" stroke-width="3.5" stroke-dasharray="14,6"/>',
            arrow_head(cx + 34, cy - 2, "down", 9, TEL),
            arrow_head(cx - 34, cy - 6, "up", 9, TEL),
            f'<text x="{cx}" y="{cy+2}" font-family="{FONT}" font-size="13" font-weight="800" fill="{TEL}" text-anchor="middle">MTTR ↓</text>',
        ]

    for i, ((px, py), (num, title, desc, quote, qbg, acc, kind)) in enumerate(zip(positions, panels)):
        s += [
            # Bold comic panel frame
            f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="{T["surface"]}" stroke="{T["slate"]}" stroke-width="2.2"/>',
            # Dark numbered badge
            f'<rect x="{px+16}" y="{py+16}" width="40" height="28" rx="6" fill="{T["slate"]}"/>',
            f'<text x="{px+36}" y="{py+35}" font-family="{FONT}" font-size="13" font-weight="800" fill="#FFFFFF" text-anchor="middle">{num}</text>',
            f'<text x="{px+68}" y="{py+35}" font-family="{FONT}" font-size="16" font-weight="800" fill="{T["ink"]}">{esc(title)}</text>',
            f'<text x="{px+18}" y="{py+62}" font-family="{FONT}" font-size="11.5" fill="{T["ink_secondary"]}">{esc(desc)}</text>',
        ]
        s += draw_doodle(kind, px, py, acc)
        # Speech / callout bubble with polygon tail
        bx, by, bw, bh = px + 26, py + 218, pw - 52, 62
        s += [
            f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="10" fill="{qbg}" stroke="{acc}" stroke-width="1.5"/>',
            f'<polygon points="{px+pw/2-8},{by} {px+pw/2},{by-12} {px+pw/2+8},{by}" fill="{qbg}" stroke="{acc}" stroke-width="1.5"/>',
            f'<line x1="{px+pw/2-7}" y1="{by}" x2="{px+pw/2+7}" y2="{by}" stroke="{qbg}" stroke-width="2.5"/>',
            f'<text x="{px+pw/2}" y="{by+36}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{T["ink"]}" text-anchor="middle">{esc(quote)}</text>',
        ]

    # Connectors between comic panels (0->1, 1->2, 2->3 wrap, 3->4, 4->5)
    for (x1, y1), (x2, y2) in [(positions[0], positions[1]), (positions[1], positions[2]), (positions[3], positions[4]), (positions[4], positions[5])]:
        s += [
            f'<line x1="{x1+pw+4}" y1="{y1+ph/2}" x2="{x2-10}" y2="{y2+ph/2}" stroke="{T["slate"]}" stroke-width="3"/>',
            arrow_head(x2 - 3, y2 + ph / 2, "right", 9, T["slate"]),
        ]
    # Wrap connector 2 -> 3 through the horizontal gutter
    gutter_y = start_y + ph + gy / 2
    s += [
        f'<polyline points="{positions[2][0]+pw/2},{positions[2][1]+ph+3} {positions[2][0]+pw/2},{gutter_y} {positions[3][0]+pw/2},{gutter_y} {positions[3][0]+pw/2},{positions[3][1]-9}" fill="none" stroke="{T["slate"]}" stroke-width="2.6" stroke-dasharray="6,4"/>',
        arrow_head(positions[3][0] + pw / 2, positions[3][1] - 2, "down", 9, T["slate"]),
    ]

    # Bottom TL;DR banner strip
    s += [
        f'<rect x="48" y="802" width="1344" height="60" rx="10" fill="{T["slate"]}"/>',
        f'<rect x="48" y="802" width="7" height="60" rx="3.5" fill="#38BDF8"/>',
        f'<rect x="74" y="818" width="68" height="28" rx="6" fill="#38BDF8"/>',
        f'<text x="108" y="837" font-family="{FONT}" font-size="12.5" font-weight="800" fill="{T["slate"]}" text-anchor="middle">TL;DR</text>',
        f'<text x="160" y="837" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF">好复盘不是写检讨书，而是把一次偶然故障转化为永久生效的自动化护栏与组织肌肉记忆。</text>',
    ]
    save_svg("182-nano-sketchnote-storyboard-explainer.svg", s)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    build_177()
    build_178()
    build_179()
    build_180()
    build_181()
    build_182()
    print("CH18 GENERATION COMPLETE (6 SVGs: #177-#182)")


if __name__ == "__main__":
    main()
