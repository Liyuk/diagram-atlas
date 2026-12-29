#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 6 Additional Iconic Book Visual Model SVGs (#126-#131) in Design System v2:
  126: Lean Startup (Build-Measure-Learn Loop + Pivot/Persevere Gate)
  127: Positioning (Mind Ladder + Perceptual Map)
  128: Expected Value Decision Tree + Second-Order Effects Chain
  129: Good Strategy / Bad Strategy (The Kernel + 4 Bad-Strategy Smells)
  130: Measure What Matters (OKR Alignment Tree + CFR Cycle)
  131: IA Sitemap + Progressive Disclosure Funnel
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


def gen_126_lean_startup() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《精益创业》Build-Measure-Learn 闭环 × Pivot / Persevere 决策门",
        "Eric Ries 经典验证循环 · 目标不是“最快写完代码”，而是以最小成本跑完一轮“认知学习周期”",
        "书籍模型扩展 · 1/6",
    )

    # LEFT: BML Cycle
    L.append(f'<rect x="52" y="136" width="668" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="386" y="170" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">A. Build → Measure → Learn 最小可行闭环</text>')

    cx, cy, r = 386, 434, 148
    L.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["border"]}" stroke-width="2" stroke-dasharray="7,4"/>')
    L.append(f'<circle cx="{cx}" cy="{cy}" r="58" fill="{t["navy"]}"/>')
    L.append(f'<text x="{cx}" y="{cy-3}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">最小化</text>')
    L.append(f'<text x="{cx}" y="{cy+17}" font-family="{FONT}" font-size="11.5" fill="#93C5FD" text-anchor="middle">总循环耗时</text>')

    nodes = [
        (cx, cy - r, "1. 开发 Build", "构建最小可行产品 (MVP)\n只验证 1 个核心风险假设", t["indigo"]),
        (cx + 158, cy + 92, "2. 测量 Measure", "追踪可执行指标（留存/转化）\n拒绝虚荣指标（PV/总注册）", t["teal"]),
        (cx - 158, cy + 92, "3. 认知 Learn", "产出经证实的认知\n反哺下一轮核心假设修正", t["amber"]),
    ]
    for nx, ny, nt, nd, acc in nodes:
        L.append(f'<rect x="{nx-114}" y="{ny-44}" width="228" height="88" rx="10" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.8"/>')
        L.append(f'<text x="{nx}" y="{ny-14}" font-family="{FONT}" font-size="14" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(nt)}</text>')
        for li, ln in enumerate(nd.split("\n")):
            L.append(f'<text x="{nx}" y="{ny+12+li*20}" font-family="{FONT}" font-size="11" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(ln)}</text>')

    # RIGHT: Pivot vs Persevere Decision Gate
    L.append(f'<rect x="748" y="136" width="600" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="1048" y="170" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">B. 创新核算 · Pivot 转型 vs Persevere 坚持</text>')

    cards = [
        (206, "Persevere · 坚持并放大", "满足以下 2 项以上信号时加大投入", ["核心群组 M3 留存曲线拉平或微笑回升", "自然推荐 / 口碑占比 > 35% 且 CAC 递减", "关键付费转化率稳定越过盈亏平衡线"], t["teal"]),
        (456, "Pivot · 果断转型", "连续 2 轮实验指标无起色时切换假设", ["客户细分转型（换一类更痛的目标客群）", "价值定位转型（把原辅助功能升为主打）", "增长引擎转型（从买量转向口碑/渠道）"], t["coral"]),
    ]
    for ky, kt, ks, bullets, acc in cards:
        L.append(f'<rect x="778" y="{ky}" width="540" height="226" rx="12" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.7"/>')
        L.append(f'<rect x="778" y="{ky}" width="6" height="226" rx="3" fill="{acc["fg"]}"/>')
        L.append(f'<text x="802" y="{ky+38}" font-family="{FONT}" font-size="15" font-weight="700" fill="{acc["fg"]}">{esc(kt)}</text>')
        L.append(f'<text x="802" y="{ky+64}" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}">{esc(ks)}</text>')
        for bi, b in enumerate(bullets):
            L.append(f'<text x="802" y="{ky+102+bi*36}" font-family="{FONT}" font-size="12.5" fill="{t["ink"]}">•  {esc(b)}</text>')

    L.append(f'<rect x="52" y="736" width="1296" height="40" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="761" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">逆向规划法：写 PRD 时先确定“想验证什么认知 (Learn)” → 再定“看什么指标 (Measure)” → 最后设计“最小功能 (Build)”。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_127_positioning() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《定位》心智阶梯 (Mind Ladder) × 认知感知定位图",
        "Al Ries & Jack Trout 经典心智模型 · 每个品类在用户脑海只装得下前两名，必须寻找未占据的心智空位",
        "书籍模型扩展 · 2/6",
    )

    # LEFT: Mind Ladder
    L.append(f'<rect x="52" y="136" width="520" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="312" y="170" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">A. 消费者心智阶梯（品类记忆法则）</text>')

    rungs = [
        ("第 1 梯级 · 龙头", "默认首选 · 占据核心词", "品牌份额 ≈ 50%", 198, t["navy"], "#FFFFFF"),
        ("第 2 梯级 · 对立者", "“不是老大，但更快/更便宜”", "品牌份额 ≈ 25%", 306, t["indigo"]["fg"], "#FFFFFF"),
        ("第 3 梯级 · 细分王", "锁定垂直场景开创新品类", "高毛利生态位", 414, t["teal"]["fg"], "#FFFFFF"),
        ("第 4+ 梯级 · 不可见", "被遗忘的长尾 · 买量极贵", "必须跳出重建梯子", 522, t["tint"], t["ink_muted"]),
    ]
    for title, desc, meta, y, bg, fg in rungs:
        L.append(f'<rect x="92" y="{y}" width="440" height="84" rx="10" fill="{bg}" stroke="{t["border_strong"]}" stroke-width="1.4"/>')
        L.append(f'<text x="120" y="{y+34}" font-family="{FONT}" font-size="15" font-weight="700" fill="{fg}">{title}</text>')
        L.append(f'<text x="120" y="{y+60}" font-family="{FONT}" font-size="12" fill="{fg}">{desc}</text>')
        L.append(f'<text x="506" y="{y+47}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{fg}" text-anchor="end">{meta}</text>')

    L.append(f'<rect x="92" y="632" width="440" height="58" rx="8" fill="{t["amber"]["bg"]}" stroke="{t["amber"]["border"]}" stroke-width="1.2"/>')
    L.append(f'<text x="312" y="666" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["amber"]["fg"]}" text-anchor="middle">打法：与其在别人的阶梯上争第 4，不如重新切出一条新阶梯当第 1。</text>')

    # RIGHT: Perceptual Map (Empty Space Finder)
    L.append(f'<rect x="600" y="136" width="748" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="974" y="170" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">B. 认知感知定位图（寻找空白心智生态位）</text>')

    px, py, pw, ph = 668, 212, 620, 444
    mx, my = px + pw / 2, py + ph / 2
    L.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="{t["surface"]}" stroke="{t["border_strong"]}" stroke-width="1.4"/>')
    L.append(arrow_v(mx, py + ph, py - 8, t["ink"], sw=2, size=7))
    L.append(arrow_h(px, px + pw + 8, my, t["ink"], sw=2, size=7))

    L.append(f'<text x="{mx}" y="{py-14}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">高度自动化 / AI 自治</text>')
    L.append(f'<text x="{mx}" y="{py+ph+22}" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">重人工配置 / 传统操作</text>')
    L.append(f'<text x="{px+8}" y="{my-10}" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}">轻量易用 (SMB)</text>')
    L.append(f'<text x="{px+pw-8}" y="{my-10}" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="end">企业级治理 (Ent)</text>')

    # Highlighted empty white space!
    L.append(f'<circle cx="{mx+164}" cy="{my-112}" r="76" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["fg"]}" stroke-width="2.2" stroke-dasharray="6,4"/>')
    L.append(f'<text x="{mx+164}" y="{my-118}" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">★ 空白战略位</text>')
    L.append(f'<text x="{mx+164}" y="{my-96}" font-family="{FONT}" font-size="11" fill="{t["indigo"]["fg"]}" text-anchor="middle">本品锚定区</text>')

    # Competitors clustered in crowded quadrants
    for bx, by, bn, col in [
        (mx+196, my+108, "传统巨头 A", t["slate_a"]["fg"]),
        (mx+120, my+146, "老牌 ERP B", t["slate_a"]["fg"]),
        (mx-148, my-110, "轻 AI 插件 C", t["amber"]["fg"]),
        (mx-182, my-62, "个人效率工具 D", t["amber"]["fg"]),
        (mx-150, my+102, "开源小脚本 E", t["ink_muted"]),
    ]:
        L.append(f'<circle cx="{bx}" cy="{by}" r="14" fill="{col}" stroke="#FFFFFF" stroke-width="2"/>')
        L.append(f'<text x="{bx}" y="{by+28}" font-family="{FONT}" font-size="10.5" fill="{t["ink_secondary"]}" text-anchor="middle">{bn}</text>')

    L.append(f'<rect x="52" y="736" width="1296" height="40" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="761" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">定位一句话模板：为【某细分客群】提供【独特品类词】，相比【竞争参照】，做到【唯一可验证差异】。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_128_ev_second_order() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《思考，快与慢》&《原则》概率期望决策树 × 二阶效应推演链",
        "左侧量化不确定性下的期望收益 (EV = Σ P×V)，右侧推演容易被直觉忽略的二阶与三阶连锁反噬",
        "书籍模型扩展 · 3/6",
    )

    # LEFT: Expected Value Decision Tree
    L.append(f'<rect x="52" y="136" width="668" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="386" y="170" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">A. 概率期望决策树（EV = Σ 概率 × 收益）</text>')

    # Decision square
    L.append(f'<rect x="82" y="394" width="104" height="58" rx="8" fill="{t["navy"]}"/>')
    L.append(f'<text x="134" y="428" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">自研 vs 采买</text>')

    branches = [
        (256, "方案 A：自研底座", "EV = +$2.2M", t["indigo"], [
            ("P=60% 成功", "+$5.0M (+$3.0M)", 218),
            ("P=40% 延期", "-$2.0M (-$0.8M)", 294),
        ]),
        (423, "方案 B：开源定制", "EV = +$3.1M ★", t["teal"], [
            ("P=80% 稳态", "+$4.2M (+$3.36M)", 385),
            ("P=20% 重构", "-$1.3M (-$0.26M)", 461),
        ]),
        (590, "方案 C：全量外采", "EV = +$1.4M", t["amber"], [
            ("P=90% 上线", "+$2.0M (+$1.8M)", 552),
            ("P=10% 锁定", "-$4.0M (-$0.4M)", 628),
        ]),
    ]
    for cy, bname, ev_txt, acc, leaves in branches:
        L.append(f'<polyline points="186,423 220,423 220,{cy} 248,{cy}" fill="none" stroke="{acc["fg"]}" stroke-width="2"/>')
        L.append(f'<rect x="248" y="{cy-30}" width="176" height="60" rx="9" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="1.6"/>')
        L.append(f'<text x="336" y="{cy-4}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{bname}</text>')
        L.append(f'<text x="336" y="{cy+18}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{ev_txt}</text>')
        for prob, val, ly in leaves:
            L.append(f'<polyline points="424,{cy} 454,{cy} 454,{ly} 478,{ly}" fill="none" stroke="{acc["border"]}" stroke-width="1.5"/>')
            L.append(f'<rect x="478" y="{ly-22}" width="218" height="44" rx="7" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2"/>')
            L.append(f'<text x="492" y="{ly+4}" font-family="{FONT}" font-size="11" font-weight="700" fill="{acc["fg"]}">{prob}</text>')
            L.append(f'<text x="684" y="{ly+4}" font-family="{FONT}" font-size="11" fill="{t["ink_secondary"]}" text-anchor="end">{val}</text>')

    # RIGHT: Second-Order Effects Chain
    L.append(f'<rect x="748" y="136" width="600" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="1048" y="170" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">B. 二阶效应推演链（“然后呢？”法则）</text>')

    orders = [
        ("一阶结果 · 眼前直觉（1 周内）", "用“无条件补贴券”冲量 → 当月订单暴涨 +40%", "大多数拍脑袋决策只看到这一层", t["indigo"]),
        ("二阶反噬 · 真实博弈（1–3 个月）", "羊毛党涌入 + 商户被迫降价 → 复购率反跌 -18%", "忽略了各方对新规则的套利反应", t["amber"]),
        ("三阶均衡 · 长期后果（6–12 个月）", "老客觉得平时卖贵了 → 品牌心智受损、停补即崩", "短期 KPI 透支了长期护城河", t["coral"]),
    ]
    for i, (ot, od, onote, acc) in enumerate(orders):
        oy = 216 + i * 162
        L.append(f'<rect x="782" y="{oy}" width="532" height="122" rx="12" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.6"/>')
        L.append(f'<rect x="782" y="{oy}" width="6" height="122" rx="3" fill="{acc["fg"]}"/>')
        L.append(f'<text x="806" y="{oy+34}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{acc["fg"]}">{esc(ot)}</text>')
        L.append(f'<text x="806" y="{oy+66}" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["ink"]}">{esc(od)}</text>')
        L.append(f'<text x="806" y="{oy+96}" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}">盲区提示：{esc(onote)}</text>')
        if i < 2:
            L.append(arrow_v(1048, oy + 122, oy + 162, t["ink_muted"], sw=2, size=7))
            L.append(f'<rect x="1064" y="{oy+130}" width="76" height="22" rx="11" fill="{t["tint"]}"/>')
            L.append(f'<text x="1102" y="{oy+145}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{t["ink_muted"]}" text-anchor="middle">然后呢？</text>')

    L.append(f'<rect x="52" y="736" width="1296" height="40" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="761" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">重大决策前先画左边算概率期望，再画右边追问两轮“然后呢？”，同时避开单点押注与短视陷阱。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_129_good_strategy() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《好战略，坏战略》核心三要素架构（The Kernel of Good Strategy）",
        "Richard Rumelt 战略解剖刀 · 用“诊断 → 指导方针 → 连贯行动”拦截一切空洞口号式规划",
        "书籍模型扩展 · 4/6",
    )

    # LEFT: The Kernel (3 stacked pillars linked downward)
    L.append(f'<rect x="52" y="136" width="800" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="452" y="170" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">A. 好战略的三大内核（The Kernel）</text>')

    kernels = [
        ("1. 诊断（Diagnosis）", "把混沌局面简化为唯一致命的核心挑战",
         "例：并非“流量不够”，而是“移动弱网首屏 4.2s 导致 48% 进店顾客流失 + 无主动监控盲区”。", t["indigo"]),
        ("2. 指导方针（Guiding Policy）", "制定明确取舍的应对大原则（说清楚“不做什么”）",
         "例：今年停止平摊人力自建中台，集中 80% 研发火力复用组织已有底座，优先打穿转化与止损。", t["teal"]),
        ("3. 连贯性行动（Coherent Actions）", "一组彼此强化、资源聚焦且带 Gate 的落地动作",
         "例：Q1 聚合接口瘦身 → Q2 业务漏斗主动告警 → Q3 CI 性能预算卡点防回退（环环相扣）。", t["amber"]),
    ]
    for i, (kt, ks, ke, acc) in enumerate(kernels):
        ky = 200 + i * 168
        L.append(f'<rect x="86" y="{ky}" width="732" height="134" rx="12" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.8"/>')
        L.append(f'<rect x="86" y="{ky}" width="8" height="134" rx="4" fill="{acc["fg"]}"/>')
        L.append(f'<text x="114" y="{ky+36}" font-family="{FONT}" font-size="16" font-weight="700" fill="{acc["fg"]}">{esc(kt)}</text>')
        L.append(f'<text x="114" y="{ky+64}" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["ink"]}">{esc(ks)}</text>')
        L.append(f'<rect x="114" y="{ky+78}" width="680" height="40" rx="7" fill="{acc["bg"]}"/>')
        L.append(f'<text x="130" y="{ky+103}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(ke)}</text>')
        if i < 2:
            L.append(arrow_v(452, ky + 134, ky + 168, t["navy"], sw=2.2, size=7))

    # RIGHT: 4 Bad Strategy Smells Checklist
    L.append(f'<rect x="880" y="136" width="468" height="580" rx="12" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["border"]}" stroke-width="1.5"/>')
    L.append(f'<text x="1114" y="170" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">B. 坏战略 4 大症状拦截清单</text>')

    smells = [
        ("✗ 空话连篇（Fluff）", "用“赋能生态/抓手闭环/打造领先”\n掩盖缺乏真实洞察的本质。"),
        ("✗ 回避真问题", "不敢点破最痛的组织/技术瓶颈，\n只罗列皆大欢喜的表面现象。"),
        ("✗ 把目标当战略", "只喊“营收翻倍、零事故”，\n却没有任何如何实现的路径取舍。"),
        ("✗ 愿望清单式堆砌", "10 个并列 P0 全都要做，\n缺乏资源聚焦与明确的不做清单。"),
    ]
    for i, (st, sd) in enumerate(smells):
        sy = 204 + i * 124
        L.append(f'<rect x="906" y="{sy}" width="416" height="104" rx="10" fill="{t["surface"]}" stroke="{t["coral"]["border"]}" stroke-width="1.3"/>')
        L.append(f'<text x="926" y="{sy+32}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["coral"]["fg"]}">{esc(st)}</text>')
        for li, ln in enumerate(sd.split("\n")):
            L.append(f'<text x="926" y="{sy+60+li*22}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(ln)}</text>')

    L.append(f'<rect x="52" y="736" width="1296" height="40" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="761" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">自检标尺：写完年度规划后对照右边逐项排查——如果删掉品牌名依然能套到任何公司，那它就是一份坏战略。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_130_okr_tree() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《OKR 工作法》组织级 OKR 纵向对齐 × 横向依赖与 CFR 闭环",
        "John Doerr 目标管理架构 · 用透明对齐替代命令控制，明确标注跨部门依赖与季度复盘节奏",
        "书籍模型扩展 · 5/6",
    )

    # Company Level
    L.append(f'<rect x="330" y="136" width="740" height="86" rx="12" fill="{t["navy"]}"/>')
    L.append(f'<text x="700" y="166" font-family="{FONT}" font-size="11.5" font-weight="600" fill="#93C5FD" text-anchor="middle">COMPANY OKR（公司级北极星）</text>')
    L.append(f'<text x="700" y="196" font-family="{FONT}" font-size="16" font-weight="700" fill="#FFFFFF" text-anchor="middle">O：成为区域增速第一的 AI 协作平台  ｜  KR1 ARR $61M · KR2 NDR 118%</text>')

    # Department Level (3)
    depts = [
        (256, "产品域 O：缩短首次价值时间", "KR1 激活率 38%→58%\nKR2 AI 采纳率 ≥ 65%", t["indigo"]),
        (700, "研发域 O：守住极速与稳态底线", "KR1 首屏 P95 ≤ 1.8s\nKR2 核心可用性 99.95%", t["teal"]),
        (1144, "商业域 O：提升高价值客群占比", "KR1 Ent 签约 +40 家\nKR2 销售周期 -20%", t["amber"]),
    ]
    for dx, dt, dkr, acc in depts:
        L.append(f'<polyline points="700,222 700,254 {dx},254 {dx},276" fill="none" stroke="{t["border_strong"]}" stroke-width="1.8"/>')
        L.append(f'<rect x="{dx-186}" y="276" width="372" height="106" rx="10" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="1.7"/>')
        L.append(f'<text x="{dx}" y="308" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(dt)}</text>')
        for li, ln in enumerate(dkr.split("\n")):
            L.append(f'<text x="{dx}" y="{338+li*22}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(ln)}</text>')

    # Horizontal cross-team dependency dashed line!
    L.append(f'<line x1="442" y1="329" x2="514" y2="329" stroke="{t["coral"]["fg"]}" stroke-width="2" stroke-dasharray="5,3"/>')
    L.append(f'<text x="478" y="318" font-family="{FONT}" font-size="9.5" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">横向依赖</text>')
    L.append(f'<line x1="886" y1="329" x2="958" y2="329" stroke="{t["coral"]["fg"]}" stroke-width="2" stroke-dasharray="5,3"/>')
    L.append(f'<text x="922" y="318" font-family="{FONT}" font-size="9.5" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">横向依赖</text>')

    # Squad Level (6 cards)
    squads = [
        (156, 256, "引导体验组", "SSO 自动检测 · 80%"),
        (356, 256, "AI 应用组", "引用准确率 ≥ 94%"),
        (600, 700, "前端性能组", "CI 门禁 100% 覆盖"),
        (800, 700, "SRE 稳定性组", "5min 告警召回 ≥ 85%"),
        (1044, 1144, "解决方案组", "SOC2 安全包就绪"),
        (1244, 1144, "PLG 增长组", "免登分享转化 ≥ 18%"),
    ]
    for sx, px, st, sk in squads:
        L.append(f'<polyline points="{px},382 {px},414 {sx},414 {sx},438" fill="none" stroke="{t["border_strong"]}" stroke-width="1.4"/>')
        L.append(f'<rect x="{sx-90}" y="438" width="180" height="86" rx="9" fill="{t["surface"]}" stroke="{t["border_strong"]}" stroke-width="1.3"/>')
        L.append(f'<text x="{sx}" y="472" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(st)}</text>')
        L.append(f'<text x="{sx}" y="498" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="middle">{esc(sk)}</text>')

    # Bottom CFR Cycle Strip
    L.append(f'<rect x="52" y="566" width="1296" height="154" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="78" y="600" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{t["ink"]}">CFR 持续管理闭环（让 OKR 活起来，而非年初写完年底打分）</text>')
    cfrs = [
        ("C · Conversations 持续对话", "双周 1-on-1 对齐进展、风险与阻塞，及时校准优先级。", t["indigo"]),
        ("F · Feedback 双向反馈", "基于事实与数据实时纠偏，强化横向协同透明。", t["teal"]),
        ("R · Recognition 认可激励", "公开复盘并表彰攻克高难度 KR 的跨团队协作。", t["amber"]),
    ]
    cw, cg = 398, 25
    for i, (ct, cd, acc) in enumerate(cfrs):
        cx = 78 + i * (cw + cg)
        L.append(f'<rect x="{cx}" y="620" width="{cw}" height="80" rx="9" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.4"/>')
        L.append(f'<rect x="{cx}" y="620" width="5" height="80" rx="2.5" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{cx+20}" y="650" font-family="{FONT}" font-size="13" font-weight="700" fill="{acc["fg"]}">{esc(ct)}</text>')
        L.append(f'<text x="{cx+20}" y="676" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(cd)}</text>')

    L.append(f'<rect x="52" y="738" width="1296" height="36" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="761" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">打分黄金区：0.6–0.7 表示既有挑战又扎实推进；全员 1.0 说明目标定保守了，不能直接挂钩绩效考核。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_131_ia_progressive() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《信息架构》站点导航树 (IA) × 《设计心理学》渐进式披露三层漏斗",
        "左侧理清全球导航与对象归属层级，右侧控制认知负荷：默认只暴露 80% 高频操作，高级能力逐层展开",
        "书籍模型扩展 · 6/6",
    )

    # LEFT: IA Sitemap Tree
    L.append(f'<rect x="52" y="136" width="700" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="402" y="170" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">A. 信息架构导航树（IA Sitemap）</text>')

    # Root
    L.append(f'<rect x="292" y="200" width="220" height="48" rx="10" fill="{t["navy"]}"/>')
    L.append(f'<text x="402" y="229" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">工作台全局入口 (Home)</text>')

    navs = [
        (166, "项目空间", ["看板视图", "文档协作", "版本里程碑"], t["indigo"]),
        (402, "数据分析", ["核心指标盘", "漏斗归因", "自定义 SQL"], t["teal"]),
        (638, "系统治理", ["成员与权限", "账单与用量", "审计日志"], t["amber"]),
    ]
    for nx, nt, kids, acc in navs:
        L.append(f'<polyline points="402,248 402,282 {nx},282 {nx},306" fill="none" stroke="{t["border_strong"]}" stroke-width="1.6"/>')
        L.append(f'<rect x="{nx-86}" y="306" width="172" height="52" rx="9" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="1.6"/>')
        L.append(f'<text x="{nx}" y="337" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{nt}</text>')
        for ki, ktxt in enumerate(kids):
            ky = 398 + ki * 90
            L.append(f'<line x1="{nx}" y1="{358 if ki==0 else ky-26}" x2="{nx}" y2="{ky}" stroke="{acc["border"]}" stroke-width="1.4"/>')
            L.append(f'<rect x="{nx-80}" y="{ky}" width="160" height="62" rx="8" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.3"/>')
            L.append(f'<text x="{nx}" y="{ky+36}" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["ink"]}" text-anchor="middle">{ktxt}</text>')

    # RIGHT: Progressive Disclosure 3-tier funnel
    L.append(f'<rect x="780" y="136" width="568" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="1064" y="170" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">B. 渐进式披露三层漏斗（控制认知负荷）</text>')

    tiers = [
        ("L1 · 默认主界面（覆盖 80% 用户）", "只放核心主路径与最高频操作", "例：搜索框、新建文档、一键分享", 500, t["teal"]),
        ("L2 · 展开抽屉 / 二级面板（15% 进阶）", "按需点击“更多配置”后呼出", "例：多维筛选、字段显隐、定时提醒", 408, t["indigo"]),
        ("L3 · 专家高级设置（5% 管理员）", "收口至设置页 / CLI / JSON 模式", "例：SSO 策略、Webhook 签名、限流阈值", 316, t["plum"]),
    ]
    for i, (lt, ld, le, tw, acc) in enumerate(tiers):
        ty = 224 + i * 162
        tx = 1064 - tw / 2
        L.append(f'<rect x="{tx}" y="{ty}" width="{tw}" height="126" rx="12" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.8"/>')
        L.append(f'<rect x="{tx}" y="{ty}" width="{tw}" height="38" rx="12" fill="{acc["bg"]}"/>')
        L.append(f'<rect x="{tx}" y="{ty+22}" width="{tw}" height="16" fill="{acc["bg"]}"/>')
        L.append(f'<text x="1064" y="{ty+25}" font-family="{FONT}" font-size="13" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(lt)}</text>')
        L.append(f'<text x="1064" y="{ty+68}" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["ink"]}" text-anchor="middle">{esc(ld)}</text>')
        L.append(f'<text x="1064" y="{ty+98}" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="middle">{esc(le)}</text>')
        if i < 2:
            L.append(arrow_v(1064, ty + 126, ty + 162, t["ink_muted"], sw=1.8, size=6.5))

    L.append(f'<rect x="52" y="736" width="1296" height="40" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="761" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">设计铁律：复杂功能不是不能做，而是绝不能让 80% 的普通用户为 5% 专家用户的按钮买单（视觉噪音）。</text>')
    L.append("</svg>")
    return "\n".join(L)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("126-book-lean-startup-bml.svg", gen_126_lean_startup()),
        ("127-book-positioning-ladder.svg", gen_127_positioning()),
        ("128-book-ev-decision-second-order.svg", gen_128_ev_second_order()),
        ("129-book-good-strategy-kernel.svg", gen_129_good_strategy()),
        ("130-book-okr-alignment-tree.svg", gen_130_okr_tree()),
        ("131-book-ia-progressive-disclosure.svg", gen_131_ia_progressive()),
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
