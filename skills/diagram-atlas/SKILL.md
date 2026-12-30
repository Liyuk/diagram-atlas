---
name: diagram-atlas
description: Agent-First, zero-MCP Design System diagramming & Feishu native-editable whiteboard studio built on 149 S+A pure SVG templates (S-Tier 102 core skeletons including 24 cross-disciplinary academic paper figures + 5 Big-Tech lab paradigms + 3 real-corpus gap archetypes + A-Tier 47 high-frequency variants), 5 Domain x 4 Structure x 7 Style taxonomy, 100% Feishu whiteboard compatibility rules, and a runnable 3-stage Live Sync pipeline (once/watch/schedule -> IR + sanitize -> Feishu/multi-sink). Use when creating, upgrading, auditing, or automating architecture, strategy, market, product, LLM, academic paper, or management diagrams.
---

# DiagramAtlas · Zero-MCP Agent Skill（149 S+A 纯 SVG · 6 套正交 Design System · Live Sync）

本 Skill **不依赖任何 MCP Server**，任何能读写文件并执行 Python / Shell 的 Agent 直接读本文件 + `catalog.json` + `sources/*.svg` 即可开箱工作。

- **工程根目录**：`${DIAGRAM_ATLAS_HOME:-$HOME/.diagram-atlas}`（未设置环境变量时默认读取 `~/.diagram-atlas`；仅当你在本仓库目录内工作时回退到 `.`）
- **交互式预览站点**：`https://liyuk.github.io/diagram-atlas/`（或本地 `docs/index.html`）
- **三维正交索引**：**`5 Domain × 4 Structure × 7 Style`**（S-Tier 102 核心骨架含 17 张个人招牌 + **24 张全学科学术论文配图** + **5 张大厂视觉范式** + **3 张真实语料缺口原型 `#235–#237`** + A-Tier 47 高频变体 = **149 张纯 SVG**）

### 怎么调用（How to Invoke）

| 客户端 | 触发指令示例 |
| :--- | :--- |
| **Claude Code** | `/diagram-atlas 读取 docs/arch.md，画一张系统架构图 SVG` |
| **Codex** | `$diagram-atlas 读取 docs/arch.md，画一张系统架构图 SVG` |
| **Cursor / Antigravity** | 自然语言提到 `diagram-atlas`，或让 Agent 读取 `~/.diagram-atlas/skills/diagram-atlas/SKILL.md` |

---

## 一、按角色快速路由（Role → 必用 S+A 模板 ID）

| 角色 | 首选核心图谱（S-Tier 优先） |
| :--- | :--- |
| **CTO / 架构师** | `#002` 演进全景 · `#046` C4 容器 · `#048` 六边形 · `#056` K8s Service Mesh · `#087` 左色条分层 · `#094` Uber DOMA · `#152` 上下游血缘 · `#196` 红队攻击树 |
| **CEO / 创始人** | `#001` 战略屋 · `#007` 增长飞轮 · `#119` ARR 瀑布桥 · `#174` P&L 桑基流 · `#175` 三地平线 · `#183` Cap Table · `#184` 跑道仪表盘 · `#235` 复式记账四账本 |
| **产品经理 / PM** | `#005` 问题→方案映射 · `#006` 诊断漏斗 · `#053` 服务蓝图 · `#093` Shape Up 面包板 · `#100` 机会解决方案树 OST · `#101` 用户故事地图 · `#103` Kano 曲线 · `#122` 情绪旅程 |
| **AI / 算法工程师** | `#066` AI-Native 全景 · `#072` 大模型训练 · `#073` PD 分离推理 · `#074` Agent/RAG 护栏 · `#080` Roofline · `#168` Multi-Agent × MCP · `#169` 4D 并行 · `#171` 特征漂移闭环 · `#236` 成本门禁生产管线 |
| **研发 / SRE** | `#040` 时空图 · `#042` Quorum 环 · `#045` 状态机 FSM · `#063` 暗色风控 · `#083` 可观测盲区 · `#150` 火焰图 · `#151` 热力节点拓扑 · `#165` OTel 瀑布图 · `#167` GitOps 渐进发布 |
| **运营 / 市场 / 售前** | `#054` Wardley Map · `#071` TAM/GTM · `#096` 生态全景 · `#104` 蓝海战略 · `#116` Marimekko · `#117` Gartner 双联 · `#118` Cohort 热力+回收 · `#186` MEDDPICC 权力地图 |
| **HR / 团队管理者** | `#084` 季度校准路线图 · `#092` 情境领导坐标 · `#099` 团队拓扑 · `#113` VSM × DORA · `#176` CPM × 风险矩阵 · `#189` 人才九宫格 |
| **学术研究者 / 论文作者** | `#206` Method 总览 · `#207` Pareto · `#208` Scaling+消融 · `#209` 延迟拆解 · `#210` Related Work · `#211` 算法×数据流 · `#218` 雷达 · `#222` 尾延迟 CDF · `#225` 综述分类树 · `#227` PRISMA · `#228` 森林图 · `#229` 因果 DAG · `#237` 概率预测扇形图 |

