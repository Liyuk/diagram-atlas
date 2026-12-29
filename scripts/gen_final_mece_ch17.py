#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Final MECE Batch — Chapter 17 (#165-#176, 12 orthogonal boards).
Uses centralized Design System v2 TOKENS from design_tokens.py.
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

IND = T["indigo"]["fg"]
IND_BG = T["indigo"]["bg"]
TEL = T["teal"]["fg"]
TEL_BG = T["teal"]["bg"]
COR = T["coral"]["fg"]
COR_BG = T["coral"]["bg"]
AMB = T["amber"]["fg"]
AMB_BG = T["amber"]["bg"]
PLM = T["plum"]["fg"]
PLM_BG = T["plum"]["bg"]
SLT = T["slate_a"]["fg"]
SLT_BG = T["slate_a"]["bg"]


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
        out.append(f'<text x="{x+14}" y="{y+43}" font-family="{FONT}" font-size="10.8" font-weight="600" fill="{T["ink_secondary"]}">{esc(s1)}</text>')
    if s2:
        out.append(f'<text x="{x+14}" y="{y+60}" font-family="{FONT}" font-size="10" fill="{T["ink_muted"]}">{esc(s2)}</text>')
    return "\n".join(out)


def kpi(x, y, w, h, label, value, accent=IND):
    return "\n".join([
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#F8FAFC" stroke="{T["border_strong"]}" stroke-width="1.2"/>',
        f'<rect x="{x}" y="{y}" width="4" height="{h}" rx="2" fill="{accent}"/>',
        f'<text x="{x+14}" y="{y+24}" font-family="{FONT}" font-size="11" font-weight="600" fill="{T["ink_muted"]}">{esc(label)}</text>',
        f'<text x="{x+14}" y="{y+52}" font-family="{FONT}" font-size="17.5" font-weight="800" fill="{T["ink"]}">{esc(value)}</text>',
    ])


