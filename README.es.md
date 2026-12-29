<h1 align="center">DiagramAtlas</h1>

<p align="center">
  <strong>146 diagramas SVG S+A · 24 figuras académicas Okabe-Ito · 5 paradigmas Big-Tech · 10 Design Systems · Agent Skill Zero-MCP</strong>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <b>Español</b>
</p>

## Inicio Rápido (Skill Zero-MCP)

```bash
git clone https://github.com/liyuk/diagram-atlas.git
cd diagram-atlas

# Instalar Skill en Claude Code / Antigravity / Codex
mkdir -p ~/.agents/skills && cp -r skills/feishu-diagram-studio ~/.agents/skills/

# Vista previa local (sin CDN externos)
python3 -m http.server -d docs 8765
```

## Características Principales

- **146 SVG puros S+A** (234 en archivo completo, 30 Golden QA)
- **24 figuras académicas Okabe-Ito** (`#206–#229`, fondo blanco apto para impresión y daltonismo)
- **5 laboratorios Big-Tech**: Anthropic (`#230`), **Apple Bento** (`#231`), Google DeepMind (`#232`), OpenAI (`#233`), Meta (`#234`)
- **10 Design Systems en vivo**: cambia el estilo de los 146 diagramas y exporta a 2x PNG / SVG limpio / enlace compartible
- **Zero-MCP por defecto**: `mcp_server.py` es solo un adaptador opcional para clientes MCP cerrados.

## Licencia

Copyright (c) 2026 DiagramAtlas Contributors. [MIT License](LICENSE).
