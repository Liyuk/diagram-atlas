<p align="center">
  <img src="assets/logo-atlas.svg" width="64" height="64" alt="DiagramAtlas Logo"/>
</p>

<h1 align="center">DiagramAtlas</h1>

<p align="center">
  <strong>146 张 S+A 精编纯 SVG 图谱 · 24 张 Okabe-Ito 学术论文图 · 5 大厂视觉范式 · 6 套正交 Design System · Zero-MCP Agent Skill</strong>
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

## 推荐用法（含飞书白板原生编辑）

1. **在线选骨架 → 换肤 → 拖进飞书白板 / Figma / Overleaf 二次编辑（零 CLI 依赖）**：打开 [liyuk.github.io/diagram-atlas](https://liyuk.github.io/diagram-atlas/)，挑一张骨架、切换 6 套正交 Design System（默认商务蓝 / Anthropic 暖沙 / Apple Bento / Academic Okabe-Ito / Editorial 社论 / Sketch 手绘），导出纯净 **SVG** 后**直接拖进飞书白板**——因为导出时已按飞书白板兼容规则过滤禁用标签与 `opacity`，框体和文字都保持原生可双击编辑；临时贴进 PPT 或聊天可直接点 **`Copy PNG`**。
2. **装进编码 Agent，随时敲 `/diagram-atlas` 生成**：一行命令安装后，在任意仓库里直接把 PRD、代码或论文草稿变成可编辑 SVG。
3. **接入 Live Sync 自动更新**：用 `pipeline/run_pipeline.py` 的 `--mode watch` 本地监听、定时 `cron` / GitHub Actions，或配合 `lark-cli` 原地增量推送到飞书原生白板。

## 30 秒快速上手（Zero-MCP 纯 Skill）

在线工作台负责**按场景与角色挑框架、拿指令**；真正填内容、画图与交付交给你的编码 Agent：

```bash
# 方式 1（推荐 · 通用 Skills CLI）：适配 Claude Code / Codex / Cursor / Antigravity
npx skills add Liyuk/diagram-atlas

# 方式 2（全量本地库 + Live Sync）：克隆 146 骨架与流水线到 ~/.diagram-atlas
curl -fsSL https://raw.githubusercontent.com/Liyuk/diagram-atlas/main/install.sh | bash

# 方式 3：手动克隆安装
git clone https://github.com/Liyuk/diagram-atlas.git ~/.diagram-atlas
for d in ~/.agents/skills ~/.claude/skills ~/.codex/skills; do
  mkdir -p "$d" && cp -r ~/.diagram-atlas/skills/diagram-atlas "$d/"
done

# 启动本地离线预览站点（零外部 CDN）
python3 -m http.server -d ~/.diagram-atlas/docs 8765
# 打开 http://127.0.0.1:8765
```

### 在 Agent 中调用 Skill（任意仓库目录通用）

Skill 默认读取 `$DIAGRAM_ATLAS_HOME`（未设置时兜底 `~/.diagram-atlas`），所以你可以在任何业务仓库里直接调用：

- **Claude Code**：
  ```text
  /diagram-atlas 读取 docs/arch.md，画一张系统架构图 SVG
  ```
- **Codex**：
  ```text
  $diagram-atlas 读取 docs/arch.md，画一张系统架构图 SVG
  ```
- **Cursor / Antigravity**：
  对话里直接提到 `diagram-atlas`，或让 Agent 读取 `~/.diagram-atlas/skills/diagram-atlas/SKILL.md`。

### 接入自动更新 / Live Sync（零外部 Python 依赖）

所有模式默认计算 `source_hash`，真源未变化时自动跳过重绘。

```bash
# 1. 单次生成：Markdown / CSV / JSON / 目录 -> 脱敏 DiagramIR -> 纯净 SVG
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode once --theme apple --sink svg-file --out /tmp/da_demo

# 2. 本地实时监听（文件保存即自动重绘）
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode watch --sink svg-file --out /tmp/da_demo

# 3. 定时任务（输出 crontab 行，粘进 `crontab -e` 即可）
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode schedule --emit-cron
# 或直接启用仓库自带的 GitHub Actions：.github/workflows/diagram-live-sync.yml

# 4. 可选：推送到飞书白板（前置条件：本机安装并登录 lark-cli，Token 从飞书白板链接/块信息获取）
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode once --sink feishu-whiteboard --token <WHITEBOARD_TOKEN>

# 校验 234 源码 + Golden 30 QA + 单元测试
python3 ~/.diagram-atlas/sync_to_feishu.py --validate && python3 ~/.diagram-atlas/scripts/svg_qa_check.py && python3 -m unittest discover -s ~/.diagram-atlas/tests -v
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
