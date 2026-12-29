#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 5 Consulting & Market Report SVGs (#116-#120) in Design System v2:
  116: McKinsey Marimekko Variable-Width Market Share Chart
  117: Gartner Magic Quadrant x Hype Cycle Dual Panel
  118: Cohort Retention Heatmap x LTV/CAC Payback Curves
  119: Boardroom ARR Bridge Waterfall Chart (NDR 118%)
  120: Price-Value Competitive Positioning Bubble Map + Fair-Value Line
"""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from design_tokens import TOKENS, FORBIDDEN_SVG_TAGS

OUT_DIR = ROOT / "sources"
FONT = "PingFang SC, -apple-system, BlinkMacSystemFont, Helvetica Neue, sans-serif"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def header(W, H, title, subtitle, badge):
    t = TOKENS
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="16" fill="{t["canvas"]}"/>',
        f'<rect x="16" y="16" width="{W-32}" height="{H-32}" rx="14" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5"/>',
        f'<rect x="16" y="16" width="{W-32}" height="92" rx="14" fill="{t["slate"]}"/>',
        f'<rect x="16" y="72" width="{W-32}" height="36" fill="{t["slate"]}"/>',
        f'<text x="52" y="57" font-family="{FONT}" font-size="24" font-weight="700" fill="#FFFFFF">{esc(title)}</text>',
        f'<text x="52" y="85" font-family="{FONT}" font-size="13" fill="#CBD5E1">{esc(subtitle)}</text>',
        f'<rect x="{W-252}" y="44" width="200" height="34" rx="17" fill="#1E293B" stroke="#475569" stroke-width="1.2"/>',
        f'<text x="{W-152}" y="66" font-family="{FONT}" font-size="12" font-weight="600" fill="#93C5FD" text-anchor="middle">{esc(badge)}</text>',
    ]


def arrow_h(x1, x2, y, color, sw=1.8, size=7):
    if x2 > x1:
        poly = f"{x2},{y} {x2-size},{y-size*0.65} {x2-size},{y+size*0.65}"
        return f'<line x1="{x1}" y1="{y}" x2="{x2-size+1}" y2="{y}" stroke="{color}" stroke-width="{sw}"/><polygon points="{poly}" fill="{color}"/>'
    poly = f"{x2},{y} {x2+size},{y-size*0.65} {x2+size},{y+size*0.65}"
    return f'<line x1="{x1}" y1="{y}" x2="{x2+size-1}" y2="{y}" stroke="{color}" stroke-width="{sw}"/><polygon points="{poly}" fill="{color}"/>'


def arrow_v(x, y1, y2, color, sw=1.8, size=6.5):
    if y2 > y1:
        poly = f"{x},{y2} {x-size*0.65},{y2-size} {x+size*0.65},{y2-size}"
        return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-size+1}" stroke="{color}" stroke-width="{sw}"/><polygon points="{poly}" fill="{color}"/>'
    poly = f"{x},{y2} {x-size*0.65},{y2+size} {x+size*0.65},{y2+size}"
    return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2+size-1}" stroke="{color}" stroke-width="{sw}"/><polygon points="{poly}" fill="{color}"/>'


def gen_116_marimekko() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "McKinsey Marimekko · 不等宽市场份额全景图（全球 $48.0B）",
        "柱宽 = 区域市场规模占比 · 柱高 = 品牌内部份额 · 一张图同时回答“市场在哪、谁是龙头、增长空间有多大”",
        "市场报告招牌图 · 1/10",
    )

    regions = [
        ("北美 North America", "$20.2B · 42%", 0.42, [0.38, 0.24, 0.20, 0.18]),
        ("欧洲 Europe", "$12.5B · 26%", 0.26, [0.32, 0.18, 0.28, 0.22]),
        ("亚太 APAC", "$10.5B · 22%", 0.22, [0.22, 0.30, 0.18, 0.30]),
        ("拉美 LATAM", "$4.8B · 10%", 0.10, [0.16, 0.14, 0.22, 0.48]),
    ]
    brands = [
        ("龙头 A", t["navy"], "#FFFFFF"),
        ("本品（挑战者）", t["indigo"]["fg"], "#FFFFFF"),
        ("竞品 B", t["teal"]["fg"], "#FFFFFF"),
        ("长尾分散玩家", t["tint"], t["ink_secondary"]),
    ]

    px, py, pw, ph = 92, 178, 860, 468
    # Y-axis percentage ticks
    for pct in (0, 25, 50, 75, 100):
        yy = py + ph * (1 - pct / 100.0)
        L.append(f'<line x1="{px-6}" y1="{yy}" x2="{px+pw}" y2="{yy}" stroke="{t["border"]}" stroke-width="1" stroke-dasharray="4,4"/>')
        L.append(f'<text x="{px-14}" y="{yy+4}" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="end">{pct}%</text>')

    gap = 6
    usable_w = pw - gap * (len(regions) - 1)
    cur_x = px
    for rname, rmeta, rshare, vals in regions:
        cw = usable_w * rshare
        L.append(f'<text x="{cur_x+cw/2}" y="{py-26}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(rname)}</text>')
        L.append(f'<text x="{cur_x+cw/2}" y="{py-8}" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="middle">{esc(rmeta)}</text>')
        cur_y = py
        for bi, val in enumerate(vals):
            ch = ph * val
            bname, bfill, bfg = brands[bi]
            L.append(f'<rect x="{cur_x}" y="{cur_y}" width="{cw}" height="{ch}" rx="3" fill="{bfill}" stroke="#FFFFFF" stroke-width="2"/>')
            if ch >= 36 and cw >= 62:
                L.append(f'<text x="{cur_x+cw/2}" y="{cur_y+ch/2+4}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{bfg}" text-anchor="middle">{int(val*100)}%</text>')
            cur_y += ch
        cur_x += cw + gap

    # Legend below plot
    lx0 = px
    for bi, (bname, bfill, _) in enumerate(brands):
        lx = lx0 + bi * 214
        L.append(f'<rect x="{lx}" y="676" width="18" height="18" rx="4" fill="{bfill}" stroke="{t["border_strong"]}" stroke-width="1"/>')
        L.append(f'<text x="{lx+26}" y="690" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["ink"]}">{esc(bname)}</text>')

    # Right Insight Sidebar
    sx, sw = 986, 362
    L.append(f'<rect x="{sx}" y="152" width="{sw}" height="548" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="{sx+24}" y="188" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["ink"]}">核心市场洞察与打法</text>')
    cards = [
        ("CR3 集中度：69%", "北美 / 欧洲高度集中，龙头 A 稳居第一；必须靠差异化场景而非低价切入。", t["navy"]),
        ("本品主战场：亚太 30%", "在增速最快的 APAC 已超越龙头 A，成为区域 No.1，需加速筑高渠道壁垒。", t["indigo"]),
        ("蓝海机会：拉美长尾 48%", "无绝对霸主、碎片化严重，适合通过标准 SaaS + 本地伙伴快速收割。", t["teal"]),
    ]
    for i, (ct, cd, col) in enumerate(cards):
        cy = 216 + i * 140
        L.append(f'<rect x="{sx+20}" y="{cy}" width="{sw-40}" height="122" rx="10" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
        L.append(f'<rect x="{sx+20}" y="{cy}" width="5" height="122" rx="2.5" fill="{col}"/>')
        L.append(f'<text x="{sx+40}" y="{cy+34}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{col}">{esc(ct)}</text>')
        l1, l2 = cd[:18], cd[18:]
        L.append(f'<text x="{sx+40}" y="{cy+66}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(l1)}</text>')
        L.append(f'<text x="{sx+40}" y="{cy+90}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(l2)}</text>')

    L.append(f'<rect x="52" y="726" width="1296" height="44" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="753" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">结论：未来 12 个月资源权重建议 — 亚太守擂 (40%) · 北美攻坚 (35%) · 拉美生态扩张 (15%) · 欧洲维持 (10%)。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_117_gartner() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "Gartner 魔力象限 (Magic Quadrant) × 技术成熟度曲线 (Hype Cycle)",
        "左侧评估厂商当前执行力与愿景完整度（含 2 年跃迁箭头），右侧定位关键 AI 技术所处的炒作/成熟周期",
        "市场报告招牌图 · 2/10",
    )

    # LEFT: Magic Quadrant
    L.append(f'<rect x="52" y="136" width="600" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="352" y="168" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">A. Magic Quadrant 魔力象限</text>')
    qx, qy, qw, qh = 104, 198, 500, 444
    L.append(f'<rect x="{qx}" y="{qy}" width="{qw}" height="{qh}" fill="{t["surface"]}" stroke="{t["border_strong"]}" stroke-width="1.5"/>')
    L.append(f'<line x1="{qx+qw/2}" y1="{qy}" x2="{qx+qw/2}" y2="{qy+qh}" stroke="{t["border_strong"]}" stroke-width="1.4" stroke-dasharray="5,4"/>')
    L.append(f'<line x1="{qx}" y1="{qy+qh/2}" x2="{qx+qw}" y2="{qy+qh/2}" stroke="{t["border_strong"]}" stroke-width="1.4" stroke-dasharray="5,4"/>')

    # Quadrant labels
    for tx, ty, lbl, col in [
        (qx+16, qy+26, "挑战者 Challengers", t["amber"]["fg"]),
        (qx+qw-16, qy+26, "领导者 Leaders", t["indigo"]["fg"]),
        (qx+16, qy+qh-14, "特定领域 Niche Players", t["ink_muted"]),
        (qx+qw-16, qy+qh-14, "有远见者 Visionaries", t["teal"]["fg"]),
    ]:
        anch = "end" if tx > qx + qw/2 else "start"
        L.append(f'<text x="{tx}" y="{ty}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{col}" text-anchor="{anch}">{lbl}</text>')

    # Vendors
    dots = [
        (qx+410, qy+82, "厂商 A", t["slate_a"]["fg"], 7),
        (qx+360, qy+118, "厂商 B", t["slate_a"]["fg"], 7),
        (qx+180, qy+130, "厂商 C", t["slate_a"]["fg"], 6),
        (qx+140, qy+178, "厂商 D", t["slate_a"]["fg"], 6),
        (qx+310, qy+320, "新锐 E", t["teal"]["fg"], 6),
        (qx+430, qy+290, "新锐 F", t["teal"]["fg"], 6),
        (qx+110, qy+330, "工具 G", t["ink_muted"], 6),
        (qx+170, qy+380, "工具 H", t["ink_muted"], 6),
    ]
    for dx, dy, dn, dc, dr in dots:
        L.append(f'<circle cx="{dx}" cy="{dy}" r="{dr}" fill="{dc}"/>')
        L.append(f'<text x="{dx+11}" y="{dy+4}" font-family="{FONT}" font-size="10.5" fill="{t["ink_secondary"]}">{dn}</text>')

    # Our company jump arrow (Visionaries -> Leaders)
    L.append(f'<circle cx="{qx+334}" cy="{qy+266}" r="7" fill="#FFFFFF" stroke="{t["indigo"]["fg"]}" stroke-width="2.5"/>')
    L.append(f'<text x="{qx+334}" y="{qy+292}" font-family="{FONT}" font-size="10" fill="{t["indigo"]["fg"]}" text-anchor="middle">2024 起点</text>')
    L.append(f'<line x1="{qx+338}" y1="{qy+258}" x2="{qx+418}" y2="{qy+152}" stroke="{t["indigo"]["fg"]}" stroke-width="2.5" stroke-dasharray="6,3"/>')
    L.append(f'<circle cx="{qx+424}" cy="{qy+144}" r="11" fill="{t["indigo"]["fg"]}" stroke="#FFFFFF" stroke-width="3"/>')
    L.append(f'<rect x="{qx+362}" y="{qy+104}" width="112" height="24" rx="12" fill="{t["indigo"]["fg"]}"/>')
    L.append(f'<text x="{qx+418}" y="{qy+120}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">★ 本品 2026 目标</text>')

    L.append(f'<text x="{qx+qw/2}" y="{qy+qh+28}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["ink"]}" text-anchor="middle">愿景完整度 Completeness of Vision →</text>')
    L.append(f'<text x="74" y="{qy+qh/2}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["ink"]}" text-anchor="middle" transform="rotate(-90 74 {qy+qh/2})">← 执行能力 Ability to Execute</text>')

    # RIGHT: Hype Cycle
    L.append(f'<rect x="678" y="136" width="670" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="1013" y="168" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">B. Hype Cycle 技术成熟度曲线</text>')
    hx, hy, hw, hh = 730, 214, 580, 408
    L.append(arrow_v(hx, hy + hh, hy - 8, t["ink"], sw=2, size=7))
    L.append(arrow_h(hx, hx + hw + 8, hy + hh, t["ink"], sw=2, size=7))

    # Classic Hype Cycle path
    hc_d = f"M {hx+8} {hy+hh-12} C {hx+68} {hy+hh-20}, {hx+108} {hy+42}, {hx+160} {hy+42} C {hx+218} {hy+42}, {hx+252} {hy+hh-60}, {hx+320} {hy+hh-60} C {hx+390} {hy+hh-60}, {hx+420} {hy+196}, {hx+486} {hy+186} L {hx+hw-10} {hy+176}"
    L.append(f'<path d="{hc_d}" fill="none" stroke="{t["navy"]}" stroke-width="3.4" stroke-linecap="round"/>')

    # Phase labels at bottom
    p_lbls = ["创新萌芽期", "期望膨胀顶峰", "幻灭低谷", "稳步爬升期", "生产成熟期"]
    for i, pl in enumerate(p_lbls):
        L.append(f'<text x="{hx+56+i*116}" y="{hy+hh+26}" font-family="{FONT}" font-size="10.5" fill="{t["ink_muted"]}" text-anchor="middle">{pl}</text>')

    tech_pts = [
        (hx+82, hy+244, "世界模型", t["plum"]["fg"]),
        (hx+156, hy+42, "多智能体自治", t["coral"]["fg"]),
        (hx+214, hy+128, "AI Coding Agent", t["indigo"]["fg"]),
        (hx+270, hy+282, "通用聊天壳应用", t["amber"]["fg"]),
        (hx+336, hy+342, "传统提示词工程", t["amber"]["fg"]),
        (hx+426, hy+230, "企业 RAG 知识库", t["teal"]["fg"]),
        (hx+520, hy+182, "LLM API / 推理", t["indigo"]["fg"]),
    ]
    for tx, ty, tname, tcol in tech_pts:
        L.append(f'<circle cx="{tx}" cy="{ty}" r="7" fill="{tcol}" stroke="#FFFFFF" stroke-width="2"/>')
        off_y = -14 if ty < hy + 100 else 19
        L.append(f'<text x="{tx}" y="{ty+off_y}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{tcol}" text-anchor="middle">{tname}</text>')

    L.append(f'<rect x="52" y="736" width="1296" height="40" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="761" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">战略配合：重投处于“稳步爬升期”的技术（确定性高），对“期望膨胀顶峰”技术保持小步试点防踩坑。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_118_cohort_payback() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "Sequoia / a16z · Cohort 留存热力表 × LTV/CAC 回收期曲线",
        "VC 与董事会最硬核的增长健康度证据：验证“产品留得住”且“每一块钱获客多久回本”",
        "市场报告招牌图 · 3/10",
    )

    # LEFT: Cohort Retention Heatmap
    L.append(f'<rect x="52" y="136" width="676" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="390" y="168" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">A. 队列留存率热力矩阵（NDR 净金额留存 %）</text>')

    cols = ["队列", "M0", "M1", "M2", "M3", "M4", "M5", "M6"]
    data = [
        ("2025-Q1", [100, 84, 76, 72, 70, 71, 73]),
        ("2025-Q2", [100, 86, 78, 75, 74, 76, None]),
        ("2025-Q3", [100, 88, 81, 79, 80, None, None]),
        ("2025-Q4", [100, 90, 84, 83, None, None, None]),
        ("2026-Q1", [100, 91, 86, None, None, None, None]),
        ("2026-Q2", [100, 93, None, None, None, None, None]),
    ]

    def heat(v):
        if v is None: return ("#F1F5F9", "#94A3B8")
        if v >= 90: return ("#1E40AF", "#FFFFFF")
        if v >= 84: return ("#2B5CE6", "#FFFFFF")
        if v >= 78: return ("#60A5FA", "#FFFFFF")
        if v >= 73: return ("#BFDBFE", "#1E3A8A")
        return ("#EFF6FF", "#1E40AF")

    x0, y0, cw, ch = 80, 206, 70, 62
    for ci, cname in enumerate(cols):
        cx = x0 + (0 if ci == 0 else 88 + (ci - 1) * (cw + 4))
        w = 82 if ci == 0 else cw
        L.append(f'<rect x="{cx}" y="{y0}" width="{w}" height="38" rx="6" fill="{t["navy"]}"/>')
        L.append(f'<text x="{cx+w/2}" y="{y0+24}" font-family="{FONT}" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">{cname}</text>')

    for ri, (label, vals) in enumerate(data):
        ry = y0 + 46 + ri * (ch + 6)
        L.append(f'<rect x="{x0}" y="{ry}" width="82" height="{ch}" rx="6" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>')
        L.append(f'<text x="{x0+41}" y="{ry+36}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{label}</text>')
        for ci, v in enumerate(vals):
            cx = x0 + 88 + ci * (cw + 4)
            bg, fg = heat(v)
            L.append(f'<rect x="{cx}" y="{ry}" width="{cw}" height="{ch}" rx="6" fill="{bg}"/>')
            L.append(f'<text x="{cx+cw/2}" y="{ry+36}" font-family="{FONT}" font-size="13" font-weight="700" fill="{fg}" text-anchor="middle">{f"{v}%" if v is not None else "—"}</text>')

    L.append(f'<rect x="80" y="656" width="620" height="38" rx="8" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["border"]}" stroke-width="1"/>')
    L.append(f'<text x="390" y="680" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["teal"]["fg"]}" text-anchor="middle">微笑曲线信号：Q1 队列在 M4(70%) 触底后回升至 M6(73%)，老客增购覆盖流失。</text>')

    # RIGHT: Cumulative Gross Margin vs CAC Payback Curves
    L.append(f'<rect x="752" y="136" width="596" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="1050" y="168" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">B. 累计毛利回收 vs CAC 基准（月）</text>')
    px, py, pw, ph = 810, 214, 496, 404
    L.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="8" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>')
    L.append(arrow_v(px, py + ph, py - 8, t["ink"], sw=2, size=7))
    L.append(arrow_h(px, px + pw + 8, py + ph, t["ink"], sw=2, size=7))

    # Break-even CAC line (y = 1.0x CAC)
    y_cac = py + ph * 0.65
    L.append(f'<line x1="{px}" y1="{y_cac}" x2="{px+pw}" y2="{y_cac}" stroke="{t["coral"]["fg"]}" stroke-width="2" stroke-dasharray="6,4"/>')
    L.append(f'<text x="{px+pw-8}" y="{y_cac-8}" font-family="{FONT}" font-size="11" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="end">1.0× CAC 回本线</text>')

    # 3 segments curves
    ent = [(px, py+ph), (px+140, py+ph*0.72), (px+210, y_cac), (px+380, py+ph*0.24), (px+pw-12, py+ph*0.06)]
    mid = [(px, py+ph), (px+120, py+ph*0.70), (px+172, y_cac), (px+360, py+ph*0.36), (px+pw-12, py+ph*0.22)]
    smb = [(px, py+ph), (px+110, py+ph*0.78), (px+280, y_cac), (px+410, py+ph*0.56), (px+pw-12, py+ph*0.48)]

    for pts, col, lbl, ly in [
        (ent, t["indigo"]["fg"], "Enterprise (Payback 7.5m · LTV:CAC 4.8×)", py + ph * 0.14),
        (mid, t["teal"]["fg"], "Mid-Market (Payback 6.2m · LTV:CAC 3.9×)", py + ph * 0.30),
        (smb, t["amber"]["fg"], "SMB (Payback 10.5m · LTV:CAC 2.4×)", py + ph * 0.54),
    ]:
        L.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="none" stroke="{col}" stroke-width="3.2"/>')
        L.append(f'<circle cx="{pts[2][0]}" cy="{pts[2][1]}" r="6" fill="{col}" stroke="#FFFFFF" stroke-width="2"/>')
        L.append(f'<text x="{px+16}" y="{ly}" font-family="{FONT}" font-size="11" font-weight="700" fill="{col}">{lbl}</text>')

    L.append(f'<text x="{px+pw/2}" y="{py+ph+26}" font-family="{FONT}" font-size="12" fill="{t["ink_muted"]}" text-anchor="middle">客户生命周期（0 → 18 个月）</text>')
    L.append(f'<rect x="780" y="656" width="540" height="38" rx="8" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["border"]}" stroke-width="1"/>')
    L.append(f'<text x="1050" y="680" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["indigo"]["fg"]}" text-anchor="middle">SaaS 黄金基准：Payback ≤ 12 个月 · LTV:CAC ≥ 3.0×（当前加权 4.1×）</text>')

    L.append(f'<rect x="52" y="736" width="1296" height="40" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="761" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">资金分配建议：优先加码 Enterprise / Mid-Market 销售（回收快且 NDR 高）；SMB 改走 PLG 自助漏斗压降 CAC。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_119_arr_bridge() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "董事会 ARR 增长归因桥接瀑布图（2025 $42.0M → 2026 $61.0M）",
        "清晰拆解 YoY +45% 增长来源：新客拉新、老客增购（Expansion）vs 降配（Contraction）与流失（Churn）",
        "市场报告招牌图 · 4/10",
    )

    bars = [
        ("2025 期初 ARR", 0.0, 42.0, "$42.0M", t["navy"], False),
        ("+ 新客 New Logo", 42.0, 58.4, "+$16.4M", t["indigo"]["fg"], False),
        ("+ 增购 Expansion", 58.4, 68.2, "+$9.8M", t["teal"]["fg"], False),
        ("- 缩减 Contraction", 65.6, 68.2, "-$2.6M", t["amber"]["fg"], True),
        ("- 流失 Churn", 61.0, 65.6, "-$4.6M", t["coral"]["fg"], True),
        ("2026 期末 ARR", 0.0, 61.0, "$61.0M", t["navy"], False),
    ]
    px, py, pw, ph = 86, 174, 1228, 384
    max_v = 76.0
    def vy(v): return py + ph * (1 - v / max_v)

    for v in (0, 20, 40, 60):
        yy = vy(v)
        L.append(f'<line x1="{px}" y1="{yy}" x2="{px+pw}" y2="{yy}" stroke="{t["border"]}" stroke-width="1" stroke-dasharray="4,4"/>')
        L.append(f'<text x="{px-10}" y="{yy+4}" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="end">${v}M</text>')

    bw = 136
    gap = (pw - bw * len(bars)) / (len(bars) + 1)
    for i, (lbl, v_low, v_high, txt, col, is_neg) in enumerate(bars):
        bx = px + gap + i * (bw + gap)
        y_top = vy(v_high)
        y_bot = vy(v_low)
        bh = max(y_bot - y_top, 6)
        L.append(f'<rect x="{bx}" y="{y_top}" width="{bw}" height="{bh}" rx="6" fill="{col}"/>')
        L.append(f'<text x="{bx+bw/2}" y="{y_top-12}" font-family="{FONT}" font-size="15" font-weight="700" fill="{col}" text-anchor="middle">{txt}</text>')
        L.append(f'<text x="{bx+bw/2}" y="{vy(0)+26}" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["ink"]}" text-anchor="middle">{esc(lbl)}</text>')
        # Connector dashed line to next bar
        if i < len(bars) - 1:
            cy = vy(v_low if is_neg else v_high)
            nx = px + gap + (i + 1) * (bw + gap)
            L.append(f'<line x1="{bx+bw}" y1="{cy}" x2="{nx}" y2="{cy}" stroke="{t["border_strong"]}" stroke-width="1.4" stroke-dasharray="4,3"/>')

    # Bottom 3 Executive Attribution Cards
    cards = [
        ("Net Dollar Retention · 118%", "老客增购 ($9.8M) 减去缩减/流失 ($7.2M) 净增 +$2.6M，\n证明核心产品具备强劲的内生复利增长能力。", t["teal"]),
        ("新客贡献 YoY 增量 86%", "AI Copilot 新 SKU 驱动平均客单价 (ACV) 从 $28K\n提升至 $41K，缩短销售周期 19 天。", t["indigo"]),
        ("流失控制警示：SMB 占 74%", "总流失 $4.6M 中 74% 来自低价 SMB 客群，明年\n优先通过自动引导与产品内自助降本提留。", t["coral"]),
    ]
    cw, cg = 414, 27
    for i, (ct, cd, acc) in enumerate(cards):
        cx = 52 + i * (cw + cg)
        L.append(f'<rect x="{cx}" y="616" width="{cw}" height="128" rx="12" fill="{t["canvas"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="{cx}" y="616" width="6" height="128" rx="3" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{cx+22}" y="652" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{acc["fg"]}">{esc(ct)}</text>')
        for li, ln in enumerate(cd.split("\n")):
            L.append(f'<text x="{cx+22}" y="{684+li*24}" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}">{esc(ln)}</text>')

    L.append(f'<rect x="52" y="762" width="1296" height="32" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="782" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">核心公式：Ending ARR = Beginning ARR + New Logo + Expansion - Contraction - Churn ｜ YoY Growth = +45.2%</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_120_price_value() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "价格-价值竞争定位气泡图（Fair-Value Line）",
        "X 轴 = 年化总拥有成本 (TCO) · Y 轴 = 综合产品能力评分 · 气泡面积 = 年收入规模",
        "市场报告招牌图 · 5/10",
    )

    px, py, pw, ph = 112, 148, 860, 520
    # Upper-left value advantage zone
    L.append(f'<polygon points="{px},{py} {px+pw},{py} {px},{py+ph}" fill="{t["teal"]["bg"]}"/>')
    # Lower-right over-priced zone
    L.append(f'<polygon points="{px+pw},{py} {px+pw},{py+ph} {px},{py+ph}" fill="{t["coral"]["bg"]}"/>')
    L.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="none" stroke="{t["border_strong"]}" stroke-width="1.5"/>')

    # Fair-Value Line diagonal
    L.append(f'<line x1="{px}" y1="{py+ph}" x2="{px+pw}" y2="{py}" stroke="{t["navy"]}" stroke-width="2.6" stroke-dasharray="8,4"/>')
    L.append(f'<rect x="{px+350}" y="{py+242}" width="176" height="26" rx="13" fill="{t["navy"]}"/>')
    L.append(f'<text x="{px+438}" y="{py+259}" font-family="{FONT}" font-size="11" font-weight="700" fill="#FFFFFF" text-anchor="middle">公平价值线 Fair-Value</text>')

    L.append(f'<text x="{px+20}" y="{py+32}" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["teal"]["fg"]}">↖ 高性价比进攻区（超值收割份额）</text>')
    L.append(f'<text x="{px+pw-20}" y="{py+ph-18}" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="end">高价低能危险区（易被颠覆） ↘</text>')

    bubbles = [
        (px+720, py+186, 46, "传统霸主 A", t["slate_a"]["fg"], "#FFFFFF"),
        (px+580, py+270, 34, "老牌 B", t["coral"]["fg"], "#FFFFFF"),
        (px+300, py+392, 24, "低价工具 C", t["amber"]["fg"], "#FFFFFF"),
        (px+490, py+154, 28, "新锐 D", t["plum"]["fg"], "#FFFFFF"),
        (px+290, py+198, 36, "本品 2026", t["indigo"]["fg"], "#FFFFFF"),
    ]
    for bx, by, br, bn, bf, bfg in bubbles:
        L.append(f'<circle cx="{bx}" cy="{by}" r="{br}" fill="{bf}" stroke="#FFFFFF" stroke-width="3"/>')
        L.append(f'<text x="{bx}" y="{by+4}" font-family="{FONT}" font-size="11" font-weight="700" fill="{bfg}" text-anchor="middle">{esc(bn)}</text>')

    # Trajectory arrow for our product
    L.append(arrow_h(px+242, px+282, py+260, t["indigo"]["fg"], sw=2))
    L.append(f'<text x="{px+172}" y="{py+264}" font-family="{FONT}" font-size="10.5" fill="{t["indigo"]["fg"]}" text-anchor="middle">AI 赋能升维</text>')

    L.append(f'<text x="46" y="{py+ph/2}" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle" transform="rotate(-90 46 {py+ph/2})">综合能力与客户价值评分（低 → 高）</text>')
    L.append(f'<text x="{px+pw/2}" y="{py+ph+26}" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle">年化总拥有成本 TCO（低 → 高）</text>')

    # Right sidebar strategy cards
    cards = [
        ("本品定位：超值进攻", "处于公平价值线上方显著位置，以老牌 45% 的 TCO 提供 90% 核心企业能力 + 原生 AI。", t["indigo"]),
        ("收割靶心：老牌 B", "老牌 B 落在右下危险区（高价、迭代慢），是我方替换夺单转化率最高（38%）的目标。", t["coral"]),
        ("防御低价工具 C", "不陷入单纯价格战，通过权限合规、API 开放与工作流锁定拉开价值代差。", t["teal"]),
    ]
    for i, (ct, cd, acc) in enumerate(cards):
        cy = 160 + i * 168
        L.append(f'<rect x="1004" y="{cy}" width="344" height="148" rx="12" fill="{t["canvas"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="1004" y="{cy}" width="5" height="148" rx="2.5" fill="{acc["fg"]}"/>')
        L.append(f'<text x="1026" y="{cy+36}" font-family="{FONT}" font-size="14" font-weight="700" fill="{acc["fg"]}">{esc(ct)}</text>')
        L.append(f'<text x="1026" y="{cy+68}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(cd[:17])}</text>')
        L.append(f'<text x="1026" y="{cy+92}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(cd[17:34])}</text>')
        if len(cd) > 34:
            L.append(f'<text x="1026" y="{cy+116}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(cd[34:])}</text>')

    L.append(f'<rect x="52" y="726" width="1296" height="44" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="753" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">定价策略：后续向左上角巩固优势后，可通过“Enterprise 高级治理包”适当右移提价（+15–20%）释放利润空间。</text>')
    L.append("</svg>")
    return "\n".join(L)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("116-mkt-marimekko-share.svg", gen_116_marimekko()),
        ("117-mkt-gartner-mq-hype.svg", gen_117_gartner()),
        ("118-mkt-cohort-payback.svg", gen_118_cohort_payback()),
        ("119-mkt-arr-bridge-waterfall.svg", gen_119_arr_bridge()),
        ("120-mkt-price-value-bubble.svg", gen_120_price_value()),
    ]
    for name, content in jobs:
        p = OUT_DIR / name
        p.write_text(content, encoding="utf-8")
        tree = ET.parse(p)
        bad = [e.tag.split("}")[-1] for e in tree.iter() if e.tag.split("}")[-1] in FORBIDDEN_SVG_TAGS or "opacity" in e.attrib]
        if bad:
            raise ValueError(f"{name}: forbidden {bad}")
        print(f"OK {name} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
