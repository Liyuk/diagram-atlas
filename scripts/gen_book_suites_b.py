#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 6 SVGs (#138-#143) completing the 4-view MECE sets for:
  - 《团队拓扑》: 138 Cognitive Load Evolution, 139 Platform Feedback Loop, 140 Interaction Triggers Matrix
  - 《蓝海战略》: 141 Buyer Utility Map (6x6), 142 Three Tiers of Noncustomers, 143 Value Innovation Loop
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
        f'<rect x="{W-262}" y="44" width="210" height="34" rx="17" fill="#1E293B" stroke="#475569" stroke-width="1.2"/>',
        f'<text x="{W-157}" y="66" font-family="{FONT}" font-size="12" font-weight="600" fill="#93C5FD" text-anchor="middle">{esc(badge)}</text>',
    ]


def arrow_h(x1, x2, y, color, sw=1.8, size=7):
    if x2 > x1:
        poly = f"{x2},{y} {x2-size},{y-size*0.65} {x2-size},{y+size*0.65}"
        return f'<line x1="{x1}" y1="{y}" x2="{x2-size+1}" y2="{y}" stroke="{color}" stroke-width="{sw}"/><polygon points="{poly}" fill="{color}"/>'
    poly = f"{x2},{y} {x2+size},{y-size*0.65} {x2+size},{y+size*0.65}"
    return f'<line x1="{x1}" y1="{y}" x2="{x2+size-1}" y2="{y}" stroke="{color}" stroke-width="{sw}"/><polygon points="{poly}" fill="{color}"/>'


