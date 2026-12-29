# -*- coding: utf-8 -*-
"""Generate Chapter 13: Business / Product / Ops / Market & LLM Architecture (95-102).

All SVGs follow Feishu native-editable rules:
- Native shapes only (rect rx, circle, ellipse, line, polyline, path, text)
- No filter, clipPath, mask, pattern, foreignObject, script, opacity
- No marker-end on thick lines (stroke-width > 4)
- Restrained Design System palette from design_tokens.py
"""
import sys
import xml.sax.saxutils as sx
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from design_tokens import TOKENS, FORBIDDEN_SVG_TAGS  # noqa: E402

OUT_DIR = ROOT / "sources"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def esc(s: str) -> str:
    return sx.escape(s)


class S:
    def __init__(self, w: int, h: int, title: str, subtitle: str):
        self.w = w
        self.h = h
        self.p = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">',
            "<defs>",
            self._marker("arr-slate", "#475569"),
            self._marker("arr-indigo", TOKENS["indigo"]["fg"]),
            self._marker("arr-teal", TOKENS["teal"]["fg"]),
            self._marker("arr-coral", TOKENS["coral"]["fg"]),
            self._marker("arr-amber", TOKENS["amber"]["fg"]),
            self._marker("arr-plum", TOKENS["plum"]["fg"]),
            "</defs>",
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="{TOKENS["canvas"]}"/>',
            f'<rect x="0" y="0" width="{w}" height="6" fill="{TOKENS["slate"]}"/>',
            f'<text x="40" y="46" font-size="22" font-weight="700" fill="{TOKENS["ink"]}">{esc(title)}</text>',
            f'<text x="40" y="72" font-size="13" fill="{TOKENS["ink_secondary"]}">{esc(subtitle)}</text>',
            f'<line x1="40" y1="86" x2="{w - 40}" y2="86" stroke="{TOKENS["border"]}" stroke-width="1.2"/>',
        ]

    @staticmethod
    def _marker(mid: str, color: str) -> str:
        return (
            f'<marker id="{mid}" markerWidth="9" markerHeight="9" refX="7.5" refY="4" orient="auto">'
            f'<path d="M0 0 L8 4 L0 8 z" fill="{color}"/></marker>'
        )

    def r(self, x, y, w, h, fill="#FFFFFF", stroke="#DFE3EA", sw=1.4, rx=8, dash=""):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.p.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'
        )

    def bar(self, x, y, w, h, fill, rx=3):
        self.p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>')

    def circle(self, cx, cy, rad, fill="#FFFFFF", stroke="#DFE3EA", sw=1.5, dash=""):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.p.append(
            f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'
        )

    def t(self, x, y, s, fs=12.5, c="#111827", a="middle", b=False, lh=1.32):
        fw = ' font-weight="700"' if b else ""
        ls = s.split("\n")
        st = fs * lh
        top = y - (len(ls) - 1) * st / 2
        for i, ln in enumerate(ls):
            self.p.append(
                f'<text x="{x}" y="{top + i * st:.1f}" text-anchor="{a}" '
                f'font-size="{fs}"{fw} fill="{c}">{esc(ln)}</text>'
            )

    def l(self, x1, y1, x2, y2, stroke="#475569", sw=1.8, arrow=False, mk="arr-slate", dash=""):
        assert not (arrow and sw > 4), f"marker-end forbidden when stroke-width={sw} > 4"
        m = f' marker-end="url(#{mk})"' if arrow else ""
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.p.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
            f'stroke-width="{sw}"{da}{m}/>'
        )

    def pl(self, pts, stroke="#475569", sw=1.8, arrow=False, mk="arr-slate", dash=""):
        assert not (arrow and sw > 4), f"marker-end forbidden when stroke-width={sw} > 4"
        m = f' marker-end="url(#{mk})"' if arrow else ""
        da = f' stroke-dasharray="{dash}"' if dash else ""
        pstr = " ".join(f"{x},{y}" for x, y in pts)
        self.p.append(
            f'<polyline points="{pstr}" fill="none" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linejoin="round"{da}{m}/>'
        )

    def pill(self, x, y, w, h, text, bg, fg, br=None, fs=11, b=True):
        self.r(x, y, w, h, fill=bg, stroke=br or bg, sw=1.1, rx=h / 2)
        self.t(x + w / 2, y + h / 2 + 4, text, fs=fs, c=fg, b=b)

    def card(self, x, y, w, h, title, sub="", accent="#2B5CE6", bg="#FFFFFF", br="#DFE3EA",
             tfs=13, sfs=11, title_y=None, sub_y=None):
        self.r(x, y, w, h, fill=bg, stroke=br, sw=1.4, rx=8)
        self.bar(x, y, w, 5, accent, 2)
        if sub:
            ty = title_y if title_y is not None else y + h * 0.36
            sy = sub_y if sub_y is not None else y + h * 0.68
            self.t(x + w / 2, ty, title, tfs, TOKENS["ink"], "middle", True)
            self.t(x + w / 2, sy, sub, sfs, TOKENS["ink_secondary"], "middle", False)
        else:
            self.t(x + w / 2, y + h / 2 + 4, title, tfs, TOKENS["ink"], "middle", True)

    def zone(self, x, y, w, h, label, accent=None, bg="#FFFFFF", br=None, dash=""):
        self.r(x, y, w, h, fill=bg, stroke=br or TOKENS["border"], sw=1.5, rx=10, dash=dash)
        if accent:
            self.bar(x, y, w, 4, accent, 2)
        self.t(x + 18, y + 26, label, 13.5, TOKENS["ink"], "start", True)

    def save(self, name: str):
        self.p.append("</svg>")
        svg = "\n".join(self.p)
        # Safety check
        for tag in FORBIDDEN_SVG_TAGS:
            assert f"<{tag}" not in svg, f"Forbidden tag <{tag}> in {name}"
        assert "opacity=" not in svg, f"Forbidden opacity attribute in {name}"
        out = OUT_DIR / name
        out.write_text(svg, encoding="utf-8")
        print(f"SAVED {name} ({len(svg)} bytes)")


