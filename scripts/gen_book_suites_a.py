#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 6 SVGs (#132-#137) completing the 4-view MECE sets for:
  - 《系统之美》: 132 Leverage Points Pyramid, 133 Delay Oscillation, 134 System Archetypes Matrix
  - 《DDIA》: 135 LSM-Tree vs B-Tree, 136 Failover & Fencing Sequence, 137 Event Replay Loop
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


def gen_132_leverage_points() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《系统之美》12 大杠杆点金字塔（Structure · 静态骨架）",
        "Donella Meadows · 从底层“调参数”（低效）到顶层“改规则 / 改目标 / 改心智范式”（四两拨千斤）",
        "一书四图 · 系统之美 2/4",
    )
    layers = [
        ("最高杠杆 · 心智与目标", "1. 超越范式  ·  2. 社会/组织范式  ·  3. 系统目标", "改变考核口径与根本价值观，整个组织行为瞬间重塑", 580, t["navy"], "#FFFFFF", "#CBD5E1"),
        ("高杠杆 · 规则与自组织", "4. 自组织能力  ·  5. 系统规则（奖惩/约束）  ·  6. 信息流结构", "让决策者看到实时反馈、调整门禁与权限规则", 780, t["indigo"]["fg"], "#FFFFFF", "#DBEAFE"),
        ("中杠杆 · 反馈回路设计", "7. 增强回路增益（R）  ·  8. 调节回路强度（B）  ·  9. 时间延迟长度（||）", "装上自动化 CI/CD 与告警，缩短反馈延迟", 980, t["teal"]["fg"], "#FFFFFF", "#D1FAE5"),
        ("低杠杆 · 物理与参数微调", "10. 存量流量结构  ·  11. 缓冲区大小  ·  12. 常数/参数/补贴标准", "90% 团队把精力耗在最底层（改数字、加人、堆服务器）", 1180, t["amber"]["bg"], t["amber"]["fg"], t["ink_secondary"]),
    ]
    cx = 700
    for i, (lt, items, desc, w, bg, fg, sfg) in enumerate(layers):
        y = 160 + i * 136
        L.append(f'<rect x="{cx-w/2}" y="{y}" width="{w}" height="114" rx="12" fill="{bg}" stroke="{t["border_strong"]}" stroke-width="1.4"/>')
        L.append(f'<text x="{cx}" y="{y+34}" font-family="{FONT}" font-size="16" font-weight="700" fill="{fg}" text-anchor="middle">{esc(lt)}</text>')
        L.append(f'<text x="{cx}" y="{y+64}" font-family="{FONT}" font-size="13" font-weight="600" fill="{sfg}" text-anchor="middle">{esc(items)}</text>')
        L.append(f'<text x="{cx}" y="{y+90}" font-family="{FONT}" font-size="11.5" fill="{sfg}" text-anchor="middle">{esc(desc)}</text>')

    L.append(arrow_v(62, 650, 178, t["indigo"]["fg"], sw=3, size=8))
    L.append(f'<text x="42" y="414" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle" transform="rotate(-90 42 414)">杠杆威力递增（低 → 高）</text>')

    L.append(f'<rect x="52" y="726" width="1296" height="46" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="754" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">配套阅读：结合 #98（存量-流量与 R/B 回路）看结构运转；越往上层阻力越大，但一旦拨动收益是数个数量级。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_133_delay_oscillation() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《系统之美》延迟效应与系统振荡波形图（Flow · 时序演化）",
        "同样的负反馈调节回路，仅因为“反馈延迟 ||”不同，就会演化出平稳收敛、超调震荡甚至失控崩溃",
        "一书四图 · 系统之美 3/4",
    )
    panels = [
        ("A. 短延迟 · 平稳收敛", "例：秒级自动扩缩容 / 实时指标告警", t["teal"],
         [(0,0.85),(0.12,0.52),(0.24,0.40),(0.38,0.49),(0.55,0.45),(0.75,0.45),(1,0.45)],
         "结果：迅速贴合目标线，成本与稳定性双优"),
        ("B. 中延迟 · 阻尼振荡", "例：季度招聘补人 / 供应链补货", t["amber"],
         [(0,0.85),(0.15,0.32),(0.28,0.18),(0.45,0.68),(0.62,0.34),(0.78,0.52),(1,0.44)],
         "结果：反复超调（招多裁少/库存过山车）"),
        ("C. 长延迟 · 剧烈发散", "例：年度绩效考核 / 缺失测试的技术债", t["coral"],
         [(0,0.75),(0.18,0.50),(0.35,0.88),(0.52,0.14),(0.70,0.96),(0.88,0.06),(1,0.94)],
         "结果：越用力纠偏越失控，最终引发系统崩盘"),
    ]
    pw, pg = 414, 27
    for i, (pt, ps, acc, pts, pnote) in enumerate(panels):
        px = 52 + i * (pw + pg)
        py, ph = 148, 496
        L.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="{t["canvas"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="{px}" y="{py}" width="{pw}" height="52" rx="12" fill="{acc["bg"]}"/>')
        L.append(f'<rect x="{px}" y="{py+32}" width="{pw}" height="20" fill="{acc["bg"]}"/>')
        L.append(f'<text x="{px+20}" y="{py+30}" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{acc["fg"]}">{esc(pt)}</text>')
        L.append(f'<text x="{px+20}" y="{py+76}" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}">{esc(ps)}</text>')

        # Plot box
        gx, gy, gw, gh = px + 26, py + 104, pw - 52, 310
        L.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="6" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>')
        # Target line
        ty = gy + gh * 0.55
        L.append(f'<line x1="{gx}" y1="{ty}" x2="{gx+gw}" y2="{ty}" stroke="{t["slate_a"]["fg"]}" stroke-width="1.4" stroke-dasharray="6,4"/>')
        L.append(f'<text x="{gx+gw-6}" y="{ty-6}" font-family="{FONT}" font-size="10" fill="{t["ink_muted"]}" text-anchor="end">目标水位</text>')
        # Curve
        poly = " ".join(f"{gx + x*gw:.1f},{gy + (1-y)*gh:.1f}" for x, y in pts)
        L.append(f'<polyline points="{poly}" fill="none" stroke="{acc["fg"]}" stroke-width="3.2" stroke-linejoin="round"/>')
        L.append(f'<rect x="{px+20}" y="{py+434}" width="{pw-40}" height="42" rx="8" fill="{acc["bg"]}"/>')
        L.append(f'<text x="{px+pw/2}" y="{py+460}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(pnote)}</text>')

    L.append(f'<rect x="52" y="680" width="1296" height="84" rx="12" fill="{t["navy"]}"/>')
    L.append(f'<text x="700" y="714" font-family="{FONT}" font-size="14.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">工程解药：当反馈延迟无法缩短时，必须主动“降低单次纠偏幅度”（阻尼控制 / 渐进灰度 / 双周复盘）</text>')
    L.append(f'<text x="700" y="742" font-family="{FONT}" font-size="12" fill="#93C5FD" text-anchor="middle">切忌“猛打方向盘”——在长延迟系统里，过度反应本身就是最大振荡源。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_134_archetypes() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《系统之美》6 大常见系统基模诊断矩阵（Compare · 模式识别）",
        "把反复出现的管理与架构顽疾归类为 6 种标准陷阱，直接对照右侧“破局杠杆”快速施救",
        "一书四图 · 系统之美 4/4",
    )
    items = [
        ("1. 饮鸩止渴 Fixes that Fail", "症状：临时 patch 见效快，几周后故障更重", "破局：停用临时止痛药，直攻根因与门禁", t["coral"]),
        ("2. 公地悲剧 Tragedy of Commons", "症状：共用数据库/集群被个别服务打爆", "破局：按租户设配额限流与内部计费", t["amber"]),
        ("3. 目标侵蚀 Eroding Goals", "症状：SLA 不达标就不断下调合格线", "破局：锁定绝对外部基准，禁止自降标准", t["plum"]),
        ("4. 富者愈富 Success to Successful", "症状：赢家拿走所有人力，边缘域彻底枯萎", "破局：设独立创新预算池保护新物种", t["indigo"]),
        ("5. 成长上限 Limits to Growth", "症状：猛推拉新但转化突然停滞甚至下滑", "破局：停止加码推力，转向消除留存瓶颈", t["teal"]),
        ("6. 恶性竞争 Escalation", "症状：两家无限打补贴战双双失血", "破局：切换差异化赛道（蓝海错位竞争）", t["coral"]),
    ]
    cw, ch, gx, gy = 414, 240, 27, 26
    for i, (title, sym, fix, acc) in enumerate(items):
        col, row = i % 3, i // 3
        x = 52 + col * (cw + gx)
        y = 148 + row * (ch + gy)
        L.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="12" fill="{t["canvas"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="{x}" y="{y}" width="{cw}" height="46" rx="12" fill="{acc["bg"]}"/>')
        L.append(f'<rect x="{x}" y="{y+28}" width="{cw}" height="18" fill="{acc["bg"]}"/>')
        L.append(f'<text x="{x+20}" y="{y+30}" font-family="{FONT}" font-size="14" font-weight="700" fill="{acc["fg"]}">{esc(title)}</text>')
        L.append(f'<rect x="{x+20}" y="{y+68}" width="{cw-40}" height="64" rx="8" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>')
        L.append(f'<text x="{x+34}" y="{y+95}" font-family="{FONT}" font-size="11" font-weight="700" fill="{t["ink_muted"]}">典型症状</text>')
        L.append(f'<text x="{x+34}" y="{y+118}" font-family="{FONT}" font-size="12" fill="{t["ink"]}">{esc(sym.replace("症状：", ""))}</text>')
        L.append(f'<rect x="{x+20}" y="{y+148}" width="{cw-40}" height="68" rx="8" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["border"]}" stroke-width="1"/>')
        L.append(f'<text x="{x+34}" y="{y+175}" font-family="{FONT}" font-size="11" font-weight="700" fill="{t["teal"]["fg"]}">破局杠杆</text>')
        L.append(f'<text x="{x+34}" y="{y+198}" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["ink"]}">{esc(fix.replace("破局：", ""))}</text>')

    L.append(f'<rect x="52" y="692" width="1296" height="72" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="734" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">《系统之美》四图完结：#132 杠杆点（骨架） → #133 延迟振荡（演化） → #98 存量流量回路（闭环） → #134 六大基模（诊断矩阵）</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_135_lsm_vs_btree() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《DDIA》存储引擎内核对照：LSM-Tree vs B-Tree（Structure）",
        "Martin Kleppmann 第 3 章核心 · 解释“追加写 + 合并压缩（写优）”与“原地更新页分裂（读优）”的物理差异",
        "一书四图 · DDIA 2/4",
    )
    # LEFT: LSM-Tree
    L.append(f'<rect x="52" y="136" width="626" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["indigo"]["border"]}" stroke-width="1.6"/>')
    L.append(f'<rect x="52" y="136" width="626" height="48" rx="12" fill="{t["indigo"]["fg"]}"/>')
    L.append(f'<rect x="52" y="164" width="626" height="20" fill="{t["indigo"]["fg"]}"/>')
    L.append(f'<text x="365" y="166" font-family="{FONT}" font-size="15.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">LSM-Tree（RocksDB / Cassandra · 写放大低）</text>')

    L.append(f'<rect x="120" y="210" width="220" height="68" rx="9" fill="{t["surface"]}" stroke="{t["indigo"]["fg"]}" stroke-width="1.6"/>')
    L.append(f'<text x="230" y="240" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">MemTable（内存跳表）</text>')
    L.append(f'<text x="230" y="262" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="middle">顺序写极快 · 阈值刷盘</text>')

    L.append(f'<rect x="386" y="210" width="220" height="68" rx="9" fill="{t["amber"]["bg"]}" stroke="{t["amber"]["fg"]}" stroke-width="1.4"/>')
    L.append(f'<text x="496" y="240" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["amber"]["fg"]}" text-anchor="middle">WAL 追加日志（盘）</text>')
    L.append(f'<text x="496" y="262" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="middle">崩溃恢复防丢数据</text>')

    L.append(arrow_v(230, 278, 326, t["indigo"]["fg"]))
    # SSTable tiers
    for ti, (lbl, desc, w) in enumerate([("L0 SSTable（重叠有序段）", "刚 Flush 下来的不可变文件", 440), ("L1 SSTable（范围不重叠）", "后台 Compaction 归并去重", 480), ("L2 SSTable（冷数据大层）", "高压缩率 · 顺序扫描友好", 520)]):
        ty = 326 + ti * 86
        L.append(f'<rect x="{365-w/2}" y="{ty}" width="{w}" height="64" rx="8" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["border"]}" stroke-width="1.4"/>')
        L.append(f'<text x="365" y="{ty+28}" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">{lbl}</text>')
        L.append(f'<text x="365" y="{ty+50}" font-family="{FONT}" font-size="11" fill="{t["ink_secondary"]}" text-anchor="middle">{desc}</text>')
        if ti < 2:
            L.append(arrow_v(365, ty + 64, ty + 86, t["indigo"]["fg"]))

    L.append(f'<rect x="102" y="608" width="526" height="78" rx="9" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2"/>')
    L.append(f'<text x="365" y="638" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">读优化：Bloom Filter（过滤不存在 key）+ 稀疏索引</text>')
    L.append(f'<text x="365" y="664" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">优势：高吞吐写入 · 更佳压缩率 ｜ 短板：后台合并毛刺</text>')

    # RIGHT: B-Tree
    L.append(f'<rect x="722" y="136" width="626" height="580" rx="12" fill="{t["canvas"]}" stroke="{t["teal"]["border"]}" stroke-width="1.6"/>')
    L.append(f'<rect x="722" y="136" width="626" height="48" rx="12" fill="{t["teal"]["fg"]}"/>')
    L.append(f'<rect x="722" y="164" width="626" height="20" fill="{t["teal"]["fg"]}"/>')
    L.append(f'<text x="1035" y="166" font-family="{FONT}" font-size="15.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">B-Tree（PostgreSQL / InnoDB · 读延迟稳）</text>')

    # Root node
    L.append(f'<rect x="895" y="218" width="280" height="58" rx="9" fill="{t["surface"]}" stroke="{t["teal"]["fg"]}" stroke-width="2"/>')
    L.append(f'<text x="1035" y="252" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">Root Page [ 100 | 300 | 500 ]</text>')
    # Internal nodes
    for ix, txt in [(860, "Internal [ 10..90 ]"), (1035, "Internal [ 110..290 ]"), (1210, "Internal [ 310..600 ]")]:
        L.append(f'<line x1="1035" y1="276" x2="{ix}" y2="334" stroke="{t["teal"]["border"]}" stroke-width="1.8"/>')
        L.append(f'<rect x="{ix-78}" y="334" width="156" height="54" rx="8" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["fg"]}" stroke-width="1.4"/>')
        L.append(f'<text x="{ix}" y="366" font-family="{FONT}" font-size="11" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{txt}</text>')
    # Leaf pages
    for lx, txt in [(812, "Leaf 1..30"), (924, "Leaf 31..90"), (1036, "Leaf 110..200"), (1148, "Leaf 201..290"), (1260, "Leaf 310..600")]:
        L.append(f'<rect x="{lx-50}" y="446" width="100" height="72" rx="7" fill="{t["surface"]}" stroke="{t["teal"]["fg"]}" stroke-width="1.4"/>')
        L.append(f'<text x="{lx}" y="478" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">{txt}</text>')
        L.append(f'<text x="{lx}" y="499" font-family="{FONT}" font-size="9.5" fill="{t["ink_muted"]}" text-anchor="middle">4KB–16KB 页</text>')

    L.append(f'<rect x="780" y="544" width="510" height="44" rx="8" fill="{t["amber"]["bg"]}" stroke="{t["amber"]["fg"]}" stroke-width="1.3"/>')
    L.append(f'<text x="1035" y="571" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["amber"]["fg"]}" text-anchor="middle">WAL 重做日志 + 原地覆盖写（防页分裂断电半写）</text>')

    L.append(f'<rect x="772" y="608" width="526" height="78" rx="9" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2"/>')
    L.append(f'<text x="1035" y="638" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">强点：每个 Key 仅存在唯一位置，锁与事务实现直观</text>')
    L.append(f'<text x="1035" y="664" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">优势：点查 P99 稳定（3–4 层树高）｜ 短板：随机写放大</text>')

    L.append(f'<rect x="52" y="736" width="1296" height="40" rx="8" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="761" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">选型口诀：高频日志/时序/写多读少选 LSM-Tree；强事务 OLTP / 稳定点查与范围更新选 B-Tree。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_136_failover() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《DDIA》主从复制故障切换与脑裂防护（Flow · 时序演进）",
        "分布式共识核心时序：从旧主心跳失联、多数派选举新主，到 Fencing Token 拦截“僵尸主”脏写",
        "一书四图 · DDIA 3/4",
    )
    actors = [("Client 客户端", 170, t["slate_a"]), ("Old Leader (Epoch 1)", 480, t["coral"]), ("New Leader (Epoch 2)", 810, t["indigo"]), ("Storage / Quorum", 1140, t["teal"])]
    for name, ax, acc in actors:
        L.append(f'<rect x="{ax-116}" y="138" width="232" height="44" rx="8" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{ax}" y="165" font-family="{FONT}" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">{name}</text>')
        L.append(f'<line x1="{ax}" y1="182" x2="{ax}" y2="690" stroke="{acc["border"]}" stroke-width="2" stroke-dasharray="6,4"/>')

    steps = [
        (232, 480, 1140, "1. 旧主 GC STW 暂停，心跳超时失联", t["coral"]),
        (298, 1140, 810, "2. Quorum 超过半数投票选举新主（Epoch = 2）", t["indigo"]),
        (364, 170, 810, "3. 路由切流：客户端向新主写入（携带 Token = 2）", t["indigo"]),
        (430, 810, 1140, "4. 存储层接受 Token = 2 写入，更新 max_token = 2", t["teal"]),
        (506, 480, 1140, "5. ⚠ 旧主恢复苏醒，仍自以为是 Leader，带 Token = 1 写入", t["coral"]),
        (572, 1140, 480, "6. ✓ Fencing Token 校验拒绝（1 < max_token 2）！阻断脑裂脏写", t["teal"]),
        (638, 480, 810, "7. 旧主退位降级为 Follower，拉取差异日志追平状态", t["slate_a"]),
    ]
    for y, x1, x2, lbl, acc in steps:
        L.append(arrow_h(x1, x2, y, acc["fg"], sw=2.2, size=7))
        mx = (x1 + x2) / 2
        L.append(f'<rect x="{mx-188}" y="{y-26}" width="376" height="22" rx="11" fill="{acc["bg"]}" stroke="{acc["border"]}" stroke-width="1"/>')
        L.append(f'<text x="{mx}" y="{y-11}" font-family="{FONT}" font-size="11" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(lbl)}</text>')

    L.append(f'<rect x="52" y="716" width="1296" height="52" rx="10" fill="{t["navy"]}"/>')
    L.append(f'<text x="700" y="747" font-family="{FONT}" font-size="13" font-weight="600" fill="#F8FAFC" text-anchor="middle">铁律：永远不要相信“进程自己认为自己是 Leader”；必须由底层存储通过单调递增的 Fencing Token（Epoch）做最终裁决。</text>')
    L.append("</svg>")
    return "\n".join(L)


