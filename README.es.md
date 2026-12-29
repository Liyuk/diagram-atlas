<p align="center">
  <img src="assets/logo-atlas.svg" width="64" height="64" alt="DiagramAtlas Logo"/>
</p>

<h1 align="center">DiagramAtlas</h1>

<p align="center">
  <strong>146 diagramas SVG S+A · 24 figuras académicas Okabe-Ito · 5 paradigmas Big-Tech · 10 Design Systems · Agent Skill Zero-MCP</strong>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <b>Español</b>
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

## Escaparate Visual

| Casa Estratégica (`#001`) | Multi-Agent × MCP (`#168`) | Árbol de Ataque (`#196`) |
| :---: | :---: | :---: |
| <a href="https://liyuk.github.io/diagram-atlas/#/diagram/1"><img src="docs/svgs/01-strategic-house.svg" width="280" alt="Strategy House"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/168"><img src="docs/svgs/168-ai-multi-agent-context-mcp.svg" width="280" alt="Multi-Agent MCP"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/196"><img src="docs/svgs/196-lens-redteam-attack-tree.svg" width="280" alt="Red-Team Attack Tree"/></a> |
| **Resumen de Método (`#206`)** | **Anthropic Arena Cálida (`#230`)** | **Apple Bento Grid (`#231`)** |
| <a href="https://liyuk.github.io/diagram-atlas/#/diagram/206"><img src="docs/svgs/206-paper-method-overview.svg" width="280" alt="Method Overview"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/230"><img src="docs/svgs/230-lab-anthropic-agent-patterns.svg" width="280" alt="Anthropic Patterns"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/231"><img src="docs/svgs/231-lab-apple-bento-architecture.svg" width="280" alt="Apple Bento"/></a> |

---

## Conteo Unificado de la Biblioteca

| Colección | Cantidad | Notas |
| --- | ---: | --- |
| **SVG Puros S+A Seleccionados** | **146** | `99` esqueletos S-Tier + `47` variantes A-Tier |
| **Archivo Local Completo** | **234** | Incluye `88` fuentes archivadas SVG / Mermaid / PlantUML |
| **Suite Académica** | **24** | `#206–#229`, Okabe-Ito apto para daltonismo sobre `#FFFFFF` |
| **Laboratorios Big-Tech** | **5** | Anthropic (`#230`), **Apple Bento** (`#231`), DeepMind (`#232`), OpenAI (`#233`), Meta (`#234`) |
| **Plantillas Golden QA** | **30** | Verificadas `0 hard fails, 0 overflow warnings` |

---

## Flujos Recomendados (Compatible con Feishu Whiteboard)

1. **Web Studio → Feishu Whiteboard / Figma / Overleaf**: elige un esqueleto, descarga el SVG limpio y arrástralo directamente a Feishu Whiteboard para editar nodos y textos de forma nativa (sin CLI).
2. **Agent Skill (`/diagram-atlas`)**: genera SVGs desde PRDs, código o borradores de papers en cualquier repo.
3. **Live Sync automático**: usa `--mode watch`, `cron`, GitHub Actions o `lark-cli` para actualizar Feishu Whiteboard en el sitio.

## Inicio Rápido en 30 Segundos (Skill Zero-MCP)

```bash
# Opción 1 (Recomendada · Skills CLI universal)
npx skills add Liyuk/diagram-atlas

# Opción 2 (Kit completo + Live Sync en ~/.diagram-atlas)
curl -fsSL https://raw.githubusercontent.com/Liyuk/diagram-atlas/main/install.sh | bash

# Opción 3: Clonación manual
git clone https://github.com/Liyuk/diagram-atlas.git ~/.diagram-atlas
for d in ~/.agents/skills ~/.claude/skills ~/.codex/skills; do
  mkdir -p "$d" && cp -r ~/.diagram-atlas/skills/diagram-atlas "$d/"
done

# Vista previa local (sin CDN externos)
python3 -m http.server -d ~/.diagram-atlas/docs 8765
```

### Cómo invocar el Skill en tu Agent (en cualquier repo)

- **Claude Code:** `/diagram-atlas Lee docs/arch.md y genera un SVG de arquitectura limpio`
- **Codex:** `$diagram-atlas Lee docs/arch.md y genera un SVG de arquitectura limpio`
- **Cursor / Antigravity:** menciona `diagram-atlas` (`~/.diagram-atlas/skills/diagram-atlas/SKILL.md`).

### Actualización Automática / Live Sync

```bash
# 1. Ejecución única
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode once --theme apple --sink svg-file --out /tmp/da_demo
# 2. Observador local (regenera al guardar el archivo)
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode watch --sink svg-file --out /tmp/da_demo
# 3. Programado (pega la línea en `crontab -e` o activa .github/workflows/diagram-live-sync.yml)
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode schedule --emit-cron
# 4. Opcional: Feishu Whiteboard (requiere lark-cli instalado y autenticado)
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode once --sink feishu-whiteboard --token <WHITEBOARD_TOKEN>
```

> **Nota sobre MCP**: DiagramAtlas es **Zero-MCP / Skill-first** por defecto. `mcp_server.py` es solo un adaptador opcional para clientes MCP aislados sin acceso a archivos locales.

---

## 5 Paradigmas Visuales Big-Tech

| Laboratorio | Plantilla | Firma Visual |
| --- | :---: | --- |
| **Anthropic** | `#230` | Fondo arena cálida `#FAF7F2`, acento `#C96442`, mapeo 1:1 con código |
| **Apple Bento** | `#231` | Fondo `#F5F5F7`, rejilla 12 columnas, esquinas `14px`, tipografía SF Pro |
| **Google DeepMind** | `#232` | Familias cromáticas funcionales (Encoder / Dynamics / Environment) + bucle cerrado |
| **OpenAI Research** | `#233` | 92% monocromo alto contraste + 8% énfasis `#10A37F` |
| **Meta / PyTorch** | `#234` | Topología de cómputo de alta densidad con frontera SW/HW explícita |

---

## Privacidad y Licencia

- Cero URLs privadas de Feishu y cero CDN externos en el repositorio público.
- Consulta [SECURITY.md](SECURITY.md) y [CONTRIBUTING.md](CONTRIBUTING.md).
- Copyright (c) 2026 DiagramAtlas Contributors. [MIT License](LICENSE).