# ---------------------------------------------------------------------------
# #95 Business Model, Unit Economics Waterfall & Cashflow Closed-Loop
# ---------------------------------------------------------------------------
def gen_95():
    g = S(
        1400, 800,
        "商业模式、单位经济模型（Unit Economics）与现金流闭环",
        "多商户 B2B2C 本地生活平台稳态基准 · 单笔 $100 GMV 拆解与负营运资本周期",
    )

    # Zone 1: Compact Business Model Summary (Top-Left)
    g.zone(40, 108, 396, 424, "1. 商业模式核心要素（4-Block Frame）", TOKENS["indigo"]["fg"])
    blocks = [
        ("Who · 目标客群", "SMB 独立商户与连锁品牌\n本地高意图消费人群", TOKENS["indigo"]),
        ("Value · 核心价值", "内容种草 → 到店核销闭环\n确定性增量客流与数字化工具", TOKENS["teal"]),
        ("Monetization · 变现组合", "佣金 Take Rate 8.5% + 广告 3.2%\n商户 SaaS 订阅 $49/mo", TOKENS["amber"]),
        ("Moat · 护城河", "超本地供需密度（双边网络效应）\n履约信任与交易数据飞轮", TOKENS["plum"]),
    ]
    by = 152
    for title, desc, tok in blocks:
        g.r(60, by, 356, 82, fill=tok["bg"], stroke=tok["border"], sw=1.3, rx=8)
        g.bar(60, by, 6, 82, tok["fg"], 3)
        g.t(82, by + 28, title, 13, TOKENS["ink"], "start", True)
        g.t(82, by + 56, desc, 11.5, TOKENS["ink_secondary"], "start", False, lh=1.32)
        by += 92

    # Zone 2: Unit Economics Waterfall per $100 GMV (Top-Right)
    g.zone(460, 108, 900, 424, "2. 单笔订单单位经济瀑布图（Per $100 GMV Order）", TOKENS["teal"]["fg"])

    # KPI badges row
    kpis = [
        ("LTV : CAC = 4.2x", TOKENS["teal"]),
        ("Payback = 4.8 mo", TOKENS["indigo"]),
        ("Annual Retention = 64%", TOKENS["plum"]),
    ]
    kx = 918
    for label, tok in kpis:
        g.pill(kx, 124, 140, 26, label, tok["bg"], tok["fg"], tok["border"], fs=10.8)
        kx += 148

    # Chart baseline & scale ($0 -> y=422, $12 -> y=194 => 19 px per $)
    base_y = 422
    scale = 19.0
    g.l(496, base_y, 1326, base_y, TOKENS["border_strong"], 1.5)
    for tick in [0, 3, 6, 9, 12]:
        ty = base_y - tick * scale
        if tick > 0:
            g.l(496, ty, 1326, ty, TOKENS["border"], 0.9, dash="4,4")
        g.t(486, ty + 4, f"${tick}", 10.5, TOKENS["ink_muted"], "end")

    # (label, start, end, val_txt, tok, is_total)
    steps = [
        ("毛收入\nTake+Ads", 0.00, 11.70, "+$11.70", TOKENS["indigo"], True),
        ("支付风控\nPayment", 11.70, 9.85, "-$1.85", TOKENS["coral"], False),
        ("补贴券分摊\nSubsidy", 9.85, 7.45, "-$2.40", TOKENS["coral"], False),
        ("履约客服\nFulfill", 7.45, 6.10, "-$1.35", TOKENS["coral"], False),
        ("CM1 订单\n贡献毛利", 0.00, 6.10, "+$6.10\n(52%)", TOKENS["teal"], True),
        ("摊销 CAC\n12mo", 6.10, 3.80, "-$2.30", TOKENS["amber"], False),
        ("CM2 净\n贡献利润", 0.00, 3.80, "+$3.80\n(32%)", TOKENS["teal"], True),
    ]

    bw = 82
    gap = 32
    sx_start = 524
    for i, (lbl, s_v, e_v, vtxt, tok, is_tot) in enumerate(steps):
        bx = sx_start + i * (bw + gap)
        top_v = max(s_v, e_v)
        bot_v = min(s_v, e_v)
        y_top = base_y - top_v * scale
        h_bar = max((top_v - bot_v) * scale, 4)
        fill = tok["fg"] if is_tot else tok["bg"]
        stroke = tok["fg"]
        g.r(bx, y_top, bw, h_bar, fill=fill, stroke=stroke, sw=1.6, rx=4)

        # Value label above bar
        val_lines = len(vtxt.split("\n"))
        vy = y_top - (18 if val_lines == 2 else 11)
        g.t(bx + bw / 2, vy, vtxt, 11.5, tok["fg"], "middle", True, lh=1.18)

        # Axis label
        g.t(bx + bw / 2, base_y + 24, lbl, 11.2, TOKENS["ink"], "middle", is_tot, lh=1.25)

        # Connector dashed line to next bar
        if i < len(steps) - 1:
            conn_v = e_v
            cy = base_y - conn_v * scale
            g.l(bx + bw, cy, bx + bw + gap, cy, TOKENS["ink_muted"], 1.1, dash="3,3")

    # Small footnote inside waterfall panel
    g.r(504, 476, 822, 38, fill=TOKENS["tint"], stroke=TOKENS["border"], sw=1, rx=6)
    g.t(
        915, 500,
        "口径说明：GMV=$100 为单笔实付基准；CM1 衡量交易自身造血能力，CM2 扣除 12 个月摊销获客成本后净贡献 32%。",
        11.2, TOKENS["ink_secondary"], "middle", False,
    )

    # Zone 3: Cashflow & Working-Capital Closed-Loop (Bottom)
    g.zone(40, 556, 1320, 208, "3. 现金流与营运资本闭环（Working-Capital Closed-Loop）", TOKENS["navy"])

    g.pill(
        960, 570, 380, 28,
        "Negative Working Capital: -11 Days (DSO 0d vs DPO 11d)",
        TOKENS["teal"]["bg"], TOKENS["teal"]["fg"], TOKENS["teal"]["border"], fs=11.2,
    )

    cf_steps = [
        ("1. 用户预付款", "T+0 全额支付\nDSO = 0 天", TOKENS["indigo"]),
        ("2. 平台托管沉淀", "Escrow 资金池\n平均沉淀 11 天", TOKENS["plum"]),
        ("3. 到店核销履约", "扫码确认消费\n释放待结算额度", TOKENS["teal"]),
        ("4. 商户净额结算", "T+7 扣除佣金打款\nDPO = 11 天", TOKENS["amber"]),
        ("5. 高 ROI 再投入", "投向优质供给与复购\n放大现金流杠杆", TOKENS["navy"]),
    ]
    cw = 222
    cgap = 36
    cx0 = 60
    cy0 = 618
    ch = 96
    for i, (ct, cd, tok) in enumerate(cf_steps):
        cx = cx0 + i * (cw + cgap)
        fg = tok if isinstance(tok, str) else tok["fg"]
        bg = TOKENS["tint"] if isinstance(tok, str) else tok["bg"]
        br = TOKENS["border_strong"] if isinstance(tok, str) else tok["border"]
        g.card(cx, cy0, cw, ch, ct, cd, accent=fg, bg=bg, br=br, tfs=13, sfs=11.2,
               title_y=cy0 + 34, sub_y=cy0 + 66)
        if i < len(cf_steps) - 1:
            g.l(cx + cw + 4, cy0 + ch / 2, cx + cw + cgap - 4, cy0 + ch / 2,
                TOKENS["ink_secondary"], 2.0, arrow=True, mk="arr-slate")

    # Return arrow from stage 5 back to stage 1
    g.pl(
        [(cx0 + 4 * (cw + cgap) + cw / 2, cy0 + ch + 4),
         (cx0 + 4 * (cw + cgap) + cw / 2, 742),
         (cx0 + cw / 2, 742),
         (cx0 + cw / 2, cy0 + ch + 6)],
        stroke=TOKENS["teal"]["fg"], sw=2.0, arrow=True, mk="arr-teal",
    )
    g.pill(565, 728, 270, 26, "沉淀现金流驱动下一轮交易扩张", "#FFFFFF", TOKENS["teal"]["fg"], TOKENS["teal"]["border"], fs=10.8)

    g.save("95-biz-bmc-unit-economics-cashflow.svg")