def gen_138_tt_evolution() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《团队拓扑》认知负荷与逆康威定律演化路径（Flow）",
        "组织架构决定系统架构（Conway's Law）· 通过 4 步演进把团队从“按技术分层阻塞”改造成“按业务快流自治”",
        "一书四图 · 团队拓扑 2/4",
    )
    steps = [
        ("Stage 1 · 职能孤岛期", "前端组 / 后端组 / DBA / 运维", "高沟通摩擦 · 跨队等待严重", "认知负荷：外在负荷爆炸", t["coral"]),
        ("Stage 2 · 识别裂变点", "画 DDD 限界上下文 + 价值流", "暴露跨团队耦合热力节点", "动作：先设计目标系统边界", t["amber"]),
        ("Stage 3 · 逆康威重组", "切出 Stream-Aligned 自治小组", "引入 Platform + Enabling 护航", "认知负荷：逐步卸载基建负担", t["indigo"]),
        ("Stage 4 · 快流稳态演进", "小团队端到端闭环高频交付", "API 契约清晰 · 按季动态微调", "目标：以业务价值为唯一中心", t["teal"]),
    ]
    cw, cg = 296, 37
    for i, (st, s1, s2, s3, acc) in enumerate(steps):
        cx = 52 + i * (cw + cg)
        L.append(f'<rect x="{cx}" y="196" width="{cw}" height="388" rx="12" fill="{t["canvas"]}" stroke="{acc["fg"]}" stroke-width="1.8"/>')
        L.append(f'<rect x="{cx}" y="196" width="{cw}" height="52" rx="12" fill="{acc["fg"]}"/>')
        L.append(f'<rect x="{cx}" y="226" width="{cw}" height="22" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{cx+cw/2}" y="229" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">{st}</text>')
        for bi, (lbl, txt) in enumerate([("组织形态", s1), ("系统表现", s2), ("负荷状态", s3)]):
            by = 282 + bi * 94
            L.append(f'<rect x="{cx+18}" y="{by}" width="{cw-36}" height="74" rx="8" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.2"/>')
            L.append(f'<text x="{cx+32}" y="{by+26}" font-family="{FONT}" font-size="11" font-weight="700" fill="{acc["fg"]}">{lbl}</text>')
            L.append(f'<text x="{cx+32}" y="{by+52}" font-family="{FONT}" font-size="12" fill="{t["ink"]}">{esc(txt)}</text>')
        if i < 3:
            L.append(arrow_h(cx + cw + 4, cx + cw + cg - 4, 390, t["navy"], sw=2.2))

    # Bottom Cognitive Load Bar (Extraneous ↓ vs Intrinsic / Germane ↑)
    L.append(f'<rect x="52" y="636" width="1296" height="106" rx="12" fill="{t["tint"]}" stroke="{t["border"]}" stroke-width="1.2"/>')
    L.append(f'<text x="84" y="672" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}">团队认知负荷三分类（Team Cognitive Load）</text>')
    for i, (ct, cd, col) in enumerate([
        ("内在负荷 Intrinsic", "业务领域固有复杂度（保留核心）", t["indigo"]["fg"]),
        ("外在负荷 Extraneous", "部署/监控/环境杂活（靠平台清零 ↓）", t["coral"]["fg"]),
        ("关联负荷 Germane", "用户价值创新思考（全力拉高 ↑）", t["teal"]["fg"]),
    ]):
        bx = 84 + i * 414
        L.append(f'<rect x="{bx}" y="688" width="388" height="36" rx="8" fill="{t["surface"]}" stroke="{col}" stroke-width="1.4"/>')
        L.append(f'<text x="{bx+14}" y="711" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{col}">{ct}：{esc(cd)}</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_139_tt_platform_loop() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《团队拓扑》平台团队内部产品化反馈闭环（Loop）",
        "把内部开发者平台（IDP）当成真正的 SaaS 产品经营：用“最薄可行平台 TVP”持续降低业务团队认知负荷",
        "一书四图 · 团队拓扑 3/4",
    )
    cx, cy, r = 700, 426, 176
    L.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["border"]}" stroke-width="2.2" stroke-dasharray="7,4"/>')
    L.append(f'<circle cx="{cx}" cy="{cy}" r="74" fill="{t["navy"]}"/>')
    L.append(f'<text x="{cx}" y="{cy-6}" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">Platform</text>')
    L.append(f'<text x="{cx}" y="{cy+16}" font-family="{FONT}" font-size="12" fill="#93C5FD" text-anchor="middle">as a Product</text>')

    nodes = [
        (cx, cy - r, "1. 定义 TVP 最薄可行平台", "只封装高频共性痛点，不搞大而全", t["indigo"]),
        (cx + 290, cy, "2. 自助 API / 黄金路径", "文档清晰 · 零工单审批即开即用", t["teal"]),
        (cx, cy + r, "3. 追踪采用率与摩擦点", "NPS · 接入耗时 · 支持工单量", t["amber"]),
        (cx - 290, cy, "4. 结对共创并迭代能力", "与业务团队限时 Collaboration", t["plum"]),
    ]
    for nx, ny, nt, nd, acc in nodes:
        L.append(f'<rect x="{nx-152}" y="{ny-44}" width="304" height="88" rx="12" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.8"/>')
        L.append(f'<text x="{nx}" y="{ny-10}" font-family="{FONT}" font-size="14" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(nt)}</text>')
        L.append(f'<text x="{nx}" y="{ny+18}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(nd)}</text>')

    L.append(f'<rect x="52" y="704" width="1296" height="62" rx="10" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="700" y="741" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">⚠ 失败警示：如果平台团队靠“行政强制推广”而非“更好用的体验”获取用户，平台就会退化成全公司最痛的阻塞瓶颈。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_140_tt_triggers() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《团队拓扑》3 种交互模式切换触发矩阵（Compare · 决策表）",
        "团队交互不是一成不变的——按“探索不确定性 × 持续时长 × 退出条件”精准切换协作形态",
        "一书四图 · 团队拓扑 4/4",
    )
    cols = [
        ("Collaboration 协作", t["plum"], [
            ("适用场景", "探索未知领域、新架构联调"),
            ("典型组合", "Stream ↔ Subsystem / Platform"),
            ("建议时长", "短期（2–6 周，明确截止日）"),
            ("退出信号", "API 稳定、双方心智达成一致"),
            ("常见反模式", "常态化开会不拆分，效率瘫痪"),
        ]),
        ("X-as-a-Service 即服务", t["indigo"], [
            ("适用场景", "需求明确、标准化底座消费"),
            ("典型组合", "Stream → Platform / Subsystem"),
            ("建议时长", "长期稳态（默认首选模式）"),
            ("退出信号", "业务大改导致接口频繁突破边界"),
            ("常见反模式", "工单制人工代劳、无自助文档"),
        ]),
        ("Facilitating 赋能", t["teal"], [
            ("适用场景", "弥合新技能缺口（SRE/AI/安全）"),
            ("典型组合", "Enabling → Stream / Platform"),
            ("建议时长", "中短期（4–12 周赋能周期）"),
            ("退出信号", "目标团队已独立掌握且无阻塞"),
            ("常见反模式", "赋能组直接下场替业务写需求"),
        ]),
    ]
    cw, cg = 414, 27
    for i, (ct, acc, rows) in enumerate(cols):
        cx = 52 + i * (cw + cg)
        L.append(f'<rect x="{cx}" y="148" width="{cw}" height="528" rx="12" fill="{t["canvas"]}" stroke="{acc["fg"]}" stroke-width="1.8"/>')
        L.append(f'<rect x="{cx}" y="148" width="{cw}" height="54" rx="12" fill="{acc["fg"]}"/>')
        L.append(f'<rect x="{cx}" y="180" width="{cw}" height="22" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{cx+cw/2}" y="182" font-family="{FONT}" font-size="15" font-weight="700" fill="#FFFFFF" text-anchor="middle">{ct}</text>')
        for ri, (rk, rv) in enumerate(rows):
            ry = 220 + ri * 88
            is_bad = "反模式" in rk
            L.append(f'<rect x="{cx+18}" y="{ry}" width="{cw-36}" height="74" rx="8" fill="{t["coral"]["bg"] if is_bad else t["surface"]}" stroke="{t["coral"]["border"] if is_bad else acc["border"]}" stroke-width="1.2"/>')
            L.append(f'<text x="{cx+32}" y="{ry+26}" font-family="{FONT}" font-size="11" font-weight="700" fill="{t["coral"]["fg"] if is_bad else acc["fg"]}">{rk}</text>')
            L.append(f'<text x="{cx+32}" y="{ry+52}" font-family="{FONT}" font-size="12" fill="{t["ink"]}">{esc(rv)}</text>')

    L.append(f'<rect x="52" y="704" width="1296" height="62" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="741" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">《团队拓扑》四图完结：#99 四形态拓扑（骨架） → #138 认知负荷演化（流） → #139 平台闭环（环） → #140 交互切换矩阵（决策）</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_141_buyer_utility() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《蓝海战略》买方效用矩阵（Buyer Utility Map · 6×6 网格）",
        "横轴是客户全生命周期 6 阶段，纵轴是 6 大效用杠杆——精准定位行业未解决的“红色痛点格”",
        "一书四图 · 蓝海战略 2/4",
    )
    stages = ["1. 购买", "2. 交付", "3. 使用", "4. 补充", "5. 维护", "6. 淘汰"]
    levers = ["客户生产率", "简便易用性", "便利性", "降低风险", "趣味与形象", "环保与合规"]
    hot = {(1, 0), (0, 1), (2, 1), (3, 2), (2, 3), (4, 3), (5, 5)}
    notes = {
        (1, 0): "部署太慢", (0, 1): "采购繁琐", (2, 1): "配置晦涩",
        (3, 2): "难接生态", (2, 3): "幻觉风险", (4, 3): "升级故障", (5, 5): "数据出境",
    }

    x0, y0, lw, cw, ch = 52, 152, 196, 178, 72
    L.append(f'<rect x="{x0}" y="{y0}" width="{lw}" height="46" rx="7" fill="{t["navy"]}"/>')
    L.append(f'<text x="{x0+lw/2}" y="{y0+28}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">效用杠杆 \\ 体验阶段</text>')
    for ci, st in enumerate(stages):
        cx = x0 + lw + 10 + ci * (cw + 6)
        L.append(f'<rect x="{cx}" y="{y0}" width="{cw}" height="46" rx="7" fill="{t["indigo"]["fg"]}"/>')
        L.append(f'<text x="{cx+cw/2}" y="{y0+28}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{st}</text>')

    for ri, lv in enumerate(levers):
        ry = y0 + 56 + ri * (ch + 8)
        L.append(f'<rect x="{x0}" y="{ry}" width="{lw}" height="{ch}" rx="7" fill="{t["canvas"]}" stroke="{t["border_strong"]}" stroke-width="1.2"/>')
        L.append(f'<text x="{x0+lw/2}" y="{ry+41}" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{lv}</text>')
        for ci in range(6):
            cx = x0 + lw + 10 + ci * (cw + 6)
            is_h = (ri, ci) in hot
            L.append(f'<rect x="{cx}" y="{ry}" width="{cw}" height="{ch}" rx="7" fill="{t["coral"]["bg"] if is_h else t["surface"]}" stroke="{t["coral"]["fg"] if is_h else t["border"]}" stroke-width="{1.8 if is_h else 1}"/>')
            if is_h:
                L.append(f'<text x="{cx+cw/2}" y="{ry+32}" font-family="{FONT}" font-size="11" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">★ 蓝海切入格</text>')
                L.append(f'<text x="{cx+cw/2}" y="{ry+53}" font-family="{FONT}" font-size="11" fill="{t["ink_secondary"]}" text-anchor="middle">{notes[(ri,ci)]}</text>')
            else:
                L.append(f'<text x="{cx+cw/2}" y="{ry+40}" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="middle">行业常规</text>')

    L.append(f'<rect x="52" y="716" width="1296" height="52" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="747" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">使用方法：红色 ★ 格子代表行业普遍忽视的体验障碍，把 1–2 个红格做到极致即可打开全新蓝海空间。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_142_noncustomers() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《蓝海战略》非客户三层同心圆拓展路径（Flow · 市场扩张）",
        "打破“只在存量红海抢老客户”的局限，按由近及远 3 个圈层挖掘 10× 规模的未开发非客户群体",
        "一书四图 · 蓝海战略 3/4",
    )
    # Concentric circles on left
    cx, cy = 410, 444
    L.append(f'<circle cx="{cx}" cy="{cy}" r="270" fill="{t["amber"]["bg"]}" stroke="{t["amber"]["fg"]}" stroke-width="2"/>')
    L.append(f'<circle cx="{cx}" cy="{cy}" r="200" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["fg"]}" stroke-width="2"/>')
    L.append(f'<circle cx="{cx}" cy="{cy}" r="130" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["fg"]}" stroke-width="2"/>')
    L.append(f'<circle cx="{cx}" cy="{cy}" r="62" fill="{t["navy"]}"/>')
    L.append(f'<text x="{cx}" y="{cy-2}" font-family="{FONT}" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">现有客户</text>')
    L.append(f'<text x="{cx}" y="{cy+16}" font-family="{FONT}" font-size="10.5" fill="#93C5FD" text-anchor="middle">红海存量</text>')

    L.append(f'<text x="{cx}" y="{cy-92}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">第 1 层 · 准非客户</text>')
    L.append(f'<text x="{cx}" y="{cy-160}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">第 2 层 · 拒绝者</text>')
    L.append(f'<text x="{cx}" y="{cy-228}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["amber"]["fg"]}" text-anchor="middle">第 3 层 · 未开发层</text>')

    # Right explanation cards
    cards = [
        ("第 1 层 · 即将流失的准非客户（Soon-to-be）", "勉强在用现有方案，一有更好选择立刻跳槽；\n切入点：抓住他们最厌烦的 1 个摩擦点。", t["indigo"]),
        ("第 2 层 · 主动拒绝的非客户（Refusing）", "了解本行业方案，但因价格太高或太复杂拒绝使用；\n切入点：用 1/5 成本与零配置门槛重新激活。", t["teal"]),
        ("第 3 层 · 从未想过的未开发非客户（Unexplored）", "距离最远但体量最大，从未认为自己是目标客户；\n切入点：跨界重定义品类（如 AI 自动生成替代专业外包）。", t["amber"]),
    ]
    for i, (ct, cd, acc) in enumerate(cards):
        ky = 186 + i * 168
        L.append(f'<rect x="748" y="{ky}" width="600" height="142" rx="12" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.6"/>')
        L.append(f'<rect x="748" y="{ky}" width="6" height="142" rx="3" fill="{acc["fg"]}"/>')
        L.append(f'<text x="774" y="{ky+38}" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{acc["fg"]}">{esc(ct)}</text>')
        for li, ln in enumerate(cd.split("\n")):
            L.append(f'<text x="774" y="{ky+72+li*26}" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}">{esc(ln)}</text>')

    L.append(f'<rect x="52" y="736" width="1296" height="40" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="761" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">关键原则：不要去迎合非客户的“差异”，而要聚焦三层非客户共同的“最大公约数需求”。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_143_value_innovation() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《蓝海战略》价值创新双轮正循环（Loop · 打破成本-价值权衡）",
        "传统战略被迫在“高价值高成本”与“低价值低成本”二选一；价值创新同时做到“降成本 × 提买方价值”",
        "一书四图 · 蓝海战略 4/4",
    )
    # Left Wing: Cost Reduction
    L.append(f'<rect x="66" y="236" width="388" height="320" rx="16" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["fg"]}" stroke-width="2"/>')
    L.append(f'<text x="260" y="286" font-family="{FONT}" font-size="18" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">成本大幅下降 ↓</text>')
    L.append(f'<text x="260" y="328" font-family="{FONT}" font-size="13" fill="{t["ink"]}" text-anchor="middle">剔除（Eliminate）冗余行业惯例</text>')
    L.append(f'<text x="260" y="362" font-family="{FONT}" font-size="13" fill="{t["ink"]}" text-anchor="middle">减少（Reduce）过度设计要素</text>')
    L.append(f'<rect x="116" y="408" width="288" height="96" rx="10" fill="{t["surface"]}" stroke="{t["coral"]["border"]}" stroke-width="1.2"/>')
    L.append(f'<text x="260" y="446" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">结果：更低定价与更优毛利</text>')
    L.append(f'<text x="260" y="476" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">打开原本被高价挡在门外的非客户</text>')

    # Right Wing: Buyer Value Leap
    L.append(f'<rect x="946" y="236" width="388" height="320" rx="16" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["fg"]}" stroke-width="2"/>')
    L.append(f'<text x="1140" y="286" font-family="{FONT}" font-size="18" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">买方价值跃升 ↑</text>')
    L.append(f'<text x="1140" y="328" font-family="{FONT}" font-size="13" fill="{t["ink"]}" text-anchor="middle">增加（Raise）核心体验至远超行业</text>')
    L.append(f'<text x="1140" y="362" font-family="{FONT}" font-size="13" fill="{t["ink"]}" text-anchor="middle">创造（Create）全新无对手要素</text>')
    L.append(f'<rect x="996" y="408" width="288" height="96" rx="10" fill="{t["surface"]}" stroke="{t["teal"]["border"]}" stroke-width="1.2"/>')
    L.append(f'<text x="1140" y="446" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">结果：口碑爆发与规模效应</text>')
    L.append(f'<text x="1140" y="476" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">进一步摊薄单位成本，筑高护城河</text>')

    # Center Hub
    L.append(arrow_h(454, 586, 396, t["navy"], sw=2.6, size=8))
    L.append(arrow_h(946, 814, 396, t["navy"], sw=2.6, size=8))
    L.append(f'<circle cx="700" cy="396" r="112" fill="{t["navy"]}"/>')
    L.append(f'<text x="700" y="388" font-family="{FONT}" font-size="20" font-weight="700" fill="#FFFFFF" text-anchor="middle">价值创新</text>')
    L.append(f'<text x="700" y="416" font-family="{FONT}" font-size="12.5" fill="#93C5FD" text-anchor="middle">Value Innovation</text>')

    # Bottom Return Loop
    L.append(f'<polyline points="1140,556 1140,626 260,626 260,556" fill="none" stroke="{t["indigo"]["fg"]}" stroke-width="2.2" stroke-dasharray="7,4"/>')
    L.append(f'<rect x="520" y="608" width="360" height="34" rx="17" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["fg"]}" stroke-width="1.4"/>')
    L.append(f'<text x="700" y="630" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">规模越大 → 单位边际成本越低 → 价值越难被追赶</text>')

    L.append(f'<rect x="52" y="704" width="1296" height="62" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="741" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">《蓝海战略》四图完结：#141 买方效用矩阵（骨架） → #142 非客户三层（扩张流） → #143 价值创新（闭环） → #104 战略画布（对比）</text>')
    L.append("</svg>")
    return "\n".join(L)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("138-suite-tt-cognitive-load-evolution.svg", gen_138_tt_evolution()),
        ("139-suite-tt-platform-feedback-loop.svg", gen_139_tt_platform_loop()),
        ("140-suite-tt-interaction-triggers.svg", gen_140_tt_triggers()),
        ("141-suite-bo-buyer-utility-map.svg", gen_141_buyer_utility()),
        ("142-suite-bo-three-tiers-noncustomers.svg", gen_142_noncustomers()),
        ("143-suite-bo-value-innovation-loop.svg", gen_143_value_innovation()),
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
