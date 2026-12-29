<p align="center">
  <img src="assets/logo-atlas.svg" width="64" height="64" alt="DiagramAtlas Logo"/>
</p>

<h1 align="center">DiagramAtlas</h1>

<p align="center">
  <strong>146개 S+A 순수 SVG 다이어그램 · 24개 Okabe-Ito 논문 도표 · 5대 빅테크 스타일 · 10개 Design System · Zero-MCP Agent Skill</strong>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <b>한국어</b> · <a href="README.es.md">Español</a>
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

## 비주얼 쇼케이스

| 전략 하우스 (`#001`) | Multi-Agent × MCP (`#168`) | 레드팀 공격 트리 (`#196`) |
| :---: | :---: | :---: |
| <a href="https://liyuk.github.io/diagram-atlas/#/diagram/1"><img src="docs/svgs/01-strategic-house.svg" width="280" alt="Strategy House"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/168"><img src="docs/svgs/168-ai-multi-agent-context-mcp.svg" width="280" alt="Multi-Agent MCP"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/196"><img src="docs/svgs/196-lens-redteam-attack-tree.svg" width="280" alt="Red-Team Attack Tree"/></a> |
| **논문 방법 개요 (`#206`)** | **Anthropic 웜 샌드 (`#230`)** | **Apple Bento 그리드 (`#231`)** |
| <a href="https://liyuk.github.io/diagram-atlas/#/diagram/206"><img src="docs/svgs/206-paper-method-overview.svg" width="280" alt="Method Overview"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/230"><img src="docs/svgs/230-lab-anthropic-agent-patterns.svg" width="280" alt="Anthropic Patterns"/></a> | <a href="https://liyuk.github.io/diagram-atlas/#/diagram/231"><img src="docs/svgs/231-lab-apple-bento-architecture.svg" width="280" alt="Apple Bento"/></a> |

---

## 통합 라이브러리 수량

| 컬렉션 | 수량 | 설명 |
| --- | ---: | --- |
| **엄선 S+A 순수 SVG** | **146** | `99`개 S-Tier 핵심 골격 + `47`개 A-Tier 변형 |
| **로컬 전체 아카이브** | **234** | 과거 SVG / Mermaid / PlantUML 소스 `88`개 포함 |
| **학술 논문 도표 스위트** | **24** | `#206–#229`, Okabe-Ito 색약 친화 화이트 캔버스 |
| **빅테크 랩 스타일** | **5** | Anthropic(`#230`), **Apple Bento**(`#231`), DeepMind(`#232`), OpenAI(`#233`), Meta(`#234`) |
| **Golden QA 템플릿** | **30** | `0 hard fails, 0 overflow warnings` 검증 완료 |

---

## 추천 워크플로 (Feishu 화이트보드 호환)

1. **Web Studio → Feishu 화이트보드 / Figma / Overleaf**: 온라인에서 골격을 고르고 SVG를 내려받아 Feishu 화이트보드에 그대로 드래그하면 도형과 텍스트를 네이티브로 편집할 수 있습니다(CLI 불필요).
2. **Agent Skill (`/diagram-atlas`)**: 어느 저장소에서나 PRD·코드·논문 초안으로 SVG 생성.
3. **Live Sync 자동 업데이트**: `--mode watch`, `cron`, GitHub Actions 또는 `lark-cli`로 Feishu 화이트보드 자동 동기화.

## 30초 빠른 시작 (Zero-MCP Skill)

```bash
# 방법 1: 한 줄 자동 설치 (~/.diagram-atlas에 clone 후 ~/.agents/skills, ~/.claude/skills, ~/.codex/skills에 동기화)
curl -fsSL https://raw.githubusercontent.com/Liyuk/diagram-atlas/main/install.sh | bash

# 방법 2: 수동 클론
git clone https://github.com/Liyuk/diagram-atlas.git ~/.diagram-atlas
for d in ~/.agents/skills ~/.claude/skills ~/.codex/skills; do
  mkdir -p "$d" && cp -r ~/.diagram-atlas/skills/diagram-atlas "$d/"
done

# 로컬 미리보기 (외부 CDN 없음)
python3 -m http.server -d ~/.diagram-atlas/docs 8765
```

### Agent 호출 예시 (어느 저장소에서나 동작)

- **Claude Code**: `/diagram-atlas docs/arch.md를 읽고 아키텍처 SVG를 생성해 주세요`
- **Codex**: `$diagram-atlas docs/arch.md를 읽고 아키텍처 SVG를 생성해 주세요`
- **Cursor / Antigravity**: `diagram-atlas` (`~/.diagram-atlas/skills/diagram-atlas/SKILL.md`)를 참조하도록 요청하세요.

### 자동 업데이트 / Live Sync

```bash
# 1. 단발 실행
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode once --theme apple --sink svg-file --out /tmp/da_demo
# 2. 파일 저장 시 자동 재생성 (watch)
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode watch --sink svg-file --out /tmp/da_demo
# 3. 예약 실행 (crontab -e 등록 또는 .github/workflows/diagram-live-sync.yml 활성화)
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode schedule --emit-cron
# 4. 선택: Feishu 화이트보드 푸시 (사전 lark-cli 설치·로그인 필요)
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode once --sink feishu-whiteboard --token <WHITEBOARD_TOKEN>
```

> **MCP 안내**: 본 프로젝트는 기본적으로 **Zero-MCP / Skill 우선** 구조입니다. 별도 MCP 서버가 필요하지 않으며, `mcp_server.py`는 로컬 파일 접근이 불가능한 MCP 전용 클라이언트를 위한 선택 옵션입니다.

---

## 5대 빅테크 랩 스타일

| 랩 | 번호 | 시각 특징 |
| --- | :---: | --- |
| **Anthropic** | `#230` | `#FAF7F2` 웜 샌드 배경 · `#C96442` 포인트 · 코드 흐름과 1:1 매핑 |
| **Apple Bento** | `#231` | `#F5F5F7` 배경 · 12열 그리드 · `14px` 하드웨어급 라운드 · SF Pro 서체 |
| **Google DeepMind** | `#232` | 기능별 컬러 패밀리 (Encoder / Dynamics / Environment) + 폐루프 |
| **OpenAI Research** | `#233` | 92% 모노크롬 고대비 + 8% `#10A37F` 틸 포인트 |
| **Meta / PyTorch** | `#234` | 고밀도 컴퓨트 토폴로지 + SW/HW 경계선 명시 |

---

## 개인정보 보호 및 라이선스

- 공개 저장소와 웹 번들에는 비공개 Feishu URL이나 외부 CDN이 전혀 포함되지 않습니다.
- 자세한 내용은 [SECURITY.md](SECURITY.md) / [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요.
- Copyright (c) 2026 DiagramAtlas Contributors. [MIT License](LICENSE).