# 165 · OpenTelemetry Distributed Trace Span Waterfall
def gen_165() -> str:
    W, H = 1520, 796
    L = header(W, H, "OpenTelemetry 分布式链路追踪 Span 瀑布图与关键路径拆解",
               "单请求毫秒时间轴 · 嵌套父子 Span · 并行扇出 / 锁等待 / 重试风暴 · 红色关键路径高亮", "SRE FLOW · #165")
    # Time ruler
    L.append(f'<rect x="44" y="130" width="1432" height="536" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    tx0, tw = 420, 1020
    for ms in range(0, 501, 50):
        gx = tx0 + ms * tw / 500
        L.append(f'<line x1="{gx}" y1="168" x2="{gx}" y2="646" stroke="{T["border"]}" stroke-width="1"/>')
        L.append(f'<text x="{gx}" y="158" font-family="{FONT}" font-size="10.5" font-weight="600" fill="{T["ink_muted"]}" text-anchor="middle">{ms}ms</text>')
    L.append(f'<text x="64" y="158" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{T["ink"]}">Service / Operation (Span)</text>')

    spans = [
        (0, "api-gateway · POST /checkout", 0, 480, COR, "480ms · ROOT ★", 0),
        (1, "auth-svc · VerifyJWT (Cache)", 10, 28, TEL, "18ms", 1),
        (1, "order-svc · CreateOrder", 34, 468, COR, "434ms ★", 1),
        (2, "catalog-svc · BatchPrice", 44, 112, IND, "68ms", 2),
        (2, "promo-svc · EvalCoupon", 44, 96, IND, "52ms", 2),
        (2, "inv-svc · ReserveStock (Attempt #1)", 120, 240, AMB, "120ms timeout", 2),
        (2, "inv-svc · ReserveStock (Retry #2)", 246, 396, COR, "150ms LOCK ★", 2),
        (3, "pg-inv · SELECT FOR UPDATE", 254, 386, COR, "132ms wait ★", 3),
        (2, "pay-svc · ChargeCard", 400, 460, PLM, "60ms", 2),
        (2, "kafka · EmitOrderEvent (async)", 462, 478, TEL, "16ms", 2),
    ]
    for i, (_, name, s, e, col, label, depth) in enumerate(spans):
        ry = 186 + i * 45
        if i % 2 == 1:
            L.append(f'<rect x="52" y="{ry-8}" width="1416" height="40" rx="6" fill="{T["surface"]}"/>')
        L.append(f'<text x="{64 + depth*18}" y="{ry+16}" font-family="{FONT}" font-size="11.5" font-weight="{"700" if col==COR else "500"}" fill="{T["ink"]}">{esc(name)}</text>')
        bx = tx0 + s * tw / 500
        bw = max(14, (e - s) * tw / 500)
        L.append(f'<rect x="{bx}" y="{ry}" width="{bw}" height="24" rx="5" fill="{col}"/>')
        lx = bx + bw + 8 if bx + bw < 1300 else bx - 8
        anc = "start" if bx + bw < 1300 else "end"
        L.append(f'<text x="{lx}" y="{ry+16}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{col}" text-anchor="{anc}">{esc(label)}</text>')

    L.append(kpi(44, 690, 340, 74, "Critical Path (关键路径)", "inv-svc Retry + Lock", COR))
    L.append(kpi(408, 690, 340, 74, "并行扇出节省", "52ms (promo//catalog)", IND))
    L.append(kpi(772, 690, 340, 74, "无谓重试浪费", "120ms (25% 总延迟)", AMB))
    L.append(kpi(1136, 690, 340, 74, "P99 修复目标", "480ms -> 195ms", TEL))
    L.append("</svg>")
    return "\n".join(L)


# 166 · IAM OAuth 2.1 / OIDC x RBAC / ABAC / ReBAC
def gen_166() -> str:
    W, H = 1520, 860
    L = header(W, H, "现代身份认证与多租户权限体系（OAuth 2.1 / OIDC × RBAC/ABAC/ReBAC）",
               "上层 PKCE + Token 交换时序带 · 下层多租户隔离与 OPA / Zanzibar 鉴权决策矩阵", "SECURITY ARCH · #166")
    # Top flow: OAuth 2.1 + PKCE
    L.append(f'<rect x="44" y="130" width="1432" height="232" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="68" y="162" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">A. 身份认证面：OAuth 2.1 + OIDC + PKCE 令牌交换主链路</text>')
    steps = [
        (72, "1. Client App", "生成 code_verifier", "SHA256 challenge", IND),
        (356, "2. IdP / SSO 登录", "MFA / Passkey 校验", "签发 auth_code", PLM),
        (640, "3. Token Endpoint", "校验 PKCE + 密钥", "短命 JWT + Refresh", TEL),
        (924, "4. API Gateway", "JWKS 离线验签", "注入 tenant_id", AMB),
        (1208, "5. mTLS / STS", "服务间 Workload ID", "SPIFFE / 零长钥", SLT),
    ]
    for i, (sx, t, s1, s2, c) in enumerate(steps):
        L.append(card(sx, 186, 240, 96, t, s1, s2, c))
        if i < len(steps) - 1:
            L.append(arrow_h(sx + 240, sx + 284, 234, c, 2.0, 6))
    L.append(f'<rect x="72" y="302" width="1376" height="40" rx="8" fill="{COR_BG}" stroke="{COR}" stroke-width="1.2"/>')
    L.append(f'<text x="760" y="327" font-family="{FONT}" font-size="12" font-weight="700" fill="{COR}" text-anchor="middle">安全基线：Access Token TTL ≤ 15min · Refresh Token 旋转防重放 · 禁用 Implicit Flow · 全链路携带 Trace + Actor 审计上下文</text>')

    # Bottom: Multi-tenant RBAC / ABAC / ReBAC matrix
    L.append(f'<rect x="44" y="388" width="1432" height="430" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="68" y="420" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">B. 授权决策面：RBAC / ABAC / ReBAC 三模并存与多租户数据隔离</text>')
    models = [
        (72, "RBAC（角色模型）", "适合：后台管理 / 固定岗位", "user -> role -> permission", "优点：简单易审计", "局限：角色爆炸", IND),
        (428, "ABAC（属性模型）", "适合：合规 / 动态条件", "OPA Rego: dept, region, time", "优点：细粒度上下文", "局限：策略排障难", TEL),
        (784, "ReBAC（关系图模型）", "适合：协同文档 / 云盘共享", "Zanzibar: doc#editor@team#member", "优点：原生递归继承", "局限：图查询缓存", PLM),
    ]
    for mx, mt, m1, m2, m3, m4, mc in models:
        L.append(f'<rect x="{mx}" y="446" width="332" height="224" rx="10" fill="{T["surface"]}" stroke="{mc}" stroke-width="1.6"/>')
        L.append(f'<rect x="{mx}" y="446" width="332" height="42" rx="10" fill="{mc}"/>')
        L.append(f'<rect x="{mx}" y="472" width="332" height="16" fill="{mc}"/>')
        L.append(f'<text x="{mx+16}" y="473" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#FFFFFF">{esc(mt)}</text>')
        for j, txt in enumerate([m1, m2, m3, m4]):
            L.append(f'<text x="{mx+18}" y="{518+j*36}" font-family="{FONT}" font-size="11.5" font-weight="{"700" if j==1 else "500"}" fill="{T["ink"] if j==1 else T["ink_secondary"]}">{esc(txt)}</text>')

    L.append(card(1140, 446, 308, 224, "多租户隔离 3 档选型", "1. Silo（独立集群/库）", "   金融/政企强合规", AMB))
    L.append(f'<text x="1154" y="544" font-family="{FONT}" font-size="11" fill="{T["ink_secondary"]}">2. Bridge（共享计算 · 独立 Schema）</text>')
    L.append(f'<text x="1154" y="576" font-family="{FONT}" font-size="11" fill="{T["ink_secondary"]}">3. Pool（共享表 · Postgres RLS）</text>')
    L.append(f'<text x="1154" y="616" font-family="{FONT}" font-size="11" font-weight="700" fill="{COR}">必守底线：默认 Deny-All</text>')
    L.append(f'<text x="1154" y="642" font-family="{FONT}" font-size="11" fill="{T["ink_muted"]}">跨租户越权零容忍静态+动态检查</text>')

    L.append(f'<rect x="72" y="698" width="1376" height="92" rx="10" fill="{T["slate"]}"/>')
    L.append(f'<text x="760" y="736" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">PDP 统一策略决策点：网关粗鉴权（JWT/Scopes） → 服务细鉴权（OPA / Zanzibar Check） → DB 行级隔离（RLS）</text>')
    L.append(f'<text x="760" y="766" font-family="{FONT}" font-size="11.5" fill="#CBD5E1" text-anchor="middle">审计闭环：who · what · which tenant · policy version · decision reason 全量落盘 SIEM（保留 180–365 天）</text>')
    L.append("</svg>")
    return "\n".join(L)


# 167 · CI/CD GitOps Progressive Delivery & Auto-Rollback
def gen_167() -> str:
    W, H = 1520, 796
    L = header(W, H, "CI/CD 渐进式发布与自动回滚流水线（GitOps / Canary / Feature Flag）",
               "Commit → SBOM/SLSA → Canary 1%/10%/50%/100% 门禁 → SLO 实时探针 → 自动熔断回滚", "DEVOPS FLOW · #167")
    stages = [
        (48, "1. Source & CI", "PR 单测 / Lint / SAST", "容器多阶段构建", IND),
        (336, "2. Supply Chain", "SBOM + Cosign 签名", "SLSA Level 3 溯源", PLM),
        (624, "3. GitOps Sync", "ArgoCD 声明式 Drift", "K8s Manifest PR", TEL),
        (912, "4. Canary 渐进放量", "1% -> 10% -> 50% -> 100%", "Header / Geo 路由", AMB),
        (1200, "5. Full Prod", "Feature Flag 解耦上线", "指标稳定后清理旧代码", SLT),
    ]
    for i, (sx, st, s1, s2, sc) in enumerate(stages):
        L.append(card(sx, 146, 260, 114, st, s1, s2, sc))
        if i < len(stages) - 1:
            L.append(arrow_h(sx + 260, sx + 288, 203, sc, 2.0, 6))

    # Traffic Ramp Bar
    L.append(f'<rect x="48" y="302" width="1424" height="236" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="334" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">金丝雀流量爬坡门禁（Automated Analysis Gate）</text>')
    ramps = [
        (72, "Canary 1%", "驻留 5 min", "Smoke + 错误率", 36, TEL),
        (356, "Canary 10%", "驻留 15 min", "P99 延迟 & CPU", 76, TEL),
        (640, "Canary 50%", "驻留 30 min", "业务转化漏斗", 116, IND),
        (924, "Prod 100%", "全量接管", "观察 2h 归档", 156, SLT),
    ]
    for i, (rx, rt, rd, rm, bh, rc) in enumerate(ramps):
        L.append(f'<rect x="{rx}" y="{502-bh}" width="220" height="{bh}" rx="6" fill="{rc}"/>')
        L.append(f'<text x="{rx+110}" y="{488-bh}" font-family="{FONT}" font-size="13" font-weight="700" fill="{T["ink"]}" text-anchor="middle">{esc(rt)}</text>')
        L.append(f'<text x="{rx+110}" y="{520}" font-family="{FONT}" font-size="10.5" fill="{T["ink_muted"]}" text-anchor="middle">{esc(rd)} · {esc(rm)}</text>')
        if i < len(ramps) - 1:
            L.append(arrow_h(rx + 226, rx + 278, 468, rc, 1.8, 5.5))

    # Right probe card
    L.append(card(1196, 356, 250, 152, "SLO 实时分析探针", "5xx 错误率 < 0.2%", "P99 劣化 ≤ +15%", COR, COR_BG, COR))
    L.append(f'<text x="1210" y="446" font-family="{FONT}" font-size="11" fill="{T["ink_secondary"]}">• 连续 2 窗口越阈即触发</text>')
    L.append(f'<text x="1210" y="472" font-family="{FONT}" font-size="11" font-weight="700" fill="{COR}">• 30s 内切回上一稳定版本</text>')

    # Rollback fast lane
    L.append(f'<rect x="48" y="566" width="1424" height="106" rx="12" fill="{COR_BG}" stroke="{COR}" stroke-width="1.6" stroke-dasharray="7,4"/>')
    L.append(f'<text x="72" y="600" font-family="{FONT}" font-size="14" font-weight="700" fill="{COR}">自动回滚与应急熔断快车道（Zero-Touch Rollback）</text>')
    L.append(f'<text x="72" y="632" font-family="{FONT}" font-size="12" fill="{T["ink_secondary"]}">触发源：Argo Rollouts AnalysisRun 失败 / Prometheus Alertmanager P0 → 动作：① 流量秒切回 Stable ReplicaSet  ② 关闭关联 Feature Flag  ③ 飞书/Slack 告警附带 Diff &amp; Trace 链接</text>')

    L.append(kpi(48, 690, 340, 74, "Deploy Frequency", "按需 / 日均 12+", IND))
    L.append(kpi(409, 690, 340, 74, "Lead Time (PR->Prod)", "< 28 分钟", TEL))
    L.append(kpi(770, 690, 340, 74, "Change Failure Rate", "< 3.5%", AMB))
    L.append(kpi(1132, 690, 340, 74, "Auto Rollback MTTR", "< 30 秒", COR))
    L.append("</svg>")
    return "\n".join(L)


# 168 · Multi-Agent Orchestration x Context Engineering x MCP Bus
def gen_168() -> str:
    W, H = 1520, 796
    L = header(W, H, "多智能体编排拓扑 × 上下文/记忆工程 × MCP 工具总线",
               "2025–2026 核心 AI 架构：4 种协作拓扑 · Context Window 预算条 · 三层记忆 · MCP 沙箱与 HITL 审批", "LLM-AI ARCH · #168")
    # Row 1: 4 Orchestration topologies with mini vector glyphs
    L.append(f'<text x="48" y="138" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{T["ink"]}">A. 4 种主流 Multi-Agent 编排拓扑（按任务确定性选型）</text>')
    topos = [
        (48, "1. Router 分发", "分类器 -> 专精 Agent", "客服 / Intent 分流", IND, "router"),
        (414, "2. Orchestrator-Worker", "规划器拆解并汇总", "研报 / 复杂重构", TEL, "orch"),
        (780, "3. Parallel Subagents", "扇出并行 · 上下文隔离", "代码审查 / 批量检索", PLM, "par"),
        (1146, "4. Swarm 共享黑板", "去中心化交接 & 消息板", "开放探索 / 多视角辩论", AMB, "swarm"),
    ]
    for tx, tt, t1, t2, tc, kind in topos:
        L.append(f'<rect x="{tx}" y="150" width="326" height="96" rx="10" fill="{T["surface"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
        L.append(f'<rect x="{tx}" y="150" width="4" height="96" rx="2" fill="{tc}"/>')
        L.append(f'<text x="{tx+16}" y="176" font-family="{FONT}" font-size="12.5" font-weight="800" fill="{T["ink"]}">{esc(tt)}</text>')
        L.append(f'<text x="{tx+16}" y="198" font-family="{FONT}" font-size="10.6" font-weight="600" fill="{T["ink_secondary"]}">{esc(t1)}</text>')
        L.append(f'<text x="{tx+16}" y="218" font-family="{FONT}" font-size="10" fill="{T["ink_muted"]}">适合：{esc(t2)}</text>')
        # Mini topology glyph box on right side
        gx, gy = tx + 216, 162
        L.append(f'<rect x="{gx}" y="{gy}" width="96" height="72" rx="8" fill="#F8FAFC" stroke="{T["border"]}" stroke-width="1"/>')
        if kind == "router":
            L.append(f'<line x1="{gx+26}" y1="{gy+36}" x2="{gx+62}" y2="{gy+18}" stroke="{tc}" stroke-width="1.5"/>')
            L.append(f'<line x1="{gx+26}" y1="{gy+36}" x2="{gx+62}" y2="{gy+36}" stroke="{tc}" stroke-width="1.5"/>')
            L.append(f'<line x1="{gx+26}" y1="{gy+36}" x2="{gx+62}" y2="{gy+54}" stroke="{tc}" stroke-width="1.5"/>')
            L.append(f'<circle cx="{gx+22}" cy="{gy+36}" r="7" fill="{tc}"/>')
            for cy in (18, 36, 54):
                L.append(f'<circle cx="{gx+68}" cy="{gy+cy}" r="6" fill="#FFFFFF" stroke="{tc}" stroke-width="1.6"/>')
        elif kind == "orch":
            L.append(f'<line x1="{gx+48}" y1="{gy+22}" x2="{gx+22}" y2="{gy+52}" stroke="{tc}" stroke-width="1.5"/>')
            L.append(f'<line x1="{gx+48}" y1="{gy+22}" x2="{gx+48}" y2="{gy+52}" stroke="{tc}" stroke-width="1.5"/>')
            L.append(f'<line x1="{gx+48}" y1="{gy+22}" x2="{gx+74}" y2="{gy+52}" stroke="{tc}" stroke-width="1.5"/>')
            L.append(f'<circle cx="{gx+48}" cy="{gy+18}" r="8" fill="{tc}"/>')
            for cx in (22, 48, 74):
                L.append(f'<circle cx="{gx+cx}" cy="{gy+54}" r="6" fill="#FFFFFF" stroke="{tc}" stroke-width="1.6"/>')
        elif kind == "par":
            L.append(f'<line x1="{gx+18}" y1="{gy+36}" x2="{gx+48}" y2="{gy+18}" stroke="{tc}" stroke-width="1.4"/>')
            L.append(f'<line x1="{gx+18}" y1="{gy+36}" x2="{gx+48}" y2="{gy+36}" stroke="{tc}" stroke-width="1.4"/>')
            L.append(f'<line x1="{gx+18}" y1="{gy+36}" x2="{gx+48}" y2="{gy+54}" stroke="{tc}" stroke-width="1.4"/>')
            L.append(f'<line x1="{gx+48}" y1="{gy+18}" x2="{gx+78}" y2="{gy+36}" stroke="{tc}" stroke-width="1.4"/>')
            L.append(f'<line x1="{gx+48}" y1="{gy+36}" x2="{gx+78}" y2="{gy+36}" stroke="{tc}" stroke-width="1.4"/>')
            L.append(f'<line x1="{gx+48}" y1="{gy+54}" x2="{gx+78}" y2="{gy+36}" stroke="{tc}" stroke-width="1.4"/>')
            L.append(f'<circle cx="{gx+16}" cy="{gy+36}" r="5.5" fill="{tc}"/>')
            for cy in (18, 36, 54):
                L.append(f'<circle cx="{gx+48}" cy="{gy+cy}" r="5.5" fill="#FFFFFF" stroke="{tc}" stroke-width="1.5"/>')
            L.append(f'<circle cx="{gx+80}" cy="{gy+36}" r="5.5" fill="{tc}"/>')
        else:
            pts = [(26, 22), (70, 22), (70, 52), (26, 52)]
            for i in range(4):
                x1, y1 = pts[i]; x2, y2 = pts[(i+1)%4]
                L.append(f'<line x1="{gx+x1}" y1="{gy+y1}" x2="{gx+x2}" y2="{gy+y2}" stroke="{tc}" stroke-width="1.3"/>')
            L.append(f'<line x1="{gx+26}" y1="{gy+22}" x2="{gx+70}" y2="{gy+52}" stroke="{tc}" stroke-width="1.1" stroke-dasharray="3,2"/>')
            L.append(f'<line x1="{gx+70}" y1="{gy+22}" x2="{gx+26}" y2="{gy+52}" stroke="{tc}" stroke-width="1.1" stroke-dasharray="3,2"/>')
            for px, py in pts:
                L.append(f'<circle cx="{gx+px}" cy="{gy+py}" r="6" fill="#FFFFFF" stroke="{tc}" stroke-width="1.6"/>')
            L.append(f'<rect x="{gx+40}" y="{gy+29}" width="16" height="16" rx="3" fill="{tc}"/>')

    # Connected Bus: Row A (4 topologies) -> Row B (Context Assembly)
    L.append(f'<line x1="211" y1="246" x2="211" y2="262" stroke="#94A3B8" stroke-width="1.5"/>')
    L.append(f'<line x1="577" y1="246" x2="577" y2="262" stroke="#94A3B8" stroke-width="1.5"/>')
    L.append(f'<line x1="943" y1="246" x2="943" y2="262" stroke="#94A3B8" stroke-width="1.5"/>')
    L.append(f'<line x1="1309" y1="246" x2="1309" y2="262" stroke="#94A3B8" stroke-width="1.5"/>')
    L.append(f'<line x1="211" y1="262" x2="1309" y2="262" stroke="#64748B" stroke-width="1.8"/>')
    L.append(arrow_v(760, 262, 282, IND, 2.0, 6))
    L.append(f'<rect x="688" y="251" width="144" height="22" rx="11" fill="{IND}" stroke="#FFFFFF" stroke-width="1.2"/>')
    L.append(f'<text x="760" y="266" font-family="{FONT}" font-size="9.8" font-weight="700" fill="#FFFFFF" text-anchor="middle">组装单轮 Context</text>')

    # Row 2: Context Window Budget Bar
    L.append(f'<rect x="48" y="282" width="1424" height="112" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="310" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{T["ink"]}">B. Context Engineering · 上下文窗口预算条（示例：128K Tokens）</text>')
    segs = [
        (72, 160, SLT, "System Prompt 12%"),
        (232, 230, IND, "Tools / MCP Schema 18%"),
        (462, 340, TEL, "RAG / 检索证据 26%"),
        (802, 290, PLM, "对话压缩历史 22%"),
        (1092, 190, AMB, "工作草稿 14%"),
        (1282, 166, COR, "预留输出 8%"),
    ]
    for sx, sw, sc, sl in segs:
        L.append(f'<rect x="{sx}" y="324" width="{sw-4}" height="48" rx="6" fill="{sc}"/>')
        L.append(f'<text x="{sx+(sw-4)//2}" y="353" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(sl)}</text>')

    # Bidirectional Bus: Row B <-> Row C (Memory R/W) & Row B <-> Row D (MCP Tool Call / Result)
    L.append(arrow_v(360, 394, 434, PLM, 1.9, 5.5))
    L.append(arrow_v(432, 434, 394, TEL, 1.9, 5.5, dashed=True))
    L.append(f'<rect x="292" y="403" width="208" height="22" rx="11" fill="#F1F5F9" stroke="{T["border_strong"]}" stroke-width="1"/>')
    L.append(f'<text x="396" y="418" font-family="{FONT}" font-size="9.6" font-weight="700" fill="{T["ink_secondary"]}" text-anchor="middle">↓ 写入摘要 / ↑ 召回挂载</text>')

    L.append(arrow_v(1088, 394, 434, IND, 1.9, 5.5))
    L.append(arrow_v(1160, 434, 394, COR, 1.9, 5.5, dashed=True))
    L.append(f'<rect x="1020" y="403" width="208" height="22" rx="11" fill="#F1F5F9" stroke="{T["border_strong"]}" stroke-width="1"/>')
    L.append(f'<text x="1124" y="418" font-family="{FONT}" font-size="9.6" font-weight="700" fill="{T["ink_secondary"]}" text-anchor="middle">↓ Tool Call / ↑ 裁剪压缩</text>')

    # Row 3: Memory 3 layers + MCP Bus + HITL Gate
    L.append(f'<rect x="48" y="434" width="696" height="252" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="462" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{T["ink"]}">C. 三层记忆架构（Memory Hierarchy）</text>')
    L.append(card(72, 480, 648, 56, "L1 · Working Memory（会话态）", "当前轮次观察、工具结果、Scratchpad（高成本实时驻留）", "", IND))
    L.append(arrow_v(396, 536, 548, TEL, 1.5, 4.5))
    L.append(card(72, 548, 648, 56, "L2 · Episodic Memory（情景态）", "过往任务轨迹、错误反思与回滚记录（向量 + 时间索引）", "", TEL))
    L.append(arrow_v(396, 604, 616, PLM, 1.5, 4.5))
    L.append(card(72, 616, 648, 56, "L3 · Semantic / Procedural（长期知识）", "组织规范、领域图谱、Skill SOP（按需挂载压缩）", "", PLM))

    L.append(f'<rect x="776" y="434" width="696" height="252" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="800" y="462" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{T["ink"]}">D. MCP 工具总线 · 沙箱隔离 · HITL 审批门</text>')
    L.append(card(800, 484, 200, 108, "MCP Host / Client", "IDE / Chat / Worker", "JSON-RPC 2.0", IND))
    L.append(arrow_h(1000, 1036, 524, IND, 1.8, 5.5))
    L.append(arrow_h(1036, 1000, 552, TEL, 1.6, 5.0, dashed=True))
    L.append(card(1036, 484, 200, 108, "MCP Servers", "DB / Git / Feishu", "stdio / SSE 鉴权", TEL))
    L.append(arrow_h(1236, 1272, 524, COR, 1.8, 5.5))
    L.append(arrow_h(1272, 1236, 552, COR, 1.6, 5.0, dashed=True))
    L.append(card(1272, 484, 176, 108, "HITL 审批门", "高危写/外发操作", "人工确认放行", COR, COR_BG, COR))
    # Bidirectional state sync arrow between C (Memory) and D (MCP Host)
    L.append(arrow_h(720, 800, 538, SLT, 1.6, 5.0, dashed=True))
    L.append(f'<rect x="800" y="614" width="648" height="48" rx="8" fill="{T["surface"]}" stroke="{T["border"]}" stroke-width="1.2"/>')
    L.append(f'<text x="1124" y="643" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{T["ink_secondary"]}" text-anchor="middle">沙箱保护：只读默认 · 最小权限 Token · 速率限制 · 提示注入过滤 · 全量 Tool Call Trace 审计</text>')

    L.append(f'<rect x="48" y="706" width="1424" height="62" rx="10" fill="{T["slate"]}"/>')
    L.append(f'<text x="760" y="734" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">Context Engineering 黄金原则：能用确定性工作流解决的不上 Agent；每次工具返回必做裁剪压缩再入上下文</text>')
    L.append(f'<text x="760" y="756" font-family="{FONT}" font-size="11" fill="#CBD5E1" text-anchor="middle">评估三指标：任务端到端成功率 (Pass@1) · 每任务 Token/耗时成本 · 越权与幻觉拦截率 (Guardrail Recall)</text>')
    L.append("</svg>")
    return "\n".join(L)


# 169 · AI GPU Cluster Interconnect & 4D Parallelism
def gen_169() -> str:
    W, H = 1520, 860
    L = header(W, H, "AI 算力集群互联与 4D 并行拓扑（NVLink/IB × TP/PP/DP/EP）",
               "节点内 8×GPU NVSwitch 全互联（TP/EP）· 跨机 Rail-Optimized IB/RoCE（PP/DP）· 带宽阶梯", "AI INFRA · #169")
    # Left & Right Super-Nodes
    for idx, (nx, nlabel) in enumerate([(48, "Node 0 · 8×GPU Super-Node (Stage PP0)"), (800, "Node 1 · 8×GPU Super-Node (Stage PP1)")]):
        L.append(f'<rect x="{nx}" y="132" width="672" height="398" rx="14" fill="{T["canvas"]}" stroke="{IND}" stroke-width="1.8"/>')
        L.append(f'<text x="{nx+24}" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{IND}">{esc(nlabel)}</text>')
        for g in range(8):
            col = g % 4
            row = g // 4
            gx = nx + 24 + col * 158
            gy = 186 + row * 116
            L.append(f'<rect x="{gx}" y="{gy}" width="144" height="90" rx="10" fill="{T["surface"]}" stroke="{TEL}" stroke-width="1.6"/>')
            L.append(f'<rect x="{gx}" y="{gy}" width="144" height="26" rx="10" fill="{TEL}"/>')
            L.append(f'<rect x="{gx}" y="{gy+16}" width="144" height="10" fill="{TEL}"/>')
            L.append(f'<text x="{gx+72}" y="{gy+18}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">GPU {idx*8+g} · HBM3e</text>')
            L.append(f'<text x="{gx+72}" y="{gy+52}" font-family="{FONT}" font-size="10.5" font-weight="600" fill="{T["ink"]}" text-anchor="middle">TP Rank {col}</text>')
            L.append(f'<text x="{gx+72}" y="{gy+72}" font-family="{FONT}" font-size="10" fill="{T["ink_muted"]}" text-anchor="middle">EP Expert #{g%4}</text>')
        # NVSwitch bar inside node
        L.append(f'<rect x="{nx+24}" y="426" width="624" height="46" rx="8" fill="{T["slate"]}"/>')
        L.append(f'<text x="{nx+336}" y="454" font-family="{FONT}" font-size="13" font-weight="700" fill="#93C5FD" text-anchor="middle">NVLink / NVSwitch 全互联（900 GB/s 双向 / GPU · 承载 TP &amp; MoE EP）</text>')
        # NIC Rail row
        L.append(f'<rect x="{nx+24}" y="484" width="624" height="32" rx="6" fill="{AMB_BG}" stroke="{AMB}" stroke-width="1.2"/>')
        L.append(f'<text x="{nx+336}" y="505" font-family="{FONT}" font-size="11" font-weight="700" fill="{AMB}" text-anchor="middle">8× 400G InfiniBand / RoCEv2 NICs (Rail-Optimized Leaf-Spine)</text>')

    # Inter-node IB/RoCE bridge
    L.append(arrow_h(720, 800, 449, COR, 2.6, 7))
    L.append(f'<text x="760" y="438" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{COR}" text-anchor="middle">PP / DP</text>')

    # Bottom: 4D Parallelism & Bandwidth Hierarchy
    p_cards = [
        (48, "TP · 张量并行", "切分单层矩阵 W_qkv", "通信：AllReduce（高频率）", "部署：严格机内 NVLink", TEL),
        (414, "PP · 流水线并行", "按 Transformer 层切分", "通信：P2P 激活值（低量）", "部署：跨机 IB/RoCE", IND),
        (780, "DP / FSDP · 数据并行", "切分样本 & 优化器状态", "通信：ReduceScatter/AllGather", "部署：全局 Fat-Tree", AMB),
        (1146, "EP · 专家并行 (MoE)", "不同专家驻留不同 GPU", "通信：All-to-All Token 路由", "部署：机内优先/防拥塞", PLM),
    ]
    for px, pt, p1, p2, p3, pc in p_cards:
        L.append(f'<rect x="{px}" y="562" width="326" height="140" rx="10" fill="{T["surface"]}" stroke="{pc}" stroke-width="1.5"/>')
        L.append(f'<rect x="{px}" y="562" width="6" height="140" rx="3" fill="{pc}"/>')
        L.append(f'<text x="{px+20}" y="592" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{T["ink"]}">{esc(pt)}</text>')
        L.append(f'<text x="{px+20}" y="622" font-family="{FONT}" font-size="11.5" fill="{T["ink_secondary"]}">{esc(p1)}</text>')
        L.append(f'<text x="{px+20}" y="648" font-family="{FONT}" font-size="11.5" fill="{T["ink_secondary"]}">{esc(p2)}</text>')
        L.append(f'<text x="{px+20}" y="676" font-family="{FONT}" font-size="11" font-weight="700" fill="{pc}">{esc(p3)}</text>')

    L.append(f'<rect x="48" y="728" width="1424" height="88" rx="10" fill="{T["slate"]}"/>')
    L.append(f'<text x="760" y="766" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">带宽阶梯（决定并行切分边界）：HBM3e (3.35 TB/s)  &gt;  NVLink (900 GB/s)  &gt;  IB/RoCE (50 GB/s/NIC)  &gt;  NVMe Storage</text>')
    L.append(f'<text x="760" y="794" font-family="{FONT}" font-size="11.5" fill="#CBD5E1" text-anchor="middle">黄金法则：高频通信锁在最高带宽域内 · 启用 ZeRO-3 / 1F1B 流水线气泡压缩 · 计算通信重叠（Overlap）拉升 MFU ≥ 45%</text>')
    L.append("</svg>")
    return "\n".join(L)


# 170 · Stratified Orthogonal A/B Experimentation Platform
def gen_170() -> str:
    W, H = 1520, 796
    L = header(W, H, "分层正交 A/B 实验平台与因果决策架构（Orthogonal Layer × SRM × CUPED）",
               "流量哈希分层正交域（互斥层 vs 正交层）→ 指标口径 → SRM 护栏 → CUPED 方差缩减 → 上线决策", "DATA-MLOPS · #170")
    # Left: Orthogonal Traffic Hashing Layers
    L.append(f'<rect x="48" y="132" width="540" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">A. 流量分层与正交哈希（独立随机种子）</text>')
    layers = [
        (190, "Layer 1 · UI 交互层 (hash_seed_1)", [("A1 50%", IND), ("B1 50%", IND_BG)]),
        (296, "Layer 2 · 召回策略层 (hash_seed_2)", [("Ctrl 33%", TEL), ("T1 33%", TEL_BG), ("T2 34%", TEL_BG)]),
        (402, "Layer 3 · 排序模型层 (hash_seed_3)", [("Base 80%", PLM), ("New 20%", PLM_BG)]),
        (508, "Layer 4 · 定价互斥域 (Mutual Excl.)", [("Exp X 20%", AMB), ("Exp Y 20%", COR_BG), ("Holdout 10%", SLT_BG)]),
    ]
    for ly, lname, buckets in layers:
        L.append(f'<text x="72" y="{ly+16}" font-family="{FONT}" font-size="12" font-weight="700" fill="{T["ink_secondary"]}">{esc(lname)}</text>')
        bw = (492 - (len(buckets) - 1) * 10) // len(buckets)
        for bi, (bl, bf) in enumerate(buckets):
            bx = 72 + bi * (bw + 10)
            fg = "#FFFFFF" if bi == 0 else T["ink"]
            L.append(f'<rect x="{bx}" y="{ly+28}" width="{bw}" height="48" rx="7" fill="{bf}" stroke="{T["border_strong"]}" stroke-width="1.2"/>')
            L.append(f'<text x="{bx+bw//2}" y="{ly+57}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{fg}" text-anchor="middle">{esc(bl)}</text>')

    L.append(f'<text x="72" y="636" font-family="{FONT}" font-size="11.5" fill="{T["ink_muted"]}">正交性：层间哈希独立，流量复用率 100%；同层实验互斥防耦合污染。</text>')

    # Right: Causal Decision Pipeline
    L.append(arrow_h(588, 628, 398, IND, 2.2, 6.5))
    L.append(f'<rect x="628" y="132" width="844" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="652" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">B. 统计检验与因果决策流水线</text>')
    pipe = [
        (190, "1. 曝光日志与归因口径", "User-level 统一分流单元 · 去重机器人流量", IND),
        (282, "2. SRM 样本比例失衡检查", "χ² 检验 p < 0.001 立即判无效，禁止看收益", COR),
        (374, "3. CUPED 方差缩减", "用实验前 14 天协变量回归降噪，灵敏度提升 30–50%", TEL),
        (466, "4. OEC 核心指标 + 护栏矩阵", "主指标显著正向（α=0.05）且性能/投诉护栏不劣化", AMB),
        (558, "5. 上线 / 迭代 / 回滚决策", "全量前做 14 天新奇效应观察 & 长期 Holdout 校准", PLM),
    ]
    for i, (py, pt, ps, pc) in enumerate(pipe):
        pfill = COR_BG if pc == COR else T["surface"]
        L.append(card(652, py, 796, 68, pt, ps, "", pc, pfill, pc if pc == COR else T["border"]))
        if i < len(pipe) - 1:
            L.append(arrow_v(1050, py + 68, py + 92, pc, 1.8, 5.5))

    L.append(kpi(48, 690, 340, 74, "SRM 误报拦截", "p < 0.001 阻断", COR))
    L.append(kpi(409, 690, 340, 74, "CUPED 方差缩减", "省 35% 样本量", TEL))
    L.append(kpi(770, 690, 340, 74, "实验并发吞吐", "200+ 并行/月", IND))
    L.append(kpi(1132, 690, 340, 74, "长期 Holdout 比例", "1%–5% 基准线", SLT))
    L.append("</svg>")
    return "\n".join(L)


# 171 · Feature Store (Online/Offline Parity) x Model Drift & Auto-Retrain Loop
def gen_171() -> str:
    W, H = 1520, 796
    L = header(W, H, "特征平台（Online/Offline 一致性）× 模型漂移与自动重训闭环",
               "流批双路特征写入 → Point-in-Time 离线训练 & 毫秒在线推理 → 漂移告警与 Shadow 自动回训", "DATA-MLOPS LOOP · #171")
    # Sources
    L.append(card(48, 174, 210, 96, "实时事件流", "Kafka / Flink", "秒级行为特征", TEL))
    L.append(card(48, 314, 210, 96, "离线数仓表", "Iceberg / Spark", "T+1 画像统计", IND))

    # Unified Feature Store
    L.append(f'<rect x="308" y="140" width="380" height="310" rx="12" fill="{T["canvas"]}" stroke="{IND}" stroke-width="1.8"/>')
    L.append(f'<text x="330" y="172" font-family="{FONT}" font-size="14" font-weight="700" fill="{IND}">Unified Feature Store（单一定义）</text>')
    L.append(card(330, 194, 336, 102, "Online Store (Redis / Dynamo)", "P99 < 5ms 点查读取", "服务在线推理特征向量", TEL))
    L.append(card(330, 322, 336, 102, "Offline Store (Iceberg / Parquet)", "Point-in-Time Time Travel Join", "严格防止未来特征穿越泄漏", IND))
    L.append(arrow_h(258, 330, 222, TEL, 1.8, 6))
    L.append(arrow_h(258, 330, 362, IND, 1.8, 6))

    # Serving & Training paths
    L.append(card(748, 180, 310, 114, "在线推理服务 (Serving)", "Triton / TorchServe", "输出预测分数 + Shadow 对比", TEL))
    L.append(card(748, 328, 310, 114, "离线训练与评测 (Training)", "Feature + Label 对齐", "AUC / LogLoss 达标门禁", IND))
    L.append(arrow_h(666, 748, 240, TEL, 2.0, 6))
    L.append(arrow_h(666, 748, 380, IND, 2.0, 6))

    # Model Registry
    L.append(card(1118, 254, 354, 114, "Model Registry & 金丝雀发布", "版本签名 · 特征契约锁定", "达标自动晋升 Production", PLM))
    L.append(arrow_h(1058, 1118, 286, PLM, 1.8, 6))
    L.append(arrow_h(1058, 1118, 336, PLM, 1.8, 6))

    # Feedback Loop Bottom: Drift Monitoring -> Auto Retrain
    L.append(f'<rect x="48" y="494" width="1424" height="176" rx="12" fill="{COR_BG}" stroke="{COR}" stroke-width="1.6"/>')
    L.append(f'<text x="72" y="528" font-family="{FONT}" font-size="14" font-weight="700" fill="{COR}">闭环：在线漂移检测 → 根因归类 → 自动触发重训（Closed-Loop MLOps）</text>')
    loops = [
        (72, "1. 训练/推理一致性校验", "Online vs Offline Skew 监控", AMB),
        (416, "2. 分布漂移检测", "PSI / KS 检验 > 0.2 告警", COR),
        (760, "3. 概念漂移 (标签回流)", "延迟转化率 / 真实点击校准", PLM),
        (1104, "4. 自动重训编排", "Airflow/Kubeflow -> Shadow 验收", TEL),
    ]
    for i, (lx, lt, ls, lc) in enumerate(loops):
        L.append(card(lx, 548, 316, 94, lt, ls, "", lc))
        if i < len(loops) - 1:
            L.append(arrow_h(lx + 316, lx + 344, 595, lc, 2.0, 6))

    # Return arrow from loop back to Training
    L.append(f'<polyline points="1262,494 1262,468 903,468 903,446" fill="none" stroke="{COR}" stroke-width="2.0" stroke-dasharray="6,4"/>')
    L.append(arrow_v(903, 456, 442, COR, 2.0, 6))

    L.append(kpi(48, 690, 340, 74, "Online Feature P99", "< 5ms", TEL))
    L.append(kpi(409, 690, 340, 74, "Train-Serve Skew", "< 0.5%", IND))
    L.append(kpi(770, 690, 340, 74, "PSI 漂移阈值", "> 0.20 触发", COR))
    L.append(kpi(1132, 690, 340, 74, "自动回训周期", "T+0 实时 / 周更", PLM))
    L.append("</svg>")
    return "\n".join(L)


# 172 · Modern Full-Stack Rendering Spectrum & Local-First Sync
def gen_172() -> str:
    W, H = 1520, 860
    L = header(W, H, "现代全栈渲染光谱与端-边-云同步架构（CSR/SSR/ISR/RSC × Local-First）",
               "上半区 5 种渲染模式 TTFB / INP / SEO 权衡光谱 · 下半区 Edge BFF + 离线优先乐观更新与冲突同步", "FRONTEND ARCH · #172")
    # Top spectrum table
    L.append(f'<rect x="48" y="132" width="1424" height="320" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">A. 渲染模式权衡光谱（从客户端重渲染 → 服务端流式组件）</text>')
    modes = [
        (72, "CSR", "单页应用 (SPA)", "TTFB 快 · 首屏慢", "SEO 弱 · 后台系统首选", SLT),
        (348, "SSG", "静态预生成", "TTFB 极快 (CDN)", "实时性差 · 文档/博客", TEL),
        (624, "ISR", "增量静态再生", "高命中 + 分钟级刷新", "兼顾速度与更新", IND),
        (900, "SSR", "动态服务端渲染", "SEO 强 · 需水合", "服务器算力开销高", AMB),
        (1176, "RSC", "React Server Comp.", "零 JS 传输流式渲染", "交互与数据最优平衡", PLM),
    ]
    for i, (mx, mc, mn, m1, m2, col) in enumerate(modes):
        L.append(f'<rect x="{mx}" y="188" width="252" height="236" rx="10" fill="{T["surface"]}" stroke="{col}" stroke-width="1.6"/>')
        L.append(f'<rect x="{mx}" y="188" width="252" height="46" rx="10" fill="{col}"/>')
        L.append(f'<rect x="{mx}" y="218" width="252" height="16" fill="{col}"/>')
        L.append(f'<text x="{mx+126}" y="218" font-family="{FONT}" font-size="16" font-weight="800" fill="#FFFFFF" text-anchor="middle">{mc}</text>')
        L.append(f'<text x="{mx+126}" y="264" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{T["ink"]}" text-anchor="middle">{esc(mn)}</text>')
        L.append(f'<text x="{mx+126}" y="308" font-family="{FONT}" font-size="11.5" fill="{T["ink_secondary"]}" text-anchor="middle">{esc(m1)}</text>')
        L.append(f'<text x="{mx+126}" y="344" font-family="{FONT}" font-size="11" fill="{T["ink_muted"]}" text-anchor="middle">{esc(m2)}</text>')
        if i < len(modes) - 1:
            L.append(arrow_h(mx + 252, mx + 276, 306, col, 1.8, 5.5))

    # Bottom: Local-First Sync & Edge BFF
    L.append(f'<rect x="48" y="480" width="1424" height="336" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="512" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">B. 端-边-云协同：Local-First 乐观更新 × CRDT 冲突解决 × Edge BFF</text>')
    sync_cards = [
        (72, "1. Client Local Store", "IndexedDB / SQLite WASM", "0ms 乐观 UI 更新", TEL),
        (416, "2. Sync Engine (Delta)", "CRDT / OT 操作日志", "断网缓存 · 指数退避重传", IND),
        (760, "3. Edge BFF Gateway", "CDN Worker 就近聚合", "流式 SSE / 鉴权裁剪", AMB),
        (1104, "4. Cloud Source of Truth", "Postgres / Replicache", "多端一致性广播下推", PLM),
    ]
    for i, (sx, st, s1, s2, sc) in enumerate(sync_cards):
        L.append(card(sx, 540, 316, 126, st, s1, s2, sc))
        if i < len(sync_cards) - 1:
            L.append(arrow_h(sx + 316, sx + 344, 603, sc, 2.0, 6))
    L.append(f'<rect x="72" y="700" width="1376" height="86" rx="10" fill="{T["slate"]}"/>')
    L.append(f'<text x="760" y="736" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">性能北极星：LCP ≤ 1.8s（服务端/边缘首字节） · INP ≤ 100ms（主线程不阻塞） · 交互延迟 0ms（本地乐观写入）</text>')
    L.append(f'<text x="760" y="766" font-family="{FONT}" font-size="11.5" fill="#CBD5E1" text-anchor="middle">选型口诀：强 SEO 内容页走 ISR/RSC · 实时协作工具走 Local-First + CRDT · 内部重表单走 CSR</text>')
    L.append("</svg>")
    return "\n".join(L)


# 173 · SaaS / AI Hybrid Pricing Packaging x Revenue Bowtie
def gen_173() -> str:
    W, H = 1520, 860
    L = header(W, H, "SaaS / AI 混合定价包装架构 × 收入领结模型（Seat+Token × Bowtie）",
               "Good-Better-Best 席位/用量混合定价 · Winning-by-Design 左获客-中激活-右留存增购领结", "MARKET-PRODUCT · #173")
    # Top: Pricing Packaging Tiers
    L.append(f'<text x="48" y="142" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">A. Good-Better-Best 混合定价（Base Seat + AI Usage Credits）</text>')
    tiers = [
        (48, "Starter · 免费/自助 PLG", "$0 / $19 seat", "每月含 500 AI Credits", "触发升级：团队协作 / SSO", SLT),
        (414, "Pro · 成长主力档 ★", "$49 / seat / 月", "含 5,000 Credits · 超额按量", "触发升级：审计日志 / 私有模型", IND),
        (780, "Business · 跨部门协作", "$99 / seat / 月", "共享 Token 池 · 高优先级队列", "触发升级：SLA / 专属 VPC", TEL),
        (1146, "Enterprise · 定制年框", "年付 $100K+ 阶梯", "无限席位或承诺消费包 + FDE", "指标：NDR > 125% · 长期锁约", PLM),
    ]
    for tx, tt, tp, t1, t2, tc in tiers:
        L.append(f'<rect x="{tx}" y="158" width="326" height="196" rx="10" fill="{T["surface"]}" stroke="{tc}" stroke-width="{"2.2" if tc==IND else "1.4"}"/>')
        L.append(f'<rect x="{tx}" y="158" width="326" height="40" rx="10" fill="{tc}"/>')
        L.append(f'<rect x="{tx}" y="182" width="326" height="16" fill="{tc}"/>')
        L.append(f'<text x="{tx+16}" y="184" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#FFFFFF">{esc(tt)}</text>')
        L.append(f'<text x="{tx+16}" y="238" font-family="{FONT}" font-size="22" font-weight="800" fill="{T["ink"]}">{esc(tp)}</text>')
        L.append(f'<text x="{tx+16}" y="274" font-family="{FONT}" font-size="11.5" fill="{T["ink_secondary"]}">{esc(t1)}</text>')
        L.append(f'<text x="{tx+16}" y="308" font-family="{FONT}" font-size="11" font-weight="600" fill="{tc}">{esc(t2)}</text>')

    # Bottom: Revenue Bowtie SVG
    L.append(f'<rect x="48" y="384" width="1424" height="432" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="418" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">B. Winning-by-Design 收入领结模型（打破“只盯成交、忽视留存复购”的漏斗思维）</text>')
    # Left triangle (Acquisition)
    L.append(f'<polygon points="90,460 720,580 720,620 90,740" fill="{IND_BG}" stroke="{IND}" stroke-width="2"/>')
    # Right triangle (Retention & Expansion)
    L.append(f'<polygon points="1430,450 800,580 800,620 1430,750" fill="{TEL_BG}" stroke="{TEL}" stroke-width="2"/>')
    # Center knot
    L.append(f'<rect x="700" y="544" width="120" height="112" rx="14" fill="{T["slate"]}"/>')
    L.append(f'<text x="760" y="594" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">COMMIT</text>')
    L.append(f'<text x="760" y="618" font-family="{FONT}" font-size="10.5" fill="#93C5FD" text-anchor="middle">首单签约</text>')

    for lx, l1, l2 in [(160, "Awareness", "市场线索"), (340, "Education", "价值验证"), (520, "Selection", "POC/商务")]:
        L.append(f'<text x="{lx}" y="594" font-family="{FONT}" font-size="13" font-weight="700" fill="{IND}" text-anchor="middle">{l1}</text>')
        L.append(f'<text x="{lx}" y="618" font-family="{FONT}" font-size="11" fill="{T["ink_secondary"]}" text-anchor="middle">{l2}</text>')
    for rx, r1, r2 in [(990, "Onboard", "首次价值"), (1170, "Adoption", "持续活跃"), (1345, "Expansion", "增购 / NDR")]:
        L.append(f'<text x="{rx}" y="594" font-family="{FONT}" font-size="13" font-weight="700" fill="{TEL}" text-anchor="middle">{r1}</text>')
        L.append(f'<text x="{rx}" y="618" font-family="{FONT}" font-size="11" fill="{T["ink_secondary"]}" text-anchor="middle">{r2}</text>')

    L.append(f'<text x="760" y="790" font-family="{FONT}" font-size="12" font-weight="700" fill="{T["ink_secondary"]}" text-anchor="middle">AI 产品关键洞察：Token 变动成本抬高 COGS，右侧 Expansion 必须同时盯 Seat 渗透率 × 毛利率 ≥ 65% × NDR ≥ 120%</text>')
    L.append("</svg>")
    return "\n".join(L)


# 174 · CFO P&L Sankey Flow & Margin Sensitivity (Rule of 40)
def gen_174() -> str:
    W, H = 1520, 796
    L = header(W, H, "高管损益表（P&L）桑基流与毛利敏感度拆解（Rule of 40）",
               "参考 App Economy Insights 爆款财报图型：总收入 → COGS / 毛利 → R&D / S&M / G&A → 营业利润与 FCF", "STRATEGY FIN · #174")
    # Simplified crisp geometric Sankey bands (polygons — 100% Feishu safe, zero opacity)
    L.append(f'<rect x="48" y="132" width="1020" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">A. 年度损益表（P&amp;L）资金流向图（示例：$100M ARR）</text>')

    # Col 1: Total Revenue ($100M)
    L.append(f'<rect x="90" y="210" width="54" height="390" rx="6" fill="{IND}"/>')
    L.append(f'<text x="117" y="198" font-family="{FONT}" font-size="12.5" font-weight="800" fill="{IND}" text-anchor="middle">总收入</text>')
    L.append(f'<text x="117" y="410" font-family="{FONT}" font-size="14" font-weight="800" fill="#FFFFFF" text-anchor="middle">$100M</text>')

    # Flows Col1 -> Col2: Gross Profit $72M (top), COGS $28M (bottom)
    L.append(f'<polygon points="144,210 380,210 380,490 144,490" fill="{TEL_BG}"/>')
    L.append(f'<polygon points="144,490 380,520 380,628 144,600" fill="{COR_BG}"/>')

    L.append(f'<rect x="380" y="210" width="54" height="280" rx="6" fill="{TEL}"/>')
    L.append(f'<text x="407" y="198" font-family="{FONT}" font-size="12.5" font-weight="800" fill="{TEL}" text-anchor="middle">毛利 72%</text>')
    L.append(f'<text x="407" y="356" font-family="{FONT}" font-size="13.5" font-weight="800" fill="#FFFFFF" text-anchor="middle">$72M</text>')

    L.append(f'<rect x="380" y="520" width="54" height="108" rx="6" fill="{COR}"/>')
    L.append(f'<text x="407" y="646" font-family="{FONT}" font-size="12" font-weight="700" fill="{COR}" text-anchor="middle">COGS $28M</text>')

    # Flows Col2 -> Col3: OpProfit $18M, R&D $24M, S&M $22M, G&A $8M
    L.append(f'<polygon points="434,210 700,200 700,270 434,280" fill="{IND_BG}"/>')
    L.append(f'<polygon points="434,280 700,295 700,389 434,374" fill="{PLM_BG}"/>')
    L.append(f'<polygon points="434,374 700,414 700,500 434,460" fill="{AMB_BG}"/>')
    L.append(f'<polygon points="434,460 700,525 700,565 434,490" fill="{SLT_BG}"/>')

    outs = [
        (200, 70, IND, "营业利润 (EBIT)", "$18M · 18%"),
        (295, 94, PLM, "R&D 研发投入", "$24M · 24%"),
        (414, 86, AMB, "S&M 销售市场", "$22M · 22%"),
        (525, 40, SLT, "G&A 行政管理", "$8M · 8%"),
    ]
    for oy, oh, oc, ol, ov in outs:
        L.append(f'<rect x="700" y="{oy}" width="54" height="{oh}" rx="6" fill="{oc}"/>')
        L.append(f'<text x="770" y="{oy+oh//2-2}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{T["ink"]}">{esc(ol)}</text>')
        L.append(f'<text x="770" y="{oy+oh//2+16}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{oc}">{esc(ov)}</text>')

    # Right column: Margin Sensitivity & Rule of 40
    L.append(f'<rect x="1096" y="132" width="376" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="1120" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">B. AI 毛利敏感度与 Rule of 40</text>')
    L.append(card(1120, 190, 328, 108, "COGS 拆解（$28M）", "大模型 Token / GPU 算力：$16M", "云基础 / 支持 / 支付通道：$12M", COR, COR_BG, COR))
    L.append(card(1120, 318, 328, 108, "提毛利杠杆（+6 pct）", "1. 大小模型路由：省 35% Token 费", "2. Prompt Cache 命中率 > 60%", TEL))
    L.append(card(1120, 446, 328, 108, "Rule of 40 计算卡", "YoY 增速 (28%) + FCF 利润率 (18%)", "= 46（健康优秀线 ≥ 40）", IND))
    L.append(f'<rect x="1120" y="574" width="328" height="72" rx="10" fill="{T["slate"]}"/>')
    L.append(f'<text x="1284" y="606" font-family="{FONT}" font-size="13" font-weight="700" fill="#93C5FD" text-anchor="middle">Rule of 40 = 46</text>')
    L.append(f'<text x="1284" y="630" font-family="{FONT}" font-size="11" fill="#CBD5E1" text-anchor="middle">高成长且具备正向现金流造血能力</text>')

    L.append(kpi(48, 690, 340, 74, "总收入 (ARR)", "$100M (+28%)", IND))
    L.append(kpi(409, 690, 340, 74, "综合毛利率", "72% (AI 压降前 80%)", TEL))
    L.append(kpi(770, 690, 340, 74, "AI 算力占收入比", "16%（重点优化）", COR))
    L.append(kpi(1132, 690, 340, 74, "营业利润率", "18% (FCF 正向)", PLM))
    L.append("</svg>")
    return "\n".join(L)


# 175 · McKinsey Three Horizons (H1 / H2 / H3 x 70-20-10)
def gen_175() -> str:
    W, H = 1520, 860
    L = header(W, H, "麦肯锡三地平线（H1 / H2 / H3 × 70-20-10）资本与研发组合分配图",
               "时间 × 业务价值 S 曲线叠层 · 底部 Stage-Gate 资金释放与止损退出标准矩阵", "STRATEGY · #175")
    # S-Curve canvas
    L.append(f'<rect x="48" y="132" width="1424" height="394" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<line x1="110" y1="468" x2="1420" y2="468" stroke="{T["ink_secondary"]}" stroke-width="1.8"/>')
    L.append(f'<line x1="110" y1="468" x2="110" y2="176" stroke="{T["ink_secondary"]}" stroke-width="1.8"/>')
    L.append(f'<text x="765" y="502" font-family="{FONT}" font-size="12" font-weight="700" fill="{T["ink_secondary"]}" text-anchor="middle">时间跨度（Now → +1–2Y → +3–5Y）</text>')
    L.append(f'<text x="80" y="320" font-family="{FONT}" font-size="12" font-weight="700" fill="{T["ink_secondary"]}" transform="rotate(-90 80 320)" text-anchor="middle">收入与利润贡献</text>')

    # 3 S-curves (polyline approximation)
    L.append(f'<polyline points="120,250 280,224 480,238 680,290 920,380 1200,432" fill="none" stroke="{IND}" stroke-width="4"/>')
    L.append(f'<polyline points="300,456 480,418 680,310 920,228 1180,210 1380,224" fill="none" stroke="{TEL}" stroke-width="4"/>')
    L.append(f'<polyline points="620,464 820,446 1040,380 1220,280 1400,196" fill="none" stroke="{PLM}" stroke-width="4" stroke-dasharray="9,5"/>')

    # Labels on curves
    L.append(f'<rect x="190" y="176" width="230" height="36" rx="18" fill="{IND}"/>')
    L.append(f'<text x="305" y="199" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">H1 核心守盘 · 70% 预算</text>')
    L.append(f'<rect x="810" y="178" width="240" height="36" rx="18" fill="{TEL}"/>')
    L.append(f'<text x="930" y="201" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">H2 成长扩张 · 20% 预算</text>')
    L.append(f'<rect x="1164" y="148" width="240" height="36" rx="18" fill="{PLM}"/>')
    L.append(f'<text x="1284" y="171" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">H3 颠覆探索 · 10% 预算</text>')

    # Bottom Stage-Gate Matrix
    gates = [
        (48, "H1 · 成熟现金牛（70%）", "目标：防守市占 · 提效扩毛利", "考核：EBITDA / 留存率 / SLO", "退出：边际 ROI 连续 4 季低于基准", IND),
        (536, "H2 · 新兴增长极（20%）", "目标：验证规模化 GTM · 抢份额", "考核：ARR 增速 / LTV:CAC > 3", "退出：连续 2 季未达 PMF 止损关停", TEL),
        (1024, "H3 · 期权型创新（10%）", "目标：低成本验证未来 3–5 年命题", "考核：核心假设验证数 / 种子付费", "退出：6 个月无客户愿付钱即 Pivot", PLM),
    ]
    for gx, gt, g1, g2, g3, gc in gates:
        L.append(f'<rect x="{gx}" y="556" width="448" height="258" rx="12" fill="{T["surface"]}" stroke="{gc}" stroke-width="1.6"/>')
        L.append(f'<rect x="{gx}" y="556" width="448" height="44" rx="12" fill="{gc}"/>')
        L.append(f'<rect x="{gx}" y="584" width="448" height="16" fill="{gc}"/>')
        L.append(f'<text x="{gx+22}" y="585" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF">{esc(gt)}</text>')
        L.append(f'<text x="{gx+22}" y="644" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{T["ink"]}">{esc(g1)}</text>')
        L.append(f'<text x="{gx+22}" y="692" font-family="{FONT}" font-size="12" fill="{T["ink_secondary"]}">{esc(g2)}</text>')
        L.append(f'<rect x="{gx+22}" y="724" width="404" height="62" rx="8" fill="{COR_BG}" stroke="{COR}" stroke-width="1"/>')
        L.append(f'<text x="{gx+38}" y="760" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{COR}">{esc(g3)}</text>')
    L.append("</svg>")
    return "\n".join(L)


# 176 · CPM Critical Path Network x 5x5 Executive Risk Heatmap
def gen_176() -> str:
    W, H = 1520, 796
    L = header(W, H, "重大项目关键路径网络（CPM/PERT）× 5×5 高管风险热力阵",
               "左侧 DAG 依赖网络（红色 Float=0 关键路径）· 右侧概率×影响 5×5 风险热力矩阵与缓解责任人", "MANAGEMENT · #176")
    # Left: CPM DAG
    L.append(f'<rect x="48" y="132" width="848" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">A. CPM 关键路径网络（总工期 14 周 · 红线 Float=0 无缓冲）</text>')

    nodes = [
        ("A", 84, 344, "需求与架构冻结", "2w · F=0 ★", COR),
        ("B", 290, 210, "多租户 DB 改造", "5w · F=0 ★", COR),
        ("C", 290, 478, "前端 UI 改版", "3w · F=4w", TEL),
        ("D", 500, 210, "灰度压测与容灾", "4w · F=0 ★", COR),
        ("E", 500, 478, "帮助文档/培训", "2w · F=5w", IND),
        ("F", 706, 344, "全量切换上线", "3w · F=0 ★", COR),
    ]
    edges = [("A", "B", COR), ("A", "C", TEL), ("B", "D", COR), ("C", "E", IND), ("D", "F", COR), ("E", "F", IND)]
    nmap = {k: (x, y) for k, x, y, _, _, _ in nodes}
    for u, v, c in edges:
        x1, y1 = nmap[u][0] + 158, nmap[u][1] + 40
        x2, y2 = nmap[v][0], nmap[v][1] + 40
        L.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{"2.8" if c==COR else "1.8"}"/>')
    for k, x, y, t, sub, c in nodes:
        fill = COR_BG if c == COR else T["surface"]
        L.append(card(x, y, 158, 80, f"{k} · {t[:6]}", t[6:] if len(t) > 6 else "", sub, c, fill, c if c == COR else T["border"]))

    L.append(f'<rect x="72" y="606" width="800" height="44" rx="8" fill="{COR_BG}" stroke="{COR}" stroke-width="1.2"/>')
    L.append(f'<text x="472" y="633" font-family="{FONT}" font-size="12" font-weight="700" fill="{COR}" text-anchor="middle">关键路径：A(2w) → B(5w) → D(4w) → F(3w) = 14 周；压缩非关键路径 C/E 不会提前一天上线！</text>')

    # Right: 5x5 Risk Heatmap Matrix
    L.append(f'<rect x="920" y="132" width="552" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="944" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">B. 5×5 高管风险热力阵（概率 × 影响）</text>')
    gx0, gy0, cs = 980, 198, 76
    for r in range(5):
        for c in range(5):
            prob = 5 - r
            imp = c + 1
            score = prob * imp
            if score >= 15:
                bg = "#FECACA"
            elif score >= 8:
                bg = "#FDE68A"
            else:
                bg = "#D1FAE5"
            L.append(f'<rect x="{gx0+c*cs}" y="{gy0+r*cs}" width="{cs-4}" height="{cs-4}" rx="6" fill="{bg}" stroke="{T["surface"]}" stroke-width="1.5"/>')
    for r in range(5):
        L.append(f'<text x="{gx0-16}" y="{gy0+r*cs+42}" font-family="{FONT}" font-size="11" font-weight="700" fill="{T["ink_secondary"]}" text-anchor="end">P{5-r}</text>')
    for c in range(5):
        L.append(f'<text x="{gx0+c*cs+36}" y="{gy0+5*cs+16}" font-family="{FONT}" font-size="11" font-weight="700" fill="{T["ink_secondary"]}" text-anchor="middle">I{c+1}</text>')

    risks = [
        (4, 0, "R1", COR, "DB 锁表迁库"),
        (3, 1, "R2", COR, "第三方配额"),
        (2, 2, "R3", AMB, "跨端联调"),
        (1, 3, "R4", AMB, "权限回归"),
        (0, 4, "R5", TEL, "文档滞后"),
    ]
    for ci, ri, code, rc, _ in risks:
        cx = gx0 + ci * cs + 36
        cy = gy0 + ri * cs + 36
        L.append(f'<circle cx="{cx}" cy="{cy}" r="18" fill="{rc}"/>')
        L.append(f'<text x="{cx}" y="{cy+5}" font-family="{FONT}" font-size="11.5" font-weight="800" fill="#FFFFFF" text-anchor="middle">{code}</text>')

    L.append(f'<text x="944" y="640" font-family="{FONT}" font-size="11" font-weight="600" fill="{T["ink_secondary"]}">R1 迁库锁表（Owner: DBA）· R2 配额（Owner: Infra）每周评审</text>')

    L.append(kpi(48, 690, 340, 74, "总关键路径工期", "14 周 (Float=0)", COR))
    L.append(kpi(409, 690, 340, 74, "最大非关键缓冲", "E · 5 周 Float", IND))
    L.append(kpi(770, 690, 340, 74, "红区高危风险", "R1 / R2 (≥15分)", COR))
    L.append(kpi(1132, 690, 340, 74, "缓解预案覆盖率", "100% 实名 Owner", TEL))
    L.append("</svg>")
    return "\n".join(L)


def main():
    jobs = [
        ("165-sre-otel-trace-waterfall.svg", gen_165),
        ("166-sec-iam-oauth-oidc-rebac.svg", gen_166),
        ("167-devops-gitops-progressive-delivery.svg", gen_167),
        ("168-ai-multi-agent-context-mcp.svg", gen_168),
        ("169-ai-gpu-cluster-4d-parallelism.svg", gen_169),
        ("170-data-ab-experimentation-platform.svg", gen_170),
        ("171-mlops-feature-store-drift-loop.svg", gen_171),
        ("172-fe-rendering-spectrum-local-sync.svg", gen_172),
        ("173-prd-pricing-packaging-bowtie.svg", gen_173),
        ("174-fin-pnl-sankey-margin-bridge.svg", gen_174),
        ("175-strat-three-horizons-portfolio.svg", gen_175),
        ("176-gov-cpm-critical-path-risk-matrix.svg", gen_176),
    ]
    for fname, fn in jobs:
        svg = fn()
        p = OUT_DIR / fname
        p.write_text(svg, encoding="utf-8")
        ET.parse(p)
        print(f"OK {fname} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
