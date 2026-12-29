<p align="center">
  <img src="assets/logo-atlas.svg" width="64" height="64" alt="DiagramAtlas Logo"/>
</p>

<h1 align="center">DiagramAtlas</h1>

<p align="center">
  <strong>146 個の S+A 純 SVG 図譜 · 24 枚の Okabe-Ito 論文図 · 5 大手ラボ様式 · 10 種の Design System · Zero-MCP Agent Skill</strong>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <b>日本語</b> · <a href="README.ko.md">한국어</a> · <a href="README.es.md">Español</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="MIT License"/>
  <img src="https://img.shields.io/badge/SVGs-146%20S%2BA%20(234%20Archive)-10B981.svg" alt="146 S+A Pure SVGs"/>
  <img src="https://img.shields.io/badge/Academic-24%20Okabe--Ito%20Figs-0072B2.svg" alt="24 Academic Figures"/>
  <img src="https://img.shields.io/badge/Design%20Systems-10%20Live%20Themes-6366F1.svg" alt="10 Design Systems"/>
  <img src="https://img.shields.io/badge/Agent-Zero--MCP%20Skill-F59E0B.svg" alt="Zero-MCP Skill"/>
  <a href="https://liyuk.github.io/diagram-atlas/"><img src="https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-2563EB.svg" alt="Live Demo"/></a>
</p>

---

## ビジュアルショーケース

| 戦略ハウス（`#001`） | Multi-Agent × MCP（`#168`） | レッドチーム攻撃ツリー（`#196`） |
| :---: | :---: | :---: |
| <a href="https://liyuk.github.io/diagram-atlas/#/diagram/1"><img src="docs/svgs/01-strategic-house.svg" width="280" alt="Strategy House"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/168"><img src="docs/svgs/168-ai-multi-agent-context-mcp.svg" width="280" alt="Multi-Agent MCP"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/196"><img src="docs/svgs/196-lens-redteam-attack-tree.svg" width="280" alt="Red-Team Attack Tree"/></a> |
| **論文手法概要（`#206`）** | **Anthropic ウォームサンド（`#230`）** | **Apple Bento グリッド（`#231`）** |
| <a href="https://liyuk.github.io/diagram-atlas/#/diagram/206"><img src="docs/svgs/206-paper-method-overview.svg" width="280" alt="Method Overview"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/230"><img src="docs/svgs/230-lab-anthropic-agent-patterns.svg" width="280" alt="Anthropic Patterns"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/231"><img src="docs/svgs/231-lab-apple-bento-architecture.svg" width="280" alt="Apple Bento"/></a> |

---

## 統一ライブラリ件数

| コレクション | 件数 | 内容 |
| --- | ---: | --- |
| **厳選 S+A 純 SVG** | **146** | `99` 個の S-Tier コア骨格 + `47` 個の A-Tier バリアント |
| **ローカル全アーカイブ** | **234** | 履歴 SVG / Mermaid / PlantUML ソース `88` 件を含む |
| **学術論文図スイート** | **24** | `#206–#229`、Okabe-Ito 色覚多様性対応・純白背景 |
| **大手ラボ視覚様式** | **5** | Anthropic（`#230`）、**Apple Bento**（`#231`）、DeepMind（`#232`）、OpenAI（`#233`）、Meta（`#234`） |
| **Golden QA テンプレート** | **30** | `0 hard fails, 0 overflow warnings` 検証済み |

---

## おすすめの使い方（Feishu ホワイトボード対応）

1. **Web Studio → Feishu ホワイトボード / Figma / Overleaf**：オンラインで骨格を選んで SVG を保存し、そのまま Feishu ホワイトボードにドラッグ＆ドロップするだけで、図形やテキストをネイティブ編集できます（CLI 不要）。
2. **Agent Skill（`/diagram-atlas`）**：PRD・コード・論文草稿から任意のリポジトリで SVG を生成。
3. **Live Sync 自動更新**：`--mode watch`・`cron`・GitHub Actions、または `lark-cli` で Feishu ホワイトボードを自動更新。

## 30 秒クイックスタート（Zero-MCP Skill）

```bash
# 方法 1：1 行で自動導入（~/.diagram-atlas に clone し、~/.agents/skills・~/.claude/skills・~/.codex/skills に同期）
curl -fsSL https://raw.githubusercontent.com/Liyuk/diagram-atlas/main/install.sh | bash

# 方法 2：手動クローン
git clone https://github.com/Liyuk/diagram-atlas.git ~/.diagram-atlas
for d in ~/.agents/skills ~/.claude/skills ~/.codex/skills; do
  mkdir -p "$d" && cp -r ~/.diagram-atlas/skills/diagram-atlas "$d/"
done

# ローカルプレビュー（外部 CDN 不要）
python3 -m http.server -d ~/.diagram-atlas/docs 8765
```

### Agent での呼び出し例（どのリポジトリでも利用可）

- **Claude Code**：`/diagram-atlas docs/arch.md を読んでアーキテクチャ SVG を作成してください`
- **Codex**：`$diagram-atlas docs/arch.md を読んでアーキテクチャ SVG を作成してください`
- **Cursor / Antigravity**：`diagram-atlas`（`~/.diagram-atlas/skills/diagram-atlas/SKILL.md`）を参照して指示します。

### 自動更新 / Live Sync

```bash
# 1. 単発実行
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode once --theme apple --sink svg-file --out /tmp/da_demo
# 2. 保存時に自動再描画（watch）
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode watch --sink svg-file --out /tmp/da_demo
# 3. 定期実行（crontab -e に貼り付け、または .github/workflows/diagram-live-sync.yml を有効化）
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode schedule --emit-cron
# 4. 任意：Feishu ホワイトボードへ送信（事前に lark-cli の導入・ログインが必要）
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode once --sink feishu-whiteboard --token <WHITEBOARD_TOKEN>
```

> **MCP について**：本プロジェクトは標準で **Zero-MCP / Skill ファースト** です。常駐 MCP サーバーは不要です（`mcp_server.py` はローカルファイルにアクセスできない MCP 専用クライアント向けの任意オプションです）。

---

## 5 大手ラボ視覚様式

| ラボ | 番号 | 視覚特徴 |
| --- | :---: | --- |
| **Anthropic** | `#230` | `#FAF7F2` ウォームサンド背景・`#C96442` アクセント・コード構造との 1:1 対応 |
| **Apple Bento** | `#231` | `#F5F5F7` 背景・12 列グリッド・`14px` 角丸・SF Pro タイポグラフィ |
| **Google DeepMind** | `#232` | 機能別カラーグループ（Encoder / Dynamics / Environment）+ 閉ループ |
| **OpenAI Research** | `#233` | 92% モノクロ高コントラスト + 8% `#10A37F` ティール強調 |
| **Meta / PyTorch** | `#234` | 高密度コンピュートトポロジー + SW/HW 境界線の明示 |

---

## プライバシーとライセンス

- 公開リポジトリ・Web バンドルにプライベート Feishu URL や外部 CDN は一切含まれません。
- 詳細は [SECURITY.md](SECURITY.md) / [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。
- Copyright (c) 2026 DiagramAtlas Contributors. [MIT License](LICENSE).