# ---------------------------------------------------------------------------
# #96 Commercial Closed-Loop & Supply-Demand-Monetization Flywheel
# ---------------------------------------------------------------------------
def gen_96():
    g = S(
        1400, 800,
        "商业闭环全景与供需变现增长飞轮",
        "获客 → 转化 → 履约 → 复购 → 变现五段主链路，叠加双边飞轮与流失风控阀门",
    )

    # Top Spine
    g.zone(40, 108, 1320, 240, "主交易链路（5-Stage Commercial Spine）", TOKENS["indigo"]["fg"])
    stages = [
        ("1. 获客 Acquire", "Paid / SEO / 达人种草", "CAC $14.2", "自然内容占比 >55%", TOKENS["indigo"]),
        ("2. 转化 Convert", "落地页 → 加购 → 支付", "CVR 4.8%", "价格力 + 即时核销券", TOKENS["plum"]),
        ("3. 履约 Fulfill", "到店扫码 / 服务 SLA", "Redeem 84%", "无摩擦二维码 + 锁库存", TOKENS["teal"]),
        ("4. 复购 Retain", "Push / 会员 / 评价", "M3 Repeat 41%", "频次阶梯与习惯回路", TOKENS["amber"]),
        ("5. 变现 Monetize", "佣金 + 广告 + SaaS", "ARPU $38/qtr", "综合 Take Rate 11.7%", TOKENS["navy"]),
    ]
    sw = 228
    sgap = 30
    sx0 = 64
    sy = 154
    sh = 148
    for i, (st, sub, kpi, lever, tok) in enumerate(stages):
        sx_ = sx0 + i * (sw + sgap)
        fg = tok if isinstance(tok, str) else tok["fg"]
        bg = "#F1F5F9" if isinstance(tok, str) else tok["bg"]
        br = "#94A3B8" if isinstance(tok, str) else tok["border"]
        g.r(sx_, sy, sw, sh, fill="#FFFFFF", stroke=br, sw=1.5, rx=8)
        g.bar(sx_, sy, sw, 6, fg, 3)
        g.t(sx_ + sw / 2, sy + 32, st, 13.5, TOKENS["ink"], "middle", True)
        g.t(sx_ + sw / 2, sy + 56, sub, 11.2, TOKENS["ink_secondary"], "middle", False)
        g.pill(sx_ + 26, sy + 74, sw - 52, 26, kpi, bg, fg, br, fs=11.5)
        g.t(sx_ + sw / 2, sy + 124, lever, 10.8, TOKENS["ink_muted"], "middle", False)
        if i < len(stages) - 1:
            g.l(sx_ + sw + 3, sy + sh / 2, sx_ + sw + sgap - 3, sy + sh / 2,
                TOKENS["ink_secondary"], 2.0, arrow=True, mk="arr-slate")

    # Leak Valves between spine and flywheel
    g.l(sx0 + 2 * (sw + sgap) + sw / 2, sy + sh, sx0 + 2 * (sw + sgap) + sw / 2, 368,
        TOKENS["coral"]["fg"], 1.5, arrow=True, mk="arr-coral", dash="4,3")
    g.pill(466, 368, 280, 28, "Leak 1: 高退款率 / 预约未到店（No-show）",
           TOKENS["coral"]["bg"], TOKENS["coral"]["fg"], TOKENS["coral"]["border"], fs=10.8)

    g.l(sx0 + 3 * (sw + sgap) + sw / 2, sy + sh, sx0 + 3 * (sw + sgap) + sw / 2, 368,
        TOKENS["coral"]["fg"], 1.5, arrow=True, mk="arr-coral", dash="4,3")
    g.pill(790, 368, 326, 28, "Leak 2: 过度依赖补贴、缺乏自然复购",
           TOKENS["coral"]["bg"], TOKENS["coral"]["fg"], TOKENS["coral"]["border"], fs=10.8)

    # Bottom Reinforcing Flywheel Hub
    g.zone(40, 420, 1320, 344, "双边正反馈飞轮（Supply · Demand · Monetization Reinforcing Hub）", TOKENS["teal"]["fg"])

    # Central flywheel emblem
    g.circle(700, 588, 76, fill=TOKENS["slate"], stroke=TOKENS["indigo"]["fg"], sw=2.5)
    g.t(700, 578, "商业飞轮核心", 14, "#FFFFFF", "middle", True)
    g.t(700, 602, "密度 × 流动性 × 收益", 10.8, "#CBD5E1", "middle", False)

    # 3 Flywheel nodes (triangle)
    # Supply (Left)
    g.card(
        96, 480, 330, 132,
        "供给端 · Supply Density",
        "更多优质商户与独家 SKU 入驻\n→ 丰富度提升、折扣更具吸引力",
        accent=TOKENS["teal"]["fg"], bg=TOKENS["teal"]["bg"], br=TOKENS["teal"]["border"],
        tfs=14, sfs=11.8, title_y=520, sub_y=568,
    )
    # Demand (Right)
    g.card(
        974, 480, 330, 132,
        "需求端 · Demand Liquidity",
        "高转化率与复购形成稳定客流\n→ 可预期订单量增强商户留存",
        accent=TOKENS["indigo"]["fg"], bg=TOKENS["indigo"]["bg"], br=TOKENS["indigo"]["border"],
        tfs=14, sfs=11.8, title_y=520, sub_y=568,
    )
    # Monetization (Bottom center-ish wide)
    g.card(
        480, 682, 440, 68,
        "变现端 · Monetization Yield",
        "佣金与广告收入反哺商户工具、精准补贴与自然获客",
        accent=TOKENS["amber"]["fg"], bg=TOKENS["amber"]["bg"], br=TOKENS["amber"]["border"],
        tfs=13.5, sfs=11.2, title_y=708, sub_y=732,
    )

    # Thick reinforcing arrows (sw=3, allowed with marker-end)
    g.pl([(426, 514), (560, 466), (840, 466), (970, 514)],
         stroke=TOKENS["teal"]["fg"], sw=2.8, arrow=True, mk="arr-teal")
    g.pill(580, 452, 240, 26, "优质供给吸引高意图流量", "#FFFFFF", TOKENS["teal"]["fg"], TOKENS["teal"]["border"], fs=10.8)

    g.pl([(1139, 612), (1139, 716), (924, 716)],
         stroke=TOKENS["indigo"]["fg"], sw=2.8, arrow=True, mk="arr-indigo")
    g.pill(982, 698, 220, 26, "交易规模放大变现效率", "#FFFFFF", TOKENS["indigo"]["fg"], TOKENS["indigo"]["border"], fs=10.8)

    g.pl([(480, 716), (261, 716), (261, 616)],
         stroke=TOKENS["amber"]["fg"], sw=2.8, arrow=True, mk="arr-amber")
    g.pill(116, 698, 300, 26, "Reinvest: 30% 毛利投入高毛利供给", "#FFFFFF", TOKENS["amber"]["fg"], TOKENS["amber"]["border"], fs=10.8)

    g.save("96-biz-commercial-closed-loop-flywheel.svg")


# ---------------------------------------------------------------------------
# #97 Product Closed-Loop & North Star Metric Tree
# ---------------------------------------------------------------------------
def gen_97():
    g = S(
        1400, 800,
        "产品闭环与北极星指标拆解树（North Star Metric Tree）",
        "将核心用户价值拆解为可实验、可归因的四维输入驱动因子与底线护栏指标",
    )

    # Main Tree Zone
    g.zone(40, 108, 1004, 656, "北极星指标分解树（NSM Decomposition）", TOKENS["indigo"]["fg"])

    # Root NSM Banner
    g.r(190, 148, 704, 88, fill=TOKENS["slate"], stroke=TOKENS["indigo"]["fg"], sw=2.0, rx=10)
    g.t(542, 180, "NSM: Weekly Verified Active Value Users (WAVU)", 17, "#FFFFFF", "middle", True)
    g.t(542, 208, "每周完成 ≥1 次高满意度核心履约动作的活跃用户  ·  年度目标: +28% YoY", 12, "#CBD5E1", "middle", False)

    # Formula Pill
    g.pill(310, 250, 464, 28, "NSM = Breadth (Reach) × Activation × Depth × Retention",
           TOKENS["indigo"]["bg"], TOKENS["indigo"]["fg"], TOKENS["indigo"]["border"], fs=11.5)

    # L1 Driver Cards (4 columns)
    drivers = [
        ("1. Breadth (Reach)", "每周新增高质量用户", TOKENS["indigo"],
         [("自然裂变占比", "Organic Referral %"), ("渠道质量分", "D7 Active Rate")]),
        ("2. Activation (Aha!)", "24h 首次价值达成率", TOKENS["teal"],
         [("首次价值耗时", "TTFV < 3 min"), ("新手引导完成率", "Onboarding %")]),
        ("3. Depth & Freq", "活跃用户核心动作数", TOKENS["plum"],
         [("多能力渗透率", "Multi-Feature %"), ("周均访问会话", "Sessions / Wk")]),
        ("4. Retention", "W8 队列长期留存", TOKENS["amber"],
         [("习惯回路重入", "Habit Re-entry %"), ("流失挽回率", "Churn Save Rate")]),
    ]

    dw = 224
    dgap = 18
    dx0 = 66
    l1_y = 318
    l1_h = 98
    l2_y = 460
    l2_h = 74

    for i, (dt, ds, tok, leaves) in enumerate(drivers):
        dx = dx0 + i * (dw + dgap)
        cx = dx + dw / 2
        # Vertical connector from formula bar
        g.l(542, 278, 542, 298, TOKENS["border_strong"], 1.6)
        g.l(cx, 298, cx, l1_y - 3, tok["fg"], 1.8, arrow=True,
            mk={"#2B5CE6": "arr-indigo", "#0F8A6C": "arr-teal", "#6D4DC4": "arr-plum", "#B87314": "arr-amber"}[tok["fg"]])
        # Horizontal spine linking columns
        if i == 0:
            g.l(cx, 298, dx0 + 3 * (dw + dgap) + dw / 2, 298, TOKENS["border_strong"], 1.6)

        g.card(dx, l1_y, dw, l1_h, dt, ds, accent=tok["fg"], bg=tok["bg"], br=tok["border"],
               tfs=13.2, sfs=11.5, title_y=l1_y + 38, sub_y=l1_y + 68)

        # L2 Leaves stacked vertically inside each column
        for j, (lt, ls) in enumerate(leaves):
            ly = l2_y + j * (l2_h + 18)
            g.l(cx, l1_y + l1_h, cx, l2_y - 3, tok["border"], 1.6)
            if j == 1:
                g.l(cx, l2_y + l2_h, cx, ly - 3, tok["border"], 1.6)
            g.r(dx + 6, ly, dw - 12, l2_h, fill="#FFFFFF", stroke=tok["border"], sw=1.3, rx=7)
            g.bar(dx + 6, ly, 5, l2_h, tok["fg"], 2)
            g.t(dx + 22, ly + 28, lt, 12.2, TOKENS["ink"], "start", True)
            g.t(dx + 22, ly + 52, ls, 10.8, TOKENS["ink_muted"], "start", False)

    # Bottom Guardrail Metrics Strip
    g.r(66, 666, 950, 74, fill=TOKENS["coral"]["bg"], stroke=TOKENS["coral"]["border"], sw=1.6, rx=8)
    g.bar(66, 666, 950, 4, TOKENS["coral"]["fg"], 2)
    g.t(86, 690, "Guardrail Metrics（底线护栏指标 · 禁止为拉升 NSM 而突破）", 12, TOKENS["coral"]["fg"], "start", True)
    guards = [
        "Crash-Free ≥ 99.8%",
        "P95 Latency < 400ms",
        "Refund / Complaint < 1.2%",
        "User NPS ≥ +48",
    ]
    gx = 86
    for gd in guards:
        g.pill(gx, 700, 212, 28, gd, "#FFFFFF", TOKENS["ink"], TOKENS["coral"]["border"], fs=11.2)
        gx += 226

    # Right Side Panel: Product Feedback Loop
    g.zone(1068, 108, 292, 656, "产品验证闭环（Feedback Loop）", TOKENS["teal"]["fg"])
    loop_steps = [
        ("1. Instrumentation", "全链路事件埋点\n定义 Core Action 口径", TOKENS["indigo"]),
        ("2. Experiment", "A/B Test + Holdout\n样本量与统计显著性校验", TOKENS["teal"]),
        ("3. Ship Behind Flag", "灰度开关分阶段放量\n实时监控护栏告警", TOKENS["amber"]),
        ("4. Metric Attribution", "因果归因复盘\n沉淀可复用增长假设", TOKENS["plum"]),
    ]
    ly0 = 166
    lh = 104
    lgap = 32
    for i, (lt, ld, tok) in enumerate(loop_steps):
        ly = ly0 + i * (lh + lgap)
        g.card(1092, ly, 244, lh, lt, ld, accent=tok["fg"], bg=tok["bg"], br=tok["border"],
               tfs=13, sfs=11.2, title_y=ly + 34, sub_y=ly + 68)
        if i < len(loop_steps) - 1:
            g.l(1214, ly + lh + 3, 1214, ly + lh + lgap - 3, TOKENS["ink_secondary"], 2.0, arrow=True)

    # Loop back arrow to NSM Tree
    g.pl([(1214, 678), (1214, 728), (1048, 728)], stroke=TOKENS["teal"]["fg"], sw=2.2, arrow=True, mk="arr-teal")
    g.t(1134, 718, "迭代输入权重与目标", 10.8, TOKENS["teal"]["fg"], "middle", True)

    g.save("97-biz-product-north-star-tree.svg")


