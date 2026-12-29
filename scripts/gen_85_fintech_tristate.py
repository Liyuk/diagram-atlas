#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cleanly regenerate #085 (`sources/85-past-tristate-dense-panorama.svg`) as a
100% original Global FinTech & Multi-Currency Clearing OS tri-state dense panorama
(solid=2025, dashed=2026, dotted=2027), preserving the signature dense grid structure
with ZERO former-company/O2O fingerprints.
"""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from design_tokens import TOKENS as T

OUT = ROOT / "sources" / "85-past-tristate-dense-panorama.svg"
FONT = "PingFang SC, -apple-system, BlinkMacSystemFont, Helvetica Neue, sans-serif"

IND, TEL, COR, AMB, PLM, SLT = (
    T["indigo"]["fg"], T["teal"]["fg"], T["coral"]["fg"],
    T["amber"]["fg"], T["plum"]["fg"], T["slate_a"]["fg"],
)


def esc(s) -> str:
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def dash_attr(state: int) -> str:
    # 0=solid (2025), 1=dashed (2026), 2=dotted (2027)
    if state == 1:
        return ' stroke-dasharray="6,3"'
    if state == 2:
        return ' stroke-dasharray="2,3"'
    return ""


def main():
    W, H = 1920, 1080
    L = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" fill="{T["canvas"]}"/>',
        # Header
        f'<rect x="24" y="20" width="{W-48}" height="82" rx="12" fill="{T["slate"]}"/>',
        f'<text x="52" y="56" font-family="{FONT}" font-size="24" font-weight="800" fill="#FFFFFF">全球跨境金融科技与多币种清算平台 · 高密度三态盘点版（FinTech OS）</text>',
        f'<text x="52" y="83" font-family="{FONT}" font-size="13" fill="#CBD5E1">保留 100+ 细粒度模块与三态框线语义（与 #002 汽车云降噪版互补）· 已彻底换品类脱敏为跨境金融清算体系</text>',
    ]
    # Tri-state legend pills
    for lx, lw, lbl, st in [(1250, 210, "实线 · 2025 现状 (投产)", 0), (1476, 196, "虚线 · 2026 规划", 1), (1688, 186, "点线 · 2027 探索", 2)]:
        L.append(f'<rect x="{lx}" y="42" width="{lw}" height="38" rx="19" fill="#1E293B" stroke="#93C5FD" stroke-width="1.6"{dash_attr(st)}/>')
        L.append(f'<text x="{lx+lw//2}" y="66" font-family="{FONT}" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(lbl)}</text>')

    # Layer specs: (title, color, y, h, groups[(gname, items[(label, state)])])
    main_w = 1620
    layers = [
        ("1. 金融参与方与账户角色层", TEL, 118, 86, [
            ("个人与高净值客户", [("跨境零售用户", 0), ("多币种储蓄户", 0), ("境外差旅卡主", 0), ("外汇定投户", 1), ("数字资产户", 2)]),
            ("企业与机构客户", [("跨国集团司库", 0), ("外贸出口企业", 0), ("SaaS 订阅商", 0), ("跨境平台卖家", 0), ("家族办公室", 1), ("保险与基金", 2)]),
            ("银行与内部职能", [("清算代理行", 0), ("卡组织通道", 0), ("合规审计官", 0), ("反洗钱专员", 0), ("资金交易员", 0), ("财务对账员", 0)]),
        ]),
        ("2. 核心金融业务场景层", IND, 220, 144, [
            ("多币种钱包", [("40+ 币种账户", 0), ("实时余额快照", 0), ("子账户分账", 0), ("利息自动计提", 1), ("虚拟 IBAN", 0), ("资金冻结解冻", 0)]),
            ("跨境汇款与清算", [("SWIFT gpi", 0), ("本地快付接入", 0), ("SEPA Instant", 0), ("ACH / FedNow", 0), ("全链路追踪", 1), ("原路退汇引擎", 0)]),
            ("外汇 FX 交易", [("实时报价聚合", 0), ("锁定汇率窗口", 0), ("远期锁汇合约", 1), ("自动换汇规则", 0), ("头寸敞口对冲", 1), ("阶梯点差定价", 0)]),
            ("全球收单与发卡", [("信用卡收单", 0), ("本地钱包接入", 0), ("企业虚拟卡", 0), ("消费限额控制", 0), ("拒付争议处理", 1), ("订阅扣款重试", 0)]),
            ("司库与现金管理", [("全球资金归集", 1), ("现金流预测", 2), ("自动扫钱生息", 1), ("多实体调拨", 0), ("税务预扣代缴", 1), ("融资授信评估", 2)]),
        ]),
        ("3. 核心风险与经营指标层", AMB, 380, 134, [
            ("清结算SLA", [("端到端时延P99", 0), ("直通率 STP≥98%", 0), ("T+0 到账占比", 0), ("挂账清零率", 0)]),
            ("风控与反洗钱", [("欺诈拦截召回", 0), ("误杀率 ≤0.05%", 0), ("AML 筛查耗时", 0), ("可疑报告按时", 0)]),
            ("资金安全指标", [("账账平衡 100%", 0), ("日终平账时效", 0), ("头寸波动预警", 0), ("拨备覆盖水位", 0)]),
            ("商业与客户体验", [("交易笔数 TPS", 0), ("FX 净点差收入", 0), ("大客留存 NDR", 0), ("争议结案时长", 0)]),
            ("AI 合规提效", [("AI 案件初审率", 1), ("规则自动生成", 2), ("误报降噪比例", 1), ("审计抽检覆盖", 0)]),
        ]),
        ("4. 金融中台与智能风控平台", PLM, 530, 152, [
            ("实时复式账本", [("借贷必平核心", 0), ("幂等事务流水", 0), ("多币种科目树", 0), ("冲正红字记账", 0), ("审计快照导出", 0), ("时区日切归档", 0)]),
            ("AML / KYC 引擎", [("全球名单筛查", 0), ("OCR 证件核验", 0), ("受益人 UBO 图", 1), ("交易图谱追踪", 1), ("SAR 自动报告", 2), ("持续尽调 DDC", 0)]),
            ("智能对账中心", [("银行对账单解析", 0), ("差异自动归类", 0), ("长短款挂账", 0), ("渠道手续费核", 0), ("多币种汇兑损益", 0), ("自动调账审批", 1)]),
            ("AI 欺诈检测", [("图神经网络反欺", 1), ("设备指纹画像", 0), ("实时特征评分", 0), ("大模型案例总结", 2), ("策略沙箱回放", 0), ("灰产团伙聚类", 1)]),
        ]),
        ("5. 核心支付技术与安全合规层", COR, 698, 168, [
            ("支付协议与网关", [("ISO 20022 转换", 0), ("MT/MX 双栈适配", 0), ("渠道智能路由", 0), ("失败自动切线", 0), ("限流熔断降级", 0), ("签名验签中间件", 0)]),
            ("数据安全与加密", [("PCI-DSS L1 隔离", 0), ("HSM 硬件密钥库", 0), ("Tokenization 脱敏", 0), ("零信任 mTLS", 0), ("KMS 密钥轮换", 0), ("全量访问水印", 1)]),
            ("分布式一致性", [("TCC/Saga 事务", 0), ("Outbox 可靠消息", 0), ("分库分表路由", 0), ("冷热账本分离", 1), ("热点账户拆分", 0), ("防重放序列号", 0)]),
            ("工程质量与演练", [("资金核对回归集", 0), ("双轨影子比对", 0), ("Chaos 断网演练", 1), ("灰度切流门禁", 0), ("发布自动回滚", 0), ("压测流量回放", 0)]),
        ]),
        ("6. 多活金融云与监管合规底座", SLT, 882, 174, [
            ("全球金融云", [("US/EU/SG 独立域", 0), ("同城双活 + 异地", 0), ("RPO=0 / RTO<30s", 0), ("容器 K8s 编排", 0), ("专线互联加密", 0), ("冷备异地磁带", 0)]),
            ("存储与数仓", [("分布式 SQL 核心", 0), ("时序监控存储", 0), ("Iceberg 审计湖", 1), ("Redis 幂等缓存", 0), ("Kafka 金融总线", 0), ("不可篡改日志", 0)]),
            ("可观测与运维", [("OTel 全链路追踪", 0), ("资金链路监控", 0), ("SLA 错误预算", 0), ("GitOps 声明式", 0), ("SBOM 供应链", 1), ("SRE 应急指挥", 0)]),
            ("监管与牌照矩阵", [("GDPR 主权合规", 0), ("PSD2 / SCA 认证", 0), ("SOX 内控审计", 0), ("MAS / FCA 报备", 1), ("央行外汇申报", 0), ("AI 审计可解释", 2)]),
        ]),
    ]

    for ltitle, lcol, ly, lh, groups in layers:
        L.append(f'<rect x="24" y="{ly}" width="{main_w}" height="{lh}" rx="10" fill="{T["surface"]}" stroke="{lcol}" stroke-width="1.5"/>')
        L.append(f'<rect x="24" y="{ly}" width="7" height="{lh}" rx="3.5" fill="{lcol}"/>')
        L.append(f'<rect x="38" y="{ly-11}" width="{len(ltitle)*13+24}" height="22" rx="11" fill="{lcol}"/>')
        L.append(f'<text x="50" y="{ly+4}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FFFFFF">{esc(ltitle)}</text>')
        gn = len(groups)
        ggap = 12
        gw = (main_w - 36 - (gn - 1) * ggap) // gn
        for gi, (gname, items) in enumerate(groups):
            gx = 42 + gi * (gw + ggap)
            gy = ly + 18
            gh = lh - 26
            L.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="7" fill="{T["canvas"]}" stroke="{T["border_strong"]}" stroke-width="1"/>')
            L.append(f'<text x="{gx+10}" y="{gy+17}" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{lcol}">{esc(gname)}</text>')
            # Grid layout inside group
            cols = 3 if len(items) >= 5 else 2
            rows = (len(items) + cols - 1) // cols
            cw = (gw - 16 - (cols - 1) * 6) // cols
            ch = min(28, (gh - 28 - (rows - 1) * 5) // rows)
            for ii, (ilbl, ist) in enumerate(items):
                r, c = divmod(ii, cols)
                cx = gx + 8 + c * (cw + 6)
                cy = gy + 24 + r * (ch + 5)
                L.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="4" fill="{T["surface"]}" stroke="{lcol if ist==0 else T["ink_muted"]}" stroke-width="1"{dash_attr(ist)}/>')
                L.append(f'<text x="{cx+cw//2}" y="{cy+ch//2+4}" font-family="{FONT}" font-size="9.5" font-weight="600" fill="{T["ink"]}" text-anchor="middle">{esc(ilbl)}</text>')

    # Right Sidebar: Compliance & Org Culture
    sx, sy, sw, sh = 1664, 118, 232, 938
    L.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="10" fill="{T["surface"]}" stroke="{T["slate"]}" stroke-width="1.5"/>')
    L.append(f'<rect x="{sx+16}" y="{sy-11}" width="118" height="22" rx="11" fill="{T["slate"]}"/>')
    L.append(f'<text x="{sx+75}" y="{sy+4}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">合规与组织保障</text>')
    sections = [
        ("风险与合规文化", IND, ["零容忍资金差错", "三道防线机制", "监管沟通透明", "变更双人复核", "审计留痕文化"]),
        ("技术与行业影响", TEL, ["金融科技开源", "ISO 20022 贡献", "跨境清算白皮书", "安全漏洞赏金", "合规工程博客"]),
        ("人才与梯队建设", PLM, ["反洗钱专家培养", "账本内核导师制", "IC/M 双通道晋升", "值班轮岗机制", "跨法域协同"]),
        ("工程底线公理", COR, ["借贷必平铁律", "幂等设计优先", "数据主权隔离", "最小权限默认"]),
    ]
    cy = sy + 28
    for stitle, scol, sitems in sections:
        bh = 44 + len(sitems) * 34
        L.append(f'<rect x="{sx+14}" y="{cy}" width="{sw-28}" height="{bh}" rx="8" fill="{T["canvas"]}" stroke="{scol}" stroke-width="1.2"/>')
        L.append(f'<text x="{sx+sw//2}" y="{cy+24}" font-family="{FONT}" font-size="12" font-weight="800" fill="{scol}" text-anchor="middle">{esc(stitle)}</text>')
        for j, it in enumerate(sitems):
            iy = cy + 36 + j * 34
            L.append(f'<rect x="{sx+26}" y="{iy}" width="{sw-52}" height="26" rx="5" fill="{T["surface"]}" stroke="{T["border"]}" stroke-width="1"/>')
            L.append(f'<text x="{sx+sw//2}" y="{iy+17}" font-family="{FONT}" font-size="10.5" font-weight="600" fill="{T["ink"]}" text-anchor="middle">{esc(it)}</text>')
        cy += bh + 18

    L.append("</svg>")
    OUT.write_text("\n".join(L), encoding="utf-8")
    ET.parse(OUT)
    print(f"OK {OUT.name} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
