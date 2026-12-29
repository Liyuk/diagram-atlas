#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 6 Strategy & Product Classic Book SVGs (#104-#109) in Design System v2:
  104: Blue Ocean Strategy Canvas + ERRC Grid
  105: Crossing the Chasm Bell Curve + Bowling Alley
  106: BCG Growth-Share Matrix + Ansoff Growth Matrix
  107: Hooked Model (4-step loop) + Fogg Behavior Model (B=MAP)
  108: Double Diamond (Problem Space / Solution Space)
  109: Innovator's Dilemma (Disruptive Innovation Trajectory)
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


def gen_104_blue_ocean() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《蓝海战略》战略布局图（Strategy Canvas）+ ERRC 四步动作",
        "W. Chan Kim & Renée Mauborgne · 用价值曲线差异化跳出红海价格战，重构客户价值要素",
        "经典书籍全集 · 1/12",
    )
    # Strategy Canvas plot
    px, py, pw, ph = 112, 148, 1216, 360
    L.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    for gy in (0.2, 0.4, 0.6, 0.8):
        yy = py + ph * (1 - gy)
        L.append(f'<line x1="{px}" y1="{yy}" x2="{px+pw}" y2="{yy}" stroke="{t["border"]}" stroke-width="1" stroke-dasharray="4,4"/>')
    L.append(arrow_v(px, py + ph, py - 10, t["ink"], sw=2, size=7))
    L.append(f'<text x="46" y="{py+ph/2}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle" transform="rotate(-90 46 {py+ph/2})">供给水平（低 → 高）</text>')

    factors = ["许可价格", "部署复杂度", "销售周期", "传统报表", "基础稳定性", "开箱即用", "AI 自动洞见", "协作嵌入"]
    red_vals = [0.85, 0.80, 0.88, 0.82, 0.78, 0.30, 0.18, 0.28]
    blue_vals = [0.35, 0.22, 0.20, 0.45, 0.82, 0.88, 0.92, 0.86]

    xs = [px + 96 + i * ((pw - 192) / (len(factors) - 1)) for i in range(len(factors))]
    red_pts = [(x, py + ph * (1 - v)) for x, v in zip(xs, red_vals)]
    blue_pts = [(x, py + ph * (1 - v)) for x, v in zip(xs, blue_vals)]

    L.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in red_pts)}" fill="none" stroke="{t["coral"]["fg"]}" stroke-width="3" stroke-dasharray="6,3"/>')
    L.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in blue_pts)}" fill="none" stroke="{t["indigo"]["fg"]}" stroke-width="3.5"/>')

    for i, (f, (rx, ry), (bx, by)) in enumerate(zip(factors, red_pts, blue_pts)):
        L.append(f'<circle cx="{rx}" cy="{ry}" r="6" fill="{t["coral"]["fg"]}" stroke="#FFFFFF" stroke-width="2"/>')
        L.append(f'<circle cx="{bx}" cy="{by}" r="7" fill="{t["indigo"]["fg"]}" stroke="#FFFFFF" stroke-width="2"/>')
        L.append(f'<text x="{rx}" y="{py+ph+24}" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["ink"]}" text-anchor="middle">{esc(f)}</text>')

    # Legend inside plot top-right
    L.append(f'<rect x="980" y="164" width="328" height="36" rx="18" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>')
    L.append(f'<line x1="998" y1="182" x2="1028" y2="182" stroke="{t["coral"]["fg"]}" stroke-width="3" stroke-dasharray="6,3"/>')
    L.append(f'<text x="1036" y="187" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{t["coral"]["fg"]}">传统红海巨头</text>')
    L.append(f'<line x1="1150" y1="182" x2="1180" y2="182" stroke="{t["indigo"]["fg"]}" stroke-width="3.5"/>')
    L.append(f'<text x="1188" y="187" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["indigo"]["fg"]}">蓝海新锐（本品）</text>')

    # Bottom ERRC 4-box grid
    L.append(f'<text x="52" y="574" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{t["ink"]}">ERRC 四步动作框架（Eliminate · Reduce · Raise · Create）</text>')
    errc = [
        ("剔除 Eliminate", "不再提供的行业惯例", ["重型本地实施顾问团队", "冗长的年度 RFP 招投标"], t["coral"]),
        ("减少 Reduce", "显著低于行业标准", ["初始配置步骤与学习成本", "按模块捆绑的冗余授权费"], t["amber"]),
        ("增加 Raise", "显著高于行业标准", ["5 分钟自助接入体验", "核心链路稳定性与透明定价"], t["teal"]),
        ("创造 Create", "行业从未提供的新价值", ["自然语言一键分析与洞见", "嵌入日常 IM 流的协作闭环"], t["indigo"]),
    ]
    ew, eg = 309, 20
    for i, (et, es, items, acc) in enumerate(errc):
        ex = 52 + i * (ew + eg)
        ey = 592
        L.append(f'<rect x="{ex}" y="{ey}" width="{ew}" height="176" rx="10" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="{ex}" y="{ey}" width="{ew}" height="40" rx="10" fill="{acc["bg"]}"/>')
        L.append(f'<rect x="{ex}" y="{ey+24}" width="{ew}" height="16" fill="{acc["bg"]}"/>')
        L.append(f'<text x="{ex+18}" y="{ey+26}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{acc["fg"]}">{esc(et)}</text>')
        L.append(f'<text x="{ex+18}" y="{ey+62}" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}">{esc(es)}</text>')
        for li, line in enumerate(items):
            L.append(f'<text x="{ex+18}" y="{ey+96+li*30}" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["ink"]}">•  {esc(line)}</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_105_chasm() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《跨越鸿沟》技术采用生命周期钟形曲线（Crossing the Chasm）",
        "Geoffrey Moore 科技产品 GTM 圣经 · 从早期采用者跃迁至主流大众市场，先打透单个“保龄球道”滩头阵地",
        "经典书籍全集 · 2/12",
    )

    # Bell curve base
    base_y = 532
    L.append(f'<line x1="72" y1="{base_y}" x2="1328" y2="{base_y}" stroke="{t["ink"]}" stroke-width="2"/>')

    # Curve segments (with explicit Chasm gap between x=440 and x=512)
    # Innovators + Early Adopters (left)
    L.append(f'<path d="M 88 {base_y} C 150 {base_y-4}, 210 {base_y-38}, 248 {base_y-94} L 248 {base_y} Z" fill="{t["plum"]["bg"]}" stroke="{t["plum"]["fg"]}" stroke-width="1.6"/>')
    L.append(f'<path d="M 248 {base_y-94} C 310 {base_y-182}, 375 {base_y-274}, 436 {base_y-318} L 436 {base_y} L 248 {base_y} Z" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["fg"]}" stroke-width="1.6"/>')

    # THE CHASM gap
    L.append(f'<rect x="444" y="168" width="76" height="{base_y-168}" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["fg"]}" stroke-width="1.5" stroke-dasharray="6,4"/>')
    L.append(f'<text x="482" y="346" font-family="{FONT}" font-size="14" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle" transform="rotate(-90 482 346)">THE CHASM 鸿沟</text>')

    # Early Majority + Late Majority + Laggards (right)
    L.append(f'<path d="M 528 {base_y-334} C 600 {base_y-352}, 680 {base_y-358}, 748 {base_y-358} L 748 {base_y} L 528 {base_y} Z" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["fg"]}" stroke-width="1.6"/>')
    L.append(f'<path d="M 748 {base_y-358} C 840 {base_y-358}, 920 {base_y-258}, 1038 {base_y-134} L 1038 {base_y} L 748 {base_y} Z" fill="{t["amber"]["bg"]}" stroke="{t["amber"]["fg"]}" stroke-width="1.6"/>')
    L.append(f'<path d="M 1038 {base_y-134} C 1106 {base_y-60}, 1190 {base_y-10}, 1312 {base_y} L 1038 {base_y} Z" fill="{t["slate_a"]["bg"]}" stroke="{t["slate_a"]["fg"]}" stroke-width="1.6"/>')

    # Jump arc over the Chasm
    L.append(f'<path d="M 390 250 Q 482 146 574 226" fill="none" stroke="{t["navy"]}" stroke-width="3" stroke-dasharray="6,3"/>')
    L.append(arrow_h(564, 578, 228, t["navy"], sw=2.5, size=7))
    L.append(f'<rect x="422" y="138" width="120" height="24" rx="12" fill="{t["navy"]}"/>')
    L.append(f'<text x="482" y="154" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">整体产品跨越</text>')

    # Labels above/inside segments
    labels = [
        (170, 502, "创新者", "2.5%", t["plum"]),
        (342, 410, "早期采用者", "13.5%", t["indigo"]),
        (638, 360, "早期大众（实用派）", "34%", t["teal"]),
        (884, 390, "晚期大众（保守派）", "34%", t["amber"]),
        (1152, 492, "落后者", "16%", t["slate_a"]),
    ]
    for lx, ly, lt, lp, acc in labels:
        L.append(f'<text x="{lx}" y="{ly}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(lt)}</text>')
        L.append(f'<text x="{lx}" y="{ly+22}" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">{lp}</text>')

    # Bottom Bowling Alley Strategy Strip
    L.append(f'<rect x="52" y="576" width="1296" height="184" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="78" y="610" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{t["ink"]}">保龄球道战略（Bowling Alley）：集中全部火力打透 1 号滩头阵地，再借口碑横扫相邻细分市场</text>')
    pins = [
        ("1 号瓶 · 滩头阵地", "挑选痛点最急、预算清晰且\n能给出标杆案例的垂直场景", t["coral"]),
        ("2 号瓶 · 相邻业务域", "复用 1 号瓶的整体产品与\n集成方案，零冷启动成本", t["indigo"]),
        ("3 号瓶 · 生态联动", "通过渠道伙伴与行业口碑\n触发实用派从众采购", t["teal"]),
        ("龙卷风期 · 主流爆发", "成为品类默认标准后\n快速占领 34% 早期大众", t["amber"]),
    ]
    pw, pg = 294, 22
    for i, (pt, pd, acc) in enumerate(pins):
        px = 78 + i * (pw + pg)
        L.append(f'<rect x="{px}" y="632" width="{pw}" height="106" rx="10" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="{px}" y="632" width="5" height="106" rx="2.5" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{px+18}" y="662" font-family="{FONT}" font-size="13" font-weight="700" fill="{acc["fg"]}">{esc(pt)}</text>')
        for li, ln in enumerate(pd.split("\n")):
            L.append(f'<text x="{px+18}" y="{690+li*22}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(ln)}</text>')
        if i < 3:
            L.append(arrow_h(px + pw + 2, px + pw + pg - 2, 685, t["ink_muted"], sw=1.6, size=6))
    L.append("</svg>")
    return "\n".join(L)


