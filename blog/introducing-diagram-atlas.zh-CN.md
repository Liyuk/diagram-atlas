# 开源发布 DiagramAtlas：146 张全英文可编辑 SVG 图谱、10 套实时设计系统与 Zero-MCP Agent Skill

做技术架构汇报、业务复盘或写顶会论文时，我们几乎都踩过同样的两个坑：

1. **AI 画的图要么太素，要么改不了字。** 让大模型画架构图，给 Mermaid 往往是一堆简陋方框；给生图模型虽然惊艳，但是一张死 PNG，改一个错别字都得整张重抽。
2. **架构图永远赶不上代码变化。** 花一下午在白板上对齐了 50 个模块，半年后业务改了 30 次，文档里的图再也没人敢信。

**[DiagramAtlas](https://github.com/Liyuk/diagram-atlas)** 是一个基于 **MIT 协议**开源的图谱工程，核心思路很简单：**用 146 张精排纯矢量 SVG 当骨架，搭配实时 Design System 换肤、Zero-MCP Agent Skill 和 3 阶段 Live Sync 流水线**。

- **在线工作台**：https://liyuk.github.io/diagram-atlas/
- **GitHub 仓库**：https://github.com/Liyuk/diagram-atlas

---

## 仓库里到底有什么？

- **146 张 S+A 精编纯 SVG 图谱**（`99` 张 S-Tier 核心骨架 + `47` 张 A-Tier 高频变体，从 `234` 张全量档案精编而成），**默认全英文**，且通过严格兼容门禁，可直接导入飞书白板、Figma、Notion 和 Overleaf 继续编辑。
- **24 张全学科顶会论文配图（`#206–#229`）**：采用 **Okabe-Ito 色盲友好配色 + 纯白底**，涵盖 Method Overview、Pareto 前沿、Scaling Law、延迟拆解、雷达图、尾延迟 CDF、Survey 分类学树、PRISMA 筛选、森林图与因果 DAG。
- **5 大厂实验室视觉范式**：**Anthropic**（`#230`）、**Apple Bento**（`#231`）、**Google DeepMind**（`#232`）、**OpenAI Research**（`#233`）、**Meta / PyTorch**（`#234`）。
- **10 套实时 Design System**：浏览器内一键切换配色、边框圆角、线宽与字体（商务蓝 / Anthropic 暖沙 / Apple Bento `rx=14` / OpenAI 青绿 / DeepMind / Meta / Okabe-Ito 学术 / Sketch 手绘扰动 / Editorial 社论直角 / Mermaid 工程）。
- **Golden 30 QA 门禁**：全部 30 张黄金样本实测 **`0 hard fails, 0 overflow warnings`**。

---

## 60 秒用户动线：进来就能直接干活

整个站点的设计目标是 **“3 秒分流，最多 2 步拿到结果”**：

1. **首页直达（`#/`）**：无需登录、零外部 CDN。首屏直接提供**全局搜索框 + 5 个高频场景快捷词**（架构评审 / 高管汇报 / 论文配图 / 大厂范式 / 故障复盘），想看场景也可以整屏吸附滚动浏览 4 屏橱窗。
2. **三维正交工作台（`#/studio`）**：按 `5 Domain × 4 Structure × 7 Style` 或 8 种角色视角筛选。**所有筛选条件自动写入 URL**，点进详情页再点「返回」不会丢失筛选结果，还能把筛好的视图链接直接发给同事。
3. **详情页（`#/diagram/<id>`）——左看图换肤、右塞给 Agent**：
   - **左侧**：画布正上方一条 **10 套 Design System 横栏**，点一下即刻换肤；支持拖拽平移与 `Fit / 1:1 / 180%` 查看细节。
   - **右侧**：聚焦一个主任务——填上你的文档路径或主题，一键 **`复制完整 Agent 指令`**。底部一行紧凑导出：**`SVG`**（纯净兼容矢量）/ **`Copy PNG`**（直贴剪贴板 `Cmd+V` 粘进飞书/PPT/微信）/ **`2x PNG`** / **`Share`**（带当前主题和语言的深链）。
4. **10 秒一键装好 Skill**：
   ```bash
   curl -fsSL https://raw.githubusercontent.com/Liyuk/diagram-atlas/main/install.sh | bash
   ```
   自动克隆到 `~/.diagram-atlas`、同步 Zero-MCP Skill 到 `~/.agents/skills/` 和 `~/.claude/skills/`，并跑通一次流水线冒烟校验。

---

## 用 Live Sync 让架构图不再过期

不想每次手改图？仓库自带零外部依赖的 Python 3 流水线 `pipeline/run_pipeline.py`：

```bash
# Markdown / CSV / JSON / 目录 -> 脱敏 DiagramIR -> QA 门禁纯净 SVG
python3 pipeline/run_pipeline.py \
  --input examples/sample_input_prd.md \
  --mode once \
  --theme apple \
  --sink svg-file \
  --out /tmp/da_demo
```

- **默认隐私脱敏**：自动遮蔽邮箱、手机号、AWS/阿里云 AK、`sk-`、GitHub PAT、Bearer Token、私钥与 `password=`/`secret=`。
- **`source_hash` 幂等跳过**：真源未变时不重复渲染，CI 同步又快又干净。
- **多端输出**：支持本地 `svg-file`、`feishu-whiteboard`（`lark-cli`）、`feishu-doc` 与安全的 `--sink cmd`（`shlex.split` + `shell=False`）。

---

## 为什么坚持 Zero-MCP？

今天的编码 Agent（Claude Code、Cursor、Codex、Antigravity）本身就能读写本地文件、执行 Python 脚本。把模板检索硬包成一个需要常驻进程、端口和 OAuth 的 MCP 服务，只会徒增接入成本。

用**纯文件 Skill（`SKILL.md` + 146 骨架 + 标准库脚本）**，零后台进程、零锁定、QA 门禁确定性执行——同时保留了一个可选的 `mcp_server.py` 给极少数无法读本地文件的纯 MCP 客户端。

---

## 马上体验 & 欢迎交流

- **在线站点**：https://liyuk.github.io/diagram-atlas/
- **GitHub 仓库**：https://github.com/Liyuk/diagram-atlas
- **开源协议**：MIT（商业汇报、内部架构文档、学术论文均可放心使用）