---

## 二、按需求 / 场景路由（Need → 成套交付组合）

| 场景需求 | 推荐 4–6 张正交组合 |
| :--- | :--- |
| **高管季度汇报（Exec Deck）** | `#001` 战略屋 + `#002` 降噪全景 + `#084` 季度校准 + `#119` ARR 瀑布桥 + `#174` P&L 桑基流 |
| **系统架构评审（RFC）** | `#046` C4 容器 + `#048` 六边形 + `#056` K8s Mesh + `#152` 血缘拓扑 + `#196` 红队攻击树 |
| **P0 故障复盘（Postmortem）** | `#008` 鱼骨根因 + `#083` 可观测盲区 + `#150` 火焰图 + `#151` 爆炸半径 + `#165` OTel Span 瀑布 |
| **融资 BP / 财务模型** | `#071` TAM/GTM + `#116` Marimekko + `#118` Cohort 留存 + `#183` Cap Table + `#184` 跑道与 Burn Multiple |
| **B2B 售前方案书** | `#053` 服务蓝图 + `#054` Wardley Map + `#091` Before/After + `#186` MEDDPICC 权力地图 |
| **社论信息图 / 自媒体爆款** | `#161` 地理辐射 + `#177` Bento Grid + `#178` 等距 3D 爆炸 + `#180` 冰山模型 + `#181` Economist 海报 + `#182` 六格分镜 |

---

## 三、去 AI 味：人类精修视觉纪律（Human-Crafted Visual Discipline）

1. **轻顶栏优先**：优先用干净的纯白/暖纸底 + 大号标题 + 1px 细灰线替代厚重 `#0F172A` 黑条顶栏（仅深色座舱等高对比场景保留深底）。
2. **90% 中性色 + 1–2 个焦点强调色**：禁止满屏彩虹柱子/红黄绿混战；把饱和色只留给真正需要读者 0.5 秒锁定的 1–2 个结论或关键路径。
3. **克制嵌套**：禁止 3 层以上框套框，列内条目优先用留白、对齐和 1px 细分割线组织，减少无意义的左色条。
4. **严格垂直网格对齐**：屋顶、战役行、支柱列、横梁、底座等各层共享完全一致的左右边界与列间距。
5. **拉开字号阶梯**：`24px` 标题 / `10.5px` 大写眉标 / `12.5px` 粗体项 / `10.5px` 浅灰指标，每个格子只保留核心词与数字，删掉凑字数的副标题。

---

## 四、Agent 默认 100% 飞书画板兼容铁律（硬门禁）

生成或修改任意 SVG 推入飞书画板前，**必须全部满足**：

1. **禁止标签/属性**：严禁 `<filter>`、`<clipPath>`、`<mask>`、`<pattern>`、`<foreignObject>`、`<script>`、`<image>`；严禁 `opacity` / `fill-opacity` / `stroke-opacity`；严禁 `ns0:` 前缀；箭头一律使用 `<polygon>`（不用 `marker-end` 粗线大三角）。
2. **视觉规范与布局纪律**：画布 `#FAFAF9`（`1520×796` 紧凑宽屏或按密度自适应），**轻顶栏优先**（白/暖纸底 + 大号标题 + `1px` 细灰线；仅深色座舱等高对比场景使用深底），90% 中性白/浅灰卡片 + 克制语义强调，底部指标栏限高 **`74px`**（禁空洞大白卡），**禁止在交付配图页脚写“缺口测试”等元话语**。
3. **XML 转义**：所有文本节点中的 `&` `<` `>` `"` 必须转义。
4. **路径白名单**：`lark-cli whiteboard +update` 前必须把文件 copy 到 `/tmp/` 再传 `--source @/tmp/xxx.svg --input_format svg --overwrite --as user`。
5. **先校验、后推送、必目检**：
   ```bash
   ATLAS="${DIAGRAM_ATLAS_HOME:-$HOME/.diagram-atlas}"
   python3 "$ATLAS/sync_to_feishu.py" --search "<关键词>"
   python3 "$ATLAS/scripts/svg_qa_check.py"
   python3 "$ATLAS/sync_to_feishu.py" --validate <ids>
   ```
   推送后等待 **12 秒**再拉预览图目检，确认无文字溢出、无断头箭头、无重叠。

---

## 五、三阶段端到端流水线（输入 → 理解清洗/IR → 多端输出）

无需手写 SVG，直接跑零依赖 CLI `pipeline/run_pipeline.py`：

