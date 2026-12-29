<p align="center">
  <img src="assets/logo-atlas.svg" width="64" height="64" alt="DiagramAtlas Logo"/>
</p>

<h1 align="center">DiagramAtlas</h1>

<p align="center">
  <strong>146 张 S+A 精编纯 SVG 图谱 · 24 张 Okabe-Ito 学术论文图 · 5 大厂视觉范式 · 10 套实时 Design System · Zero-MCP Agent Skill</strong>
</p>

<p align="center">
  <a href="README.md">English</a> · <b>简体中文</b> · <a href="https://liyuk.github.io/diagram-atlas/">在线预览</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.es.md">Español</a>
</p>

---

## 视觉预览

| 战略屋（`#001`） | Multi-Agent × MCP（`#168`） | 红队攻击树（`#196`） |
| :---: | :---: | :---: |
| <a href="https://liyuk.github.io/diagram-atlas/#/diagram/1"><img src="docs/svgs/01-strategic-house.svg" width="280" alt="战略屋"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/168"><img src="docs/svgs/168-ai-multi-agent-context-mcp.svg" width="280" alt="Multi-Agent MCP"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/196"><img src="docs/svgs/196-lens-redteam-attack-tree.svg" width="280" alt="红队攻击树"/></a> |
| **论文方法总览（`#206`）** | **Anthropic 暖沙风（`#230`）** | **Apple Bento 网格（`#231`）** |
| <a href="https://liyuk.github.io/diagram-atlas/#/diagram/206"><img src="docs/svgs/206-paper-method-overview.svg" width="280" alt="方法总览"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/230"><img src="docs/svgs/230-lab-anthropic-agent-patterns.svg" width="280" alt="Anthropic 暖沙"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/231"><img src="docs/svgs/231-lab-apple-bento-architecture.svg" width="280" alt="Apple Bento"/></a> |

---

> 阅读发布博客：**[开源发布 DiagramAtlas](blog/introducing-diagram-atlas.zh-CN.md)**（[English Post](blog/introducing-diagram-atlas.md)）

## 核心数据（口径已全局统一）

| 集合 | 数量 | 说明 |
| --- | ---: | --- |
| **S+A 精编纯 SVG** | **146** | `99` 张 S-Tier 核心骨架 + `47` 张 A-Tier 高频变体 |
| **本地全量归档库** | **234** | 含 `88` 张历史归档 SVG / Mermaid / PlantUML 源码 |
| **全学科学术论文配图** | **24** | `#206–#229`，Okabe-Ito 色盲友好、纯白底可打印 |
| **大厂实验室视觉范式** | **5** | Anthropic（`#230`）、**Apple Bento**（`#231`）、DeepMind（`#232`）、OpenAI（`#233`）、Meta（`#234`） |
| **Golden QA 黄金样本** | **30** | `0 hard fails, 0 overflow warnings` |

---

## 30 秒快速上手（Zero-MCP 纯 Skill）

```bash
# 方式 1：一行命令自动安装到 ~/.diagram-atlas 并同步 Skill 到 ~/.agents/skills & ~/.claude/skills
curl -fsSL https://raw.githubusercontent.com/Liyuk/diagram-atlas/main/install.sh | bash

# 方式 2：手动克隆
git clone https://github.com/liyuk/diagram-atlas.git
cd diagram-atlas

# 安装 Zero-MCP Agent Skill（Claude Code / Antigravity / Codex）
mkdir -p ~/.agents/skills && cp -r skills/feishu-diagram-studio ~/.agents/skills/

# 启动本地离线预览站点（零外部 CDN）
python3 -m http.server -d docs 8765
# 打开 http://127.0.0.1:8765
```

### 运行 3 阶段 Live Sync 流水线（零外部 Python 依赖）

```bash
# 单次生成：Markdown -> 脱敏 DiagramIR -> 纯净 SVG（支持 --theme apple|anthropic|openai|deepmind|meta|academic|default）
python3 pipeline/run_pipeline.py --input examples/sample_input_prd.md --mode once --theme apple --sink svg-file --out /tmp/da_demo

# 生成定时调度配置（crontab + GitHub Actions）
python3 pipeline/run_pipeline.py --input docs/arch.md --mode schedule --emit-cron

# 校验 234 源码 + Golden 30 QA + 单元测试
python3 sync_to_feishu.py --validate && python3 scripts/svg_qa_check.py && python3 -m unittest tests/test_kit_integrity.py -v
```

> **关于 MCP**：本项目默认是 **Zero-MCP 纯文件 Skill**，不需要常驻 MCP 服务。仓库内的 `mcp_server.py` 仅作为可选壳子提供给无法直接读写本地文件的纯 MCP 客户端。

---

## 23 章全量结构总览（01–234）

- **01–07**：战略屋、演进全景、泳道、ER、问题映射、诊断漏斗、增长飞轮
- **08–45**：鱼骨/金字塔/桑基、Mermaid/PlantUML、Editorial 15 型、Sketch 7 型
- **46–63**：C4/DDD/六边形/CQRS/Wardley/Zero-Trust 与 Eraser/ByteByteGo/D2 等工具风
- **64–91**：商业闭环、TAM/GTM、LLM 训练/推理/护栏、个人招牌 17 张
- **92–156**：湾区管理与经典拆书（OST/故事地图/五力/Kano/蓝海/DDIA/SRE/团队拓扑/人月神话）、火焰图、热力爆炸半径与血缘拓扑
- **157–205**：Nano 复杂架构复刻、地理聚类、504 节点压测、OTel/IAM/Multi-Agent/4D 并行、P&L/Cap Table/MEDDPICC、对抗式红队攻击树与事前验尸
- **206–229（新增）**：**24 张全学科 `academic-paper` 学术配图**（AI/ML + 系统硬件 + 机器人 + Survey + PRISMA/森林图/因果 DAG）
- **230–234（新增）**：**5 大厂实验室视觉范式**（Anthropic / **Apple Bento** / Google DeepMind / OpenAI / Meta）

## 许可与安全

- 本公开仓库**不包含任何私有飞书文档链接**，`docs/index.html` 零外部 CDN。
- 详见 [SECURITY.md](SECURITY.md) 与 [CONTRIBUTING.md](CONTRIBUTING.md)。
- Copyright (c) 2026 DiagramAtlas Contributors. [MIT License](LICENSE).
