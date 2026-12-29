#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 6 Design System v2 Feishu native-editable SVG boards (#98-#103)
distilled from 6 classic books:
  98: Thinking in Systems (Stock-and-Flow + R/B Causal Loops + Delays)
  99: Team Topologies (4 Team Types x 3 Interaction Modes)
 100: Continuous Discovery Habits (Opportunity Solution Tree)
 101: User Story Mapping (2D Backbone x Release Slices / MVP Cut)
 102: Competitive Strategy (Porter's Five Forces + Value Chain)
 103: Kano Model (X/Y Satisfaction Curves + Time Decay)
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


def header(W: int, H: int, title: str, subtitle: str, badge: str) -> list[str]:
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


def gen_98_systems_stock_flow() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《系统之美》存量-流量与因果回路图（Stock & Flow + R/B Loops）",
        "Donella Meadows 系统动力学建模 · 研发交付与技术债系统中的增强回路（R）、调节回路（B）与时间延迟（||）",
        "经典书籍蒸馏 · 1/6",
    )

    # Top Zone: Stock & Flow Pipe
    L.append(f'<rect x="52" y="132" width="1296" height="232" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="76" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{t["ink"]}">A. 存量-流量管道（Stock &amp; Flow）</text>')

    # Cloud source left
    L.append(f'<ellipse cx="144" cy="264" rx="56" ry="34" fill="{t["surface"]}" stroke="{t["border_strong"]}" stroke-width="1.5" stroke-dasharray="5,3"/>')
    L.append(f'<text x="144" y="268" font-family="{FONT}" font-size="12" fill="{t["ink_muted"]}" text-anchor="middle">需求池源头</text>')

    # Pipe into Stock 1
    L.append(arrow_h(200, 444, 264, t["indigo"]["fg"], sw=4, size=10))
    # Valve bowtie
    L.append(f'<polygon points="300,248 322,264 300,280" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["fg"]}" stroke-width="1.6"/>')
    L.append(f'<polygon points="344,248 322,264 344,280" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["fg"]}" stroke-width="1.6"/>')
    L.append(f'<text x="322" y="232" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">流入：快捷赶工需求</text>')

    # Stock 1: Tech Debt Stock
    L.append(f'<rect x="444" y="214" width="248" height="100" rx="10" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["fg"]}" stroke-width="2.4"/>')
    L.append(f'<text x="568" y="256" font-family="{FONT}" font-size="16" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">技术债存量（Stock）</text>')
    L.append(f'<text x="568" y="282" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">不可见耦合 · 缺失测试 · 过期依赖</text>')

    # Pipe out to Stock 2 (Refactor)
    L.append(arrow_h(692, 956, 264, t["teal"]["fg"], sw=4, size=10))
    L.append(f'<polygon points="802,248 824,264 802,280" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["fg"]}" stroke-width="1.6"/>')
    L.append(f'<polygon points="846,248 824,264 846,280" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["fg"]}" stroke-width="1.6"/>')
    L.append(f'<text x="824" y="232" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">流出：重构偿还与门禁</text>')

    # Stock 2: Sustainable Velocity
    L.append(f'<rect x="956" y="214" width="276" height="100" rx="10" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["fg"]}" stroke-width="2.4"/>')
    L.append(f'<text x="1094" y="256" font-family="{FONT}" font-size="16" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">健康交付能力（Stock）</text>')
    L.append(f'<text x="1094" y="282" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">高置信发布 · 低缺陷率 · 可预测吞吐</text>')

    # Bottom Zone: R1 Reinforcing Loop (Left) & B1 Balancing Loop (Right)
    # R1
    L.append(f'<rect x="52" y="388" width="630" height="350" rx="12" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["border"]}" stroke-width="1.5"/>')
    L.append(f'<text x="76" y="420" font-family="{FONT}" font-size="14" font-weight="700" fill="{t["coral"]["fg"]}">B. R1 增强回路（恶性滚雪球）</text>')
    L.append(f'<circle cx="367" cy="574" r="106" fill="#FFFFFF" stroke="{t["coral"]["border"]}" stroke-width="2" stroke-dasharray="6,4"/>')
    L.append(f'<text x="367" y="568" font-family="{FONT}" font-size="22" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">R1</text>')
    L.append(f'<text x="367" y="592" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">正反馈放大</text>')

    r_nodes = [
        (367, 466, "赶工跳过测试 (+)"),
        (536, 574, "技术债累积 (+)"),
        (367, 682, "线上缺陷与返工 (+)"),
        (198, 574, "进度压力加剧 (+)"),
    ]
    for nx, ny, nt in r_nodes:
        L.append(f'<rect x="{nx-86}" y="{ny-24}" width="172" height="48" rx="8" fill="{t["surface"]}" stroke="{t["coral"]["fg"]}" stroke-width="1.5"/>')
        L.append(f'<text x="{nx}" y="{ny+5}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(nt)}</text>')
    # Delay marker ||
    L.append(f'<rect x="448" y="616" width="28" height="22" rx="4" fill="{t["amber"]["bg"]}" stroke="{t["amber"]["fg"]}" stroke-width="1.2"/>')
    L.append(f'<text x="462" y="632" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["amber"]["fg"]}" text-anchor="middle">||</text>')
    L.append(f'<text x="518" y="632" font-family="{FONT}" font-size="10.5" fill="{t["amber"]["fg"]}">延迟 1–2 季度爆发</text>')

    # B1
    L.append(f'<rect x="718" y="388" width="630" height="350" rx="12" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["border"]}" stroke-width="1.5"/>')
    L.append(f'<text x="742" y="420" font-family="{FONT}" font-size="14" font-weight="700" fill="{t["teal"]["fg"]}">C. B1 调节回路（自稳平衡）</text>')
    L.append(f'<circle cx="1033" cy="574" r="106" fill="#FFFFFF" stroke="{t["teal"]["border"]}" stroke-width="2" stroke-dasharray="6,4"/>')
    L.append(f'<text x="1033" y="568" font-family="{FONT}" font-size="22" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">B1</text>')
    L.append(f'<text x="1033" y="592" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">负反馈收敛</text>')

    b_nodes = [
        (1033, 466, "固定 20% 债务预算"),
        (1202, 574, "自动化 CI 门禁拦截"),
        (1033, 682, "技术债存量下降 (-)"),
        (864, 574, "交付效率恢复稳定"),
    ]
    for nx, ny, nt in b_nodes:
        L.append(f'<rect x="{nx-86}" y="{ny-24}" width="172" height="48" rx="8" fill="{t["surface"]}" stroke="{t["teal"]["fg"]}" stroke-width="1.5"/>')
        L.append(f'<text x="{nx}" y="{ny+5}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(nt)}</text>')

    L.append(f'<rect x="52" y="756" width="1296" height="36" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="779" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">杠杆点洞察：改变存量最有效的方法不是盯着单次 bug，而是用 CI 门禁关小“流入阀门”、用固定重构预算开大“流出阀门”，并识别 || 延迟效应。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_99_team_topologies() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《团队拓扑》4 团队形态 × 3 交互模式架构图（Team Topologies）",
        "Matthew Skelton & Manuel Pais 组织设计语言 · 以认知负荷为边界优化“快流交付”",
        "经典书籍蒸馏 · 2/6",
    )

    # Stream-aligned teams (3 horizontal amber bars)
    streams = [
        (146, "Stream-Aligned Team A", "消费端交易流团队（端到端对转化负责）"),
        (274, "Stream-Aligned Team B", "商户经营流团队（端到端对入驻与留存负责）"),
        (402, "Stream-Aligned Team C", "增长与营销流团队（端到端对获客与复购负责）"),
    ]
    for sy, st, sd in streams:
        L.append(f'<rect x="76" y="{sy}" width="640" height="82" rx="10" fill="{t["amber"]["bg"]}" stroke="{t["amber"]["fg"]}" stroke-width="2"/>')
        L.append(f'<text x="104" y="{sy+34}" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["amber"]["fg"]}">{esc(st)}</text>')
        L.append(f'<text x="104" y="{sy+59}" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}">{esc(sd)}</text>')
        # Downward X-as-a-Service arrow to Platform Team
        L.append(arrow_v(260 if sy == 402 else 400, sy + 82, 540, t["indigo"]["fg"], sw=1.5, size=5.5)) if sy == 402 else None

    # Collaboration hatched bridge between Team A & Team B
    L.append(f'<rect x="332" y="232" width="128" height="38" rx="6" fill="{t["plum"]["bg"]}" stroke="{t["plum"]["fg"]}" stroke-width="1.4" stroke-dasharray="4,2"/>')
    L.append(f'<text x="396" y="255" font-family="{FONT}" font-size="11" font-weight="700" fill="{t["plum"]["fg"]}" text-anchor="middle">Collaboration 短期协作</text>')

    # Complicated-Subsystem Team (coral)
    L.append(f'<rect x="772" y="146" width="286" height="198" rx="12" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["fg"]}" stroke-width="2"/>')
    L.append(f'<text x="915" y="206" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">Complicated-Subsystem</text>')
    L.append(f'<text x="915" y="234" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">复杂子系统团队</text>')
    L.append(f'<text x="915" y="264" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">推荐排序 / AI 推理引擎</text>')
    L.append(f'<text x="915" y="286" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="middle">保护专家深度 · 屏蔽底层复杂度</text>')
    L.append(arrow_h(716, 772, 200, t["coral"]["fg"], sw=1.8))
    L.append(f'<rect x="716" y="168" width="56" height="20" rx="10" fill="#FFFFFF" stroke="{t["coral"]["border"]}" stroke-width="1"/>')
    L.append(f'<text x="744" y="182" font-family="{FONT}" font-size="9" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">XaaS</text>')

    # Enabling Team (vertical plum bar on right)
    L.append(f'<rect x="1114" y="146" width="234" height="338" rx="12" fill="{t["plum"]["bg"]}" stroke="{t["plum"]["fg"]}" stroke-width="2"/>')
    L.append(f'<text x="1231" y="256" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["plum"]["fg"]}" text-anchor="middle">Enabling Team</text>')
    L.append(f'<text x="1231" y="284" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">赋能团队</text>')
    L.append(f'<text x="1231" y="318" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">架构治理 / SRE / AI 工程</text>')
    L.append(f'<text x="1231" y="342" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="middle">弥合能力缺口 · 不代写业务</text>')
    L.append(f'<line x1="1114" y1="442" x2="716" y2="442" stroke="{t["plum"]["fg"]}" stroke-width="1.8" stroke-dasharray="6,4"/>')
    L.append(arrow_h(730, 716, 442, t["plum"]["fg"], sw=1.8, size=6))
    L.append(f'<rect x="854" y="426" width="150" height="24" rx="12" fill="{t["surface"]}" stroke="{t["plum"]["border"]}" stroke-width="1"/>')
    L.append(f'<text x="929" y="442" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{t["plum"]["fg"]}" text-anchor="middle">Facilitating 虚线赋能</text>')

    # Platform Team (bottom indigo bar)
    L.append(f'<rect x="76" y="538" width="1272" height="96" rx="12" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["fg"]}" stroke-width="2.2"/>')
    L.append(f'<text x="110" y="576" font-family="{FONT}" font-size="16" font-weight="700" fill="{t["indigo"]["fg"]}">Platform Team · 内部开发者平台（IDP）</text>')
    L.append(f'<text x="110" y="604" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}">CI/CD 流水线  ·  可观测平台  ·  K8s 算力编排  ·  AI Gateway  ·  安全合规底座（以 X-as-a-Service 自助方式降低业务团队认知负荷）</text>')
    # XaaS label pills
    for px in (260, 620, 915):
        L.append(f'<rect x="{px-64}" y="502" width="128" height="24" rx="12" fill="{t["surface"]}" stroke="{t["indigo"]["border"]}" stroke-width="1.2"/>')
        L.append(f'<text x="{px}" y="518" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">X-as-a-Service</text>')

    # Bottom Legend: 3 Interaction Modes
    modes = [
        ("Collaboration 协作", "两团队紧密结对探索未知边界（限时数周，切忌常态化）", t["plum"]),
        ("X-as-a-Service 即服务", "清晰 API / SLA 契约自助消费（规模化后默认首选）", t["indigo"]),
        ("Facilitating 赋能", "专家短期辅导消除阻塞（完成后即抽离，不形成依赖）", t["teal"]),
    ]
    mw, mg = 410, 21
    for i, (mt, md, acc) in enumerate(modes):
        mx = 76 + i * (mw + mg)
        L.append(f'<rect x="{mx}" y="666" width="{mw}" height="82" rx="10" fill="{t["canvas"]}" stroke="{acc["border"]}" stroke-width="1.4"/>')
        L.append(f'<rect x="{mx}" y="666" width="5" height="82" rx="2.5" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{mx+20}" y="698" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{acc["fg"]}">{esc(mt)}</text>')
        L.append(f'<text x="{mx+20}" y="724" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(md)}</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_100_ost() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《持续探索》机会解决方案树（Opportunity Solution Tree）",
        "Teresa Torres 产品发现框架 · 从期望业务结果出发，按“痛点机会 → 候选方案 → 低成本假设验证”逐层收敛",
        "经典书籍蒸馏 · 3/6",
    )

    # Level 1: Desired Outcome
    L.append(f'<rect x="470" y="138" width="460" height="78" rx="12" fill="{t["indigo"]["fg"]}"/>')
    L.append(f'<text x="700" y="169" font-family="{FONT}" font-size="12" font-weight="600" fill="#DBEAFE" text-anchor="middle">LEVEL 1 · DESIRED OUTCOME（期望结果）</text>')
    L.append(f'<text x="700" y="198" font-family="{FONT}" font-size="17" font-weight="700" fill="#FFFFFF" text-anchor="middle">新用户 30 日留存率提升 +8pp（34% → 42%）</text>')

    # Level 2: Opportunities (3 branches)
    opps = [
        (256, "机会 A：首次配置门槛高", "“不知道第一步该接什么数据”", t["amber"]),
        (700, "机会 B：难感知业务价值", "“跑完一次后看不出省了多少时间”", t["amber"]),
        (1144, "机会 C：团队协作摩擦大", "“无法一键发给老板/同事对齐”", t["amber"]),
    ]
    for ox, ot, os, acc in opps:
        L.append(f'<polyline points="700,216 700,248 {ox},248 {ox},272" fill="none" stroke="{t["border_strong"]}" stroke-width="1.8"/>')
        L.append(f'<rect x="{ox-170}" y="272" width="340" height="78" rx="10" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="1.8"/>')
        L.append(f'<text x="{ox}" y="302" font-family="{FONT}" font-size="14" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(ot)}</text>')
        L.append(f'<text x="{ox}" y="327" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(os)}</text>')

    # Level 3: Solutions (2 per opp)
    sols = [
        (156, 256, "方案 A1 · 行业模板库", "预置 5 类示例数据"),
        (356, 256, "方案 A2 · AI 引导向导", "对话式自动建表"),
        (600, 700, "方案 B1 · 周报价值卡", "自动统计节省工时"),
        (800, 700, "方案 B2 · 对比基准榜", "同行分位数参照"),
        (1044, 1144, "方案 C1 · 免登只读链接", "评论无需注册"),
        (1244, 1144, "方案 C2 · 飞书/Slack 同步", "状态变更实时推群"),
    ]
    for sx, parent_x, st, sd in sols:
        L.append(f'<polyline points="{parent_x},350 {parent_x},382 {sx},382 {sx},408" fill="none" stroke="{t["border_strong"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="{sx-90}" y="408" width="180" height="82" rx="9" fill="{t["surface"]}" stroke="{t["teal"]["fg"]}" stroke-width="1.6"/>')
        L.append(f'<text x="{sx}" y="440" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">{esc(st)}</text>')
        L.append(f'<text x="{sx}" y="465" font-family="{FONT}" font-size="11" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(sd)}</text>')

    # Level 4: Assumption Tests
    tests = [
        (156, "假门测试 3 天", "点击率 ≥ 45%?", "PASS", t["teal"]),
        (356, "Wizard of Oz", "人工模拟测完成率", "PIVOT", t["coral"]),
        (600, "静态邮件推送", "打开率 & 复访率", "PASS", t["teal"]),
        (800, "10 客户深访", "是否有真实意愿", "TESTING", t["indigo"]),
        (1044, "分享链接原型", "外部点击转化 ≥ 18%", "PASS", t["teal"]),
        (1244, "Webhook MVP", "7 日活跃群数量", "TESTING", t["indigo"]),
    ]
    for tx, tt, td, status, acc in tests:
        L.append(f'<line x1="{tx}" y1="490" x2="{tx}" y2="546" stroke="{t["border_strong"]}" stroke-width="1.4" stroke-dasharray="4,3"/>')
        L.append(f'<rect x="{tx-90}" y="546" width="180" height="106" rx="9" fill="{t["canvas"]}" stroke="{acc["border"]}" stroke-width="1.4"/>')
        L.append(f'<text x="{tx}" y="576" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(tt)}</text>')
        L.append(f'<text x="{tx}" y="599" font-family="{FONT}" font-size="10.5" fill="{t["ink_muted"]}" text-anchor="middle">{esc(td)}</text>')
        L.append(f'<rect x="{tx-42}" y="614" width="84" height="22" rx="11" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="1"/>')
        L.append(f'<text x="{tx}" y="629" font-family="{FONT}" font-size="10" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{status}</text>')

    # Left tier markers
    for ly, ll in [(176, "结果"), (310, "机会"), (448, "方案"), (598, "实验")]:
        L.append(f'<text x="34" y="{ly}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["ink_muted"]}" text-anchor="middle">{ll}</text>')

    L.append(f'<rect x="52" y="704" width="1296" height="62" rx="10" fill="{t["tint"]}" stroke="{t["border"]}" stroke-width="1.2"/>')
    L.append(f'<text x="700" y="730" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle">核心心法：先发散验证“机会”而非直接锁死“方案”；每个机会至少比较 2–3 个竞争方案，用 3–5 天最小实验筛掉伪需求。</text>')
    L.append(f'<text x="700" y="751" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">防坑：绝不把“写个某功能”当成 Desired Outcome；Result 必须是可衡量的用户行为变化。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_101_story_mapping() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《用户故事地图》二维骨干 × MVP 切片地图（User Story Mapping）",
        "Jeff Patton 敏捷交付框架 · 横轴是端到端用户旅程时间线，纵轴是按价值切分的版本发布切片（Release Slices）",
        "经典书籍蒸馏 · 4/6",
    )

    acts = ["1. 发现与选品", "2. 下单与支付", "3. 履约与核销", "4. 复购与评价"]
    tasks = [
        ["搜索/筛选", "详情对比"],
        ["加购/凑单", "支付结算"],
        ["进度追踪", "异常退款"],
        ["分享评价", "会员复购"],
    ]
    r1 = [["关键词检索", "基础卡片展示"], ["单品立即购", "主流支付接入"], ["订单状态页", "人工客服退款"], ["基础图文评", "订单历史复购"]]
    r2 = [["多维筛选排序", "智能相似推荐"], ["券/满减叠加", "合并下单结算"], ["实时轨迹推送", "自助秒退规则"], ["评价返积分", "周期提醒复购"]]
    r3 = [["AI 语义导购", "AR 实景预览"], ["免密极速支付", "跨境多币种"], ["智能改签改期", "AI 售后定责"], ["UGC 攻略种草", "千人千面会员"]]

    gx0, gw = 166, 1182
    col_w = gw / 8.0 - 8
    col_gap = 8

    # Top Activities row
    act_w = (gw - 3 * 16) / 4.0
    for ai, aname in enumerate(acts):
        ax = gx0 + ai * (act_w + 16)
        L.append(f'<rect x="{ax}" y="138" width="{act_w}" height="48" rx="8" fill="{t["navy"]}"/>')
        L.append(f'<text x="{ax+act_w/2}" y="167" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(aname)}</text>')

    # Tasks row
    for ai, tpair in enumerate(tasks):
        for ti, tname in enumerate(tpair):
            idx = ai * 2 + ti
            tx = gx0 + idx * (col_w + col_gap)
            L.append(f'<rect x="{tx}" y="200" width="{col_w}" height="44" rx="7" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["border"]}" stroke-width="1.3"/>')
            L.append(f'<text x="{tx+col_w/2}" y="227" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">{esc(tname)}</text>')

    # Row labels on left
    def draw_slice(sy, label, sub, acc, data):
        L.append(f'<rect x="52" y="{sy}" width="102" height="104" rx="8" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="1.5"/>')
        L.append(f'<text x="103" y="{sy+44}" font-family="{FONT}" font-size="13" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(label)}</text>')
        L.append(f'<text x="103" y="{sy+68}" font-family="{FONT}" font-size="10.5" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(sub)}</text>')
        for ai, pair in enumerate(data):
            for ti, txt in enumerate(pair):
                idx = ai * 2 + ti
                cx = gx0 + idx * (col_w + col_gap)
                L.append(f'<rect x="{cx}" y="{sy+12}" width="{col_w}" height="80" rx="8" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.3"/>')
                L.append(f'<rect x="{cx}" y="{sy+12}" width="4" height="80" rx="2" fill="{acc["fg"]}"/>')
                L.append(f'<text x="{cx+col_w/2+2}" y="{sy+57}" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["ink"]}" text-anchor="middle">{esc(txt)}</text>')

    draw_slice(276, "Release 1", "MVP 端到端闭环", t["teal"], r1)
    # Release cut dashed line
    L.append(f'<line x1="52" y1="396" x2="1348" y2="396" stroke="{t["teal"]["fg"]}" stroke-width="1.8" stroke-dasharray="8,5"/>')
    L.append(f'<rect x="610" y="384" width="180" height="22" rx="11" fill="{t["teal"]["fg"]}"/>')
    L.append(f'<text x="700" y="399" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">✂ MVP 上线切片线</text>')

    draw_slice(418, "Release 2", "转化与体验增强", t["amber"], r2)
    L.append(f'<line x1="52" y1="538" x2="1348" y2="538" stroke="{t["amber"]["fg"]}" stroke-width="1.6" stroke-dasharray="8,5"/>')

    draw_slice(560, "Release 3", "规模化与 AI 提效", t["plum"], r3)

    # Bottom takeaway
    L.append(f'<rect x="52" y="704" width="1296" height="62" rx="10" fill="{t["tint"]}" stroke="{t["border"]}" stroke-width="1.2"/>')
    L.append(f'<text x="700" y="730" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle">核心心法：做“薄而完整的端到端切片”（横向走通全链路），绝不把某一个单点做到完美却让整个旅程跑不通。</text>')
    L.append(f'<text x="700" y="751" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">左侧标签：骨干（Activity/Task）回答“用户按什么顺序做完一件事”；纵向切片回答“先上线哪一层验证核心假设”。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_102_porter() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《竞争战略》波特五力模型 + 价值链双联图（Porter Frameworks）",
        "Michael Porter 经典战略分析工具 · 左侧评估行业利润池吸引力，右侧拆解自身成本与差异化护城河",
        "经典书籍蒸馏 · 5/6",
    )

    # Left half: Porter's Five Forces
    L.append(f'<rect x="52" y="132" width="626" height="584" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="365" y="166" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">A. 波特五力模型（行业吸引力诊断）</text>')

    def force_card(cx, cy, w, h, title, level, note, acc):
        L.append(f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="10" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.6"/>')
        L.append(f'<text x="{cx}" y="{cy-14}" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(title)}</text>')
        L.append(f'<rect x="{cx-32}" y="{cy-2}" width="64" height="20" rx="10" fill="{acc["bg"]}"/>')
        L.append(f'<text x="{cx}" y="{cy+12}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(level)}</text>')
        L.append(f'<text x="{cx}" y="{cy+35}" font-family="{FONT}" font-size="10.5" fill="{t["ink_muted"]}" text-anchor="middle">{esc(note)}</text>')

    force_card(365, 250, 214, 102, "潜在新进入者威胁", "威胁：中", "开源门槛低 · 品牌信任高", t["amber"])
    force_card(365, 626, 214, 102, "替代品威胁", "威胁：高", "通用大模型原生集成能力", t["coral"])
    force_card(168, 438, 184, 114, "买方议价能力", "议价：高", "切换成本需靠工作流锁定", t["coral"])
    force_card(562, 438, 184, 114, "卖方议价能力", "议价：中", "算力/API 多模型路由对冲", t["amber"])

    # Center rivalry
    L.append(f'<rect x="275" y="380" width="180" height="116" rx="12" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["fg"]}" stroke-width="2.2"/>')
    L.append(f'<text x="365" y="426" font-family="{FONT}" font-size="14" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">现有竞争者格局</text>')
    L.append(f'<text x="365" y="451" font-family="{FONT}" font-size="11" fill="{t["ink_secondary"]}" text-anchor="middle">激烈 · 差异化胜出</text>')

    # Inward arrows
    L.append(arrow_v(365, 301, 380, t["amber"]["fg"], sw=1.8))
    L.append(arrow_v(365, 575, 496, t["coral"]["fg"], sw=1.8))
    L.append(arrow_h(260, 275, 438, t["coral"]["fg"], sw=1.8))
    L.append(arrow_h(470, 455, 438, t["amber"]["fg"], sw=1.8))

    # Right half: Porter's Value Chain
    L.append(f'<rect x="704" y="132" width="644" height="584" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="1026" y="166" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">B. 企业价值链（支持活动 + 基本活动 → 利润）</text>')

    # Support activities (4 horizontal bars)
    supps = [
        ("企业基础设施（战略 / 法务 / 财务 / 合规治理）", t["slate_a"]),
        ("人力资源管理（核心人才招聘 / 激励 / 组织拓扑）", t["plum"]),
        ("技术研发投入（核心算法 / 平台底座 / 专利壁垒）", t["indigo"]),
        ("采购与生态（云算力议价 / 多模型路由 / 供应链）", t["amber"]),
    ]
    for i, (st, acc) in enumerate(supps):
        sy = 210 + i * 58
        L.append(f'<rect x="734" y="{sy}" width="500" height="46" rx="7" fill="{acc["bg"]}" stroke="{acc["border"]}" stroke-width="1.4"/>')
        L.append(f'<rect x="734" y="{sy}" width="5" height="46" rx="2.5" fill="{acc["fg"]}"/>')
        L.append(f'<text x="756" y="{sy+28}" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["ink"]}">{esc(st)}</text>')

    # Primary activities (5 columns)
    prim = [
        ("进向物流", "数据采集\n原料接入"),
        ("生产运营", "核心产品\n交付制造"),
        ("出向物流", "分发部署\n渠道交付"),
        ("营销销售", "GTM 获客\n定价转化"),
        ("售后服务", "客户成功\n复购留存"),
    ]
    pw, pg = 92, 10
    for i, (pt, pd) in enumerate(prim):
        px = 734 + i * (pw + pg)
        L.append(f'<rect x="{px}" y="464" width="{pw}" height="186" rx="8" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["fg"]}" stroke-width="1.6"/>')
        L.append(f'<text x="{px+pw/2}" y="516" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">{esc(pt)}</text>')
        for li, line in enumerate(pd.split("\n")):
            L.append(f'<text x="{px+pw/2}" y="{564+li*24}" font-family="{FONT}" font-size="11" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(line)}</text>')

    # Right Margin Arrow / Chevron
    L.append(f'<polygon points="1248,210 1300,210 1330,430 1300,650 1248,650" fill="{t["navy"]}"/>')
    L.append(f'<text x="1282" y="430" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle" transform="rotate(-90 1282 430)">利润 MARGIN</text>')

    L.append(f'<text x="1026" y="686" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">战略落地：把五力识别出的外部威胁，转化为价值链某 1–2 个环节的成本领先或差异化优势。</text>')

    L.append(f'<rect x="52" y="736" width="1296" height="46" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="764" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">联用逻辑：五力回答“这门生意赚不赚钱”，价值链回答“我们凭什么比对手更赚钱”。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_103_kano() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《魅力质量理论》Kano 需求二维曲线坐标图（Kano Model）",
        "狩野纪昭经典需求分类模型 · 用“功能实现度 × 用户满意度”二维曲线决定研发投入优先级与时间衰减",
        "经典书籍蒸馏 · 6/6",
    )

    # Coordinate frame on left
    cx0, cy0, cw, ch = 124, 158, 760, 520
    mx, my = cx0 + cw / 2, cy0 + ch / 2

    L.append(f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.4"/>')
    # Cross axes
    L.append(arrow_h(cx0, cx0 + cw + 14, my, t["ink"], sw=2.0, size=8))
    L.append(arrow_v(mx, cy0 + ch, cy0 - 14, t["ink"], sw=2.0, size=8))

    L.append(f'<text x="{mx+12}" y="{cy0-6}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["ink"]}">非常满意（Delighted）</text>')
    L.append(f'<text x="{mx+12}" y="{cy0+ch+20}" font-family="{FONT}" font-size="12" fill="{t["ink_muted"]}">非常不满（Frustrated）</text>')
    L.append(f'<text x="{cx0+8}" y="{my-10}" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}">完全缺失</text>')
    L.append(f'<text x="{cx0+cw-10}" y="{my-10}" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="end">极其完备（实现度 →）</text>')

    # Performance (Expected) diagonal line
    L.append(f'<line x1="{cx0+56}" y1="{cy0+ch-44}" x2="{cx0+cw-56}" y2="{cy0+44}" stroke="{t["teal"]["fg"]}" stroke-width="3.2" stroke-linecap="round"/>')
    L.append(f'<rect x="{mx+136}" y="{my-154}" width="136" height="26" rx="13" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["fg"]}" stroke-width="1.2"/>')
    L.append(f'<text x="{mx+204}" y="{my-137}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">期望型 Performance</text>')

    # Delighter (Excitement) curve (stays >= y=my on left, shoots up on right)
    d_curve = f"M {cx0+56} {my-10} C {mx-40} {my-14}, {mx+60} {my-36}, {cx0+cw-88} {cy0+38}"
    L.append(f'<path d="{d_curve}" fill="none" stroke="{t["indigo"]["fg"]}" stroke-width="3.4" stroke-linecap="round"/>')
    L.append(f'<rect x="{cx0+104}" y="{my-54}" width="134" height="26" rx="13" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["fg"]}" stroke-width="1.2"/>')
    L.append(f'<text x="{cx0+171}" y="{my-37}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">兴奋型 Delighter</text>')

    # Must-Be (Basic) curve (plunges on left, flattens slightly below y=my on right)
    m_curve = f"M {cx0+92} {cy0+ch-38} C {mx-120} {my+80}, {mx+40} {my+24}, {cx0+cw-56} {my+16}"
    L.append(f'<path d="{m_curve}" fill="none" stroke="{t["coral"]["fg"]}" stroke-width="3.4" stroke-linecap="round"/>')
    L.append(f'<rect x="{cx0+cw-216}" y="{my+32}" width="134" height="26" rx="13" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["fg"]}" stroke-width="1.2"/>')
    L.append(f'<text x="{cx0+cw-149}" y="{my+49}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">基本型 Must-Be</text>')

    # Time decay dashed vertical arrow (Delighter -> Performance -> Must-Be)
    L.append(f'<line x1="{cx0+cw-148}" y1="{cy0+94}" x2="{cx0+cw-148}" y2="{my-2}" stroke="{t["plum"]["fg"]}" stroke-width="2" stroke-dasharray="5,3"/>')
    L.append(arrow_v(cx0 + cw - 148, my - 18, my + 8, t["plum"]["fg"], sw=2, size=6.5))
    L.append(f'<rect x="{cx0+cw-248}" y="{my-90}" width="92" height="22" rx="11" fill="{t["plum"]["bg"]}" stroke="{t["plum"]["border"]}" stroke-width="1"/>')
    L.append(f'<text x="{cx0+cw-202}" y="{my-75}" font-family="{FONT}" font-size="10" font-weight="700" fill="{t["plum"]["fg"]}" text-anchor="middle">时间衰减 ↓</text>')

    # Right-hand 3-card prioritization guide
    L.append(f'<text x="936" y="182" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}">研发投入优先级与案例</text>')
    cards = [
        ("P0 · 基本型 Must-Be（先守底线）", "没有则极度不满，做好了也不加分", "例：支付稳定性、账号安全、基础权限", t["coral"]),
        ("P1 · 期望型 Performance（拼核心）", "实现程度与满意度线性正相关", "例：页面秒开率、搜索准确率、报价透明度", t["teal"]),
        ("P2 · 兴奋型 Delighter（造惊喜）", "没有也不扣分，一有就惊艳拉口碑", "例：AI 一键总结、免填表单、智能预测", t["indigo"]),
    ]
    for i, (ct, cd, ce, acc) in enumerate(cards):
        ky = 212 + i * 160
        L.append(f'<rect x="936" y="{ky}" width="412" height="136" rx="12" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="936" y="{ky}" width="6" height="136" rx="3" fill="{acc["fg"]}"/>')
        L.append(f'<text x="960" y="{ky+36}" font-family="{FONT}" font-size="14" font-weight="700" fill="{acc["fg"]}">{esc(ct)}</text>')
        L.append(f'<text x="960" y="{ky+68}" font-family="{FONT}" font-size="12.5" fill="{t["ink"]}">{esc(cd)}</text>')
        L.append(f'<rect x="960" y="{ky+86}" width="364" height="32" rx="6" fill="{acc["bg"]}"/>')
        L.append(f'<text x="974" y="{ky+107}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(ce)}</text>')

    L.append(f'<rect x="52" y="726" width="1296" height="48" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="755" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">动态规律：今天的“兴奋型”（如 AI 辅助）会在 1–2 年内随市场普及衰减为“期望型”乃至“基本型”，需每半年重新校准需求池。</text>')
    L.append("</svg>")
    return "\n".join(L)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("98-book-systems-stock-flow-cld.svg", gen_98_systems_stock_flow()),
        ("99-book-team-topologies.svg", gen_99_team_topologies()),
        ("100-book-opportunity-solution-tree.svg", gen_100_ost()),
        ("101-book-user-story-mapping.svg", gen_101_story_mapping()),
        ("102-book-porter-five-forces-value-chain.svg", gen_102_porter()),
        ("103-book-kano-model-xy.svg", gen_103_kano()),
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
