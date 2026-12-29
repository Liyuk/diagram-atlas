# Introducing DiagramAtlas: 146 Curated SVG Diagrams, 10 Live Design Systems, and a Zero-MCP Agent Skill

Every engineering team and researcher runs into the same two diagram problems:

1. **AI-generated diagrams look generic or aren't editable.** You ask an LLM for a system architecture or paper figure, and you either get a cramped box-and-arrow Mermaid chart or a gorgeous raster PNG where fixing a single typo means regenerating the entire image.
2. **Architecture diagrams go stale silently.** Someone spends an afternoon aligning boxes in a whiteboard, the codebase changes 50 times, and six months later nobody trusts the diagram in the doc.

**[DiagramAtlas](https://github.com/Liyuk/diagram-atlas)** is an open-source (MIT) answer to both problems—built around **pure, editable SVG skeletons**, **live Design System theming**, and a **Zero-MCP Agent Skill**.

- **Live Studio:** https://liyuk.github.io/diagram-atlas/
- **GitHub Repository:** https://github.com/Liyuk/diagram-atlas

---

## What's Inside

- **146 curated S+A pure SVG diagrams** (`99` S-Tier core skeletons + `47` A-Tier variants, drawn from a `234`-diagram local archive), **all English by default** and hard-gated for clean vector import into Feishu Whiteboard, Figma, Notion, and Overleaf.
- **24 cross-disciplinary academic paper figures** (`#206–#229`): Okabe-Ito colorblind-safe palettes on pure `#FFFFFF` canvas, covering Method Overviews, Pareto Frontiers, Scaling Laws, Latency Breakdowns, Radar Charts, Tail-Latency CDFs, Survey Taxonomies, PRISMA Flows, Forest Plots, and Causal DAGs.
- **5 Big-Tech lab visual paradigms**: reference-grade layouts inspired by **Anthropic** (`#230`), **Apple Bento** (`#231`), **Google DeepMind** (`#232`), **OpenAI Research** (`#233`), and **Meta / PyTorch** (`#234`).
- **10 live Design Systems**: switch any diagram's palette, borders, corner radii, and typography right in the browser (`Slate`, `Anthropic Sand`, `Apple Bento`, `OpenAI Teal`, `DeepMind`, `Meta/PyTorch`, `Academic Okabe-Ito`, `Sketch`, `Editorial`, and `Mermaid`).
- **Golden 30 QA Gate**: every golden template passes XML validation and CJK/ASCII overflow linting with **`0 hard fails, 0 overflow warnings`**.

---

## The 60-Second User Flow

DiagramAtlas is designed around a **3-second split**—whether you just want a diagram right now or want to plug it into your AI coding agent:

1. **Search or pick a scenario on the Hero screen.**
   Open [liyuk.github.io/diagram-atlas](https://liyuk.github.io/diagram-atlas/), type a keyword, or click one of the 5 quick chips (`Arch Review`, `Exec Briefing`, `Academic Paper Suite`, `Big-Tech Labs`, `P0 Postmortem`). No account, no login, zero external CDNs.
2. **Filter by 3 orthogonal axes in the Studio (`#/studio`).**
   Narrow down by `5 Domain × 4 Structure × 7 Style`, or switch by Role (CTO, CEO, PM, AI Engineer, SRE, GTM, Manager, Researcher). Your filters stay synced in the URL—press **Back** from any diagram and your exact search state is preserved, or share the link with a teammate.
3. **Re-skin, export, or hand off to your Agent (`#/diagram/<id>`).**
   - Pick any of the **10 Design Systems** from the horizontal strip right above the canvas.
   - Drag to pan and inspect details at `Fit`, `1:1`, or `180%`.
   - Click **`Copy PNG`** to paste a crisp 2x image straight into Slack, Notion, Slides, or Feishu—or download **`SVG`** / **`2x PNG`** / copy a **`Share`** link with your chosen theme and language.
   - Or type your own topic/doc path and click **`Copy Full Agent Prompt`**.
4. **Install the Zero-MCP Skill in 10 seconds.**
   ```bash
   curl -fsSL https://raw.githubusercontent.com/Liyuk/diagram-atlas/main/install.sh | bash
   ```
   This clones the repo to `~/.diagram-atlas`, syncs the skill into `~/.agents/skills/` and `~/.claude/skills/`, and runs a smoke test on `examples/sample_input_prd.md`.

---

## Keeping Diagrams Evergreen with Live Sync

For teams that hate stale architecture docs, `pipeline/run_pipeline.py` runs a zero-dependency Python 3 pipeline:

```bash
# Markdown / CSV / JSON / directory -> Redacted DiagramIR -> QA-gated SVG
python3 pipeline/run_pipeline.py \
  --input examples/sample_input_prd.md \
  --mode once \
  --theme apple \
  --sink svg-file \
  --out /tmp/da_demo
```

- **Built-in privacy redaction**: automatically masks emails, phone numbers, AWS/Alibaba keys, `sk-` keys, GitHub PATs, Bearer tokens, private keys, and `password=`/`secret=` fields before rendering.
- **Idempotent `source_hash` diffing**: skips unchanged sources automatically so CI runs stay fast and quiet.
- **Pluggable outputs**: local `svg-file`, `feishu-whiteboard` (via `lark-cli`), `feishu-doc`, or `--sink cmd` (executed safely with `shlex.split` and `shell=False`).

---

## Why Zero-MCP?

Most diagram tools wrap a simple template lookup inside a persistent MCP server with ports, daemons, and auth boilerplate. Any modern coding agent (Claude Code, Cursor, Codex, Antigravity) already reads local files and runs Python.

Making DiagramAtlas a **plain file Skill (`SKILL.md` + 146 SVG skeletons + stdlib Python scripts)** means zero background processes, zero lock-in, and deterministic QA checks. (An optional `mcp_server.py` is still included for sandboxed MCP-only clients.)

---

## Try It & Contribute

- **Explore online:** https://liyuk.github.io/diagram-atlas/
- **Star or fork on GitHub:** https://github.com/Liyuk/diagram-atlas
- **License:** MIT — use it freely in commercial decks, internal RFCs, and academic papers.
