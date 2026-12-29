#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 6 Management & Engineering Classic Book SVGs (#110-#115) in Design System v2:
  110: Cynefin Framework (5 Complexity Domains)
  111: Pyramid Principle (SCQA Hook x MECE Issue Tree)
  112: Type 1/2 Two-Way Door Decision + RACI Heatmap
  113: Value Stream Mapping (Lead Time vs Process Time) + DORA Metrics
  114: Google SRE Error Budget Burn-Down + Multi-Window Burn Rate Alerts
  115: DDIA CAP Triangle + PACELC Decision Tree + Consistency Spectrum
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


def gen_110_cynefin() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "Cynefin 复杂性决策五域框架（Sense-Making Framework）",
        "Dave Snowden 经典决策地图 · 先判断问题所处的因果域，再匹配对应的行动序列与治理机制",
        "经典书籍全集 · 7/12",
    )

    quads = [
        (52, 138, 626, 274, t["plum"], "复杂域 Complex（未知的未知）", "探测 → 感知 → 响应（Probe - Sense - Respond）",
         ["因果只能事后回顾，无法事前完整预测", "例：新业务 PMF 探索、AI 产品交互范式、组织变革", "打法：小步快跑安全试错，放大有效涌现"]),
        (722, 138, 626, 274, t["indigo"], "繁杂域 Complicated（已知的未知）", "感知 → 分析 → 响应（Sense - Analyze - Respond）",
         ["存在正确解，但需要专家与数据分析才能找到", "例：高并发容量规划、数据库分片架构设计", "打法：引入领域专家、架构评审与基准测试"]),
        (52, 434, 626, 274, t["coral"], "混乱域 Chaotic（无因果秩序）", "行动 → 感知 → 响应（Act - Sense - Respond）",
         ["危机突发、系统失控，没有时间做完整分析", "例：全站 P0 宕机、数据泄露、极端流量雪崩", "打法：立刻止血回滚降级，稳定局势后再复盘"]),
        (722, 434, 626, 274, t["teal"], "清晰域 Clear（已知的已知）", "感知 → 分类 → 响应（Sense - Categorize - Respond）",
         ["因果关系显而易见，拥有标准最佳实践（SOP）", "例：常规账单开票、标准 CI/CD 发版、账号权限开通", "打法：自动化流水线与制度化模板，释放人力"]),
    ]

    for x, y, w, h, acc, title, loop, bullets in quads:
        L.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="1.8"/>')
        L.append(f'<text x="{x+28}" y="{y+42}" font-family="{FONT}" font-size="16" font-weight="700" fill="{acc["fg"]}">{esc(title)}</text>')
        L.append(f'<rect x="{x+28}" y="{y+58}" width="{w-56}" height="32" rx="16" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.2"/>')
        L.append(f'<text x="{x+w/2}" y="{y+79}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(loop)}</text>')
        for i, b in enumerate(bullets):
            L.append(f'<text x="{x+28}" y="{y+130+i*32}" font-family="{FONT}" font-size="12.5" fill="{t["ink_secondary"]}">•  {esc(b)}</text>')

    # Center Confused / Disorder Diamond
    L.append(f'<polygon points="700,348 794,424 700,500 606,424" fill="{t["navy"]}" stroke="#FFFFFF" stroke-width="3"/>')
    L.append(f'<text x="700" y="420" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">混淆域</text>')
    L.append(f'<text x="700" y="440" font-family="{FONT}" font-size="11" fill="#CBD5E1" text-anchor="middle">Confused</text>')

    # Cliff warning between Clear and Chaotic
    L.append(f'<rect x="52" y="728" width="1296" height="46" rx="10" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="700" y="756" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">⚠ 悬崖警示（Complacency Cliff）：把复杂/繁杂问题错当成“清晰域”硬套老 SOP，会导致组织毫无防备地坠入“混乱域”。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_111_pyramid_scqa() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《金字塔原理》SCQA 叙事钩子 × MECE 议题树",
        "Barbara Minto 麦肯锡汇报经典 · 顶部开场引发共鸣，主体结论先行 + 横向 MECE 分论点 + 纵向数据证据支撑",
        "经典书籍全集 · 8/12",
    )

    # Top SCQA Hook Strip
    scqa = [
        ("S · 背景 Situation", "营收稳定增长，但新客获客成本攀升", t["slate_a"]),
        ("C · 冲突 Complication", "Q3 买量 ROI 跌破 1.0，首屏跳出率达 42%", t["coral"]),
        ("Q · 疑问 Question", "不追加预算前提下如何稳住明年增长？", t["amber"]),
        ("A · 答案 Answer", "结论先行：聚焦留存闭环与首屏提速", t["indigo"]),
    ]
    sw, sg = 309, 20
    for i, (st, sd, acc) in enumerate(scqa):
        sx = 52 + i * (sw + sg)
        L.append(f'<rect x="{sx}" y="136" width="{sw}" height="80" rx="10" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="1.5"/>')
        L.append(f'<text x="{sx+16}" y="166" font-family="{FONT}" font-size="13" font-weight="700" fill="{acc["fg"]}">{esc(st)}</text>')
        L.append(f'<text x="{sx+16}" y="193" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(sd)}</text>')
        if i < 3:
            L.append(arrow_h(sx + sw + 2, sx + sw + sg - 2, 176, t["ink_muted"], sw=1.6, size=6))

    # Apex Conclusion Box
    L.append(f'<rect x="404" y="256" width="592" height="74" rx="12" fill="{t["navy"]}"/>')
    L.append(f'<text x="700" y="286" font-family="{FONT}" font-size="11.5" font-weight="600" fill="#93C5FD" text-anchor="middle">CORE CONCLUSION（中心论点 · 结论先行）</text>')
    L.append(f'<text x="700" y="314" font-family="{FONT}" font-size="16" font-weight="700" fill="#FFFFFF" text-anchor="middle">通过「首屏提速 + 复购闭环 + 减负提效」实现零新增预算 +22% GMV</text>')

    # 3 MECE Pillars
    pillars = [
        (256, "分论点 1：提升进店转化", "把流失在等待中的流量救回来", t["teal"]),
        (700, "分论点 2：激活存量复购", "把一次性流量转为复利资产", t["indigo"]),
        (1144, "分论点 3：释放研发产能", "砍掉低 ROI 需求聚焦主航道", t["amber"]),
    ]
    for px, pt, ps, acc in pillars:
        L.append(f'<polyline points="700,330 700,362 {px},362 {px},390" fill="none" stroke="{t["border_strong"]}" stroke-width="1.8"/>')
        L.append(f'<rect x="{px-184}" y="390" width="368" height="82" rx="10" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="1.8"/>')
        L.append(f'<text x="{px}" y="422" font-family="{FONT}" font-size="14" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(pt)}</text>')
        L.append(f'<text x="{px}" y="449" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(ps)}</text>')

    # 6 Evidence Leaf Cards
    leaves = [
        (156, 256, "证据 1A", "首页 RT 1.4s→0.8s", "A/B 预测转化 +6.2%", t["teal"]),
        (356, 256, "证据 1B", "监控召回 ≥80%", "减少静默损单 -35%", t["teal"]),
        (600, 700, "证据 2A", "会员周期券阶梯", "M3 复购 32%→41%", t["indigo"]),
        (800, 700, "证据 2B", "SEO 内容自然流", "零 CAC 占比 55%", t["indigo"]),
        (1044, 1144, "证据 3A", "营销活动免发版", "上线周期 5d→2h", t["amber"]),
        (1244, 1144, "证据 3B", "AI 辅助 CR / 测试", "人力吞吐提升 +30%", t["amber"]),
    ]
    for lx, px, tag, head, metric, acc in leaves:
        L.append(f'<polyline points="{px},472 {px},508 {lx},508 {lx},538" fill="none" stroke="{t["border_strong"]}" stroke-width="1.4"/>')
        L.append(f'<rect x="{lx-90}" y="538" width="180" height="114" rx="9" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.4"/>')
        L.append(f'<rect x="{lx-90}" y="538" width="180" height="4" rx="2" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{lx}" y="566" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(tag)}</text>')
        L.append(f'<text x="{lx}" y="594" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(head)}</text>')
        L.append(f'<text x="{lx}" y="622" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">{esc(metric)}</text>')

    L.append(f'<rect x="52" y="704" width="1296" height="62" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="730" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle">金字塔三原则：① 以上统下（下层支撑上层） · ② 归类分组（每层 ≤ 4 组） · ③ 横向 MECE（不重不漏）</text>')
    L.append(f'<text x="700" y="751" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">适用场景：战略汇报、季度规划、晋升述职与重大技术方案评审（Design Doc / RFC）。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_112_twoway_raci() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "决策与治理双联：单向门/双向门决策矩阵 × RACI 权责热力表",
        "贝佐斯 Type 1/2 决策框架（区分可逆性以提速）+ 跨职能项目 RACI 矩阵（消除三不管与多人担责）",
        "经典书籍全集 · 9/12",
    )

    # LEFT: Type 1 vs Type 2 Doors
    L.append(f'<rect x="52" y="136" width="566" height="628" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="335" y="170" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">A. 单向门 vs 双向门决策矩阵</text>')

    doors = [
        (198, "Type 1 · 单向门（不可逆）", "影响巨大 · 难以回滚 · 高代价",
         ["例：核心数据库选型、公开定价体系、并购签约", "决策流程：充分论证 + 预演失败 + 多方评审", "拍板层级：VP / CTO / 架构委员会严格把关"], t["coral"]),
        (466, "Type 2 · 双向门（可逆）", "低成本回滚 · 允许快速试错",
         ["例：UI 改版 A/B、新 Prompt 灰度、内部工具试用", "决策流程：70% 信息即拍板，先上线看数据", "拍板层级：直接下放一线负责人，拒绝层层审批"], t["teal"]),
    ]
    for dy, dt, ds, bullets, acc in doors:
        L.append(f'<rect x="78" y="{dy}" width="514" height="240" rx="12" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.8"/>')
        L.append(f'<rect x="78" y="{dy}" width="514" height="44" rx="12" fill="{acc["bg"]}"/>')
        L.append(f'<rect x="78" y="{dy+26}" width="514" height="18" fill="{acc["bg"]}"/>')
        L.append(f'<text x="102" y="{dy+28}" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{acc["fg"]}">{esc(dt)}</text>')
        L.append(f'<text x="572" y="{dy+28}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{acc["fg"]}" text-anchor="end">{esc(ds)}</text>')
        for i, b in enumerate(bullets):
            L.append(f'<text x="102" y="{dy+90+i*44}" font-family="{FONT}" font-size="12.5" fill="{t["ink_secondary"]}">•  {esc(b)}</text>')

    # RIGHT: RACI Heatmap
    L.append(f'<rect x="646" y="136" width="702" height="628" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="997" y="170" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">B. 跨团队项目 RACI 权责热力矩阵</text>')

    roles = ["里程碑 / 关键动作", "产品", "前端", "后端", "SRE", "业务"]
    rows = [
        ("目标与指标口径对齐", ["A", "C", "C", "I", "R"]),
        ("架构评审与接口契约", ["I", "R", "A", "C", "I"]),
        ("核心链路开发与联调", ["C", "R", "R", "I", "I"]),
        ("压测与灰度放量门禁", ["I", "C", "C", "A", "I"]),
        ("上线复盘与收益归因", ["R", "C", "C", "C", "A"]),
    ]
    badge_style = {
        "R": (t["indigo"]["fg"], "#FFFFFF", "执行"),
        "A": (t["coral"]["fg"], "#FFFFFF", "拍板"),
        "C": (t["amber"]["bg"], t["amber"]["fg"], "咨询"),
        "I": (t["slate_a"]["bg"], t["slate_a"]["fg"], "知会"),
    }

    x0, y0 = 674, 212
    w_task = 212
    w_col = 84
    row_h = 74

    # Header row
    L.append(f'<rect x="{x0}" y="{y0}" width="{w_task}" height="48" rx="6" fill="{t["navy"]}"/>')
    L.append(f'<text x="{x0+w_task/2}" y="{y0+29}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{roles[0]}</text>')
    for ci, rname in enumerate(roles[1:]):
        cx = x0 + w_task + 8 + ci * (w_col + 6)
        L.append(f'<rect x="{cx}" y="{y0}" width="{w_col}" height="48" rx="6" fill="{t["navy"]}"/>')
        L.append(f'<text x="{cx+w_col/2}" y="{y0+29}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{rname}</text>')

    for ri, (task, vals) in enumerate(rows):
        ry = y0 + 58 + ri * (row_h + 10)
        L.append(f'<rect x="{x0}" y="{ry}" width="{w_task}" height="{row_h}" rx="7" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2"/>')
        L.append(f'<text x="{x0+14}" y="{ry+42}" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["ink"]}">{esc(task)}</text>')
        for ci, v in enumerate(vals):
            cx = x0 + w_task + 8 + ci * (w_col + 6)
            bg, fg, lbl = badge_style[v]
            L.append(f'<rect x="{cx}" y="{ry}" width="{w_col}" height="{row_h}" rx="7" fill="{bg}"/>')
            L.append(f'<text x="{cx+w_col/2}" y="{ry+36}" font-family="{FONT}" font-size="18" font-weight="700" fill="{fg}" text-anchor="middle">{v}</text>')
            L.append(f'<text x="{cx+w_col/2}" y="{ry+57}" font-family="{FONT}" font-size="10.5" fill="{fg}" text-anchor="middle">{lbl}</text>')

    # Bottom rule note
    L.append(f'<rect x="674" y="688" width="646" height="48" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="997" y="717" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">铁律：每一行必须有且仅有 1 个 A（唯一最终拍板人）；没有 A 则推诿，多个 A 则内耗。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_113_vsm_dora() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《凤凰项目》&《加速》价值流图 (VSM) × DORA 四大精英指标",
        "将端到端交付过程拆解为“有效加工时间 (PT)”与“排队等待浪费 (WT)”，配合 DORA 指标量化工程效能",
        "经典书籍全集 · 10/12",
    )

    stages = [
        ("PRD 评审", "PT: 4h", "WT: 3.5d", 0.90),
        ("研发编码", "PT: 2.0d", "WT: 1.5d", 0.75),
        ("Code Review", "PT: 1.5h", "WT: 1.8d", 0.65),
        ("QA 回归", "PT: 6h", "WT: 2.2d", 0.80),
        ("变更审批", "PT: 15m", "WT: 1.5d", 0.95),
        ("灰度发布", "PT: 30m", "WT: 0.3d", 0.99),
    ]
    sx0, sw, sg = 64, 194, 22
    for i, (st, pt, wt, ca) in enumerate(stages):
        sx = sx0 + i * (sw + sg)
        L.append(f'<rect x="{sx}" y="156" width="{sw}" height="156" rx="10" fill="{t["surface"]}" stroke="{t["indigo"]["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="{sx}" y="156" width="{sw}" height="40" rx="10" fill="{t["indigo"]["fg"]}"/>')
        L.append(f'<rect x="{sx}" y="178" width="{sw}" height="18" fill="{t["indigo"]["fg"]}"/>')
        L.append(f'<text x="{sx+sw/2}" y="182" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(st)}</text>')
        L.append(f'<text x="{sx+16}" y="228" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["teal"]["fg"]}">{pt}</text>')
        L.append(f'<text x="{sx+16}" y="254" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["coral"]["fg"]}">{wt}</text>')
        L.append(f'<text x="{sx+16}" y="284" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}">一次通过率 %C/A: {int(ca*100)}%</text>')
        if i < len(stages) - 1:
            L.append(arrow_h(sx + sw + 2, sx + sw + sg - 2, 234, t["ink_muted"], sw=1.8, size=6))

    # Sawtooth timeline (Wait = HIGH, Process = LOW)
    ty_high, ty_low = 374, 434
    pts = []
    for i in range(len(stages)):
        x1 = sx0 + i * (sw + sg)
        xm = x1 + sw * 0.55
        x2 = x1 + sw
        pts.extend([(x1, ty_low), (xm, ty_low), (xm, ty_high), (x2, ty_high)])
    L.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="none" stroke="{t["navy"]}" stroke-width="2.6"/>')
    L.append(f'<text x="64" y="362" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["coral"]["fg"]}">↑ 排队等待时间（WT 浪费：10.8 天）</text>')
    L.append(f'<text x="64" y="460" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["teal"]["fg"]}">↓ 有效加工时间（PT 增值：3.2 天）</text>')
    # Efficiency summary pill
    L.append(f'<rect x="980" y="352" width="368" height="44" rx="22" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["fg"]}" stroke-width="1.5"/>')
    L.append(f'<text x="1164" y="379" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">流动效率 = 3.2 ÷ 14.0 = 22.9%（瓶颈在等待）</text>')

    # DORA 4 Elite Metrics Row
    L.append(f'<text x="64" y="518" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}">DORA 四大精英研发效能指标（速度 × 稳定性平衡）</text>')
    dora = [
        ("部署频率 DF", "按需 / 每日多次", "吞吐与小批量交付能力", t["indigo"]),
        ("变更前置时间 LT", "< 1 小时", "提交代码到生产运行的耗时", t["teal"]),
        ("变更失败率 CFR", "0% – 15%", "引发故障/回滚的发布占比", t["amber"]),
        ("平均恢复时间 MTTR", "< 1 小时", "线上故障止血与恢复速度", t["plum"]),
    ]
    dw, dg = 302, 22
    for i, (dt, dv, dd, acc) in enumerate(dora):
        dx = 64 + i * (dw + dg)
        L.append(f'<rect x="{dx}" y="542" width="{dw}" height="156" rx="12" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.6"/>')
        L.append(f'<rect x="{dx}" y="542" width="{dw}" height="5" rx="2.5" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{dx+20}" y="578" font-family="{FONT}" font-size="13" font-weight="700" fill="{acc["fg"]}">{esc(dt)}</text>')
        L.append(f'<text x="{dx+20}" y="626" font-family="{FONT}" font-size="22" font-weight="700" fill="{t["ink"]}">{esc(dv)}</text>')
        L.append(f'<text x="{dx+20}" y="664" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}">{esc(dd)}</text>')

    L.append(f'<rect x="64" y="726" width="1272" height="44" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="753" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">核心发现：高绩效团队并非牺牲稳定性换速度；自动化测试与小批量发布让“快”和“稳”正相关。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_114_sre_budget() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《Google SRE 运维解密》错误预算消耗与多窗口 Burn Rate 告警",
        "用 SLO 99.9%（月度 43.2 分钟预算）量化“可靠性 vs 创新速度”的共同语言，告别争吵与误报",
        "经典书籍全集 · 11/12",
    )

    # LEFT: Error Budget Step Burn-Down Chart
    px, py, pw, ph = 112, 160, 740, 480
    L.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="{px+18}" y="{py+28}" font-family="{FONT}" font-size="14" font-weight="700" fill="{t["ink"]}">30 天错误预算阶梯消耗（SLO 99.9% · 总计 43.2 分钟）</text>')

    # Governance threshold lines
    for pct, lbl, col in [(0.75, "25% 警戒线", t["amber"]["fg"]), (0.50, "50% 复盘线", t["amber"]["fg"]), (0.0, "0% 冻结新发布红线", t["coral"]["fg"])]:
        yy = py + 56 + (ph - 96) * (1 - pct)
        L.append(f'<line x1="{px+16}" y1="{yy}" x2="{px+pw-16}" y2="{yy}" stroke="{col}" stroke-width="1.4" stroke-dasharray="6,4"/>')
        L.append(f'<text x="{px+pw-20}" y="{yy-6}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{col}" text-anchor="end">{lbl}</text>')

    # Step burn-down polyline
    y_top, y_bot = py + 56, py + ph - 40
    steps = [
        (px+20, y_top), (px+160, y_top),
        (px+160, y_top+88), (px+320, y_top+88),
        (px+320, y_top+176), (px+500, y_top+176),
        (px+500, y_bot-24), (px+700, y_bot-24),
    ]
    L.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in steps)}" fill="none" stroke="{t["indigo"]["fg"]}" stroke-width="3.6"/>')
    # Incident annotations
    L.append(f'<circle cx="{px+160}" cy="{y_top+88}" r="6" fill="{t["coral"]["fg"]}" stroke="#FFFFFF" stroke-width="2"/>')
    L.append(f'<text x="{px+172}" y="{y_top+82}" font-family="{FONT}" font-size="11" font-weight="600" fill="{t["coral"]["fg"]}">D7 发布回滚 (-9m)</text>')
    L.append(f'<circle cx="{px+320}" cy="{y_top+176}" r="6" fill="{t["coral"]["fg"]}" stroke="#FFFFFF" stroke-width="2"/>')
    L.append(f'<text x="{px+332}" y="{y_top+170}" font-family="{FONT}" font-size="11" font-weight="600" fill="{t["coral"]["fg"]}">D14 缓存穿透 (-10m)</text>')
    L.append(f'<circle cx="{px+500}" cy="{y_bot-24}" r="6" fill="{t["coral"]["fg"]}" stroke="#FFFFFF" stroke-width="2"/>')
    L.append(f'<text x="{px+512}" y="{y_bot-30}" font-family="{FONT}" font-size="11" font-weight="600" fill="{t["coral"]["fg"]}">D22 慢查询雪崩 (-20m)</text>')

    L.append(f'<text x="{px+pw/2}" y="{py+ph+24}" font-family="{FONT}" font-size="12" fill="{t["ink_muted"]}" text-anchor="middle">滚动 30 天窗口（Day 1 → Day 30）</text>')

    # RIGHT: Multi-Window Burn Rate Alert Matrix
    L.append(f'<text x="892" y="182" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}">多窗口 Burn Rate 告警策略</text>')
    alerts = [
        ("P1 电话急呼 · Page", "14.4× 消耗速率", "长窗口 1h + 短窗口 5m\n预算 2% 在 1 小时内烧光", t["coral"]),
        ("P2 值班告警 · Page", "6.0× 消耗速率", "长窗口 6h + 短窗口 30m\n预算 5% 在 6 小时内烧光", t["amber"]),
        ("P3 工单跟进 · Ticket", "1.0× 消耗速率", "长窗口 3d + 短窗口 6h\n稳态匀速消耗，工作日处理", t["indigo"]),
    ]
    for i, (at, ar, ad, acc) in enumerate(alerts):
        ay = 208 + i * 148
        L.append(f'<rect x="892" y="{ay}" width="456" height="128" rx="12" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.6"/>')
        L.append(f'<rect x="892" y="{ay}" width="6" height="128" rx="3" fill="{acc["fg"]}"/>')
        L.append(f'<text x="916" y="{ay+36}" font-family="{FONT}" font-size="14" font-weight="700" fill="{acc["fg"]}">{esc(at)}</text>')
        L.append(f'<rect x="1202" y="{ay+18}" width="128" height="26" rx="13" fill="{acc["bg"]}"/>')
        L.append(f'<text x="1266" y="{ay+35}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(ar)}</text>')
        for li, ln in enumerate(ad.split("\n")):
            L.append(f'<text x="916" y="{ay+74+li*24}" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}">{esc(ln)}</text>')

    L.append(f'<rect x="52" y="704" width="1296" height="62" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="730" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle">治理共识：预算充裕时鼓励快速试错发布；预算耗尽时自动触发“发布冻结”，全员转向稳定性偿还，直至窗口滚动恢复。</text>')
    L.append(f'<text x="700" y="751" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">100% 可靠性是错的——它意味着零发布速度与无穷大的边际成本。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_115_ddia_cap() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《DDIA》CAP 三角形 × PACELC 决策树 × 一致性光谱尺",
        "Martin Kleppmann 分布式数据经典 · 把抽象一致性理论转化为数据库与分布式缓存的真实选型",
        "经典书籍全集 · 12/12",
    )

    # LEFT: CAP Triangle
    L.append(f'<rect x="52" y="134" width="540" height="440" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="322" y="168" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">A. CAP 定理三角形（分区发生时三选二）</text>')
    L.append(f'<polygon points="322,226 150,510 494,510" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["fg"]}" stroke-width="2.4"/>')
    # Vertex badges
    for vx, vy, vt, acc in [(322, 226, "C · 一致性", t["indigo"]), (150, 510, "A · 可用性", t["teal"]), (494, 510, "P · 分区容错", t["amber"])]:
        L.append(f'<rect x="{vx-68}" y="{vy-20}" width="136" height="40" rx="20" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{vx}" y="{vy+5}" font-family="{FONT}" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">{vt}</text>')
    # Edge system labels
    L.append(f'<text x="206" y="362" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["ink_muted"]}" text-anchor="end">CA (单机 RDBMS)</text>')
    L.append(f'<text x="438" y="362" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["indigo"]["fg"]}">CP (Raft/etcd/Spanner)</text>')
    L.append(f'<text x="322" y="544" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">AP (DynamoDB/Cassandra/DNS)</text>')

    # RIGHT: PACELC Decision Tree
    L.append(f'<rect x="618" y="134" width="730" height="440" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="983" y="168" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">B. PACELC 完整选型决策树（兼顾正常无分区时的延迟权衡）</text>')

    L.append(f'<rect x="858" y="200" width="250" height="52" rx="10" fill="{t["navy"]}"/>')
    L.append(f'<text x="983" y="231" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">是否发生网络分区 (P) ?</text>')

    # Branches
    L.append(f'<polyline points="920,252 790,298" fill="none" stroke="{t["amber"]["fg"]}" stroke-width="2"/>')
    L.append(f'<polyline points="1046,252 1176,298" fill="none" stroke="{t["indigo"]["fg"]}" stroke-width="2"/>')
    L.append(f'<rect x="660" y="298" width="260" height="54" rx="9" fill="{t["amber"]["bg"]}" stroke="{t["amber"]["fg"]}" stroke-width="1.5"/>')
    L.append(f'<text x="790" y="321" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["amber"]["fg"]}" text-anchor="middle">YES · 在 A 与 C 间权衡</text>')
    L.append(f'<text x="790" y="341" font-family="{FONT}" font-size="11" fill="{t["ink_secondary"]}" text-anchor="middle">可用性 vs 强一致</text>')

    L.append(f'<rect x="1046" y="298" width="260" height="54" rx="9" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["fg"]}" stroke-width="1.5"/>')
    L.append(f'<text x="1176" y="321" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">ELSE · 在 L 与 C 间权衡</text>')
    L.append(f'<text x="1176" y="341" font-family="{FONT}" font-size="11" fill="{t["ink_secondary"]}" text-anchor="middle">低延迟 vs 强一致（日常 99.9%）</text>')

    # Outcome cards
    outcomes = [
        (652, "PC / EC", "Spanner · etcd · CockroachDB", "宁可拒绝/慢一点，也要绝对账平", t["indigo"]),
        (824, "PC / EL", "MongoDB（默认配置）", "分区保一致，平时求快", t["plum"]),
        (1002, "PA / EC", "Yahoo PNUTS", "分区保可用，平时保一致", t["amber"]),
        (1174, "PA / EL", "DynamoDB · Cassandra", "高可用 + 极低延迟（电商/社交）", t["teal"]),
    ]
    for ox, code, sys_name, desc, acc in outcomes:
        L.append(f'<rect x="{ox}" y="396" width="154" height="148" rx="10" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.6"/>')
        L.append(f'<rect x="{ox}" y="396" width="154" height="36" rx="10" fill="{acc["fg"]}"/>')
        L.append(f'<rect x="{ox}" y="418" width="154" height="14" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{ox+77}" y="420" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{code}</text>')
        L.append(f'<text x="{ox+77}" y="466" font-family="{FONT}" font-size="11" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(sys_name)}</text>')
        L.append(f'<text x="{ox+77}" y="502" font-family="{FONT}" font-size="10.5" fill="{t["ink_muted"]}" text-anchor="middle">{esc(desc[:9])}</text>')
        L.append(f'<text x="{ox+77}" y="520" font-family="{FONT}" font-size="10.5" fill="{t["ink_muted"]}" text-anchor="middle">{esc(desc[9:])}</text>')

    # BOTTOM: Consistency Spectrum Bar
    L.append(f'<rect x="52" y="600" width="1296" height="164" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="78" y="632" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{t["ink"]}">C. 一致性强度光谱尺（弱 → 强：左侧延迟低/可用高，右侧编程心智最简单/代价高）</text>')
    spec = [
        ("最终一致 Eventual", "DNS / CDN 缓存", t["slate_a"]),
        ("读己之写 Read-Your-Writes", "发帖后立即可见", t["teal"]),
        ("因果一致 Causal", "评论回复保先后序", t["amber"]),
        ("顺序一致 Sequential", "全局同序无时间锚", t["plum"]),
        ("线性一致 Linearizable", "支付余额 / 分布式锁", t["indigo"]),
    ]
    sw, sg = 234, 18
    for i, (st, se, acc) in enumerate(spec):
        sx = 78 + i * (sw + sg)
        L.append(f'<rect x="{sx}" y="656" width="{sw}" height="82" rx="9" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="1.5"/>')
        L.append(f'<text x="{sx+sw/2}" y="690" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(st)}</text>')
        L.append(f'<text x="{sx+sw/2}" y="716" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(se)}</text>')
        if i < 4:
            L.append(arrow_h(sx + sw + 2, sx + sw + sg - 2, 697, t["ink_muted"], sw=1.6, size=6))
    L.append("</svg>")
    return "\n".join(L)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("110-book-cynefin-framework.svg", gen_110_cynefin()),
        ("111-book-pyramid-scqa-mece.svg", gen_111_pyramid_scqa()),
        ("112-book-twoway-door-raci.svg", gen_112_twoway_raci()),
        ("113-book-vsm-dora-metrics.svg", gen_113_vsm_dora()),
        ("114-book-sre-error-budget.svg", gen_114_sre_budget()),
        ("115-book-ddia-cap-pacelc.svg", gen_115_ddia_cap()),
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
