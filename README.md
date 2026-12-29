<p align="center">
  <img src="assets/logo-atlas.svg" width="64" height="64" alt="DiagramAtlas Logo"/>
</p>

<h1 align="center">DiagramAtlas</h1>

<p align="center">
  <strong>146 curated S+A pure SVG diagrams, 24 Okabe-Ito academic paper figures, 5 Big-Tech visual paradigms, 6 live Design Systems, and a Zero-MCP Agent Skill.</strong>
</p>

<p align="center">
  <b>English</b> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.es.md">Español</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="MIT License"/>
  <img src="https://img.shields.io/badge/SVGs-146%20S%2BA%20(234%20Archive)-10B981.svg" alt="146 S+A Pure SVGs"/>
  <img src="https://img.shields.io/badge/Academic-24%20Okabe--Ito%20Figs-0072B2.svg" alt="24 Academic Figures"/>
  <img src="https://img.shields.io/badge/Design%20Systems-6%20Live%20Themes-6366F1.svg" alt="6 Design Systems"/>
  <img src="https://img.shields.io/badge/Agent-Zero--MCP%20Skill-F59E0B.svg" alt="Zero-MCP Skill"/>
  <a href="https://liyuk.github.io/diagram-atlas/"><img src="https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-2563EB.svg" alt="Live Demo"/></a>
</p>

---

## Visual Showcase

| Strategy House (`#001`) | Multi-Agent × MCP (`#168`) | Red-Team Attack Tree (`#196`) |
| :---: | :---: | :---: |
| <a href="https://liyuk.github.io/diagram-atlas/#/diagram/1"><img src="docs/svgs/01-strategic-house.svg" width="280" alt="Strategy House"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/168"><img src="docs/svgs/168-ai-multi-agent-context-mcp.svg" width="280" alt="Multi-Agent MCP"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/196"><img src="docs/svgs/196-lens-redteam-attack-tree.svg" width="280" alt="Red-Team Attack Tree"/></a> |
| **Paper Method Overview (`#206`)** | **Anthropic Warm Sand (`#230`)** | **Apple Bento Grid (`#231`)** |
| <a href="https://liyuk.github.io/diagram-atlas/#/diagram/206"><img src="docs/svgs/206-paper-method-overview.svg" width="280" alt="Method Overview"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/230"><img src="docs/svgs/230-lab-anthropic-agent-patterns.svg" width="280" alt="Anthropic Patterns"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/231"><img src="docs/svgs/231-lab-apple-bento-architecture.svg" width="280" alt="Apple Bento"/></a> |

---

> Read the launch post: **[Introducing DiagramAtlas](blog/introducing-diagram-atlas.md)** ([中文博客](blog/introducing-diagram-atlas.zh-CN.md))

## Why DiagramAtlas?

- **Zero-MCP Agent Skill (`SKILL.md`)** — No daemon server, no ports, no OAuth. Drop the skill into Claude Code, Cursor, Codex, or Antigravity and let your agent read `SKILL.md` + 146 SVG skeletons directly.
- **6 Orthogonal Live Design Systems** — Re-theme diagrams in the browser across **Default (Slate)**, **Anthropic Sand**, **Apple Bento** (`rx=14`), **Academic (Okabe-Ito)**, **Editorial** (`rx=0` serif), and **Sketch** (hand-drawn wobble), with **Clean SVG**, **2x PNG**, and **shareable permalink** export.
- **3-Axis Orthogonal Taxonomy** — `5 Domain × 4 Structure × 7 Style` covering executive strategy, cloud/SRE architecture, AI/LLM stacks, org/management, and **24 cross-disciplinary Okabe-Ito paper figures** (`#206–#229`).
- **5 Big-Tech Lab Visual Paradigms** — Reference-grade layouts & tokens inspired by **Anthropic** (`#230`), **Apple Bento** (`#231`), **Google DeepMind** (`#232`), **OpenAI Research** (`#233`), and **Meta / PyTorch** (`#234`).
- **Evergreen Live Sync Pipeline** — Zero-dependency Python stdlib CLI (`pipeline/run_pipeline.py`) with PII/secret redaction, SHA-256 `source_hash` idempotent skipping, and automated QA gating (`scripts/svg_qa_check.py`).
- **100% Editable SVG & Feishu Compatible** — Hard-gated against `<filter>`, `<clipPath>`, `opacity`, and `<foreignObject>` on export so diagrams import cleanly into Feishu Whiteboard, Figma, Notion, and Overleaf.

---

## Unified Library Counts

| Collection | Count | Notes |
| --- | ---: | --- |
| **Curated S+A Pure SVGs** | **146** | `99` S-Tier core skeletons + `47` A-Tier high-frequency variants |
| **Full Local Archive** | **234** | Includes `88` archived/legacy SVG, Mermaid & PlantUML sources |
| **Academic Paper Suite** | **24** | `#206–#229`, Okabe-Ito colorblind-safe on pure `#FFFFFF` canvas |
| **Big-Tech Lab Paradigms** | **5** | Anthropic (`#230`), **Apple Bento** (`#231`), DeepMind (`#232`), OpenAI (`#233`), Meta (`#234`) |
| **Golden QA Templates** | **30** | Verified `0 hard fails, 0 overflow warnings` |

---

## Recommended Workflows

DiagramAtlas is designed to plug cleanly into the way you already work—including **Feishu Whiteboard**, where exported SVGs become natively editable:

