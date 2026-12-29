#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build 4-Axis Taxonomy Catalog (5 Domains x 6 Styles x 4 Pillars x Collection + curated),
Golden 30 SVG Library, and standalone offline gallery.html.
"""
import html
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOARDS_FILE = ROOT / "boards.json"
GOLDEN_DIR = ROOT / "golden"
CATALOG_FILE = ROOT / "catalog.json"
GALLERY_FILE = ROOT / "gallery.html"

CANONICAL_DOMAINS = (
    "Strategy & Finance",
    "Product, Market & Sales",
    "Software & Cloud Arch",
    "AI, LLM & Data",
    "Org, Mgmt & Career",
)

CANONICAL_STYLES = (
    "ds-executive",
    "editorial-journal",
    "sketch-handdrawn",
    "tool-native",
    "dark-cockpit",
    "isometric-metaphor",
    "academic-paper",
)

# 32 pure-primitive / redundant-syntax / stress-test / superseded boards excluded from curated view
EXCLUDED_IDS = (
    set(range(24, 39))
    | {9, 10, 13, 15, 17, 18, 20, 21, 22, 23, 162, 11, 12, 50, 51, 64, 65}
)

PERSONAL_IDS = {1, 2, 3, 4, 5, 6, 7, 66, 83, 84, 85, 86, 87, 88, 89, 90, 91}

# Curated Golden 30 Templates mapped onto the 5 canonical Domains
GOLDEN_META = {
    1:   ("Strategy & Finance", "structure", ["house", "strategy", "saas", "north-star", "roof"], "AI-Native 全球 SaaS 战略屋（北极星公式/三大战役/四柱/底线护栏）"),
    2:   ("Strategy & Finance", "structure", ["panorama", "evolution", "executive", "p0"], "高管汇报级降噪演进全景图，只高亮 3 个 P0 核心战役"),
    84:  ("Strategy & Finance", "flow", ["roadmap", "quarterly", "calibration", "annual"], "年度多轨路线图（近强承诺 · 中校准 · 远固化）"),
    129: ("Strategy & Finance", "structure", ["good-strategy", "kernel", "diagnosis", "rumelt"], "用“诊断→指导方针→连贯行动”拦截空洞口号式规划"),
    174: ("Strategy & Finance", "flow", ["pnl", "sankey", "margin", "rule-of-40", "cfo", "finance"], "高管损益表（P&L）桑基流与 AI 毛利敏感度拆解"),

    46:  ("Software & Cloud Arch", "structure", ["c4", "container", "architecture", "system"], "C4 模型容器级缩放架构（面向研发与评审对齐）"),
    56:  ("Software & Cloud Arch", "structure", ["eraser", "k8s", "cloud", "mesh", "eks"], "云原生多 AZ K8s / Service Mesh 生产拓扑（Eraser.io 风）"),
    62:  ("Software & Cloud Arch", "structure", ["d2", "schema", "sql", "kafka", "outbox"], "关系型数据库表 + Kafka 事件 Schema 强类型结构图"),
    63:  ("Software & Cloud Arch", "flow", ["darkmode", "streaming", "realtime", "fraud"], "暗色高对比度高管大屏风实时流控/风控架构"),
    83:  ("Software & Cloud Arch", "flow", ["observability", "blindspot", "monitoring", "fix"], "系统流转链路 + 红框瓶颈/盲区 + 底部断点修复卡"),
    87:  ("Software & Cloud Arch", "structure", ["frontend", "left-accent", "dense", "layers"], "100+ 模块高密度分层架构（左色条 + 90% 中性克制色阶）"),
    91:  ("Software & Cloud Arch", "compare_position", ["before-after", "migration", "slo", "hybrid"], "架构演进深度对照（Before → 3 跃迁动作 → After + SLO 收益）"),
    94:  ("Software & Cloud Arch", "structure", ["doma", "microservices", "uber", "gateway"], "Uber DOMA 领域分层微服务架构（5 层单向依赖 + Gateway）"),
    150: ("Software & Cloud Arch", "structure", ["flame-graph", "cpu", "latency", "profiling", "perf"], "Brendan Gregg CPU/延迟剖析火焰图（一眼定位最宽平顶热点）"),
    151: ("Software & Cloud Arch", "structure", ["heatmap", "topology", "blast-radius", "sre", "p99"], "服务调用热力节点爆炸半径拓扑图（4 阶健康色阶）"),
    165: ("Software & Cloud Arch", "flow", ["otel", "trace", "waterfall", "span", "critical-path"], "OpenTelemetry 分布式链路追踪 Span 瀑布图与关键路径拆解"),

    66:  ("AI, LLM & Data", "structure", ["ai-native", "sdlc", "engineering", "poster"], "AI-Native 工程体系全景海报（SDLC + 5 层能力柱 + 演进阶梯）"),
    73:  ("AI, LLM & Data", "flow", ["llm", "inference", "pd-disagg", "kv-cache", "vllm"], "大模型高性能推理 serving（PD 分离 / PagedAttention / 投机解码）"),
    74:  ("AI, LLM & Data", "loop", ["rag", "eval", "guardrails", "agent", "llmops"], "企业级 Agent/RAG 在线护栏与离线评测控制面"),
    168: ("AI, LLM & Data", "structure", ["multi-agent", "context-engineering", "memory", "mcp", "hitl"], "多智能体 4 拓扑 × Context 预算条 × 三层记忆 × MCP 工具总线"),
    171: ("AI, LLM & Data", "loop", ["feature-store", "mlops", "drift", "retrain", "point-in-time"], "特征平台 Online/Offline 一致性 × 模型漂移与自动重训闭环"),

    116: ("Product, Market & Sales", "compare_position", ["marimekko", "market-share", "mckinsey", "region"], "不等宽区域市场规模 × 品牌份额堆叠图（Marimekko）"),
    117: ("Product, Market & Sales", "compare_position", ["gartner", "magic-quadrant", "hype-cycle"], "魔力象限厂商定位 + AI 技术成熟度曲线双联图"),
    118: ("Product, Market & Sales", "compare_position", ["cohort", "retention", "payback", "ltv", "cac"], "队列留存热力表（微笑曲线）× LTV/CAC 回收期曲线"),
    119: ("Product, Market & Sales", "compare_position", ["arr", "waterfall", "bridge", "ndr", "board"], "董事会 ARR/GMV 增长归因桥接瀑布图"),
    122: ("Product, Market & Sales", "flow", ["journey", "emotion", "ux", "painpoint"], "带情绪波动曲线的端到端用户旅程图（定位谷底痛点）"),

    92:  ("Org, Mgmt & Career", "compare_position", ["situational-leadership", "xy", "curve", "s1-s4"], "情境领导二维曲线坐标图（S1–S4 × D1–D4）"),
    98:  ("Org, Mgmt & Career", "loop", ["systems", "stock-flow", "cld", "delay", "meadows"], "《系统之美》存量-流量管道 + R/B 增强调节回路与延迟"),
    99:  ("Org, Mgmt & Career", "structure", ["team-topologies", "org", "platform", "xaas"], "《团队拓扑》4 团队形态 × 3 交互模式架构图"),
    103: ("Org, Mgmt & Career", "compare_position", ["kano", "xy", "curve", "priority", "delighter"], "《魅力质量理论》Kano 需求二维曲线 + 时间衰减"),
}


def chapter_of(bid: int) -> str:
    if 1 <= bid <= 7: return "Ch01 核心战略与业务架构"
    if 8 <= bid <= 23: return "Ch02 视觉组件与多引擎语法"
    if 24 <= bid <= 38: return "Ch03 Editorial-Figure 15 型"
    if 39 <= bid <= 45: return "Ch04 Sketch-Figure 7 型"
    if 46 <= bid <= 55: return "Ch05 社区经典架构图谱"
    if 56 <= bid <= 63: return "Ch06 专业画图工具风格"
    if 64 <= bid <= 74: return "Ch07 商业/产品/运营/大模型"
    if 75 <= bid <= 84: return "Ch08 高密度文档与年度规划"
    if 85 <= bid <= 91: return "Ch09 过往实战结构精选"
    if 92 <= bid <= 103: return "Ch10 湾区范式与书籍蒸馏"
    if 104 <= bid <= 115: return "Ch11 经典书籍全集补完"
    if 116 <= bid <= 125: return "Ch12 咨询级市场与产品汇报"
    if 126 <= bid <= 131: return "Ch13 决策与产品书籍扩展"
    if 132 <= bid <= 149: return "Ch14 「一书四图」拆书专题"
    if 150 <= bid <= 156: return "Ch15 性能火焰图、拓扑与人月神话"
    if 157 <= bid <= 164: return "Ch16 Nano 复刻、地理聚类、500节点压测与社区工具补齐"
    if 165 <= bid <= 176: return "Ch17 终局闭环：SRE/IAM/Multi-Agent/4D并行/实验与高管财务"
    if 177 <= bid <= 182: return "Ch18 Nano Banana 爆款视觉范式专题"
    if 183 <= bid <= 191: return "Ch19 开公司与职场全职能全景专题"
    if 192 <= bid <= 205: return "Ch20 对抗式与换镜式高阶思维图谱"
    if 206 <= bid <= 217: return "Ch21 顶会论文高频与中频配图专题"
    if 218 <= bid <= 229: return "Ch22 全学科学术论文配图扩展"
    return "Ch23 五大厂视觉范式精选"


def infer_domain(bid: int, title: str) -> str:
    if bid in GOLDEN_META:
        return GOLDEN_META[bid][0]
    t = title.lower()
    if bid in (209, 215, 222, 223, 231, 234):
        return "Software & Cloud Arch"
    if bid in (217, 228, 229):
        return "Strategy & Finance"
    if bid == 227:
        return "Org, Mgmt & Career"
    if bid in (51, 52, 65, 66, 72, 73, 74, 81, 89, 152, 168, 169, 170, 171, 179, 180, 206, 207, 208, 210, 211, 212, 213, 214, 216, 218, 219, 220, 221, 224, 225, 226, 230, 232, 233) or any(
        k in t for k in ("llm", "大模型", "agent", "rag", "推理", "训练", "多智能体", "4d 并行", "lakehouse", "数仓", "特征平台", "mlops", "a/b 实验", "血缘", "ai ", "周期表")
    ):
        return "AI, LLM & Data"
    if bid in (1, 2, 7, 54, 64, 67, 68, 84, 90, 102, 104, 106, 129, 141, 142, 143, 174, 175, 181, 183, 184, 185, 201, 202, 203, 204) or any(
        k in t for k in ("战略", "蓝海", "五力", "损益", "p&l", "三地平线", "商业模式", "单位经济", "商业闭环", "cap table", "跑道", "跨境出海", "激励错配", "博弈", "明确不做", "止损", "bcg", "wardley", "economist")
    ):
        return "Strategy & Finance"
    if bid in (5, 6, 53, 59, 69, 70, 71, 95, 97, 101, 103, 105, 107, 108, 109, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 131, 147, 148, 149, 161, 173, 177, 186, 187, 188, 197) or any(
        k in t for k in ("市场", "marimekko", "gartner", "cohort", "arr", "定价", "领结", "旅程", "竞品", "用户", "kano", "定位", "aarrr", "meddpicc", "销售管道", "供应链", "四流错位", "漏斗", "bento", "创新集群")
    ):
        return "Product, Market & Sales"
    if bid in (12, 17, 44, 60, 92, 93, 98, 99, 100, 110, 111, 112, 128, 130, 132, 133, 134, 138, 139, 140, 146, 153, 154, 155, 156, 176, 182, 189, 190, 191, 194, 199, 200, 205) or any(
        k in t for k in ("组织", "团队", "人月神话", "系统之美", "okr", "cynefin", "决策树", "关键路径", "cpm", "风险热力", "情境领导", "复盘", "9-box", "九宫格", "职级", "向上管理", "康威", "五角色", "四权", "验尸", "六格漫画")
    ):
        return "Org, Mgmt & Career"
    return "Software & Cloud Arch"


def infer_style(bid: int) -> str:
    if (206 <= bid <= 229) or bid == 233:
        return "academic-paper"
    if bid == 230:
        return "editorial-journal"
    if bid == 232:
        return "isometric-metaphor"
    if bid in (231, 234):
        return "ds-executive"
    if bid == 63:
        return "dark-cockpit"
    if (39 <= bid <= 45) or bid in (163, 182):
        return "sketch-handdrawn"
    if (14 <= bid <= 23) or (56 <= bid <= 62) or bid == 164:
        return "tool-native"
    if (24 <= bid <= 38) or bid in (161, 177, 181):
        return "editorial-journal"
    if bid in (178, 179, 180):
        return "isometric-metaphor"
    return "ds-executive"


def infer_pillar(title: str) -> str:
    t = title.lower()
    if any(m in t for m in ("（loop）", "(loop)", "editorial · cycle", "cycle")):
        return "loop"
    if any(m in t for m in ("（flow）", "(flow)", "editorial · flow", "editorial · sequence", "editorial · timeline", "editorial · milestones")):
        return "flow"
    if any(m in t for m in ("（compare）", "(compare)", "editorial · compare", "editorial · matrix", "editorial · bars", "editorial · line", "editorial · roofline", "matrix_diff")):
        return "compare_position"
    if any(m in t for m in ("（structure）", "(structure)", "editorial · layers", "editorial · stack", "editorial · table", "editorial · tree", "editorial · graph")):
        return "structure"
    if any(k in t for k in ("飞轮", "闭环", "回路", "loop", "hook", "eval", "护栏", "radix", "重训")):
        return "loop"
    if any(k in t for k in ("对比", "对照", "矩阵", "象限", "气泡", "蝴蝶", "瀑布桥", "arr 桥接", "曲线", "marimekko", "kano", "cohort", "计分卡", "迁移", "before", "diff", "光谱", "领结", "三地平线", "没有银弹")):
        return "compare_position"
    if any(k in t for k in ("流", "漏斗", "路线", "时序", "sequence", "gantt", "旅程", "journey", "vsm", "state", "状态", "推理", "训练", "timeline", "swimlane", "泳道", "蓝图", "blueprint", "瀑布图", "关键路径", "发布")):
        return "flow"
    return "structure"


STRUCTURE_MAP = {
    "structure": "hierarchy-topology",
    "flow": "flow-sequence",
    "loop": "loop-feedback",
    "compare_position": "matrix-compare",
}

CANONICAL_STRUCTURES = ("hierarchy-topology", "flow-sequence", "loop-feedback", "matrix-compare")

STRUCTURE_OVERRIDES = {
    54: "matrix-compare", 104: "matrix-compare", 109: "matrix-compare",
    110: "matrix-compare", 112: "matrix-compare", 123: "matrix-compare",
    127: "matrix-compare", 141: "matrix-compare", 189: "matrix-compare",
    203: "matrix-compare",
    93: "flow-sequence", 105: "flow-sequence", 108: "flow-sequence",
    126: "loop-feedback",
    206: "hierarchy-topology", 207: "matrix-compare", 208: "matrix-compare",
    209: "matrix-compare", 210: "matrix-compare", 211: "flow-sequence",
    212: "matrix-compare", 213: "flow-sequence", 214: "hierarchy-topology",
    215: "hierarchy-topology", 216: "matrix-compare", 217: "hierarchy-topology",
    218: "matrix-compare", 219: "matrix-compare", 220: "matrix-compare",
    221: "flow-sequence", 222: "matrix-compare", 223: "hierarchy-topology",
    224: "loop-feedback", 225: "hierarchy-topology", 226: "flow-sequence",
    227: "flow-sequence", 228: "matrix-compare", 229: "hierarchy-topology",
    230: "flow-sequence", 231: "hierarchy-topology", 232: "loop-feedback",
    233: "loop-feedback", 234: "hierarchy-topology",
}

# Astra Structural Utility Audit + Ch21-22 Academic + Ch23 Big-Tech Labs (S=99, A=47 => Curated=146)
S_TIER_IDS = {
    1,2,3,4,5,6,7,8,40,42,45,46,48,53,54,56,58,59,62,63,66,72,73,74,77,80,82,
    83,84,85,86,87,88,89,90,91,92,93,94,98,99,100,101,103,104,108,113,115,116,
    117,118,119,120,122,129,150,151,152,161,165,168,171,174,176,177,178,180,
    181,182,196,
    206,207,208,209,210,211,212,213,214,215,216,217,
    218,219,220,221,222,223,224,225,226,227,228,229,
    230,231,232,233,234,
}
A_TIER_IDS = {
    47,49,52,55,57,60,61,67,71,79,81,95,96,97,102,105,106,110,111,114,121,125,
    128,130,135,136,159,163,164,166,167,169,170,172,173,175,179,183,184,185,
    186,188,189,192,195,197,198,
}
assert len(S_TIER_IDS) == 99, f"Expected 99 S-Tier, got {len(S_TIER_IDS)}"
assert len(A_TIER_IDS) == 47, f"Expected 47 A-Tier, got {len(A_TIER_IDS)}"
assert not (S_TIER_IDS & A_TIER_IDS), "S_TIER_IDS and A_TIER_IDS overlap!"


def infer_structure(bid: int, title: str, raw_pillar: str | None = None) -> str:
    if bid in STRUCTURE_OVERRIDES:
        return STRUCTURE_OVERRIDES[bid]
    p = raw_pillar if raw_pillar is not None else infer_pillar(title)
    return STRUCTURE_MAP.get(p, "hierarchy-topology")


def infer_tier(bid: int) -> str:
    if bid in S_TIER_IDS:
        return "S"
    if bid in A_TIER_IDS:
        return "A"
    return "archive"


CURATED_IDS = S_TIER_IDS | A_TIER_IDS


def main():
    boards = json.loads(BOARDS_FILE.read_text(encoding="utf-8"))
    if GOLDEN_DIR.exists():
        shutil.rmtree(GOLDEN_DIR)
    GOLDEN_DIR.mkdir(parents=True, exist_ok=True)

    catalog = []
    golden_count = 0
    curated_count = 0
    for b in boards:
        bid = b["id"]
        src_rel = b["source"]
        src_abs = ROOT / src_rel
        ch = chapter_of(bid)
        domain = infer_domain(bid, b["title"])
        style = infer_style(bid)
        curated = bid in CURATED_IDS
        if curated:
            curated_count += 1
        if bid in GOLDEN_META:
            _, raw_pillar, tags, use_when = GOLDEN_META[bid]
            structure = infer_structure(bid, b["title"], raw_pillar)
            golden_rel = f"golden/{src_abs.name}"
            shutil.copy2(src_abs, ROOT / golden_rel)
            golden_count += 1
        else:
            structure = infer_structure(bid, b["title"])
            slug_parts = [p for p in src_abs.stem.split("-")[1:] if p]
            tags = list(dict.fromkeys([b["format"], style, structure] + slug_parts[:5]))
            use_when = f"[{domain} · {style} · {structure}] 适用于「{b['title']}」"

        tier = infer_tier(bid)
        assert domain in CANONICAL_DOMAINS, f"Invalid domain {domain} for #{bid}"
        assert style in CANONICAL_STYLES, f"Invalid style {style} for #{bid}"
        assert structure in CANONICAL_STRUCTURES, f"Invalid structure {structure} for #{bid}"
        catalog.append({
            "id": bid,
            "title": b["title"],
            "chapter": ch,
            "domain": domain,
            "structure": structure,
            "style": style,
            "tier": tier,
            "curated": curated,
            "format": b["format"],
            "source": src_rel,
            "golden_path": golden_rel if bid in GOLDEN_META else None,
            "token": b["token"],
            "tags": tags,
            "use_when": use_when,
        })

    total = len(catalog)
    CATALOG_FILE.write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"WROTE {CATALOG_FILE} ({total} total, {curated_count} curated, {golden_count} golden)")

    golden_cards = []
    for item in catalog:
        if not item["golden_path"]:
            continue
        svg_raw = (ROOT / item["golden_path"]).read_text(encoding="utf-8")
        data_attr = html.escape(f"{item['title']} {' '.join(item['tags'])} {item['domain']} {item['structure']} {item['style']} tier:{item['tier']} {item['use_when']}".lower())
        golden_cards.append(f"""
        <div class="card" data-domain="{html.escape(item['domain'])}" data-structure="{html.escape(item['structure'])}" data-style="{html.escape(item['style'])}" data-tier="{html.escape(item['tier'])}" data-curated="true" data-search="{data_attr}" data-path="{html.escape(item['golden_path'])}" data-title="{html.escape(item['title'])}" onclick="openModal(this)">
          <div class="thumb">{svg_raw}</div>
          <div class="meta">
            <div class="row">
              <span class="badge">#{item['id']:03d} · {html.escape(item['domain'])}</span>
              <span class="pill">{html.escape(item['tier'])} · {html.escape(item['style'])}</span>
            </div>
            <h3>{html.escape(item['title'])}</h3>
            <p>{html.escape(item['use_when'])}</p>
            <code>{html.escape(item['golden_path'])}</code>
          </div>
        </div>""")

    all_rows = []
    for item in catalog:
        tlabel = {"S": "S · 核心", "A": "A · 变体", "archive": "归档"}[item["tier"]]
        gmark = f"⭐ {tlabel}" if item["golden_path"] else tlabel
        p = item["golden_path"] or item["source"]
        all_rows.append(
            f'<tr data-domain="{html.escape(item["domain"])}" data-structure="{html.escape(item["structure"])}" '
            f'data-style="{html.escape(item["style"])}" data-tier="{html.escape(item["tier"])}" data-curated="{str(item["curated"]).lower()}" '
            f'data-search="{html.escape((item["title"] + " " + item["domain"] + " " + item["structure"] + " " + item["style"] + " " + " ".join(item["tags"])).lower())}">'
            f'<td>#{item["id"]:03d}</td><td>{html.escape(item["domain"])}</td><td>{html.escape(item["structure"])}</td>'
            f'<td>{html.escape(item["style"])}</td><td><b>{html.escape(item["title"])}</b></td>'
            f'<td><code>{html.escape(p)}</code> <button class="cpy" onclick="event.stopPropagation();copyText(\'{html.escape(p)}\')">复制</button></td>'
            f'<td>{gmark}</td></tr>'
        )

    dom_opts = "".join(f'<option value="{html.escape(d)}">{html.escape(d)}</option>' for d in CANONICAL_DOMAINS)
    sty_opts = "".join(f'<option value="{html.escape(s)}">{html.escape(s)}</option>' for s in CANONICAL_STYLES)

    gallery_html = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"/>
<title>Feishu Diagram Studio · 5 Domain × 4 Structure × 6 Style (S+A 精编 {curated_count} / 全量 {total})</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", sans-serif; background: #FAFAF9; color: #111827; }}
  header {{ background: #0F172A; color: #fff; padding: 26px 36px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px; }}
  header h1 {{ margin: 0; font-size: 21px; }}
  header p {{ margin: 6px 0 0; color: #94A3B8; font-size: 13px; }}
  .controls {{ display: flex; flex-wrap: wrap; gap: 8px; padding: 14px 36px; background: #fff; border-bottom: 1px solid #E5E7EB; position: sticky; top: 0; z-index: 10; align-items: center; }}
  input[type=search] {{ flex: 1; min-width: 220px; padding: 9px 14px; border: 1px solid #CBD5E1; border-radius: 8px; font-size: 13.5px; }}
  select {{ padding: 8px 10px; border: 1px solid #CBD5E1; border-radius: 8px; font-size: 12.5px; background: #fff; color: #334155; }}
  label.chk {{ font-size: 12.5px; font-weight: 600; color: #334155; display: flex; align-items: center; gap: 5px; cursor: pointer; }}
  button.flt {{ border: 1px solid #CBD5E1; background: #fff; color: #334155; padding: 7px 12px; border-radius: 999px; cursor: pointer; font-size: 12.5px; font-weight: 600; }}
  button.cpy {{ border: 1px solid #CBD5E1; background: #F8FAFC; color: #334155; padding: 2px 7px; border-radius: 4px; cursor: pointer; font-size: 11px; margin-left: 4px; }}
  main {{ padding: 24px 36px 48px; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(420px, 1fr)); gap: 20px; }}
  .card {{ background: #fff; border: 1px solid #DFE3EA; border-radius: 12px; overflow: hidden; cursor: pointer; transition: transform .12s, box-shadow .12s; }}
  .card:hover {{ transform: translateY(-2px); box-shadow: 0 10px 24px rgba(15,23,42,.08); border-color: #93C5FD; }}
  .thumb {{ background: #FAFAF9; border-bottom: 1px solid #E5E7EB; height: 240px; display: flex; align-items: center; justify-content: center; padding: 8px; overflow: hidden; }}
  .thumb svg {{ width: 100%; height: 100%; object-fit: contain; }}
  .meta {{ padding: 14px 16px; }}
  .row {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }}
  .badge {{ font-size: 11px; font-weight: 700; color: #2B5CE6; background: #EEF2FF; padding: 3px 9px; border-radius: 999px; }}
  .pill {{ font-size: 11px; font-weight: 600; color: #0F8A6C; background: #ECF7F4; padding: 3px 9px; border-radius: 999px; }}
  h3 {{ margin: 0 0 6px; font-size: 15px; }}
  .meta p {{ margin: 0 0 8px; font-size: 12.5px; color: #4B5563; line-height: 1.45; }}
  code {{ font-size: 11px; color: #475569; background: #F1F5F9; padding: 2px 6px; border-radius: 4px; }}
  h2.sec {{ margin: 36px 0 14px; font-size: 18px; }}
  table {{ width: 100%; border-collapse: collapse; background: #fff; border: 1px solid #DFE3EA; border-radius: 10px; overflow: hidden; font-size: 12.5px; }}
  th, td {{ text-align: left; padding: 9px 11px; border-bottom: 1px solid #E5E7EB; }}
  th {{ background: #F8FAFC; color: #334155; font-weight: 700; }}
  .modal {{ display: none; position: fixed; inset: 0; background: rgba(15,23,42,.75); z-index: 100; align-items: center; justify-content: center; padding: 24px; }}
  .modal.open {{ display: flex; }}
  .modal-inner {{ background: #fff; border-radius: 14px; max-width: 94vw; max-height: 92vh; width: 1200px; display: flex; flex-direction: column; overflow: hidden; }}
  .modal-head {{ padding: 14px 20px; background: #0F172A; color: #fff; display: flex; justify-content: space-between; align-items: center; }}
  .modal-body {{ padding: 12px; overflow: auto; background: #FAFAF9; flex: 1; }}
  .modal-body svg {{ width: 100%; height: auto; display: block; }}
  .hidden {{ display: none !important; }}
</style>
</head>
<body>
<header>
  <div>
    <h1>Feishu Diagram Studio · 5 Domain × 4 Structure × 6 Style</h1>
    <p>Design System v2 · S+A 精编 {curated_count} 张纯 SVG（S-Tier 70 核心骨架 + A-Tier 47 高频变体）/ 全量 {total} 张 · Golden {golden_count} 黄金样本浏览器</p>
  </div>
  <div><code>golden/</code> · <code>catalog.json</code> · <code>mcp_server.py</code></div>
</header>
<div class="controls">
  <input id="q" type="search" placeholder="搜索标题 / 场景 / 标签（支持多词，如 strategic、sankey、sketch）..." oninput="applyFilter()"/>
  <select id="domain" onchange="applyFilter()"><option value="ALL">全部 Domain (5)</option>{dom_opts}</select>
  <select id="style" onchange="applyFilter()"><option value="ALL">全部 Style (6)</option>{sty_opts}</select>
  <select id="structure" onchange="applyFilter()">
    <option value="ALL">全部 Structure (4)</option>
    <option value="hierarchy-topology">hierarchy-topology（层级与拓扑）</option>
    <option value="flow-sequence">flow-sequence（流程与时序）</option>
    <option value="loop-feedback">loop-feedback（闭环与反馈）</option>
    <option value="matrix-compare">matrix-compare（矩阵与定位）</option>
  </select>
  <select id="tier" onchange="applyFilter()">
    <option value="ALL">全部层级 (Tier)</option>
    <option value="S">S-Tier 核心骨架 (99)</option>
    <option value="A">A-Tier 垂类变体 (47)</option>
    <option value="archive">Archive 归档 (88)</option>
  </select>
  <label class="chk"><input type="checkbox" id="curatedOnly" checked onchange="applyFilter()"/> 仅看 S+A 精编 ({curated_count})</label>
</div>
<main>
  <div class="grid" id="grid">{''.join(golden_cards)}</div>
  <h2 class="sec">索引明细表（当前显示 <span id="cnt">{curated_count}</span> / {total} 张）</h2>
  <table>
    <thead><tr><th>ID</th><th>Domain</th><th>Structure</th><th>Style</th><th>标题</th><th>本地路径</th><th>Tier</th></tr></thead>
    <tbody id="rows">{''.join(all_rows)}</tbody>
  </table>
</main>
<div class="modal" id="modal" onclick="if(event.target===this)this.classList.remove('open')">
  <div class="modal-inner">
    <div class="modal-head">
      <strong id="m-title"></strong>
      <div>
        <button class="flt" onclick="copyText(curPath)">复制路径</button>
        <button class="flt" onclick="document.getElementById('modal').classList.remove('open')">关闭</button>
      </div>
    </div>
    <div class="modal-body" id="m-body"></div>
  </div>
</div>
<script>
let curPath = '';
function matchTerms(hay, terms) {{ return terms.every(t => hay.includes(t)); }}
function applyFilter() {{
  const terms = document.getElementById('q').value.trim().toLowerCase().split(/\\s+/).filter(Boolean);
  const dom = document.getElementById('domain').value;
  const str = document.getElementById('structure').value;
  const sty = document.getElementById('style').value;
  const tr = document.getElementById('tier').value;
  const curOnly = document.getElementById('curatedOnly').checked;
  document.querySelectorAll('#grid .card').forEach(c => {{
    const ok = (dom==='ALL'||c.dataset.domain===dom) && (str==='ALL'||c.dataset.structure===str) && (sty==='ALL'||c.dataset.style===sty) && (tr==='ALL'||c.dataset.tier===tr) && (terms.length===0||matchTerms(c.dataset.search, terms));
    c.classList.toggle('hidden', !ok);
  }});
  let shown = 0;
  document.querySelectorAll('#rows tr').forEach(r => {{
    const ok = (!curOnly || r.dataset.curated==='true') && (dom==='ALL'||r.dataset.domain===dom) && (str==='ALL'||r.dataset.structure===str) && (sty==='ALL'||r.dataset.style===sty) && (tr==='ALL'||r.dataset.tier===tr) && (terms.length===0||matchTerms(r.dataset.search, terms));
    r.classList.toggle('hidden', !ok);
    if (ok) shown++;
  }});
  document.getElementById('cnt').textContent = shown;
}}
function openModal(el) {{
  curPath = el.dataset.path;
  document.getElementById('m-title').textContent = el.dataset.title + ' — ' + curPath;
  document.getElementById('m-body').innerHTML = el.querySelector('.thumb').innerHTML;
  document.getElementById('modal').classList.add('open');
}}
function copyText(txt) {{ navigator.clipboard?.writeText(txt); }}
applyFilter();
</script>
</body>
</html>"""

    GALLERY_FILE.write_text(gallery_html, encoding="utf-8")
    print(f"WROTE {GALLERY_FILE} ({GALLERY_FILE.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
