#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Chapter 20 (#192-#205, 14 Adversarial / Multi-Lens Boards).
Design System v2 using centralized TOKENS from design_tokens.py.
Strict Feishu native-editable SVG: zero forbidden tags, zero opacity, zero ns0:,
<polygon> arrowheads, every text node XML-escaped via esc().
"""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from design_tokens import TOKENS as T

OUT_DIR = ROOT / "sources"
FONT = "PingFang SC, -apple-system, BlinkMacSystemFont, Helvetica Neue, sans-serif"

IND, IND_BG = T["indigo"]["fg"], T["indigo"]["bg"]
TEL, TEL_BG = T["teal"]["fg"], T["teal"]["bg"]
COR, COR_BG = T["coral"]["fg"], T["coral"]["bg"]
AMB, AMB_BG = T["amber"]["fg"], T["amber"]["bg"]
PLM, PLM_BG = T["plum"]["fg"], T["plum"]["bg"]
SLT, SLT_BG = T["slate_a"]["fg"], T["slate_a"]["bg"]


def esc(s) -> str:
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def header(W, H, title, subtitle, badge):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="16" fill="{T["canvas"]}"/>',
        f'<rect x="16" y="16" width="{W-32}" height="{H-32}" rx="14" fill="{T["surface"]}" stroke="{T["border"]}" stroke-width="1.5"/>',
        f'<rect x="16" y="16" width="{W-32}" height="90" rx="14" fill="{T["slate"]}"/>',
        f'<rect x="16" y="70" width="{W-32}" height="36" fill="{T["slate"]}"/>',
        f'<text x="48" y="56" font-family="{FONT}" font-size="24" font-weight="700" fill="#FFFFFF">{esc(title)}</text>',
        f'<text x="48" y="83" font-family="{FONT}" font-size="13" fill="#CBD5E1">{esc(subtitle)}</text>',
        f'<rect x="{W-256}" y="42" width="208" height="34" rx="17" fill="#1E293B" stroke="#475569" stroke-width="1.2"/>',
        f'<text x="{W-152}" y="64" font-family="{FONT}" font-size="11.5" font-weight="600" fill="#93C5FD" text-anchor="middle">{esc(badge)}</text>',
    ]


def arrow_h(x1, x2, y, color=SLT, sw=1.8, size=6.5, dashed=False):
    dash = ' stroke-dasharray="5,4"' if dashed else ""
    if x2 > x1:
        poly = f"{x2},{y} {x2-size},{y-size*0.65} {x2-size},{y+size*0.65}"
        return f'<line x1="{x1}" y1="{y}" x2="{x2-size+1}" y2="{y}" stroke="{color}" stroke-width="{sw}"{dash}/><polygon points="{poly}" fill="{color}"/>'
    poly = f"{x2},{y} {x2+size},{y-size*0.65} {x2+size},{y+size*0.65}"
    return f'<line x1="{x1}" y1="{y}" x2="{x2+size-1}" y2="{y}" stroke="{color}" stroke-width="{sw}"{dash}/><polygon points="{poly}" fill="{color}"/>'


def arrow_v(x, y1, y2, color=SLT, sw=1.8, size=6.5, dashed=False):
    dash = ' stroke-dasharray="5,4"' if dashed else ""
    if y2 > y1:
        poly = f"{x},{y2} {x-size*0.65},{y2-size} {x+size*0.65},{y2-size}"
        return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-size+1}" stroke="{color}" stroke-width="{sw}"{dash}/><polygon points="{poly}" fill="{color}"/>'
    poly = f"{x},{y2} {x-size*0.65},{y2+size} {x+size*0.65},{y2+size}"
    return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2+size-1}" stroke="{color}" stroke-width="{sw}"{dash}/><polygon points="{poly}" fill="{color}"/>'


def card(x, y, w, h, title, s1="", s2="", accent=IND, fill=None, border=None):
    fill = fill or T["surface"]
    border = border or T["border"]
    out = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{border}" stroke-width="1.3"/>',
        f'<rect x="{x}" y="{y}" width="5" height="{h}" rx="2.5" fill="{accent}"/>',
        f'<text x="{x+14}" y="{y+24}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{T["ink"]}">{esc(title)}</text>',
    ]
    if s1:
        out.append(f'<text x="{x+14}" y="{y+44}" font-family="{FONT}" font-size="10.8" font-weight="600" fill="{T["ink_secondary"]}">{esc(s1)}</text>')
    if s2:
        out.append(f'<text x="{x+14}" y="{y+62}" font-family="{FONT}" font-size="10" fill="{T["ink_muted"]}">{esc(s2)}</text>')
    return "\n".join(out)


def kpi(x, y, w, h, label, value, accent=IND):
    return "\n".join([
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#F8FAFC" stroke="{T["border_strong"]}" stroke-width="1.2"/>',
        f'<rect x="{x}" y="{y}" width="4" height="{h}" rx="2" fill="{accent}"/>',
        f'<text x="{x+14}" y="{y+24}" font-family="{FONT}" font-size="11" font-weight="600" fill="{T["ink_muted"]}">{esc(label)}</text>',
        f'<text x="{x+14}" y="{y+52}" font-family="{FONT}" font-size="17.5" font-weight="800" fill="{T["ink"]}">{esc(value)}</text>',
    ])


# 192 · Pace Layering & Shear Lines
def gen_192() -> str:
    W, H = 1520, 796
    L = header(W, H, "Pace Layering 变化速率分层图与剪切撕裂线（Shear Lines）",
               "结构换镜：打破按部门分层，暴露变化快慢差 10 倍却硬耦在一起的系统撕裂点", "STRUCTURE · #192")
    layers = [
        ("L1 · 实时实验层（天级变更）", "活动页 · 提示词 · AB 实验 · 营销策略", "高频试错 / 可随时回滚", COR, COR_BG),
        ("L2 · 业务应用层（周/月级）", "订单流程 · 商家后台 · 运营规则引擎", "快速响应业务变化", AMB, AMB_BG),
        ("L3 · 领域服务层（季级演进）", "账户中心 · 支付账本 · 履约状态机", "强契约 API / 版本兼容", IND, IND_BG),
        ("L4 · 数据与基础设施（年级）", "核心 Schema · 多活容灾 · 身份 IAM", "变更极慎 / 高迁移成本", TEL, TEL_BG),
        ("L5 · 不变量与合规底座（3–10年）", "借贷必平 · 数据主权 · 零越权底线", "绝不动摇的架构公理", T["slate"], SLT_BG),
    ]
    for i, (lt, lm, ld, lc, lf) in enumerate(layers):
        ly = 136 + i * 108
        L.append(f'<rect x="48" y="{ly}" width="1140" height="84" rx="10" fill="{lf}" stroke="{lc}" stroke-width="1.6"/>')
        L.append(f'<rect x="48" y="{ly}" width="8" height="84" rx="4" fill="{lc}"/>')
        L.append(f'<text x="72" y="{ly+34}" font-family="{FONT}" font-size="14.5" font-weight="800" fill="{T["ink"]}">{esc(lt)}</text>')
        L.append(f'<text x="72" y="{ly+62}" font-family="{FONT}" font-size="12" fill="{T["ink_secondary"]}">{esc(lm)}</text>')
        L.append(f'<rect x="936" y="{ly+24}" width="228" height="36" rx="18" fill="{T["surface"]}" stroke="{lc}" stroke-width="1.2"/>')
        L.append(f'<text x="1050" y="{ly+47}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{lc}" text-anchor="middle">{esc(ld)}</text>')
        if i in (1, 3):
            sy = ly + 96
            L.append(f'<line x1="48" y1="{sy}" x2="1188" y2="{sy}" stroke="{COR}" stroke-width="2" stroke-dasharray="8,5"/>')
            L.append(f'<rect x="1208" y="{sy-22}" width="264" height="44" rx="8" fill="{COR_BG}" stroke="{COR}" stroke-width="1.4"/>')
            msg = "剪切带 1：必须用 BFF/配置解耦" if i == 1 else "剪切带 2：禁直接改核心表结构"
            L.append(f'<text x="1340" y="{sy+5}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{COR}" text-anchor="middle">{esc(msg)}</text>')
    L.append(kpi(48, 690, 340, 74, "最快 vs 最慢速率差", "> 100× (天 vs 十年)", COR))
    L.append(kpi(409, 690, 340, 74, "架构反模式", "慢层直接依赖快层", AMB))
    L.append(kpi(770, 690, 340, 74, "解耦手段", "适配器 / 事件契约 / Flag", IND))
    L.append(kpi(1132, 690, 340, 74, "设计收益", "创新不被稳态拖慢", TEL))
    L.append("</svg>")
    return "\n".join(L)


# 193 · 20% Core Invariants vs 80% Sheddable Periphery
def gen_193() -> str:
    W, H = 1520, 796
    L = header(W, H, "20% 核心不变式 × 80% 可剥离外围保命图",
               "结构换镜：如果预算砍半或大促过载，哪 20% 绝不能死、哪 80% 可以优雅降级甩掉", "STRUCTURE · #193")
    # Concentric survival rings (solid fills, zero opacity)
    L.append(f'<rect x="48" y="132" width="1424" height="538" rx="14" fill="{SLT_BG}" stroke="{SLT}" stroke-width="1.6" stroke-dasharray="8,4"/>')
    L.append(f'<text x="72" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{SLT}">外环 · 40% 可随时关停区（L3 Sheddable：预算砍半或 P0 故障优先切断）</text>')
    for i, t in enumerate(["个性化推荐排序", "营销弹窗/徽章", "离线报表大屏", "社交评论/点赞"]):
        L.append(card(72 + i * 348, 184, 326, 70, t, "降级策略：直接隐藏或返静态兜底", "", SLT))

    L.append(f'<rect x="110" y="282" width="1300" height="222" rx="14" fill="{AMB_BG}" stroke="{AMB}" stroke-width="1.6"/>')
    L.append(f'<text x="134" y="314" font-family="{FONT}" font-size="14" font-weight="700" fill="{AMB}">中环 · 40% 有损降级区（L2 Degradable：保留骨架，允许延迟/只读）</text>')
    for i, t in enumerate(["搜索召回 (切缓存)", "通知推送 (改异步)", "优惠券计算 (免券兜底)", "商家后台 (只读模式)"]):
        L.append(card(134 + i * 316, 336, 294, 78, t, "降级影响：体验降一档，主交易不断", "", AMB))

    L.append(f'<rect x="180" y="446" width="1160" height="196" rx="14" fill="{COR_BG}" stroke="{COR}" stroke-width="2.4"/>')
    L.append(f'<text x="206" y="480" font-family="{FONT}" font-size="15" font-weight="800" fill="{COR}">内核 · 20% 生命线不变式（L1 Must-Survive：任何情况下绝不妥协）</text>')
    for i, (t, s) in enumerate([("用户登录鉴权", "零误拒 / 零越权"), ("下单扣库存事务", "严禁超卖/丢单"), ("支付与账本平账", "资金绝对一致"), ("可观测紧急熔断", "全局一键止血")]):
        L.append(card(206 + i * 280, 504, 260, 108, t, s, "独立资源池隔离", COR))

    L.append(kpi(48, 690, 340, 74, "保命内核占比", "20% (占 80% 稳定性预算)", COR))
    L.append(kpi(409, 690, 340, 74, "一级降级释放算力", "+45% 峰值余量", AMB))
    L.append(kpi(770, 690, 340, 74, "演练要求", "每季 Chaos 断链演练", IND))
    L.append(kpi(1132, 690, 340, 74, "资源隔离底线", "内核独立集群/DB", TEL))
    L.append("</svg>")
    return "\n".join(L)


# 194 · Reverse Conway Org x Code Coupling Mismatch
def gen_194() -> str:
    W, H = 1520, 796
    L = header(W, H, "康威定律逆向映射：组织边界 × 系统耦合错配矩阵",
               "结构换镜：对比「人怎么分组」vs「代码怎么调用」，标红跨部门高频扯皮的错配点", "MGMT · #194")
    L.append(f'<rect x="48" y="132" width="664" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{COR}">A. 现状错配：按技术栈切团队 → 跨队联调爆炸</text>')
    orgs = [("前端组", 200, IND), ("后端组", 320, AMB), ("数据组", 440, PLM), ("运维组", 560, SLT)]
    for on, oy, oc in orgs:
        L.append(card(76, oy, 220, 74, on, "只背局部技术指标", "", oc))
    L.append(card(410, 220, 270, 110, "需求 X：改结账按钮", "需跨 4 个组排期", "等待耗时占比 72%!", COR, COR_BG, COR))
    for _, oy, _ in orgs:
        L.append(arrow_h(296, 410, oy + 37, COR, 1.8, 5.5, dashed=True))
    L.append(f'<rect x="76" y="610" width="604" height="44" rx="8" fill="{COR_BG}" stroke="{COR}" stroke-width="1"/>')
    L.append(f'<text x="378" y="637" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{COR}" text-anchor="middle">症状：1 个小需求开 5 个对齐会 · 上线互相甩锅</text>')

    L.append(arrow_h(712, 808, 400, TEL, 3.0, 8))
    L.append(f'<text x="760" y="384" font-family="{FONT}" font-size="11" font-weight="700" fill="{TEL}" text-anchor="middle">逆向康威</text>')

    L.append(f'<rect x="808" y="132" width="664" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="832" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{TEL}">B. 目标重构：按业务价值流重组端到端小队</text>')
    pods = [
        ("增长转化小队（Stream）", "FE+BE+Data 全闭环 · 对转化率负责", TEL),
        ("交易履约小队（Stream）", "独立数据库与发布管线 · 零跨队等待", IND),
        ("内部底座平台（Platform）", "提供 CI/CD & 可观测自助 API", PLM),
    ]
    for i, (pt, ps, pc) in enumerate(pods):
        L.append(card(836, 206 + i * 124, 608, 96, pt, ps, "团队边界 = 服务边界 = 代码仓边界", pc))
    L.append(f'<rect x="836" y="592" width="608" height="56" rx="8" fill="{TEL_BG}" stroke="{TEL}" stroke-width="1.2"/>')
    L.append(f'<text x="1140" y="625" font-family="{FONT}" font-size="12" font-weight="700" fill="{TEL}" text-anchor="middle">结果：交付前置时间从 3 周压至 2 天 · 跨队沟通量降 -68%</text>')

    L.append(kpi(48, 690, 340, 74, "判断标准", "跨团队 PR 占比 < 10%", TEL))
    L.append(kpi(409, 690, 340, 74, "典型错配信号", "改一行代码要找 3 个 TL", COR))
    L.append(kpi(770, 690, 340, 74, "平台化杠杆", "共用基建封装成 API", PLM))
    L.append(kpi(1132, 690, 340, 74, "重组节奏", "先画理想架构再调团队", IND))
    L.append("</svg>")
    return "\n".join(L)


# 195 · Strangler Fig 18-Month Dual-Track Migration
def gen_195() -> str:
    W, H = 1520, 796
    L = header(W, H, "绞杀者模式（Strangler Fig）18 个月新旧双轨切流迁移桥",
               "架构换镜：补齐静态 Before/After 盲区——旧系统如何逐季萎缩、双写校验与回切门", "ARCH FLOW · #195")
    L.append(f'<rect x="48" y="132" width="1424" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    phases = [
        ("M1–M3 · 拦截代理", 95, 5, "部署网关/路由门面", "新流量仅镜像旁路", SLT),
        ("M4–M6 · 影子双写", 80, 20, "双写校验差异 <0.01%", "旧库仍为主真源", AMB),
        ("M7–M12 · 灰度切读", 45, 55, "按租户/尾号切流", "保留一键回切开关", IND),
        ("M13–M15 · 主写切换", 15, 85, "新系统接管主写", "旧系统仅留冷备", PLM),
        ("M16–M18 · 安全退役", 0, 100, "下线旧表/旧服务", "归档审计快照", TEL),
    ]
    bw, gap, x0, top_y, bar_h = 230, 50, 86, 206, 300
    for i, (pn, old_p, new_p, s1, s2, col) in enumerate(phases):
        bx = x0 + i * (bw + gap)
        oh = int(bar_h * old_p / 100)
        nh = bar_h - oh
        if oh > 0:
            L.append(f'<rect x="{bx}" y="{top_y}" width="{bw}" height="{oh}" rx="6" fill="{COR_BG}" stroke="{COR}" stroke-width="1.4"/>')
            if oh >= 28:
                L.append(f'<text x="{bx+bw//2}" y="{top_y+oh//2+5}" font-family="{FONT}" font-size="12" font-weight="700" fill="{COR}" text-anchor="middle">Legacy {old_p}%</text>')
        if nh > 0:
            L.append(f'<rect x="{bx}" y="{top_y+oh}" width="{bw}" height="{nh}" rx="6" fill="{TEL}" stroke="#FFFFFF" stroke-width="1"/>')
            if nh >= 28:
                L.append(f'<text x="{bx+bw//2}" y="{top_y+oh+nh//2+5}" font-family="{FONT}" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">New {new_p}%</text>')
        L.append(f'<text x="{bx+bw//2}" y="{top_y-14}" font-family="{FONT}" font-size="12.5" font-weight="800" fill="{col}" text-anchor="middle">{esc(pn)}</text>')
        L.append(card(bx, 532, bw, 108, s1, s2, "Go/No-Go 门禁评审", col))
        if i < len(phases) - 1:
            L.append(arrow_h(bx + bw + 8, bx + bw + gap - 8, top_y + bar_h // 2, col, 2.0, 6))

    L.append(kpi(48, 690, 340, 74, "严禁反模式", "禁止停机大爆炸重写", COR))
    L.append(kpi(409, 690, 340, 74, "双写对账门禁", "连续 14 天零差异", AMB))
    L.append(kpi(770, 690, 340, 74, "回切 RTO 上限", "< 60 秒开关回退", IND))
    L.append(kpi(1132, 690, 340, 74, "退役验收", "旧资源账单清零", TEL))
    L.append("</svg>")
    return "\n".join(L)


# 196 · Red-Team Attack Tree (AND / OR Gates)
def gen_196() -> str:
    W, H = 1520, 796
    L = header(W, H, "红队攻击树（Attack Tree · AND/OR 门控与最短打穿路径）",
               "架构换镜：从对手/黑客视角倒推「花最少成本击穿核心资产」的路径并定点设防", "SECURITY · #196")
    # Root Goal
    L.append(f'<rect x="460" y="132" width="600" height="64" rx="12" fill="#D93829"/>')
    L.append(f'<text x="716" y="162" font-family="{FONT}" font-size="15.5" font-weight="800" fill="#FFFFFF" text-anchor="middle">攻击目标：窃取生产全量用户 PII 与资金权限</text>')
    L.append(f'<text x="716" y="183" font-family="{FONT}" font-size="11" fill="#FECDD3" text-anchor="middle">任一子路径打穿即沦陷（优先封死低成本 · 高概率叶节点）</text>')
    L.append(f'<rect x="944" y="149" width="96" height="30" rx="15" fill="#7F1D1D" stroke="#FCA5A5" stroke-width="1.2"/>')
    L.append(f'<text x="992" y="168" font-family="{FONT}" font-size="11" font-weight="800" fill="#FFFFFF" text-anchor="middle">OR 门控</text>')

    # Connected Orthogonal Bus: Root (760,196) -> y=222 -> horizontal bus 272..1248
    L.append(f'<line x1="760" y1="196" x2="760" y2="222" stroke="{COR}" stroke-width="2.6"/>')
    L.append(f'<line x1="272" y1="222" x2="1248" y2="222" stroke="#94A3B8" stroke-width="2"/>')
    L.append(f'<line x1="272" y1="222" x2="760" y2="222" stroke="{COR}" stroke-width="2.6"/>')
    L.append(arrow_v(272, 222, 266, COR, 2.6, 6.5))
    L.append(arrow_v(760, 222, 266, "#94A3B8", 2.0, 6))
    L.append(arrow_v(1248, 222, 266, "#94A3B8", 2.0, 6))
    # Explicit OR gate badge on root junction
    L.append(f'<rect x="734" y="210" width="52" height="24" rx="12" fill="{COR}" stroke="#FFFFFF" stroke-width="1.5"/>')
    L.append(f'<text x="760" y="226" font-family="{FONT}" font-size="10.5" font-weight="800" fill="#FFFFFF" text-anchor="middle">OR</text>')

    # Level 1 branch cards (structured with top-right pill, zero dead white space)
    b1 = [
        (72, "路径 A · 凭证窃取", "直接绕过应用层边界，直达核心库", "$2K · 高危 ★", "OR", COR, COR_BG, "2.2", COR, True),
        (560, "路径 B · 应用漏洞提权", "需串联两处应用漏洞方可完成提权", "$15K · 中", "AND", SLT, T["surface"], "1.4", T["border_strong"], False),
        (1048, "路径 C · 供应链投毒", "周期长且需同时突破依赖与发布链", "$50K · 低", "AND", SLT, T["surface"], "1.4", T["border_strong"], False),
    ]
    for bx, bt, bs, pill, gate, bc, bf, sw, bd, hot in b1:
        L.append(f'<rect x="{bx}" y="266" width="400" height="96" rx="10" fill="{bf}" stroke="{bd}" stroke-width="{sw}"/>')
        L.append(f'<rect x="{bx}" y="266" width="5" height="96" rx="2.5" fill="{COR if hot else AMB if gate=="AND" and bx==560 else IND}"/>')
        L.append(f'<text x="{bx+18}" y="298" font-family="{FONT}" font-size="14" font-weight="800" fill="{T["ink"]}">{esc(bt)}</text>')
        L.append(f'<text x="{bx+18}" y="324" font-family="{FONT}" font-size="11.2" fill="{T["ink_secondary"]}">{esc(bs)}</text>')
        L.append(f'<text x="{bx+18}" y="346" font-family="{FONT}" font-size="10.2" font-weight="700" fill="{COR if hot else T["ink_muted"]}">子门控：{gate}（{"任一打穿" if gate=="OR" else "需同时满足"}）</text>')
        L.append(f'<rect x="{bx+276}" y="280" width="108" height="26" rx="13" fill="{COR if hot else "#F1F5F9"}" stroke="{COR if hot else T["border_strong"]}" stroke-width="1"/>')
        L.append(f'<text x="{bx+330}" y="297" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{"#FFFFFF" if hot else T["ink_secondary"]}" text-anchor="middle">{esc(pill)}</text>')

    # Level 1 -> Level 2 Connected Orthogonal Sub-Buses with explicit gate badges
    sub_buses = [
        (272, 168, 376, "OR", COR, False, True),   # A -> A1, A2 (highlight A2)
        (760, 656, 864, "AND", "#94A3B8", False, False),  # B -> B1, B2
        (1248, 1144, 1352, "AND", "#94A3B8", False, False),  # C -> C1, C2
    ]
    for px, lx1, lx2, gate, col, hi1, hi2 in sub_buses:
        L.append(f'<line x1="{px}" y1="362" x2="{px}" y2="390" stroke="{COR if (hi1 or hi2) else "#94A3B8"}" stroke-width="{"2.4" if (hi1 or hi2) else "1.8"}"/>')
        L.append(f'<line x1="{lx1}" y1="390" x2="{lx2}" y2="390" stroke="#94A3B8" stroke-width="1.8"/>')
        if hi2:
            L.append(f'<line x1="{px}" y1="390" x2="{lx2}" y2="390" stroke="{COR}" stroke-width="2.6"/>')
        L.append(arrow_v(lx1, 390, 424, COR if hi1 else "#94A3B8", 2.4 if hi1 else 1.8, 5.5))
        L.append(arrow_v(lx2, 390, 424, COR if hi2 else "#94A3B8", 2.6 if hi2 else 1.8, 6.0))
        L.append(f'<rect x="{px-24}" y="378" width="48" height="24" rx="12" fill="{COR if gate=="OR" else "#475569"}" stroke="#FFFFFF" stroke-width="1.5"/>')
        L.append(f'<text x="{px}" y="394" font-family="{FONT}" font-size="10.2" font-weight="800" fill="#FFFFFF" text-anchor="middle">{gate}</text>')

    # Level 2 Structured Leaf Cards with dedicated green Defense Shield chip
    leaves = [
        (72, "A1 钓鱼拿管理员", "高危凭证密钥", "Passkey + 硬件 MFA", "投入 $1K · 降险 70%", False),
        (280, "A2 公开仓库泄露", "硬编码 AK/SK 直连", "Secret 扫描 + STS", "投入 $2K · 降险 85%", True),
        (560, "B1 未授权越权", "核心 API (IDOR)", "RLS + 鉴权单测", "门禁拦截 100%", False),
        (768, "B2 SSRF 偷取", "云实例元数据接口", "IMDSv2 + Egress", "隔离元数据面", False),
        (1048, "C1 恶意依赖包", "NPM / PyPI 投毒", "锁版本 + SBOM 审计", "哈希校验阻断", False),
        (1256, "C2 CI/CD 滥用", "长效发布 Token 泄露", "OIDC 零长钥签发", "短时效 15m 失效", False),
    ]
    for lx, lt, ls, def_t, def_sub, hot in leaves:
        bd = COR if hot else T["border_strong"]
        sw = "2.2" if hot else "1.3"
        L.append(f'<rect x="{lx}" y="424" width="192" height="172" rx="10" fill="{COR_BG if hot else T["surface"]}" stroke="{bd}" stroke-width="{sw}"/>')
        L.append(f'<rect x="{lx}" y="424" width="4" height="172" rx="2" fill="{COR if hot else IND if lx>=1048 else AMB}"/>')
        if hot:
            L.append(f'<rect x="{lx+94}" y="412" width="90" height="22" rx="11" fill="{COR}"/>')
            L.append(f'<text x="{lx+139}" y="427" font-family="{FONT}" font-size="9.8" font-weight="800" fill="#FFFFFF" text-anchor="middle">★ 最短打穿</text>')
        L.append(f'<text x="{lx+14}" y="454" font-family="{FONT}" font-size="13" font-weight="800" fill="{T["ink"]}">{esc(lt)}</text>')
        L.append(f'<text x="{lx+14}" y="476" font-family="{FONT}" font-size="10.8" fill="{T["ink_secondary"]}">{esc(ls)}</text>')
        L.append(f'<rect x="{lx+12}" y="520" width="168" height="62" rx="7" fill="{TEL_BG}" stroke="{TEL}" stroke-width="1.1"/>')
        L.append(f'<text x="{lx+22}" y="540" font-family="{FONT}" font-size="9.8" font-weight="700" fill="{TEL}">🛡 防御截断</text>')
        L.append(f'<text x="{lx+22}" y="558" font-family="{FONT}" font-size="10.4" font-weight="700" fill="{T["ink"]}">{esc(def_t)}</text>')
        L.append(f'<text x="{lx+22}" y="574" font-family="{FONT}" font-size="9.5" fill="{T["ink_muted"]}">{esc(def_sub)}</text>')

    # Compact single-line dark takeaway bar
    L.append(f'<rect x="48" y="624" width="1424" height="46" rx="9" fill="{T["slate"]}"/>')
    L.append(f'<text x="760" y="652" font-family="{FONT}" font-size="13" font-weight="700" fill="#FDA4AF" text-anchor="middle">最短打穿路径：Root (OR) → 路径 A · 凭证窃取 (OR) → A2 公开仓库泄露 AK/SK  |  优先封死 OR 门上「低成本 · 高概率」叶节点</text>')

    L.append(kpi(48, 690, 340, 74, "红队第一优先级", "堵死 A1/A2 凭证面", COR))
    L.append(kpi(409, 690, 340, 74, "OR 门脆弱性", "短板决定整体安全", AMB))
    L.append(kpi(770, 690, 340, 74, "AND 门纵深", "迫使攻击者多点突破", TEL))
    L.append(kpi(1132, 690, 340, 74, "最小投入回报", "Passkey+STS 降险 85%", IND))
    L.append("</svg>")
    return "\n".join(L)


# 197 · Four-Flow Misalignment Diagnosis
def gen_197() -> str:
    W, H = 1520, 796
    L = header(W, H, "四流错位诊断图（信息流 × 资金流 × 货物流 × 审批流）",
               "视角换镜：4 条流对齐同一时间轴，红框标出「货发了钱没到 / 审批卡 7 天」的效率黑洞", "FLOW · #197")
    L.append(f'<rect x="48" y="132" width="1424" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    stages = ["T0 · 客户下单", "T1 · 内部风控审批", "T2 · 仓库发货", "T3 · 客户签收", "T4 · 对账回款"]
    for i, st in enumerate(stages):
        sx = 250 + i * 240
        L.append(f'<text x="{sx+90}" y="168" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{T["ink"]}" text-anchor="middle">{esc(st)}</text>')
        L.append(f'<line x1="{sx+90}" y1="184" x2="{sx+90}" y2="636" stroke="{T["border"]}" stroke-width="1" stroke-dasharray="4,4"/>')

    flows = [
        ("信息流 (Info)", 210, IND, [("秒级同步", 250), ("等待邮件", 490), ("ERP 推单", 730), ("物流回传", 970), ("手动导表!", 1210)]),
        ("资金流 (Cash)", 320, TEL, [("预授权", 250), ("冻结中", 490), ("未入账", 730), ("挂应收", 970), ("T+45 回款!", 1210)]),
        ("货物流 (Goods)", 430, AMB, [("锁库存", 250), ("干等放行", 490), ("出库发运", 730), ("已签收", 970), ("售后闭环", 1210)]),
        ("审批流 (Auth)", 540, COR, [("自动过审", 250), ("卡 7 天 ★", 490), ("补签流程", 730), ("归档", 970), ("财务复核", 1210)]),
    ]
    for fname, fy, fc, pts in flows:
        L.append(f'<rect x="68" y="{fy}" width="156" height="66" rx="8" fill="{fc}"/>')
        L.append(f'<text x="146" y="{fy+38}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(fname)}</text>')
        for i, (pl, px) in enumerate(pts):
            hot = "★" in pl or "!" in pl
            L.append(f'<rect x="{px+10}" y="{fy+10}" width="160" height="46" rx="7" fill="{COR_BG if hot else T["surface"]}" stroke="{COR if hot else fc}" stroke-width="{"2" if hot else "1.3"}"/>')
            L.append(f'<text x="{px+90}" y="{fy+38}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{COR if hot else T["ink"]}" text-anchor="middle">{esc(pl)}</text>')
            if i < len(pts) - 1:
                L.append(arrow_h(px + 170, px + 250, fy + 33, fc, 1.6, 5.5))

    L.append(kpi(48, 690, 340, 74, "错位黑洞 1", "审批卡 7 天 vs 业务等 1h", COR))
    L.append(kpi(409, 690, 340, 74, "错位黑洞 2", "货已签收 · 资金 T+45", AMB))
    L.append(kpi(770, 690, 340, 74, "错位黑洞 3", "T4 手动导出 Excel 对账", IND))
    L.append(kpi(1132, 690, 340, 74, "拉齐目标", "四流端到端 < 24 小时", TEL))
    L.append("</svg>")
    return "\n".join(L)


# 198 · Four Timescales Zoom Matrix (10ms / 1d / 1Q / 3Y)
def gen_198() -> str:
    W, H = 1520, 796
    L = header(W, H, "四时间尺度同题视图（10ms / 1 天 / 1 季 / 3 年）",
               "视角换镜：同一系统在 4 个时间量级下的主角、瓶颈与监控指标，专治研发与老板鸡同鸭讲", "PERSPECTIVE · #198")
    scales = [
        ("10ms · 毫秒级", "主角：CPU / 锁 / 网络包", "瓶颈：尾延迟 / GC 停顿", "指标：P99 / RT / QPS", "工具：Flame Graph / Trace", IND),
        ("1 天 · 天级", "主角：任务 / 账本 / 值班", "瓶颈：发布故障 / 报警风暴", "指标：可用性 / 错单率", "工具：Runbook / Postmortem", TEL),
        ("1 季 · 季度级", "主角：项目 / 人力 / OKR", "瓶颈：跨队依赖 / 范围蔓延", "指标：Lead Time / 留存", "工具：路线图 / 校准会", AMB),
        ("3 年 · 战略级", "主角：护城河 / 成本结构", "瓶颈：技术债 / 范式颠覆", "指标：毛利 / 市场份额", "工具：三地平线 / 演进图", PLM),
    ]
    for i, (st, s1, s2, s3, s4, sc) in enumerate(scales):
        sx = 48 + i * 362
        L.append(f'<rect x="{sx}" y="138" width="338" height="528" rx="12" fill="{T["surface"]}" stroke="{sc}" stroke-width="1.8"/>')
        L.append(f'<rect x="{sx}" y="138" width="338" height="54" rx="12" fill="{sc}"/>')
        L.append(f'<rect x="{sx}" y="176" width="338" height="16" fill="{sc}"/>')
        L.append(f'<text x="{sx+169}" y="172" font-family="{FONT}" font-size="16" font-weight="800" fill="#FFFFFF" text-anchor="middle">{esc(st)}</text>')
        for j, txt in enumerate([s1, s2, s3, s4]):
            cy = 224 + j * 102
            L.append(f'<rect x="{sx+20}" y="{cy}" width="298" height="78" rx="8" fill="{T["canvas"]}" stroke="{T["border"]}" stroke-width="1.2"/>')
            L.append(f'<rect x="{sx+20}" y="{cy}" width="5" height="78" rx="2.5" fill="{sc}"/>')
            L.append(f'<text x="{sx+36}" y="{cy+44}" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{T["ink"]}">{esc(txt)}</text>')
        if i < 3:
            L.append(arrow_h(sx + 338, sx + 362, 165, sc, 2.0, 6))

    L.append(kpi(48, 690, 700, 74, "沟通错位根因", "研发谈 10ms 锁表，老板问 3 年护城河", COR))
    L.append(kpi(772, 690, 700, 74, "破局用法", "开会先锁定「今天对齐哪个时间尺度」", TEL))
    L.append("</svg>")
    return "\n".join(L)


# 199 · Five-Role Stance x Fear x Value Matrix
def gen_199() -> str:
    W, H = 1520, 796
    L = header(W, H, "五角色立场 × 最大恐惧 × 核心诉求对照矩阵",
               "立场换镜：同一方案放进 5 个人眼里，提前预判评审反对票与说服话术", "STANCE · #199")
    L.append(f'<rect x="48" y="132" width="1424" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    hdrs = [("角色立场", 72, 190), ("他最想要什么 (Gain)", 276, 360), ("他最怕什么 (Fear)", 650, 360), ("对应说服证据 (Proof)", 1024, 424)]
    for hl, hx, hw in hdrs:
        L.append(f'<rect x="{hx}" y="152" width="{hw}" height="42" rx="7" fill="{T["slate"]}"/>')
        L.append(f'<text x="{hx+hw//2}" y="178" font-family="{FONT}" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(hl)}</text>')

    rows = [
        ("CEO / 老板", "增长提速 · 抢占窗口", "错过时机 · 组织失控", "对标竞品时间窗 + 里程碑 ROI", IND),
        ("CFO / 财务", "毛利健康 · 现金安全", "无底洞烧钱 · 无法回收", "回本周期 < 12m + 降本敏感度", AMB),
        ("一线研发", "少救火 · 代码清晰", "需求朝令夕改 · 背锅", "砍掉 30% 杂活 + 明确边界", TEL),
        ("安全合规官", "零泄密 · 审计过关", "监管罚款 · 越权事故", "SOC2/DPA + 灰度熔断预案", COR),
        ("最终客户", "马上见效 · 省心便宜", "迁移痛 · 被厂商锁死", "15 分钟 POC + 无痛导入导出", PLM),
    ]
    for i, (rn, rg, rf, rp, rc) in enumerate(rows):
        ry = 212 + i * 86
        L.append(f'<rect x="72" y="{ry}" width="190" height="72" rx="8" fill="{T["surface"]}" stroke="{rc}" stroke-width="1.6"/>')
        L.append(f'<text x="167" y="{ry+41}" font-family="{FONT}" font-size="13.5" font-weight="800" fill="{rc}" text-anchor="middle">{esc(rn)}</text>')
        L.append(card(276, ry, 360, 72, rg, "", "", TEL))
        L.append(card(650, ry, 360, 72, rf, "", "", COR, COR_BG, COR))
        L.append(card(1024, ry, 424, 72, rp, "", "", rc))

    L.append(kpi(48, 690, 700, 74, "评审失败头号原因", "拿研发的 Gain 去说服 CFO 的 Fear", COR))
    L.append(kpi(772, 690, 700, 74, "通关原则", "会前逐个击破「反对票最高」的角色", IND))
    L.append("</svg>")
    return "\n".join(L)


# 200 · Four-Power Organizational Misalignment
def gen_200() -> str:
    W, H = 1520, 796
    L = header(W, H, "组织四权错位图（背 KPI / 出钱 / 干活 / 否决权）",
               "立场换镜：比 RACI 更直白——直接标红「有权无责」与「有责无权」的组织扯皮区", "STANCE · #200")
    powers = [
        ("背 KPI（担结果）", "业务 VP", "结果指标：ARR +28%", IND),
        ("出钱（握预算）", "财务 / CIO", "审批阈值：>$50K 会签", AMB),
        ("干活（付人力）", "中台研发组", "痛点：不算自己绩效", TEL),
        ("否决权（踩刹车）", "安全 / 法务", "有权说 NO，不背上线延误", COR),
    ]
    for i, (pt, pw, ps, pc) in enumerate(powers):
        px = 48 + i * 362
        L.append(f'<rect x="{px}" y="146" width="338" height="220" rx="12" fill="{COR_BG if pc==COR else T["surface"]}" stroke="{pc}" stroke-width="1.8"/>')
        L.append(f'<rect x="{px}" y="146" width="338" height="44" rx="12" fill="{pc}"/>')
        L.append(f'<rect x="{px}" y="174" width="338" height="16" fill="{pc}"/>')
        L.append(f'<text x="{px+169}" y="175" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(pt)}</text>')
        L.append(f'<text x="{px+169}" y="250" font-family="{FONT}" font-size="22" font-weight="800" fill="{T["ink"]}" text-anchor="middle">{esc(pw)}</text>')
        L.append(f'<text x="{px+169}" y="294" font-family="{FONT}" font-size="12" fill="{T["ink_secondary"]}" text-anchor="middle">{esc(ps)}</text>')

    L.append(f'<rect x="48" y="406" width="1424" height="260" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="440" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{COR}">三类典型错位症状与解法（权责对齐原则）</text>')
    fixes = [
        ("1. 背 KPI 但无预算/人力", "业务急得跳脚，中台排期到下季度", "解法：设联合虚拟小队，共享 OKR", IND),
        ("2. 干活但无话语权/收益", "中台被当外包使唤，积极性极低", "解法：平台服务化，内部计价或挂钩采纳率", TEL),
        ("3. 有否决权但不担延误责", "安全/法务最稳策略就是永远说 NO", "解法：绑定联合 SLA，给替代过审路径", COR),
    ]
    for i, (ft, f1, f2, fc) in enumerate(fixes):
        L.append(card(72 + i * 468, 466, 444, 168, ft, f1, f2, fc))

    L.append(kpi(48, 690, 700, 74, "健康组织黄金律", "谁背 KPI，谁对预算和关键人力有配置权", TEL))
    L.append(kpi(772, 690, 700, 74, "排查口诀", "项目推不动时，先画四权图再谈执行力", IND))
    L.append("</svg>")
    return "\n".join(L)


# 201 · Incentive Misalignment Triangle
def gen_201() -> str:
    W, H = 1520, 796
    L = header(W, H, "激励错配与道德风险三角图（成本 / 收益 / 事故分离）",
               "利益换镜：一秒讲清「为什么一个技术上完全正确的方案，在公司里就是推不动」", "INTEREST · #201")
    L.append(f'<rect x="48" y="132" width="1424" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    # Triangle lines
    L.append(f'<line x1="760" y1="216" x2="310" y2="540" stroke="{COR}" stroke-width="3"/>')
    L.append(f'<line x1="760" y1="216" x2="1210" y2="540" stroke="{AMB}" stroke-width="3"/>')
    L.append(f'<line x1="310" y1="540" x2="1210" y2="540" stroke="{IND}" stroke-width="3"/>')

    # 3 vertices
    L.append(card(560, 160, 400, 112, "B 方 · 拿走短期收益", "例：销售靠承诺定制功能签大单", "KPI：本季新签 GMV / 提成", TEL, TEL_BG, TEL))
    L.append(card(96, 488, 420, 112, "A 方 · 承担改造与维护成本", "例：平台研发加班硬扛非标定制", "KPI：交付速度（被拖垮）", IND))
    L.append(card(1004, 488, 420, 112, "C 方 · 背负长期事故与债", "例：运维/客服承受故障与退订", "KPI：SLA / 客户投诉率", COR, COR_BG, COR))

    # Center warning
    L.append(f'<rect x="590" y="376" width="340" height="84" rx="12" fill="{T["slate"]}"/>')
    L.append(f'<text x="760" y="410" font-family="{FONT}" font-size="14" font-weight="800" fill="#FDA4AF" text-anchor="middle">激励错配 = 外部性失灵</text>')
    L.append(f'<text x="760" y="438" font-family="{FONT}" font-size="11.5" fill="#CBD5E1" text-anchor="middle">收益私有化 · 成本与风险公有化</text>')

    L.append(kpi(48, 690, 460, 74, "纠偏机制 1 · 成本内化", "非标定制费用扣回发起方预算", IND))
    L.append(kpi(530, 690, 460, 74, "纠偏机制 2 · 提成递延", "按首年留存与毛利发奖金", TEL))
    L.append(kpi(1012, 690, 460, 74, "纠偏机制 3 · 谁开发谁值班", "You Build It, You Run It", COR))
    L.append("</svg>")
    return "\n".join(L)


# 202 · Game Theory Payoff Matrix & 2nd-Order Counter Tree
def gen_202() -> str:
    W, H = 1520, 796
    L = header(W, H, "竞争博弈支付矩阵 × 二阶反制树（Nash 均衡推演）",
               "利益换镜：出招前先算清对手的理性反制——别只推演「我们降价对手不动的童话」", "GAME THEORY · #202")
    # Left: 2x2 Payoff Matrix
    L.append(f'<rect x="48" y="132" width="700" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">A. 价格战 2×2 支付矩阵（我方利润, 对手利润）</text>')
    L.append(f'<text x="398" y="210" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{T["ink_secondary"]}" text-anchor="middle">对手：维持原价</text>')
    L.append(f'<text x="618" y="210" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{COR}" text-anchor="middle">对手：跟进降价</text>')
    L.append(f'<text x="150" y="340" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{T["ink_secondary"]}" text-anchor="middle">我方：维持原价</text>')
    L.append(f'<text x="150" y="520" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{COR}" text-anchor="middle">我方：发起降价</text>')

    cells = [
        (260, 236, "(+10, +10)", "默契共存（双赢）", TEL_BG, TEL),
        (486, 236, "(+2, +14)", "我方失守丢份额", AMB_BG, AMB),
        (260, 416, "(+14, +2)", "童话幻想（不可持久）", IND_BG, IND),
        (486, 416, "(+4, +4) ★", "纳什均衡（囚徒困境）", COR_BG, COR),
    ]
    for cx, cy, cv, cd, cf, cc in cells:
        L.append(f'<rect x="{cx}" y="{cy}" width="210" height="160" rx="10" fill="{cf}" stroke="{cc}" stroke-width="{"2.2" if "★" in cv else "1.4"}"/>')
        L.append(f'<text x="{cx+105}" y="{cy+72}" font-family="{FONT}" font-size="22" font-weight="800" fill="{cc}" text-anchor="middle">{esc(cv)}</text>')
        L.append(f'<text x="{cx+105}" y="{cy+112}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{T["ink_secondary"]}" text-anchor="middle">{esc(cd)}</text>')

    # Right: 2nd-order counter tree
    L.append(f'<rect x="772" y="132" width="700" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="796" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">B. 二阶反制决策树（破局差异化路径）</text>')
    L.append(card(800, 198, 280, 74, "我方出招：开源核心引擎", "降低试错门槛 · 吸引开发者", "", IND))
    L.append(arrow_v(940, 272, 316, IND, 1.8, 5.5))
    counters = [
        (800, 316, "对手反制 1：抄袭跟进", "消耗对手 6m 研发 · 仍落后生态", TEL),
        (800, 424, "对手反制 2：大幅降价", "摧毁对手自己毛利 · 我方云端变现", AMB),
        (800, 532, "对手反制 3：绑定大客户", "我方用 PLG 底部农村包围城市", PLM),
    ]
    for cx, cy, ct, cs, cc in counters:
        L.append(card(cx, cy, 644, 84, ct, cs, "非对称博弈：让对手「跟也不是，不跟也不是」", cc))

    L.append(kpi(48, 690, 700, 74, "核心推演警示", "降价前假设对手 24h 内 100% 跟降", COR))
    L.append(kpi(772, 690, 700, 74, "最优破局", "用商业模式差异化跳出同维度囚徒困境", TEL))
    L.append("</svg>")
    return "\n".join(L)


# 203 · Focus vs Explicit Non-Goals
def gen_203() -> str:
    W, H = 1520, 796
    L = header(W, H, "战略取舍与“明确不做”清单图（Focus vs Non-Goals）",
               "目标换镜：没有写下「刻意放弃什么」的战略都是愿望清单，直接算清省出的人力账", "STRATEGY · #203")
    # Left: Focus 3 bets
    L.append(f'<rect x="48" y="132" width="690" height="538" rx="12" fill="{TEL_BG}" stroke="{TEL}" stroke-width="1.8"/>')
    L.append(f'<text x="72" y="168" font-family="{FONT}" font-size="16" font-weight="800" fill="{TEL}">✅ 重兵压注：本季只做这 3 件事（80% 资源）</text>')
    bets = [
        ("战役 1 · 企业版 Agent 工作流", "投入：18 HC · 目标：ARR +$6M", "胜负手：打通核心客户生产闭环", TEL),
        ("战役 2 · 推理成本压降 40%", "投入：8 HC · 目标：毛利 64% -> 74%", "胜负手：大小模型路由 + Prompt Cache", IND),
        ("战役 3 · SOC2 合规出海签单", "投入：6 HC · 目标：解锁 12 个标杆单", "胜负手：拿下北美/欧洲大单门票", PLM),
    ]
    for i, (bt, b1, b2, bc) in enumerate(bets):
        L.append(card(72, 200 + i * 144, 642, 118, bt, b1, b2, bc))

    # Right: Explicit Non-Goals
    L.append(f'<rect x="782" y="132" width="690" height="538" rx="12" fill="{COR_BG}" stroke="{COR}" stroke-width="1.8"/>')
    L.append(f'<text x="806" y="168" font-family="{FONT}" font-size="16" font-weight="800" fill="{COR}">✖ 明确不做：划掉这 5 个诱人噪音（省出 14 HC）</text>')
    nongoals = [
        ("1. 不做 C 端免费个人版", "获客贵且不契合企业定位（省 4 HC）"),
        ("2. 不做全量私有化硬定制", "拖垮主干版本演进（省 4 HC）"),
        ("3. 不自研底层基座大模型", "直接调用多模型路由最优解（省 3 HC）"),
        ("4. 不拓第三大区域市场", "先吃透 US/EU 核心盘（省 2 HC）"),
        ("5. 不大改旧后台 UI 皮肤", "ROI 极低，保留够用即可（省 1 HC）"),
    ]
    for i, (nt, ns) in enumerate(nongoals):
        L.append(card(806, 200 + i * 86, 642, 70, nt, ns, "", COR))

    L.append(kpi(48, 690, 460, 74, "重点聚焦度", "Top 3 占 80% 核心研发", TEL))
    L.append(kpi(530, 690, 460, 74, "明确放弃释放人力", "+14 HC 零内耗回流", COR))
    L.append(kpi(1012, 690, 460, 74, "重评门槛", "只有新机会 ROI > 3× 才准换", IND))
    L.append("</svg>")
    return "\n".join(L)


# 204 · Goal-Guardrail-KillSwitch Decision Tree
def gen_204() -> str:
    W, H = 1520, 796
    L = header(W, H, "目标-护栏-止损熔断决策树（Kill-Switch Tree）",
               "目标换镜：开局前把「加注 / 修正 / 停手止损」的客观红线写死，专治沉没成本硬扛", "STRATEGY · #204")
    L.append(card(520, 142, 480, 92, "新项目投入：AI 自动营销副驾", "试错预算：$300K · 观察周期：90 天", "北极星：付费客户激活率 ≥ 35%", IND))
    L.append(arrow_v(760, 234, 286, IND, 2.0, 6))
    L.append(f'<rect x="520" y="286" width="480" height="62" rx="10" fill="{T["slate"]}"/>')
    L.append(f'<text x="760" y="322" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">Day 90 客观评审门（数据说话，禁凭感觉延期）</text>')

    # Connected orthogonal bus bar from Day-90 Gate (760,348) -> 272, 760, 1248
    L.append(f'<line x1="760" y1="348" x2="760" y2="374" stroke="#64748B" stroke-width="2"/>')
    L.append(f'<line x1="272" y1="374" x2="1248" y2="374" stroke="#64748B" stroke-width="2"/>')
    branches = [
        (72, "🟢 达标加注（Scale）", "激活率 ≥ 35% 且留存 ≥ 60%", "动作：预算×3 · 扩建专职小队", "护栏：毛利不低于 65%", "≥35%", TEL, TEL_BG),
        (560, "🟡 修正重测（Pivot）", "激活率 15%–34% · 痛点成立", "动作：限期 45 天重做 Onboarding", "禁止：严禁同时扩招人手", "15–34%", AMB, AMB_BG),
        (1048, "🔴 触发熔断（Kill-Switch）", "激活率 < 15% 或获客 > 18m 回本", "动作：7 天内关停归档 · 团队回流", "收获：沉淀失败复盘文档", "<15%", COR, COR_BG),
    ]
    for bx, bt, b1, b2, b3, badge_txt, bc, bf in branches:
        L.append(arrow_v(bx + 200, 374, 412, bc, 2.2, 6))
        L.append(f'<rect x="{bx+168}" y="362" width="64" height="22" rx="11" fill="{bc}" stroke="#FFFFFF" stroke-width="1.2"/>')
        L.append(f'<text x="{bx+200}" y="377" font-family="{FONT}" font-size="10" font-weight="800" fill="#FFFFFF" text-anchor="middle">{esc(badge_txt)}</text>')
        L.append(f'<rect x="{bx}" y="412" width="400" height="240" rx="12" fill="{bf}" stroke="{bc}" stroke-width="1.8"/>')
        L.append(f'<rect x="{bx}" y="412" width="400" height="46" rx="12" fill="{bc}"/>')
        L.append(f'<rect x="{bx}" y="442" width="400" height="16" fill="{bc}"/>')
        L.append(f'<text x="{bx+200}" y="441" font-family="{FONT}" font-size="14.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(bt)}</text>')
        for j, txt in enumerate([b1, b2, b3]):
            L.append(f'<text x="{bx+24}" y="{508+j*46}" font-family="{FONT}" font-size="12.5" font-weight="{"700" if j==0 else "500"}" fill="{T["ink"]}">{esc(txt)}</text>')

    L.append(kpi(48, 690, 460, 74, "心理防呆价值", "开局签好止损线，消除面子包袱", COR))
    L.append(kpi(530, 690, 460, 74, "护栏底线", "不能为指标 A 牺牲系统安全/毛利", AMB))
    L.append(kpi(1012, 690, 460, 74, "资本效率", "把试错失败成本锁死在 90 天内", TEL))
    L.append("</svg>")
    return "\n".join(L)


# 205 · Pre-Mortem Failure Tree
def gen_205() -> str:
    W, H = 1520, 796
    L = header(W, H, "Pre-Mortem 事前验尸法：假设 1 年后惨败倒推 5 大死因",
               "目标换镜：别等项目死了再复盘——启动前集体假设已失败，把隐性雷提前拆掉", "MGMT · #205")
    L.append(f'<rect x="380" y="138" width="760" height="78" rx="12" fill="{T["slate"]}"/>')
    L.append(f'<text x="760" y="172" font-family="{FONT}" font-size="15.5" font-weight="800" fill="#FDA4AF" text-anchor="middle">时间机器假设：2027 年底该项目彻底失败并下线，到底是怎么死的？</text>')
    L.append(f'<text x="760" y="198" font-family="{FONT}" font-size="11.5" fill="#CBD5E1" text-anchor="middle">团队每人独立写下 3 个最可能死因 → 聚类排序 → 给 Top 5 配早期预警信号与防死措施</text>')

    causes = [
        ("死因 1 · 伪需求无付费意愿", "信号：POC 热闹但拒签年框", "拆雷：先收 3 家定金再写全量", COR),
        ("死因 2 · AI 成本失控吃光毛利", "信号：单客户 Token > 客单价 40%", "拆雷：上线首日带路由+硬配额", AMB),
        ("死因 3 · 核心数据合规暴雷", "信号：EU 客户法务卡死无 DPA", "拆雷：M1 同步启动合规审计", PLM),
        ("死因 4 · 架构耦合拖慢迭代", "信号：发版频率从周更变月更", "拆雷：按 Pace Layering 切边界", IND),
        ("死因 5 · 关键骨干流失断档", "信号：核心模块只有 1 人懂", "拆雷：强制 Pair+活文档备份", TEL),
    ]
    # Connected orthogonal bus bar from Root (760,216) -> 180, 470, 760, 1050, 1340
    L.append(f'<line x1="760" y1="216" x2="760" y2="242" stroke="#64748B" stroke-width="2"/>')
    L.append(f'<line x1="180" y1="242" x2="1340" y2="242" stroke="#64748B" stroke-width="2"/>')
    for i, (ct, cs, cf, cc) in enumerate(causes):
        cx = 48 + i * 290
        L.append(arrow_v(cx + 132, 242, 272, cc, 1.8, 5.5))
        L.append(f'<rect x="{cx}" y="272" width="264" height="360" rx="12" fill="{T["surface"]}" stroke="{cc}" stroke-width="1.6"/>')
        L.append(f'<rect x="{cx}" y="272" width="264" height="46" rx="12" fill="{cc}"/>')
        L.append(f'<rect x="{cx}" y="302" width="264" height="16" fill="{cc}"/>')
        L.append(f'<text x="{cx+132}" y="301" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(ct)}</text>')
        L.append(card(cx + 14, 340, 236, 112, "早期预警信号", cs, "", cc, COR_BG if cc == COR else T["canvas"]))
        L.append(card(cx + 14, 474, 236, 134, "事前拆雷动作", cf, "责任人：实名 Owner", TEL, TEL_BG, TEL))

    L.append(kpi(48, 690, 460, 74, "研究依据", "Pre-Mortem 预测准确率 +30%", IND))
    L.append(kpi(530, 690, 460, 74, "心理安全", "让内向专家敢提前说真话", TEL))
    L.append(kpi(1012, 690, 460, 74, "使用时机", "重大立项 / 融资前 / 大迁库前", AMB))
    L.append("</svg>")
    return "\n".join(L)


def main():
    jobs = [
        ("192-lens-pace-layering-shear.svg", gen_192),
        ("193-lens-core-invariant-sheddable.svg", gen_193),
        ("194-lens-conway-org-code-mismatch.svg", gen_194),
        ("195-lens-strangler-fig-18m-migration.svg", gen_195),
        ("196-lens-redteam-attack-tree.svg", gen_196),
        ("197-lens-four-flow-misalignment.svg", gen_197),
        ("198-lens-four-timescale-zoom.svg", gen_198),
        ("199-lens-five-role-fear-value-matrix.svg", gen_199),
        ("200-lens-four-power-misalignment.svg", gen_200),
        ("201-lens-incentive-misalignment-triangle.svg", gen_201),
        ("202-lens-game-theory-payoff-counter.svg", gen_202),
        ("203-lens-focus-vs-explicit-nongoals.svg", gen_203),
        ("204-lens-goal-guardrail-killswitch.svg", gen_204),
        ("205-lens-premortem-failure-tree.svg", gen_205),
    ]
    for fname, fn in jobs:
        svg = fn()
        p = OUT_DIR / fname
        p.write_text(svg, encoding="utf-8")
        ET.parse(p)
        print(f"OK {fname} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