1. **Web Studio → Feishu Whiteboard / Figma / Overleaf (No CLI needed):** Open [liyuk.github.io/diagram-atlas](https://liyuk.github.io/diagram-atlas/), pick a skeleton, switch between the 6 orthogonal Design Systems, download the clean **SVG**, and **drag it straight onto a Feishu Whiteboard** (or into Figma / Overleaf). Because forbidden tags and `opacity` are hard-gated out, nodes, boxes, and text remain natively editable. Use **`Copy PNG`** for quick pasting into Slides or chat.
2. **Coding Agent Skill (`/diagram-atlas`):** Install once with the command below and turn PRDs, codebases, or paper drafts into editable SVGs from any repository.
3. **Evergreen Live Sync:** Run `pipeline/run_pipeline.py` locally with `--mode watch`, schedule it via `cron` / GitHub Actions, or push in place to Feishu Whiteboard via `lark-cli`.

## 30-Second Quick Start (Zero-MCP Skill)

Start with the first command—the web studio is for picking frameworks & copying prompts, while your Agent handles the drawing & delivery:

```bash
# Option 1 (Quickest · Universal Skills CLI): works across Claude Code, Codex, Cursor, Antigravity
npx skills add Liyuk/diagram-atlas

# Option 2 (Full Local Kit + Live Sync): clones 146 skeletons & pipeline to ~/.diagram-atlas
curl -fsSL https://raw.githubusercontent.com/Liyuk/diagram-atlas/main/install.sh | bash

# Option 3: Manual clone & install
git clone https://github.com/Liyuk/diagram-atlas.git ~/.diagram-atlas
for d in ~/.agents/skills ~/.claude/skills ~/.codex/skills; do
  mkdir -p "$d" && cp -r ~/.diagram-atlas/skills/diagram-atlas "$d/"
done

# Preview the web studio locally (zero external CDNs)
python3 -m http.server -d ~/.diagram-atlas/docs 8765
# Open http://127.0.0.1:8765
```

### Use the Skill in Your Agent (Works in Any Repo)

Once installed, the skill defaults to `$DIAGRAM_ATLAS_HOME` (fallback: `~/.diagram-atlas`), so you can invoke it from **any** project directory:

- **Claude Code:**
  ```text
  /diagram-atlas Read docs/arch.md and generate a clean architecture SVG
  ```
- **Codex:**
  ```text
  $diagram-atlas Read docs/arch.md and generate a clean architecture SVG
  ```
- **Cursor / Antigravity:**
  Mention `diagram-atlas` or tell the agent to read `~/.diagram-atlas/skills/diagram-atlas/SKILL.md`.

### Auto-Update / Live Sync Pipeline (Zero External Python Deps)

Every mode computes a SHA-256 `source_hash` and skips unchanged sources automatically.

```bash
# 1. Single run: Markdown / CSV / JSON / dir -> Redacted DiagramIR -> Clean QA-gated SVG
python3 ~/.diagram-atlas/pipeline/run_pipeline.py \
  --input docs/arch.md \
  --mode once \
  --theme apple \
  --sink svg-file \
  --out /tmp/da_demo

# 2. Local live watcher: auto re-render whenever the source file changes
python3 ~/.diagram-atlas/pipeline/run_pipeline.py \
  --input docs/arch.md \
  --mode watch \
  --sink svg-file \
  --out /tmp/da_demo

# 3. Scheduled sync (print cron line to paste into `crontab -e`)
python3 ~/.diagram-atlas/pipeline/run_pipeline.py \
  --input docs/arch.md \
  --mode schedule \
  --emit-cron
# Or enable the included GitHub Actions workflow: .github/workflows/diagram-live-sync.yml

# 4. Optional: Push directly to Feishu Whiteboard
# Prerequisite: install & log in with `lark-cli`, then copy <WHITEBOARD_TOKEN> from the board URL/block
python3 ~/.diagram-atlas/pipeline/run_pipeline.py \
  --input docs/arch.md --mode once --sink feishu-whiteboard --token <WHITEBOARD_TOKEN>

# Validate all 234 sources & run Golden 30 QA + integrity suite
python3 ~/.diagram-atlas/sync_to_feishu.py --validate
python3 ~/.diagram-atlas/scripts/svg_qa_check.py
python3 -m unittest discover -s ~/.diagram-atlas/tests -v
```

> **Note on MCP:** DiagramAtlas is **Skill-first / Zero-MCP** by default. An optional zero-dependency stdio server (`mcp_server.py`) is included solely for sandboxed MCP-only clients that cannot read local files directly.

---

## Big-Tech Visual Paradigms (5 Labs)

| Lab | Template | Visual Signature |
| --- | :---: | --- |
| **Anthropic** | `#230` | Warm sand canvas `#FAF7F2`, terracotta accent `#C96442`, 1:1 code-pattern mapping |
| **Apple Bento** | `#231` | `#F5F5F7` canvas, strict 12-col grid, `14px` hardware-grade rounded corners, SF Pro typography |
| **Google DeepMind** | `#232` | Color-family grouping (Encoder / Dynamics / Environment) + closed feedback loop |
| **OpenAI Research** | `#233` | 92% high-contrast monochrome + 8% `#10A37F` teal focus on core loop |
| **Meta / PyTorch** | `#234` | High-density compute topology with explicit SW/HW boundary line |

---

## Privacy & Security

- Zero private Feishu document URLs in any public repo file or web bundle.
- Zero external CDNs in `docs/index.html` — works completely offline.
- Built-in redaction for emails, phone numbers, AWS/Alibaba AK, `sk-` keys, GitHub PATs (`ghp_`/`github_pat_`), Bearer tokens, private keys, and `password=`/`secret=` fields.
- See [SECURITY.md](SECURITY.md) and [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Copyright (c) 2026 DiagramAtlas Contributors. Released under the [MIT License](LICENSE).