# ---------------------------------------------------------------------------
# #98 Operations View: AARRR × People-Goods-Venue Matrix
# ---------------------------------------------------------------------------
def gen_98():
    g = S(
        1400, 800,
        "运营视角：AARRR × 人货场精细化运营矩阵",
        "横向打通用户全生命周期五阶段，纵向拆解人（用户分层）、货（供给权益）、场（转化场域）协同杠杆",
    )

    # Top Strategy Ribbon
    g.r(40, 102, 1320, 44, fill=TOKENS["slate"], stroke=TOKENS["slate"], sw=1, rx=8)
    g.t(700, 129, "运营总原则：用「人货场」三维精准匹配替代粗放补贴，按 AARRR 阶段动态分配预算与资源",
        13.2, "#FFFFFF", "middle", True)

    cols = [
        ("A · Acquisition", "拉新获客", TOKENS["indigo"]),
        ("A · Activation", "激活促活", TOKENS["teal"]),
        ("R · Retention", "留存复购", TOKENS["plum"]),
        ("R · Revenue", "商业变现", TOKENS["amber"]),
        ("R · Referral", "社交裂变", TOKENS["coral"]),
    ]

    rows = [
        ("人\nPeople", "用户分层与\n生命周期", TOKENS["indigo"]),
        ("货\nGoods", "供给结构与\n商品权益", TOKENS["teal"]),
        ("场\nVenue", "触点矩阵与\n转化场域", TOKENS["amber"]),
    ]

    # Matrix content [row][col] -> (headline, detail, kpi)
    cells = [
        [
            ("高潜人群种子", "Lookalike + 达人粉丝\n精准定向圈选", "CTR / CPM"),
            ("新客首单路径", "0→1 新手引导任务\n首单转化加速", "D1 Act %"),
            ("RFM 精细分层", "VIP 保活 / 预警挽留\n沉默人群唤醒", "W8 Retain"),
            ("高 LTV 交叉销售", "权益升级与 Pro 订阅\n复购频次拉升", "ARPU / LTV"),
            ("超级用户激励", "双边邀请返券\nKOC 种草激励", "K-Factor"),
        ],
        [
            ("引流爆品钩子", "高点击率 Hero SKU\n低决策门槛切入", "Click→Visit"),
            ("破冰体验组合", "轻门槛试用包 / $1 券\n快速建立价值感知", "First Order"),
            ("周期复购供给", "应季上新 + 订阅常备\n提高心智绑定", "M3 Repeat"),
            ("分层毛利组合", "加购组合 / 品牌套装\n高毛利心智品", "Gross Margin"),
            ("社交拼团好物", "可分享双人团购\n限量联名掉落", "Share Rate"),
        ],
        [
            ("公域流量场", "短视频信息流、SEO\n线下门店二维码", "New UV"),
            ("站内承接场", "智能引导卡、搜索联想\n新客专属落地页", "TTFV < 3m"),
            ("私域触达场", "Push / CRM 自动化\n首页个性化推荐", "DAU / MAU"),
            ("交易转化场", "直播货架、结算加购\n大促活动会场", "CVR / AOV"),
            ("裂变传播场", "购后分享卡片\nUGC 徽章与榜单", "Viral Traffic"),
        ],
    ]

    row_hdr_w = 148
    x0 = 40 + row_hdr_w + 14  # 202
    cw = 222
    cgap = 12
    col_hdr_y = 162
    col_hdr_h = 56
    rh = 140
    rgap = 14
    ry0 = col_hdr_y + col_hdr_h + 14  # 232

    # Corner label
    g.r(40, col_hdr_y, row_hdr_w, col_hdr_h, fill=TOKENS["tint"], stroke=TOKENS["border"], sw=1.2, rx=7)
    g.t(40 + row_hdr_w / 2, col_hdr_y + 32, "维度 \\ 阶段", 12, TOKENS["ink_secondary"], "middle", True)

    # Column Headers
    for ci, (en, zh, tok) in enumerate(cols):
        cx = x0 + ci * (cw + cgap)
        g.r(cx, col_hdr_y, cw, col_hdr_h, fill=tok["bg"], stroke=tok["border"], sw=1.4, rx=7)
        g.bar(cx, col_hdr_y, cw, 5, tok["fg"], 2)
        g.t(cx + cw / 2, col_hdr_y + 26, en, 12.2, tok["fg"], "middle", True)
        g.t(cx + cw / 2, col_hdr_y + 45, zh, 11.2, TOKENS["ink_secondary"], "middle", False)

    # Rows & Cells
    for ri, (rt, rs, rtok) in enumerate(rows):
        ry = ry0 + ri * (rh + rgap)
        g.r(40, ry, row_hdr_w, rh, fill=rtok["bg"], stroke=rtok["border"], sw=1.4, rx=8)
        g.bar(40, ry, 6, rh, rtok["fg"], 3)
        g.t(40 + row_hdr_w / 2 + 2, ry + 48, rt, 16, rtok["fg"], "middle", True, lh=1.28)
        g.t(40 + row_hdr_w / 2 + 2, ry + 104, rs, 10.8, TOKENS["ink_secondary"], "middle", False, lh=1.28)

        for ci, (hl, det, kpi) in enumerate(cells[ri]):
            cx = x0 + ci * (cw + cgap)
            ctok = cols[ci][2]
            g.r(cx, ry, cw, rh, fill="#FFFFFF", stroke=TOKENS["border"], sw=1.3, rx=8)
            g.t(cx + 14, ry + 28, hl, 12.6, TOKENS["ink"], "start", True)
            g.t(cx + 14, ry + 62, det, 11.2, TOKENS["ink_secondary"], "start", False, lh=1.35)
            g.pill(cx + 14, ry + 102, 104, 24, kpi, ctok["bg"], ctok["fg"], ctok["border"], fs=10.2)

    # Bottom Cadence & Governance Strip
    g.r(40, 694, 1320, 70, fill=TOKENS["tint"], stroke=TOKENS["border"], sw=1.4, rx=8)
    g.bar(40, 694, 6, 70, TOKENS["navy"], 3)
    g.t(68, 718, "运营治理节奏（Cadence & Governance）", 12, TOKENS["ink"], "start", True)
    cadences = [
        ("Daily · 日度", "核心指标异动监控 & 预算 pacing", TOKENS["indigo"]),
        ("Weekly · 周度", "Cohort 漏斗复盘 & 实验收益评审", TOKENS["teal"]),
        ("Monthly · 月度", "供给结构校准 & LTV/CAC 预算重分配", TOKENS["amber"]),
    ]
    cx = 68
    for ct, cd, tok in cadences:
        g.r(cx, 726, 408, 28, fill="#FFFFFF", stroke=tok["border"], sw=1.1, rx=14)
        g.t(cx + 14, 744, ct, 11, tok["fg"], "start", True)
        g.t(cx + 114, 744, cd, 11, TOKENS["ink_secondary"], "start", False)
        cx += 426

    g.save("98-biz-ops-aarrr-people-goods-venue.svg")


