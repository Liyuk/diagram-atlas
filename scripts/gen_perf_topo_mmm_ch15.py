#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 7 Design System v2 Feishu native-editable SVG boards (#150-#156):
  150: Brendan Gregg CPU / Latency Flame Graph
  151: Heatmap Node Graph (Service Call Blast Radius)
  152: Upstream / Downstream Dependency & Lineage Topology
  153: 《人月神话》Structure - Surgical Team
  154: 《人月神话》Flow - 1/3-1/6-1/4-1/4 Schedule & 4 Man-Month Curves
  155: 《人月神话》Loop - Brooks's Law Reinforcing Loop & n(n-1)/2 Table
  156: 《人月神话》Compare - No Silver Bullet (Essential vs Accidental Complexity)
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


def gen_150_flame_graph() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "CPU / 延迟剖析火焰图（Brendan Gregg Flame Graph）",
        "自底向上还原调用栈采样占比 · 横轴是“样本占比”而非时间先后顺序 · 第一眼找最宽的平顶栈帧",
        "性能剖析招牌图",
    )

    # Read rule banner
    L.append(f'<rect x="52" y="130" width="1296" height="40" rx="8" fill="{t["amber"]["bg"]}" stroke="{t["amber"]["border"]}" stroke-width="1.2"/>')
    L.append(f'<text x="700" y="155" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["amber"]["fg"]}" text-anchor="middle">阅读法则：Y 轴 = 调用栈深度（越往上越底层）  ·  X 轴 = 按字母排序的 CPU 占比（绝不是时间轴！）  ·  平顶越宽 = Self Time 热点越大</text>')

    x0, tw, bh, gap = 52, 1296, 46, 3
    base_y = 540  # bottom stack level 0

    def frame(level, start_pct, width_pct, label, fill, fg="#111827", bold=False):
        x = x0 + tw * start_pct
        w = tw * width_pct - 2
        y = base_y - level * (bh + gap)
        fw = "700" if bold else "600"
        L.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{bh}" rx="3" fill="{fill}" stroke="#FFFFFF" stroke-width="1.5"/>')
        if w >= 72:
            L.append(f'<text x="{x+w/2:.1f}" y="{y+28:.1f}" font-family="{FONT}" font-size="11.5" font-weight="{fw}" fill="{fg}" text-anchor="middle">{esc(label)}</text>')

    # Level 0: all
    frame(0, 0.00, 1.00, "all  (100%  ·  12,480 samples)", "#1E293B", "#FFFFFF", True)
    # Level 1
    frame(1, 0.00, 0.88, "http.ServeHTTP  (88%)", "#FDE68A", "#78350F", True)
    frame(1, 0.88, 0.12, "gcBgMark (12%)", "#FED7AA", "#7C2D12", False)
    # Level 2
    frame(2, 0.00, 0.72, "router.handleCheckout  (72%)", "#FCD34D", "#78350F", True)
    frame(2, 0.72, 0.16, "authMiddleware (16%)", "#FDE68A", "#78350F", False)
    frame(2, 0.88, 0.08, "gcDrain (8%)", "#FDBA74", "#7C2D12", False)
    frame(2, 0.96, 0.04, "sys", "#FED7AA", "#7C2D12", False)
    # Level 3
    frame(3, 0.00, 0.36, "decodeOrderPayload  (36%)", "#FB923C", "#FFFFFF", True)
    frame(3, 0.36, 0.28, "repo.LoadInventory  (28%)", "#F97316", "#FFFFFF", True)
    frame(3, 0.64, 0.08, "redis (8%)", "#FDE68A", "#78350F", False)
    frame(3, 0.72, 0.10, "jwt.Verify (10%)", "#FCD34D", "#78350F", False)
    frame(3, 0.82, 0.06, "rbac", "#FDE68A", "#78350F", False)
    frame(3, 0.88, 0.08, "scanObj (8%)", "#FB923C", "#FFFFFF", False)
    # Level 4
    frame(4, 0.00, 0.34, "encoding/json.Unmarshal  (34%)", "#DC2626", "#FFFFFF", True)
    frame(4, 0.36, 0.28, "pgx.QueryRow · wait lock  (28%)", "#B91C1C", "#FFFFFF", True)
    frame(4, 0.72, 0.10, "rsa.Verify", "#FB923C", "#FFFFFF", False)
    # Level 5 (hot flat-top callout labels)
    frame(5, 0.00, 0.20, "reflect.Value (20%)", "#EF4444", "#FFFFFF", False)
    frame(5, 0.20, 0.14, "scanString (14%)", "#F87171", "#FFFFFF", False)
    frame(5, 0.36, 0.28, "syscall.read / EpollWait (28%)", "#991B1B", "#FFFFFF", True)

    # Callout badges pointing to top plateaus
    L.append(f'<rect x="132" y="218" width="246" height="32" rx="16" fill="{t["coral"]["fg"]}"/>')
    L.append(f'<text x="255" y="239" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">★ 热点 1：反射 JSON 反序列化 34%</text>')
    L.append(arrow_v(255, 250, 294, t["coral"]["fg"], sw=2))

    L.append(f'<rect x="576" y="218" width="258" height="32" rx="16" fill="#991B1B"/>')
    L.append(f'<text x="705" y="239" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">★ 热点 2：DB 行锁等待/IO 28%</text>')
    L.append(arrow_v(705, 250, 294, "#991B1B", sw=2))

    # Bottom 3 Action Cards
    cards = [
        ("优化动作 1 · 干掉热点 1", "将 encoding/json 替换为 sonic / easyjson\n或预编译 Protobuf，CPU 预计直降 -26%", t["coral"]),
        ("优化动作 2 · 干掉热点 2", "引入 Redis 本地 L1 缓存热点库存键，\n消除 pgx.QueryRow 锁竞争等待", t["amber"]),
        ("进阶技巧 · 差分火焰图 (Diff)", "上线前后采样相减：红=耗时变多回归、\n蓝=优化变快，一眼验收 PR 性能收益", t["indigo"]),
    ]
    cw, cg = 414, 27
    for i, (ct, cd, acc) in enumerate(cards):
        cx = 52 + i * (cw + cg)
        L.append(f'<rect x="{cx}" y="616" width="{cw}" height="142" rx="12" fill="{t["canvas"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="{cx}" y="616" width="6" height="142" rx="3" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{cx+22}" y="652" font-family="{FONT}" font-size="14" font-weight="700" fill="{acc["fg"]}">{esc(ct)}</text>')
        for li, ln in enumerate(cd.split("\n")):
            L.append(f'<text x="{cx+22}" y="{686+li*26}" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}">{esc(ln)}</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_151_heatmap_topo() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "服务调用热力节点拓扑图（Heatmap Node Graph）",
        "节点大小 = QPS 流量规模 · 节点颜色 = P99/错误率热力等级 · 连线粗细 = RPS · 一眼定位级联故障源头",
        "可观测 / 拓扑招牌图",
    )

    # Background canvas frame
    L.append(f'<rect x="52" y="136" width="1296" height="510" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')

    def node(cx, cy, r, name, metric, fill, stroke, txt_col="#FFFFFF"):
        L.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="4"/>')
        L.append(f'<text x="{cx}" y="{cy-4}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{txt_col}" text-anchor="middle">{esc(name)}</text>')
        L.append(f'<text x="{cx}" y="{cy+16}" font-family="{FONT}" font-size="10.5" fill="{txt_col}" text-anchor="middle">{esc(metric)}</text>')

    def edge(x1, y1, x2, y2, w, col, lbl=""):
        L.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}"/>')
        if lbl:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            L.append(f'<rect x="{mx-40}" y="{my-12}" width="80" height="20" rx="10" fill="#FFFFFF" stroke="{col}" stroke-width="1"/>')
            L.append(f'<text x="{mx}" y="{my+2}" font-family="{FONT}" font-size="9.5" font-weight="700" fill="{col}" text-anchor="middle">{lbl}</text>')

    # Draw edges first (behind nodes)
    edge(210, 386, 480, 236, 3.0, "#0F8A6C", "18K RPS")
    edge(210, 386, 480, 396, 6.0, "#EA580C", "42K RPS")
    edge(210, 386, 480, 550, 2.5, "#0F8A6C", "14K RPS")

    edge(480, 236, 820, 212, 2.5, "#0F8A6C", "12K RPS")
    edge(480, 396, 820, 396, 6.5, "#DC2626", "38K RPS")
    edge(480, 396, 820, 540, 3.0, "#0F8A6C", "19K RPS")
    edge(480, 550, 820, 540, 2.0, "#0F8A6C", "")

    edge(820, 396, 1140, 396, 7.0, "#DC2626", "BLOCKED")
    edge(820, 212, 1140, 224, 2.5, "#0F8A6C", "Redis")
    edge(820, 540, 1140, 556, 2.0, "#0F8A6C", "Kafka")

    # Nodes
    node(210, 386, 62, "API Gateway", "74K QPS · 340ms", "#D97706", "#FDE68A")
    node(480, 236, 48, "Auth Svc", "18K · 12ms", "#0F8A6C", "#A7F3D0")
    node(480, 396, 64, "Order Svc", "42K · Err 4.8%", "#EA580C", "#FED7AA")
    node(480, 550, 46, "Catalog", "14K · 19ms", "#0F8A6C", "#A7F3D0")

    node(820, 212, 46, "Session", "12K · 4ms", "#0F8A6C", "#A7F3D0")
    node(820, 396, 58, "Inventory", "38K · Err 12%", "#DC2626", "#FECACA")
    node(820, 540, 48, "Payment", "19K · 62ms", "#0F8A6C", "#A7F3D0")

    node(1140, 224, 42, "Redis L2", "Hit 98%", "#0F8A6C", "#A7F3D0")
    node(1140, 396, 66, "★ Inv DB", "P99 1.8s 熔断", "#991B1B", "#FCA5A5")
    node(1140, 556, 44, "Event Bus", "Lag 0.4s", "#0F8A6C", "#A7F3D0")

    # Bottom Heat Legend & Root Cause Callout
    L.append(f'<rect x="52" y="668" width="600" height="92" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="76" y="700" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}">热力等级色阶（4 阶健康度）</text>')
    scales = [("#0F8A6C", "健康 (&lt;50ms)"), ("#D97706", "亚健康 (&gt;300ms)"), ("#EA580C", "告警 (Err&gt;1%)"), ("#991B1B", "过载/熔断")]
    for i, (col, lbl) in enumerate(scales):
        sx = 76 + i * 140
        L.append(f'<circle cx="{sx+10}" cy="730" r="9" fill="{col}"/>')
        L.append(f'<text x="{sx+26}" y="735" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{t["ink_secondary"]}">{lbl}</text>')

    L.append(f'<rect x="676" y="668" width="672" height="92" rx="12" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["fg"]}" stroke-width="1.5"/>')
    L.append(f'<text x="702" y="702" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["coral"]["fg"]}">根因传导诊断（红 → 橙 → 黄）：</text>')
    L.append(f'<text x="702" y="734" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}">Inv DB 慢查询锁表 (1.8s) 拖垮 Inventory → Order 线程池打满 → 反向污染 API Gateway 延迟。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_152_lineage_topo() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "上下游血缘与变更影响面拓扑图（Upstream / Downstream Lineage）",
        "以核心服务/数据表为锚点展开 2 跳上下游：左侧标明“强/弱依赖”，右侧标明“爆炸半径影响分级”",
        "拓扑 / 血缘招牌图",
    )

    # Column zone backgrounds
    zones = [
        (52, 344, "上游依赖 UPSTREAM（输入源）", t["indigo"]),
        (424, 552, "焦点核心对象 FOCUS NODE", t["navy"]),
        (1004, 344, "下游消费者 DOWNSTREAM（影响面）", t["teal"]),
    ]
    for zx, zw, zt, acc in zones:
        col = acc["fg"] if isinstance(acc, dict) else acc
        bg = acc["bg"] if isinstance(acc, dict) else "#F1F5F9"
        L.append(f'<rect x="{zx}" y="136" width="{zw}" height="568" rx="12" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        L.append(f'<text x="{zx+zw/2}" y="168" font-family="{FONT}" font-size="13" font-weight="700" fill="{col}" text-anchor="middle">{zt}</text>')

    # Center Focus Node
    L.append(f'<rect x="524" y="346" width="352" height="148" rx="14" fill="{t["navy"]}"/>')
    L.append(f'<text x="700" y="394" font-family="{FONT}" font-size="12" font-weight="600" fill="#93C5FD" text-anchor="middle">★ 变更评审锚点（CORE）</text>')
    L.append(f'<text x="700" y="428" font-family="{FONT}" font-size="22" font-weight="700" fill="#FFFFFF" text-anchor="middle">order_core（订单中心）</text>')
    L.append(f'<text x="700" y="460" font-family="{FONT}" font-size="11.5" fill="#CBD5E1" text-anchor="middle">owner: trade-team  ·  SLA 99.99%  ·  Tier-0</text>')

    # Upstream nodes
    ups = [
        (210, "支付网关 Payment Core", "强依赖（同步 gRPC）", True, t["coral"]),
        (322, "库存服务 Inventory Svc", "强依赖（分布式锁）", True, t["coral"]),
        (434, "用户中心 User Profile", "弱依赖（本地缓存兜底）", False, t["indigo"]),
        (546, "风控引擎 Fraud Scorer", "弱依赖（超时默认放行）", False, t["amber"]),
    ]
    for uy, ut, ud, strong, acc in ups:
        L.append(f'<rect x="80" y="{uy}" width="288" height="82" rx="10" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="{1.8 if strong else 1.4}"{"" if strong else " stroke-dasharray=\"5,3\""}/>')
        L.append(f'<text x="100" y="{uy+34}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}">{esc(ut)}</text>')
        L.append(f'<text x="100" y="{uy+58}" font-family="{FONT}" font-size="11" font-weight="600" fill="{acc["fg"]}">{esc(ud)}</text>')
        dash = "" if strong else ' stroke-dasharray="5,3"'
        L.append(f'<polyline points="368,{uy+41} 472,{uy+41} 472,420 524,420" fill="none" stroke="{acc["fg"]}" stroke-width="{2.2 if strong else 1.5}"{dash}/>')
        L.append(arrow_h(512, 524, 420, acc["fg"], sw=2, size=6))

    # Downstream nodes
    downs = [
        (196, "履约与通知中心", "P0 · 核心阻断", t["coral"]),
        (296, "财务清结算台账", "P0 · 账平强一致", t["coral"]),
        (396, "实时监控大盘", "P1 · 延迟容忍 &lt;1m", t["amber"]),
        (496, "推荐特征管道", "P2 · 离线异步消费", t["teal"]),
        (596, "客服工单检索", "P2 · 最终一致", t["teal"]),
    ]
    for dy, dt, dr, acc in downs:
        L.append(f'<rect x="1032" y="{dy}" width="288" height="76" rx="10" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.6"/>')
        L.append(f'<text x="1052" y="{dy+34}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}">{esc(dt)}</text>')
        L.append(f'<rect x="1190" y="{dy+22}" width="114" height="24" rx="12" fill="{acc["bg"]}"/>')
        L.append(f'<text x="1247" y="{dy+38}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{dr}</text>')
        L.append(f'<polyline points="876,420 946,420 946,{dy+38} 1032,{dy+38}" fill="none" stroke="{acc["fg"]}" stroke-width="1.8"/>')
        L.append(arrow_h(1020, 1032, dy + 38, acc["fg"], sw=1.8, size=6))

    L.append(f'<rect x="52" y="724" width="1296" height="44" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="751" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">变更评审 SOP：改字段/接口前必拉此图——实线代表故障必炸，虚线验证降级预案；提前通知全部 P0/P1 下游 Owner 签字。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_153_mmm_surgical() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《人月神话》外科手术队伍组织模型（Structure · 概念完整性）",
        "Fred Brooks 经典组织设计 · 用 1 位主刀架构师守住设计灵魂，周围配专职辅助角色放大 10× 杠杆",
        "一书四图 · 人月神话 1/4",
    )

    # Left: Surgical Team Hub-and-Spoke
    L.append(f'<rect x="52" y="136" width="816" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="460" y="170" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">A. 外科手术队伍（Surgical Team · 围绕主刀运转）</text>')

    cx, cy = 460, 428
    roles = [
        (460, 240, "Co-pilot 副手", "设计备胎与审查伙伴", t["indigo"]),
        (710, 326, "Administrator 行政", "预算 / 人事 / 排期", t["slate_a"]),
        (710, 526, "Editor 技术编辑", "文档清晰与对外一致", t["teal"]),
        (460, 620, "Toolsmith 工具匠", "专造脚手架/自动化", t["amber"]),
        (210, 526, "Tester 测试专家", "用例与破坏性回归", t["coral"]),
        (210, 326, "Language Lawyer", "底层疑难与规范顾问", t["plum"]),
    ]
    for rx, ry, rt, rd, acc in roles:
        L.append(f'<line x1="{cx}" y1="{cy}" x2="{rx}" y2="{ry}" stroke="{acc["border"]}" stroke-width="2" stroke-dasharray="5,3"/>')
        L.append(f'<rect x="{rx-106}" y="{ry-36}" width="212" height="72" rx="10" fill="{t["surface"]}" stroke="{acc["fg"]}" stroke-width="1.5"/>')
        L.append(f'<text x="{rx}" y="{ry-4}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{rt}</text>')
        L.append(f'<text x="{rx}" y="{ry+18}" font-family="{FONT}" font-size="10.5" fill="{t["ink_muted"]}" text-anchor="middle">{rd}</text>')

    # Center Chief Programmer
    L.append(f'<circle cx="{cx}" cy="{cy}" r="82" fill="{t["navy"]}" stroke="#FFFFFF" stroke-width="4"/>')
    L.append(f'<text x="{cx}" y="{cy-12}" font-family="{FONT}" font-size="15" font-weight="700" fill="#FFFFFF" text-anchor="middle">Chief Programmer</text>')
    L.append(f'<text x="{cx}" y="{cy+12}" font-family="{FONT}" font-size="13" font-weight="600" fill="#93C5FD" text-anchor="middle">主刀架构师</text>')
    L.append(f'<text x="{cx}" y="{cy+34}" font-family="{FONT}" font-size="10.5" fill="#CBD5E1" text-anchor="middle">守住概念完整性</text>')

    # Right: Contrast vs Flat Committee
    L.append(f'<rect x="896" y="136" width="452" height="580" rx="12" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["border"]}" stroke-width="1.5"/>')
    L.append(f'<text x="1122" y="170" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">B. 对比：10 人扁平委员会</text>')
    for i, (k, v) in enumerate([
        ("沟通边数量", "n(n-1)/2 = 45 条全互联边"),
        ("设计一致性", "折中妥协拼凑 · 风格割裂"),
        ("决策速度", "无穷无尽的对齐会议内耗"),
        ("AI 时代映射", "1 位 Staff 工程师 + AI Copilot/Agents\n正好复刻了“外科手术队”杠杆！"),
    ]):
        ky = 216 + i * 116
        L.append(f'<rect x="924" y="{ky}" width="396" height="94" rx="10" fill="{t["surface"]}" stroke="{t["coral"]["border"] if i<3 else t["indigo"]["fg"]}" stroke-width="{1.2 if i<3 else 2}"/>')
        L.append(f'<text x="944" y="{ky+30}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["coral"]["fg"] if i<3 else t["indigo"]["fg"]}">{k}</text>')
        for li, ln in enumerate(v.split("\n")):
            L.append(f'<text x="944" y="{ky+58+li*22}" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["ink"]}">{esc(ln)}</text>')

    L.append(f'<rect x="52" y="736" width="1296" height="40" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="761" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">核心洞见：系统最怕“人人都有架构设计权”导致概念撕裂；最好的软件往往源于极少数大脑的清晰蓝图。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_154_mmm_curves() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《人月神话》1/3-1/6-1/4-1/4 排期法则 × 四类人月曲线（Flow）",
        "经验排期：编码只占 1/6，整整一半时间花在测试与联调；以及为什么“人”和“月”绝大多数时候不能互换",
        "一书四图 · 人月神话 2/4",
    )

    # Top schedule comparison bars
    L.append(f'<text x="52" y="148" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["ink"]}">A. Brooks 黄金排期占比 vs 常见拍脑袋错觉</text>')
    bar_x, bar_w = 52, 1296
    # Brooks bar
    segs = [("1/3 计划与架构设计 (33%)", 0.333, t["indigo"]["fg"]), ("1/6 编码 (17%)", 0.167, t["teal"]["fg"]), ("1/4 单元测试 (25%)", 0.25, t["amber"]["fg"]), ("1/4 系统联调测试 (25%)", 0.25, t["coral"]["fg"])]
    cx = bar_x
    for lbl, frac, col in segs:
        w = bar_w * frac
        L.append(f'<rect x="{cx}" y="168" width="{w-3}" height="64" rx="8" fill="{col}"/>')
        L.append(f'<text x="{cx+w/2}" y="205" font-family="{FONT}" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">{lbl}</text>')
        cx += w

    # Naive bar
    L.append(f'<text x="52" y="264" font-family="{FONT}" font-size="12" fill="{t["ink_muted"]}">常见错觉（导致必延期）：</text>')
    cx = bar_x
    for lbl, frac, col in [("需求 15%", 0.15, "#94A3B8"), ("盲目提前编码 60%", 0.60, "#CBD5E1"), ("草草联调 15%", 0.15, "#F87171"), ("救火 10%", 0.10, "#DC2626")]:
        w = bar_w * frac
        L.append(f'<rect x="{cx}" y="274" width="{w-3}" height="38" rx="6" fill="{col}"/>')
        L.append(f'<text x="{cx+w/2}" y="298" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#0F172A" text-anchor="middle">{lbl}</text>')
        cx += w

    # Bottom 4 Man-Month Curves
    L.append(f'<text x="52" y="366" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["ink"]}">B. 四类任务的「人数 (X) × 交付月数 (Y)」曲线</text>')
    charts = [
        ("1. 可完全并行任务", "例：批量刷数据/独立切图", t["teal"], [(0.1,0.1),(0.25,0.28),(0.5,0.52),(0.75,0.72),(0.92,0.84)], "人数加倍 → 工期减半"),
        ("2. 不可分割任务", "例：十月怀胎 / 关键单链", t["amber"], [(0.1,0.45),(0.92,0.45)], "人月绝不可互换"),
        ("3. 需沟通协作任务", "例：常规业务开发", t["indigo"], [(0.1,0.22),(0.35,0.62),(0.58,0.72),(0.8,0.50),(0.92,0.28)], "存在最佳人数拐点"),
        ("4. 复杂互锁任务", "例：核心架构重写", t["coral"], [(0.1,0.75),(0.35,0.62),(0.6,0.40),(0.92,0.10)], "越加人反而交付越晚"),
    ]
    cw, cg = 309, 20
    for i, (ct, cs, acc, pts, note) in enumerate(charts):
        px = 52 + i * (cw + cg)
        py, ph = 390, 316
        L.append(f'<rect x="{px}" y="{py}" width="{cw}" height="{ph}" rx="12" fill="{t["canvas"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<text x="{px+18}" y="{py+30}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{acc["fg"]}">{ct}</text>')
        L.append(f'<text x="{px+18}" y="{py+52}" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}">{cs}</text>')
        gx, gy, gw, gh = px + 24, py + 72, cw - 48, 184
        L.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="6" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>')
        poly = " ".join(f"{gx+x*gw:.1f},{gy+(1-y)*gh:.1f}" for x, y in pts)
        L.append(f'<polyline points="{poly}" fill="none" stroke="{acc["fg"]}" stroke-width="3.2" stroke-linecap="round"/>')
        L.append(f'<rect x="{px+18}" y="{py+268}" width="{cw-36}" height="32" rx="8" fill="{acc["bg"]}"/>')
        L.append(f'<text x="{px+cw/2}" y="{py+289}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{note}</text>')

    L.append(f'<rect x="52" y="730" width="1296" height="44" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="757" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">名言：“九个孕妇不可能在一个月内生出一个孩子。”——在写排期表前先判断该任务属于哪一条曲线。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_155_brooks_loop() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《人月神话》布鲁克斯定律恶性闭环（Loop · 沟通路径爆炸）",
        "Brooks's Law：“向进度落后的项目中增加人手，只会使它更加落后”",
        "一书四图 · 人月神话 3/4",
    )

    # Left: Reinforcing Loop
    L.append(f'<rect x="52" y="136" width="760" height="580" rx="12" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["border"]}" stroke-width="1.5"/>')
    L.append(f'<text x="432" y="170" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">A. 布鲁克斯定律正反馈恶性循环（R）</text>')
    cx, cy, r = 432, 434, 152
    L.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" stroke="{t["coral"]["border"]}" stroke-width="2" stroke-dasharray="7,4"/>')
    L.append(f'<text x="{cx}" y="{cy-4}" font-family="{FONT}" font-size="28" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">R</text>')
    L.append(f'<text x="{cx}" y="{cy+22}" font-family="{FONT}" font-size="12" fill="{t["ink_muted"]}" text-anchor="middle">越加越慢</text>')

    nodes = [
        (cx, cy - r, "1. 项目进度延期", "老板焦虑施压保节点"),
        (cx + 188, cy, "2. 紧急增派新人", "试图靠人头填坑"),
        (cx, cy + r, "3. 培训损耗 + 沟通爆炸", "老手停工带人 · n(n-1)/2"),
        (cx - 188, cy, "4. 短期净产出骤降", "合并冲突与返工激增"),
    ]
    for nx, ny, nt, nd in nodes:
        L.append(f'<rect x="{nx-124}" y="{ny-40}" width="248" height="80" rx="10" fill="{t["surface"]}" stroke="{t["coral"]["fg"]}" stroke-width="1.8"/>')
        L.append(f'<text x="{nx}" y="{ny-6}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">{nt}</text>')
        L.append(f'<text x="{nx}" y="{ny+18}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">{nd}</text>')

    # Right: Communication Channel Table + Remedies
    L.append(f'<rect x="840" y="136" width="508" height="270" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="868" y="170" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{t["ink"]}">B. 沟通路径爆炸公式：n(n-1)/2</text>')
    rows = [("n = 3 人", "3 条边", "极速对齐"), ("n = 5 人", "10 条边", "最佳小队"), ("n = 8 人", "28 条边", "明显变慢"), ("n = 12 人", "66 条边", "沟通瘫痪")]
    for i, (n, e, st) in enumerate(rows):
        ry = 194 + i * 48
        col = t["teal"]["fg"] if i < 2 else (t["amber"]["fg"] if i == 2 else t["coral"]["fg"])
        L.append(f'<rect x="868" y="{ry}" width="452" height="38" rx="7" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>')
        L.append(f'<text x="890" y="{ry+24}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["ink"]}">{n}</text>')
        L.append(f'<text x="1080" y="{ry+24}" font-family="{FONT}" font-size="13" font-weight="700" fill="{col}" text-anchor="middle">{e}</text>')
        L.append(f'<text x="1296" y="{ry+24}" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="end">{st}</text>')

    L.append(f'<rect x="840" y="426" width="508" height="290" rx="12" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["border"]}" stroke-width="1.5"/>')
    L.append(f'<text x="868" y="460" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{t["teal"]["fg"]}">C. 延期项目的 3 条正确解药</text>')
    for i, (rt, rd) in enumerate([
        ("1. 砍范围（保核心 MVP）", "把非关键特性切到 Release 2"),
        ("2. 重新排期（面对现实）", "“没有哪项大延期不是一天天拖出来的”"),
        ("3. 解耦边界后再并行", "拆出独立模块/接口契约后再加人"),
    ]):
        ry = 486 + i * 72
        L.append(f'<rect x="868" y="{ry}" width="452" height="58" rx="9" fill="{t["surface"]}" stroke="{t["teal"]["border"]}" stroke-width="1.2"/>')
        L.append(f'<text x="890" y="{ry+24}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["teal"]["fg"]}">{rt}</text>')
        L.append(f'<text x="890" y="{ry+45}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{rd}</text>')

    L.append(f'<rect x="52" y="736" width="1296" height="40" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="761" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">只有当新增人员可以接手“完全独立的后序/外围模块”且培训成本低于收益时，加人才能提速。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_156_no_silver_bullet() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《人月神话》没有银弹：本质复杂度 vs 偶发复杂度（Compare）",
        "AI 编程时代最清醒的诊断框架——为什么代码生成快了 5×，软件项目依然没有自动变成 5× 快？",
        "一书四图 · 人月神话 4/4",
    )

    # LEFT: Accidental Complexity (Solvable)
    L.append(f'<rect x="52" y="136" width="626" height="540" rx="12" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["fg"]}" stroke-width="1.8"/>')
    L.append(f'<text x="365" y="176" font-family="{FONT}" font-size="17" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">偶发复杂度（Accidental Complexity）</text>')
    L.append(f'<text x="365" y="202" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">工具与语言表达层的摩擦 · 已被技术演进压缩 10×</text>')

    accs = [
        ("语法与样板代码", "高级语言 → 框架 → AI Coding 自动生成"),
        ("内存与并发底层管理", "GC / Rust 所有权 / Serverless 自动扩缩容"),
        ("构建、测试与部署摩擦", "CI/CD / 容器化 / 自动化回归门禁"),
        ("API 联调与文档整理", "OpenAPI / MCP / AI Agent 自动抽取"),
    ]
    for i, (at, ad) in enumerate(accs):
        ay = 234 + i * 104
        L.append(f'<rect x="82" y="{ay}" width="566" height="84" rx="10" fill="{t["surface"]}" stroke="{t["teal"]["border"]}" stroke-width="1.3"/>')
        L.append(f'<text x="106" y="{ay+32}" font-family="{FONT}" font-size="14" font-weight="700" fill="{t["ink"]}">{at}</text>')
        L.append(f'<text x="106" y="{ay+60}" font-family="{FONT}" font-size="12" fill="{t["teal"]["fg"]}">✓ 解法：{ad}</text>')

    # RIGHT: Essential Complexity (No Silver Bullet)
    L.append(f'<rect x="722" y="136" width="626" height="540" rx="12" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["fg"]}" stroke-width="1.8"/>')
    L.append(f'<text x="1035" y="176" font-family="{FONT}" font-size="17" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">本质复杂度（Essential Complexity）</text>')
    L.append(f'<text x="1035" y="202" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">软件概念结构本身固有的难题 · 没有任何“银弹”能消除</text>')

    ess = [
        ("1. 复杂度 Complexity", "状态组合指数级增长，绝无重复零件可复制"),
        ("2. 一致性 Conformity", "必须迁就历史遗留系统、法规与外部商业规则"),
        ("3. 可变性 Changeability", "需求永远在变化，成功软件会被迫持续改造"),
        ("4. 不可见性 Invisibility", "没有物理空间几何形态，必须靠架构图显式可视化"),
    ]
    for i, (et, ed) in enumerate(ess):
        ey = 234 + i * 104
        L.append(f'<rect x="752" y="{ey}" width="566" height="84" rx="10" fill="{t["surface"]}" stroke="{t["coral"]["border"]}" stroke-width="1.3"/>')
        L.append(f'<text x="776" y="{ey+32}" font-family="{FONT}" font-size="14" font-weight="700" fill="{t["coral"]["fg"]}">{et}</text>')
        L.append(f'<text x="776" y="{ey+60}" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}">⚠ 本质：{ed}</text>')

    # Bottom AI-era takeaway
    L.append(f'<rect x="52" y="700" width="1296" height="72" rx="12" fill="{t["navy"]}"/>')
    L.append(f'<text x="700" y="730" font-family="{FONT}" font-size="14.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">AI 时代结论：当编码偶发成本趋近于 0，工程师的核心价值全面上移至「澄清需求边界 × 守住架构一致性 × 用图让不可见变可见」</text>')
    L.append(f'<text x="700" y="756" font-family="{FONT}" font-size="11.5" fill="#93C5FD" text-anchor="middle">《人月神话》四图完结：#153 外科手术队（骨架） → #154 排期与曲线（流） → #155 布鲁克斯定律（闭环） → #156 没有银弹（对比）</text>')
    L.append("</svg>")
    return "\n".join(L)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("150-perf-flame-graph.svg", gen_150_flame_graph()),
        ("151-perf-heatmap-node-topology.svg", gen_151_heatmap_topo()),
        ("152-topo-upstream-downstream-lineage.svg", gen_152_lineage_topo()),
        ("153-suite-mmm-surgical-team.svg", gen_153_mmm_surgical()),
        ("154-suite-mmm-scheduling-curves.svg", gen_154_mmm_curves()),
        ("155-suite-mmm-brooks-law-loop.svg", gen_155_brooks_loop()),
        ("156-suite-mmm-no-silver-bullet.svg", gen_156_no_silver_bullet()),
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
