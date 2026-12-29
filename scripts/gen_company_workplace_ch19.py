#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Chapter 19 (#183-#191, 9 orthogonal Founder & Workplace boards).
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
        out.append(f'<text x="{x+14}" y="{y+44}" font-family="{FONT}" font-size="11" font-weight="600" fill="{T["ink_secondary"]}">{esc(s1)}</text>')
    if s2:
        out.append(f'<text x="{x+14}" y="{y+63}" font-family="{FONT}" font-size="10.2" fill="{T["ink_muted"]}">{esc(s2)}</text>')
    return "\n".join(out)


def kpi(x, y, w, h, label, value, accent=IND):
    return "\n".join([
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#F8FAFC" stroke="{T["border_strong"]}" stroke-width="1.2"/>',
        f'<rect x="{x}" y="{y}" width="4" height="{h}" rx="2" fill="{accent}"/>',
        f'<text x="{x+14}" y="{y+24}" font-family="{FONT}" font-size="11" font-weight="600" fill="{T["ink_muted"]}">{esc(label)}</text>',
        f'<text x="{x+14}" y="{y+52}" font-family="{FONT}" font-size="17.5" font-weight="800" fill="{T["ink"]}">{esc(value)}</text>',
    ])


# 183 · Cap Table & Equity Dilution Waterfall
def gen_183() -> str:
    W, H = 1520, 796
    L = header(W, H, "股权架构与 Cap Table 融资稀释瀑布图（Founder / ESOP / Seed → B）",
               "开公司 · 融资与治理：从创始 100% 到 B 轮各股东持股稀释 · 投票权 AB 股防失控线", "FOUNDER · #183")
    L.append(f'<rect x="48" y="132" width="1424" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">各轮次股权结构堆叠变化（100% 柱状演进 · 含期权池 ESOP 扩充）</text>')

    rounds = [
        ("创始Day 1", [("Founders", 90, IND), ("ESOP", 10, TEL)]),
        ("Angel / Seed\n($3M · 15%)", [("Founders", 72, IND), ("ESOP", 13, TEL), ("Seed", 15, AMB)]),
        ("Series A\n($15M · 20%)", [("Founders", 54, IND), ("ESOP", 14, TEL), ("Seed", 12, AMB), ("Series A", 20, PLM)]),
        ("Series B\n($45M · 18%)", [("Founders", 42, IND), ("ESOP", 13, TEL), ("Seed", 9, AMB), ("Series A", 18, PLM), ("Series B", 18, COR)]),
    ]
    bar_w, bar_gap, top_y, bar_h = 240, 96, 206, 360
    x0 = 110
    for i, (rname, segs) in enumerate(rounds):
        bx = x0 + i * (bar_w + bar_gap)
        cy = top_y
        for slabel, pct, scol in segs:
            sh = int(bar_h * pct / 100)
            L.append(f'<rect x="{bx}" y="{cy}" width="{bar_w}" height="{sh}" rx="4" fill="{scol}" stroke="#FFFFFF" stroke-width="1.5"/>')
            if sh >= 28:
                L.append(f'<text x="{bx+bar_w//2}" y="{cy+sh//2+5}" font-family="{FONT}" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(slabel)} {pct}%</text>')
            cy += sh
        lines = rname.split("\n")
        L.append(f'<text x="{bx+bar_w//2}" y="{top_y+bar_h+26}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{T["ink"]}" text-anchor="middle">{esc(lines[0])}</text>')
        if len(lines) > 1:
            L.append(f'<text x="{bx+bar_w//2}" y="{top_y+bar_h+46}" font-family="{FONT}" font-size="10.8" fill="{T["ink_muted"]}" text-anchor="middle">{esc(lines[1])}</text>')
        if i < len(rounds) - 1:
            L.append(arrow_h(bx + bar_w + 14, bx + bar_w + bar_gap - 14, top_y + bar_h // 2, SLT, 2.0, 6.5))

    # 50% control dashed line
    y50 = top_y + bar_h // 2
    L.append(f'<line x1="74" y1="{y50}" x2="1450" y2="{y50}" stroke="{COR}" stroke-width="1.6" stroke-dasharray="7,5"/>')
    L.append(f'<rect x="1364" y="{y50-30}" width="92" height="22" rx="11" fill="{COR_BG}" stroke="{COR}" stroke-width="1"/>')
    L.append(f'<text x="1410" y="{y50-15}" font-family="{FONT}" font-size="10" font-weight="700" fill="{COR}" text-anchor="middle">50% 参考线</text>')

    L.append(kpi(48, 690, 340, 74, "创始人股权留存 (B轮后)", "42% (经济权)", IND))
    L.append(kpi(409, 690, 340, 74, "ESOP 期权池水位", "13% (吸引核心高管)", TEL))
    L.append(kpi(770, 690, 340, 74, "超级投票权 (AB 股)", "1:10 (保 85% 投票权)", PLM))
    L.append(kpi(1132, 690, 340, 74, "核心防坑提示", "警惕 Pre-Money 扩池", COR))
    L.append("</svg>")
    return "\n".join(L)


# 184 · Funding Runway & Burn Multiple Dashboard
def gen_184() -> str:
    W, H = 1520, 796
    L = header(W, H, "融资路线图 × 现金流跑道与 Burn Multiple 仪表盘",
               "开公司 · 财务生存线：18–24 个月安全跑道 · 里程碑估值跃迁 · 资本效率四档基准", "FOUNDER · #184")
    L.append(f'<rect x="48" y="132" width="1424" height="330" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">A. 现金余额与融资触发时间轴（锯齿状 Runway 周期，单位：$M）</text>')
    x0, y0, cw, ch = 110, 404, 1290, 200
    L.append(f'<line x1="{x0}" y1="{y0}" x2="{x0+cw}" y2="{y0}" stroke="{T["ink_secondary"]}" stroke-width="1.6"/>')
    L.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0-ch}" stroke="{T["ink_secondary"]}" stroke-width="1.6"/>')
    # Danger zone band (< 6 months cash)
    L.append(f'<rect x="{x0}" y="{y0-42}" width="{cw}" height="42" fill="{COR_BG}"/>')
    L.append(f'<text x="{x0+14}" y="{y0-16}" font-family="{FONT}" font-size="11" font-weight="700" fill="{COR}">危险红线：现金跑道 &lt; 6 个月必须启动紧缩或过桥</text>')
    pts = [
        (110, 340), (380, 290), (410, 240), (760, 330), (790, 210), (1180, 326), (1210, 198), (1390, 250)
    ]
    L.append(f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{IND}" stroke-width="3.2"/>')
    milestones = [
        (110, 340, "Seed $3M", "PMF 探索", IND),
        (410, 240, "A 轮 $15M", "ARR $2M+", TEL),
        (790, 210, "B 轮 $45M", "ARR $10M+", PLM),
        (1210, 198, "Default Alive", "现金流转正", TEL),
    ]
    for mx, my, mt, ms, mc in milestones:
        L.append(f'<circle cx="{mx}" cy="{my}" r="7" fill="{mc}" stroke="#FFFFFF" stroke-width="2"/>')
        L.append(f'<text x="{mx+12}" y="{my-12}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{mc}">{esc(mt)}</text>')
        L.append(f'<text x="{mx+12}" y="{my+4}" font-family="{FONT}" font-size="10" fill="{T["ink_muted"]}">{esc(ms)}</text>')

    L.append(f'<text x="48" y="496" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">B. Burn Multiple 资本效率四档基准（= 净烧钱 Net Burn ÷ 新增 Net New ARR）</text>')
    tiers = [
        (48, "< 1.0× · 顶级 (Amazing)", "极高资本效率 · 投资人抢投", "例：PLG 自增长、强口碑", TEL),
        (414, "1.0–1.5× · 优秀 (Great)", "健康扩张区间 · 可持续", "例：GTM 模型跑通", IND),
        (780, "1.5–2.0× · 合格 (Good)", "早期重研发阶段可接受", "需盯紧销售人效", AMB),
        (1146, "> 2.0× · 警戒 (Suspect)", "烧钱换低效增长 · 立即瘦身", "冻结非核心 HC 与投放", COR),
    ]
    for tx, tt, t1, t2, tc in tiers:
        fill = COR_BG if tc == COR else T["surface"]
        L.append(card(tx, 514, 326, 136, tt, t1, t2, tc, fill, tc if tc == COR else T["border"]))

    L.append(kpi(48, 690, 340, 74, "安全启动融资线", "剩余 12 个月开融", AMB))
    L.append(kpi(409, 690, 340, 74, "目标安全跑道", "18–24 个月", IND))
    L.append(kpi(770, 690, 340, 74, "当前 Burn Multiple", "1.3× (优秀)", TEL))
    L.append(kpi(1132, 690, 340, 74, "核心纪律", "现金比估值更重要", COR))
    L.append("</svg>")
    return "\n".join(L)


# 185 · Global Compliance & Corporate Governance Architecture
def gen_185() -> str:
    W, H = 1520, 796
    L = header(W, H, "跨境出海合规与企业治理架构图（主体隔离 × 数据驻留 × 董事会）",
               "开公司 · 全球化底座：HoldCo / OpCo 法律实体隔离 · GDPR/CCPA/SOC2 合规矩阵 · 董事会治理", "FOUNDER · #185")
    # Row 1: Legal Entity Structure
    L.append(f'<rect x="48" y="132" width="1424" height="236" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">A. 法律实体与股权架构隔离（HoldCo → Regional OpCo）</text>')
    L.append(card(560, 178, 400, 74, "Cayman / US Delaware HoldCo", "顶层融资主体 · ESOP 持股平台 · IP 归属", "", T["slate"]))
    opcos = [
        (72, "US OpCo (Inc.)", "北美签约 / Stripe 收款", "SOC2 Type II / CCPA", IND),
        (428, "EU OpCo (Ireland/NL)", "欧洲客户 / VAT 税务", "GDPR / SCC 数据出境", TEL),
        (784, "APAC OpCo (SG Pte.)", "东南亚枢纽 / 研发协同", "PDPA / 区域结算", PLM),
        (1140, "CN WFOE / 境内实体", "本地研发 / 境内业务", "等保三级 / PIPL 隔离", AMB),
    ]
    for ox, ot, o1, o2, oc in opcos:
        L.append(arrow_v(ox + 150, 252, 276, oc, 1.8, 5.5))
        L.append(card(ox, 276, 300, 74, ot, o1, o2, oc))

    # Row 2: Data Residency & Security Compliance
    L.append(f'<rect x="48" y="394" width="920" height="276" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="426" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">B. 数据驻留与合规防火墙（严禁跨法域明文直连）</text>')
    L.append(card(72, 450, 268, 100, "US Region (Virginia)", "客户 PII / 交易账本本地落盘", "KMS BYOK 客户托管密钥", IND))
    L.append(card(372, 450, 268, 100, "EU Region (Frankfurt)", "GDPR 被遗忘权 / 数据主权", "脱敏聚合指标方可回传", TEL))
    L.append(card(672, 450, 268, 100, "APAC Region (Singapore)", "低延迟区域网关与日志库", "ISO 27001 / 审计 365 天", PLM))
    L.append(f'<rect x="72" y="576" width="868" height="68" rx="8" fill="{COR_BG}" stroke="{COR}" stroke-width="1.2"/>')
    L.append(f'<text x="506" y="616" font-family="{FONT}" font-size="12" font-weight="700" fill="{COR}" text-anchor="middle">合规红线：签 DPA（数据处理协议）· 零跨区 PII 明文复制 · 第三方 Sub-processor 白名单季度审查</text>')

    # Row 2 Right: Board Governance
    L.append(f'<rect x="994" y="394" width="478" height="276" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="1018" y="426" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">C. 董事会与一票否决权清单</text>')
    L.append(card(1018, 450, 430, 62, "董事会席位（示例 2-2-1）", "创始人 2 · 领投 VC 2 · 独立董事 1", "", IND))
    L.append(card(1018, 522, 430, 62, "保护性条款 (Protective Provisions)", "增发新股 / 并购出售 / 修改章程", "", AMB))
    L.append(card(1018, 594, 430, 62, "节奏：月度简报 + 季度董事会", "ARR · Cash · Top 3 风险与招聘进展", "", TEL))

    L.append(kpi(48, 690, 340, 74, "安全合规认证", "SOC2 + ISO27001", TEL))
    L.append(kpi(409, 690, 340, 74, "数据法域隔离", "US / EU / APAC 3 域", IND))
    L.append(kpi(770, 690, 340, 74, "财税审计周期", "年度 Big4 审计", AMB))
    L.append(kpi(1132, 690, 340, 74, "大客户进场门票", "DPA + 渗透测试报告", PLM))
    L.append("</svg>")
    return "\n".join(L)


# 186 · B2B Enterprise MEDDPICC Power Map
def gen_186() -> str:
    W, H = 1520, 796
    L = header(W, H, "B2B 大客户采购决策链与权力地图（MEDDPICC 标杆大单作战）",
               "开公司 · B2B 拿单：经济决策者 / Champion / 技术否决人 / 法务采购关系与攻防状态", "SALES · #186")
    # Org buying committee
    L.append(f'<rect x="48" y="132" width="960" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">A. 客户内部权力拓扑图（红=反对/否决 · 绿=支持/Champion · 蓝=待突破）</text>')

    L.append(card(360, 190, 320, 92, "CIO / VP Eng（Economic Buyer）", "掌握 $500K 预算签字权", "状态：中立 · 需证明 ROI & 降本", IND))
    L.append(arrow_v(520, 282, 324, SLT, 1.8, 5.5))
    L.append(arrow_v(220, 304, 324, SLT, 1.6, 5.5))
    L.append(arrow_v(820, 304, 324, SLT, 1.6, 5.5))
    L.append(f'<line x1="220" y1="304" x2="820" y2="304" stroke="{SLT}" stroke-width="1.5"/>')

    L.append(card(80, 324, 280, 114, "平台负责人（Champion ★）", "痛点最深 · 愿带我们见 EB", "动作：共同打磨内部立项 PPT", TEL, TEL_BG, TEL))
    L.append(card(390, 324, 260, 114, "安全架构师（Blocker !）", "担忧数据出境与合规", "动作：输出 SOC2 + 私有化 POC", COR, COR_BG, COR))
    L.append(card(680, 324, 300, 114, "采购 & 法务（Paper Process）", "关注 MSA 条款与折扣", "动作：提前 30 天发标准合同", AMB))

    L.append(card(80, 496, 420, 136, "一线研发 / 业务终端用户（200 人）", "POC 评分 4.7/5 · 强烈支持替换旧工具", "风险：需配套迁移脚本降低切换摩擦", TEL))
    L.append(card(540, 496, 440, 136, "竞品在位厂商（Incumbent Threat）", "年框还有 2 个月到期 · 正在降价 30% 留客", "破局：卖 AI 自动化提效而非拼单价", COR))
    L.append(arrow_v(220, 438, 496, TEL, 1.8, 5.5))
    L.append(arrow_v(820, 438, 496, COR, 1.6, 5.5, dashed=True))

    # Right MEDDPICC checklist
    L.append(f'<rect x="1032" y="132" width="440" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="1056" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">B. MEDDPICC 赢单体检卡</text>')
    medd = [
        ("M · Metrics", "年省人力成本 $1.2M", TEL),
        ("E · Economic Buyer", "CIO 待高层 1v1 确认", IND),
        ("D · Decision Criteria", "安全 > 性能 > 价格", TEL),
        ("D · Decision Process", "POC -> 安全审 -> 采购", IND),
        ("P · Paper Process", "MSA 红线预审已完成", AMB),
        ("I · Identify Pain", "发布回滚耗时 4 小时", TEL),
        ("C · Champion", "平台总监已强力背书", TEL),
        ("C · Competition", "竞品降价威胁需防", COR),
    ]
    for i, (mk, mv, mc) in enumerate(medd):
        my = 188 + i * 58
        L.append(f'<rect x="1056" y="{my}" width="392" height="46" rx="7" fill="{T["surface"]}" stroke="{T["border"]}" stroke-width="1.2"/>')
        L.append(f'<rect x="1056" y="{my}" width="5" height="46" rx="2.5" fill="{mc}"/>')
        L.append(f'<text x="1072" y="{my+28}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{T["ink"]}">{esc(mk)}</text>')
        L.append(f'<text x="1434" y="{my+28}" font-family="{FONT}" font-size="10.8" font-weight="600" fill="{mc}" text-anchor="end">{esc(mv)}</text>')

    L.append(kpi(48, 690, 340, 74, "商机金额 (ACV)", "$480K / 年", IND))
    L.append(kpi(409, 690, 340, 74, "预测赢单概率", "68% (Commit 冲刺)", TEL))
    L.append(kpi(770, 690, 340, 74, "最大卡点", "安全架构师否决权", COR))
    L.append(kpi(1132, 690, 340, 74, "下次高层动作", "本周五 CIO 对齐会", AMB))
    L.append("</svg>")
    return "\n".join(L)


# 187 · Sales Pipeline & Customer Health Renewal Loop
def gen_187() -> str:
    W, H = 1520, 796
    L = header(W, H, "企业级销售管道漏斗 × 营收预测与客户健康度闭环",
               "开公司 · 增长闭环：MQL→SQL→POC→Commit→Renewal · 售后红黄绿健康分预警与增购回流", "SALES LOOP · #187")
    stages = [
        (48, "MQL 线索池", "1,200 / 季", "渠道/内容/活动", SLT),
        (336, "SQL 资格确认", "240 (20%)", "BANT 达标", IND),
        (624, "POC / 方案验证", "80 (33%)", "技术评分 ≥ 4.2", TEL),
        (912, "Commit 商务", "36 (45%)", "法务/采购收口", AMB),
        (1200, "Closed Won", "22 (61%)", "首年签约 $2.6M", PLM),
    ]
    for i, (sx, st, s1, s2, sc) in enumerate(stages):
        L.append(card(sx, 146, 260, 114, st, s1, s2, sc))
        if i < len(stages) - 1:
            L.append(arrow_h(sx + 260, sx + 288, 203, sc, 2.0, 6))

    L.append(f'<rect x="48" y="302" width="1424" height="240" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="336" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">售后 Customer Health Score 客户健康度分层与闭环动作</text>')
    hs = [
        (72, "绿灯 · 健康 (80–100分)", "指标：DAU 稳定 · 核心功能全开 · NPS ≥ 40", "动作：触发增购 / Case Study 转介绍", TEL, TEL_BG),
        (536, "黄灯 · 亚健康 (55–79分)", "指标：活跃下滑 20% · 高管 Sponsor 离职", "动作：CSM + SA 48h 内介入重做培训", AMB, AMB_BG),
        (1000, "红灯 · 流失高危 (<55分)", "指标：连续 14 天低活 · 工单积压/投诉", "动作：CEO/VP 级高层救火 + 定制整改计划", COR, COR_BG),
    ]
    for hx, ht, h1, h2, hc, hf in hs:
        L.append(card(hx, 362, 448, 152, ht, h1, h2, hc, hf, hc))

    # Return arrow from green/expansion back to pipeline
    L.append(f'<polyline points="296,542 296,596 1330,596 1330,266" fill="none" stroke="{TEL}" stroke-width="2.2" stroke-dasharray="6,4"/>')
    L.append(f'<rect x="520" y="578" width="480" height="36" rx="18" fill="{TEL}"/>')
    L.append(f'<text x="760" y="601" font-family="{FONT}" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">老客增购 Expansion &amp; 标杆推荐 → 反哺新签管道（降低 60% CAC）</text>')

    L.append(kpi(48, 690, 340, 74, "Pipeline Coverage", "3.4× 季度配额", IND))
    L.append(kpi(409, 690, 340, 74, "净收入留存 (NDR)", "122%", TEL))
    L.append(kpi(770, 690, 340, 74, "预测偏差率", "≤ ±6%", AMB))
    L.append(kpi(1132, 690, 340, 74, "红灯客户挽回率", "64% (提前 90 天干预)", COR))
    L.append("</svg>")
    return "\n".join(L)


# 188 · End-to-End Supply Chain & Fulfillment Network
def gen_188() -> str:
    W, H = 1520, 796
    L = header(W, H, "端到端供应链与多仓履约协同网络（安全库存 × 断链备援）",
               "开公司 · 实体/电商履约：原料供应商 → 工厂代工 → 干线头程 → 区域中心仓 → 末端配送与逆向退货", "OPS FLOW · #188")
    nodes = [
        (48, "1. 多源供应商", "核心料件 A/B 双供", "交期 14 天 · 备选商 2 家", SLT),
        (336, "2. 制造与质检", "OEM / ODM 排产", "良品率 ≥ 99.2%", IND),
        (624, "3. 干线与清关", "海运/空运双通道", "关税/合规单据自动核", AMB),
        (912, "4. 区域仓网 (RDC)", "华东 / 华南 / 北美仓", "安全库存 21 天水位", TEL),
        (1200, "5. 末端履约配送", "次日达 / 即时配", "签收准时率 ≥ 98.5%", PLM),
    ]
    for i, (nx, nt, n1, n2, nc) in enumerate(nodes):
        L.append(card(nx, 174, 260, 126, nt, n1, n2, nc))
        if i < len(nodes) - 1:
            L.append(arrow_h(nx + 260, nx + 288, 237, nc, 2.0, 6))

    # Backup disruption lane
    L.append(f'<rect x="48" y="346" width="1424" height="156" rx="12" fill="{COR_BG}" stroke="{COR}" stroke-width="1.5" stroke-dasharray="7,4"/>')
    L.append(f'<text x="72" y="380" font-family="{FONT}" font-size="14" font-weight="700" fill="{COR}">断链应急与冗余备援路径（Resilience Plan）</text>')
    L.append(card(72, 400, 420, 82, "场景 1 · 单一工厂停产/封控", "切换 2 号备选产线（30% 预留产能）", "", COR))
    L.append(card(544, 400, 420, 82, "场景 2 · 港口拥堵 / 海运延误", "高毛利 SKU 自动切空运补仓保不断货", "", AMB))
    L.append(card(1016, 400, 428, 82, "场景 3 · 区域爆单超卖", "跨仓调拨 + 动态限购熔断保护体验", "", TEL))

    # Reverse logistics
    L.append(f'<rect x="48" y="534" width="1424" height="122" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="568" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{T["ink"]}">逆向供应链（Reverse Logistics · 退换货与翻新回收）</text>')
    L.append(f'<text x="72" y="612" font-family="{FONT}" font-size="12" fill="{T["ink_secondary"]}">用户退货 → 逆向揽收 → 质检分级（A 级回上架 / B 级官翻折价 / C 级报废回收）→ 缺陷根因回传供应商质量台账</text>')

    L.append(kpi(48, 690, 340, 74, "库存周转天数 (DIO)", "28 天 (行业基准 42 天)", TEL))
    L.append(kpi(409, 690, 340, 74, "缺货率 (Stockout)", "< 1.5%", COR))
    L.append(kpi(770, 690, 340, 74, "准时交付率 (OTD)", "98.5%", IND))
    L.append(kpi(1132, 690, 340, 74, "单均履约成本", "降本 -14% YoY", AMB))
    L.append("</svg>")
    return "\n".join(L)


# 189 · 9-Box Talent Review Matrix
def gen_189() -> str:
    W, H = 1520, 796
    L = header(W, H, "人才盘点九宫格（9-Box 绩效 × 潜力）与差异化保留策略",
               "上班 · 管人/校准：3×3 人才分布矩阵 · 继任者计划 · 核心保留 / 辅导赋能 / 淘汰改进", "MGMT · #189")
    # Axes labels
    L.append(f'<text x="74" y="420" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}" transform="rotate(-90 74 420)" text-anchor="middle">潜力 Potential（低 → 中 → 高）</text>')
    L.append(f'<text x="760" y="672" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}" text-anchor="middle">当前绩效 Performance（待改进 → 达标 → 超预期）</text>')

    boxes = [
        # Row 0 (High Potential)
        ("1. 潜力股 (Enigma)", "低绩效 · 高潜力", "动作：换岗或换导师", AMB_BG, AMB),
        ("2. 未来之星 (High Pot.)", "达标 · 高潜力", "动作：轮岗挑大梁", IND_BG, IND),
        ("3. 超级明星 (Star ★)", "超预期 · 高潜力", "动作：晋升+重期权激励", TEL_BG, TEL),
        # Row 1 (Mid Potential)
        ("4. 观察区 (Dilemma)", "低绩效 · 中潜力", "动作：90天目标辅导", AMB_BG, AMB),
        ("5. 核心中坚 (Core)", "达标 · 中潜力", "动作：稳健赋能提效", SLT_BG, SLT),
        ("6. 高绩骨干 (Key Player)", "超预期 · 中潜力", "动作：涨薪保留+带新人", IND_BG, IND),
        # Row 2 (Low Potential)
        ("7. 风险改进 (Underperf.)", "低绩效 · 低潜力", "动作：PIP 改进或替换", COR_BG, COR),
        ("8. 稳定执行 (Effective)", "达标 · 低潜力", "动作：固定岗位稳产出", SLT_BG, SLT),
        ("9. 资深专家 (Trusted Pro)", "超预期 · 低潜力", "动作：尊重专业荣誉", TEL_BG, TEL),
    ]
    gx0, gy0, bw, bh, gap = 118, 136, 434, 158, 18
    for idx, (bt, bs, ba, bfill, bac) in enumerate(boxes):
        r, c = divmod(idx, 3)
        bx = gx0 + c * (bw + gap)
        by = gy0 + r * (bh + gap)
        L.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="12" fill="{bfill}" stroke="{bac}" stroke-width="1.6"/>')
        L.append(f'<rect x="{bx}" y="{by}" width="6" height="{bh}" rx="3" fill="{bac}"/>')
        L.append(f'<text x="{bx+22}" y="{by+42}" font-family="{FONT}" font-size="16" font-weight="800" fill="{T["ink"]}">{esc(bt)}</text>')
        L.append(f'<text x="{bx+22}" y="{by+78}" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{T["ink_secondary"]}">{esc(bs)}</text>')
        L.append(f'<rect x="{bx+22}" y="{by+100}" width="388" height="36" rx="8" fill="{T["surface"]}" stroke="{bac}" stroke-width="1"/>')
        L.append(f'<text x="{bx+36}" y="{by+123}" font-family="{FONT}" font-size="12" font-weight="700" fill="{bac}">{esc(ba)}</text>')

    L.append(kpi(48, 690, 340, 74, "Star / High-Pot 占比", "18% (重点保留)", TEL))
    L.append(kpi(409, 690, 340, 74, "Core 中坚力量占比", "55% (基本盘)", IND))
    L.append(kpi(770, 690, 340, 74, "待改进 / PIP 占比", "8% (限期闭环)", COR))
    L.append(kpi(1132, 690, 340, 74, "关键岗位继任率", "≥ 85% 有备选", PLM))
    L.append("</svg>")
    return "\n".join(L)


# 190 · Dual Career Ladder (IC vs Management) & Promotion Matrix
def gen_190() -> str:
    W, H = 1520, 796
    L = header(W, H, "技术/产品职级胜任力阶梯与晋升答辩证据矩阵（IC vs M）",
               "上班 · 成长/晋升：范围 Scope × 复杂度 Complexity × 影响力 Impact · 双通道对齐标准", "CAREER · #190")
    L.append(f'<rect x="48" y="132" width="1424" height="538" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    headers = [("职级", 68, 120), ("影响范围 (Scope)", 202, 230), ("IC 专家线（技术/架构深度）", 446, 490), ("M 管理线（组织/业务杠杆）", 950, 496)]
    for hl, hx, hw in headers:
        L.append(f'<rect x="{hx}" y="152" width="{hw}" height="42" rx="7" fill="{T["slate"]}"/>')
        L.append(f'<text x="{hx+hw//2}" y="178" font-family="{FONT}" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(hl)}</text>')

    rows = [
        ("L4 · 执行", "模块 / 功能", "独立高质量交付需求，零明显返工", "暂不设管理职级（专注专业基本功）", SLT),
        ("L5 · 骨干", "子系统 / 端到端", "主导核心特性设计，指导 1–2 名新人", "小组 TL：排期把控 · 代码评审 · 目标拆解", IND),
        ("L6 · 资深", "跨团队 / 域级", "解决模糊复杂问题，制定领域技术规范", "Manager：带 6–12 人 · 招聘/绩效/梯队建设", TEL),
        ("L7 · Staff", "部门 / 多域协同", "跨部门架构演进，提前 1–2 年布局底座", "Director：多团队总监 · 预算/战略落地/跨部博弈", PLM),
        ("L8 · Principal", "公司 / 行业级", "定义公司级技术北极星与行业标准", "VP / Head：对损益/核心业务结果负最终责任", COR),
    ]
    for i, (lv, sc, ic, mg, col) in enumerate(rows):
        ry = 212 + i * 86
        L.append(f'<rect x="68" y="{ry}" width="120" height="72" rx="8" fill="{T["surface"]}" stroke="{col}" stroke-width="1.6"/>')
        L.append(f'<text x="128" y="{ry+41}" font-family="{FONT}" font-size="13" font-weight="800" fill="{col}" text-anchor="middle">{esc(lv)}</text>')
        L.append(f'<rect x="202" y="{ry}" width="230" height="72" rx="8" fill="{T["surface"]}" stroke="{T["border"]}" stroke-width="1.2"/>')
        L.append(f'<text x="317" y="{ry+41}" font-family="{FONT}" font-size="12" font-weight="600" fill="{T["ink"]}" text-anchor="middle">{esc(sc)}</text>')
        L.append(card(446, ry, 490, 72, ic, "答辩核心证据：架构文档 · 线上收益 · 可复用规范", "", col))
        L.append(card(950, ry, 496, 72, mg, "答辩核心证据：组织结果 · 人才成长 · 业务指标", "", col))

    L.append(kpi(48, 690, 340, 74, "晋升核心原则", "先有影响后给职级", IND))
    L.append(kpi(409, 690, 340, 74, "双通道同薪同权", "L6+ 自由转轨", TEL))
    L.append(kpi(770, 690, 340, 74, "答辩硬指标", "≥ 2 个可量化案例", PLM))
    L.append(kpi(1132, 690, 340, 74, "最大误区", "把“苦劳多”当突破", COR))
    L.append("</svg>")
    return "\n".join(L)


# 191 · Executive Upward Alignment Canvas
def gen_191() -> str:
    W, H = 1520, 796
    L = header(W, H, "高管向上管理与跨部门对齐作战板（1 页汇报模板）",
               "上班 · 高效沟通：金字塔结论先行 → 红黄绿进度灯 → 3 个需老板拍板的决策与资源请求", "MGMT · #191")
    # Top TL;DR bar
    L.append(f'<rect x="48" y="132" width="1424" height="84" rx="12" fill="{IND_BG}" stroke="{IND}" stroke-width="1.6"/>')
    L.append(f'<rect x="48" y="132" width="8" height="84" rx="4" fill="{IND}"/>')
    L.append(f'<text x="76" y="166" font-family="{FONT}" font-size="13" font-weight="800" fill="{IND}">TL;DR 一句话结论（30 秒让高管抓重点）</text>')
    L.append(f'<text x="76" y="196" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">Q3 核心目标整体黄灯可控：增长指标超预期 +18%，但多租户迁库延迟 2 周，今日需您拍板下方 3 个资源/取舍决策。</text>')

    # Middle left: RAG Status Board
    L.append(f'<rect x="48" y="242" width="880" height="428" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="72" y="274" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">A. 四大核心工作流红黄绿进度灯（RAG Status）</text>')
    tracks = [
        ("● 绿灯 · AI Copilot 商业化", "进展：付费率 14%（目标 12%）· 毛利 70%", "下一步：Q4 扩充至企业版年框", TEL, TEL_BG),
        ("● 绿灯 · 稳定性与降本", "进展：可用性 99.98% · 云账单降 -19%", "下一步：固化月度 FinOps 审计", TEL, TEL_BG),
        ("● 黄灯 · 多租户 DB 迁移", "阻塞：老客户大表锁表风险 · 滞后 2 周", "对策：切双写影子校验 · 需 DBA 增援", AMB, AMB_BG),
        ("● 红灯 · 海外 EU 合规上线", "阻塞：DPA 条款未过法务终审", "对策：申请外部律师加速 · 影响 3 个大单", COR, COR_BG),
    ]
    for i, (tt, t1, t2, tc, tf) in enumerate(tracks):
        ty = 296 + i * 90
        L.append(card(72, ty, 832, 74, tt, t1, t2, tc, tf, tc))

    # Middle right: 3 Decisions Needed
    L.append(f'<rect x="954" y="242" width="518" height="428" rx="12" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1.3"/>')
    L.append(f'<text x="978" y="274" font-family="{FONT}" font-size="14" font-weight="700" fill="{T["ink"]}">B. 今日需高管拍板的 3 个决策（Ask）</text>')
    asks = [
        ("决策 1 · DBA 跨部借调", "申请借调 2 名资深 DBA 支持 3 周", "推荐选项 A：保 Q3 底前全量迁完", IND),
        ("决策 2 · 外部合规预算", "批 $25K 外聘 EU 法务加急审 DPA", "推荐选项 A：保住 $1.2M 在途大单", COR),
        ("决策 3 · Q4 路线图取舍", "砍掉低活旧功能，集中人手做 Agent", "推荐选项 A：避免多线分散火力", PLM),
    ]
    for i, (at, a1, a2, ac) in enumerate(asks):
        ay = 296 + i * 116
        L.append(card(978, ay, 470, 98, at, a1, a2, ac))

    L.append(kpi(48, 690, 340, 74, "汇报黄金结构", "结论 → 事实 → Ask", IND))
    L.append(kpi(409, 690, 340, 74, "红灯事项透明度", "提前暴露不粉饰", COR))
    L.append(kpi(770, 690, 340, 74, "每个 Ask 必带", "2 选项 + 1 推荐", TEL))
    L.append(kpi(1132, 690, 340, 74, "会后闭环", "24h 内发出纪要 Owner", PLM))
    L.append("</svg>")
    return "\n".join(L)


def main():
    jobs = [
        ("183-biz-cap-table-dilution-waterfall.svg", gen_183),
        ("184-biz-runway-burn-multiple-dashboard.svg", gen_184),
        ("185-biz-global-compliance-governance.svg", gen_185),
        ("186-sales-b2b-meddpicc-power-map.svg", gen_186),
        ("187-sales-pipeline-cs-health-loop.svg", gen_187),
        ("188-ops-supply-chain-fulfillment-net.svg", gen_188),
        ("189-hr-9box-talent-review-matrix.svg", gen_189),
        ("190-hr-career-ladder-ic-m-matrix.svg", gen_190),
        ("191-mgmt-exec-alignment-canvas.svg", gen_191),
    ]
    for fname, fn in jobs:
        svg = fn()
        p = OUT_DIR / fname
        p.write_text(svg, encoding="utf-8")
        ET.parse(p)
        print(f"OK {fname} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
