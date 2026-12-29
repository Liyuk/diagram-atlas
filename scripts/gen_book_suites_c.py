#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 6 SVGs (#144-#149) completing the 4-view MECE sets for:
  - 《Google SRE》: 144 Golden Signals + SLI/SLO/SLA, 145 ICS Incident Flow, 146 Blameless Postmortem Loop
  - 《持续探索》: 147 Weekly Discovery Cadence, 148 Dual-Track Agile Loop, 149 Experiment Matrix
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


def arrow_v(x, y1, y2, color, sw=1.8, size=6.5):
    if y2 > y1:
        poly = f"{x},{y2} {x-size*0.65},{y2-size} {x+size*0.65},{y2-size}"
        return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-size+1}" stroke="{color}" stroke-width="{sw}"/><polygon points="{poly}" fill="{color}"/>'
    poly = f"{x},{y2} {x-size*0.65},{y2+size} {x+size*0.65},{y2+size}"
    return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2+size-1}" stroke="{color}" stroke-width="{sw}"/><polygon points="{poly}" fill="{color}"/>'


def gen_144_sre_sli_slo() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《Google SRE》黄金四信号 × SLI / SLO / SLA 三层契约（Structure）",
        "把模糊的“系统要稳定”拆解为可测量、可告警、可谈判赔付的三层递进指标体系",
        "一书四图 · SRE 2/4",
    )
    # Top 4 Golden Signals
    L.append(f'<text x="52" y="148" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["ink"]}">A. 监控黄金四信号（Four Golden Signals）</text>')
    sigs = [
        ("Latency 延迟", "区分“成功请求延迟”与“错误延迟”\n避免慢报错掩盖真实 P99", t["indigo"]),
        ("Traffic 流量", "衡量系统真实负载压力\n如 HTTP QPS / 并发会话 / TPS", t["teal"]),
        ("Errors 错误率", "显式 5xx + 隐式 200 但返回空/超时\n直接对应用户体验受损", t["coral"]),
        ("Saturation 饱和度", "最紧缺资源的占用率\nCPU / 内存 / 连接池 / 队列堆积", t["amber"]),
    ]
    sw, sg = 309, 20
    for i, (st, sd, acc) in enumerate(sigs):
        sx = 52 + i * (sw + sg)
        L.append(f'<rect x="{sx}" y="168" width="{sw}" height="122" rx="10" fill="{t["canvas"]}" stroke="{acc["fg"]}" stroke-width="1.6"/>')
        L.append(f'<rect x="{sx}" y="168" width="5" height="122" rx="2.5" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{sx+20}" y="202" font-family="{FONT}" font-size="14" font-weight="700" fill="{acc["fg"]}">{st}</text>')
        for li, ln in enumerate(sd.split("\n")):
            L.append(f'<text x="{sx+20}" y="{234+li*24}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(ln)}</text>')

    # Bottom 3-tier SLI -> SLO -> SLA
    L.append(f'<text x="52" y="346" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["ink"]}">B. SLI → SLO → SLA 三层可靠性契约（严禁混为一谈）</text>')
    tiers = [
        ("SLI · 服务等级指标", "定量测量值", "例：成功且延迟 ≤ 300ms 的请求占比（实测 99.94%）", "回答：系统现在表现怎么样？", t["teal"]),
        ("SLO · 服务等级目标", "内部工程目标", "例：滚动 30 天内 SLI ≥ 99.90%（允许 43.2m 错误预算）", "回答：我们承诺做到什么水位？", t["indigo"]),
        ("SLA · 服务等级协议", "对外商业合同", "例：月度可用性 < 99.50% 按比例赔付代金券（留足安全垫）", "回答：打破底线后怎么赔？", t["navy"]),
    ]
    for i, (lt, badge, ex, q, acc) in enumerate(tiers):
        col = acc["fg"] if isinstance(acc, dict) else acc
        bg = acc["bg"] if isinstance(acc, dict) else "#F1F5F9"
        ly = 372 + i * 116
        L.append(f'<rect x="52" y="{ly}" width="1296" height="90" rx="12" fill="{t["surface"]}" stroke="{col}" stroke-width="1.8"/>')
        L.append(f'<rect x="52" y="{ly}" width="268" height="90" rx="12" fill="{col}"/>')
        L.append(f'<rect x="280" y="{ly}" width="40" height="90" fill="{col}"/>')
        L.append(f'<text x="186" y="{ly+40}" font-family="{FONT}" font-size="15" font-weight="700" fill="#FFFFFF" text-anchor="middle">{lt}</text>')
        L.append(f'<text x="186" y="{ly+64}" font-family="{FONT}" font-size="11.5" fill="#E2E8F0" text-anchor="middle">{badge}</text>')
        L.append(f'<text x="348" y="{ly+38}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}">{esc(ex)}</text>')
        L.append(f'<text x="348" y="{ly+66}" font-family="{FONT}" font-size="12" fill="{t["ink_muted"]}">{q}</text>')
        if i < 2:
            L.append(arrow_v(700, ly + 90, ly + 116, t["ink_muted"], sw=1.8))

    L.append(f'<rect x="52" y="726" width="1296" height="44" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="753" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">黄金法则：SLO 必须比 SLA 更严格（如 SLO 99.9% vs SLA 99.5%），这样在真正触发商业赔付之前，内部就已提前报警止血。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_145_sre_ics() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《Google SRE》事故响应 ICS 分级指挥流（Flow · 危机止血）",
        "Incident Command System · 重大故障时严禁“全员涌进一个群乱猜”，用三权分立角色把 MTTR 压至最低",
        "一书四图 · SRE 3/4",
    )
    roles = [
        ("IC · 事故指挥官", "只统筹不敲代码", "拍板降级/回滚 · 分配子任务\n控制节奏 · 保护排查团队免被打扰", t["coral"]),
        ("CL · 沟通联络官", "对外唯一发声口", "每 15 分钟同步状态页与高管\n汇总客服舆情 · 阻断外部插话", t["amber"]),
        ("OL · 运营排查官", "一线执行与止血", "查日志/指标定位根因\n执行回滚 / 切流 / 限流止血动作", t["indigo"]),
    ]
    rw, rg = 414, 27
    for i, (rt, rs, rd, acc) in enumerate(roles):
        rx = 52 + i * (rw + rg)
        L.append(f'<rect x="{rx}" y="142" width="{rw}" height="156" rx="12" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="1.8"/>')
        L.append(f'<text x="{rx+24}" y="182" font-family="{FONT}" font-size="16" font-weight="700" fill="{acc["fg"]}">{rt}</text>')
        L.append(f'<rect x="{rx+rw-142}" y="160" width="120" height="26" rx="13" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1"/>')
        L.append(f'<text x="{rx+rw-82}" y="177" font-family="{FONT}" font-size="11" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{rs}</text>')
        for li, ln in enumerate(rd.split("\n")):
            L.append(f'<text x="{rx+24}" y="{228+li*26}" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}">•  {esc(ln)}</text>')

    # Timeline flow below
    L.append(f'<text x="52" y="352" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["ink"]}">P0 / P1 故障响应标准时间轴（T+0 → 恢复归档）</text>')
    timeline = [
        ("T+0 min", "告警触发", "确认影响面并宣布\n进入应急模式", t["coral"]),
        ("T+5 min", "建房拉角", "指定 IC / CL / OL\n开唯一应急频道", t["amber"]),
        ("T+10 min", "优先止血", "回滚/降级/限流\n先恢复而非追根因", t["indigo"]),
        ("T+15 min", "同步通告", "CL 发布首份状态页\n明确下次更新节点", t["plum"]),
        ("恢复后 24h", "复盘立项", "输出无指责复盘\n录入防呆行动项", t["teal"]),
    ]
    tw, tg = 236, 29
    for i, (tt, th, td, acc) in enumerate(timeline):
        tx = 52 + i * (tw + tg)
        L.append(f'<rect x="{tx}" y="384" width="{tw}" height="240" rx="12" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.6"/>')
        L.append(f'<rect x="{tx}" y="384" width="{tw}" height="44" rx="12" fill="{acc["fg"]}"/>')
        L.append(f'<rect x="{tx}" y="410" width="{tw}" height="18" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{tx+tw/2}" y="412" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{tt}</text>')
        L.append(f'<text x="{tx+tw/2}" y="468" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{th}</text>')
        for li, ln in enumerate(td.split("\n")):
            L.append(f'<text x="{tx+tw/2}" y="{510+li*28}" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(ln)}</text>')
        if i < 4:
            L.append(arrow_h(tx + tw + 4, tx + tw + tg - 4, 504, t["navy"], sw=2))

    L.append(f'<rect x="52" y="676" width="1296" height="84" rx="12" fill="{t["navy"]}"/>')
    L.append(f'<text x="700" y="712" font-family="{FONT}" font-size="14.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">危机铁律：先止血（Mitigate）再查根因（Debug）；单一指挥官负责全局决策，交接时必须口头复述确认。</text>')
    L.append(f'<text x="700" y="738" font-family="{FONT}" font-size="12" fill="#93C5FD" text-anchor="middle">目标：将大型故障中的“沟通混乱耗时”压缩到 5 分钟以内。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_146_sre_postmortem() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《Google SRE》无指责复盘改进行动闭环（Loop · 组织进化）",
        "Blameless Postmortem · 假设每个工程师都基于当时信息做了善意决策，只修复“让错误容易发生的系统”",
        "一书四图 · SRE 4/4",
    )
    steps = [
        ("1. 事实时间线", "精确到分钟还原触发/发现/止血\n不掺杂主观推测与指责", t["slate_a"]),
        ("2. 5 Whys 根因", "连追五层直达系统/流程缺陷\n而非停留在“某人手抖删错”", t["indigo"]),
        ("3. 行动项分级", "P0 防呆自动化（CI/熔断/校验）\n挂 Owner 与明确 DDL", t["amber"]),
        ("4. 验证与共享", "混沌演练验证不再复发\n全组织公开库沉淀案例", t["teal"]),
    ]
    cw, cg = 296, 37
    for i, (st, sd, acc) in enumerate(steps):
        cx = 52 + i * (cw + cg)
        L.append(f'<rect x="{cx}" y="190" width="{cw}" height="248" rx="12" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="1.8"/>')
        L.append(f'<text x="{cx+cw/2}" y="256" font-family="{FONT}" font-size="16" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{st}</text>')
        for li, ln in enumerate(sd.split("\n")):
            L.append(f'<text x="{cx+cw/2}" y="{306+li*30}" font-family="{FONT}" font-size="12.5" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(ln)}</text>')
        if i < 3:
            L.append(arrow_h(cx + cw + 4, cx + cw + cg - 4, 314, t["navy"], sw=2.2))

    # Return Loop back to Step 1 (Organizational Resilience)
    L.append(f'<polyline points="1200,438 1200,520 200,520 200,438" fill="none" stroke="{t["teal"]["fg"]}" stroke-width="2.4" stroke-dasharray="7,4"/>')
    L.append(arrow_v(200, 452, 438, t["teal"]["fg"], sw=2.4, size=7))
    L.append(f'<rect x="520" y="502" width="360" height="34" rx="17" fill="{t["teal"]["fg"]}"/>')
    L.append(f'<text x="700" y="524" font-family="{FONT}" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">↺ 每次故障都转化为更强的系统免疫力</text>')

    # Bad vs Good contrast cards
    L.append(f'<rect x="52" y="576" width="632" height="106" rx="10" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["border"]}" stroke-width="1.4"/>')
    L.append(f'<text x="80" y="610" font-family="{FONT}" font-size="14" font-weight="700" fill="{t["coral"]["fg"]}">✗ 有害问责式结论（禁止）</text>')
    L.append(f'<text x="80" y="644" font-family="{FONT}" font-size="12.5" fill="{t["ink_secondary"]}">“因值班同学不够仔细执行了错误命令，罚款并提醒下次小心。”</text>')

    L.append(f'<rect x="716" y="576" width="632" height="106" rx="10" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["border"]}" stroke-width="1.4"/>')
    L.append(f'<text x="744" y="610" font-family="{FONT}" font-size="14" font-weight="700" fill="{t["teal"]["fg"]}">✓ 无指责系统结论（倡导）</text>')
    L.append(f'<text x="744" y="644" font-family="{FONT}" font-size="12.5" fill="{t["ink_secondary"]}">“CLI 缺乏生产环境二次确认护栏，已新增 Dry-Run 与权限隔离。”</text>')

    L.append(f'<rect x="52" y="706" width="1296" height="58" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="741" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">《Google SRE》四图完结：#144 黄金信号+SLI/SLO/SLA（骨架） → #145 ICS 指挥流（流） → #146 无指责复盘（闭环） → #114 错误预算（权衡）</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_147_cd_cadence() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《持续探索》每周持续发现节奏条（Flow · Weekly Cadence）",
        "Teresa Torres 实战节拍 · 把“偶尔做次用户调研”固化为产品三人组（PM+Design+Eng）每周运转的肌肉记忆",
        "一书四图 · 持续探索 2/4",
    )
    days = [
        ("周一 · 周会对齐", "检查 Desired Outcome\n与在跑实验数据", "PM / Design / Eng", t["indigo"]),
        ("周二 · 用户访谈", "至少 1 场基于真实\n近期行为的故事访谈", "拒绝问“你会用吗”", t["teal"]),
        ("周三 · 机会快照", "提炼 1 页 Interview\nSnapshot 并更新 OST", "将痛点挂入机会树", t["amber"]),
        ("周四 · 假设拆解", "对候选方案列风险假设\n（价值/可用/可行/商业）", "找出最致命的 1 条", t["plum"]),
        ("周五 · 最小实验", "启动 1–3 天轻量验证\n（原型/假门/数据回溯）", "周一回看证据裁决", t["coral"]),
    ]
    cw, cg = 236, 29
    for i, (dt, dd, dm, acc) in enumerate(days):
        cx = 52 + i * (cw + cg)
        L.append(f'<rect x="{cx}" y="196" width="{cw}" height="388" rx="12" fill="{t["canvas"]}" stroke="{acc["fg"]}" stroke-width="1.8"/>')
        L.append(f'<rect x="{cx}" y="196" width="{cw}" height="52" rx="12" fill="{acc["fg"]}"/>')
        L.append(f'<rect x="{cx}" y="226" width="{cw}" height="22" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{cx+cw/2}" y="229" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">{dt}</text>')
        for li, ln in enumerate(dd.split("\n")):
            L.append(f'<text x="{cx+cw/2}" y="{322+li*32}" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["ink"]}" text-anchor="middle">{esc(ln)}</text>')
        L.append(f'<rect x="{cx+18}" y="476" width="{cw-36}" height="68" rx="8" fill="{acc["bg"]}" stroke="{acc["border"]}" stroke-width="1"/>')
        L.append(f'<text x="{cx+cw/2}" y="515" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(dm)}</text>')
        if i < 4:
            L.append(arrow_h(cx + cw + 4, cx + cw + cg - 4, 390, t["navy"], sw=2))

    L.append(f'<rect x="52" y="636" width="1296" height="104" rx="12" fill="{t["navy"]}"/>')
    L.append(f'<text x="700" y="678" font-family="{FONT}" font-size="15" font-weight="700" fill="#FFFFFF" text-anchor="middle">Product Trio（产品铁三角）原则：PM · 设计师 · 工程师共同参与访谈与实验，消灭需求二手传递失真</text>')
    L.append(f'<text x="700" y="710" font-family="{FONT}" font-size="12" fill="#93C5FD" text-anchor="middle">复利效应：坚持 12 周后团队拥有 12 个真实客户故事与 20+ 条已验证假设，远胜 100 页闭门憋出的 PRD。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_148_cd_dual_track() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《持续探索》持续发现 × 持续交付双轨闭环（Loop）",
        "Dual-Track Agile · 上轨低成本验证“该不该做”，下轨高质量稳定交付“经证实值得做的真需求”",
        "一书四图 · 持续探索 3/4",
    )
    # Upper Track: Continuous Discovery
    L.append(f'<rect x="52" y="156" width="1296" height="214" rx="14" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["fg"]}" stroke-width="2"/>')
    L.append(f'<rect x="80" y="182" width="236" height="34" rx="17" fill="{t["indigo"]["fg"]}"/>')
    L.append(f'<text x="198" y="204" font-family="{FONT}" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">上轨 · 持续发现（快速试错）</text>')
    disc = ["用户访谈 / 数据信号", "更新机会树 OST", "假设测试（3–5 天）", "证伪即弃 / 证实放行"]
    for i, lbl in enumerate(disc):
        bx = 80 + i * 316
        L.append(f'<rect x="{bx}" y="244" width="276" height="92" rx="10" fill="{t["surface"]}" stroke="{t["indigo"]["border"]}" stroke-width="1.5"/>')
        L.append(f'<text x="{bx+138}" y="295" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">{lbl}</text>')
        if i < 3:
            L.append(arrow_h(bx + 276 + 2, bx + 314, 290, t["indigo"]["fg"], sw=2))

    # Downward handoff arrow
    L.append(arrow_v(1166, 370, 444, t["teal"]["fg"], sw=2.6, size=8))
    L.append(f'<rect x="1032" y="392" width="268" height="28" rx="14" fill="{t["teal"]["fg"]}"/>')
    L.append(f'<text x="1166" y="411" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">✓ 仅已验证的方案流入开发队列</text>')

    # Lower Track: Continuous Delivery
    L.append(f'<rect x="52" y="444" width="1296" height="214" rx="14" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["fg"]}" stroke-width="2"/>')
    L.append(f'<rect x="80" y="470" width="236" height="34" rx="17" fill="{t["teal"]["fg"]}"/>')
    L.append(f'<text x="198" y="492" font-family="{FONT}" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">下轨 · 持续交付（高质稳态）</text>')
    deliv = ["线上真实指标回流", "灰度发布与可观测", "工程研发与 CI 门禁", "切片 Backlog（MVP）"]
    for i, lbl in enumerate(deliv):
        bx = 80 + i * 316
        L.append(f'<rect x="{bx}" y="532" width="276" height="92" rx="10" fill="{t["surface"]}" stroke="{t["teal"]["border"]}" stroke-width="1.5"/>')
        L.append(f'<text x="{bx+138}" y="583" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">{lbl}</text>')
        if i < 3:
            L.append(arrow_h(bx + 314, bx + 278, 578, t["teal"]["fg"], sw=2))

    # Upward telemetry feedback arrow
    L.append(arrow_v(218, 444, 370, t["amber"]["fg"], sw=2.6, size=8))
    L.append(f'<rect x="84" y="392" width="268" height="28" rx="14" fill="{t["amber"]["fg"]}"/>')
    L.append(f'<text x="218" y="411" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">↺ 真实生产反馈反哺下一轮发现</text>')

    L.append(f'<rect x="52" y="694" width="1296" height="68" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="734" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">双轨并行的价值：工程师永不闲置等 PRD，也再也不必把几周精力浪费在未验证的“拍脑袋功能”上。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_149_cd_experiments() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《持续探索》假设验证实验方法矩阵（Compare · 证据×成本）",
        "按“风险大小匹配实验成本”原则选型：早期高风险假设用轻量实验，后期临近上线才用重型 A/B 测试",
        "一书四图 · 持续探索 4/4",
    )
    px, py, pw, ph = 112, 148, 860, 500
    mx, my = px + pw / 2, py + ph / 2
    L.append(f'<rect x="{px}" y="{py}" width="{pw/2}" height="{ph/2}" fill="{t["teal"]["bg"]}"/>')
    L.append(f'<rect x="{mx}" y="{py}" width="{pw/2}" height="{ph/2}" fill="{t["indigo"]["bg"]}"/>')
    L.append(f'<rect x="{px}" y="{my}" width="{pw/2}" height="{ph/2}" fill="{t["amber"]["bg"]}"/>')
    L.append(f'<rect x="{mx}" y="{my}" width="{pw/2}" height="{ph/2}" fill="{t["coral"]["bg"]}"/>')
    L.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="none" stroke="{t["border_strong"]}" stroke-width="1.5"/>')
    L.append(f'<line x1="{mx}" y1="{py}" x2="{mx}" y2="{py+ph}" stroke="{t["border_strong"]}" stroke-width="1.4" stroke-dasharray="6,4"/>')
    L.append(f'<line x1="{px}" y1="{my}" x2="{px+pw}" y2="{my}" stroke="{t["border_strong"]}" stroke-width="1.4" stroke-dasharray="6,4"/>')

    L.append(f'<text x="{px+18}" y="{py+26}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["teal"]["fg"]}">★ 黄金首选：高证据 · 低成本</text>')
    L.append(f'<text x="{px+pw-18}" y="{py+26}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="end">临门一脚：高证据 · 高成本</text>')
    L.append(f'<text x="{px+18}" y="{py+ph-16}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["amber"]["fg"]}">早期筛查：低证据 · 极低成本</text>')
    L.append(f'<text x="{px+pw-18}" y="{py+ph-16}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="end">严禁滥用：低证据 · 高成本</text>')

    pts = [
        (px+190, py+96, "假门测试 Fake Door", t["teal"]["fg"]),
        (px+290, py+164, "Wizard of Oz 人工模拟", t["teal"]["fg"]),
        (px+140, py+206, "历史日志回溯", t["teal"]["fg"]),
        (px+680, py+100, "全量 A/B 实验", t["indigo"]["fg"]),
        (px+580, py+176, "Beta 灰度试点", t["indigo"]["fg"]),
        (px+150, py+344, "1 对 1 原型测试", t["amber"]["fg"]),
        (px+290, py+406, "问卷 / 意愿调查", t["amber"]["fg"]),
        (px+660, py+386, "闭门大开发再上线看数", t["coral"]["fg"]),
    ]
    for dx, dy, lbl, col in pts:
        L.append(f'<circle cx="{dx}" cy="{dy}" r="7" fill="{col}" stroke="#FFFFFF" stroke-width="2"/>')
        L.append(f'<text x="{dx}" y="{dy-12}" font-family="{FONT}" font-size="11" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{lbl}</text>')

    L.append(f'<text x="46" y="{py+ph/2}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle" transform="rotate(-90 46 {py+ph/2})">证据强度（真实行为 > 口头承诺）</text>')
    L.append(f'<text x="{px+pw/2}" y="{py+ph+26}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">实验开发成本与周期（天 → 月）</text>')

    # Right summary card
    L.append(f'<rect x="1004" y="160" width="344" height="476" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.4"/>')
    L.append(f'<text x="1030" y="198" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["ink"]}">实验推进 3 条铁律</text>')
    rules = [
        ("1. 行为胜于言辞", "优先观察真实点击、留存与付费，不要轻信“这个功能真不错”。", t["teal"]),
        ("2. 阶梯式升级成本", "先用 1 天假门验证需求存在，再投入 2 周做灰度 A/B。", t["indigo"]),
        ("3. 提前写死成功阈值", "跑实验前就定义“做到 X% 才继续”，杜绝事后找借口。", t["amber"]),
    ]
    for i, (rt, rd, acc) in enumerate(rules):
        ry = 228 + i * 126
        L.append(f'<rect x="1026" y="{ry}" width="300" height="108" rx="9" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.3"/>')
        L.append(f'<rect x="1026" y="{ry}" width="5" height="108" rx="2.5" fill="{acc["fg"]}"/>')
        L.append(f'<text x="1044" y="{ry+32}" font-family="{FONT}" font-size="13" font-weight="700" fill="{acc["fg"]}">{rt}</text>')
        L.append(f'<text x="1044" y="{ry+62}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(rd[:14])}</text>')
        L.append(f'<text x="1044" y="{ry+86}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(rd[14:])}</text>')

    L.append(f'<rect x="52" y="704" width="1296" height="62" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="741" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">《持续探索》四图完结：#100 机会解决方案树 OST（骨架） → #147 每周节奏（流） → #148 双轨闭环（环） → #149 实验矩阵（决策）</text>')
    L.append("</svg>")
    return "\n".join(L)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("144-suite-sre-golden-signals-sli-slo.svg", gen_144_sre_sli_slo()),
        ("145-suite-sre-ics-incident-flow.svg", gen_145_sre_ics()),
        ("146-suite-sre-blameless-postmortem-loop.svg", gen_146_sre_postmortem()),
        ("147-suite-cd-weekly-discovery-cadence.svg", gen_147_cd_cadence()),
        ("148-suite-cd-dual-track-agile-loop.svg", gen_148_cd_dual_track()),
        ("149-suite-cd-experiment-matrix.svg", gen_149_cd_experiments()),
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
