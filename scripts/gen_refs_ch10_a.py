#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 6 Design System v2 Feishu native-editable SVG boards (#92-#97)
distilled from the 3 inspected reference URLs:
  92: Situational Leadership X/Y Bell Curve (Hersey-Blanchard S1-S4 x D1-D4)
  93: Basecamp Shape Up Breadboarding (Places / Affordances / Connections)
  94: Uber DOMA (Domain-Oriented Microservice Architecture, 5 layers)
  95: Reforge Growth Loops vs Linear Funnel
  96: FirstMark MAD-style AI & Data Market Landscape
  97: Lean Canvas (PMF stage, highlighting 4 blocks swapped vs BMC)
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


def arrow_h(x1: float, x2: float, y: float, color: str, sw: float = 1.8, size: float = 7) -> str:
    if x2 > x1:
        poly = f"{x2},{y} {x2-size},{y-size*0.65} {x2-size},{y+size*0.65}"
        return f'<line x1="{x1}" y1="{y}" x2="{x2-size+1}" y2="{y}" stroke="{color}" stroke-width="{sw}"/><polygon points="{poly}" fill="{color}"/>'
    poly = f"{x2},{y} {x2+size},{y-size*0.65} {x2+size},{y+size*0.65}"
    return f'<line x1="{x1}" y1="{y}" x2="{x2+size-1}" y2="{y}" stroke="{color}" stroke-width="{sw}"/><polygon points="{poly}" fill="{color}"/>'


def arrow_v(x: float, y1: float, y2: float, color: str, sw: float = 1.8, size: float = 6.5) -> str:
    if y2 > y1:
        poly = f"{x},{y2} {x-size*0.65},{y2-size} {x+size*0.65},{y2-size}"
        return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-size+1}" stroke="{color}" stroke-width="{sw}"/><polygon points="{poly}" fill="{color}"/>'
    poly = f"{x},{y2} {x-size*0.65},{y2+size} {x+size*0.65},{y2+size}"
    return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2+size-1}" stroke="{color}" stroke-width="{sw}"/><polygon points="{poly}" fill="{color}"/>'