def gen_106_bcg_ansoff() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "咨询双联矩阵：BCG 波士顿矩阵 × Ansoff 安索夫增长矩阵",
        "左侧管“业务组合现金流平衡（投谁/收谁）”，右侧管“未来增长路径风险评估（往哪长）”",
        "经典书籍全集 · 3/12",
    )

    # LEFT: BCG Matrix
    L.append(f'<rect x="52" y="134" width="626" height="632" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="365" y="168" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">A. BCG 波士顿增长-份额矩阵（现金流组合）</text>')
    bx, by, bw, bh = 112, 200, 526, 480
    cells = [
        (bx, by, "明星 Stars", "高增长 · 高份额", "持续重投，巩固龙头", t["indigo"], 34),
        (bx + bw/2, by, "问题 Question Marks", "高增长 · 低份额", "择优下注或果断止损", t["amber"], 22),
        (bx, by + bh/2, "现金牛 Cash Cows", "低增长 · 高份额", "收割利润，供血明星/问题", t["teal"], 44),
        (bx + bw/2, by + bh/2, "瘦狗 Dogs", "低增长 · 低份额", "剥离/缩减，释放人力", t["slate_a"], 18),
    ]
    for cx, cy, ct, cs, ca, acc, rad in cells:
        L.append(f'<rect x="{cx+6}" y="{cy+6}" width="{bw/2-12}" height="{bh/2-12}" rx="10" fill="{acc["bg"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<text x="{cx+bw/4}" y="{cy+38}" font-family="{FONT}" font-size="14" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(ct)}</text>')
        L.append(f'<text x="{cx+bw/4}" y="{cy+60}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(cs)}</text>')
        L.append(f'<circle cx="{cx+bw/4}" cy="{cy+128}" r="{rad}" fill="{acc["fg"]}" stroke="#FFFFFF" stroke-width="3"/>')
        L.append(f'<text x="{cx+bw/4}" y="{cy+206}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{t["ink"]}" text-anchor="middle">{esc(ca)}</text>')

    # Cash flow arrow from Cash Cow -> Question Marks / Stars
    L.append(arrow_v(bx + bw/4, by + bh/2 + 24, by + bh/2 - 18, t["teal"]["fg"], sw=2.2, size=7))
    L.append(f'<text x="375" y="712" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["ink_muted"]}" text-anchor="middle">← 相对市场份额（高 → 低）  ·  纵轴：市场增长率（高在上）</text>')

    # RIGHT: Ansoff Matrix
    L.append(f'<rect x="718" y="134" width="630" height="632" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="1033" y="168" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">B. Ansoff 安索夫增长矩阵（扩张风险阶梯）</text>')
    ax, ay, aw, ah = 778, 224, 530, 456
    L.append(f'<text x="{ax+aw/4}" y="{ay-12}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["ink_muted"]}" text-anchor="middle">现有产品</text>')
    L.append(f'<text x="{ax+aw*3/4}" y="{ay-12}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["ink_muted"]}" text-anchor="middle">新产品 / AI 新形态</text>')

    acells = [
        (ax, ay, "市场渗透", "风险：最低", "提频、提转化、抢对手份额\n现有市场深耕（Q1–Q2 首选）", t["teal"]),
        (ax + aw/2, ay, "产品开发", "风险：中等", "向老客户交叉销售新模块\n如 SaaS 叠加 AI Copilot", t["indigo"]),
        (ax, ay + ah/2, "市场开发", "风险：中等", "成熟产品切入新区域/新行业\n如 SMB 向上拓展 Enterprise", t["amber"]),
        (ax + aw/2, ay + ah/2, "多元化", "风险：最高", "新产品打新市场（双盲区）\n仅在主业饱和或并购时启动", t["coral"]),
    ]
    for cx, cy, ct, cr, cd, acc in acells:
        L.append(f'<rect x="{cx+6}" y="{cy+6}" width="{aw/2-12}" height="{ah/2-12}" rx="10" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.6"/>')
        L.append(f'<rect x="{cx+6}" y="{cy+6}" width="{aw/2-12}" height="6" rx="3" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{cx+aw/4}" y="{cy+50}" font-family="{FONT}" font-size="16" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(ct)}</text>')
        L.append(f'<rect x="{cx+aw/4-48}" y="{cy+64}" width="96" height="22" rx="11" fill="{acc["bg"]}"/>')
        L.append(f'<text x="{cx+aw/4}" y="{cy+79}" font-family="{FONT}" font-size="11" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(cr)}</text>')
        for li, ln in enumerate(cd.split("\n")):
            L.append(f'<text x="{cx+aw/4}" y="{cy+124+li*24}" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(ln)}</text>')
    L.append(f'<text x="1043" y="712" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["ink_muted"]}" text-anchor="middle">纵轴：现有市场（上） → 新市场（下） · 沿对角线风险递增</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_107_hooked_fogg() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "行为设计双联：《上瘾》Hook 四步闭环 × Fogg 模型 (B = MAP)",
        "Nir Eyal 习惯养成飞轮 + BJ Fogg 行为激活曲线 · 解释用户为什么“主动打开并反复留下来”",
        "经典书籍全集 · 4/12",
    )

    # LEFT: Hook Model
    L.append(f'<rect x="52" y="134" width="626" height="584" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="365" y="168" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">A. Hook 模型（习惯养成四步闭环）</text>')
    cx, cy, r = 365, 434, 152
    L.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["border"]}" stroke-width="2" stroke-dasharray="7,4"/>')
    L.append(f'<circle cx="{cx}" cy="{cy}" r="58" fill="{t["surface"]}" stroke="{t["indigo"]["fg"]}" stroke-width="2"/>')
    L.append(f'<text x="{cx}" y="{cy-2}" font-family="{FONT}" font-size="14" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">习惯形成</text>')
    L.append(f'<text x="{cx}" y="{cy+18}" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="middle">循环加速</text>')

    hooks = [
        (cx, cy - r, "1. 触发 Trigger", "外部通知 → 内部情绪", t["indigo"]),
        (cx + r, cy, "2. 行动 Action", "极简路径完成微交互", t["teal"]),
        (cx, cy + r, "3. 多变酬赏 Reward", "社交 / 猎物 / 自我成就", t["amber"]),
        (cx - r, cy, "4. 投入 Investment", "沉淀数据/关注/关系链", t["plum"]),
    ]
    for hx, hy, ht, hd, acc in hooks:
        L.append(f'<rect x="{hx-104}" y="{hy-38}" width="208" height="76" rx="10" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.8"/>')
        L.append(f'<text x="{hx}" y="{hy-6}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(ht)}</text>')
        L.append(f'<text x="{hx}" y="{hy+18}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(hd)}</text>')

    # RIGHT: Fogg Behavior Model B = MAP
    L.append(f'<rect x="704" y="134" width="644" height="584" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="1026" y="168" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">B. Fogg 行为模型（B = Motivation × Ability × Prompt）</text>')

    fx, fy, fw, fh = 776, 212, 520, 420
    # Shaded success zone (above curve)
    L.append(f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="8" fill="{t["teal"]["bg"]}" stroke="{t["border_strong"]}" stroke-width="1.4"/>')
    # Below curve (fail zone)
    L.append(f'<path d="M {fx} {fy+48} C {fx+110} {fy+260}, {fx+250} {fy+350}, {fx+fw} {fy+370} L {fx+fw} {fy+fh} L {fx} {fy+fh} Z" fill="{t["coral"]["bg"]}"/>')
    # Action line curve
    L.append(f'<path d="M {fx} {fy+48} C {fx+110} {fy+260}, {fx+250} {fy+350}, {fx+fw} {fy+370}" fill="none" stroke="{t["navy"]}" stroke-width="3.5"/>')

    # Axes
    L.append(arrow_v(fx, fy + fh, fy - 10, t["ink"], sw=2, size=7))
    L.append(arrow_h(fx, fx + fw + 10, fy + fh, t["ink"], sw=2, size=7))
    L.append(f'<text x="{fx-24}" y="{fy+fh/2}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["ink"]}" text-anchor="middle" transform="rotate(-90 {fx-24} {fy+fh/2})">动机 Motivation（低 → 高）</text>')
    L.append(f'<text x="{fx+fw/2}" y="{fy+fh+26}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["ink"]}" text-anchor="middle">能力 Ability / 易用度（难 → 易）</text>')

    L.append(f'<text x="{fx+340}" y="{fy+140}" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">Prompt 成功触发区 ✓</text>')
    L.append(f'<text x="{fx+340}" y="{fy+164}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">动机足够 + 足够简单 → 立即行动</text>')
    L.append(f'<text x="{fx+140}" y="{fy+374}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">Prompt 失败区 ✗</text>')
    L.append(f'<rect x="{fx+148}" y="{fy+266}" width="136" height="24" rx="12" fill="{t["navy"]}"/>')
    L.append(f'<text x="{fx+216}" y="{fy+282}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">Action Line 临界线</text>')

    L.append(f'<rect x="52" y="736" width="1296" height="48" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="765" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">产品启示：动机难以强行拉高，最高 ROI 的杠杆永远是“右移能力轴”（减少步骤、免登体验、一键默认）把用户推到临界线右侧。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_108_double_diamond() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "双钻模型（Double Diamond · Problem Space → Solution Space）",
        "英国设计委员会经典创新流程 · 先“做正确的事（问题发散→收敛）”，再“正确地做事（方案发散→收敛）”",
        "经典书籍全集 · 5/12",
    )

    cy = 410
    dy = 178
    # Diamond 1 (Problem Space)
    L.append(f'<polygon points="90,{cy} 390,{cy-dy} 690,{cy} 390,{cy+dy}" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["fg"]}" stroke-width="2.4"/>')
    # Diamond 2 (Solution Space)
    L.append(f'<polygon points="710,{cy} 1010,{cy-dy} 1310,{cy} 1010,{cy+dy}" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["fg"]}" stroke-width="2.4"/>')

    # Vertical split lines inside diamonds
    L.append(f'<line x1="390" y1="{cy-dy}" x2="390" y2="{cy+dy}" stroke="{t["indigo"]["border"]}" stroke-width="1.6" stroke-dasharray="6,4"/>')
    L.append(f'<line x1="1010" y1="{cy-dy}" x2="1010" y2="{cy+dy}" stroke="{t["teal"]["border"]}" stroke-width="1.6" stroke-dasharray="6,4"/>')

    # Top Space headers
    L.append(f'<rect x="190" y="156" width="400" height="40" rx="20" fill="{t["indigo"]["fg"]}"/>')
    L.append(f'<text x="390" y="181" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">问题空间 Problem Space · 做正确的事</text>')
    L.append(f'<rect x="810" y="156" width="400" height="40" rx="20" fill="{t["teal"]["fg"]}"/>')
    L.append(f'<text x="1010" y="181" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">方案空间 Solution Space · 正确地做事</text>')

    # 4 Phase labels inside diamonds
    phases = [
        (285, "1. 发现 Discover", "发散洞察 · 用户深访\n埋点漏斗 · 现场观察", t["indigo"]),
        (495, "2. 定义 Define", "收敛聚焦 · 根因归因\n问题陈述 · 成功指标", t["indigo"]),
        (905, "3. 构思 Develop", "发散原型 · 面包板草图\n多方案对比 · 快速实验", t["teal"]),
        (1115, "4. 交付 Deliver", "收敛上线 · 灰度放量\n指标复盘 · 迭代闭环", t["teal"]),
    ]
    for px, pt, pd, acc in phases:
        L.append(f'<text x="{px}" y="{cy-26}" font-family="{FONT}" font-size="15" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(pt)}</text>')
        for li, ln in enumerate(pd.split("\n")):
            L.append(f'<text x="{px}" y="{cy+8+li*24}" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(ln)}</text>')

    # Bottom Deliverable Gate Strip
    gates = [
        ("起点 · 模糊挑战", "业务目标或痛点信号", t["slate_a"], 140),
        ("中间 Gate · Problem Brief", "唯一锁定的真问题与指标", t["navy"], 700),
        ("终点 · 可衡量结果", "上线达标 + 复盘沉淀", t["teal"], 1260),
    ]
    for gt, gd, acc, gx in gates:
        col = acc["fg"] if isinstance(acc, dict) else acc
        L.append(f'<circle cx="{gx}" cy="{cy}" r="14" fill="{col}" stroke="#FFFFFF" stroke-width="3"/>')
        L.append(f'<rect x="{gx-106}" y="622" width="212" height="72" rx="10" fill="{t["surface"]}" stroke="{col}" stroke-width="1.6"/>')
        L.append(f'<text x="{gx}" y="652" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{col}" text-anchor="middle">{esc(gt)}</text>')
        L.append(f'<text x="{gx}" y="676" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="middle">{esc(gd)}</text>')
        L.append(f'<line x1="{gx}" y1="{cy+16}" x2="{gx}" y2="622" stroke="{col}" stroke-width="1.2" stroke-dasharray="4,3"/>')

    L.append(f'<rect x="52" y="726" width="1296" height="48" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="755" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">最常见失败模式：跳过左钻（问题定义），一接到需求直接跳进右钻画方案，导致“把错误的事情做得特别精致”。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_109_disruptive() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《创新者的窘境》颠覆性创新轨道图（Disruptive Innovation）",
        "Clayton Christensen 经典战略曲线 · 为什么行业巨头往往输给“起初更简陋但更便宜/更易用”的新物种",
        "经典书籍全集 · 6/12",
    )

    px, py, pw, ph = 112, 150, 900, 520
    L.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(arrow_v(px, py + ph, py - 12, t["ink"], sw=2.2, size=8))
    L.append(arrow_h(px, px + pw + 12, py + ph, t["ink"], sw=2.2, size=8))
    L.append(f'<text x="44" y="{py+ph/2}" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle" transform="rotate(-90 44 {py+ph/2})">产品性能 / 满足度（低 → 高）</text>')
    L.append(f'<text x="{px+pw/2}" y="{py+ph+26}" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle">时间演进（Time →）</text>')

    # 3 gentle customer demand trajectories
    L.append(f'<line x1="{px+20}" y1="{py+200}" x2="{px+pw-20}" y2="{py+104}" stroke="{t["slate_a"]["fg"]}" stroke-width="1.6" stroke-dasharray="6,4"/>')
    L.append(f'<text x="{px+pw-24}" y="{py+94}" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="end">高端客户需求线</text>')

    L.append(f'<line x1="{px+20}" y1="{py+324}" x2="{px+pw-20}" y2="{py+228}" stroke="{t["teal"]["fg"]}" stroke-width="2" stroke-dasharray="6,4"/>')
    L.append(f'<text x="{px+pw-24}" y="{py+218}" font-family="{FONT}" font-size="11" font-weight="600" fill="{t["teal"]["fg"]}" text-anchor="end">主流市场需求线</text>')

    L.append(f'<line x1="{px+20}" y1="{py+444}" x2="{px+pw-20}" y2="{py+348}" stroke="{t["slate_a"]["fg"]}" stroke-width="1.6" stroke-dasharray="6,4"/>')
    L.append(f'<text x="{px+pw-24}" y="{py+338}" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="end">低端 / 非消费群体需求</text>')

    # Incumbent Sustaining Innovation trajectory (steep, overshoots!)
    L.append(f'<line x1="{px+90}" y1="{py+300}" x2="{px+620}" y2="{py+48}" stroke="{t["coral"]["fg"]}" stroke-width="3.5"/>')
    L.append(f'<rect x="{px+310}" y="{py+56}" width="214" height="28" rx="14" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["fg"]}" stroke-width="1.2"/>')
    L.append(f'<text x="{px+417}" y="{py+74}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">巨头延续性创新（性能过剩）</text>')

    # Disruptive Innovation trajectory (starts below, crosses mainstream!)
    L.append(f'<path d="M {px+180} {py+486} C {px+380} {py+412}, {px+560} {py+294}, {px+790} {py+132}" fill="none" stroke="{t["indigo"]["fg"]}" stroke-width="3.8"/>')
    L.append(f'<circle cx="{px+596}" cy="{py+268}" r="10" fill="{t["indigo"]["fg"]}" stroke="#FFFFFF" stroke-width="3"/>')
    L.append(f'<rect x="{px+618}" y="{py+260}" width="170" height="26" rx="13" fill="{t["indigo"]["fg"]}"/>')
    L.append(f'<text x="{px+703}" y="{py+277}" font-family="{FONT}" font-size="11" font-weight="700" fill="#FFFFFF" text-anchor="middle">⚡ 颠覆临界交叉点</text>')

    # Right explanation cards
    notes = [
        ("1. 性能过剩陷阱", "巨头持续围绕高利润客户堆叠功能，技术曲线斜率远超主流真实需求，形成“过度供给”。", t["coral"]),
        ("2. 低端 / 新市场切入", "颠覆者初期看起来“简陋、不够专业”，但凭 1/10 成本或极简体验赢得原本被忽略的用户。", t["indigo"]),
        ("3. 交叉点后的反转", "一旦性能越过主流市场底线，“够用 + 更便宜 + 更快”立刻引发存量客户大规模迁移。", t["teal"]),
    ]
    for i, (nt, nd, acc) in enumerate(notes):
        ny = 162 + i * 164
        L.append(f'<rect x="1044" y="{ny}" width="304" height="142" rx="12" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="1044" y="{ny}" width="5" height="142" rx="2.5" fill="{acc["fg"]}"/>')
        L.append(f'<text x="1066" y="{ny+36}" font-family="{FONT}" font-size="14" font-weight="700" fill="{acc["fg"]}">{esc(nt)}</text>')
        # wrap roughly 18 chars
        line1, line2, line3 = nd[:16], nd[16:32], nd[32:]
        for li, ln in enumerate([line1, line2, line3]):
            if ln:
                L.append(f'<text x="1066" y="{ny+66+li*23}" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}">{esc(ln)}</text>')

    L.append(f'<rect x="52" y="726" width="1296" height="48" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="755" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">应对策略：不要用原有主业务的利润率 KPI 去考核新物种；必须设立独立团队与独立度量体系孵化潜在颠覆者。</text>')
    L.append("</svg>")
    return "\n".join(L)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("104-book-blue-ocean-strategy-canvas.svg", gen_104_blue_ocean()),
        ("105-book-crossing-the-chasm.svg", gen_105_chasm()),
        ("106-book-bcg-ansoff-dual-matrix.svg", gen_106_bcg_ansoff()),
        ("107-book-hooked-fogg-model.svg", gen_107_hooked_fogg()),
        ("108-book-double-diamond.svg", gen_108_double_diamond()),
        ("109-book-disruptive-innovation.svg", gen_109_disruptive()),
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
