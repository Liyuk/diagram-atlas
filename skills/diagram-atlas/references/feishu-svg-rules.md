# 飞书原生白板 SVG / Mermaid / PlantUML 兼容性红线

基于 205 张真实飞书画板推送与预览图目检沉淀的实测规则。

## 1. SVG 原生可编辑硬红线
- **推荐原生图元**：`<rect rx>`、`<circle>`、`<ellipse>`、`<line>`、`<polyline>`、`<polygon>`、`<path>`（如桑基/价值池迁移平滑贝塞尔彩带）、`<text>`。
- **严禁标签与属性**（会导致飞书降级为图片、错位或丢失）：
  - `<filter>`、`<clipPath>`、`<mask>`、`<pattern>`、`<foreignObject>`、`<script>`
  - `opacity` 属性（用实色浅 Tint 替代透明叠加）
  - **`ns0:` XML 命名空间前缀**：Python `xml.etree.ElementTree.tostring()` 若未注册默认命名空间会输出 `<ns0:rect>`，飞书解析器会**静默跳过全部正文图元**！务必清理 `ns0:` 并用 `--validate` 拦截。
- **箭头坑**：**不要**在 `stroke-width > 4` 的粗线上使用 `marker-end`（`markerUnits="strokeWidth"` 会被飞书放大成巨型空心三角）。改用显式小 `<polygon>` 箭头。
- **必须包含 `viewBox`**：确保缩略图与放大编辑时比例准确。

## 2. Mermaid / PlantUML 注意事项
- **Mermaid**：8 种语法（`sequence`、`flowchart`、`mindmap`、`gantt`、`classDiagram`、`stateDiagram-v2`、`erDiagram`、`pie`）均原生支持；复杂架构图优先用可控坐标 SVG 避免飞线。
- **PlantUML**：
  - 飞书解析器不支持 `package "..." #HEX` 内联色值；
  - 中文状态名不要写成 `state "中文" as Alias : desc`，直接写 `待支付 : 描述`；
  - 会忽略 `skinparam linetype ortho`，多节点组件图优先改用 SVG。

## 3. `lark-cli` 路径与预览图经验
- 始终传 `--as user`；
- `@file` 只允许 `cwd`、`/tmp` 或 `~/files`，`sync_to_feishu.py` 已自动 stage 到 `/tmp/feishu-sync-stage/`；
- `whiteboard +export --output-type preview` 输出为 **`.jpg`**（不要写 `.png`），覆盖前先删除旧文件；
- 大型 100+ 模块画板在 `--push` 后需等待 **10–15 秒**再拉预览，避免拿到服务端缓存的旧缩略图。