# ---------------------------------------------------------------------------
# #99 Market & Competitive Strategy: TAM/SAM/SOM + Positioning + GTM
# ---------------------------------------------------------------------------
def gen_99():
    g = S(
        1400, 800,
        "市场视角：TAM/SAM/SOM 空间、竞争定位与 GTM 漏斗",
        "三维战略视图：锁定可触达市场规模、差异化竞争象限与高效率商业化推进路径",
    )

    # Left Column: Concentric TAM / SAM / SOM
    g.zone(40, 108, 420, 656, "1. 市场规模测算（TAM / SAM / SOM）", TOKENS["indigo"]["fg"])
    ccx = 250
    g.circle(ccx, 376, 178, fill=TOKENS["slate_a"]["bg"], stroke=TOKENS["slate_a"]["border"], sw=1.8)
    g.t(ccx, 232, "TAM: $42B", 16, TOKENS["ink"], "middle", True)
    g.t(ccx, 254, "全球 SMB 数字化运营与本地商务软件", 11, TOKENS["ink_secondary"], "middle", False)

    g.circle(ccx, 422, 130, fill=TOKENS["teal"]["bg"], stroke=TOKENS["teal"]["border"], sw=1.8)
    g.t(ccx, 326, "SAM: $8.6B", 15.5, TOKENS["teal"]["fg"], "middle", True)
    g.t(ccx, 348, "北美 / 东南亚 / 欧洲多门店连锁", 10.8, TOKENS["ink_secondary"], "middle", False)

    g.circle(ccx, 470, 78, fill=TOKENS["indigo"]["fg"], stroke=TOKENS["navy"], sw=2.0)
    g.t(ccx, 458, "SOM", 14, "#DBEAFE", "middle", True)
    g.t(ccx, 482, "$420M", 18, "#FFFFFF", "middle", True)
    g.t(ccx, 504, "5% SAM · 3年目标", 10.5, "#EEF2FF", "middle", False)

    # Bottom assumption cards
    g.r(64, 590, 372, 150, fill=TOKENS["tint"], stroke=TOKENS["border"], sw=1.2, rx=8)
    g.t(84, 616, "测算口径与关键假设", 12.2, TOKENS["ink"], "start", True)
    assumptions = [
        "• 目标客群：120 万家活跃中大型本地连锁门店",
        "• 单店年均软件+交易变现 ARPU：$3,500 / yr",
        "• 3 年渗透率目标：5% SAM（约 12 万门店）",
        "• 核心增量：从工具订阅向交易佣金与 AI 代理延伸",
    ]
    ay = 644
    for a in assumptions:
        g.t(84, ay, a, 11, TOKENS["ink_secondary"], "start", False)
        ay += 24

    # Center Column: 2x2 Competitive Positioning Quadrant
    g.zone(484, 108, 452, 656, "2. 竞争定位象限（2×2 Positioning）", TOKENS["teal"]["fg"])
    qx, qy, qw, qh = 528, 174, 364, 364
    qmx, qmy = qx + qw / 2, qy + qh / 2
    # Subtle quadrant tints
    g.r(qx, qy, qw / 2, qh / 2, fill=TOKENS["tint"], stroke=TOKENS["border"], sw=1, rx=0)
    g.r(qmx, qy, qw / 2, qh / 2, fill=TOKENS["indigo"]["bg"], stroke=TOKENS["indigo"]["border"], sw=1.2, rx=0)
    g.r(qx, qmy, qw / 2, qh / 2, fill="#FFFFFF", stroke=TOKENS["border"], sw=1, rx=0)
    g.r(qmx, qmy, qw / 2, qh / 2, fill=TOKENS["tint"], stroke=TOKENS["border"], sw=1, rx=0)

    # Axes
    g.l(qx, qmy, qx + qw, qmy, TOKENS["ink_secondary"], 1.8)
    g.l(qmx, qy, qmx, qy + qh, TOKENS["ink_secondary"], 1.8)
    g.t(qmx, qy - 14, "Unified Platform（一体化闭环）", 11.2, TOKENS["ink"], "middle", True)
    g.t(qmx, qy + qh + 22, "Point Tool（单点工具）", 11.2, TOKENS["ink_secondary"], "middle", False)
    g.t(qx, qy + qh + 44, "← Self-Serve Agility（自助敏捷）", 10.6, TOKENS["ink_secondary"], "start", False)
    g.t(qx + qw, qy + qh + 44, "Enterprise Governance（企业治理）→", 10.6, TOKENS["ink_secondary"], "end", False)

    # Archetype dots
    g.circle(qx + 300, qy + 84, 14, fill=TOKENS["slate_a"]["bg"], stroke=TOKENS["slate_a"]["fg"], sw=1.8)
    g.t(qx + 300, qy + 114, "Legacy ERP Suites\n（重型·部署慢）", 10.2, TOKENS["ink_secondary"], "middle", False, lh=1.25)

    g.circle(qx + 82, qy + 264, 12, fill=TOKENS["amber"]["bg"], stroke=TOKENS["amber"]["fg"], sw=1.8)
    g.t(qx + 82, qy + 294, "Point SaaS Tools\n（割裂·数据孤岛）", 10.2, TOKENS["ink_secondary"], "middle", False, lh=1.25)

    g.circle(qx + 178, qy + 306, 10, fill="#FFFFFF", stroke=TOKENS["ink_muted"], sw=1.5)
    g.t(qx + 178, qy + 332, "Manual / Spreadsheets", 10.2, TOKENS["ink_muted"], "middle", False)

    # Our Position
    g.circle(qx + 236, qy + 68, 18, fill=TOKENS["indigo"]["fg"], stroke=TOKENS["navy"], sw=2.2)
    g.t(qx + 236, qy + 72, "WE", 10.5, "#FFFFFF", "middle", True)
    g.r(qx + 132, qy + 14, 178, 30, fill="#FFFFFF", stroke=TOKENS["indigo"]["fg"], sw=1.3, rx=6)
    g.t(qx + 221, qy + 33, "Fast Deploy + Unified Loop", 10.5, TOKENS["indigo"]["fg"], "middle", True)

    # 3 Differentiator Cards below quadrant
    g.t(510, 616, "三大核心差异化壁垒", 12.2, TOKENS["ink"], "start", True)
    diffs = [
        ("5× Faster Onboarding", "开箱即用模板，首日跑通核心业务流", TOKENS["indigo"]),
        ("Built-in AI Copilot", "内置智能诊断、自动化定价与内容生成", TOKENS["teal"]),
        ("Transparent Usage Pricing", "无隐藏实施费，按实际交易与价值分层", TOKENS["amber"]),
    ]
    dy = 630
    for dt, dd, tok in diffs:
        g.r(508, dy, 404, 34, fill=tok["bg"], stroke=tok["border"], sw=1.1, rx=6)
        g.t(522, dy + 21, dt, 11.2, tok["fg"], "start", True)
        g.t(692, dy + 21, dd, 10.6, TOKENS["ink_secondary"], "start", False)
        dy += 42

    # Right Column: GTM Motions & Conversion Funnel
    g.zone(960, 108, 400, 656, "3. GTM 商业化路径与漏斗", TOKENS["amber"]["fg"])

    g.t(984, 166, "三层 GTM 推进引擎", 12.2, TOKENS["ink"], "start", True)
    motions = [
        ("PLG Self-Serve", "ACV < $5K · 自助试用转化", TOKENS["teal"]),
        ("Mid-Market Inside Sales", "ACV $15K–$50K · 远程电销", TOKENS["indigo"]),
        ("Enterprise Strategic", "ACV > $100K · 大客户直签", TOKENS["plum"]),
    ]
    my = 182
    for mt, md, tok in motions:
        g.r(984, my, 352, 56, fill=tok["bg"], stroke=tok["border"], sw=1.3, rx=8)
        g.bar(984, my, 6, 56, tok["fg"], 3)
        g.t(1004, my + 24, mt, 12.8, TOKENS["ink"], "start", True)
        g.t(1004, my + 44, md, 11, TOKENS["ink_secondary"], "start", False)
        my += 68

    g.t(984, 412, "季度销售漏斗转化基准（GTM Funnel）", 12.2, TOKENS["ink"], "start", True)
    funnel = [
        ("MQL 市场线索", "12,000 / qtr", 352, TOKENS["slate_a"]["bg"], TOKENS["ink"]),
        ("SQL 销售确认", "2,400 (20%)", 296, TOKENS["indigo"]["bg"], TOKENS["indigo"]["fg"]),
        ("Pilot / POC 验证", "720 (30%)", 240, TOKENS["plum"]["bg"], TOKENS["plum"]["fg"]),
        ("Closed-Won 成交", "230 (32%)", 188, TOKENS["teal"]["fg"], "#FFFFFF"),
        ("Expansion · NRR", "118% 净留存", 224, TOKENS["slate"], "#FFFFFF"),
    ]
    fy = 434
    for i, (fl, fv, fw, fbg, ffg) in enumerate(funnel):
        fx = 1160 - fw / 2
        g.r(fx, fy, fw, 46, fill=fbg, stroke=TOKENS["border_strong"] if i == 0 else fbg, sw=1.2, rx=7)
        g.t(1160, fy + 20, fl, 11.4, ffg, "middle", True)
        g.t(1160, fy + 38, fv, 11, ffg, "middle", False)
        if i < len(funnel) - 1:
            g.l(1160, fy + 47, 1160, fy + 61, TOKENS["ink_muted"], 1.4, arrow=True)
        fy += 62

    g.save("99-biz-market-tam-positioning-gtm.svg")