```bash
ATLAS="${DIAGRAM_ATLAS_HOME:-$HOME/.diagram-atlas}"

# 1. 单次执行：Markdown / CSV / JSON / Git 目录 → 脱敏 DiagramIR → 100% 飞书兼容 SVG
python3 "$ATLAS/pipeline/run_pipeline.py" \
  --input "$ATLAS/examples/sample_input_prd.md" \
  --mode once \
  --theme apple \
  --sink svg-file \
  --out /tmp/pipeline_demo

# 2. 本地实时监听（文件保存即自动重绘；source_hash 未变自动跳过）
python3 "$ATLAS/pipeline/run_pipeline.py" \
  --input docs/arch.md --mode watch --sink svg-file --out /tmp/diagrams

# 3. 定时调度配置输出（输出 crontab 与 GitHub Actions 配置；也可直接启用 .github/workflows/diagram-live-sync.yml）
python3 "$ATLAS/pipeline/run_pipeline.py" \
  --input docs/arch.md --mode schedule --emit-cron

# 4. 可选：增量推送飞书白板（前置条件：本机已安装并登录 lark-cli，Token 从飞书白板链接/块信息获取）
python3 "$ATLAS/pipeline/run_pipeline.py" \
  --input docs/arch.md --mode once --sink feishu-whiteboard --token <WHITEBOARD_TOKEN>

# 5. 外部工具 / MCP 桥接输出（将 ir.json 与 diagram.svg 传递给任意外部命令）
python3 "$ATLAS/pipeline/run_pipeline.py" \
  --input docs/arch.md --mode once --sink cmd --sink-cmd "cat {ir}"
```

## 六、五大厂视觉配方 & Sketch / Editorial 灵魂技法速查表

| 实验室 / 品牌 | 参考编号 | 核心视觉配方（可直接复用 `design_tokens.py` 的 `LAB_TOKENS`） |
| :--- | :---: | :--- |
| **Anthropic** | `#230` | 暖沙白底 `#FAF7F2` + 陶土橙 `#C96442` + 极简圆角块，与真实代码控制流 1:1 映射 |
| **Apple Bento** | `#231` | 浅灰底 `#F5F5F7` + 12 列严苛网格 + 硬件级 14–20px 圆角，黑白高对比模块分块 |
| **Google DeepMind** | `#232` | 按认知功能域分色族（Encoder 蓝 / Dynamics 紫 / Environment 青绿）+ 闭环反馈 |
| **OpenAI Research** | `#233` | 92% 黑白灰 + 8% 单一青绿 `#10A37F` 强调色，目光 0.5 秒锁定核心推理闭环 |
| **Meta / PyTorch** | `#234` | 高密度分层栈，蓝（编排/并行）与橙（编译/内核）明确划出 **SW/HW 边界线** |

**Sketch & Editorial 灵魂技法**（`SKETCH_TOKENS` / `EDITORIAL_TOKENS`）：
- **Sketch 手绘（`#040/#042/#045/#163/#182`）**：暖纸底 `#FCFBF7` + 右下偏移暖灰阴影 `#E4DEC9` + 标题底部 `#FFE66D` 荧光笔色带 + 双笔微偏移描边（推飞书/Lark 白板时用纯 `<rect>`/`<path>`，禁 `<pattern>`/`<clipPath>`/`opacity`；本地/博客导出可按需加点阵与斜线排线）。
- **Editorial 社论（`#161/#177/#181/#230`）**：顶部 `8px` 报刊红条 `#DC2626` + 红底白字栏目徽章（如 `DATA BRIEFING`）+ 结论型大标题下方 `2px` 粗墨黑分隔线 `#0F172A` + `rx=0` 直角 + 零外框纯水平细网格线。

**核心交付卖点**：所有默认导出 SVG 均通过硬门禁（零禁用标签与 `opacity`、`<polygon>` 箭头），可**无痛导入飞书/Lark 文档原生白板及其他画板 MCP** 继续协作编辑。

**Stage 0 事实与口径提取门禁 + 两阶段省 Token 绘图 + 自动自纠错闭环**：
0. **Stage 0 · 原文事实与口径清单（Fact Sheet，必做）**：画图前先通读全文，逐字抽出**实体原名、精确数字+单位+分母口径、原始阶段/门禁编号**。严守四条红线：
   - **禁止不同口径或方向相反的指标共轴**（如把「误答率 ↓」与「命中率 ↑」塞进同一根柱状图纵轴）；
   - **禁止虚构 ID、耗时数值或案例细节**（没有精确 ms 时显式标注相对比例）；
   - **禁止为了排版篡改原文模型/层级/门禁命名**（如将 `Gate 0–3` 改写成 `S1–S5`）；
   - **禁止用重复填充句凑卡片高度**（同一句 ≥8 字的文案不得在单张图中出现 ≥3 次）。
1. **先草图对齐结构**：复杂需求先用 10–20 行 `DiagramIR` 或精简伪 Mermaid 对齐模块与连线（比散文省 3–6× Token）；
2. **再出原生 SVG**：挑选最接近的 S+A 骨架（`sources/*.svg`）填入真实数据，严守 100% 飞书兼容规则；
3. **自动 QA 自纠错**：运行 `python3 scripts/svg_qa_check.py --files <output.svg>`，若报任何禁用标签、文字溢出、孤立箭头/断连线段或重复填充句，自动微调后重跑直至 **`0 hard fails, 0 warnings`**。

**自动化 Live Sync 工作流**：仓库自带 `.github/workflows/diagram-live-sync.yml`，支持 `push` 自动同步、每周 `schedule` 定时刷新与 `workflow_dispatch` 手动触发。
