#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 5 Product Executive Presentation SVGs (#121-#125) in Design System v2:
  121: Feature Adoption vs Frequency Audit Matrix (Intercom/Amplitude style)
  122: Emotional User Journey Map (6 stages x mood curve x 4 swimlanes)
  123: Multi-Dimensional Competitive Teardown Scorecard
  124: Market Segmentation x Persona x Penetration Matrix
  125: Industry Value Pool Shift (2023 -> 2027 Profit Pool Migration)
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


def gen_121_feature_audit() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "产品功能渗透率 × 使用频次四象限诊断图（Feature Audit）",
        "Intercom / Amplitude 经典产品复盘图 · 决定哪些功能继续重投、哪些做引导拉活、哪些果断下线减债",
        "产品高管汇报 · 6/10",
    )

    px, py, pw, ph = 112, 148, 860, 500
    mx, my = px + pw / 2, py + ph / 2
    L.append(f'<rect x="{px}" y="{py}" width="{pw/2}" height="{ph/2}" fill="{t["indigo"]["bg"]}"/>')
    L.append(f'<rect x="{mx}" y="{py}" width="{pw/2}" height="{ph/2}" fill="{t["teal"]["bg"]}"/>')
    L.append(f'<rect x="{px}" y="{my}" width="{pw/2}" height="{ph/2}" fill="{t["coral"]["bg"]}"/>')
    L.append(f'<rect x="{mx}" y="{my}" width="{pw/2}" height="{ph/2}" fill="{t["amber"]["bg"]}"/>')
    L.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="none" stroke="{t["border_strong"]}" stroke-width="1.5"/>')
    L.append(f'<line x1="{mx}" y1="{py}" x2="{mx}" y2="{py+ph}" stroke="{t["border_strong"]}" stroke-width="1.4" stroke-dasharray="6,4"/>')
    L.append(f'<line x1="{px}" y1="{my}" x2="{px+pw}" y2="{my}" stroke="{t["border_strong"]}" stroke-width="1.4" stroke-dasharray="6,4"/>')

    L.append(f'<text x="{px+18}" y="{py+26}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["indigo"]["fg"]}">高频小众 · 垂直专业工具</text>')
    L.append(f'<text x="{px+pw-18}" y="{py+26}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="end">核心明星 · 全员高频价值</text>')
    L.append(f'<text x="{px+18}" y="{py+ph-16}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["coral"]["fg"]}">低频低渗透 · 僵尸待砍区</text>')
    L.append(f'<text x="{px+pw-18}" y="{py+ph-16}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["amber"]["fg"]}" text-anchor="end">高渗透低频 · 基础刚需区</text>')

    pts = [
        (px+730, py+84, "全局搜索", t["teal"]["fg"]),
        (px+640, py+136, "协作文档", t["teal"]["fg"]),
        (px+780, py+168, "实时通知", t["teal"]["fg"]),
        (px+560, py+198, "AI 总结", t["teal"]["fg"]),
        (px+220, py+96, "API Webhook", t["indigo"]["fg"]),
        (px+160, py+158, "SQL 高级查询", t["indigo"]["fg"]),
        (px+310, py+192, "批量导出", t["indigo"]["fg"]),
        (px+690, py+340, "SSO / 权限", t["amber"]["fg"]),
        (px+590, py+404, "账单发票", t["amber"]["fg"]),
        (px+160, py+340, "主题换肤", t["coral"]["fg"]),
        (px+260, py+408, "旧版甘特", t["coral"]["fg"]),
        (px+110, py+436, "RSS 订阅", t["coral"]["fg"]),
    ]
    for dx, dy, lbl, col in pts:
        L.append(f'<circle cx="{dx}" cy="{dy}" r="7" fill="{col}" stroke="#FFFFFF" stroke-width="2"/>')
        L.append(f'<text x="{dx}" y="{dy-12}" font-family="{FONT}" font-size="11" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{lbl}</text>')

    L.append(f'<text x="46" y="{py+ph/2}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle" transform="rotate(-90 46 {py+ph/2})">人均使用频次（低 → 高）</text>')
    L.append(f'<text x="{px+pw/2}" y="{py+ph+26}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">活跃用户渗透率（低 → 高）</text>')

    actions = [
        ("核心明星（重投 50%）", "AI 总结正从右上边缘快速上升，下季度重点打磨速度与引用准确度。", t["teal"]),
        ("高频小众（做引导 25%）", "SQL 与 Webhook 留存极高，适合做成模板降低门槛，推向更大客群。", t["indigo"]),
        ("僵尸功能（下线减债）", "RSS 订阅、旧版甘特渗透 < 4% 且维护昂贵，Q2 发公告优雅退市。", t["coral"]),
    ]
    for i, (at, ad, acc) in enumerate(actions):
        ay = 160 + i * 164
        L.append(f'<rect x="1004" y="{ay}" width="344" height="142" rx="12" fill="{t["canvas"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="1004" y="{ay}" width="5" height="142" rx="2.5" fill="{acc["fg"]}"/>')
        L.append(f'<text x="1026" y="{ay+36}" font-family="{FONT}" font-size="14" font-weight="700" fill="{acc["fg"]}">{esc(at)}</text>')
        L.append(f'<text x="1026" y="{ay+68}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(ad[:17])}</text>')
        L.append(f'<text x="1026" y="{ay+94}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(ad[17:])}</text>')

    L.append(f'<rect x="52" y="726" width="1296" height="44" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="753" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">核心心法：做减法比做加法更能提升产品体验——每季度至少评审一次左下角僵尸区，释放研发维护负荷。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_122_emotional_journey() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "端到端用户旅程图（Emotional User Journey Map · 含情绪曲线）",
        "将用户体验拆解为 6 个阶段：上方情绪曲线一眼定位“波谷崩溃点”，下方泳道精准对齐痛点与机会",
        "产品高管汇报 · 7/10",
    )

    stages = ["1. 认知发现", "2. 评估对比", "3. 注册接入", "4. 首次价值", "5. 团队协作", "6. 续费增购"]
    moods = [0.62, 0.50, 0.24, 0.86, 0.78, 0.68]  # 0=frustrated, 1=delighted
    actions = ["看到博客评测", "对比竞品定价", "配置 SSO/权限", "跑通首个报表", "拉同事进看板", "提交年度采购"]
    touch = ["SEO / 社媒", "官网 / 定价页", "向导 / 文档", "产品内模板", "IM / 分享链接", "CSM / 合同流"]
    pains = ["案例偏泛", "TCO 难估算", "★ 权限报错卡死", "—", "外部访客要注册", "安全问卷繁琐"]
    opps = ["场景化视频", "在线 ROI 计算器", "AI 自动检测配置", "强化庆祝反馈", "免登只读分享", "预置 SOC2 包"]

    gx0, gw = 164, 1184
    col_w = gw / 6.0 - 8
    gap = 8

    # Column Headers
    xs = []
    for i, st in enumerate(stages):
        cx = gx0 + i * (col_w + gap)
        xs.append(cx + col_w / 2)
        L.append(f'<rect x="{cx}" y="132" width="{col_w}" height="40" rx="8" fill="{t["navy"]}"/>')
        L.append(f'<text x="{cx+col_w/2}" y="157" font-family="{FONT}" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">{st}</text>')

    # Emotion Curve Zone
    ey, eh = 186, 168
    L.append(f'<rect x="52" y="{ey}" width="100" height="{eh}" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="102" y="{ey+34}" font-family="{FONT}" font-size="11" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">开心 😊</text>')
    L.append(f'<text x="102" y="{ey+eh/2+4}" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="middle">情绪基线</text>')
    L.append(f'<text x="102" y="{ey+eh-20}" font-family="{FONT}" font-size="11" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">沮丧 😣</text>')

    L.append(f'<rect x="{gx0}" y="{ey}" width="{gw}" height="{eh}" rx="8" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1"/>')
    L.append(f'<line x1="{gx0}" y1="{ey+eh/2}" x2="{gx0+gw}" y2="{ey+eh/2}" stroke="{t["border_strong"]}" stroke-width="1" stroke-dasharray="5,4"/>')

    pts = [(x, ey + eh * (1 - m)) for x, m in zip(xs, moods)]
    L.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="none" stroke="{t["indigo"]["fg"]}" stroke-width="3.2"/>')
    for i, ((px, py), m) in enumerate(zip(pts, moods)):
        col = t["coral"]["fg"] if m < 0.35 else (t["teal"]["fg"] if m > 0.75 else t["indigo"]["fg"])
        L.append(f'<circle cx="{px}" cy="{py}" r="8" fill="{col}" stroke="#FFFFFF" stroke-width="2.5"/>')
        if m < 0.35:
            L.append(f'<rect x="{px-48}" y="{py+14}" width="96" height="22" rx="11" fill="{t["coral"]["fg"]}"/>')
            L.append(f'<text x="{px}" y="{py+29}" font-family="{FONT}" font-size="10" font-weight="700" fill="#FFFFFF" text-anchor="middle">最大流失谷底</text>')

    # 4 Swimlanes below
    lanes = [
        ("用户行为", actions, t["slate_a"], False),
        ("核心触点", touch, t["slate_a"], False),
        ("关键痛点", pains, t["coral"], True),
        ("改进机会", opps, t["indigo"], True),
    ]
    ly0, lh, lgap = 374, 80, 12
    for li, (lname, vals, acc, highlight) in enumerate(lanes):
        ly = ly0 + li * (lh + lgap)
        L.append(f'<rect x="52" y="{ly}" width="100" height="{lh}" rx="8" fill="{acc["bg"]}" stroke="{acc["border"]}" stroke-width="1.3"/>')
        L.append(f'<text x="102" y="{ly+45}" font-family="{FONT}" font-size="13" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{lname}</text>')
        for i, val in enumerate(vals):
            cx = gx0 + i * (col_w + gap)
            is_hot = "★" in val
            bg = t["coral"]["bg"] if is_hot else (acc["bg"] if highlight and li == 3 else t["surface"])
            bd = t["coral"]["fg"] if is_hot else (acc["border"] if highlight else t["border"])
            L.append(f'<rect x="{cx}" y="{ly}" width="{col_w}" height="{lh}" rx="8" fill="{bg}" stroke="{bd}" stroke-width="{1.8 if is_hot else 1.1}"/>')
            fg = t["coral"]["fg"] if is_hot else (t["indigo"]["fg"] if li == 3 else t["ink_secondary"])
            L.append(f'<text x="{cx+col_w/2}" y="{ly+45}" font-family="{FONT}" font-size="12" font-weight="{700 if is_hot or li==3 else 500}" fill="{fg}" text-anchor="middle">{esc(val)}</text>')

    L.append(f'<rect x="52" y="746" width="1296" height="36" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="769" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">行动聚焦：修复情绪谷底「阶段 3 · 权限配置报错」，预计将首次价值达成率（Aha Moment）从 38% 提升至 61%。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_123_scorecard() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "多维竞品深度拆解记分卡（Competitive Teardown Scorecard）",
        "6 大评估维度加权评分（5 点制圆点图）+ 综合竞争力总分条 · 汇报时直观回答“为什么客户选我们”",
        "产品高管汇报 · 8/10",
    )

    dims = [
        ("核心性能与延迟 (25%)", [5, 3, 4, 2]),
        ("AI 原生工作流深度 (20%)", [5, 2, 3, 3]),
        ("开箱即用体验 (15%)", [4, 2, 4, 4]),
        ("企业安全与合规 (15%)", [4, 5, 3, 2]),
        ("生态集成开放性 (15%)", [4, 4, 3, 3]),
        ("总体性价比 TCO (10%)", [5, 2, 3, 4]),
    ]
    vendors = ["本品（我方）", "老牌龙头 A", "挑战者 B", "轻量工具 C"]
    totals = [4.55, 3.05, 3.40, 2.85]

    x0, y0 = 64, 148
    w_dim, w_v = 330, 235
    row_h = 66

    # Table Header
    L.append(f'<rect x="{x0}" y="{y0}" width="{w_dim}" height="48" rx="7" fill="{t["navy"]}"/>')
    L.append(f'<text x="{x0+20}" y="{y0+29}" font-family="{FONT}" font-size="13" font-weight="700" fill="#FFFFFF">评估维度与权重</text>')
    for vi, vn in enumerate(vendors):
        vx = x0 + w_dim + 10 + vi * (w_v + 8)
        bg = t["indigo"]["fg"] if vi == 0 else t["slate"]
        L.append(f'<rect x="{vx}" y="{y0}" width="{w_v}" height="48" rx="7" fill="{bg}"/>')
        L.append(f'<text x="{vx+w_v/2}" y="{y0+29}" font-family="{FONT}" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">{vn}</text>')

    for ri, (dname, scores) in enumerate(dims):
        ry = y0 + 58 + ri * (row_h + 8)
        L.append(f'<rect x="{x0}" y="{ry}" width="{w_dim}" height="{row_h}" rx="7" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1"/>')
        L.append(f'<text x="{x0+20}" y="{ry+38}" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["ink"]}">{esc(dname)}</text>')
        for vi, sc in enumerate(scores):
            vx = x0 + w_dim + 10 + vi * (w_v + 8)
            L.append(f'<rect x="{vx}" y="{ry}" width="{w_v}" height="{row_h}" rx="7" fill="{t["indigo"]["bg"] if vi==0 else t["surface"]}" stroke="{t["indigo"]["border"] if vi==0 else t["border"]}" stroke-width="1.2"/>')
            # 5 dots
            dot_color = t["indigo"]["fg"] if vi == 0 else t["teal"]["fg"] if sc >= 4 else t["slate_a"]["fg"]
            for di in range(5):
                dx = vx + 52 + di * 28
                fill = dot_color if di < sc else "#E2E8F0"
                L.append(f'<circle cx="{dx}" cy="{ry+33}" r="8" fill="{fill}"/>')
            L.append(f'<text x="{vx+206}" y="{ry+38}" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{sc}.0</text>')

    # Weighted Total Row
    ty = y0 + 58 + len(dims) * (row_h + 8) + 8
    L.append(f'<rect x="{x0}" y="{ty}" width="{w_dim}" height="74" rx="8" fill="{t["navy"]}"/>')
    L.append(f'<text x="{x0+20}" y="{ty+43}" font-family="{FONT}" font-size="14.5" font-weight="700" fill="#FFFFFF">加权综合得分（满分 5.0）</text>')
    for vi, tot in enumerate(totals):
        vx = x0 + w_dim + 10 + vi * (w_v + 8)
        col = t["indigo"]["fg"] if vi == 0 else t["slate_a"]["fg"]
        L.append(f'<rect x="{vx}" y="{ty}" width="{w_v}" height="74" rx="8" fill="{t["surface"]}" stroke="{col}" stroke-width="2"/>')
        L.append(f'<text x="{vx+w_v/2}" y="{ty+34}" font-family="{FONT}" font-size="22" font-weight="700" fill="{col}" text-anchor="middle">{tot:.2f}</text>')
        bar_w = (w_v - 40) * (tot / 5.0)
        L.append(f'<rect x="{vx+20}" y="{ty+48}" width="{w_v-40}" height="10" rx="5" fill="#E2E8F0"/>')
        L.append(f'<rect x="{vx+20}" y="{ty+48}" width="{bar_w:.1f}" height="10" rx="5" fill="{col}"/>')

    L.append(f'<rect x="64" y="726" width="1284" height="48" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="706" y="755" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">胜负手结论：我方在「性能 + AI 原生工作流 + TCO」三大高权重维度形成代差；唯一短板「企业合规」补齐 SOC2/ISO 后可全面替代龙头 A。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_124_segmentation() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "市场细分 × 核心人群画像 × 渗透率矩阵（Segmentation Matrix）",
        "一页看清 4 类核心客群的市场盘子、当前渗透率、决策链条、获客渠道与客单价贡献",
        "产品高管汇报 · 9/10",
    )

    segs = [
        ("大型企业 Enterprise", "500+ 人 · 多区域合规", "$14.0B", 0.22, "$95K / yr", "安全合规、私有化、SLA", "CIO + 安全 + 业务VP", "直销 + 生态集成", t["navy"]),
        ("成长型 SaaS Mid-Market", "50–500 人 · 高速迭代", "$11.2B", 0.48, "$28K / yr", "提效降本、快速上线", "VP Eng / 技术总监", "PLG + 内部销售", t["indigo"]["fg"]),
        ("中小商家 SMB", "10–50 人 · 成本敏感", "$7.5B", 0.31, "$3.6K / yr", "开箱即用、免运维", "老板 / 业务负责人", "SEO + 渠道代理", t["teal"]["fg"]),
        ("个人创作者 Prosumer", "1–10 人 · 高频尝鲜", "$3.8B", 0.64, "$240 / yr", "AI 惊喜感、免费试用", "本人直接拍板", "社媒裂变 + 开源", t["amber"]["fg"]),
    ]

    cw, cg = 309, 20
    for i, (name, sub, tam, pen, arpu, pain, dm, ch, col) in enumerate(segs):
        cx = 52 + i * (cw + cg)
        cy = 146
        L.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="552" rx="12" fill="{t["surface"]}" stroke="{t["border_strong"]}" stroke-width="1.4"/>')
        # Header band
        L.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="74" rx="12" fill="{col}"/>')
        L.append(f'<rect x="{cx}" y="{cy+44}" width="{cw}" height="30" fill="{col}"/>')
        L.append(f'<text x="{cx+cw/2}" y="{cy+32}" font-family="{FONT}" font-size="14.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(name)}</text>')
        L.append(f'<text x="{cx+cw/2}" y="{cy+56}" font-family="{FONT}" font-size="11.5" fill="#E2E8F0" text-anchor="middle">{esc(sub)}</text>')

        # TAM & ARPU row
        L.append(f'<text x="{cx+20}" y="{cy+110}" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}">市场规模 TAM</text>')
        L.append(f'<text x="{cx+20}" y="{cy+136}" font-family="{FONT}" font-size="20" font-weight="700" fill="{t["ink"]}">{tam}</text>')
        L.append(f'<text x="{cx+cw-20}" y="{cy+110}" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="end">目标 ARPU</text>')
        L.append(f'<text x="{cx+cw-20}" y="{cy+136}" font-family="{FONT}" font-size="16" font-weight="700" fill="{col}" text-anchor="end">{arpu}</text>')

        # Penetration bar
        L.append(f'<text x="{cx+20}" y="{cy+182}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{t["ink"]}">当前目标渗透率：{int(pen*100)}%</text>')
        L.append(f'<rect x="{cx+20}" y="{cy+194}" width="{cw-40}" height="14" rx="7" fill="#E2E8F0"/>')
        L.append(f'<rect x="{cx+20}" y="{cy+194}" width="{(cw-40)*pen:.1f}" height="14" rx="7" fill="{col}"/>')

        # Structured attribute rows
        attrs = [("核心痛点", pain), ("决策链", dm), ("主力渠道", ch)]
        for ai, (ak, av) in enumerate(attrs):
            ay = cy + 240 + ai * 96
            L.append(f'<rect x="{cx+18}" y="{ay}" width="{cw-36}" height="78" rx="8" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1"/>')
            L.append(f'<text x="{cx+32}" y="{ay+28}" font-family="{FONT}" font-size="11" font-weight="700" fill="{t["ink_muted"]}">{ak}</text>')
            L.append(f'<text x="{cx+32}" y="{ay+56}" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["ink"]}">{esc(av)}</text>')

    L.append(f'<rect x="52" y="726" width="1296" height="46" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="754" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">战略取舍：个人客群负责自然口碑与漏斗蓄水，Mid-Market 是当下现金流引擎，Enterprise 是未来 3 年估值天花板。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_125_value_pool_shift() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "产业链价值池迁移图（Profit Pool Shift · 2023 → 2027E）",
        "麦肯锡战略经典 · 用平滑比例彩带追踪行业利润池从“通用软件与硬件”向“垂直 AI 应用与数据”大迁移",
        "市场报告招牌图 · 10/10",
    )

    layers = [
        ("垂直 AI 应用 & Agent", 0.10, 0.34, t["indigo"]["fg"], t["indigo"]["ribbon"]),
        ("数据 / 语义与评测层", 0.18, 0.24, t["teal"]["fg"], t["teal"]["ribbon"]),
        ("通用 SaaS 与中间件", 0.40, 0.20, t["amber"]["fg"], t["amber"]["ribbon"]),
        ("基础算力与云硬件", 0.32, 0.22, t["slate_a"]["fg"], t["slate_a"]["ribbon"]),
    ]

    x_left, x_right, bw = 220, 740, 210
    y0, total_h = 186, 468

    L.append(f'<text x="{x_left+bw/2}" y="{y0-28}" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["ink"]}" text-anchor="middle">2023 利润池（$180B）</text>')
    L.append(f'<text x="{x_right+bw/2}" y="{y0-28}" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["ink"]}" text-anchor="middle">2027E 利润池（$420B）</text>')

    yl = y0
    yr = y0
    for name, s1, s2, col, rib in layers:
        h1 = total_h * s1
        h2 = total_h * s2
        # Smooth cubic-bezier ribbon connecting left -> right
        rx1, rx2 = x_left + bw, x_right
        cx = (rx1 + rx2) / 2
        d = f"M {rx1} {yl} C {cx} {yl}, {cx} {yr}, {rx2} {yr} L {rx2} {yr+h2} C {cx} {yr+h2}, {cx} {yl+h1}, {rx1} {yl+h1} Z"
        L.append(f'<path d="{d}" fill="{rib}"/>')

        # Left block
        L.append(f'<rect x="{x_left}" y="{yl}" width="{bw}" height="{h1}" rx="4" fill="{col}" stroke="#FFFFFF" stroke-width="2"/>')
        L.append(f'<text x="{x_left-18}" y="{yl+h1/2+4}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["ink"]}" text-anchor="end">{esc(name)}</text>')
        L.append(f'<text x="{x_left+bw/2}" y="{yl+h1/2+5}" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">{int(s1*100)}%</text>')

        # Right block
        L.append(f'<rect x="{x_right}" y="{yr}" width="{bw}" height="{h2}" rx="4" fill="{col}" stroke="#FFFFFF" stroke-width="2"/>')
        L.append(f'<text x="{x_right+bw/2}" y="{yr+h2/2+5}" font-family="{FONT}" font-size="15" font-weight="700" fill="#FFFFFF" text-anchor="middle">{int(s2*100)}%</text>')

        delta = int(round((s2 - s1) * 100))
        d_txt = f"+{delta}pp" if delta > 0 else f"{delta}pp"
        d_col = t["teal"]["fg"] if delta > 0 else t["coral"]["fg"]
        L.append(f'<text x="{x_right+bw+16}" y="{yr+h2/2+5}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{d_col}">{d_txt}</text>')

        yl += h1
        yr += h2

    # Right Insight Sidebar
    cards = [
        ("最大赢家：垂直 AI +24pp", "利润正从卖“功能按钮”转向卖“直接业务结果”的自治 Agent。", t["indigo"]),
        ("稳健护城河：数据层 +6pp", "行业私有知识库、上下文图谱与评测飞轮成为最难替代的资产。", t["teal"]),
        ("承压区：通用 SaaS -20pp", "按人头收费模式受 AI 提效冲击，必须尽快切向按结果/用量定价。", t["coral"]),
    ]
    for i, (ct, cd, acc) in enumerate(cards):
        cy = 186 + i * 160
        L.append(f'<rect x="1032" y="{cy}" width="316" height="140" rx="12" fill="{t["canvas"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="1032" y="{cy}" width="5" height="140" rx="2.5" fill="{acc["fg"]}"/>')
        L.append(f'<text x="1052" y="{cy+36}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{acc["fg"]}">{esc(ct)}</text>')
        L.append(f'<text x="1052" y="{cy+68}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(cd[:15])}</text>')
        L.append(f'<text x="1052" y="{cy+92}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(cd[15:])}</text>')

    L.append(f'<rect x="52" y="716" width="1296" height="48" rx="10" fill="{t["navy"]}"/>')
    L.append(f'<text x="700" y="745" font-family="{FONT}" font-size="13" font-weight="600" fill="#F8FAFC" text-anchor="middle">战略卡位：顺着利润池迁移方向，把研发投入从“传统 CRUD 页面堆砌”坚定转向「垂直 Agent + 私有数据闭环 + 按结果计费」。</text>')
    L.append("</svg>")
    return "\n".join(L)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("121-prd-feature-adoption-audit.svg", gen_121_feature_audit()),
        ("122-prd-emotional-journey-map.svg", gen_122_emotional_journey()),
        ("123-prd-competitive-scorecard.svg", gen_123_scorecard()),
        ("124-prd-segmentation-persona.svg", gen_124_segmentation()),
        ("125-mkt-value-pool-shift.svg", gen_125_value_pool_shift()),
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