# ---------------------------------------------------------------------------
# #100 LLM End-to-End Training Pipeline
# ---------------------------------------------------------------------------
def gen_100():
    g = S(
        1400, 800,
        "大模型端到端训练全景架构（LLM Training Pipeline）",
        "从语料清洗与 MoE 预训练，到 SFT、RLHF/GRPO 后训练及发布安全门禁的完整工程链路",
    )

    phases = [
        ("Phase 1", "数据策展与分词", "Data & Tokenization", TOKENS["amber"], [
            ("多源语料采集", "Web / Code / Docs / 合成数据"),
            ("去重与清洗", "MinHash LSH · 启发式过滤"),
            ("质量与安全过滤", "质量打分 · 毒性与 PII 脱敏"),
            ("课程配比混合", "60% Web · 20% Code\n12% Math · 8% Long-Ctx"),
            ("BPE Tokenizer", "128K 词表 · 多语种高压缩"),
        ]),
        ("Phase 2", "MoE 预训练", "Pre-Training", TOKENS["indigo"], [
            ("Sparse MoE 架构", "671B 总参 / 37B 激活\nTop-K 专家路由负载均衡"),
            ("3D 并行训练", "TP × PP × EP + ZeRO-3\n万卡级通信重叠优化"),
            ("FP8 混合精度", "FlashAttention-3 算子\n显存与吞吐双倍提升"),
            ("退火与长上下文", "Annealing 高质语料收敛\n4K → 128K RoPE 扩展"),
            ("Base Checkpoint", "基础世界知识与涌现能力"),
        ]),
        ("Phase 3", "监督微调 SFT", "Instruction Tuning", TOKENS["teal"], [
            ("指令与 CoT 配对", "精标高质量推理轨迹"),
            ("拒绝采样", "Rejection Sampling 优胜劣汰"),
            ("Packing 打包", "序列拼接 + 仅计算\nAssistant Loss Mask"),
            ("多轮对话对齐", "工具调用与结构化输出"),
            ("Instruct Model", "具备指令遵循基础模型"),
        ]),
        ("Phase 4", "强化学习后训练", "RL Post-Training", TOKENS["plum"], [
            ("轨道 A: RLHF", "偏好奖励模型 RM + PPO\n对齐人类主观偏好"),
            ("轨道 B: GRPO", "可验证奖励（代码/数学\n沙箱与规则校验器）"),
            ("KL 散度约束", "防止奖励劫持与灾难遗忘"),
            ("迭代 DPO / 自博弈", "Self-Play 持续提升推理"),
            ("Aligned Checkpoint", "强推理 + 稳偏好候选模型"),
        ]),
        ("Phase 5", "评测与安全门禁", "Eval & Release Gate", TOKENS["coral"], [
            ("能力基准评测", "MMLU-Pro · SWE-bench\nGPQA · 私有业务集"),
            ("红队对抗测试", "越狱攻击 / 间接注入\n边界诱导探测"),
            ("偏见与拒答校准", "过度拒答率 vs 有害漏检"),
            ("回归对比报告", "相比上代基准零显著退化"),
            ("发布 / 回滚门禁", "Sign-Off 准入推理集群"),
        ]),
    ]

    pw = 246
    pgap = 22
    px0 = 40
    py = 108
    ph = 528

    for i, (tag, zh, en, tok, steps) in enumerate(phases):
        px = px0 + i * (pw + pgap)
        g.r(px, py, pw, ph, fill="#FFFFFF", stroke=tok["border"], sw=1.5, rx=10)
        g.bar(px, py, pw, 6, tok["fg"], 3)
        g.pill(px + 16, py + 18, 72, 22, tag, tok["bg"], tok["fg"], tok["border"], fs=10.5)
        g.t(px + 16, py + 62, zh, 14.5, TOKENS["ink"], "start", True)
        g.t(px + 16, py + 82, en, 11, TOKENS["ink_muted"], "start", False)

        sy = py + 104
        sh = 68
        sg = 16
        for j, (st, sd) in enumerate(steps):
            is_last = (j == len(steps) - 1)
            bg = tok["bg"] if is_last else "#FAFAF9"
            br = tok["fg"] if is_last else TOKENS["border"]
            g.r(px + 14, sy, pw - 28, sh, fill=bg, stroke=br, sw=1.2 if not is_last else 1.5, rx=7)
            g.t(px + pw / 2, sy + 24, st, 12.2, tok["fg"] if is_last else TOKENS["ink"], "middle", True)
            g.t(px + pw / 2, sy + 48, sd, 10.4, TOKENS["ink_secondary"], "middle", False, lh=1.25)
            if j < len(steps) - 1:
                g.l(px + pw / 2, sy + sh + 1, px + pw / 2, sy + sh + sg - 2, tok["fg"], 1.3, arrow=True,
                    mk={"#B87314": "arr-amber", "#2B5CE6": "arr-indigo", "#0F8A6C": "arr-teal",
                        "#6D4DC4": "arr-plum", "#D9533F": "arr-coral"}[tok["fg"]])
            sy += sh + sg

        if i < len(phases) - 1:
            g.l(px + pw + 2, py + 54, px + pw + pgap - 2, py + 54, TOKENS["ink_secondary"], 2.0, arrow=True)

    # Bottom Compute & Distributed Infra Foundation Bar
    g.r(40, 658, 1320, 106, fill=TOKENS["slate"], stroke=TOKENS["slate"], sw=1, rx=10)
    g.t(64, 686, "算力与分布式训练基础设施底座（Compute & Distributed Training Infrastructure）",
        13, "#FFFFFF", "start", True)
    infra = [
        ("GPU 集群与互联", "H100 / B200 · InfiniBand / NVLink"),
        ("异步 Checkpoint", "秒级快照持久化至对象存储"),
        ("实验追踪与血缘", "Loss 曲线 · 数据版本 · 超参 Lineage"),
        ("故障自愈与容错", "坏卡自动驱逐 · 无感断点续训"),
    ]
    ix = 64
    iw = 304
    ig = 18
    for it, id_ in infra:
        g.r(ix, 702, iw, 46, fill="#1E293B", stroke="#334155", sw=1.2, rx=7)
        g.t(ix + iw / 2, 722, it, 12, "#F8FAFC", "middle", True)
        g.t(ix + iw / 2, 739, id_, 10.6, "#CBD5E1", "middle", False)
        ix += iw + ig

    g.save("100-llm-end-to-end-training-pipeline.svg")


