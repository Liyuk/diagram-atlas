#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 3 distilled, fully anonymized Feishu native-editable SVG boards
inspired by the EPV annual planning diagram patterns:
  1. sources/06-penetration-funnel.svg (upgraded diagnostic bottleneck funnel)
  2. sources/epv-observability-blindspot-flow.svg (system flow + red blindspot cards + fix strip)
  3. sources/epv-quarterly-calibration-matrix.svg (multi-track quarterly calibration roadmap)

Strict Feishu SVG rules:
- Native shapes only (<rect rx>, <polygon>, <line>, <polyline>, <path>, <text>, <circle>).
- NO <filter>, <clipPath>, <mask>, <pattern>, <foreignObject>, <script>, opacity.
- NO marker-end on lines with stroke-width > 4 (use clean small polygon arrowheads).
"""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from design_tokens import TOKENS, FORBIDDEN_SVG_TAGS

OUT_DIR = ROOT / "sources"
FONT = "PingFang SC, -apple-system, BlinkMacSystemFont, Helvetica Neue, sans-serif"


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def arrow_head(x: float, y: float, direction: str, color: str, size: float = 7) -> str:
    if direction == "up":
        pts = f"{x},{y} {x - size*0.65},{y + size} {x + size*0.65},{y + size}"
    elif direction == "down":
        pts = f"{x},{y} {x - size*0.65},{y - size} {x + size*0.65},{y - size}"
    elif direction == "right":
        pts = f"{x},{y} {x - size},{y - size*0.65} {x - size},{y + size*0.65}"
    else:
        pts = f"{x},{y} {x + size},{y - size*0.65} {x + size},{y + size*0.65}"
    return f'<polygon points="{pts}" fill="{color}"/>'


def gen_diagnostic_funnel() -> str:
    W, H = 1360, 740
    t = TOKENS
    stages = [
        ("1 入口触达", "扫码 / 私域消息 / 官网搜索", 680, t["indigo"]),
        ("2 建连与首屏  ★卡点", "现状均值 4.0s  /  LCP P75 8–12s", 576, t["coral"]),
        ("3 核心接口与商品页  ★", "现状均值 RT 1.4s  →  目标 ≤ 800ms", 472, t["amber"]),
        ("4 加购与下单  ★盲区", "P0–P2 业务漏斗监控空白", 368, t["coral"]),
        ("5 支付与履约", "目标 P0=0  /  核心可用性 ≥ 99.5%", 264, t["teal"]),
    ]

    cx = 400
    y0 = 152
    step_h = 84
    gap = 12

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="16" fill="{t["canvas"]}"/>',
        f'<rect x="18" y="18" width="{W-36}" height="{H-36}" rx="14" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5"/>',
        # Header
        f'<text x="56" y="68" font-family="{FONT}" font-size="24" font-weight="700" fill="{t["ink"]}">用户转化漏斗与卡点归因诊断</text>',
        f'<text x="56" y="96" font-family="{FONT}" font-size="13" fill="{t["ink_muted"]}">移动端弱网 · 中低端机典型链路  |  标红环节为首要体验卡点与监控盲区</text>',
        f'<rect x="1088" y="48" width="214" height="32" rx="16" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["border"]}" stroke-width="1.2"/>',
        f'<text x="1195" y="69" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["coral"]["fg"]}" text-anchor="middle">诊断型漏斗 · 现状 vs 目标 vs 动作</text>',
        f'<line x1="56" y1="118" x2="{W-56}" y2="118" stroke="{t["border"]}" stroke-width="1"/>',
    ]

    # Funnel trapezoids
    for idx, (label, sub, top_w, acc) in enumerate(stages):
        bot_w = top_w - 82 if idx < len(stages) - 1 else top_w - 56
        y1 = y0 + idx * (step_h + gap)
        y2 = y1 + step_h
        pts = f"{cx - top_w/2},{y1} {cx + top_w/2},{y1} {cx + bot_w/2},{y2} {cx - bot_w/2},{y2}"
        lines.append(
            f'<polygon points="{pts}" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="2"/>'
        )
        lines.append(
            f'<text x="{cx}" y="{y1 + 34}" font-family="{FONT}" font-size="16" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(label)}</text>'
        )
        lines.append(
            f'<text x="{cx}" y="{y1 + 60}" font-family="{FONT}" font-size="13" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(sub)}</text>'
        )

    # Right-hand diagnostic annotation cards
    cards = [
        (
            160, 146, t["coral"], "卡点一：首屏等待流失（影响进店转化）",
            [
                "现状：首页打开均值 4.0s，LCP P75 8–12s，核心接口 RT 1.4s",
                "目标：均值 ≤ 3.0s（P90 ≤ 5s），接口 ≤ 800ms（P90 ≤ 1s）",
                "动作：前后端聚合接口瘦身 + 弱网骨架屏 + CI 性能预算门禁",
            ],
        ),
        (
            326, 146, t["coral"], "卡点二：静默异常盲区（损耗已进店 GMV）",
            [
                "现状：P0–P2 业务漏斗监控空白，异常主要靠用户与商户先反馈",
                "目标：主动召回率 ≥ 80%，核心异常 5 分钟内自动发现",
                "动作：统一漏斗埋点 + 主动探测双轨校验 + AI 告警辅助定位",
            ],
        ),
        (
            492, 128, t["slate_a"], "数据校准说明（Q1 基线对齐）",
            [
                "各阶段真实转化率与流失订单数将在 Q1 埋点上线后完成校准，",
                "并作为后续投入排序与 ROI 复盘的统一数据口径。",
            ],
        ),
    ]

    rx_card = 796
    rw_card = 506
    # Subtle orthogonal pointer lines from bottleneck stages to cards
    lines.append(f'<polyline points="670,280 770,280 770,232 796,232" fill="none" stroke="{t["coral"]["border"]}" stroke-width="1.8" stroke-dasharray="5,4"/>')
    lines.append(f'<circle cx="670" cy="280" r="4" fill="{t["coral"]["fg"]}"/>')
    lines.append(f'<polyline points="566,472 770,472 770,398 796,398" fill="none" stroke="{t["coral"]["border"]}" stroke-width="1.8" stroke-dasharray="5,4"/>')
    lines.append(f'<circle cx="566" cy="472" r="4" fill="{t["coral"]["fg"]}"/>')

    for cy, ch, acc, title, bullets in cards:
        lines.append(
            f'<rect x="{rx_card}" y="{cy}" width="{rw_card}" height="{ch}" rx="10" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="1.6"/>'
        )
        lines.append(
            f'<rect x="{rx_card}" y="{cy}" width="6" height="{ch}" rx="3" fill="{acc["fg"]}"/>'
        )
        lines.append(
            f'<text x="{rx_card + 22}" y="{cy + 34}" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["ink"]}">{esc(title)}</text>'
        )
        for bi, btxt in enumerate(bullets):
            by = cy + 66 + bi * 26
            lines.append(
                f'<text x="{rx_card + 22}" y="{by}" font-family="{FONT}" font-size="13" fill="{t["ink_secondary"]}">•  {esc(btxt)}</text>'
            )

    # Bottom footer
    lines.append(f'<line x1="56" y1="{H-64}" x2="{W-56}" y2="{H-64}" stroke="{t["border"]}" stroke-width="1"/>')
    lines.append(
        f'<text x="56" y="{H-38}" font-family="{FONT}" font-size="12" fill="{t["ink_muted"]}">核心原则：把有限人力集中在转化最痛（首屏慢）与止损最急（监控盲区）的两个卡点，拒绝平摊资源。</text>'
    )
    lines.append("</svg>")
    return "\n".join(lines)


def gen_observability_blindspot_flow() -> str:
    W, H = 1380, 760
    t = TOKENS

    cols = [
        (
            "端侧业务触点", t["indigo"],
            [
                ("交易 H5（核心基本盘）", "商品 · 加购 · 下单 · 支付", False),
                ("门店自助大屏（新建）", "自助下单 · 断网续传", False),
                ("私域消息入口", "会话触达 · 通知跳转", False),
                ("官网与营销落地页", "品牌承接 · 自然增长试点", False),
            ],
        ),
        (
            "接入与前端底座", t["teal"],
            [
                ("CDN / 拆包 / 缓存", "骨架屏与弱网加载策略", False),
                ("跨端协议与配置渲染", "H5 / 大屏同源 Schema", False),
                ("私域适配热更新层", "独立客户端发版下发", False),
                ("统一业务埋点 SDK", "按门店与版本聚合上报", False),
            ],
        ),
        (
            "服务端与外部依赖", t["amber"],
            [
                ("★ 首页聚合接口瓶颈", "均值 RT 1.4s + 端侧重渲染", True),
                ("订单与结算核心服务", "交易与状态流转主链", False),
                ("支付网关 & 履约通知", "闭环下游强依赖接口", False),
                ("★ 外部消息通道易变", "接口与页面结构易受限", True),
            ],
        ),
        (
            "监控 · 告警 · AI 闭环", t["plum"],
            [
                ("基础监控（已建）", "APM / 服务存活与错误率", False),
                ("★ 盲区：业务漏斗监控", "缺 P0–P2 分级与认领", True),
                ("主动探测（每 5 分钟）", "关键链路与接口拨测", False),
                ("AI 告警分析 Agent", "关联变更自动定位根因", False),
            ],
        ),
    ]

    fixes = [
        ("断点修复 1：首页接口 1.4s", "BFF / 聚合瘦身压至 ≤ 800ms"),
        ("断点修复 2：业务监控空白", "漏斗埋点 + 分级认领 + AI 定位"),
        ("断点修复 3：外部通道靠人工", "主动探测 + 热更新 + 通道降级"),
    ]

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="16" fill="{t["canvas"]}"/>',
        f'<rect x="18" y="18" width="{W-36}" height="{H-36}" rx="14" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5"/>',
        # Header with generous clearance above flow area
        f'<text x="56" y="64" font-family="{FONT}" font-size="24" font-weight="700" fill="{t["ink"]}">系统流转链路与可观测盲区图</text>',
        f'<text x="56" y="92" font-family="{FONT}" font-size="13" fill="{t["ink_muted"]}">红框标注 = 核心性能瓶颈 / 监控盲区  |  底部 3 张修复卡对应闭环治理动作</text>',
        # Legend pills
        f'<rect x="1032" y="44" width="136" height="30" rx="15" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["fg"]}" stroke-width="1.4"/>',
        f'<text x="1100" y="64" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["coral"]["fg"]}" text-anchor="middle">★ 瓶颈 / 盲区</text>',
        f'<rect x="1182" y="44" width="140" height="30" rx="15" fill="{t["tint"]}" stroke="{t["border_strong"]}" stroke-width="1.2"/>',
        f'<text x="1252" y="64" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">正常流转节点</text>',
        # Overhead return feedback rail cleanly separated from title (y=124)
        f'<polyline points="200,152 200,124 1180,124 1180,152" fill="none" stroke="{t["ink_muted"]}" stroke-width="1.6"/>',
        arrow_head(200, 152, "down", t["ink_muted"], 7),
        f'<rect x="570" y="112" width="240" height="24" rx="12" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>',
        f'<text x="690" y="129" font-family="{FONT}" font-size="11" font-weight="600" fill="{t["ink_muted"]}" text-anchor="middle">反馈闭环：异常告警 → 端侧降级与止血</text>',
    ]

    col_w = 278
    col_gap = 46
    start_x = 56
    col_y = 156
    col_h = 414

    col_centers = []
    for ci, (ctitle, acc, items) in enumerate(cols):
        cx = start_x + ci * (col_w + col_gap)
        col_centers.append(cx + col_w / 2)
        # Outer column container
        lines.append(
            f'<rect x="{cx}" y="{col_y}" width="{col_w}" height="{col_h}" rx="12" fill="{acc["bg"]}" stroke="{acc["border"]}" stroke-width="1.5"/>'
        )
        # Column header strip
        lines.append(
            f'<rect x="{cx}" y="{col_y}" width="{col_w}" height="42" rx="12" fill="{acc["fg"]}"/>'
        )
        lines.append(
            f'<rect x="{cx}" y="{col_y + 24}" width="{col_w}" height="18" fill="{acc["fg"]}"/>'
        )
        lines.append(
            f'<text x="{cx + col_w/2}" y="{col_y + 27}" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(ctitle)}</text>'
        )

        # Inter-column forward arrow
        if ci < len(cols) - 1:
            ax1 = cx + col_w + 4
            ax2 = cx + col_w + col_gap - 4
            ay = col_y + col_h / 2
            lines.append(f'<line x1="{ax1}" y1="{ay}" x2="{ax2 - 6}" y2="{ay}" stroke="{t["ink_muted"]}" stroke-width="1.8"/>')
            lines.append(arrow_head(ax2, ay, "right", t["ink_muted"], 7))

        # Inner item cards
        iy0 = col_y + 58
        ih = 76
        igap = 14
        for ii, (ititle, isub, is_hot) in enumerate(items):
            iy = iy0 + ii * (ih + igap)
            fill = t["coral"]["bg"] if is_hot else t["surface"]
            stroke = t["coral"]["fg"] if is_hot else acc["border"]
            sw = 2.0 if is_hot else 1.2
            tfg = t["coral"]["fg"] if is_hot else t["ink"]
            lines.append(
                f'<rect x="{cx + 16}" y="{iy}" width="{col_w - 32}" height="{ih}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
            )
            lines.append(
                f'<text x="{cx + col_w/2}" y="{iy + 32}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{tfg}" text-anchor="middle">{esc(ititle)}</text>'
            )
            lines.append(
                f'<text x="{cx + col_w/2}" y="{iy + 55}" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(isub)}</text>'
            )

    # Bottom fix strip
    fy = 616
    fh = 82
    fw = 384
    fgap = 58
    fx0 = 56
    target_xs = [col_centers[2] - 48, col_centers[3], col_centers[1] + 40]
    for fi, ((ftitle, fsub), tx) in enumerate(zip(fixes, target_xs)):
        fx = fx0 + fi * (fw + fgap)
        fcx = fx + fw / 2
        lines.append(
            f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="10" fill="{t["surface"]}" stroke="{t["coral"]["fg"]}" stroke-width="1.5"/>'
        )
        lines.append(
            f'<rect x="{fx}" y="{fy}" width="{fw}" height="5" rx="2.5" fill="{t["coral"]["fg"]}"/>'
        )
        lines.append(
            f'<text x="{fcx}" y="{fy + 34}" font-family="{FONT}" font-size="14" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(ftitle)}</text>'
        )
        lines.append(
            f'<text x="{fcx}" y="{fy + 60}" font-family="{FONT}" font-size="12.5" fill="{t["ink_secondary"]}" text-anchor="middle">→  {esc(fsub)}</text>'
        )
        # Clean vertical upward arrow pointing directly to columns
        ay_mid = col_y + col_h + 2
        lines.append(f'<line x1="{fcx}" y1="{fy}" x2="{fcx}" y2="{ay_mid + 6}" stroke="{t["coral"]["fg"]}" stroke-width="1.8"/>')
        lines.append(arrow_head(fcx, ay_mid, "up", t["coral"]["fg"], 7))

    lines.append("</svg>")
    return "\n".join(lines)


def gen_quarterly_calibration_matrix() -> str:
    W, H = 1380, 740
    t = TOKENS

    quarters = [
        ("Q1 · 近期承诺", "口径基线 · M1 验收", "#2B5CE6"),
        ("Q2 · 中期校准", "首屏上线 · 监控覆盖", "#1F42B5"),
        ("Q3 · 中期校准", "大屏放量 · AI 定位", "#162E82"),
        ("Q4 · 远期固化", "门禁固化 · 下年输入", "#0B1554"),
    ]

    rows = [
        (
            "交易 H5\n体验 / 监控 / 质量", t["indigo"],
            [
                ("性能与竞品基线", "埋点清单与上报启动"),
                ("首屏与接口优化上线", "P0–P2 核心监控覆盖"),
                ("CI 性能门禁上线", "交易场景配置化模板"),
                ("稳定达标 ≤3s / ≤5s", "零线上 P0 年度复盘"),
            ],
        ),
        (
            "门店自助大屏\nM1 → M2 → M3", t["teal"],
            [
                ("M1 主流程打通", "内测下单 0 失败"),
                ("M2 稳定性与兜底", "连续 7 天可用性 ≥99.5%"),
                ("M3 批量开店上线", "运维手册与排障沉淀"),
                ("规模运营巡检", "会员营销联动评估"),
            ],
        ),
        (
            "私域通道\n探测与热更新", t["amber"],
            [
                ("DOM / 接口探测启动", "影响单量基线盘点"),
                ("5 分钟级拨测闭环", "外部能力变化追踪"),
                ("适配代码动态下发", "多通道降级兜底"),
                ("常态化应急演练", "恢复时长 ≤ 60min"),
            ],
        ),
        (
            "自然增长\n官网 / SEO 试点", t["plum"],
            [
                ("关键词与竞品调研", "目标词库与模板建立"),
                ("AI 模板试点页上线", "小流量验证转化"),
                ("自然线索转化追踪", "评估放量投入 ROI"),
                ("沉淀低成本获客模板", "观察独立拆分信号"),
            ],
        ),
        (
            "全栈协同\nBFF / 自动化 / AI", t["teal"],
            [
                ("对齐全栈边界与脚手架", "核心 E2E 回归启动"),
                ("结对落地 BFF 轻需求", "AI 用例 + 自动 CR"),
                ("独立闭环轻后端域", "告警 AI 辅助定位"),
                ("联合复盘全栈吞吐", "知识库覆盖 ≥ 80%"),
            ],
        ),
    ]

    anchors = [
        "口径基线 100% 齐备 · M1 验收",
        "首屏 ≤3.5s · 监控 ≥50% · M2",
        "召回 ≥60% · AI 定位上线 · M3",
        "全指标达成 · 沉淀下年规划输入",
    ]

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="16" fill="{t["canvas"]}"/>',
        f'<rect x="18" y="18" width="{W-36}" height="{H-36}" rx="14" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5"/>',
        f'<text x="56" y="64" font-family="{FONT}" font-size="24" font-weight="700" fill="{t["ink"]}">年度路线图与季度校准节点</text>',
        f'<text x="56" y="92" font-family="{FONT}" font-size="13" fill="{t["ink_muted"]}">近强承诺 · 中校准 · 远固化  |  横向泳道 × 季度锚点矩阵，避免远期规划写死</text>',
    ]

    x_label = 56
    w_label = 200
    x_q0 = x_label + w_label + 16
    w_q = 252
    q_gap = 14
    y_hdr = 126
    h_hdr = 64

    # Left top header cell
    lines.append(
        f'<rect x="{x_label}" y="{y_hdr}" width="{w_label}" height="{h_hdr}" rx="10" fill="{t["tint"]}" stroke="{t["border"]}" stroke-width="1.2"/>'
    )
    lines.append(
        f'<text x="{x_label + w_label/2}" y="{y_hdr + 38}" font-family="{FONT}" font-size="14" font-weight="700" fill="{t["ink"]}" text-anchor="middle">业务 / 技术轨</text>'
    )

    # Quarter header cells (progressive indigo → navy)
    for qi, (qt, qs, qcolor) in enumerate(quarters):
        qx = x_q0 + qi * (w_q + q_gap)
        lines.append(
            f'<rect x="{qx}" y="{y_hdr}" width="{w_q}" height="{h_hdr}" rx="10" fill="{qcolor}"/>'
        )
        lines.append(
            f'<text x="{qx + w_q/2}" y="{y_hdr + 28}" font-family="{FONT}" font-size="15" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(qt)}</text>'
        )
        lines.append(
            f'<text x="{qx + w_q/2}" y="{y_hdr + 49}" font-family="{FONT}" font-size="12" fill="#E0E7FF" text-anchor="middle">{esc(qs)}</text>'
        )

    # Data rows
    y0 = y_hdr + h_hdr + 14
    row_h = 78
    row_gap = 12
    for ri, (rlabel, acc, cells) in enumerate(rows):
        ry = y0 + ri * (row_h + row_gap)
        parts = rlabel.split("\n")
        # Row label box
        lines.append(
            f'<rect x="{x_label}" y="{ry}" width="{w_label}" height="{row_h}" rx="10" fill="{acc["bg"]}" stroke="{acc["border"]}" stroke-width="1.4"/>'
        )
        lines.append(
            f'<rect x="{x_label}" y="{ry}" width="5" height="{row_h}" rx="2.5" fill="{acc["fg"]}"/>'
        )
        lines.append(
            f'<text x="{x_label + w_label/2 + 2}" y="{ry + 33}" font-family="{FONT}" font-size="14" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(parts[0])}</text>'
        )
        lines.append(
            f'<text x="{x_label + w_label/2 + 2}" y="{ry + 55}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(parts[1])}</text>'
        )

        # Quarter cells
        for qi, (ct, cs) in enumerate(cells):
            qx = x_q0 + qi * (w_q + q_gap)
            lines.append(
                f'<rect x="{qx}" y="{ry}" width="{w_q}" height="{row_h}" rx="10" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.2"/>'
            )
            lines.append(
                f'<text x="{qx + w_q/2}" y="{ry + 33}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(ct)}</text>'
            )
            lines.append(
                f'<text x="{qx + w_q/2}" y="{ry + 55}" font-family="{FONT}" font-size="12" fill="{t["ink_muted"]}" text-anchor="middle">{esc(cs)}</text>'
            )

    # Bottom summary row: 季度度量锚点
    ay = y0 + len(rows) * (row_h + row_gap) + 6
    ah = 44
    lines.append(
        f'<rect x="{x_label}" y="{ay}" width="{w_label}" height="{ah}" rx="8" fill="{t["tint"]}" stroke="{t["border_strong"]}" stroke-width="1.2"/>'
    )
    lines.append(
        f'<text x="{x_label + w_label/2}" y="{ay + 27}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">季度度量锚点</text>'
    )
    for qi, atxt in enumerate(anchors):
        qx = x_q0 + qi * (w_q + q_gap)
        lines.append(
            f'<rect x="{qx}" y="{ay}" width="{w_q}" height="{ah}" rx="8" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["border"]}" stroke-width="1.2"/>'
        )
        lines.append(
            f'<text x="{qx + w_q/2}" y="{ay + 27}" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["indigo"]["fg"]}" text-anchor="middle">{esc(atxt)}</text>'
        )

    lines.append("</svg>")
    return "\n".join(lines)


def validate_svg(path: Path) -> None:
    tree = ET.parse(path)
    bad = []
    for elem in tree.iter():
        tag = elem.tag.split("}")[-1]
        if tag in FORBIDDEN_SVG_TAGS:
            bad.append(tag)
        if "opacity" in elem.attrib:
            bad.append("opacity")
    if bad:
        raise ValueError(f"{path.name} contains forbidden tags/attrs: {sorted(set(bad))}")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    outputs = [
        ("06-penetration-funnel.svg", gen_diagnostic_funnel()),
        ("epv-observability-blindspot-flow.svg", gen_observability_blindspot_flow()),
        ("epv-quarterly-calibration-matrix.svg", gen_quarterly_calibration_matrix()),
    ]
    for name, content in outputs:
        p = OUT_DIR / name
        p.write_text(content, encoding="utf-8")
        validate_svg(p)
        print(f"GENERATED & VALIDATED: {p} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
