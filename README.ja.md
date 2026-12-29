<h1 align="center">DiagramAtlas</h1>

<p align="center">
  <strong>146 個の S+A 純 SVG 図譜 · 24 枚の Okabe-Ito 論文図 · 5 大手ラボ様式 · 10 種の Design System · Zero-MCP Agent Skill</strong>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <b>日本語</b> · <a href="README.ko.md">한국어</a> · <a href="README.es.md">Español</a>
</p>

## クイックスタート（Zero-MCP Skill）

```bash
git clone https://github.com/liyuk/diagram-atlas.git
cd diagram-atlas

# Agent Skill の配置（Claude Code / Antigravity / Codex）
mkdir -p ~/.agents/skills && cp -r skills/feishu-diagram-studio ~/.agents/skills/

# ローカルプレビュー（外部 CDN 不要）
python3 -m http.server -d docs 8765
```

## 主な特徴

- **146 枚の厳選 S+A 純 SVG**（全アーカイブ 234 枚、Golden QA 30 枚）
- **24 枚の Okabe-Ito 学術論文図**（`#206–#229`、色覚多様性対応・純白背景）
- **5 大手ラボの視覚様式**：Anthropic（`#230`）、**Apple Bento**（`#231`）、Google DeepMind（`#232`）、OpenAI（`#233`）、Meta（`#234`）
- **10 種のライブ Design System**：全 146 図を即時テーマ切替し、2x PNG / Clean SVG / 共有リンクを出力
- **Zero-MCP 標準**：常駐 MCP サーバー不要。`mcp_server.py` は MCP 専用クライアント向けの任意オプションです。

## ライセンス

Copyright (c) 2026 DiagramAtlas Contributors. [MIT License](LICENSE).