def gen_92_situational_leadership() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "情境领导模型二维曲线坐标图（Situational Leadership）",
        "Hersey-Blanchard 经典坐标模型 · 按下属成熟度 D1→D4 动态匹配沟通与授权风格 S1→S4",
        "管理坐标 · 飞书社区文章补图",
    )
    # Coordinate plot area
    px, py, pw, ph = 112, 148, 1216, 444
    mid_x, mid_y = px + pw / 2, py + ph / 2

    # Subtle quadrant tinted backgrounds
    L.append(f'<rect x="{px}" y="{py}" width="{pw/2}" height="{ph/2}" fill="{t["amber"]["bg"]}"/>')
    L.append(f'<rect x="{mid_x}" y="{py}" width="{pw/2}" height="{ph/2}" fill="{t["indigo"]["bg"]}"/>')
    L.append(f'<rect x="{px}" y="{mid_y}" width="{pw/2}" height="{ph/2}" fill="{t["coral"]["bg"]}"/>')
    L.append(f'<rect x="{mid_x}" y="{mid_y}" width="{pw/2}" height="{ph/2}" fill="{t["teal"]["bg"]}"/>')

    # Quadrant borders & outer frame
    L.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="none" stroke="{t["border_strong"]}" stroke-width="1.5"/>')
    L.append(f'<line x1="{mid_x}" y1="{py}" x2="{mid_x}" y2="{py+ph}" stroke="{t["border_strong"]}" stroke-width="1.4" stroke-dasharray="6,4"/>')
    L.append(f'<line x1="{px}" y1="{mid_y}" x2="{px+pw}" y2="{mid_y}" stroke="{t["border_strong"]}" stroke-width="1.4" stroke-dasharray="6,4"/>')

    # Y axis (Supportive / Relationship behavior: low -> high)
    L.append(arrow_v(px, py + ph, py - 12, t["ink"], sw=2.2, size=8))
    L.append(f'<text x="44" y="{py + ph/2}" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle" transform="rotate(-90 44 {py+ph/2})">支持 / 关系行为（低 → 高）</text>')
    L.append(f'<text x="{px-14}" y="{py+24}" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="end">高支持</text>')
    L.append(f'<text x="{px-14}" y="{py+ph-12}" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="end">低支持</text>')

    # X axis (Directive / Task behavior: high -> low, aligned with D1 -> D4 maturity progression)
    L.append(arrow_h(px, px + pw + 12, py + ph, t["ink"], sw=2.2, size=8))
    L.append(f'<text x="{px+18}" y="{py+ph+24}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{t["ink_muted"]}">高指导</text>')
    L.append(f'<text x="{px+pw/2}" y="{py+ph+24}" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle">指导 / 任务行为（高 → 低）  ·  跟随成熟度渐进放权</text>')
    L.append(f'<text x="{px+pw-18}" y="{py+ph+24}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{t["ink_muted"]}" text-anchor="end">低指导</text>')

    # Quadrant title badges (positioned clear of the bell curve)
    quads = [
        (px + 24, py + 24, t["amber"], "S2 · 教练型（Coaching）", "高指导 · 高支持  |  参与决策、频繁反馈"),
        (mid_x + 24, py + 24, t["indigo"], "S3 · 支持型（Supporting）", "低指导 · 高支持  |  建立信任、共同求解"),
        (px + 24, mid_y + 132, t["coral"], "S1 · 指导型（Directing）", "高指导 · 低支持  |  明确指令、紧盯执行"),
        (mid_x + 24, mid_y + 132, t["teal"], "S4 · 授权型（Delegating）", "低指导 · 低支持  |  目标对齐、放手结果"),
    ]
    for qx, qy, acc, qt, qs in quads:
        L.append(f'<rect x="{qx}" y="{qy}" width="318" height="62" rx="10" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="{qx}" y="{qy}" width="5" height="62" rx="2.5" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{qx+18}" y="{qy+26}" font-family="{FONT}" font-size="14" font-weight="700" fill="{acc["fg"]}">{esc(qt)}</text>')
        L.append(f'<text x="{qx+18}" y="{qy+48}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(qs)}</text>')

    # Smooth Bell Curve (S1 -> S2 -> S3 -> S4)
    curve_d = f"M {px+140} {py+340} C {px+210} {py+135}, {px+460} {py+110}, {mid_x} {py+110} C {mid_x+160} {py+110}, {mid_x+380} {py+135}, {px+pw-140} {py+340}"
    L.append(f'<path d="{curve_d}" fill="none" stroke="{t["navy"]}" stroke-width="3.5" stroke-linecap="round"/>')

    # Stage dots along curve
    pts = [
        (px + 140, py + 340, "S1 指导", t["coral"]),
        (px + 410, py + 142, "S2 教练", t["amber"]),
        (mid_x + 210, py + 142, "S3 支持", t["indigo"]),
        (px + pw - 140, py + 340, "S4 授权", t["teal"]),
    ]
    for cx, cy, lbl, acc in pts:
        L.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="{acc["fg"]}" stroke="#FFFFFF" stroke-width="3"/>')
        ly_off = -20 if "S2" in lbl or "S3" in lbl else -20
        L.append(f'<rect x="{cx-44}" y="{cy+ly_off-18}" width="88" height="22" rx="11" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.2"/>')
        L.append(f'<text x="{cx}" y="{cy+ly_off-3}" font-family="{FONT}" font-size="11" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(lbl)}</text>')

    # Bottom 4-stage follower maturity strip (D1 -> D4)
    my, mh = 640, 114
    L.append(f'<text x="112" y="{my+16}" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}">下属成熟度演进轴（Follower Readiness / Maturity）</text>')
    stages = [
        ("D1 · 低成熟度", "能力低 / 意愿波动或不足", "动作：拆细任务 + 每日检查点", t["coral"]),
        ("D2 · 中低成熟度", "具备初步能力 / 信心受挫", "动作：解释 Why + 双向反馈纠偏", t["amber"]),
        ("D3 · 中高成熟度", "能力较强 / 意愿或信心不稳", "动作：倾听阻力 + 共担决策风险", t["indigo"]),
        ("D4 · 高成熟度", "能力强 / 意愿高", "动作：只对结果 + 提供资源护栏", t["teal"]),
    ]
    sw, sg = 290, 18
    for i, (st, sd, sa, acc) in enumerate(stages):
        sx = 112 + i * (sw + sg)
        sy = my + 28
        L.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="82" rx="10" fill="{acc["bg"]}" stroke="{acc["border"]}" stroke-width="1.4"/>')
        L.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="4" rx="2" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{sx+16}" y="{sy+28}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{acc["fg"]}">{esc(st)}</text>')
        L.append(f'<text x="{sx+16}" y="{sy+49}" font-family="{FONT}" font-size="11.5" fill="{t["ink"]}">{esc(sd)}</text>')
        L.append(f'<text x="{sx+16}" y="{sy+69}" font-family="{FONT}" font-size="11" fill="{t["ink_secondary"]}">{esc(sa)}</text>')
        if i < 3:
            L.append(arrow_h(sx + sw + 2, sx + sw + sg - 2, sy + 41, t["ink_muted"], sw=1.5, size=6))

    L.append(f'<text x="700" y="782" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">核心启示：对 D4 用 S1 是微操内耗，对 D1 用 S4 是放任失控；优秀管理者按“任务维度”而非“给某人贴标签”动态切换象限。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_93_breadboarding() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "Basecamp Shape Up · 面包板图（Breadboarding）",
        "去装饰化产品结构草图 · 仅用 3 种元素（Place 场所 / Affordance 可供性 / Connection 连线）快速对齐交互流",
        "湾区产品架构范式",
    )
    # Grammar legend strip
    L.append(f'<rect x="52" y="130" width="1296" height="48" rx="10" fill="{t["tint"]}" stroke="{t["border"]}" stroke-width="1.2"/>')
    L.append(f'<text x="78" y="159" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["ink"]}">三元素语法：</text>')
    L.append(f'<text x="180" y="159" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["indigo"]["fg"]}">1. Place 场所（加粗下划线）</text>')
    L.append(f'<text x="410" y="159" font-family="{FONT}" font-size="12.5" fill="{t["ink_secondary"]}">2. Affordance 可供性（字段 / 按钮 / 文案）</text>')
    L.append(f'<text x="720" y="159" font-family="{FONT}" font-size="12.5" fill="{t["teal"]["fg"]}">3. Connection 连线（页面跳转与状态流转）</text>')
    L.append(f'<text x="1320" y="159" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="end">场景：SaaS 账单自动扣款设置流</text>')

    def place_card(x, y, w, h, title, items, acc_key="indigo"):
        acc = t[acc_key]
        L.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{t["surface"]}" stroke="{t["border_strong"]}" stroke-width="1.6"/>')
        L.append(f'<text x="{x+20}" y="{y+34}" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{t["ink"]}">{esc(title)}</text>')
        L.append(f'<line x1="{x+20}" y1="{y+44}" x2="{x+w-20}" y2="{y+44}" stroke="{acc["fg"]}" stroke-width="2.2"/>')
        for idx, (kind, label) in enumerate(items):
            iy = y + 72 + idx * 34
            is_btn = kind == "btn"
            is_err = kind == "err"
            if is_btn:
                L.append(f'<rect x="{x+20}" y="{iy-17}" width="{w-40}" height="26" rx="5" fill="{acc["bg"]}" stroke="{acc["border"]}" stroke-width="1"/>')
                L.append(f'<text x="{x+30}" y="{iy+1}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{acc["fg"]}">[按钮] {esc(label)}</text>')
            elif is_err:
                L.append(f'<rect x="{x+20}" y="{iy-17}" width="{w-40}" height="26" rx="5" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["border"]}" stroke-width="1"/>')
                L.append(f'<text x="{x+30}" y="{iy+1}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{t["coral"]["fg"]}">! {esc(label)}</text>')
            else:
                L.append(f'<text x="{x+24}" y="{iy}" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}">•  {esc(label)}</text>')

    place_card(52, 224, 240, 260, "Billing Overview", [
        ("txt", "当前余额 / 待付账单"),
        ("txt", "已绑定支付方式列表"),
        ("btn", "添加支付方式"),
        ("btn", "配置自动扣款"),
        ("txt", "历史收据下载入口"),
    ], "indigo")

    place_card(368, 224, 250, 286, "Add Payment Method", [
        ("txt", "卡号 / 有效期 / CVC"),
        ("txt", "账单抬头与税号"),
        ("txt", "设为默认支付勾选框"),
        ("btn", "提交并触发验证"),
        ("err", "卡bin不支持 / 格式错误"),
        ("btn", "取消返回总览"),
    ], "indigo")

    place_card(696, 224, 250, 260, "3DS Verification", [
        ("txt", "银行风控验证弹窗"),
        ("txt", "倒计时与重试提示"),
        ("btn", "验证通过回调"),
        ("err", "验证超时 / 拒绝"),
        ("btn", "换一张卡重试"),
    ], "amber")

    place_card(1024, 224, 324, 286, "Autopay Rules", [
        ("txt", "扣款触发：出账日 / 到期前3天"),
        ("txt", "单笔上限保护阈值 ($)"),
        ("txt", "失败重试策略：T+1 / T+3"),
        ("txt", "通知渠道：Email / Webhook"),
        ("btn", "保存并立即启用"),
        ("btn", "仅保存草稿"),
    ], "teal")

    place_card(520, 560, 380, 174, "Receipt & Audit Log（完成态）", [
        ("txt", "操作人 · 时间戳 · 规则快照"),
        ("txt", "自动扣款首期预计扣费日期"),
        ("btn", "导出 PDF 凭证"),
    ], "teal")

    # Orthogonal connection arrows
    L.append(arrow_h(292, 368, 338, t["indigo"]["fg"], sw=2))
    L.append(f'<text x="330" y="328" font-family="{FONT}" font-size="10.5" fill="{t["ink_muted"]}" text-anchor="middle">新增</text>')
    L.append(arrow_h(618, 696, 338, t["amber"]["fg"], sw=2))
    L.append(f'<text x="657" y="328" font-family="{FONT}" font-size="10.5" fill="{t["ink_muted"]}" text-anchor="middle">预授权</text>')
    L.append(arrow_h(946, 1024, 338, t["teal"]["fg"], sw=2))
    L.append(f'<text x="985" y="328" font-family="{FONT}" font-size="10.5" fill="{t["ink_muted"]}" text-anchor="middle">绑定成功</text>')

    # Return/retry dashed arrow 3DS -> Add Payment
    L.append(f'<polyline points="821,484 821,528 493,528 493,510" fill="none" stroke="{t["coral"]["fg"]}" stroke-width="1.6" stroke-dasharray="5,3"/>')
    L.append(arrow_v(493, 520, 510, t["coral"]["fg"], sw=1.6, size=6))
    L.append(f'<text x="657" y="522" font-family="{FONT}" font-size="10.5" fill="{t["coral"]["fg"]}" text-anchor="middle">失败换卡重试</text>')

    # Autopay Rules -> Receipt & Audit
    L.append(f'<polyline points="1186,510 1186,646 900,646" fill="none" stroke="{t["teal"]["fg"]}" stroke-width="1.8"/>')
    L.append(arrow_h(912, 900, 646, t["teal"]["fg"], sw=1.8, size=6))
    L.append(f'<text x="1045" y="636" font-family="{FONT}" font-size="11" fill="{t["teal"]["fg"]}" text-anchor="middle">启用成功 · 写入审计日志</text>')

    # Footer note
    L.append(f'<rect x="52" y="754" width="1296" height="36" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="777" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">价值：在画高保真 UI 之前，先用面包板把所有“入口 → 异常分支 → 审计闭环”暴露清楚，评审效率提升 3×。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_94_uber_doma() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "Uber DOMA · 领域分层微服务架构（Domain-Oriented Microservices）",
        "将数千微服务收敛为 5 层单向依赖 + 领域网关（Gateway）+ 扩展点（Extension），治理复杂度爆炸",
        "湾区大规模微服务范式",
    )

    layers = [
        (134, 84, "L5 · Edge Layer", "边缘接入层", t["slate_a"], [
            ("API Gateway", "TLS / WAF / 路由"),
            ("Rate Limiter", "按租户与区域限流"),
            ("Edge AuthN", "JWT / mTLS 终结"),
        ]),
        (238, 100, "L4 · Presentation Layer", "端侧聚合层", t["indigo"], [
            ("Rider BFF", "乘客端视图聚合"),
            ("Driver BFF", "司机端状态聚合"),
            ("Merchant Portal BFF", "商家后台聚合"),
        ]),
        (358, 118, "L3 · Product Domains", "产品编排域", t["plum"], [
            ("Trip Orchestrator", "Gateway + Extension"),
            ("Eats Checkout", "Gateway + Extension"),
            ("Ads Campaign", "Gateway + Extension"),
            ("Membership", "Gateway + Extension"),
        ]),
        (496, 130, "L2 · Business Core Domains", "核心业务域", t["teal"], [
            ("Identity & Trust", "账号 / 实名 / 风控"),
            ("Marketplace Pricing", "供需定价 / 计费"),
            ("Payments & Ledger", "支付 / 清结算"),
            ("Maps & Routing", "地理围栏 / ETA"),
        ]),
        (646, 94, "L1 · Infrastructure Layer", "基础设施层", t["amber"], [
            ("Service Mesh & RPC", "gRPC / xDS / Envoy"),
            ("Storage & Cache", "Docstore / Redis / Kafka"),
            ("Observability & CI/CD", "OTel / 金丝雀发布"),
        ]),
    ]

    for y, h, code, name, acc, items in layers:
        # Left layer label block
        L.append(f'<rect x="52" y="{y}" width="218" height="{h}" rx="10" fill="{acc["bg"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="52" y="{y}" width="6" height="{h}" rx="3" fill="{acc["fg"]}"/>')
        L.append(f'<text x="72" y="{y+h/2-6}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{acc["fg"]}">{esc(code)}</text>')
        L.append(f'<text x="72" y="{y+h/2+15}" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}">{esc(name)}</text>')

        # Right domain/service strip
        strip_x, strip_w = 286, 1062
        L.append(f'<rect x="{strip_x}" y="{y}" width="{strip_w}" height="{h}" rx="10" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.2"/>')
        n = len(items)
        gap = 16
        cw = (strip_w - 32 - gap * (n - 1)) / n
        for i, (it, isub) in enumerate(items):
            cx = strip_x + 16 + i * (cw + gap)
            cy = y + 14
            ch = h - 28
            L.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="8" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.4"/>')
            # Add tiny Gateway cap badge for L2 & L3 domains
            if code.startswith(("L2", "L3")):
                L.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="20" rx="8" fill="{acc["fg"]}"/>')
                L.append(f'<rect x="{cx}" y="{cy+10}" width="{cw}" height="10" fill="{acc["fg"]}"/>')
                L.append(f'<text x="{cx+cw/2}" y="{cy+14}" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">DOMAIN GATEWAY</text>')
                L.append(f'<text x="{cx+cw/2}" y="{cy+ch/2+8}" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(it)}</text>')
                L.append(f'<text x="{cx+cw/2}" y="{cy+ch/2+27}" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="middle">{esc(isub)}</text>')
            else:
                L.append(f'<text x="{cx+cw/2}" y="{cy+ch/2-2}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(it)}</text>')
                L.append(f'<text x="{cx+cw/2}" y="{cy+ch/2+18}" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="middle">{esc(isub)}</text>')

        # Downward dependency arrows between layers
        if y < 600:
            next_y = y + h + 20
            for ax in (460, 817, 1170):
                L.append(arrow_v(ax, y + h, next_y, t["ink_muted"], sw=1.5, size=6))

    # Bottom governance invariant
    L.append(f'<rect x="52" y="758" width="1296" height="36" rx="8" fill="{t["navy"]}"/>')
    L.append(f'<text x="700" y="781" font-family="{FONT}" font-size="12.5" font-weight="600" fill="#F8FAFC" text-anchor="middle">DOMA 铁律：依赖严格自上而下，禁止跨层反向调用；外部域只能通过 Domain Gateway 通信，定制逻辑一律挂载在 Extension 扩展点。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_95_growth_loops() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "Reforge · 复利增长闭环 vs 传统线性漏斗对照图",
        "用“上一轮产出驱动下一轮输入”的 Growth Loops 替代一次性消耗的 Funnel，打破获客/留存部门墙",
        "湾区业务与增长范式",
    )

    # Left Panel: Linear Funnel (warning)
    L.append(f'<rect x="52" y="132" width="388" height="584" rx="12" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["border"]}" stroke-width="1.5"/>')
    L.append(f'<text x="246" y="168" font-family="{FONT}" font-size="16" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">传统线性漏斗（Funnel）</text>')
    L.append(f'<text x="246" y="191" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">依赖持续砸钱买量 · 部门各自为战</text>')

    funnels = [
        ("1. Acquisition（获客投放）", "Paid Ads / 渠道采买", 320),
        ("2. Activation（激活转化）", "注册 / 首次体验", 268),
        ("3. Revenue（付费变现）", "单次转化结束 · 无回流", 216),
    ]
    for i, (ft, fs, fw) in enumerate(funnels):
        fy = 236 + i * 116
        fx = 246 - fw / 2
        L.append(f'<rect x="{fx}" y="{fy}" width="{fw}" height="76" rx="10" fill="{t["surface"]}" stroke="{t["coral"]["fg"]}" stroke-width="1.5"/>')
        L.append(f'<text x="246" y="{fy+32}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(ft)}</text>')
        L.append(f'<text x="246" y="{fy+55}" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">{esc(fs)}</text>')
        if i < 2:
            L.append(arrow_v(246, fy + 76, fy + 116, t["coral"]["fg"], sw=2))

    # Bottom dead-end box
    L.append(f'<rect x="84" y="592" width="324" height="96" rx="10" fill="#FFFFFF" stroke="{t["coral"]["fg"]}" stroke-width="1.2" stroke-dasharray="5,3"/>')
    L.append(f'<text x="246" y="622" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">结构性缺陷</text>')
    L.append(f'<text x="246" y="647" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">• 顶部停止投放 → 增长立刻归零</text>')
    L.append(f'<text x="246" y="669" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">• 缺乏跨阶段复利与护城河累积</text>')

    # Right Panel: Two Interlocking Growth Loops
    L.append(f'<rect x="468" y="132" width="880" height="584" rx="12" fill="{t["canvas"]}" stroke="{t["border_strong"]}" stroke-width="1.5"/>')
    L.append(f'<text x="908" y="168" font-family="{FONT}" font-size="16" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">复利增长闭环（Compounding Growth Loops）</text>')
    L.append(f'<text x="908" y="191" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">一个用户的产出（内容 / 协作文档）直接成为下一批新用户的入口</text>')

    def draw_loop(cx, cy, title, acc, nodes):
        # outer dashed loop guide
        L.append(f'<circle cx="{cx}" cy="{cy}" r="148" fill="{acc["bg"]}" stroke="{acc["border"]}" stroke-width="2" stroke-dasharray="7,4"/>')
        L.append(f'<circle cx="{cx}" cy="{cy}" r="60" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="2"/>')
        L.append(f'<text x="{cx}" y="{cy-5}" font-family="{FONT}" font-size="13" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(title[0])}</text>')
        L.append(f'<text x="{cx}" y="{cy+16}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(title[1])}</text>')
        # 4 nodes at N, E, S, W
        coords = [(cx, cy - 148), (cx + 150, cy), (cx, cy + 148), (cx - 150, cy)]
        for (nx, ny), (nt, ns) in zip(coords, nodes):
            L.append(f'<rect x="{nx-78}" y="{ny-34}" width="156" height="68" rx="10" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.6"/>')
            L.append(f'<text x="{nx}" y="{ny-4}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(nt)}</text>')
            L.append(f'<text x="{nx}" y="{ny+17}" font-family="{FONT}" font-size="10.5" fill="{t["ink_muted"]}" text-anchor="middle">{esc(ns)}</text>')

    draw_loop(692, 434, ("Loop A", "SEO / 内容闭环"), t["indigo"], [
        ("1. 新用户访问", "搜索进入落地页"),
        ("2. 产出公开内容", "评价 / 模板 / 攻略"),
        ("3. 搜索引擎索引", "长尾词权重提升"),
        ("4. 自然流量回流", "零 CAC 新增用户"),
    ])

    draw_loop(1124, 434, ("Loop B", "协作 / 邀请闭环"), t["teal"], [
        ("1. 核心用户使用", "创建项目与看板"),
        ("2. 分享协作链接", "跨部门/外部评审"),
        ("3. 新访客免登体验", "低摩擦价值感知"),
        ("4. 转化新工作区", "带来更多协作者"),
    ])

    # Cross-loop bridge arrow
    L.append(arrow_h(842, 974, 434, t["plum"]["fg"], sw=2.2))
    L.append(f'<rect x="858" y="400" width="100" height="24" rx="12" fill="{t["plum"]["bg"]}" stroke="{t["plum"]["border"]}" stroke-width="1"/>')
    L.append(f'<text x="908" y="416" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{t["plum"]["fg"]}" text-anchor="middle">双轮互相放大</text>')

    # Bottom lever strip
    L.append(f'<rect x="52" y="736" width="1296" height="50" rx="10" fill="{t["tint"]}" stroke="{t["border"]}" stroke-width="1.2"/>')
    L.append(f'<text x="700" y="766" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["ink"]}" text-anchor="middle">诊断公式：闭环加速度 = 推力（分享动机 / 内容质量） ÷ 阻力（登录墙 / 索引延迟 / 首屏慢）；优先消除阻力，而非盲目加大投放。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_96_market_landscape() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "行业生态全景图谱（Market Landscape · AI & Data Stack）",
        "FirstMark MAD 风格四层产业地图 · 按“底层算力 → 数据存储 → 大模型基建 → 垂直应用”MECE 归类",
        "市场全景图谱模板",
    )

    tiers = [
        ("L4 · 垂直 Agent 与企业应用", t["plum"], 130, 140, [
            ("编码与研发 Agent", ["AI IDE", "PR 自动审查", "测试生成", "SRE Copilot"]),
            ("办公与知识协作", ["企业搜索 RAG", "文档 Copilot", "会议纪要", "法务合规"]),
            ("业务增长与分析", ["BI 对话分析", "客服 Agent", "CRM 自动化", "营销创意"]),
            ("行业垂直应用", ["医疗影像", "金融投研", "跨境客服", "供应链预测"]),
        ]),
        ("L3 · 大模型、评测与 LLMOps", t["indigo"], 292, 144, [
            ("基础与多模态模型", ["闭源旗舰 API", "开源 MoE 模型", "语音/TTS", "视觉/视频模型"]),
            ("Agent 编排框架", ["Workflow DAG", "Tool Calling", "MCP 协议", "Memory 层"]),
            ("推理加速引擎", ["PD 分离", "PagedAttention", "量化/投机解码", "Serverless 推理"]),
            ("评测与安全护栏", ["LLM-as-Judge", "红队攻防", "DLP / PII 脱敏", "Trace 观测"]),
        ]),
        ("L2 · 数据存储、流计算与湖仓", t["teal"], 458, 134, [
            ("分析型湖仓", ["Iceberg / Delta", "Lakehouse", "OLAP 引擎", "语义指标层"]),
            ("向量与混合检索", ["Vector DB", "BM25 + Dense", "GraphRAG", "Reranker"]),
            ("实时流与 ETL", ["CDC 连接器", "Flink 流处理", "dbt 建模", "数据血缘"]),
        ]),
        ("L1 · 算力、网络与云底座", t["amber"], 614, 128, [
            ("AI 算力集群", ["GPU Cloud", "InfiniBand", "RDMA 网络", "异构 NPU"]),
            ("容器与调度", ["Kubernetes", "Ray 分布式", "GPU 虚拟化", "弹性扩缩容"]),
            ("安全与成本治理", ["FinOps 账单", "多租户隔离", "KMS 密钥", "合规审计"]),
        ]),
    ]

    for title, acc, y, h, groups in tiers:
        # Left tier label
        L.append(f'<rect x="52" y="{y}" width="184" height="{h}" rx="10" fill="{acc["fg"]}"/>')
        L.append(f'<text x="144" y="{y+h/2-6}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(title.split(" · ")[0])}</text>')
        L.append(f'<text x="144" y="{y+h/2+16}" font-family="{FONT}" font-size="12" fill="#F8FAFC" text-anchor="middle">{esc(title.split(" · ")[1])}</text>')

        # Right category grid
        gx, gw = 252, 1096
        L.append(f'<rect x="{gx}" y="{y}" width="{gw}" height="{h}" rx="10" fill="{acc["bg"]}" stroke="{acc["border"]}" stroke-width="1.3"/>')
        n = len(groups)
        gap = 14
        cw = (gw - 28 - gap * (n - 1)) / n
        for gi, (gname, pills) in enumerate(groups):
            cx = gx + 14 + gi * (cw + gap)
            cy = y + 12
            ch = h - 24
            L.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="8" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.2"/>')
            L.append(f'<text x="{cx+12}" y="{cy+22}" font-family="{FONT}" font-size="12" font-weight="700" fill="{acc["fg"]}">{esc(gname)}</text>')
            # 2x2 pills inside each category box
            pw = (cw - 32) / 2
            for pi, plbl in enumerate(pills):
                pc, pr = pi % 2, pi // 2
                px = cx + 12 + pc * (pw + 8)
                py = cy + 34 + pr * 32
                L.append(f'<rect x="{px}" y="{py}" width="{pw}" height="24" rx="5" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1"/>')
                L.append(f'<text x="{px+pw/2}" y="{py+16}" font-family="{FONT}" font-size="10.5" fill="{t["ink"]}" text-anchor="middle">{esc(plbl)}</text>')

    L.append(f'<rect x="52" y="758" width="1296" height="34" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="780" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">使用方式：汇报时用此图快速回答“我们在产业哪一层、上下游是谁、哪里是空白切入点与并购/自研边界”。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_97_lean_canvas() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "Lean Canvas 精益画布（0→1 AI 代码审查 SaaS · PMF 阶段）",
        "Ash Maurya 精益画布 · 对比 BMC 商业模式画布（#64），高亮替换的 4 个核心模块",
        "高亮 4 项 vs BMC 替换",
    )

    x0, y0, tw, th = 52, 134, 1296, 594
    col_w = tw / 5.0
    top_h = 398
    bot_h = th - top_h - 16

    def box(x, y, w, h, title, items, swapped=False, acc_key="slate_a"):
        acc = t["coral"] if swapped else t[acc_key]
        bg = t["coral"]["bg"] if swapped else t["surface"]
        L.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{bg}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="{x}" y="{y}" width="5" height="{h}" rx="2.5" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{x+16}" y="{y+26}" font-family="{FONT}" font-size="13" font-weight="700" fill="{acc["fg"]}">{esc(title)}</text>')
        if swapped:
            L.append(f'<rect x="{x+w-88}" y="{y+11}" width="76" height="20" rx="10" fill="{t["coral"]["fg"]}"/>')
            L.append(f'<text x="{x+w-50}" y="{y+25}" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">vs BMC 替换</text>')
        for i, line in enumerate(items):
            L.append(f'<text x="{x+16}" y="{y+56+i*25}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">•  {esc(line)}</text>')

    gap = 12
    cw = (tw - 4 * gap) / 5.0
    hh = (top_h - gap) / 2.0

    # Col 1: Problem (SWAPPED)
    box(x0, y0, cw, top_h, "1. 问题 Problem", [
        "资深工程师 30% 时间陷在 CR",
        "人工 Review 漏检并发与安全洞",
        "传统静态规则误报率 > 45%",
        "现有替代：人工结对 / SonarQube",
    ], swapped=True)
    # Col 2: Solution (SWAPPED) + Key Metrics (SWAPPED)
    box(x0 + (cw + gap), y0, cw, hh, "2. 解决方案 Solution", [
        "PR 上下文级语义审查 Agent",
        "结合历史故障库生成修复 Patch",
        "仅高置信度问题才评论拦截",
    ], swapped=True)
    box(x0 + (cw + gap), y0 + hh + gap, cw, hh, "3. 关键指标 Key Metrics", [
        "误报率 / 采纳率（目标 > 65%）",
        "PR 平均合并时长缩短比例",
        "漏测回归率 & 30日留存率",
    ], swapped=True)
    # Col 3: UVP
    box(x0 + 2 * (cw + gap), y0, cw, top_h, "4. 独特价值主张 UVP", [
        "“像 Staff Engineer 一样审查",
        "  每一个 Pull Request”",
        "开箱即用 · 5 分钟接 GitHub",
        "高信噪比：误报低于 10%",
    ], swapped=False, acc_key="indigo")
    # Col 4: Unfair Advantage (SWAPPED) + Channels
    box(x0 + 3 * (cw + gap), y0, cw, hh, "5. 门槛优势 Unfair Adv.", [
        "专有“误报→采纳”反馈飞轮",
        "企业代码库图谱与故障记忆",
        "私有化零数据出境合规认证",
    ], swapped=True)
    box(x0 + 3 * (cw + gap), y0 + hh + gap, cw, hh, "6. 渠道 Channels", [
        "GitHub Marketplace 自然获客",
        "工程博客基准评测对比报告",
        "开发者社区开源 CLI 入口",
    ], swapped=False, acc_key="teal")
    # Col 5: Customer Segments
    box(x0 + 4 * (cw + gap), y0, cw, top_h, "7. 客户细分 Segments", [
        "50–500 人研发团队 CTO/VP",
        "高频发布金融/SaaS 工程组织",
        "早期采用者：开源核心维护者",
    ], swapped=False, acc_key="indigo")

    # Bottom row: Cost Structure & Revenue Streams
    bw = (tw - gap) / 2.0
    by = y0 + top_h + 16
    box(x0, by, bw, bot_h, "8. 成本结构 Cost Structure", [
        "LLM 推理 Token 成本（通过前缀缓存与小模型路由压降）",
        "云端沙箱计算 / SOC2 合规审计 / 开发者生态推广",
    ], swapped=False, acc_key="amber")
    box(x0 + bw + gap, by, bw, bot_h, "9. 收入来源 Revenue Streams", [
        "按活跃席位 SaaS：$29 / 人 / 月（Team） · $59 / 人 / 月（Enterprise）",
        "私有化部署年费订阅 + 专属微调模型增值包",
    ], swapped=False, acc_key="teal")

    L.append(f'<rect x="52" y="752" width="1296" height="38" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="776" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">使用时机：0→1 验证 PMF 用精益画布（聚焦问题与风险假设）；规模化扩张阶段切换回 BMC 商业模式画布（#64）。</text>')
    L.append("</svg>")
    return "\n".join(L)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("92-ref-situational-leadership-xy.svg", gen_92_situational_leadership()),
        ("93-ref-shapeup-breadboarding.svg", gen_93_breadboarding()),
        ("94-ref-uber-doma-microservices.svg", gen_94_uber_doma()),
        ("95-ref-reforge-growth-loops.svg", gen_95_growth_loops()),
        ("96-ref-market-landscape-map.svg", gen_96_market_landscape()),
        ("97-ref-lean-canvas-pmf.svg", gen_97_lean_canvas()),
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
