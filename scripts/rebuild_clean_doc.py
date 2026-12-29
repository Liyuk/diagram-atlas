#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Renumber the 84 clean MECE sources (01..84), stage into /tmp/feishu-clean-stage/,
rebuild <REDACTED_ARCHIVE_DOC_ID> via lark-cli docs +update (overwrite + sequential appends),
and rebuild boards.json from the live fetched tokens.
"""
import json
import re
import shutil
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "sources"
STAGE = Path("/tmp/feishu-clean-stage")
DOC_ID = "<REDACTED_ARCHIVE_DOC_ID>"

CHAPTERS = [
    (
        "第一章 · 核心战略与业务架构图型（7 张）",
        "覆盖战略屋、演进全景、跨职能泳道、ER 数据模型、问题→方案映射、诊断型转化漏斗（已按年度规划方法论升级）与增长飞轮。",
        [
            ("01-strategic-house.svg", "01-strategic-house.svg", "战略屋（Strategic House）"),
            ("10-panorama-enhanced.svg", "02-panorama-enhanced.svg", "演进全景图（Design System 增强脱敏版）"),
            ("03-swimlane-flowchart.svg", "03-swimlane-flowchart.svg", "跨职能泳道流程图"),
            ("04-er-data-model.svg", "04-er-data-model.svg", "ER 实体关系数据模型"),
            ("05-mapping-matrix.svg", "05-mapping-matrix.svg", "问题 → 方案映射矩阵"),
            ("06-penetration-funnel.svg", "06-diagnostic-funnel.svg", "诊断型转化漏斗（现状 / 目标 / 动作）"),
            ("07-growth-flywheel.svg", "07-growth-flywheel.svg", "增长飞轮（五环正反馈）"),
        ],
    ),
    (
        "第二章 · 飞书画板视觉组件与多引擎语法（16 张）",
        "原生可编辑 SVG 常用分析图型（鱼骨/金字塔/仪表盘/桑基/组织/矩形树）+ Mermaid 全 8 种语法 + PlantUML 2 种语法。",
        [
            ("12-fishbone.svg", "08-fishbone.svg", "鱼骨根因分析图（Fishbone）"),
            ("13-pyramid.svg", "09-pyramid.svg", "金字塔能力分层图（Pyramid）"),
            ("16-dataviz-dashboard.svg", "10-dataviz-dashboard.svg", "单轴小多图指标仪表盘"),
            ("17-sankey.svg", "11-sankey.svg", "桑基流量分配图（Sankey）"),
            ("18-org-chart.svg", "12-org-chart.svg", "组织与领域架构树（Org Chart）"),
            ("19-treemap.svg", "13-treemap.svg", "资源占比矩形树图（Treemap）"),
            ("08-sequence.mmd", "14-mmd-sequence.mmd", "Mermaid · Sequence 时序图"),
            ("20-mmd-flowchart.mmd", "15-mmd-flowchart.mmd", "Mermaid · Flowchart 流程图"),
            ("21-mmd-mindmap.mmd", "16-mmd-mindmap.mmd", "Mermaid · Mindmap 思维导图"),
            ("22-mmd-gantt.mmd", "17-mmd-gantt.mmd", "Mermaid · Gantt 甘特图"),
            ("23-mmd-class.mmd", "18-mmd-class.mmd", "Mermaid · Class 类图"),
            ("24-mmd-state.mmd", "19-mmd-state.mmd", "Mermaid · State 状态图"),
            ("25-mmd-er.mmd", "20-mmd-er.mmd", "Mermaid · ER 实体关系图"),
            ("26-mmd-pie.mmd", "21-mmd-pie.mmd", "Mermaid · Pie 饼图"),
            ("27-plantuml-component.puml", "22-plantuml-component.puml", "PlantUML · Component 组件图"),
            ("28-plantuml-state.puml", "23-plantuml-state.puml", "PlantUML · State 状态机图"),
        ],
    ),
    (
        "第三章 · Editorial-Figure 15 种标准图型（15 张）",
        "出版级信息图表标准套件：覆盖流程、拓扑、时序、循环、分层、对比、柱状、时间轴、矩阵、表格、折线、Roofline、里程碑、树与堆叠图。",
        [
            ("29-editorial-flow.svg", "24-editorial-flow.svg", "Editorial · Flow"),
            ("30-editorial-graph.svg", "25-editorial-graph.svg", "Editorial · Graph"),
            ("31-editorial-sequence.svg", "26-editorial-sequence.svg", "Editorial · Sequence"),
            ("32-editorial-cycle.svg", "27-editorial-cycle.svg", "Editorial · Cycle"),
            ("33-editorial-layers.svg", "28-editorial-layers.svg", "Editorial · Layers"),
            ("34-editorial-compare.svg", "29-editorial-compare.svg", "Editorial · Compare"),
            ("35-editorial-bars.svg", "30-editorial-bars.svg", "Editorial · Bars"),
            ("36-editorial-timeline.svg", "31-editorial-timeline.svg", "Editorial · Timeline"),
            ("37-editorial-matrix.svg", "32-editorial-matrix.svg", "Editorial · Matrix"),
            ("38-editorial-table.svg", "33-editorial-table.svg", "Editorial · Table"),
            ("39-editorial-line.svg", "34-editorial-line.svg", "Editorial · Line"),
            ("40-editorial-roofline.svg", "35-editorial-roofline.svg", "Editorial · Roofline"),
            ("41-editorial-milestones.svg", "36-editorial-milestones.svg", "Editorial · Milestones"),
            ("42-editorial-tree.svg", "37-editorial-tree.svg", "Editorial · Tree"),
            ("43-editorial-stack.svg", "38-editorial-stack.svg", "Editorial · Stack"),
        ],
    ),
    (
        "第四章 · Sketch-Figure 7 种手绘工程图型（7 张）",
        "适用于分布式系统与底层原理讲解的 7 种结构化草图语法（演进链、时空图、日志纸带、环形拓扑、对照矩阵、决策树、状态机）。",
        [
            ("44-sketch-evolution_chain.svg", "39-sketch-evolution_chain.svg", "Sketch · Evolution Chain 演进链"),
            ("45-sketch-spacetime.svg", "40-sketch-spacetime.svg", "Sketch · Spacetime 时空图"),
            ("46-sketch-log_tape.svg", "41-sketch-log_tape.svg", "Sketch · Log Tape 日志纸带"),
            ("47-sketch-quorum_ring.svg", "42-sketch-quorum_ring.svg", "Sketch · Quorum Ring 环形拓扑"),
            ("48-sketch-matrix_diff.svg", "43-sketch-matrix_diff.svg", "Sketch · Matrix Diff 对照矩阵"),
            ("49-sketch-decision_tree.svg", "44-sketch-decision_tree.svg", "Sketch · Decision Tree 决策树"),
            ("50-sketch-state_machine.svg", "45-sketch-state_machine.svg", "Sketch · State Machine 状态机"),
        ],
    ),
    (
        "第五章 · 社区经典架构图谱（10 张）",
        "软件架构与分布式系统经典方法论的原生可编辑飞书画板实现。",
        [
            ("77-comm-c4-model.svg", "46-comm-c4-model.svg", "C4 Model 容器级架构图"),
            ("78-comm-ddd-context-map.svg", "47-comm-ddd-context-map.svg", "DDD 限界上下文映射图"),
            ("79-comm-hexagonal.svg", "48-comm-hexagonal.svg", "六边形架构（Ports & Adapters）"),
            ("80-comm-cqrs-outbox.svg", "49-comm-cqrs-outbox.svg", "CQRS + Transactional Outbox"),
            ("81-comm-multi-region.svg", "50-comm-multi-region.svg", "多区域多活与合规隔离架构"),
            ("82-comm-agentic-llm.svg", "51-comm-agentic-llm.svg", "Agentic LLM 运行时架构"),
            ("83-comm-medallion-lakehouse.svg", "52-comm-medallion-lakehouse.svg", "Medallion 湖仓分层架构"),
            ("84-comm-service-blueprint.svg", "53-comm-service-blueprint.svg", "服务蓝图（Service Blueprint）"),
            ("85-comm-wardley-map.svg", "54-comm-wardley-map.svg", "Wardley Map 价值链演进图"),
            ("86-comm-zero-trust-stride.svg", "55-comm-zero-trust-stride.svg", "Zero-Trust 与 STRIDE 威胁建模"),
        ],
    ),
    (
        "第六章 · 专业画图工具风格精选（8 张）",
        "参考主流专业画图与协作工具（Eraser.io、ByteByteGo、Event Storming、Whimsical、FigJam、ArchiMate、D2、Dark-Mode）沉淀的可编辑画板风格。",
        [
            ("87-app-eraser-cloud-k8s-mesh.svg", "56-app-eraser-cloud-k8s-mesh.svg", "Eraser.io · Cloud / K8s Service Mesh"),
            ("88-app-bytebytego-ratelimit-cache.svg", "57-app-bytebytego-ratelimit-cache.svg", "ByteByteGo · 分布式限流与多级缓存"),
            ("89-app-event-storming-wall.svg", "58-app-event-storming-wall.svg", "Event Storming · 领域事件风暴墙"),
            ("90-app-whimsical-userflow-wireframe.svg", "59-app-whimsical-userflow-wireframe.svg", "Whimsical · 用户流与低保真线框"),
            ("91-app-figjam-retro-affinity.svg", "60-app-figjam-retro-affinity.svg", "FigJam · 产品复盘与亲和聚类"),
            ("92-app-archimate-3layer.svg", "61-app-archimate-3layer.svg", "ArchiMate · 三层企业架构追溯"),
            ("93-app-d2-relational-event-schema.svg", "62-app-d2-relational-event-schema.svg", "D2 · 关系型与事件 Schema"),
            ("94-app-darkmode-high-contrast-arch.svg", "63-app-darkmode-high-contrast-arch.svg", "Dark-Mode · 暗色高对比实时风控架构"),
        ],
    ),
    (
        "第七章 · 商业 / 产品 / 运营 / 市场与大模型全景（11 张）",
        "覆盖商业画布、单位经济瀑布图、商业闭环、产品北极星指标树、AARRR×人货场运营、市场 GTM 以及大模型训练/推理/评测护栏全链路。",
        [
            ("69-blog-bmc-canvas.svg", "64-biz-bmc-canvas.svg", "九宫格商业模式画布（BMC）"),
            ("70-blog-grok-autonomy-loop.svg", "65-biz-autonomy-loop.svg", "Agent 自治与校验闭环"),
            ("62-ai-native-engineering-system.svg", "66-ai-native-engineering-system.svg", "AI-Native 工程体系全景海报（已脱敏）"),
            ("95-biz-bmc-unit-economics-cashflow.svg", "67-biz-unit-economics-cashflow.svg", "单位经济瀑布图与负营运资本闭环"),
            ("96-biz-commercial-closed-loop-flywheel.svg", "68-biz-commercial-closed-loop.svg", "商业闭环：获客-转化-履约-复购-变现"),
            ("97-biz-product-north-star-tree.svg", "69-biz-product-north-star-tree.svg", "产品闭环与北极星指标拆解树"),
            ("98-biz-ops-aarrr-people-goods-venue.svg", "70-biz-ops-aarrr-matrix.svg", "运营视角：AARRR × 人货场矩阵"),
            ("99-biz-market-tam-positioning-gtm.svg", "71-biz-market-tam-gtm.svg", "市场视角：TAM/SAM/SOM 与 GTM 漏斗"),
            ("100-llm-end-to-end-training-pipeline.svg", "72-llm-training-pipeline.svg", "大模型端到端训练全景（MoE / SFT / RLHF / GRPO）"),
            ("101-llm-high-throughput-inference.svg", "73-llm-inference-serving.svg", "大模型高性能推理（PD 分离 / PagedAttention / 投机解码）"),
            ("102-llm-enterprise-eval-guardrails.svg", "74-llm-eval-guardrails.svg", "企业级 Agent / RAG 评测与安全护栏控制面"),
        ],
    ),
    (
        "第八章 · 高密度技术文档与年度规划实战图型（10 张）",
        "提纯自高密度技术系列文档与年度技术规划文档（100% 去重脱敏）：前 8 张为知识库图型沉淀，后 2 张为可观测盲区流转与季度校准路线图。",
        [
            ("103-ref-layered-knowledge-map.svg", "75-ref-layered-knowledge-map.svg", "分层知识目录图（Layered Catalog）"),
            ("104-ref-portfolio-coverage-matrix.svg", "76-ref-portfolio-coverage-matrix.svg", "组合覆盖率与成熟度矩阵"),
            ("105-ref-staircase-metro-roadmap.svg", "77-ref-staircase-metro-roadmap.svg", "阶梯路线图 + 多轨地铁线"),
            ("106-ref-4stage-exit-columns.svg", "78-ref-4stage-exit-columns.svg", "四阶段能力柱与退出能力卡"),
            ("107-ref-process-boundary-arch.svg", "79-ref-process-boundary-arch.svg", "三进程边界隔离架构"),
            ("108-ref-roofline-callout-chart.svg", "80-ref-roofline-callout-chart.svg", "对数 Roofline 图 + 解读卡"),
            ("109-ref-radix-lifecycle-2x2.svg", "81-ref-radix-lifecycle-2x2.svg", "2×2 Radix 前缀缓存生命周期"),
            ("110-ref-butterfly-timeline-compare.svg", "82-ref-butterfly-timeline-compare.svg", "双向蝴蝶对比图 + 执行时序泳道"),
            ("epv-observability-blindspot-flow.svg", "83-epv-observability-blindspot-flow.svg", "系统流转链路与可观测盲区图（提纯）"),
            ("epv-quarterly-calibration-matrix.svg", "84-epv-quarterly-calibration-matrix.svg", "年度路线图与季度校准节点（提纯）"),
        ],
    ),
]


def fmt_of(filename: str) -> str:
    if filename.endswith(".svg"):
        return "svg"
    if filename.endswith(".mmd"):
        return "mermaid"
    return "plantuml"


def esc_xml(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def run_lark_update(command: str, batch_file: Path) -> None:
    cmd = [
        "lark-cli", "docs", "+update",
        "--doc", DOC_ID,
        "--command", command,
        "--content", f"@{batch_file}",
        "--as", "user",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"lark-cli failed ({command} {batch_file.name}):\nSTDOUT: {res.stdout}\nSTDERR: {res.stderr}")


def main():
    if STAGE.exists():
        shutil.rmtree(STAGE)
    STAGE.mkdir(parents=True, exist_ok=True)

    # Collect & rename via temp staging inside sources/ to avoid filename collisions
    ordered_entries = []
    flat_items = []
    for ch_title, ch_desc, items in CHAPTERS:
        for old_name, new_name, title in items:
            src_old = SRC / old_name
            if not src_old.exists():
                raise FileNotFoundError(f"Missing expected source: {src_old}")
            staged = STAGE / new_name
            shutil.copy2(src_old, staged)
            flat_items.append((old_name, new_name, title, fmt_of(new_name)))
        ordered_entries.append((ch_title, ch_desc, items))

    assert len(flat_items) == 84, f"Expected 84 boards, got {len(flat_items)}"

    # Replace files in sources/ with cleanly numbered versions
    for p in list(SRC.iterdir()):
        if p.is_file() and p.suffix in (".svg", ".mmd", ".puml"):
            p.unlink()
    for _, new_name, _, _ in flat_items:
        shutil.copy2(STAGE / new_name, SRC / new_name)
    print(f"Renumbered & staged {len(flat_items)} clean source files.")

    # Build XML batches (max 4 boards per batch for reliability)
    batches = []
    intro = (
        "<title>飞书原生画板 · MECE 全图型展示库（84 张脱敏版）</title>"
        '<callout emoji="✨"><p><b>Design System × MECE 去重脱敏版</b>：共收录 <b>84 张</b>原生可编辑飞书画板（SVG / Mermaid / PlantUML），'
        "按 8 大正交维度分类。所有业务文案、架构术语与参考图均已完成脱敏置换与去重，并补充了从年度技术规划提纯的诊断型漏斗、可观测盲区流转图与季度校准路线图。</p></callout>"
    )

    board_idx = 0
    for ci, (ch_title, ch_desc, items) in enumerate(ordered_entries):
        chunk_size = 4
        for start in range(0, len(items), chunk_size):
            chunk = items[start:start + chunk_size]
            parts = []
            if ci == 0 and start == 0:
                parts.append(intro)
            if start == 0:
                parts.append(f"<h2>{esc_xml(ch_title)}</h2>")
                parts.append(f"<p>{esc_xml(ch_desc)}</p>")
            for _, new_name, title in chunk:
                board_idx += 1
                fmt = fmt_of(new_name)
                parts.append(f"<h3>{board_idx:02d} · {esc_xml(title)}</h3>")
                parts.append(f'<whiteboard type="{fmt}" path="@{STAGE / new_name}"/>')
            batches.append("".join(parts))

    print(f"Total XML batches to upload: {len(batches)}")
    for bi, content in enumerate(batches, 1):
        bf = STAGE / f"batch_{bi:02d}.xml"
        bf.write_text(content, encoding="utf-8")
        cmd_mode = "overwrite" if bi == 1 else "append"
        run_lark_update(cmd_mode, bf)
        print(f"  [{bi:02d}/{len(batches)}] {cmd_mode} ok")
        if bi < len(batches):
            time.sleep(1.5)

    # Fetch back updated doc to verify tokens & zero sensitive terms
    fetch_res = subprocess.run(
        ["lark-cli", "docs", "+fetch", "--doc", DOC_ID, "--as", "user"],
        capture_output=True, text=True, check=True,
    )
    doc_json = json.loads(fetch_res.stdout)
    doc_content = doc_json["data"]["document"]["content"]
    (STAGE / "fetched_doc.xml").write_text(doc_content, encoding="utf-8")
    tokens = re.findall(r'<whiteboard[^>]*token="([^"]+)"', doc_content)
    print(f"Fetched live doc: {len(tokens)} whiteboards, rev={doc_json['data']['document'].get('revision_id')}")
    assert len(tokens) == len(flat_items), f"Token count mismatch: {len(tokens)} != {len(flat_items)}"

    # Rebuild boards.json
    boards = []
    for i, ((_, new_name, title, fmt), tok) in enumerate(zip(flat_items, tokens), 1):
        boards.append({
            "id": i,
            "format": fmt,
            "token": tok,
            "source": f"sources/{new_name}",
            "title": title,
        })
    (ROOT / "boards.json").write_text(json.dumps(boards, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Updated boards.json with {len(boards)} live entries.")

    # Prose sanitization check
    audit_rx = re.compile(
        r"ByteDance|Bytedance|ByteTech|ByteCLI|TikTok|Lemon8|LSFE|"
        r"TTADK|TTArk|TTNet|TTGO|TTKC|Slardar|Gecko|Vmok|PIPO|Tmates|TMates|Tika|AIME|Argos|"
        r"Speedy|liyuk|silent-potato|SGLang|GfmvdKN05|ZjohwVjn|EPVqdAem|字节|李鲲|魔方|架构图2022|张玉佳|巴西|Pix|SaaSC|POS-WA"
    )
    prose_hits = sorted(set(audit_rx.findall(doc_content)))
    print(f"PROSE SENSITIVE HITS: {prose_hits}")


if __name__ == "__main__":
    main()
