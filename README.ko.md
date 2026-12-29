<h1 align="center">DiagramAtlas</h1>

<p align="center">
  <strong>146개 S+A 순수 SVG 다이어그램 · 24개 Okabe-Ito 논문 도표 · 5대 빅테크 스타일 · 10개 Design System · Zero-MCP Agent Skill</strong>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <b>한국어</b> · <a href="README.es.md">Español</a>
</p>

## 빠른 시작 (Zero-MCP Skill)

```bash
git clone https://github.com/liyuk/diagram-atlas.git
cd diagram-atlas

# Agent Skill 설치 (Claude Code / Antigravity / Codex)
mkdir -p ~/.agents/skills && cp -r skills/feishu-diagram-studio ~/.agents/skills/

# 로컬 미리보기 (외부 CDN 없음)
python3 -m http.server -d docs 8765
```

## 핵심 기능

- **146개 엄선 S+A 순수 SVG** (전체 아카이브 234개, Golden QA 30개)
- **24개 Okabe-Ito 학술 논문 도표** (`#206–#229`, 색약 친화 화이트 캔버스)
- **5대 빅테크 랩 스타일**: Anthropic(`#230`), **Apple Bento**(`#231`), Google DeepMind(`#232`), OpenAI(`#233`), Meta(`#234`)
- **10개 실시간 Design System**: 146개 도표 즉시 테마 전환 및 2x PNG / Clean SVG / 공유 링크 내보내기
- **기본 Zero-MCP**: 별도 MCP 서버 불필요. `mcp_server.py`는 MCP 전용 클라이언트를 위한 선택 옵션입니다.

## 라이선스

Copyright (c) 2026 DiagramAtlas Contributors. [MIT License](LICENSE).