def gen_137_event_replay() -> str:
    W, H = 1400, 820
    t = TOKENS
    L = header(
        W, H,
        "《DDIA》事件流重放与物化视图闭环（Loop · 反馈闭环）",
        "Martin Kleppmann 第 11 章终极范式：以不可变事实日志为唯一真源，派生并随时重建所有下游读视图",
        "一书四图 · DDIA 4/4",
    )
    # Left Write Path
    L.append(f'<rect x="52" y="294" width="214" height="148" rx="12" fill="{t["surface"]}" stroke="{t["indigo"]["fg"]}" stroke-width="1.8"/>')
    L.append(f'<text x="159" y="348" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">写路径 Commands</text>')
    L.append(f'<text x="159" y="378" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}" text-anchor="middle">下单 / 扣库存 / 支付</text>')
    L.append(f'<text x="159" y="404" font-family="{FONT}" font-size="11" fill="{t["ink_muted"]}" text-anchor="middle">只校验业务不变量</text>')

    L.append(arrow_h(266, 338, 368, t["indigo"]["fg"], sw=2.4))

    # Central Immutable Append-Only Log
    L.append(f'<rect x="338" y="246" width="356" height="244" rx="12" fill="{t["navy"]}"/>')
    L.append(f'<text x="516" y="286" font-family="{FONT}" font-size="15" font-weight="700" fill="#FFFFFF" text-anchor="middle">唯一真源 · Append-Only Log</text>')
    L.append(f'<text x="516" y="310" font-family="{FONT}" font-size="11.5" fill="#93C5FD" text-anchor="middle">Kafka / Event Log（不可变事实）</text>')
    for i in range(5):
        bx = 362 + i * 62
        L.append(f'<rect x="{bx}" y="338" width="54" height="72" rx="6" fill="#1E293B" stroke="#60A5FA" stroke-width="1.4"/>')
        L.append(f'<text x="{bx+27}" y="379" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#E0F2FE" text-anchor="middle">e{i+1}</text>')
    L.append(f'<text x="516" y="452" font-family="{FONT}" font-size="11.5" fill="#CBD5E1" text-anchor="middle">支持任意时间点 Offset 重放（Replay）</text>')

    # 3 Derived Materialized Views on right
    views = [
        (170, "OLTP 读视图（Postgres / Redis）", "订单详情页 · 低延迟点查", t["teal"]),
        (312, "全文检索视图（Elasticsearch）", "多维筛选 · 即时索引", t["amber"]),
        (454, "分析数仓视图（ClickHouse / 湖仓）", "实时 GMV 大盘 · Cohort", t["plum"]),
    ]
    for vy, vt, vd, acc in views:
        L.append(f'<polyline points="694,368 764,368 764,{vy+56} 834,{vy+56}" fill="none" stroke="{acc["fg"]}" stroke-width="2"/>')
        L.append(arrow_h(822, 834, vy + 56, acc["fg"], sw=2, size=6))
        L.append(f'<rect x="834" y="{vy}" width="514" height="112" rx="12" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="1.6"/>')
        L.append(f'<text x="862" y="{vy+42}" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{acc["fg"]}">{esc(vt)}</text>')
        L.append(f'<text x="862" y="{vy+72}" font-family="{FONT}" font-size="12" fill="{t["ink_secondary"]}">{esc(vd)}</text>')
        L.append(f'<rect x="1202" y="{vy+38}" width="124" height="28" rx="14" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1"/>')
        L.append(f'<text x="1264" y="{vy+56}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">可随时重建</text>')

    # Feedback Replay Loop back to Log
    L.append(f'<polyline points="1090,566 1090,642 516,642 516,490" fill="none" stroke="{t["indigo"]["fg"]}" stroke-width="2.2" stroke-dasharray="7,4"/>')
    L.append(arrow_v(516, 504, 490, t["indigo"]["fg"], sw=2.2, size=7))
    L.append(f'<rect x="614" y="624" width="372" height="34" rx="17" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["fg"]}" stroke-width="1.4"/>')
    L.append(f'<text x="800" y="646" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">↺ 闭环：新需求/修复 Bug → 重置 Offset → 从头重放重建新视图</text>')

    L.append(f'<rect x="52" y="704" width="1296" height="62" rx="10" fill="{t["tint"]}"/>')
    L.append(f'<text x="700" y="730" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle">《DDIA》四图完结：#135 存储内核（骨架） → #136 故障切换（时序） → #137 事件重放（闭环） → #115 CAP/PACELC（权衡）</text>')
    L.append(f'<text x="700" y="751" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}" text-anchor="middle">衍生数据（Derived Data）思维：数据库只是日志在某个时刻的缓存快照。</text>')
    L.append("</svg>")
    return "\n".join(L)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("132-suite-systems-12-leverage-points.svg", gen_132_leverage_points()),
        ("133-suite-systems-delay-oscillation.svg", gen_133_delay_oscillation()),
        ("134-suite-systems-archetypes-matrix.svg", gen_134_archetypes()),
        ("135-suite-ddia-lsm-vs-btree.svg", gen_135_lsm_vs_btree()),
        ("136-suite-ddia-failover-fencing.svg", gen_136_failover()),
        ("137-suite-ddia-event-replay-loop.svg", gen_137_event_replay()),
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