# ---------------------------------------------------------------------------
# #101 LLM High-Throughput Inference Serving
# ---------------------------------------------------------------------------
def gen_101():
    g = S(
        1400, 820,
        "大模型高性能推理服务架构（High-Throughput Inference Serving）",
        "PD 分离（Prefill / Decode Disaggregation）、PagedAttention 多级 KV 缓存与投机解码生产拓扑",
    )

    # Left: Entry & Smart Router
    g.zone(40, 108, 240, 584, "入口与智能路由", TOKENS["slate_a"]["fg"])
    g.card(60, 168, 200, 86, "Client Stream", "SSE / gRPC 流式响应\n多租户并发请求",
           accent=TOKENS["slate_a"]["fg"], bg=TOKENS["slate_a"]["bg"], br=TOKENS["slate_a"]["border"],
           tfs=13, sfs=11, title_y=198, sub_y=230)
    g.l(160, 254, 160, 304, TOKENS["ink_secondary"], 2.0, arrow=True)

    g.r(60, 308, 200, 174, fill=TOKENS["indigo"]["bg"], stroke=TOKENS["indigo"]["border"], sw=1.6, rx=8)
    g.bar(60, 308, 200, 5, TOKENS["indigo"]["fg"], 2)
    g.t(160, 338, "KV-Aware Router", 13.5, TOKENS["ink"], "middle", True)
    g.t(160, 360, "Prefix Router / LB", 11, TOKENS["indigo"]["fg"], "middle", True)
    g.t(160, 404, "• 共享系统提示词亲和路由\n• 路由至热 KV 缓存节点\n• SLA 准入控制与限流",
        10.8, TOKENS["ink_secondary"], "middle", False, lh=1.42)

    g.card(60, 524, 200, 134, "Token Streaming", "响应聚合与背压控制\n首字与字间延迟埋点\n(TTFT / TPOT 追踪)",
           accent=TOKENS["teal"]["fg"], bg="#FFFFFF", br=TOKENS["teal"]["border"],
           tfs=12.8, sfs=10.8, title_y=556, sub_y=604)

    # Center Top: Disaggregated Serving Pool
    g.zone(306, 108, 766, 358, "PD 分离推理集群（Disaggregated Serving Pool）", TOKENS["indigo"]["fg"])

    # Prefill Pool
    g.r(328, 152, 286, 288, fill=TOKENS["indigo"]["bg"], stroke=TOKENS["indigo"]["border"], sw=1.6, rx=9)
    g.bar(328, 152, 286, 5, TOKENS["indigo"]["fg"], 2)
    g.t(471, 180, "Prefill Pool（算力密集）", 13.8, TOKENS["indigo"]["fg"], "middle", True)
    g.t(471, 200, "Compute-Bound · 优化 TTFT", 10.8, TOKENS["ink_secondary"], "middle", False)
    pf_items = [
        ("Chunked Prefill", "分块预填充，避免长提示阻塞"),
        ("Large Batch GEMM", "最大化 Tensor Core 算力利用率"),
        ("Prefix Reuse", "命中热前缀跳过重复计算"),
    ]
    py = 222
    for pt, pd in pf_items:
        g.r(346, py, 250, 58, fill="#FFFFFF", stroke=TOKENS["indigo"]["border"], sw=1.2, rx=7)
        g.t(471, py + 23, pt, 12, TOKENS["ink"], "middle", True)
        g.t(471, py + 43, pd, 10.4, TOKENS["ink_secondary"], "middle", False)
        py += 70

    # KV Transfer Bridge
    g.r(632, 232, 114, 134, fill=TOKENS["amber"]["bg"], stroke=TOKENS["amber"]["fg"], sw=1.6, rx=8)
    g.t(689, 266, "KV Transfer", 12, TOKENS["amber"]["fg"], "middle", True)
    g.t(689, 286, "Layer", 11, TOKENS["amber"]["fg"], "middle", True)
    g.t(689, 322, "RDMA /\nNVLink\n高速零拷贝", 10.8, TOKENS["ink_secondary"], "middle", False, lh=1.32)

    g.l(614, 298, 630, 298, TOKENS["amber"]["fg"], 2.2, arrow=True, mk="arr-amber")
    g.l(746, 298, 762, 298, TOKENS["amber"]["fg"], 2.2, arrow=True, mk="arr-amber")

    # Decode Pool
    g.r(764, 152, 286, 288, fill=TOKENS["teal"]["bg"], stroke=TOKENS["teal"]["border"], sw=1.6, rx=9)
    g.bar(764, 152, 286, 5, TOKENS["teal"]["fg"], 2)
    g.t(907, 180, "Decode Pool（访存密集）", 13.8, TOKENS["teal"]["fg"], "middle", True)
    g.t(907, 200, "Memory-BW-Bound · 优化 TPOT", 10.8, TOKENS["ink_secondary"], "middle", False)
    dc_items = [
        ("Continuous Batching", "Iteration 级动态组批，无气泡等待"),
        ("Speculative Decoding", "Draft/MTP 投机解码 ~2.4× 加速"),
        ("CUDA Graphs", "消除 Kernel Launch CPU 开销"),
    ]
    dy = 222
    for dt, dd in dc_items:
        g.r(782, dy, 250, 58, fill="#FFFFFF", stroke=TOKENS["teal"]["border"], sw=1.2, rx=7)
        g.t(907, dy + 23, dt, 12, TOKENS["ink"], "middle", True)
        g.t(907, dy + 43, dd, 10.4, TOKENS["ink_secondary"], "middle", False)
        dy += 70

    # Router -> Prefill arrow
    g.pl([(260, 390), (294, 390), (294, 298), (324, 298)],
         stroke=TOKENS["indigo"]["fg"], sw=2.0, arrow=True, mk="arr-indigo")
    # Decode -> Token Streaming arrow
    g.pl([(907, 440), (907, 456), (296, 456), (296, 590), (264, 590)],
         stroke=TOKENS["teal"]["fg"], sw=1.8, arrow=True, mk="arr-teal", dash="5,3")

    # Center Bottom: PagedAttention KV Cache Hierarchy
    g.zone(306, 488, 766, 204, "PagedAttention 多级 KV 缓存体系（KV Cache Hierarchy）", TOKENS["plum"]["fg"])

    tiers = [
        ("GPU HBM", "Active KV Blocks\n微秒级读写 · 活跃推理", TOKENS["indigo"]),
        ("CPU DRAM", "Swapped Prefix Blocks\n高带宽卸载 · 热前缀驻留", TOKENS["plum"]),
        ("NVMe / Shared KV", "Cold Prefix Cache\n跨实例共享 · 极低成本", TOKENS["slate_a"]),
    ]
    tx = 330
    tw = 216
    tg = 34
    for i, (tt, td, tok) in enumerate(tiers):
        g.card(tx, 530, tw, 82, tt, td, accent=tok["fg"], bg=tok["bg"], br=tok["border"],
               tfs=12.8, sfs=10.6, title_y=556, sub_y=588)
        if i < 2:
            g.l(tx + tw + 3, 571, tx + tw + tg - 3, 571, TOKENS["plum"]["fg"], 1.8, arrow=True, mk="arr-plum")
            g.l(tx + tw + tg - 3, 581, tx + tw + 3, 581, TOKENS["plum"]["fg"], 1.4, arrow=True, mk="arr-plum")
        tx += tw + tg

    # Logical -> Physical Block Table illustration
    g.r(330, 626, 718, 50, fill=TOKENS["tint"], stroke=TOKENS["border"], sw=1.1, rx=7)
    g.t(346, 655, "Paged Block Table（逻辑 Token → 非连续物理页）：", 11, TOKENS["ink"], "start", True)
    blocks_log = [("T0-15", "P7"), ("T16-31", "P2"), ("T32-47", "P11"), ("T48-63", "P4")]
    bx = 682
    for lb, pb in blocks_log:
        g.r(bx, 636, 78, 30, fill="#FFFFFF", stroke=TOKENS["plum"]["border"], sw=1.1, rx=5)
        g.t(bx + 39, 655, f"{lb}→{pb}", 10.2, TOKENS["plum"]["fg"], "middle", True)
        bx += 88

    # Right Side Column: Optimization & Quantization
    g.zone(1098, 108, 262, 584, "加速与治理组件", TOKENS["amber"]["fg"])
    opts = [
        ("Quantization 量化", "FP8 / INT4 AWQ 权重量化\n显存占用减半、吞吐翻倍", TOKENS["amber"]),
        ("RadixAttention", "前缀树共享 System Prompt\n多轮对话零重复计算", TOKENS["indigo"]),
        ("Structured Output", "FSM 状态机约束解码\n100% 合法 JSON Schema", TOKENS["teal"]),
        ("SLA Autoscaler", "按 Queue Depth + KV 利用率\n弹性扩缩容 P/D 节点池", TOKENS["plum"]),
    ]
    oy = 160
    oh = 112
    og = 20
    for ot, od, tok in opts:
        g.card(1118, oy, 222, oh, ot, od, accent=tok["fg"], bg=tok["bg"], br=tok["border"],
               tfs=12.6, sfs=10.6, title_y=oy + 38, sub_y=oy + 76)
        oy += oh + og

    # Bottom Metrics Strip
    g.r(40, 714, 1320, 70, fill=TOKENS["slate"], stroke=TOKENS["slate"], sw=1, rx=10)
    metrics = [
        ("TTFT P95", "< 180 ms", "首字延迟"),
        ("TPOT P95", "< 25 ms", "字间生成延迟"),
        ("KV Cache Hit", "> 72%", "热前缀命中率"),
        ("Throughput Gain", "4.1×", "vs Naive Baseline"),
    ]
    mx = 64
    mw = 306
    mg = 16
    for ml, mv, md in metrics:
        g.r(mx, 728, mw, 42, fill="#1E293B", stroke="#334155", sw=1.1, rx=7)
        g.t(mx + 18, 754, ml, 11.5, "#CBD5E1", "start", True)
        g.t(mx + 180, 754, mv, 15.5, "#34D399", "middle", True)
        g.t(mx + mw - 14, 754, md, 10.2, "#94A3B8", "end", False)
        mx += mw + mg

    g.save("101-llm-high-throughput-inference.svg")


# ---------------------------------------------------------------------------
# #102 Enterprise AI Agent & RAG Evaluation / Guardrails Platform
# ---------------------------------------------------------------------------
def gen_102():
    g = S(
        1400, 820,
        "企业级大模型应用、评测与安全护栏平台架构",
        "Control-Plane + Runtime 双层治理：线上实时护栏代理与离线评测、红队对抗、灰度发布闭环",
    )

    # Zone 1: Online Guardrail & Policy Proxy (Hot Path)
    g.zone(40, 108, 1320, 240, "Zone 1 · 线上实时护栏与执行热路径（Online Guardrails & RAG/Agent Runtime）", TOKENS["coral"]["fg"])

    # Registry pill on top-right
    g.pill(946, 122, 392, 26, "Prompt / Model / Chunking Registry（受控版本源）",
           TOKENS["plum"]["bg"], TOKENS["plum"]["fg"], TOKENS["plum"]["border"], fs=10.8)

    g.card(62, 174, 154, 108, "User Query", "员工 / 客户提问\n身份与权限上下文",
           accent=TOKENS["slate_a"]["fg"], bg=TOKENS["slate_a"]["bg"], br=TOKENS["slate_a"]["border"],
           tfs=13, sfs=10.8, title_y=208, sub_y=244)

    g.card(254, 166, 250, 124, "Input Guardrails（输入护栏）",
           "• PII 敏感信息动态脱敏\n• Prompt Injection 注入检测\n• 主题白名单与意图路由",
           accent=TOKENS["coral"]["fg"], bg=TOKENS["coral"]["bg"], br=TOKENS["coral"]["border"],
           tfs=12.6, sfs=10.8, title_y=194, sub_y=244)

    g.card(542, 166, 306, 124, "Hybrid RAG + Agent Execution",
           "• BM25 + Dense Vector + Reranker\n• Tool ACL 沙箱隔离执行\n• 引用来源自动锚定（Citation）",
           accent=TOKENS["indigo"]["fg"], bg=TOKENS["indigo"]["bg"], br=TOKENS["indigo"]["border"],
           tfs=12.6, sfs=10.8, title_y=194, sub_y=244)

    g.card(886, 166, 268, 124, "Output Guardrails（输出护栏）",
           "• Groundedness 幻觉校验\n• DLP 密钥与机密泄露扫描\n• 毒性过滤 & JSON Schema 校验",
           accent=TOKENS["coral"]["fg"], bg=TOKENS["coral"]["bg"], br=TOKENS["coral"]["border"],
           tfs=12.6, sfs=10.8, title_y=194, sub_y=244)

    g.card(1192, 174, 146, 108, "Audited Reply", "带溯源引用响应\n全链路审计 ID",
           accent=TOKENS["teal"]["fg"], bg=TOKENS["teal"]["bg"], br=TOKENS["teal"]["border"],
           tfs=12.6, sfs=10.8, title_y=208, sub_y=244)

    # Arrows across hot path
    g.l(216, 228, 250, 228, TOKENS["ink_secondary"], 2.0, arrow=True)
    g.l(504, 228, 538, 228, TOKENS["ink_secondary"], 2.0, arrow=True)
    g.l(848, 228, 882, 228, TOKENS["ink_secondary"], 2.0, arrow=True)
    g.l(1154, 228, 1188, 228, TOKENS["ink_secondary"], 2.0, arrow=True)

    # Block / Safe Fallback downward callouts
    g.l(379, 290, 379, 314, TOKENS["coral"]["fg"], 1.5, arrow=True, mk="arr-coral", dash="3,3")
    g.l(1020, 290, 1020, 314, TOKENS["coral"]["fg"], 1.5, arrow=True, mk="arr-coral", dash="3,3")
    g.pill(534, 308, 330, 26, "风险拦截 → Block / Safe Fallback 安全兜底响应",
           TOKENS["coral"]["bg"], TOKENS["coral"]["fg"], TOKENS["coral"]["border"], fs=10.6)
    g.l(379, 321, 534, 321, TOKENS["coral"]["fg"], 1.2, dash="3,3")
    g.l(1020, 321, 864, 321, TOKENS["coral"]["fg"], 1.2, dash="3,3")

    # Zone 2: Unified Telemetry & Feedback
    g.r(40, 370, 1320, 74, fill=TOKENS["slate"], stroke=TOKENS["slate"], sw=1, rx=9)
    g.t(68, 398, "Zone 2 · 统一可观测与反馈总线（Unified Telemetry & Human Feedback）", 12.2, "#FFFFFF", "start", True)
    g.r(68, 408, 804, 26, fill="#1E293B", stroke="#334155", sw=1, rx=5)
    g.t(470, 425, "Trace Store：Prompts · Retrieval Chunks · Tool Calls · Latency · Token Cost · Guardrail Decisions",
        10.8, "#CBD5E1", "middle", False)
    g.r(892, 408, 444, 26, fill="#1E293B", stroke="#334155", sw=1, rx=5)
    g.t(1114, 425, "Thumbs Up/Down · 人工工单升级 · Bad Case 自动回流", 10.8, "#34D399", "middle", True)

    # Telemetry arrows from Zone 1 down to Zone 2
    g.l(695, 348, 695, 368, TOKENS["ink_muted"], 1.6, arrow=True)
    # Telemetry down to Zone 3
    g.l(186, 444, 186, 472, TOKENS["teal"]["fg"], 1.8, arrow=True, mk="arr-teal")

    # Zone 3: Offline Eval, Red-Teaming & Release Gate
    g.zone(40, 474, 1320, 310, "Zone 3 · 离线评测、红队对抗与发布门禁（Offline Eval, Red-Teaming & CI/CD Gate）", TOKENS["teal"]["fg"])

    eval_cards = [
        ("1. Golden Dataset", "黄金评测集构建",
         "• 线上 Bad Case 挖掘\n• 合成边界测试样本\n• 版本化快照管理", TOKENS["indigo"]),
        ("2. RAG Triad", "检索与生成三角指标",
         "• Context Precision/Recall\n• Faithfulness 忠实度\n• Answer Relevance 相关性", TOKENS["teal"]),
        ("3. LLM-as-Judge", "自动裁判 + 确定性单测",
         "• 强模型裁判打分\n• 与人工专家校准 κ > 0.82\n• 规则断言回归测试", TOKENS["plum"]),
        ("4. Red-Teaming", "自动化红队对抗",
         "• 越狱与角色扮演攻击\n• 间接 Prompt 注入\n• 工具越权滥用扫描", TOKENS["coral"]),
        ("5. Release Gate", "CI/CD 门禁与灰度发布",
         "• 指标退化 >2% 自动阻断\n• Canary 5% → 100% 放量\n• 一键回滚至稳定版本", TOKENS["amber"]),
    ]

    ew = 238
    egap = 22
    ex0 = 62
    ey = 524
    eh = 178
    for i, (et, es, ed, tok) in enumerate(eval_cards):
        ex = ex0 + i * (ew + egap)
        g.r(ex, ey, ew, eh, fill=tok["bg"], stroke=tok["border"], sw=1.5, rx=9)
        g.bar(ex, ey, ew, 5, tok["fg"], 2)
        g.t(ex + ew / 2, ey + 30, et, 13.2, tok["fg"], "middle", True)
        g.t(ex + ew / 2, ey + 52, es, 11.2, TOKENS["ink"], "middle", True)
        g.t(ex + 18, ey + 114, ed, 10.8, TOKENS["ink_secondary"], "start", False, lh=1.5)
        if i < len(eval_cards) - 1:
            g.l(ex + ew + 3, ey + eh / 2, ex + ew + egap - 3, ey + eh / 2,
                TOKENS["ink_secondary"], 2.0, arrow=True)

    # Bottom governance note & feedback loop back up to Registry
    g.r(62, 720, 1010, 44, fill=TOKENS["tint"], stroke=TOKENS["border"], sw=1.1, rx=7)
    g.t(567, 747, "发布铁律：任何 Prompt、模型权重、切片策略或工具 Schema 变更，均须通过 Zone 3 门禁方可写入线上 Registry 并进入灰度放量。",
        11.2, TOKENS["ink_secondary"], "middle", False)

    # Feedback arrow from Release Gate up to Zone 1 Registry
    g.pl([(1221, 702), (1221, 742), (1348, 742), (1348, 135), (1338, 135)],
         stroke=TOKENS["plum"]["fg"], sw=2.0, arrow=True, mk="arr-plum")
    g.pill(1090, 728, 224, 28, "通过门禁 → 更新线上 Registry",
           "#FFFFFF", TOKENS["plum"]["fg"], TOKENS["plum"]["border"], fs=10.6)

    g.save("102-llm-enterprise-eval-guardrails.svg")


if __name__ == "__main__":
    for fn in (gen_95, gen_96, gen_97, gen_98, gen_99, gen_100, gen_101, gen_102):
        fn()
    print("ALL CHAPTER 13 SVGs GENERATED.")
