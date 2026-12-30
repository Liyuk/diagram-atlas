#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build whole-site Frosted Glassmorphism + Full-Screen Scroll-Storytelling
+ 3-Page Routed (#/ , #/studio , #/pipeline) + "塞给 Agent" zero-CDN GitHub Pages site.

PRIVACY: ZERO `my.feishu.cn` doc URLs appear anywhere in the generated site.
Clicking any diagram opens a frosted-glass modal that generates a ready-to-copy
Agent prompt telling your AI agent which SKILL.md, SVG skeleton, and input to read.
"""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SVGS_DIR = DOCS / "svgs"
DATA_DIR = DOCS / "data"
ASSETS_SRC = ROOT / "assets"
ASSETS_DST = DOCS / "assets"
CATALOG_FILE = ROOT / "catalog.json"

ROLES = [
    {"id": "cto", "name": "CTO / 架构师", "desc": "系统演进、微服务边界、安全威胁与血缘治理", "ids": [2, 46, 48, 56, 87, 94, 152, 196]},
    {"id": "ceo", "name": "CEO / 创始人", "desc": "战略屋、增长飞轮、ARR 瀑布、P&L 与融资跑道", "ids": [1, 7, 119, 174, 175, 183, 184]},
    {"id": "pm", "name": "产品经理 / PM", "desc": "问题映射、诊断漏斗、服务蓝图、OST 与用户旅程", "ids": [5, 6, 53, 93, 100, 101, 103, 122]},
    {"id": "ai", "name": "AI / 算法工程师", "desc": "训练/推理全景、Multi-Agent × MCP、4D 并行与评测护栏", "ids": [66, 72, 73, 74, 80, 168, 169, 171]},
    {"id": "sre", "name": "研发 / SRE", "desc": "时空图、Quorum、火焰图、爆炸半径与 OTel 链路", "ids": [40, 42, 45, 63, 83, 150, 151, 165, 167]},
    {"id": "biz", "name": "运营 / 市场 / 售前", "desc": "Wardley Map、TAM/GTM、Marimekko 与 MEDDPICC", "ids": [54, 71, 96, 104, 116, 117, 118, 186]},
    {"id": "mgmt", "name": "HR / 团队管理者", "desc": "季度校准、情境领导、团队拓扑、VSM 与人才九宫格", "ids": [84, 92, 99, 113, 176, 189]},
    {"id": "paper", "name": "学术研究者 / 论文作者", "desc": "24 张全学科 Okabe-Ito 纯白底：AI/ML、系统、综述、PRISMA/森林/因果", "ids": [206, 207, 208, 209, 210, 211, 218, 222, 225, 227, 228, 229]},
]

SCENARIOS = [
    {"id": "exec", "name": "高管季度汇报", "keywords": "战略 汇报 季度 arr pnl 增长", "ids": [1, 2, 84, 119, 174, 183]},
    {"id": "arch", "name": "系统架构评审", "keywords": "架构 微服务 安全 攻击树 c4 mesh", "ids": [46, 48, 56, 152, 165, 196]},
    {"id": "postmortem", "name": "P0 故障复盘", "keywords": "故障 复盘 火焰图 延迟 可观测 根因", "ids": [8, 83, 150, 151, 165, 222]},
    {"id": "bp", "name": "融资 BP / 财务", "keywords": "融资 股权 现金流 tam 留存 cohort", "ids": [71, 116, 118, 183, 184]},
    {"id": "presales", "name": "B2B 售前方案", "keywords": "售前 客户 蓝图 演进 权力地图", "ids": [53, 54, 91, 186]},
    {"id": "content", "name": "爆款信息图 / 社论", "keywords": "海报 信息图 冰山 漫画 3d bento", "ids": [161, 177, 178, 180, 181, 182]},
    {"id": "paper", "name": "全学科论文配图 (24 张)", "keywords": "论文 学术 method pareto scaling ablation radar cdf prisma forest causal", "ids": [206, 207, 208, 210, 211, 218, 219, 222, 223, 225, 227, 228, 229]},
    {"id": "bigtech", "name": "大厂视觉范式 (5 家)", "keywords": "anthropic apple deepmind openai meta pytorch bento 暖沙", "ids": [230, 231, 232, 233, 234]},
    {"id": "onboarding", "name": "新员工 Onboarding", "keywords": "新人 入职 拓扑 上下游 团队", "ids": [2, 46, 86, 99, 152]},
]


PREFIXES = (
    "book-", "mkt-", "prd-", "biz-", "fin-", "strat-", "gov-", "sales-",
    "ops-", "hr-", "lens-", "paper-", "lab-", "comm-", "app-", "ref-",
    "epv-", "past-", "nano-", "tool-", "sre-", "sec-", "devops-", "ai-",
    "data-", "mlops-", "fe-", "perf-", "topo-", "suite-", "infographic-",
    "llm-", "sketch-",
)
ACRONYMS = {
    "ai": "AI", "llm": "LLM", "mcp": "MCP", "sre": "SRE", "api": "API",
    "arr": "ARR", "okr": "OKR", "kpi": "KPI", "c4": "C4", "ddd": "DDD",
    "cqrs": "CQRS", "otel": "OTel", "cicd": "CI/CD", "iam": "IAM",
    "oauth": "OAuth", "oidc": "OIDC", "rebac": "ReBAC", "vpc": "VPC",
    "k8s": "K8s", "gpu": "GPU", "4d": "4D", "ab": "A/B", "mlops": "MLOps",
    "pnl": "P&L", "tam": "TAM", "gtm": "GTM", "cpm": "CPM", "pert": "PERT",
    "b2b": "B2B", "meddpicc": "MEDDPICC", "hr": "HR", "ddia": "DDIA",
    "lsm": "LSM", "cap": "CAP", "pacelc": "PACELC", "vsm": "VSM",
    "dora": "DORA", "bcg": "BCG", "scqa": "SCQA", "mece": "MECE",
    "prisma": "PRISMA", "dag": "DAG", "cdf": "CDF", "hbm": "HBM",
    "rlhf": "RLHF", "ppc": "PPC", "er": "ER", "ev": "EV", "ui": "UI",
    "os": "OS", "d2": "D2", "2x2": "2×2", "xy": "XY", "3tier": "3-Tier",
    "6color": "6-Color", "9box": "9-Box", "18m": "18-Month", "cld": "CLD",
    "pmf": "PMF", "doma": "DOMA", "mq": "MQ", "db": "DB", "gitops": "GitOps",
    "devops": "DevOps", "pytorch": "PyTorch", "openai": "OpenAI",
    "deepmind": "DeepMind", "bytebytego": "ByteByteGo", "excalidraw": "Excalidraw",
    "drawio": "Draw.io", "archimate": "ArchiMate", "figjam": "FigJam",
    "whimsical": "Whimsical", "shapeup": "Shape Up", "redteam": "Red-Team",
}

def slug_to_english_title(filename: str) -> str:
    stem = Path(filename).stem
    stem = re.sub(r'^\d+-', '', stem)
    for pref in PREFIXES:
        if stem.startswith(pref):
            stem = stem[len(pref):]
            break
    words = [w for w in stem.replace('_', '-').split('-') if w]
    out = [ACRONYMS.get(w.lower(), w.capitalize()) for w in words]
    return " ".join(out) or stem


def main():
    catalog = json.loads(CATALOG_FILE.read_text(encoding="utf-8"))
    sa = [c for c in catalog if c.get("tier") in ("S", "A")]
    assert len(sa) == 149, f"Expected 149 S+A boards, got {len(sa)}"

    if DOCS.exists():
        shutil.rmtree(DOCS)
    SVGS_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if ASSETS_SRC.exists():
        shutil.copytree(ASSETS_SRC, ASSETS_DST)
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    (DOCS / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://liyuk.github.io/diagram-atlas/sitemap.xml\n", encoding="utf-8")
    (DOCS / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://liyuk.github.io/diagram-atlas/</loc></url></urlset>\n', encoding="utf-8")

    items = []
    for c in sorted(sa, key=lambda x: (0 if x["tier"] == "S" else 1, x["id"])):
        src = ROOT / c["source"]
        dst_name = src.name
        shutil.copy2(src, SVGS_DIR / dst_name)
        head = src.read_text(encoding="utf-8", errors="ignore")[:800]
        m_vb = re.search(r'viewBox=["\']\s*[-\d.]+\s+[-\d.]+\s+([\d.]+)\s+([\d.]+)', head)
        m_w = re.search(r'\bwidth=["\']([\d.]+)', head)
        m_h = re.search(r'\bheight=["\']([\d.]+)', head)
        if m_vb:
            svg_w, svg_h = float(m_vb.group(1)), float(m_vb.group(2))
        elif m_w and m_h:
            svg_w, svg_h = float(m_w.group(1)), float(m_h.group(1))
        else:
            svg_w, svg_h = 1440.0, 860.0
        items.append({
            "id": c["id"],
            "title": c["title"],
            "title_en": slug_to_english_title(dst_name),
            "domain": c["domain"],
            "structure": c["structure"],
            "style": c["style"],
            "tier": c["tier"],
            "source": c["source"],
            "svg_url": f"svgs/{dst_name}",
            "w": int(round(svg_w)),
            "h": int(round(svg_h)),
            "golden": bool(c.get("golden_path")),
            "tags": c.get("tags", []),
            "use_when": c.get("use_when", ""),
        })

    payload = json.dumps(items, ensure_ascii=False, indent=2)
    (DATA_DIR / "catalog_117.json").write_text(payload, encoding="utf-8")
    (DATA_DIR / "catalog_sa.json").write_text(payload, encoding="utf-8")

    items_json = json.dumps(items, ensure_ascii=False)
    roles_json = json.dumps(ROLES, ensure_ascii=False)
    scenarios_json = json.dumps(SCENARIOS, ensure_ascii=False)

    html = f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<meta name="description" content="DiagramAtlas: 146 curated S+A pure SVG diagrams, 24 Okabe-Ito academic paper figures, 5 Big-Tech lab visual paradigms, 6 live Design Systems, and a Zero-MCP Agent Skill."/>
<meta property="og:type" content="website"/>
<meta property="og:title" content="DiagramAtlas — 146 Pure SVG Diagrams & Zero-MCP Agent Skill"/>
<meta property="og:description" content="Curated architecture, strategy, and Okabe-Ito academic paper SVG skeletons with 6 live Design Systems, 2x PNG export, and shareable links."/>
<link rel="canonical" href="https://liyuk.github.io/diagram-atlas/"/>
<meta property="og:url" content="https://liyuk.github.io/diagram-atlas/"/>
<meta property="og:image" content="https://liyuk.github.io/diagram-atlas/assets/hero-wallpaper.jpg"/>
<meta name="twitter:card" content="summary_large_image"/>
<meta name="twitter:title" content="DiagramAtlas — 146 Pure SVG Diagrams & Zero-MCP Agent Skill"/>
<meta name="twitter:description" content="Evergreen SVG decision diagrams, 6 live Design Systems, and 24 academic paper figures."/>
<meta name="twitter:image" content="https://liyuk.github.io/diagram-atlas/assets/hero-wallpaper.jpg"/>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"SoftwareApplication","name":"DiagramAtlas","applicationCategory":"DeveloperApplication","operatingSystem":"Any","url":"https://liyuk.github.io/diagram-atlas/","codeRepository":"https://github.com/liyuk/diagram-atlas","license":"https://opensource.org/licenses/MIT","description":"146 curated S+A pure SVG diagrams, 24 Okabe-Ito academic paper figures, 5 Big-Tech lab visual paradigms, 6 live Design Systems, and a Zero-MCP Agent Skill."}}</script>
<link rel="icon" type="image/svg+xml" href="assets/logo-atlas.svg"/>
<title>DiagramAtlas · 146 S+A Pure SVG Diagrams &amp; Zero-MCP Agent Skill</title>
<style>
  :root {{
    --bg: #050914;
    --glass: rgba(255, 255, 255, 0.068);
    --glass-strong: rgba(255, 255, 255, 0.115);
    --glass-bdr: rgba(255, 255, 255, 0.17);
    --glass-bdr-hi: rgba(147, 197, 253, 0.55);
    --ink: #F8FAFC;
    --muted: #CBD5E1;
    --dim: #94A3B8;
    --blue: #60A5FA;
    --nav-bg: rgba(10, 16, 34, 0.58);
    --hero-bg: rgba(12, 19, 38, 0.48);
    --sel-bg: rgba(15, 23, 42, 0.72);
    --modal-bg: rgba(15, 23, 42, 0.84);
    --code-bg: rgba(5, 9, 20, 0.72);
    --code-ink: #93C5FD;
    --glow: rgba(96, 165, 250, 0.22);
    --aurora:
      radial-gradient(820px 520px at 12% 14%, rgba(59, 130, 246, 0.34), transparent 65%),
      radial-gradient(760px 540px at 88% 18%, rgba(139, 92, 246, 0.32), transparent 62%),
      radial-gradient(720px 520px at 78% 82%, rgba(16, 185, 129, 0.24), transparent 65%),
      radial-gradient(680px 480px at 18% 86%, rgba(14, 165, 233, 0.26), transparent 65%),
      #050914;
    --dot: rgba(255,255,255,0.09);
  }}
  [data-theme="light"] {{
    --bg: #EEF2FA;
    --glass: rgba(255, 255, 255, 0.72);
    --glass-strong: rgba(255, 255, 255, 0.9);
    --glass-bdr: rgba(15, 23, 42, 0.12);
    --glass-bdr-hi: rgba(37, 99, 235, 0.5);
    --ink: #0F172A;
    --muted: #334155;
    --dim: #64748B;
    --blue: #2563EB;
    --nav-bg: rgba(255, 255, 255, 0.74);
    --hero-bg: rgba(255, 255, 255, 0.68);
    --sel-bg: rgba(255, 255, 255, 0.88);
    --modal-bg: rgba(255, 255, 255, 0.92);
    --code-bg: #0F172A;
    --code-ink: #93C5FD;
    --glow: rgba(37, 99, 235, 0.14);
    --aurora:
      radial-gradient(820px 520px at 12% 14%, rgba(147, 197, 253, 0.52), transparent 65%),
      radial-gradient(760px 540px at 88% 18%, rgba(196, 181, 253, 0.48), transparent 62%),
      radial-gradient(720px 520px at 78% 82%, rgba(110, 231, 183, 0.36), transparent 65%),
      radial-gradient(680px 480px at 18% 86%, rgba(186, 230, 253, 0.44), transparent 65%),
      #EEF2FA;
    --dot: rgba(15, 23, 42, 0.08);
  }}
  * {{ box-sizing: border-box; }}
  html {{ scroll-behavior: smooth; }}
  html.home-snap {{ scroll-snap-type: y mandatory; }}
  html.home-snap .band {{ scroll-snap-align: start; scroll-snap-stop: always; }}
  @media (max-width: 960px) {{ html.home-snap {{ scroll-snap-type: y proximity; }} }}
  body {{
    margin: 0; color: var(--ink); background: var(--bg); min-height: 100vh;
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "SF Pro Display", "Helvetica Neue", sans-serif;
    overflow-x: hidden; transition: background .25s ease, color .25s ease;
  }}

  /* Fixed Ambient Aurora Background for True Whole-Site Frosted Glass */
  .aurora {{
    position: fixed; inset: 0; z-index: -2; pointer-events: none;
    background: var(--aurora); transition: background .3s ease;
  }}
  .aurora::after {{
    content: ""; position: absolute; inset: 0;
    background-image: radial-gradient(var(--dot) 1px, transparent 1px);
    background-size: 28px 28px;
  }}

  /* Reusable Frosted Glass Surface */
  .glass {{
    background: var(--glass);
    backdrop-filter: blur(22px) saturate(165%);
    -webkit-backdrop-filter: blur(22px) saturate(165%);
    border: 1px solid var(--glass-bdr);
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.38), inset 0 1px 0 rgba(255,255,255,0.16);
  }}

  .ico {{ width: 15px; height: 15px; flex-shrink: 0; vertical-align: -2.5px; display: inline-block; }}
  .theme-btn .ico {{ width: 16px; height: 16px; vertical-align: 0; }}
  .lang-wrap {{
    display: inline-flex; align-items: center; gap: 4px; padding: 0 8px 0 10px;
    border-radius: 999px; background: var(--sel-bg); border: 1px solid var(--glass-bdr);
    color: var(--ink);
  }}
  .lang-wrap select.glass-sel {{
    border: 0; background: transparent; padding: 6px 2px; font-size: 12px; color: var(--ink); outline: none; cursor: pointer;
  }}

  /* Sticky Frosted Navbar */
  header.nav {{
    position: fixed; top: 14px; left: 50%; transform: translateX(-50%); z-index: 40;
    width: min(1240px, calc(100% - 28px)); border-radius: 999px;
    padding: 9px 18px; display: flex; align-items: center; justify-content: space-between; gap: 14px;
    background: var(--nav-bg);
    backdrop-filter: blur(24px) saturate(180%); -webkit-backdrop-filter: blur(24px) saturate(180%);
    border: 1px solid var(--glass-bdr);
    box-shadow: 0 14px 36px rgba(0,0,0,0.22);
    transition: background .25s ease, border-color .25s ease;
  }}
  .brand {{ display: flex; align-items: center; gap: 10px; color: var(--ink); font-weight: 800; font-size: 14.5px; text-decoration: none; white-space: nowrap; }}
  .brand-logo-img {{
    width: 30px; height: 30px; border-radius: 8px; display: block; flex-shrink: 0;
    box-shadow: 0 4px 12px rgba(37,99,235,0.22);
  }}
  .brand-logo {{
    width: 28px; height: 28px; border-radius: 9px; color: #fff;
    background: linear-gradient(135deg, #3B82F6, #8B5CF6 55%, #10B981);
    display: grid; place-items: center; font-weight: 900; font-size: 13px;
  }}
  .nav-pages {{ display: flex; gap: 6px; align-items: center; }}
  .nav-link {{
    border: 0; background: transparent; color: var(--muted); font-weight: 700; font-size: 13px;
    padding: 7px 14px; border-radius: 999px; cursor: pointer; text-decoration: none; transition: .16s;
  }}
  .nav-link:hover {{ color: var(--ink); background: var(--glass-strong); }}
  .nav-link.active {{ color: var(--ink); background: var(--glass-strong); border: 1px solid var(--glass-bdr); }}
  .theme-btn {{
    width: 34px; height: 34px; border-radius: 999px; border: 1px solid var(--glass-bdr);
    background: var(--glass-strong); color: var(--ink); cursor: pointer; font-size: 15px;
    display: grid; place-items: center; transition: transform .18s ease, background .2s ease;
  }}
  .theme-btn:hover {{ transform: rotate(18deg) scale(1.08); }}
  .btn-nav {{
    display: inline-flex; align-items: center; gap: 6px;
    border: 1px solid rgba(147,197,253,0.4);
    background: linear-gradient(135deg, rgba(59,130,246,0.85), rgba(99,102,241,0.85));
    color: #fff; padding: 8px 15px; border-radius: 999px; font-size: 12.5px; font-weight: 700; cursor: pointer; white-space: nowrap;
  }}
  @media (max-width: 780px) {{ .nav-pages {{ gap: 2px; }} .nav-link {{ padding: 6px 10px; font-size: 12px; }} .btn-nav {{ display: none; }} }}

  /* Multi-Page Views */
  .page {{ display: none; }}
  .page.active {{ display: block; }}

  /* Page 1: Full-Screen Scroll-Storytelling Bands */
  .band {{
    position: relative; min-height: 100vh; width: 100%;
    padding: 112px 28px 64px; display: flex; align-items: center; justify-content: center;
    overflow: hidden;
  }}
  .band-inner {{ position: relative; z-index: 3; width: min(1240px, 100%); margin: 0 auto; }}
  .band + .band {{ border-top: 0; }}

  /* Cohesive per-scene 16:9 frosted-glass backdrops */
  .scene-bg {{ opacity: 0.92; }}
  :root:not([data-theme="light"]) .scene-bg {{ filter: invert(0.92) hue-rotate(180deg) brightness(0.68) contrast(1.08); }}
  .scene-veil {{
    background: linear-gradient(180deg, var(--bg) 0%, rgba(238,242,250,0.22) 22%, rgba(238,242,250,0.18) 50%, rgba(238,242,250,0.22) 78%, var(--bg) 100%);
  }}
  :root:not([data-theme="light"]) .scene-veil {{
    background: linear-gradient(180deg, var(--bg) 0%, rgba(5,9,20,0.34) 22%, rgba(5,9,20,0.28) 50%, rgba(5,9,20,0.34) 78%, var(--bg) 100%);
  }}

  /* Right-side Home Screen Progress Rail */
  .screen-rail {{
    position: fixed; right: 20px; top: 50%; transform: translateY(-50%); z-index: 35;
    display: flex; flex-direction: column; gap: 10px; padding: 10px 8px;
    border-radius: 999px; background: var(--nav-bg);
    backdrop-filter: blur(18px); border: 1px solid var(--glass-bdr);
    box-shadow: 0 12px 30px rgba(0,0,0,0.18);
  }}
  .rail-dot {{
    display: flex; align-items: center; gap: 6px; padding: 4px 6px; border-radius: 999px;
    text-decoration: none; color: var(--dim); font-size: 10.5px; font-weight: 700; transition: .18s;
  }}
  .rail-dot i {{
    width: 7px; height: 7px; border-radius: 999px; background: var(--dim); display: block; transition: .18s;
  }}
  .rail-dot.active {{ color: var(--blue); background: var(--glass-strong); }}
  .rail-dot.active i {{ background: var(--blue); box-shadow: 0 0 10px var(--blue); transform: scale(1.25); }}
  @media (max-width: 1100px) {{ .screen-rail {{ display: none; }} }}

  /* Giant Hero Nano 3D Frosted Glass Wallpaper */
  .hero-bg {{
    position: absolute; inset: 0; width: 100%; height: 100%;
    object-fit: cover; object-position: center; z-index: 0; pointer-events: none;
    transition: filter .3s ease;
  }}
  :root:not([data-theme="light"]) .hero-bg {{
    filter: invert(0.92) hue-rotate(180deg) brightness(0.68) contrast(1.08);
  }}
  .hero-veil {{
    position: absolute; inset: 0; z-index: 1; pointer-events: none;
    background:
      linear-gradient(180deg, transparent 0%, transparent 74%, var(--bg) 100%),
      radial-gradient(ellipse 64% 64% at 50% 48%, rgba(255,255,255,0.28), rgba(238,242,250,0.06) 72%, rgba(238,242,250,0.72) 100%);
  }}
  :root:not([data-theme="light"]) .hero-veil {{
    background:
      linear-gradient(180deg, transparent 0%, transparent 74%, var(--bg) 100%),
      radial-gradient(ellipse 64% 64% at 50% 48%, rgba(5,9,20,0.36), rgba(5,9,20,0.16) 72%, rgba(5,9,20,0.82) 100%);
  }}
  .float-layer {{ position: absolute; inset: 0; z-index: 1; pointer-events: none; overflow: hidden; }}
  .float-card {{
    position: absolute; border-radius: 14px; padding: 8px;
    background: rgba(255,255,255,0.11); backdrop-filter: blur(12px);
    border: 1px solid rgba(255,255,255,0.22);
    box-shadow: 0 24px 60px rgba(0,0,0,0.42);
    opacity: 0.42; animation: drift 9s ease-in-out infinite;
  }}
  .float-card img {{ display: block; width: 100%; border-radius: 8px; background: #fff; }}
  @keyframes drift {{
    0%, 100% {{ transform: translateY(0px) rotate(var(--rot, 0deg)); }}
    50% {{ transform: translateY(-16px) rotate(var(--rot, 0deg)); }}
  }}

  .hero-glass {{
    max-width: 880px; margin: 0 auto; padding: 52px 44px; border-radius: 28px; text-align: center;
    background: var(--hero-bg);
    backdrop-filter: blur(28px) saturate(180%); -webkit-backdrop-filter: blur(28px) saturate(180%);
    border: 1px solid var(--glass-bdr);
    box-shadow: 0 32px 90px rgba(0,0,0,0.26), inset 0 1px 0 rgba(255,255,255,0.25);
  }}
  .badge-live {{
    display: inline-flex; align-items: center; gap: 8px; padding: 6px 14px; border-radius: 999px;
    background: var(--glass-strong); border: 1px solid var(--glass-bdr);
    font-size: 12px; font-weight: 700; color: var(--blue); margin-bottom: 20px;
  }}
  .dot-live {{ width: 8px; height: 8px; border-radius: 999px; background: #10B981; box-shadow: 0 0 12px #10B981; }}
  .hero-glass h1 {{
    margin: 0 0 16px; font-size: clamp(36px, 5.2vw, 60px); line-height: 1.08; letter-spacing: -0.03em; font-weight: 850;
  }}
  .grad {{ background: linear-gradient(95deg, #2563EB 0%, #7C3AED 48%, #059669 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }}
  :root:not([data-theme="light"]) .grad {{ background: linear-gradient(95deg, #93C5FD 0%, #C4B5FD 48%, #5EEAD4 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }}
  .hero-glass p.lead {{ margin: 0 auto 28px; font-size: 17px; line-height: 1.65; color: var(--muted); max-width: 680px; }}
  .cta-row {{ display: flex; flex-wrap: wrap; gap: 12px; justify-content: center; }}
  .btn {{
    display: inline-flex; align-items: center; gap: 8px; padding: 13px 22px; border-radius: 12px;
    font-size: 14px; font-weight: 700; cursor: pointer; text-decoration: none; transition: .16s;
    border: 1px solid var(--glass-bdr); color: var(--ink); background: var(--glass-strong);
    backdrop-filter: blur(12px);
  }}
  .btn:hover {{ transform: translateY(-2px); border-color: var(--glass-bdr-hi); }}
  .btn-primary {{ background: linear-gradient(135deg, #2563EB, #6366F1); color: #fff; border-color: rgba(147,197,253,0.45); box-shadow: 0 12px 30px rgba(59,130,246,0.36); }}
  .btn-primary:hover {{ background: linear-gradient(135deg, #1D4ED8, #4F46E5); }}
  .stat-row {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-top: 32px; }}
  @media (max-width: 680px) {{ .stat-row {{ grid-template-columns: repeat(2, 1fr); }} .hero-glass {{ padding: 34px 22px; }} }}
  .stat-chip {{
    border-radius: 14px; padding: 12px 10px;
    background: var(--glass-strong); border: 1px solid var(--glass-bdr);
  }}
  .stat-chip b {{ display: block; font-size: 20px; }}
  .stat-chip span {{ font-size: 11.5px; color: var(--dim); }}

  /* Story Showcase Bands (Screens 2, 3, 4) */
  .story-grid {{ display: grid; grid-template-columns: 1fr 1.25fr; gap: 36px; align-items: center; }}
  .story-grid.rev {{ grid-template-columns: 1.25fr 1fr; }}
  @media (max-width: 960px) {{ .story-grid, .story-grid.rev {{ grid-template-columns: 1fr; }} }}
  .story-copy {{ padding: 36px; border-radius: 24px; }}
  .story-eyebrow {{ font-size: 11.5px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: var(--blue); margin-bottom: 10px; display: block; }}
  .story-copy h2 {{ margin: 0 0 14px; font-size: clamp(26px, 3.2vw, 38px); line-height: 1.18; letter-spacing: -0.02em; }}
  .story-copy p {{ margin: 0 0 18px; color: var(--muted); font-size: 15px; line-height: 1.65; }}
  .story-bullets {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 24px; }}
  .pill-g {{
    font-size: 12px; font-weight: 600; color: var(--ink);
    background: var(--glass-strong); border: 1px solid var(--glass-bdr);
    padding: 6px 12px; border-radius: 999px;
  }}
  .mosaic {{ display: flex; flex-direction: column; gap: 12px; }}
  .feat-stage {{
    border-radius: 18px; overflow: hidden; cursor: zoom-in; position: relative;
    background: #FFFFFF; border: 1px solid var(--glass-bdr); padding: 12px;
    height: 370px; display: flex; align-items: center; justify-content: center;
    box-shadow: 0 24px 56px rgba(0,0,0,0.28);
  }}
  .feat-stage img {{ max-width: 100%; max-height: 100%; object-fit: contain; transition: transform .25s ease; }}
  .feat-stage:hover img {{ transform: scale(1.02); }}
  .feat-strip {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 9px; }}
  .mosaic-card, .card {{
    position: relative; border-radius: 16px; overflow: hidden; cursor: pointer;
    background: var(--glass); backdrop-filter: blur(18px);
    border: 1px solid var(--glass-bdr);
    transition: transform .22s cubic-bezier(.2,.8,.2,1), border-color .22s ease, box-shadow .22s ease;
  }}
  .mosaic-card::before, .card::before {{
    content: ""; position: absolute; inset: 0; pointer-events: none; z-index: 2; opacity: 0;
    background: radial-gradient(320px circle at var(--mx, 50%) var(--my, 50%), var(--glow), transparent 65%);
    transition: opacity .22s ease;
  }}
  .mosaic-card:hover::before, .card:hover::before {{ opacity: 1; }}
  .mosaic-card:hover, .card:hover {{
    transform: translateY(-6px); border-color: var(--glass-bdr-hi);
    box-shadow: 0 22px 48px rgba(0, 0, 0, 0.28), 0 0 0 1px var(--glass-bdr-hi);
  }}
  .mosaic-thumb, .thumb {{ background: #FFFFFF; padding: 8px; display: flex; align-items: center; justify-content: center; overflow: hidden; position: relative; }}
  .mosaic-thumb {{ height: 78px; }}
  .thumb {{ height: 310px; padding: 10px; }}
  .mosaic-card.active {{ border-color: var(--glass-bdr-hi); box-shadow: 0 0 0 2px var(--glass-bdr-hi); }}
  .mosaic-thumb img, .thumb img {{ max-width: 100%; max-height: 100%; object-fit: contain; transition: transform .28s cubic-bezier(.2,.8,.2,1); }}
  .mosaic-card:hover .mosaic-thumb img, .card:hover .thumb img {{ transform: scale(1.035); }}
  .hover-pill {{
    position: absolute; bottom: 10px; right: 10px; z-index: 3;
    padding: 4px 10px; border-radius: 999px; font-size: 11px; font-weight: 700; color: #fff;
    background: linear-gradient(135deg, #2563EB, #6366F1);
    opacity: 0; transform: translateY(6px); transition: all .2s ease;
    box-shadow: 0 6px 18px rgba(37,99,235,0.45);
  }}
  .card:hover .hover-pill, .mosaic-card:hover .hover-pill {{ opacity: 1; transform: translateY(0); }}
  .mosaic-cap {{ padding: 10px 13px; font-size: 12px; font-weight: 700; color: var(--ink); display: flex; justify-content: space-between; align-items: center; gap: 6px; }}
  .mosaic-cap span {{ color: var(--blue); font-size: 11px; white-space: nowrap; }}
  .meta {{ padding: 13px 16px; }}
  .row {{ display: flex; justify-content: space-between; align-items: center; gap: 6px; margin-bottom: 7px; font-size: 11px; font-weight: 700; color: var(--dim); }}
  .badge-s {{ background: rgba(16,185,129,0.2); color: #059669; border: 1px solid rgba(16,185,129,0.35); padding: 2px 8px; border-radius: 999px; }}
  :root:not([data-theme="light"]) .badge-s {{ color: #6EE7B7; }}
  .badge-a {{ background: rgba(59,130,246,0.2); color: #2563EB; border: 1px solid rgba(59,130,246,0.35); padding: 2px 8px; border-radius: 999px; }}
  :root:not([data-theme="light"]) .badge-a {{ color: #93C5FD; }}
  .meta h3 {{ margin: 0 0 6px; font-size: 14.5px; line-height: 1.35; color: var(--ink); }}
  .meta p {{ margin: 0; font-size: 11.5px; color: var(--dim); }}

  /* Page 2: Studio Workbench */
  .studio-shell {{ max-width: 1280px; margin: 0 auto; padding: 104px 28px 72px; }}
  .studio-head {{ text-align: center; margin-bottom: 24px; }}
  .studio-head h2 {{ margin: 0 0 8px; font-size: 32px; letter-spacing: -0.02em; }}
  .studio-head p {{ margin: 0; color: var(--muted); font-size: 14.5px; }}
  .seg-tabs {{
    max-width: 780px; margin: 0 auto 26px; padding: 6px; border-radius: 999px;
    display: flex; gap: 6px;
  }}
  .tab-btn {{
    flex: 1; border: 0; background: transparent; color: var(--muted); font-weight: 700; font-size: 13.5px;
    padding: 10px 16px; border-radius: 999px; cursor: pointer; transition: .15s; white-space: nowrap;
  }}
  .tab-btn.active {{ background: linear-gradient(135deg, #2563EB, #6366F1); color: #fff; box-shadow: 0 6px 18px rgba(37,99,235,0.32); }}
  .panel {{ display: none; }}
  .panel.active {{ display: block; }}
  .bar {{ display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 18px; align-items: center; }}
  .glass-input {{
    flex: 1; min-width: 240px; padding: 12px 16px; border-radius: 12px; font-size: 14px; color: var(--ink);
    background: var(--glass); backdrop-filter: blur(16px);
    border: 1px solid var(--glass-bdr); outline: none;
  }}
  .glass-input::placeholder {{ color: var(--dim); }}
  select.glass-sel {{
    padding: 11px 13px; border-radius: 12px; font-size: 13px; color: var(--ink);
    background: var(--sel-bg); border: 1px solid var(--glass-bdr); outline: none;
  }}
  .chips {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 22px; }}
  .chip {{
    border: 1px solid var(--glass-bdr); background: var(--glass); color: var(--ink);
    padding: 8px 15px; border-radius: 999px; font-size: 13px; font-weight: 600; cursor: pointer;
    backdrop-filter: blur(14px); transition: .15s;
  }}
  .chip.active {{ background: linear-gradient(135deg, #2563EB, #6366F1); border-color: rgba(147,197,253,0.5); color: #fff; }}
  .role-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 12px; margin-bottom: 24px; }}
  .role-card {{
    border-radius: 16px; padding: 16px; cursor: pointer; transition: .16s;
    background: var(--glass); backdrop-filter: blur(18px);
    border: 1px solid var(--glass-bdr); border-left: 4px solid var(--blue);
  }}
  .role-card.active {{ background: var(--glass-strong); border-color: var(--glass-bdr-hi); }}
  .role-card h4 {{ margin: 0 0 5px; font-size: 14.5px; color: var(--ink); }}
  .role-card p {{ margin: 0; font-size: 12px; color: var(--muted); line-height: 1.45; }}

  .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(520px, 1fr)); gap: 22px; }}
  @media (max-width: 600px) {{ .grid {{ grid-template-columns: 1fr; }} .thumb {{ height: 220px; }} }}

  /* Page 3: Pipeline & Zero-MCP Skill */
  .pipe-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 18px; margin-bottom: 24px; }}
  .pipe-card {{ padding: 24px; border-radius: 20px; }}
  .pipe-card h3 {{ margin: 0 0 8px; font-size: 17px; }}
  .pipe-card p {{ margin: 0; color: var(--muted); font-size: 13.5px; line-height: 1.6; }}
  pre.cmd {{
    padding: 18px 20px; border-radius: 16px; overflow-x: auto; font-size: 12.5px; line-height: 1.65;
    background: var(--code-bg); border: 1px solid var(--glass-bdr); color: var(--code-ink);
    backdrop-filter: blur(18px);
  }}

  /* Page 4: Dedicated Detail Page (#/diagram/<id>) with Breadcrumbs + Zoom/Pan + Live Theme */
  .detail-shell {{ max-width: 1460px; margin: 0 auto; padding: 92px 24px 64px; }}
  .crumbs {{
    display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px;
    padding: 11px 18px; border-radius: 14px; margin-bottom: 16px; font-size: 13px; color: var(--muted);
  }}
  .crumb-path {{ display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }}
  .crumb-path a {{ color: var(--blue); text-decoration: none; font-weight: 600; }}
  .crumb-path a:hover {{ text-decoration: underline; }}
  .detail-tools {{
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
    padding: 10px 14px; border-radius: 14px; margin-bottom: 14px;
  }}
  .modal-tools {{ display: flex; gap: 6px; flex-wrap: wrap; align-items: center; }}
  .z-read {{ min-width: 58px; text-align: center; font-family: ui-monospace, Menlo, monospace; font-size: 12px; font-weight: 700; color: var(--ink); }}
  .detail-body {{ display: flex; gap: 16px; align-items: flex-start; }}
  .detail-canvas {{
    flex: none; width: 100%; height: 74vh; min-height: 460px; box-sizing: border-box; border-radius: 16px;
    background: #FFFFFF; border: 1px solid var(--glass-bdr); overflow: auto;
    display: flex; align-items: flex-start; justify-content: center;
    padding: 18px; cursor: grab; user-select: none;
    box-shadow: 0 20px 50px rgba(0,0,0,0.22);
  }}
  .detail-canvas.dragging {{ cursor: grabbing; }}
  .detail-canvas img {{ display: block; flex-shrink: 0; max-width: none; height: auto; }}
  .agent-panel {{
    width: 380px; flex-shrink: 0; padding: 18px; border-radius: 16px;
    position: sticky; top: 86px;
    display: flex; flex-direction: column; gap: 12px;
  }}
  .agent-panel.collapsed {{ display: none; }}
  .related-sec {{ margin-top: 40px; }}
  .related-sec h3 {{ margin: 0 0 14px; font-size: 18px; color: var(--ink); }}
  @media (max-width: 1020px) {{ .detail-body {{ flex-direction: column; }} .agent-panel {{ width: 100%; position: static; }} .detail-canvas {{ width: 100%; height: 60vh; }} }}
  .agent-panel h4 {{ margin: 0; font-size: 14.5px; color: var(--blue); }}
  .prompt-box {{
    width: 100%; min-height: 170px; padding: 12px; border-radius: 10px; font-family: ui-monospace, Menlo, monospace;
    font-size: 11.8px; line-height: 1.55; color: var(--code-ink); resize: vertical;
    background: var(--code-bg); border: 1px solid var(--glass-bdr);
  }}

  footer {{ padding: 28px; text-align: center; font-size: 12.5px; color: var(--dim); }}
  .toast {{
    position: fixed; bottom: 24px; right: 24px; z-index: 80; display: none;
    padding: 11px 18px; border-radius: 12px; font-size: 13px; font-weight: 700; color: #fff;
    background: rgba(16, 185, 129, 0.9); backdrop-filter: blur(12px);
    box-shadow: 0 12px 30px rgba(0,0,0,0.35);
  }}
</style>
</head>
<body>
<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">
  <symbol id="i-globe" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/></symbol>
  <symbol id="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32 1.41 1.41M2 12h2m16 0h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></symbol>
  <symbol id="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></symbol>
  <symbol id="i-copy" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><rect width="14" height="14" x="8" y="8" rx="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/></symbol>
  <symbol id="i-sparkles" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M9.937 15.5A2 2 0 0 0 8.5 14.063l-6.135-1.582a.5.5 0 0 1 0-.962L8.5 9.936A2 2 0 0 0 9.937 8.5l1.582-6.135a.5.5 0 0 1 .963 0L14.063 8.5A2 2 0 0 0 15.5 9.937l6.135 1.581a.5.5 0 0 1 0 .964L15.5 14.063a2 2 0 0 0-1.437 1.437l-1.582 6.135a.5.5 0 0 1-.963 0z"/></symbol>
  <symbol id="i-target" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></symbol>
  <symbol id="i-user" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></symbol>
  <symbol id="i-layers" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/></symbol>
  <symbol id="i-plug" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22v-5"/><path d="M9 8V2"/><path d="M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8Z"/></symbol>
  <symbol id="i-refresh" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16"/><path d="M8 16H3v5"/></symbol>
  <symbol id="i-download" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/></symbol>
  <symbol id="i-zoom" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/><line x1="11" x2="11" y1="8" y2="14"/><line x1="8" x2="14" y1="11" y2="11"/></symbol>
  <symbol id="i-building" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><rect width="16" height="20" x="4" y="2" rx="2"/><path d="M9 22v-4h6v4"/><path d="M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/></symbol>
  <symbol id="i-check" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></symbol>
</svg>
<div class="aurora"></div>

<header class="nav">
  <a class="brand" href="#/"><img class="brand-logo-img" src="assets/logo-atlas.svg" alt="DiagramAtlas"/> DiagramAtlas</a>
  <div class="nav-pages">
    <a class="nav-link active" id="nav-home" href="#/" data-i18n="nav_home">首页概览</a>
    <a class="nav-link" id="nav-studio" href="#/studio" data-i18n="nav_studio">图谱工作台 (146)</a>
    <a class="nav-link" id="nav-pipeline" href="#/pipeline" data-i18n="nav_pipeline">自动化 &amp; Skill</a>
  </div>
  <div style="display:flex;gap:8px;align-items:center">
    <span class="lang-wrap"><svg class="ico" aria-hidden="true"><use href="#i-globe"/></svg><select id="lang-sel" class="glass-sel" aria-label="Language" onchange="setLang(this.value)">
      <option value="auto">Auto</option>
      <option value="zh">中文</option>
      <option value="en">EN</option>
      <option value="ja">日本語</option>
      <option value="ko">한국어</option>
      <option value="es">ES</option>
    </select></span>
    <a class="theme-btn" href="https://github.com/liyuk/diagram-atlas" target="_blank" rel="noopener" title="GitHub" aria-label="GitHub" style="text-decoration:none;display:inline-flex;align-items:center;justify-content:center"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.58.11.79-.25.79-.56 0-.28-.01-1.02-.02-2-3.2.7-3.88-1.54-3.88-1.54-.52-1.33-1.28-1.69-1.28-1.69-1.05-.72.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.71 1.26 3.37.96.1-.75.4-1.26.73-1.55-2.56-.29-5.25-1.28-5.25-5.7 0-1.26.45-2.29 1.19-3.1-.12-.29-.52-1.47.11-3.06 0 0 .97-.31 3.18 1.18a11.08 11.08 0 0 1 5.8 0c2.21-1.49 3.18-1.18 3.18-1.18.63 1.59.23 2.77.11 3.06.74.81 1.19 1.84 1.19 3.1 0 4.43-2.7 5.41-5.27 5.69.41.36.78 1.06.78 2.14 0 1.55-.01 2.8-.01 3.18 0 .31.21.68.8.56A11.51 11.51 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5z"/></svg></a>
    <button class="theme-btn" id="theme-toggle" title="切换深色/浅色主题" onclick="toggleTheme()"><svg class="ico" aria-hidden="true"><use href="#i-moon"/></svg></button>
    <button class="btn-nav" onclick="copyText(t('nav_guide_prompt'))"><svg class="ico" aria-hidden="true"><use href="#i-copy"/></svg><span data-i18n="nav_copy_guide">复制 Agent 引导</span></button>
  </div>
</header>

<!-- PAGE 1: FULL-SCREEN SCROLL STORYTELLING -->
<main class="page active" id="page-home">
  <nav class="screen-rail" aria-label="Screens">
    <a class="rail-dot active" href="#scene-hero" data-sec="scene-hero"><i></i><span>01</span></a>
    <a class="rail-dot" href="#scene-compare" data-sec="scene-compare"><i></i><span>02</span></a>
    <a class="rail-dot" href="#scene-biz" data-sec="scene-biz"><i></i><span>03</span></a>
    <a class="rail-dot" href="#scene-arch" data-sec="scene-arch"><i></i><span>04</span></a>
    <a class="rail-dot" href="#scene-paper" data-sec="scene-paper"><i></i><span>05</span></a>
  </nav>
  <!-- Screen 1: Giant Hero -->
  <section class="band hero-band" id="scene-hero">
    <img class="hero-bg" src="assets/hero-wallpaper.jpg" alt=""/>
    <div class="hero-veil"></div>
    <div class="band-inner">
      <div class="hero-glass">
        <div class="badge-live"><span class="dot-live"></span> <span data-i18n="hero_badge">146 S+A 纯矢量图谱 · 5 Domain × 4 Structure × 7 Style · Zero MCP</span></div>
        <h1 data-i18n-html="hero_h1">从一张图到<span class="grad">永不过期的<br/>全场景决策图谱</span></h1>
        <p class="lead" data-i18n="hero_lead">点击任意参考图直接「塞给 Agent」—— 自动读取 Skill 规范与对应骨架，把你的业务规划、系统代码或论文草稿转化为 100% 原生可编辑 SVG。</p>
        <form onsubmit="heroSearch();return false" style="display:flex;gap:8px;max-width:600px;margin:0 auto 14px">
          <input class="glass-input" id="hero-q" type="search" data-i18n-ph="hero_search_ph" placeholder="搜图谱：战略屋、Multi-Agent、攻击树、论文、漏斗..." style="min-width:0"/>
          <button class="btn btn-primary" type="submit" style="padding:10px 18px;white-space:nowrap" data-i18n="hero_search_btn">搜索</button>
        </form>
        <div class="chips" style="justify-content:center;margin:0 auto 22px;gap:7px">
          <a class="chip" href="#/studio?tab=need&sc=arch" style="text-decoration:none;font-size:12px;padding:6px 12px" data-i18n="sc_arch">系统架构评审</a>
          <a class="chip" href="#/studio?tab=need&sc=exec" style="text-decoration:none;font-size:12px;padding:6px 12px" data-i18n="sc_exec">高管季度汇报</a>
          <a class="chip" href="#/studio?tab=need&sc=paper" style="text-decoration:none;font-size:12px;padding:6px 12px" data-i18n="sc_paper">全学科论文配图 (24)</a>
          <a class="chip" href="#/studio?tab=need&sc=bigtech" style="text-decoration:none;font-size:12px;padding:6px 12px" data-i18n="sc_bigtech">大厂视觉范式 (5)</a>
          <a class="chip" href="#/studio?tab=need&sc=postmortem" style="text-decoration:none;font-size:12px;padding:6px 12px" data-i18n="sc_postmortem">P0 故障复盘</a>
        </div>
        <div class="cta-row">
          <a class="btn btn-primary" href="#/studio" data-i18n="hero_cta1">浏览 146 张图谱 →</a>
          <button class="btn" type="button" onclick="toggleHeroInstall()" data-i18n="hero_cta_cmd">1 行命令接入 Agent</button>
        </div>
        <div id="hero-install" style="display:none;max-width:760px;margin:16px auto 0;text-align:left">
          <p style="font-size:12px;color:var(--muted);margin:0 0 8px;text-align:center" data-i18n="hero_inst_tip">Start with the first card. Click any card to copy.</p>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:10px">
            <div onclick="copyText('npx skills add Liyuk/diagram-atlas')" role="button" tabindex="0" style="cursor:pointer;background:rgba(15,23,42,.92);color:#e2e8f0;border:1px solid rgba(99,102,241,.45);border-radius:12px;padding:12px 14px">
              <div style="display:flex;justify-content:space-between;align-items:center;font-size:11px;color:#93c5fd;font-weight:700;margin-bottom:6px"><span>UNIVERSAL · SKILLS CLI</span><span>Click to copy</span></div>
              <code style="font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:12px;word-break:break-all">npx skills add Liyuk/diagram-atlas</code>
            </div>
            <div onclick="copyText('curl -fsSL https://raw.githubusercontent.com/Liyuk/diagram-atlas/main/install.sh | bash')" role="button" tabindex="0" style="cursor:pointer;background:rgba(15,23,42,.86);color:#e2e8f0;border:1px solid rgba(148,163,184,.28);border-radius:12px;padding:12px 14px">
              <div style="display:flex;justify-content:space-between;align-items:center;font-size:11px;color:#cbd5e1;font-weight:700;margin-bottom:6px"><span>FULL KIT + LIVE SYNC</span><span>Click to copy</span></div>
              <code style="font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11.2px;word-break:break-all">curl -fsSL https://raw.githubusercontent.com/Liyuk/diagram-atlas/main/install.sh | bash</code>
            </div>
          </div>
        </div>
        <div class="stat-row">
          <div class="stat-chip"><b data-i18n="stat1_v">146 张</b><span data-i18n="stat1_l">S+A 纯 SVG</span></div>
          <div class="stat-chip"><b data-i18n="stat2_v">24 张</b><span data-i18n="stat2_l">全学科论文配图</span></div>
          <div class="stat-chip"><b data-i18n="stat3_v">7 大风格</b><span data-i18n="stat3_l">含 Okabe-Ito</span></div>
          <div class="stat-chip"><b data-i18n="stat4_v">Zero MCP</b><span data-i18n="stat4_l">纯 Skill 驱动</span></div>
        </div>
      </div>
    </div>
  </section>

  <!-- Screen 2: Before / After Comparison -->
  <section class="band" id="scene-compare">
    <img class="hero-bg scene-bg" src="assets/hero-wallpaper.jpg" alt="" style="transform:scaleY(-1);opacity:0.55"/>
    <div class="hero-veil scene-veil"></div>
    <div class="band-inner" style="max-width:1240px;margin:0 auto">
      <div style="text-align:center;margin-bottom:26px">
        <span class="story-eyebrow" data-i18n="ba_eye">BEFORE / AFTER · SAME DOC, TWO PASSES</span>
        <h2 style="margin:8px 0 0;font-size:clamp(24px,3.2vw,38px);line-height:1.18;color:var(--ink)" data-i18n="ba_h2">同一份架构文档：裸问大模型 vs 用 DiagramAtlas</h2>
      </div>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:20px;align-items:stretch">
        <div class="glass" style="padding:18px;border-radius:16px;display:flex;flex-direction:column;gap:12px">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:8px">
            <span style="display:inline-flex;align-items:center;padding:4px 10px;border-radius:999px;font-size:11px;font-weight:700;background:#FEE2E2;color:#991B1B" data-i18n="ba_before_tag">BEFORE · 裸问大模型</span>
            <span style="font-size:11px;color:var(--muted);font-family:ui-monospace,Menlo,monospace">raw prompt</span>
          </div>
          <div style="background:#FFFFFF;border:1px solid #E2E8F0;border-radius:12px;padding:18px;flex:1;display:flex;align-items:center;justify-content:center;min-height:260px">
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 340" style="width:100%;height:auto;display:block">
              <rect x="0" y="0" width="640" height="340" rx="8" fill="#F9FAFB"/>
              <text x="320" y="34" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" font-weight="700" fill="#6B7280">Agent Architecture (Generic Boxes)</text>
              <rect x="28" y="128" width="96" height="48" rx="8" fill="#E5E7EB" stroke="#9CA3AF" stroke-width="1.5"/>
              <text x="76" y="157" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="#374151">User</text>
              <line x1="124" y1="152" x2="154" y2="152" stroke="#6B7280" stroke-width="1.5"/>
              <polygon points="154,152 146,147 146,157" fill="#6B7280"/>
              <rect x="156" y="128" width="96" height="48" rx="8" fill="#E5E7EB" stroke="#9CA3AF" stroke-width="1.5"/>
              <text x="204" y="157" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="#374151">API</text>
              <line x1="252" y1="152" x2="282" y2="152" stroke="#6B7280" stroke-width="1.5"/>
              <polygon points="282,152 274,147 274,157" fill="#6B7280"/>
              <rect x="284" y="128" width="104" height="48" rx="8" fill="#E5E7EB" stroke="#9CA3AF" stroke-width="1.5"/>
              <text x="336" y="157" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="#374151">LLM Agent</text>
              <line x1="388" y1="142" x2="430" y2="96" stroke="#6B7280" stroke-width="1.5"/>
              <polygon points="430,96 421,98 428,105" fill="#6B7280"/>
              <line x1="388" y1="162" x2="430" y2="210" stroke="#6B7280" stroke-width="1.5"/>
              <polygon points="430,210 428,201 421,208" fill="#6B7280"/>
              <rect x="434" y="68" width="160" height="48" rx="8" fill="#E5E7EB" stroke="#9CA3AF" stroke-width="1.5"/>
              <text x="514" y="97" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="#374151">Tools / MCP</text>
              <rect x="434" y="190" width="160" height="48" rx="8" fill="#E5E7EB" stroke="#9CA3AF" stroke-width="1.5"/>
              <text x="514" y="219" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="#374151">Memory / Vector DB</text>
              <rect x="190" y="264" width="260" height="40" rx="8" fill="#F3F4F6" stroke="#D1D5DB" stroke-dasharray="4 4"/>
              <text x="320" y="289" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="#9CA3AF">No hierarchy · No perspective · No budget</text>
            </svg>
          </div>
          <p style="margin:0;font-size:13px;color:var(--muted)" data-i18n="ba_before_p">平铺灰框、缺少结构层级与角色视角，评审时还得重新解释一遍重点。</p>
        </div>

        <div class="glass" style="padding:18px;border-radius:16px;display:flex;flex-direction:column;gap:12px;border:1.5px solid rgba(37,99,235,0.45)">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:8px">
            <span style="display:inline-flex;align-items:center;padding:4px 10px;border-radius:999px;font-size:11px;font-weight:700;background:#DBEAFE;color:#1E40AF" data-i18n="ba_after_tag">AFTER · /diagram-atlas</span>
            <a href="#/diagram/168" style="font-size:11.5px;font-weight:600;color:var(--blue);text-decoration:none">#168 →</a>
          </div>
          <a href="#/diagram/168" style="background:#FFFFFF;border:1px solid #CBD5E1;border-radius:12px;padding:10px;flex:1;display:flex;align-items:center;justify-content:center;min-height:260px;overflow:hidden">
            <img loading="lazy" src="svgs/168-ai-multi-agent-context-mcp.svg" alt="DiagramAtlas #168 Multi-Agent Context MCP" style="width:100%;height:auto;display:block;border-radius:6px"/>
          </a>
          <p style="margin:0;font-size:13px;color:var(--muted)" data-i18n="ba_after_p">按视角套用拓扑骨架 + 上下文预算 + 记忆分层，支持 6 套风格切换与无痛导入飞书/Lark 白板。</p>
        </div>
      </div>
    </div>
  </section>

  <!-- Screen 3: Business & Exec -->
  <section class="band" id="scene-biz">
    <img class="hero-bg scene-bg" src="assets/bg-biz.jpg" alt=""/>
    <div class="hero-veil scene-veil"></div>
    <div class="band-inner">
      <div class="story-grid">
        <div class="story-copy glass">
          <span class="story-eyebrow" data-i18n="s1_eye">SCENE 01 · 商业决策与高管汇报</span>
          <h2 data-i18n-html="s1_h2">一页说清战略取舍、<br/>收入归因与现金流跑道</h2>
          <p data-i18n="s1_p">不再用堆满字的大 PPT 拼凑汇报。直接选用战略屋、ARR 瀑布桥、P&amp;L 桑基流与 Cap Table 稀释图，塞给 Agent 填入你的最新季度数据。</p>
          <div class="story-bullets">
            <span class="pill-g" data-i18n="b1_1">#001 战略屋</span>
            <span class="pill-g" data-i18n="b1_2">#119 ARR 桥接</span>
            <span class="pill-g" data-i18n="b1_3">#174 P&amp;L 桑基流</span>
            <span class="pill-g" data-i18n="b1_4">#183 Cap Table</span>
          </div>
          <a class="btn btn-primary" href="#/studio?tab=need&sc=exec" data-i18n="s1_cta">打开商业汇报工作台 →</a>
        </div>
        <div class="mosaic" id="mosaic-biz"></div>
      </div>
    </div>
  </section>

  <!-- Screen 3: Architecture & AI -->
  <section class="band" id="scene-arch">
    <img class="hero-bg scene-bg" src="assets/bg-arch.jpg" alt=""/>
    <div class="hero-veil scene-veil"></div>
    <div class="band-inner">
      <div class="story-grid rev">
        <div class="mosaic" id="mosaic-arch"></div>
        <div class="story-copy glass">
          <span class="story-eyebrow" data-i18n="s2_eye">SCENE 02 · 软件架构、SRE 与 AI 系统</span>
          <h2 data-i18n-html="s2_h2">连线精准、母线正交，<br/>真源一变自动增量更新</h2>
          <p data-i18n="s2_p">涵盖智能汽车演进全景、Multi-Agent × MCP 总线、红队 OR/AND 攻击树与 OTel Span 瀑布。配合 3 阶段 Live Sync 流水线，杜绝架构图过期。</p>
          <div class="story-bullets">
            <span class="pill-g" data-i18n="b2_1">#002 演进全景</span>
            <span class="pill-g" data-i18n="b2_2">#168 Multi-Agent</span>
            <span class="pill-g" data-i18n="b2_3">#196 红队攻击树</span>
            <span class="pill-g" data-i18n="b2_4">#165 OTel 瀑布</span>
          </div>
          <a class="btn btn-primary" href="#/studio?tab=need&sc=arch" data-i18n="s2_cta">打开架构与 AI 工作台 →</a>
        </div>
      </div>
    </div>
  </section>

  <!-- Screen 4: Academic Paper Suite (24 boards) -->
  <section class="band" id="scene-paper">
    <img class="hero-bg scene-bg" src="assets/bg-paper.jpg" alt=""/>
    <div class="hero-veil scene-veil"></div>
    <div class="band-inner">
      <div class="story-grid">
        <div class="story-copy glass">
          <span class="story-eyebrow" data-i18n="s3_eye">SCENE 03 · 全学科顶会论文与学术配图</span>
          <h2 data-i18n-html="s3_h2">24 张 Okabe-Ito 纯白底，<br/>横跨 AI · 系统 · 综述 · 医学因果</h2>
          <p data-i18n="s3_p">无深色大顶栏、色盲友好且黑白打印依然可区分。从 NeurIPS Method 总览、雷达图、尾延迟 CDF 到 Survey 分类学树、PRISMA 筛选与森林图一应俱全。</p>
          <div class="story-bullets">
            <span class="pill-g" data-i18n="b3_1">#206 Method 总览</span>
            <span class="pill-g" data-i18n="b3_2">#218 雷达图</span>
            <span class="pill-g" data-i18n="b3_3">#225 综述分类树</span>
            <span class="pill-g" data-i18n="b3_4">#228 森林图</span>
          </div>
          <a class="btn btn-primary" href="#/studio?tab=need&sc=paper" data-i18n="s3_cta">打开学术论文工作台 →</a>
        </div>
        <div class="mosaic" id="mosaic-paper"></div>
      </div>
      <div class="glass" style="margin-top:34px;padding:18px 24px;border-radius:18px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:14px">
        <strong style="font-size:15px;color:var(--ink)" data-i18n="end_cta_title">准备好挑一张骨架直接开画了吗？</strong>
        <div style="display:flex;gap:10px;flex-wrap:wrap">
          <a class="btn btn-primary" href="#/studio" style="padding:10px 18px;font-size:13px" data-i18n="end_cta_studio">浏览全部 146 张图谱 →</a>
          <a class="btn" href="#/pipeline" style="padding:10px 18px;font-size:13px" data-i18n="end_cta_pipe">10 秒接入 Agent Skill →</a>
        </div>
      </div>
    </div>
  </section>
</main>

<!-- PAGE 2: MULTI-TAB WORKBENCH -->
<main class="page" id="page-studio">
  <div class="studio-shell">
    <div class="studio-head">
      <h2 data-i18n="studio_h2">图谱工作台 · 146 S+A 纯 SVG</h2>
      <p data-i18n="studio_p">按需求、按角色或多维正交轴筛选 — 点击任意卡片直接生成「塞给 Agent」的完整指令</p>
    </div>
    <div class="seg-tabs glass">
      <button class="tab-btn active" data-tab="need" onclick="setStudioTab('need')"><svg class="ico" aria-hidden="true"><use href="#i-target"/></svg> <span data-i18n="tab_need">按需求场景</span></button>
      <button class="tab-btn" data-tab="role" onclick="setStudioTab('role')"><svg class="ico" aria-hidden="true"><use href="#i-user"/></svg> <span data-i18n="tab_role">按角色视角</span></button>
      <button class="tab-btn" data-tab="explorer" onclick="setStudioTab('explorer')"><svg class="ico" aria-hidden="true"><use href="#i-layers"/></svg> <span data-i18n="tab_explorer">146 全库筛选</span></button>
    </div>

    <div class="panel active" id="tab-need">
      <div class="bar">
        <input class="glass-input" id="need-q" type="search" data-i18n-ph="need_ph" placeholder="搜索需求关键词：高管汇报、架构评审、故障复盘、论文、雷达、PRISMA..." oninput="renderNeed()"/>
      </div>
      <div class="chips" id="scenario-chips"></div>
      <div class="grid" id="need-grid"></div>
    </div>

    <div class="panel" id="tab-role">
      <div class="role-grid" id="role-cards"></div>
      <div class="grid" id="role-grid"></div>
    </div>

    <div class="panel" id="tab-explorer">
      <div class="bar">
        <input class="glass-input" id="exp-q" type="search" data-i18n-ph="exp_ph" placeholder="搜索标题 / 编号 / 标签..." oninput="debouncedExplorer()"/>
        <select class="glass-sel" id="exp-dom" onchange="renderExplorer()"><option value="ALL" data-i18n="flt_dom">全部 Domain (5)</option><option>Strategy &amp; Finance</option><option>Product, Market &amp; Sales</option><option>Software &amp; Cloud Arch</option><option>AI, LLM &amp; Data</option><option>Org, Mgmt &amp; Career</option></select>
        <select class="glass-sel" id="exp-str" onchange="renderExplorer()"><option value="ALL" data-i18n="flt_str">全部 Structure (4)</option><option>hierarchy-topology</option><option>flow-sequence</option><option>loop-feedback</option><option>matrix-compare</option></select>
        <select class="glass-sel" id="exp-sty" onchange="renderExplorer()"><option value="ALL" data-i18n="flt_sty">全部 Style (7)</option><option value="ds-executive">ds-executive (101)</option><option value="academic-paper">academic-paper (26)</option><option value="tool-native">tool-native · Engineering Tools (Eraser / D2 / Draw.io) (8)</option><option value="sketch-handdrawn">sketch-handdrawn · Sketch (5)</option><option value="editorial-journal">editorial-journal · Editorial (4)</option><option value="isometric-metaphor">isometric-metaphor (4)</option><option value="dark-cockpit">dark-cockpit (1)</option></select>
        <select class="glass-sel" id="exp-tier" onchange="renderExplorer()"><option value="ALL" data-i18n="flt_tier">全部 Tier</option><option value="S">S-Tier (99)</option><option value="A">A-Tier (47)</option></select>
      </div>
      <p style="font-size:13px;color:var(--muted);margin:0 0 16px"><span data-i18n="exp_cnt_pre">当前展示</span> <b id="exp-cnt">146</b> / <span data-i18n="exp_cnt_post">146 张纯 SVG 图谱</span></p>
      <div class="grid" id="exp-grid"></div>
    </div>
  </div>
</main>

<!-- PAGE 3: PIPELINE & ZERO-MCP SKILL -->
<main class="page" id="page-pipeline">
  <div class="studio-shell">
    <div class="studio-head">
      <h2 data-i18n="pipe_h2">自动化流水线 &amp; Agent Skill 使用指南</h2>
      <p data-i18n="pipe_p">零服务一键接入 Claude Code / Cursor / Antigravity / Codex，支持可选飞书 CLI 与外部 MCP 桥接</p>
    </div>

    <div class="pipe-card glass" id="install" style="margin-bottom:24px;border-left:4px solid var(--blue)">
      <span class="story-eyebrow" data-i18n="inst_eye">STEP 1 · INSTALL (CLICK ANY CARD TO COPY)</span>
      <h3 data-i18n="inst_h3">1. 一行安装 Skill 到你的编码 Agent</h3>
      <p style="font-size:13px;color:var(--muted);margin:6px 0 14px" data-i18n-html="inst_desc">首选第一张通用卡片（<code>npx skills add</code>）；需要本地全量 146 骨架与 Live Sync 流水线时选第二张。</p>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px">
        <div onclick="copyText('npx skills add Liyuk/diagram-atlas')" role="button" tabindex="0" style="cursor:pointer;background:rgba(15,23,42,.95);color:#f1f5f9;border:1.5px solid #3b82f6;border-radius:12px;padding:14px 16px">
          <div style="display:flex;justify-content:space-between;align-items:center;font-size:11px;color:#93c5fd;font-weight:700;margin-bottom:8px"><span>UNIVERSAL · RECOMMENDED</span><span>Copy</span></div>
          <code style="font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:12.5px;display:block;margin-bottom:8px">npx skills add Liyuk/diagram-atlas</code>
          <div style="font-size:11.5px;color:#94a3b8">Claude Code · Codex · Cursor · Antigravity</div>
        </div>
        <div onclick="copyText('curl -fsSL https://raw.githubusercontent.com/Liyuk/diagram-atlas/main/install.sh | bash')" role="button" tabindex="0" style="cursor:pointer;background:rgba(15,23,42,.9);color:#f1f5f9;border:1px solid rgba(148,163,184,.3);border-radius:12px;padding:14px 16px">
          <div style="display:flex;justify-content:space-between;align-items:center;font-size:11px;color:#6ee7b7;font-weight:700;margin-bottom:8px"><span>FULL KIT + LIVE SYNC</span><span>Copy</span></div>
          <code style="font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11.5px;display:block;word-break:break-all;margin-bottom:8px">curl -fsSL https://raw.githubusercontent.com/Liyuk/diagram-atlas/main/install.sh | bash</code>
          <div style="font-size:11.5px;color:#94a3b8">Clones 146 SVGs &amp; pipeline to ~/.diagram-atlas</div>
        </div>
        <div onclick="copyText('git clone https://github.com/Liyuk/diagram-atlas.git ~/.diagram-atlas')" role="button" tabindex="0" style="cursor:pointer;background:rgba(15,23,42,.9);color:#f1f5f9;border:1px solid rgba(148,163,184,.3);border-radius:12px;padding:14px 16px">
          <div style="display:flex;justify-content:space-between;align-items:center;font-size:11px;color:#cbd5e1;font-weight:700;margin-bottom:8px"><span>MANUAL CLONE</span><span>Copy</span></div>
          <code style="font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11.5px;display:block;word-break:break-all;margin-bottom:8px">git clone https://github.com/Liyuk/diagram-atlas.git ~/.diagram-atlas</code>
          <div style="font-size:11.5px;color:#94a3b8">Copy skills/diagram-atlas into your host</div>
        </div>
      </div>
    </div>

    <div class="pipe-card glass" style="margin-bottom:24px;border-left:4px solid #10b981">
      <span class="story-eyebrow">STEP 2 · THEN JUST ASK</span>
      <h3 data-i18n="invoke_h3">2. 在对话框直接说需求（任意仓库目录通用）</h3>
      <pre class="cmd" id="invoke-cmd" style="margin:12px 0;white-space:pre-wrap;line-height:1.65"><code>&gt; /diagram-atlas Read docs/arch.md and prep diagrams for our CTO review
  picks perspective: CTO / RFC · matches #046 C4 + #196 Attack Tree
  applies Design System: Apple Bento · redacts secrets · QA 0 warnings
  wrote arch.svg (Feishu Whiteboard native-editable) · hash synced

# Codex: $diagram-atlas Read docs/arch.md and draw a system architecture SVG
# Cursor / Antigravity: Use ~/.diagram-atlas/skills/diagram-atlas/SKILL.md</code></pre>
      <button class="btn" style="padding:8px 14px;font-size:12.5px" onclick="copyText('/diagram-atlas Read docs/arch.md and prep diagrams for our CTO review')"><svg class="ico" aria-hidden="true"><use href="#i-copy"/></svg><span data-i18n="rc_copy">复制指令</span></button>
    </div>

    <div class="pipe-card glass" style="margin-bottom:24px;border-left:4px solid #f59e0b">
      <span class="story-eyebrow">STEP 3 · AUTO-UPDATE (LIVE SYNC)</span>
      <h3 data-i18n="sync3_h3">3. 接入自动更新（3 种方式，零外部 Python 依赖）</h3>
      <p style="font-size:13px;color:var(--muted);margin:6px 0 0" data-i18n-html="sync3_desc">默认使用 <code>~/.diagram-atlas</code>；内置 <code>source_hash</code> 幂等跳过（真源未变不重绘）。推飞书白板需提前安装并登录 <code>lark-cli</code>，从飞书白板链接/块信息获取 <code>&lt;TOKEN&gt;</code>。</p>
      <pre class="cmd" style="margin:12px 0;white-space:pre-wrap"><code># A. Single run (Markdown / CSV / JSON -&gt; Redacted IR -&gt; QA-gated SVG)
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode once --theme apple --sink svg-file --out /tmp/diagrams

# B. Local watch (auto re-render whenever docs/arch.md is saved)
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode watch --sink svg-file --out /tmp/diagrams

# C. Scheduled cron (paste printed line into `crontab -e`) or enable .github/workflows/diagram-live-sync.yml
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode schedule --emit-cron

# D. Optional: Push to Feishu Whiteboard (requires lark-cli logged in)
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode once --sink feishu-whiteboard --token &lt;WHITEBOARD_TOKEN&gt;</code></pre>
    </div>

    <div class="pipe-grid" style="grid-template-columns:repeat(auto-fit,minmax(320px,1fr))">
      <div class="pipe-card glass">
        <span class="story-eyebrow" data-i18n="mcp1_eye">ARCHITECTURE · DEFAULT</span>
        <h3 style="display:flex;align-items:center;gap:7px"><svg class="ico" aria-hidden="true"><use href="#i-sparkles"/></svg><span data-i18n="mcp1_h3">为什么是 Zero-MCP（默认推荐）</span></h3>
        <p data-i18n-html="mcp1_p">无需常驻 MCP Server、端口或 OAuth 配置。把 <code>~/.diagram-atlas/skills/diagram-atlas/SKILL.md</code> 放进 Agent 的 skills 目录后，Agent 直接读取规范 + 146 个 SVG 骨架并调用本地 Python 脚本完成生成与校验。</p>
      </div>
      <div class="pipe-card glass">
        <span class="story-eyebrow" data-i18n="mcp2_eye">BRIDGE · OPTIONAL</span>
        <h3 style="display:flex;align-items:center;gap:7px"><svg class="ico" aria-hidden="true"><use href="#i-plug"/></svg><span data-i18n="mcp2_h3">如何对接飞书 CLI 或外部 MCP（可选）</span></h3>
        <p data-i18n-html="mcp2_p">流水线默认产出标准 <code>DiagramIR JSON</code> + 100% 飞书兼容 SVG。你可以通过 <code>--sink feishu-whiteboard</code>（<code>lark-cli</code>）、<code>--sink feishu-doc</code> 推送飞书，或用 <code>--sink cmd --sink-cmd "..."</code> 桥接任意外部 CLI / MCP 工具。</p>
      </div>
    </div>

    <div class="pipe-grid" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">
      <div class="pipe-card glass">
        <span class="story-eyebrow">STEP 01</span>
        <h3 data-i18n="wf1_h3">选骨架或丢文档</h3>
        <p data-i18n="wf1_p">在图谱工作台挑一张骨架（点击详情复制指令），或直接把 PRD、代码仓库、论文草稿交给 Agent。</p>
      </div>
      <div class="pipe-card glass">
        <span class="story-eyebrow">STEP 02</span>
        <h3 data-i18n="wf2_h3">读 Skill &amp; 脱敏抽取 IR</h3>
        <p data-i18n-html="wf2_p">Agent 自动读取 <code>SKILL.md</code>，抽取分层/节点/边/KPI 生成 <code>DiagramIR</code>，并自动脱敏邮箱、手机号与 AK/SK。</p>
      </div>
      <div class="pipe-card glass">
        <span class="story-eyebrow">STEP 03</span>
        <h3 data-i18n="wf3_h3">换肤渲染 &amp; QA 门禁</h3>
        <p data-i18n-html="wf3_p">按所选 Design System 渲染 100% 飞书兼容 SVG（零 opacity / 禁用标签），并运行 <code>scripts/svg_qa_check.py</code> 校验零告警。</p>
      </div>
      <div class="pipe-card glass">
        <span class="story-eyebrow">STEP 04</span>
        <h3 data-i18n="wf4_h3">多端写入 &amp; Live Sync</h3>
        <p data-i18n-html="wf4_p">导出本地 <code>.svg</code>，或基于 <code>source_hash</code> 幂等增量推送到飞书白板，配合 <code>watch</code> / GitHub Actions 永不过期。</p>
      </div>
    </div>

    <div class="pipe-grid" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
      <div class="pipe-card glass">
        <span class="story-eyebrow">RECIPE 01</span>
        <h3 data-i18n="rc1_h3">从 PRD / 文档生成架构图</h3>
        <p data-i18n="rc1_p" style="margin-bottom:14px">读取业务需求文档与 SKILL 规范，自动匹配 5×4×7 骨架并输出可编辑 SVG。</p>
        <button class="btn" style="padding:8px 14px;font-size:12.5px" onclick="copyText(t('rc1_prompt'))"><svg class="ico" aria-hidden="true"><use href="#i-copy"/></svg><span data-i18n="rc_copy">复制指令</span></button>
      </div>
      <div class="pipe-card glass">
        <span class="story-eyebrow">RECIPE 02</span>
        <h3 data-i18n="rc2_h3">代码库 Live Sync 定时同步</h3>
        <p data-i18n="rc2_p" style="margin-bottom:14px">扫描仓库结构计算 source_hash，生成 cron / GitHub Actions 配置实现增量更新。</p>
        <button class="btn" style="padding:8px 14px;font-size:12.5px" onclick="copyText(t('rc2_prompt'))"><svg class="ico" aria-hidden="true"><use href="#i-copy"/></svg><span data-i18n="rc_copy">复制指令</span></button>
      </div>
      <div class="pipe-card glass">
        <span class="story-eyebrow">RECIPE 03</span>
        <h3 data-i18n="rc3_h3">顶会论文 Method / 实验图</h3>
        <p data-i18n="rc3_p" style="margin-bottom:14px">选用 Okabe-Ito 纯白底 academic-paper 骨架，一键产出可直接进 Overleaf 的矢量图。</p>
        <button class="btn" style="padding:8px 14px;font-size:12.5px" onclick="copyText(t('rc3_prompt'))"><svg class="ico" aria-hidden="true"><use href="#i-copy"/></svg><span data-i18n="rc_copy">复制指令</span></button>
      </div>
    </div>

    <div class="pipe-grid" style="grid-template-columns:repeat(auto-fit,minmax(320px,1fr));margin-bottom:24px">
      <div class="pipe-card glass">
        <span class="story-eyebrow">INPUT · MARKDOWN PRD</span>
        <h3 data-i18n="io_in_h3">原始文档 / 指标表输入</h3>
        <pre class="cmd" style="margin:10px 0 0;font-size:11.5px;white-space:pre-wrap"><code># Multi-Agent Context Architecture
## Control Plane
- Orchestrator: Intent routing &amp; planning
- Policy Guard: Safety &amp; budget limits
## Context &amp; Memory
- Working Memory: Active session window
- Vector Store: Hybrid RAG retrieval</code></pre>
      </div>
      <div class="pipe-card glass">
        <span class="story-eyebrow">OUTPUT · CLEAN EDITABLE SVG</span>
        <h3 data-i18n="io_out_h3">自动产出 100% 兼容矢量图</h3>
        <div style="background:#fff;border-radius:10px;padding:8px;margin-top:10px;border:1px solid var(--glass-bdr)">
          <img loading="lazy" src="svgs/168-ai-multi-agent-context-mcp.svg" alt="Example output SVG" style="width:100%;height:auto;display:block;border-radius:6px"/>
        </div>
      </div>
    </div>

    <div class="pipe-card glass" style="margin-bottom:24px;border-left:4px solid var(--blue)">
      <span class="story-eyebrow" data-i18n="ls_eye">LIVE SYNC · ONE-CLICK INSTRUCTION</span>
      <h3 style="display:flex;align-items:center;gap:7px"><svg class="ico" aria-hidden="true"><use href="#i-refresh"/></svg><span data-i18n="ls_h3">Live Sync 一键使用指令（直接发给 Agent）</span></h3>
      <pre class="cmd" id="livesync-prompt-box" style="margin:12px 0;white-space:pre-wrap"></pre>
      <button class="btn btn-primary" style="padding:9px 16px;font-size:13px" onclick="copyText(t('ls_prompt'))"><svg class="ico" aria-hidden="true"><use href="#i-copy"/></svg><span data-i18n="ls_btn">复制 Live Sync 使用指令</span></button>
    </div>

    <pre class="cmd"><code># Bridge any external CLI / MCP tool
python3 ~/.diagram-atlas/pipeline/run_pipeline.py --input docs/arch.md --mode once --sink cmd --sink-cmd "cat {{ir}}"</code></pre>
    <div style="text-align:center;margin-top:26px">
      <button class="btn btn-primary" onclick="copyText(t('pipe_skill_prompt'))"><svg class="ico" aria-hidden="true"><use href="#i-copy"/></svg><span data-i18n="pipe_cta">复制 Zero-MCP Skill 接入指令</span></button>
    </div>
  </div>
</main>

<!-- PAGE 4: DEDICATED DETAIL PAGE (#/diagram/<id>) -->
<main class="page" id="page-detail">
  <div class="detail-shell">
    <div class="crumbs glass">
      <div class="crumb-path" id="d-crumbs"></div>
      <button class="btn" style="padding:6px 13px;font-size:12.5px" data-i18n="btn_back" onclick="goBack()">← 返回</button>
    </div>
    <div class="detail-tools glass">
      <strong id="d-title" style="font-size:15px"></strong>
      <div class="modal-tools">
        <button class="btn" style="padding:5px 10px;font-size:12px" onclick="stepZoom(-0.2)">−</button>
        <span class="z-read" id="z-read">Fit</span>
        <button class="btn" style="padding:5px 10px;font-size:12px" onclick="stepZoom(0.2)">+</button>
        <button class="btn" style="padding:5px 10px;font-size:12px" data-i18n="btn_fit" onclick="setZoomMode('fit')">适应窗口</button>
        <button class="btn" style="padding:5px 10px;font-size:12px" data-i18n="btn_100" onclick="setZoomAbs(1.0)">1:1 原图</button>
        <button class="btn" style="padding:5px 10px;font-size:12px" data-i18n="btn_180" onclick="setZoomAbs(1.8)">180% 细节</button>
        <button class="btn" style="padding:5px 10px;font-size:12px" onclick="stepDetail(-1)">←</button>
        <button class="btn" style="padding:5px 10px;font-size:12px" onclick="stepDetail(1)">→</button>
        <button class="btn" id="drawer-btn" style="padding:5px 11px;font-size:12px" onclick="toggleDrawer()"><svg class="ico" aria-hidden="true"><use href="#i-sparkles"/></svg><span>收起 Agent</span></button>
      </div>
    </div>
    <div class="detail-body">
      <div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:10px">
        <div class="glass" style="padding:9px 12px;border-radius:14px">
          <div class="chips" id="ds-picker" style="margin:0;gap:6px"></div>
        </div>
        <div class="detail-canvas" id="d-viewport"><img id="d-img" src="" alt=""/></div>
      </div>
      <div class="agent-panel glass" id="agent-drawer">
        <h4 style="display:flex;align-items:center;gap:6px"><svg class="ico" aria-hidden="true"><use href="#i-sparkles"/></svg><span data-i18n="agent_h4">塞给 Agent 复刻</span></h4>
        <p style="margin:0;font-size:12px;color:var(--muted)" id="d-meta"></p>
        <input class="glass-input" id="agent-topic" type="text" data-i18n-ph="topic_ph" placeholder="可选：输入你的文档路径或主题（如 2026 Q2 支付架构）" oninput="updateAgentPrompt()" style="padding:9px 12px;font-size:12.5px;min-width:0"/>
        <textarea class="prompt-box" id="agent-prompt" readonly></textarea>
        <button class="btn btn-primary" style="width:100%;justify-content:center;padding:11px" onclick="copyText(document.getElementById('agent-prompt').value)"><svg class="ico" aria-hidden="true"><use href="#i-copy"/></svg><span data-i18n="btn_copy_prompt">复制完整 Agent 指令</span></button>
        <div style="display:flex;gap:6px;flex-wrap:wrap;padding-top:6px;border-top:1px solid var(--glass-bdr)">
          <button class="btn" style="flex:1;justify-content:center;padding:7px 8px;font-size:11.5px" onclick="downloadCurrentSvg()"><svg class="ico" aria-hidden="true"><use href="#i-download"/></svg><span>SVG</span></button>
          <button class="btn" style="flex:1;justify-content:center;padding:7px 8px;font-size:11.5px" onclick="copyCurrentPng()"><svg class="ico" aria-hidden="true"><use href="#i-copy"/></svg><span data-i18n="btn_copy_png">复制 PNG</span></button>
          <button class="btn" style="flex:1;justify-content:center;padding:7px 8px;font-size:11.5px" onclick="downloadCurrentPng()"><svg class="ico" aria-hidden="true"><use href="#i-download"/></svg><span>2x PNG</span></button>
          <button class="btn" style="flex:1;justify-content:center;padding:7px 8px;font-size:11.5px" onclick="copyDetailShareLink()"><svg class="ico" aria-hidden="true"><use href="#i-copy"/></svg><span data-i18n="btn_share">分享</span></button>
          <button class="btn" style="justify-content:center;padding:7px 10px;font-size:11.5px" data-i18n="btn_copy_path" onclick="copyText(curSource)">Path</button>
        </div>
      </div>
    </div>
    <div class="related-sec">
      <h3 data-i18n="related_h3">同领域 / 同结构推荐</h3>
      <div class="grid" id="related-grid"></div>
    </div>
  </div>
</main>

<footer data-i18n="footer_txt">
  © 2026 DiagramAtlas · MIT License · 5 Domain × 4 Structure × 7 Style · 146 S+A Pure SVGs · Zero external CDNs · Zero private doc links
</footer>
<div class="toast" id="toast"><svg class="ico" aria-hidden="true" style="margin-right:6px"><use href="#i-check"/></svg><span data-i18n="toast">已复制到剪贴板</span></div>

<script>
const ITEMS = {items_json};
const BY_ID = Object.fromEntries(ITEMS.map(x => [x.id, x]));
const ROLES = {roles_json};
const SCENARIOS = {scenarios_json};
let curScenario = SCENARIOS[0].id;
let curRole = ROLES[0].id;
let curModalId = 1;
let curSource = '';
let curTheme = 'default';
const DS_THEMES = [
  {{k:'default',   zh:'默认 · 商务蓝',         en:'Default (Slate)'}},
  {{k:'anthropic', zh:'Anthropic 暖沙',       en:'Anthropic Sand'}},
  {{k:'apple',     zh:'Apple Bento',          en:'Apple Bento'}},
  {{k:'academic',  zh:'Academic (Okabe-Ito)', en:'Academic (Okabe-Ito)'}},
  {{k:'editorial', zh:'Editorial 社论',       en:'Editorial'}},
  {{k:'sketch',    zh:'Sketch 手绘',          en:'Sketch'}},
];
let modalList = ITEMS.map(x => x.id);

const I18N = {{
  zh: {{
    doc_title: 'DiagramAtlas · 146 S+A 原生矢量图谱与 Agent Skill',
    nav_home: '首页概览', nav_live: '实时 IR 引擎',
    live_h2: '实时 DiagramIR 参数化画板 · 6 大核心结构',
    live_p: '切换语言时图内文字实时重绘，切换 Design System 时圆角/边框/字体/色板原生重算 — 支持实时改 JSON 并一键导出给 Agent 与飞书白板',
    live_ir_h4: 'DiagramIR JSON（实时编辑 · Agent 可读）', live_reset: '重置预设',
    live_dl_ir: '导出 IR JSON', live_cp_ir: '复制 IR JSON', live_dl_svg: '导出纯净 SVG', live_cp_ag: '复制 Agent 指令', nav_studio: '图谱工作台 (146)', nav_pipeline: '自动化 & Skill',
    nav_copy_guide: '复制 Agent 引导',
    nav_guide_prompt: '/diagram-atlas 请阅读 ~/.diagram-atlas/skills/diagram-atlas/SKILL.md，基于 S+A 146 张纯 SVG 图谱库，为我的文档/需求挑选最合适的骨架并生成 100% 兼容飞书白板的矢量图。',
    theme_title: '切换深色/浅色主题',
    hero_badge: '146 S+A 纯矢量图谱 · 5 Domain × 4 Structure × 7 Style · Zero MCP',
    hero_h1: '模型早就会画图了，<span class="grad">缺的是<br/>对的决策框架</span>',
    hero_lead: '在线按场景与角色挑好 146 套成品骨架并预览风格，把指令交给你的 Agent —— 标准化出图，直接落进飞书白板、Overleaf 或 MCP 工作流。',
    hero_search_ph: '搜图谱：战略屋、Multi-Agent、攻击树、论文、漏斗...', hero_search_btn: '搜索', hero_cta_cmd: '1 行命令接入 Agent', hero_inst_tip: '首选第一张卡片，点击任意卡片即可复制。', hero_cta1: '浏览 146 张图谱 →', hero_cta2: '往下滚看场景 ↓',
    stat1_v: '146 张', stat1_l: 'S+A 纯 SVG', stat2_v: '24 张', stat2_l: '全学科论文配图',
    stat3_v: '7 大风格', stat3_l: '含 Okabe-Ito', stat4_v: 'Zero MCP', stat4_l: '纯 Skill 驱动',
    ba_eye: 'BEFORE / AFTER · SAME DOC, TWO PASSES', ba_h2: '同一份架构文档：裸问大模型 vs 用 DiagramAtlas', ba_before_tag: 'BEFORE · 裸问大模型', ba_before_p: '平铺灰框、缺少结构层级与角色视角，评审时还得重新解释一遍重点。', ba_after_tag: 'AFTER · /diagram-atlas', ba_after_p: '按视角套用拓扑骨架 + 上下文预算 + 记忆分层，支持 6 套风格切换与无痛导入飞书/Lark 白板。',
    s1_eye: 'SCENE 01 · 商业决策与高管汇报',
    s1_h2: '一页说清战略取舍、<br/>收入归因与现金流跑道',
    s1_p: '不再用堆满字的大 PPT 拼凑汇报。直接选用战略屋、ARR 瀑布桥、P&L 桑基流与 Cap Table 稀释图，塞给 Agent 填入你的最新季度数据。',
    s1_cta: '打开商业汇报工作台 →',
    s2_eye: 'SCENE 02 · 软件架构、SRE 与 AI 系统',
    s2_h2: '连线精准、母线正交，<br/>真源一变自动增量更新',
    s2_p: '涵盖智能汽车演进全景、Multi-Agent × MCP 总线、红队 OR/AND 攻击树与 OTel Span 瀑布。配合 3 阶段 Live Sync 流水线，杜绝架构图过期。',
    s2_cta: '打开架构与 AI 工作台 →',
    s3_eye: 'SCENE 03 · 全学科顶会论文与学术配图',
    s3_h2: '24 张 Okabe-Ito 纯白底，<br/>横跨 AI · 系统 · 综述 · 医学因果',
    s3_p: '无深色大顶栏、色盲友好且黑白打印依然可区分。从 NeurIPS Method 总览、雷达图、尾延迟 CDF 到 Survey 分类学树、PRISMA 筛选与森林图一应俱全。',
    s3_cta: '打开学术论文工作台 →',
    studio_h2: '图谱工作台 · 146 S+A 纯 SVG',
    studio_p: '按需求、按角色或多维正交轴筛选 — 点击任意卡片直接生成「塞给 Agent」的完整指令',
    tab_need: '按需求场景', tab_role: '按角色视角', tab_explorer: '146 全库筛选',
    need_ph: '搜索需求关键词：高管汇报、架构评审、故障复盘、论文、雷达、PRISMA...',
    exp_ph: '搜索标题 / 编号 / 标签...',
    flt_dom: '全部 Domain (5)', flt_str: '全部 Structure (4)', flt_sty: '全部 Style (7)', flt_tier: '全部 Tier',
    exp_cnt_pre: '当前展示', exp_cnt_post: '146 张纯 SVG 图谱',
    need_empty: '未找到匹配图谱，换个关键词试试。',
    card_hover: '塞给 Agent', card_action: '点击复刻骨架 →', stage_hover: '点击高清缩放 / 塞给 Agent',
    pipe_h2: '自动化流水线 & Agent Skill 使用指南',
    pipe_p: '零服务一键接入 Claude Code / Cursor / Antigravity / Codex，支持可选飞书 CLI 与外部 MCP 桥接',
    mcp1_eye: 'ARCHITECTURE · DEFAULT', mcp1_h3: '为什么是 Zero-MCP（默认推荐）',
    mcp1_p: '无需常驻 MCP Server、端口或 OAuth 配置。把 <code>~/.diagram-atlas/skills/diagram-atlas/SKILL.md</code> 放进 Agent 的 skills 目录后，Agent 直接读取规范 + 146 个 SVG 骨架并调用本地 Python 脚本完成生成与校验。',
    mcp2_eye: 'BRIDGE · OPTIONAL', mcp2_h3: '如何对接飞书 CLI 或外部 MCP（可选）',
    mcp2_p: '流水线默认产出标准 <code>DiagramIR JSON</code> + 100% 飞书兼容 SVG。你可以通过 <code>--sink feishu-whiteboard</code>（<code>lark-cli</code>）、<code>--sink feishu-doc</code> 推送飞书，或用 <code>--sink cmd --sink-cmd "..."</code> 桥接任意外部 CLI / MCP 工具。',
    inst_eye: 'STEP 1 · INSTALL (CLICK ANY CARD TO COPY)', inst_h3: '1. 一行安装 Skill 到你的编码 Agent', inst_desc: '首选第一张通用卡片（<code>npx skills add</code>）；需要本地全量 146 骨架与 Live Sync 流水线时选第二张。', inst_btn: '复制安装命令',
    invoke_h3: '2. 在对话框直接说需求（任意仓库目录通用）',
    sync3_h3: '3. 接入自动更新（3 种方式，零外部 Python 依赖）',
    sync3_desc: '默认使用 <code>~/.diagram-atlas</code>；内置 <code>source_hash</code> 幂等跳过（真源未变不重绘）。使用飞书白板有两条路：① 导出纯净 SVG 后直接拖进飞书白板二次编辑（零 CLI 依赖）；② 安装并登录 <code>lark-cli</code> 后用 <code>--sink feishu-whiteboard --token &lt;TOKEN&gt;</code> 原地增量更新。',
    wf1_h3: '选骨架或丢文档', wf1_p: '在图谱工作台挑一张骨架（点击详情复制指令），或直接把 PRD、代码仓库、论文草稿交给 Agent。',
    wf2_h3: '读 Skill & 脱敏抽取 IR', wf2_p: 'Agent 自动读取 <code>SKILL.md</code>，抽取分层/节点/边/KPI 生成 <code>DiagramIR</code>，并自动脱敏邮箱、手机号与 AK/SK。',
    wf3_h3: '换肤渲染 & QA 门禁', wf3_p: '按所选 Design System 渲染 100% 飞书兼容 SVG（零 opacity / 禁用标签），并运行 <code>scripts/svg_qa_check.py</code> 校验零告警。',
    wf4_h3: '多端写入 & Live Sync', wf4_p: '导出本地 <code>.svg</code>，或基于 <code>source_hash</code> 幂等增量推送到飞书白板，配合 <code>watch</code> / GitHub Actions 永不过期。',
    rc1_h3: '从 PRD / 文档生成架构图', rc1_p: '读取业务需求文档与 SKILL 规范，自动匹配 5×4×7 骨架并输出可编辑 SVG。',
    rc1_prompt: '/diagram-atlas 请阅读 ~/.diagram-atlas/skills/diagram-atlas/SKILL.md，读取我的 PRD 文档【填入路径】，按 5 Domain × 4 Structure × 7 Style 自动挑选最合适的骨架，生成 100% 兼容飞书白板的 SVG 并通过 ~/.diagram-atlas/scripts/svg_qa_check.py 校验。',
    rc2_h3: '代码库 Live Sync 定时同步', rc2_p: '扫描仓库结构计算 source_hash，生成 cron / GitHub Actions 配置实现增量更新。',
    rc2_prompt: '/diagram-atlas 请阅读 ~/.diagram-atlas/skills/diagram-atlas/SKILL.md，使用 ~/.diagram-atlas/pipeline/run_pipeline.py --mode schedule --emit-cron 为我的仓库【填入目录】配置 Live Sync 定时任务（哈希未变自动跳过）。',
    rc3_h3: '顶会论文 Method / 实验图', rc3_p: '选用 Okabe-Ito 纯白底 academic-paper 骨架，一键产出可直接进 Overleaf 的矢量图。',
    rc3_prompt: '/diagram-atlas 请阅读 ~/.diagram-atlas/skills/diagram-atlas/SKILL.md，参考 #206–#229 academic-paper (Okabe-Ito 纯白底) 骨架，为我的论文方法/实验【填入描述】生成色盲友好且黑白可辨的矢量 SVG。',
    rc_copy: '复制指令',
    ls_eye: 'LIVE SYNC · ONE-CLICK INSTRUCTION',
    ls_h3: 'Live Sync 一键使用指令（直接发给 Agent）',
    ls_btn: '复制 Live Sync 使用指令',
    ls_prompt: '/diagram-atlas 请阅读 ~/.diagram-atlas/skills/diagram-atlas/SKILL.md，为我的文档/目录【填入路径，如 docs/arch.md】开启 Live Sync 自动同步：\\n1. 先用 ~/.diagram-atlas/pipeline/run_pipeline.py --input <路径> --mode once --theme default --sink svg-file --out /tmp/live_sync 跑通首版并通过 ~/.diagram-atlas/scripts/svg_qa_check.py 校验（0 告警）；\\n2. 计算 source_hash 并启用幂等跳过（真源未变不重绘）；\\n3. 若需自动监听/定时同步，改用 --mode watch 或 --mode schedule --emit-cron；若需推飞书白板，先安装并登录 lark-cli 后用 --sink feishu-whiteboard --token <白板Token>。',
    pipe_cta: '复制 Zero-MCP Skill 接入指令',
    pipe_skill_prompt: '/diagram-atlas 请阅读 ~/.diagram-atlas/skills/diagram-atlas/SKILL.md，按其中的 5 Domain × 4 Structure × 7 Style 规范与 100% 飞书兼容铁律，为我生成图谱。',
    crumb_home: '首页', crumb_studio: '图谱工作台', btn_back: '← 返回',
    btn_fit: '适应窗口', btn_100: '1:1 原图', btn_180: '180% 细节', btn_dl: '下载当前主题 SVG',
    drawer_collapse: '收起 Agent', drawer_expand: '展开 Agent',
    agent_h4: '切换 Design System（实时换肤）& 塞给 Agent',
    topic_ph: '可选：输入你的文档路径或主题（如 2026 Q2 支付架构）',
    btn_copy_prompt: '复制完整 Agent 指令', btn_copy_path: '复制路径',
    related_h3: '同领域 / 同结构推荐', toast: '已复制到剪贴板',
    prompt_topic_default: '【在此粘贴你的文档路径、数据表格或需求描述】',
    sc_exec: '高管季度汇报', sc_arch: '系统架构评审', sc_postmortem: 'P0 故障复盘', sc_bp: '融资 BP / 财务',
    sc_presales: 'B2B 售前方案', sc_content: '爆款信息图 / 社论', sc_paper: '全学科论文配图 (24 张)',
    sc_bigtech: '大厂视觉范式 (5 家)', sc_onboarding: '新员工 Onboarding',
    role_cto_n: 'CTO / 架构师', role_cto_d: '系统演进、微服务边界、安全威胁与血缘治理',
    role_ceo_n: 'CEO / 创始人', role_ceo_d: '战略屋、增长飞轮、ARR 瀑布、P&L 与融资跑道',
    role_pm_n: '产品经理 / PM', role_pm_d: '问题映射、诊断漏斗、服务蓝图、OST 与用户旅程',
    role_ai_n: 'AI / 算法工程师', role_ai_d: '训练/推理全景、Multi-Agent × MCP、4D 并行与评测护栏',
    role_sre_n: '研发 / SRE', role_sre_d: '时空图、Quorum、火焰图、爆炸半径与 OTel 链路',
    role_biz_n: '运营 / 市场 / 售前', role_biz_d: 'Wardley Map、TAM/GTM、Marimekko 与 MEDDPICC',
    role_mgmt_n: 'HR / 团队管理者', role_mgmt_d: '季度校准、情境领导、团队拓扑、VSM 与人才九宫格',
    role_paper_n: '学术研究者 / 论文作者', role_paper_d: '24 张全学科 Okabe-Ito 纯白底：AI/ML、系统、综述、PRISMA/森林/因果',
    b1_1:'#001 战略屋', b1_2:'#119 ARR 桥接', b1_3:'#174 P&L 桑基流', b1_4:'#183 Cap Table',
    b2_1:'#002 演进全景', b2_2:'#168 Multi-Agent', b2_3:'#196 红队攻击树', b2_4:'#165 OTel 瀑布',
    b3_1:'#206 Method 总览', b3_2:'#218 雷达图', b3_3:'#225 综述分类树', b3_4:'#228 森林图',
    end_cta_title:'准备好挑一张骨架直接开画了吗？', end_cta_studio:'浏览全部 146 张图谱 →', end_cta_pipe:'10 秒接入 Agent Skill →', io_in_h3:'原始文档 / 指标表输入', io_out_h3:'自动产出 100% 兼容矢量图',
    btn_copy_png:'复制 PNG', btn_share:'分享', footer_txt:'© 2026 DiagramAtlas · MIT License · 5 Domain × 4 Structure × 7 Style · 146 S+A 纯 SVG · 零外部 CDN · 零私有文档链接',
  }},
  en: {{
    doc_title: 'DiagramAtlas · 146 S+A Pure Vector Diagrams & Agent Skill',
    nav_home: 'Overview', nav_live: 'Live IR',
    live_h2: 'Live DiagramIR Engine · 6 Core Structures',
    live_p: 'Switching language updates diagram text live; switching Design System recomputes radii, borders, fonts & palettes — edit JSON and export for Agents & Feishu',
    live_ir_h4: 'DiagramIR JSON (Editable · Agent-Ready)', live_reset: 'Reset',
    live_dl_ir: 'Export IR JSON', live_cp_ir: 'Copy IR JSON', live_dl_svg: 'Export Clean SVG', live_cp_ag: 'Copy Agent Prompt', nav_studio: 'Studio (146)', nav_pipeline: 'Pipeline & Skill',
    nav_copy_guide: 'Copy Agent Guide',
    nav_guide_prompt: '/diagram-atlas Please read ~/.diagram-atlas/skills/diagram-atlas/SKILL.md and pick the best skeleton from the 146 S+A pure SVG library for my doc/request, generating 100% Feishu-compatible SVG.',
    theme_title: 'Toggle dark/light theme',
    hero_badge: '146 S+A Pure SVGs · 5 Domain × 4 Structure × 7 Style · Zero MCP',
    hero_h1: 'The model can draw.<span class="grad"><br/>It was missing the right framework.</span>',
    hero_lead: 'Pick from 146 scenario- and role-tested skeletons online, then hand the prompt to your coding agent — standardized, editable SVGs ready for Feishu Whiteboard, Overleaf, or MCP workflows.',
    hero_search_ph: 'Search diagrams: strategy, Multi-Agent, attack tree, paper, funnel...', hero_search_btn: 'Search', hero_cta_cmd: '1-Line Agent Install', hero_inst_tip: 'Start with the first card. Click any card to copy.', hero_cta1: 'Browse 146 Diagrams →', hero_cta2: 'Scroll scenarios ↓',
    stat1_v: '146', stat1_l: 'S+A Pure SVGs', stat2_v: '24', stat2_l: 'Academic Paper Figs',
    stat3_v: '7 Styles', stat3_l: 'incl. Okabe-Ito', stat4_v: 'Zero MCP', stat4_l: 'Skill-Driven',
    ba_eye: 'BEFORE / AFTER · SAME DOC, TWO PASSES', ba_h2: 'Same architecture doc: raw LLM prompt vs. DiagramAtlas', ba_before_tag: 'BEFORE · Raw LLM Prompt', ba_before_p: 'Flat gray boxes with no hierarchy, token budget, or role perspective.', ba_after_tag: 'AFTER · /diagram-atlas', ba_after_p: 'Role-matched topology, context budget, memory tiers, 6 Design Systems, and clean Feishu/Lark whiteboard import.',
    s1_eye: 'SCENE 01 · BUSINESS & EXECUTIVE BRIEFINGS',
    s1_h2: 'Clarify strategy trade-offs,<br/>revenue drivers & runway in one page',
    s1_p: 'Skip bloated slide decks. Pick Strategic House, ARR Bridge, P&L Sankey, or Cap Table dilution charts and feed your Agent fresh quarterly numbers.',
    s1_cta: 'Open Executive Studio →',
    s2_eye: 'SCENE 02 · SOFTWARE ARCH, SRE & AI SYSTEMS',
    s2_h2: 'Orthogonal buses, crisp routing,<br/>auto-updated when source changes',
    s2_p: 'Includes Mobility OS evolution, Multi-Agent × MCP bus, OR/AND Attack Trees, and OTel Span waterfalls backed by the 3-stage Live Sync pipeline.',
    s2_cta: 'Open Arch & AI Studio →',
    s3_eye: 'SCENE 03 · CROSS-DISCIPLINARY PAPER FIGURES',
    s3_h2: '24 Okabe-Ito white-canvas figs<br/>across AI, Systems, Survey & Causal',
    s3_p: 'Colorblind-safe and print-friendly. From NeurIPS Method overviews, radar charts, and tail-latency CDFs to Survey taxonomies, PRISMA, and forest plots.',
    s3_cta: 'Open Academic Studio →',
    studio_h2: 'Diagram Studio · 146 S+A Pure SVGs',
    studio_p: 'Filter by scenario, role, or 3 orthogonal axes — click any card to generate a ready-to-copy Agent prompt.',
    tab_need: 'By Scenario', tab_role: 'By Role', tab_explorer: 'All 146 Explorer',
    need_ph: 'Search scenarios: exec briefing, architecture, postmortem, paper, radar, PRISMA...',
    exp_ph: 'Search title / ID / tags...',
    flt_dom: 'All Domains (5)', flt_str: 'All Structures (4)', flt_sty: 'All Styles (7)', flt_tier: 'All Tiers',
    exp_cnt_pre: 'Showing', exp_cnt_post: '146 pure SVG diagrams',
    need_empty: 'No matching diagrams found. Try another keyword.',
    card_hover: 'Send to Agent', card_action: 'Reuse skeleton →', stage_hover: 'Zoom / Send to Agent',
    pipe_h2: 'Live Sync Pipeline & Agent Skill Guide',
    pipe_p: 'Drop-in setup for Claude Code, Cursor, Antigravity & Codex — Zero-MCP by default, optional Feishu CLI & MCP bridge',
    mcp1_eye: 'ARCHITECTURE · DEFAULT', mcp1_h3: 'Why Zero-MCP (Recommended)',
    mcp1_p: 'No daemon server, ports, or OAuth setup. Place <code>~/.diagram-atlas/skills/diagram-atlas/SKILL.md</code> in your Agent skills folder and let it read the spec + 146 SVG skeletons and run local Python checks directly.',
    mcp2_eye: 'BRIDGE · OPTIONAL', mcp2_h3: 'Feishu CLI & External MCP Bridge (Optional)',
    mcp2_p: 'Outputs standard <code>DiagramIR JSON</code> + 100% Feishu-compatible SVG. Push via <code>--sink feishu-whiteboard</code> (<code>lark-cli</code>), <code>--sink feishu-doc</code>, or bridge any external CLI / MCP tool via <code>--sink cmd --sink-cmd "..."</code>.',
    inst_eye: 'STEP 1 · INSTALL (CLICK ANY CARD TO COPY)', inst_h3: '1. Install the Skill Into Your Coding Agent', inst_desc: 'Start with the universal <code>npx skills add</code> card; use the second card for all 146 local skeletons + Live Sync pipeline.', inst_btn: 'Copy Install Commands',
    invoke_h3: '2. Then Just Ask (Works in Any Repo)',
    sync3_h3: '3. Auto-Update (Live Sync — 3 Ways, Zero Python Deps)',
    sync3_desc: 'Defaults to <code>~/.diagram-atlas</code> with <code>source_hash</code> idempotent skipping. Two ways to use Feishu Whiteboard: (1) drag any exported clean SVG straight into a board for native editing (no CLI needed); (2) install &amp; log in with <code>lark-cli</code> and push in place via <code>--sink feishu-whiteboard --token &lt;TOKEN&gt;</code>.',
    wf1_h3: 'Pick Skeleton or Input Doc', wf1_p: 'Choose a skeleton in Studio (or hand a PRD, codebase, or paper draft straight to your Agent).',
    wf2_h3: 'Read Skill & Redact to IR', wf2_p: 'Agent reads <code>SKILL.md</code>, extracts layers/nodes/edges/KPIs into <code>DiagramIR</code>, and redacts emails, phones, and AK/SK.',
    wf3_h3: 'Theme Render & QA Gate', wf3_p: 'Renders 100% Feishu-compatible SVG in your chosen Design System and validates via <code>scripts/svg_qa_check.py</code> (0 warnings).',
    wf4_h3: 'Multi-Sink & Live Sync', wf4_p: 'Exports local <code>.svg</code> or pushes idempotently via <code>source_hash</code> to Feishu Whiteboard with <code>watch</code> / GitHub Actions.',
    rc1_h3: 'PRD / Doc to Architecture SVG', rc1_p: 'Reads your PRD + SKILL spec, matches the best 5×4×7 skeleton, and outputs editable SVG.',
    rc1_prompt: '/diagram-atlas Please read ~/.diagram-atlas/skills/diagram-atlas/SKILL.md, inspect my PRD at [PATH], pick the best 5 Domain × 4 Structure × 7 Style skeleton, generate a 100% Feishu-compatible SVG, and verify with ~/.diagram-atlas/scripts/svg_qa_check.py.',
    rc2_h3: 'Codebase Live Sync Schedule', rc2_p: 'Scans repo structure, hashes sources, and emits cron / GitHub Actions config for incremental updates.',
    rc2_prompt: '/diagram-atlas Please read ~/.diagram-atlas/skills/diagram-atlas/SKILL.md and use ~/.diagram-atlas/pipeline/run_pipeline.py --mode schedule --emit-cron to configure Live Sync for my repo at [DIR] (skipping unchanged hashes).',
    rc3_h3: 'Paper Method / Experiment Fig', rc3_p: 'Uses Okabe-Ito white-canvas academic-paper skeletons for Overleaf-ready vector graphics.',
    rc3_prompt: '/diagram-atlas Please read ~/.diagram-atlas/skills/diagram-atlas/SKILL.md, reference #206–#229 academic-paper (Okabe-Ito white canvas), and generate a colorblind-safe vector SVG for my paper method/results: [DESCRIBE].',
    rc_copy: 'Copy Prompt',
    ls_eye: 'LIVE SYNC · ONE-CLICK INSTRUCTION',
    ls_h3: 'One-Click Live Sync Instruction (Send to Agent)',
    ls_btn: 'Copy Live Sync Instruction',
    ls_prompt: '/diagram-atlas Please read ~/.diagram-atlas/skills/diagram-atlas/SKILL.md and enable Live Sync for my doc/dir [PATH, e.g. docs/arch.md]:\\n1. Run ~/.diagram-atlas/pipeline/run_pipeline.py --input <PATH> --mode once --theme default --sink svg-file --out /tmp/live_sync and verify with ~/.diagram-atlas/scripts/svg_qa_check.py (0 warnings);\\n2. Compute source_hash and enable idempotent skipping (no re-render if unchanged);\\n3. For local auto-update use --mode watch; for scheduled sync use --mode schedule --emit-cron; for Feishu Whiteboard install/login lark-cli then use --sink feishu-whiteboard --token <TOKEN>.',
    pipe_cta: 'Copy Zero-MCP Skill Prompt',
    pipe_skill_prompt: '/diagram-atlas Please read ~/.diagram-atlas/skills/diagram-atlas/SKILL.md and follow its 5 Domain × 4 Structure × 7 Style spec and 100% Feishu compatibility rules to generate diagrams for me.',
    crumb_home: 'Home', crumb_studio: 'Studio', btn_back: '← Back',
    btn_fit: 'Fit', btn_100: '1:1', btn_180: '180%', btn_dl: 'Download Themed SVG',
    drawer_collapse: 'Hide Agent', drawer_expand: 'Show Agent',
    agent_h4: 'Live Design System & Send to Agent',
    topic_ph: 'Optional: doc path or topic (e.g., 2026 Q2 Payments Arch)',
    btn_copy_prompt: 'Copy Full Agent Prompt', btn_copy_path: 'Copy Path',
    related_h3: 'Related in Domain / Structure', toast: 'Copied to clipboard',
    prompt_topic_default: '[Paste your doc path, data table, or topic here]',
    sc_exec: 'Exec Briefing', sc_arch: 'Arch Review', sc_postmortem: 'P0 Postmortem', sc_bp: 'Fundraising & Finance',
    sc_presales: 'B2B Presales', sc_content: 'Editorial & Infographics', sc_paper: 'Academic Paper Suite (24)',
    sc_bigtech: 'Big-Tech Labs (5)', sc_onboarding: 'Onboarding',
    role_cto_n: 'CTO / Architect', role_cto_d: 'System evolution, boundaries, security threats & lineage',
    role_ceo_n: 'CEO / Founder', role_ceo_d: 'Strategy house, flywheel, ARR bridge, P&L & runway',
    role_pm_n: 'Product Manager', role_pm_d: 'Problem map, diagnostic funnel, blueprint, OST & journey',
    role_ai_n: 'AI / ML Engineer', role_ai_d: 'Train/infer stack, Multi-Agent × MCP, 4D parallel & evals',
    role_sre_n: 'SWE / SRE', role_sre_d: 'Space-time, Quorum, flamegraph, blast radius & OTel',
    role_biz_n: 'GTM / Ops / Presales', role_biz_d: 'Wardley Map, TAM/GTM, Marimekko & MEDDPICC',
    role_mgmt_n: 'HR / Manager', role_mgmt_d: 'Calibration, situational leadership, team topologies & VSM',
    role_paper_n: 'Academic Researcher', role_paper_d: '24 Okabe-Ito white-canvas figs: AI/ML, Systems, Survey & Causal',
    b1_1:'#001 Strategy House', b1_2:'#119 ARR Bridge', b1_3:'#174 P&L Sankey', b1_4:'#183 Cap Table',
    b2_1:'#002 Panorama', b2_2:'#168 Multi-Agent', b2_3:'#196 Attack Tree', b2_4:'#165 OTel Trace',
    b3_1:'#206 Method Overview', b3_2:'#218 Radar Chart', b3_3:'#225 Survey Taxonomy', b3_4:'#228 Forest Plot',
    end_cta_title:'Ready to pick a skeleton and start diagramming?', end_cta_studio:'Browse all 146 diagrams →', end_cta_pipe:'10-sec Agent Install →', io_in_h3:'Markdown PRD / Metrics Input', io_out_h3:'Clean Editable SVG Output',
    btn_copy_png:'Copy PNG', btn_share:'Share', footer_txt:'© 2026 DiagramAtlas · MIT License · 5 Domain × 4 Structure × 7 Style · 146 S+A Pure SVGs · Zero external CDNs · Zero private doc links',
  }},
  ja: {{
    doc_title: 'DiagramAtlas · 146 S+A ベクター図譜 & Agent Skill',
    nav_home: '概要', nav_live: 'ライブ IR',
    live_h2: 'ライブ DiagramIR エンジン · 6 大構造',
    live_p: '言語切替で図内テキストを即時再描画。Design System 切替で角丸・枠線・フォント・配色を再計算し、JSON/SVG を出力可能',
    live_ir_h4: 'DiagramIR JSON（編集・Agent 連携）', live_reset: 'リセット',
    live_dl_ir: 'IR JSON 保存', live_cp_ir: 'IR JSON コピー', live_dl_svg: 'SVG 保存', live_cp_ag: 'Agent 指示コピー', nav_studio: 'スタジオ (146)', nav_pipeline: '自動化 & Skill',
    nav_copy_guide: 'Agent ガイド',
    nav_guide_prompt: '/diagram-atlas ~/.diagram-atlas/skills/diagram-atlas/SKILL.md を読み、146 個の S+A 純 SVG から最適な骨格を選んで Feishu ホワイトボード 100% 互換 SVG を生成してください。',
    theme_title: 'ダーク/ライト切替',
    hero_badge: '146 S+A 純 SVG · 5 Domain × 4 Structure × 7 Style · Zero MCP',
    hero_h1: 'モデルはすでに描ける。<span class="grad"><br/>足りないのは適切な枠組み。</span>',
    hero_lead: '146 のシーン別・役割別骨格をオンラインで選び、指示を Agent に渡すだけ — 標準化された編集可能 SVG を Feishu・Overleaf・MCP へ。',
    hero_search_ph: '図を検索: 戦略, Multi-Agent, 攻撃ツリー, 論文...', hero_search_btn: '検索', hero_cta_cmd: '1 行で Agent 導入', hero_cta1: '146 図譜を見る →', hero_cta2: 'シーンを見る ↓',
    stat1_v: '146', stat1_l: 'S+A 純 SVG', stat2_v: '24', stat2_l: '学術論文図',
    stat3_v: '7 スタイル', stat3_l: 'Okabe-Ito 含む', stat4_v: 'Zero MCP', stat4_l: 'Skill 駆動',
    ba_eye: 'BEFORE / AFTER · SAME DOC, TWO PASSES', ba_h2: '同じ設計書：素のプロンプト vs DiagramAtlas', ba_before_tag: 'BEFORE · 素のプロンプト', ba_before_p: '均一なグレー枠だけで階層や視点が欠落。', ba_after_tag: 'AFTER · /diagram-atlas', ba_after_p: '役割別の骨格＋コンテキスト予算＋6 Design System、Feishu/Lark へそのまま導入。',
    s1_eye: 'SCENE 01 · 経営報告・事業判断',
    s1_h2: '戦略・収益要因・キャッシュを<br/>1 枚で明確に可視化',
    s1_p: '文字だらけのスライドは不要。戦略ハウス、ARR ブリッジ、P&L サンキー、Cap Table を選んで最新データを Agent に渡すだけです。',
    s1_cta: '経営報告スタジオを開く →',
    s2_eye: 'SCENE 02 · システム設計・SRE・AI',
    s2_h2: '直交バスと正確な配線、<br/>ソース変更時に自動増分更新',
    s2_p: 'EV 進化全景、Multi-Agent × MCP、OR/AND 攻撃ツリー、OTel 滝図を収録。3 段階 Live Sync で図の陳腐化を防ぎます。',
    s2_cta: '設計・AI スタジオを開く →',
    s3_eye: 'SCENE 03 · 国際会議・論文図譜',
    s3_h2: '24 枚の Okabe-Ito 白背景図<br/>AI・システム・サーベイ・因果',
    s3_p: '色覚多様性対応・白黒印刷でも判別可能。Method 概要、レーダー、CDF、PRISMA、フォレストプロットまで完備。',
    s3_cta: '学術スタジオを開く →',
    studio_h2: '図譜スタジオ · 146 S+A 純 SVG',
    studio_p: 'シナリオ・ロール・3 軸で検索し、クリックで Agent 用プロンプトを即生成',
    tab_need: 'シナリオ別', tab_role: 'ロール別', tab_explorer: '146 全件検索',
    need_ph: 'キーワード検索: 経営報告, 設計, 障害, 論文, レーダー, PRISMA...',
    exp_ph: 'タイトル / 番号 / タグを検索...',
    flt_dom: '全 Domain (5)', flt_str: '全 Structure (4)', flt_sty: '全 Style (7)', flt_tier: '全 Tier',
    exp_cnt_pre: '表示中', exp_cnt_post: '146 枚の純 SVG',
    need_empty: '一致する図が見つかりません。別のキーワードをお試しください。',
    card_hover: 'Agent に渡す', card_action: '骨格を使う →', stage_hover: '拡大 / Agent に渡す',
    pipe_h2: '自動化パイプライン & Agent Skill ガイド',
    pipe_p: 'Claude Code / Cursor / Antigravity / Codex に即導入。標準は Zero-MCP、飛書 CLI や外部 MCP 連携にも対応',
    mcp1_eye: 'ARCHITECTURE · DEFAULT', mcp1_h3: 'Zero-MCP を標準にする理由',
    mcp1_p: '常駐 MCP サーバーやポート設定は不要。<code>~/.diagram-atlas/skills/diagram-atlas/SKILL.md</code> を配置するだけで、Agent が 146 骨格と検証スクリプトを直接利用します。',
    mcp2_eye: 'BRIDGE · OPTIONAL', mcp2_h3: '飛書 CLI / 外部 MCP 連携（任意）',
    mcp2_p: '標準の <code>DiagramIR JSON</code> と互換 SVG を出力。<code>--sink feishu-whiteboard</code> や <code>--sink cmd --sink-cmd "..."</code> で外部ツールに接続可能です。',
    inst_eye: 'QUICK START · 30 SECONDS', inst_h3: '30 秒インストール & 動作確認', inst_btn: 'コマンドをコピー',
    wf1_h3: '骨格選択 / 文書投入', wf1_p: 'スタジオで骨格を選ぶか、PRD・リポジトリ・論文草稿を Agent に渡します。',
    wf2_h3: 'Skill 読込 & 匿名化 IR', wf2_p: '<code>SKILL.md</code> を読み込み、メール・電話・鍵を自動マスクして <code>DiagramIR</code> を生成します。',
    wf3_h3: 'テーマ適用 & QA 検査', wf3_p: '選択した Design System で SVG を生成し、<code>scripts/svg_qa_check.py</code> で警告 0 件を確認します。',
    wf4_h3: '出力 & Live Sync', wf4_p: '<code>.svg</code> 保存や <code>source_hash</code> による増分更新を <code>watch</code> / GitHub Actions で自動化します。',
    rc1_h3: 'PRD / 文書から設計図', rc1_p: '要件定義書から最適な 5×4×7 骨格を選んで SVG を生成。',
    rc1_prompt: '~/.diagram-atlas/skills/diagram-atlas/SKILL.md を読み、[PATH] の PRD から最適な骨格を選んで互換 SVG を生成し、svg_qa_check.py で検証してください。',
    rc2_h3: 'リポジトリ Live Sync', rc2_p: 'source_hash ベースの cron / GitHub Actions 定期同期を設定。',
    rc2_prompt: '~/.diagram-atlas/skills/diagram-atlas/SKILL.md を読み、pipeline/run_pipeline.py --mode schedule --emit-cron で [DIR] の Live Sync を設定してください。',
    rc3_h3: '論文 Method / 実験図', rc3_p: 'Okabe-Ito 白背景で Overleaf 向けのベクター図を生成。',
    rc3_prompt: '~/.diagram-atlas/skills/diagram-atlas/SKILL.md と #206–#229 academic-paper を参照し、次の論文内容のベクター SVG を作成してください: [DESCRIBE]。',
    rc_copy: 'プロンプトをコピー',
    ls_eye: 'LIVE SYNC · ONE-CLICK INSTRUCTION',
    ls_h3: 'Live Sync ワンクリック指示（Agent に送信）',
    ls_btn: 'Live Sync 指示をコピー',
    ls_prompt: '~/.diagram-atlas/skills/diagram-atlas/SKILL.md を読み、[PATH] に対して Live Sync を設定してください:\\n1. pipeline/run_pipeline.py --input <PATH> --mode once --theme default --sink svg-file --out /tmp/live_sync を実行し svg_qa_check.py で警告 0 件を確認;\\n2. source_hash による差分スキップを有効化;\\n3. Feishu へは --sink feishu-whiteboard --token <TOKEN>、定期実行は --mode watch / --mode schedule --emit-cron を使用。',
    pipe_cta: 'Zero-MCP Skill 指示をコピー',
    pipe_skill_prompt: '~/.diagram-atlas/skills/diagram-atlas/SKILL.md の 5 Domain × 4 Structure × 7 Style 規範に従って図を生成してください。',
    crumb_home: 'ホーム', crumb_studio: 'スタジオ', btn_back: '← 戻る',
    btn_fit: 'ウィンドウに合わせる', btn_100: '1:1', btn_180: '180%', btn_dl: 'SVG を保存',
    drawer_collapse: 'Agent を隠す', drawer_expand: 'Agent を表示',
    agent_h4: 'Design System 切替 & Agent に渡す',
    topic_ph: '任意: 文書パスやテーマを入力',
    btn_copy_prompt: '完全プロンプトをコピー', btn_copy_path: 'パスをコピー',
    related_h3: '同領域 / 同構造のおすすめ', toast: 'コピーしました',
    prompt_topic_default: '[ここに文書パス・データ・要件を貼り付け]',
    sc_exec: '経営報告', sc_arch: '設計レビュー', sc_postmortem: 'P0 障害振り返り', sc_bp: '資金調達 / 財務',
    sc_presales: 'B2B プリセールス', sc_content: 'インフォグラフィック', sc_paper: '学術論文図 (24)',
    sc_bigtech: '大手ラボ様式 (5)', sc_onboarding: 'オンボーディング',
    role_cto_n: 'CTO / アーキテクト', role_cto_d: 'システム進化、境界、脅威分析、データ系譜',
    role_ceo_n: 'CEO / 創業者', role_ceo_d: '戦略ハウス、フライホイール、ARR、P&L',
    role_pm_n: 'プロダクトマネージャー', role_pm_d: '課題整理、ファネル、ブループリント、OST',
    role_ai_n: 'AI / ML エンジニア', role_ai_d: '学習/推論、Multi-Agent × MCP、4D 並列',
    role_sre_n: '開発 / SRE', role_sre_d: '時空図、Quorum、フレームグラフ、OTel',
    role_biz_n: '営業 / プリセールス', role_biz_d: 'Wardley Map、TAM/GTM、MEDDPICC',
    role_mgmt_n: 'HR / マネージャー', role_mgmt_d: '評価、状況対応、チームトポロジー、VSM',
    role_paper_n: '研究者 / 論文著者', role_paper_d: 'Okabe-Ito 白背景 24 枚: AI/システム/サーベイ/因果',
    b1_1:'#001 戦略ハウス', b1_2:'#119 ARR ブリッジ', b1_3:'#174 P&L サンキー', b1_4:'#183 Cap Table',
    b2_1:'#002 進化全景', b2_2:'#168 Multi-Agent', b2_3:'#196 攻撃ツリー', b2_4:'#165 OTel 滝図',
    b3_1:'#206 Method 概要', b3_2:'#218 レーダー図', b3_3:'#225 分類ツリー', b3_4:'#228 フォレスト図',
    end_cta_title:'骨格を選んで今すぐ作図しますか？', end_cta_studio:'全 146 図を見る →', end_cta_pipe:'10 秒で Agent 導入 →', io_in_h3:'Markdown / 指標入力', io_out_h3:'編集可能 SVG 出力',
    btn_copy_png:'PNG コピー', btn_share:'共有', footer_txt:'© 2026 DiagramAtlas · MIT License · 5 Domain × 4 Structure × 7 Style · 146 S+A 純 SVG · CDN 不要',
  }},
  ko: {{
    doc_title: 'DiagramAtlas · 146 S+A 순수 벡터 다이어그램 & Agent Skill',
    nav_home: '개요', nav_live: '실시간 IR',
    live_h2: '실시간 DiagramIR 엔진 · 6대 핵심 구조',
    live_p: '언어 전환 시 도표 내부 텍스트를 즉시 다시 그리고, Design System 전환 시 모서리/테두리/폰트/색상을 재계산해 내보냅니다',
    live_ir_h4: 'DiagramIR JSON (편집 · Agent용)', live_reset: '초기화',
    live_dl_ir: 'IR JSON 저장', live_cp_ir: 'IR JSON 복사', live_dl_svg: 'SVG 저장', live_cp_ag: 'Agent 지침 복사', nav_studio: '스튜디오 (146)', nav_pipeline: '자동화 & Skill',
    nav_copy_guide: 'Agent 가이드',
    nav_guide_prompt: '/diagram-atlas ~/.diagram-atlas/skills/diagram-atlas/SKILL.md를 읽고 146개 S+A SVG 라이브러리에서 최적의 골격을 골라 Feishu 호환 SVG를 생성해 주세요.',
    theme_title: '다크/라이트 전환',
    hero_badge: '146 S+A 순수 SVG · 5 Domain × 4 Structure × 7 Style · Zero MCP',
    hero_h1: '모델은 이미 그릴 수 있다.<span class="grad"><br/>부족한 건 맞는 프레임워크.</span>',
    hero_lead: '146개 시나리오·역할별 골격을 온라인에서 고르고 지침을 Agent에 전달하세요 — Feishu·Overleaf·MCP용 표준 편집 가능 SVG 완성.',
    hero_search_ph: '도표 검색: 전략, Multi-Agent, 공격 트리, 논문...', hero_search_btn: '검색', hero_cta_cmd: '1줄 Agent 설치', hero_cta1: '146개 도표 보기 →', hero_cta2: '시나리오 보기 ↓',
    stat1_v: '146', stat1_l: 'S+A 순수 SVG', stat2_v: '24', stat2_l: '논문 도표',
    stat3_v: '7 스타일', stat3_l: 'Okabe-Ito 포함', stat4_v: 'Zero MCP', stat4_l: 'Skill 기반',
    ba_eye: 'BEFORE / AFTER · SAME DOC, TWO PASSES', ba_h2: '동일한 설계 문서: 일반 프롬프트 vs DiagramAtlas', ba_before_tag: 'BEFORE · 일반 프롬프트', ba_before_p: '평면 회색 박스만 나열되어 계층과 관점이 없습니다.', ba_after_tag: 'AFTER · /diagram-atlas', ba_after_p: '역할별 골격 + 컨텍스트 예산 + 6개 Design System, Feishu/Lark 즉시 임포트.',
    s1_eye: 'SCENE 01 · 경영 보고 & 전략',
    s1_h2: '전략 선택과 매출 원인,<br/>런웨이를 한 장에 정리',
    s1_p: '글로 가득한 슬라이드 대신 전략 하우스, ARR 브릿지, P&L 생키, Cap Table을 골라 분기 데이터를 Agent에 전달하세요.',
    s1_cta: '경영 보고 스튜디오 →',
    s2_eye: 'SCENE 02 · 아키텍처, SRE & AI',
    s2_h2: '직교 버스와 정확한 연결,<br/>원본 변경 시 자동 증분 갱신',
    s2_p: '모빌리티 OS, Multi-Agent × MCP, OR/AND 공격 트리, OTel 폭포수를 3단계 Live Sync 파이프라인으로 최신 유지합니다.',
    s2_cta: '아키텍처 스튜디오 →',
    s3_eye: 'SCENE 03 · 전 분야 학술 논문 도표',
    s3_h2: '24개 Okabe-Ito 화이트 캔버스<br/>AI · 시스템 · 서베이 · 인과추론',
    s3_p: '색약 친화적이며 흑백 인쇄에서도 구분됩니다. Method 개요, 레이더, CDF, PRISMA, 포레스트 플롯을 모두 포함합니다.',
    s3_cta: '논문 스튜디오 →',
    studio_h2: '다이어그램 스튜디오 · 146 S+A SVG',
    studio_p: '시나리오·역할·3축 필터로 찾고 클릭 한 번으로 Agent 프롬프트를 생성하세요.',
    tab_need: '시나리오별', tab_role: '역할별', tab_explorer: '146 전체 탐색',
    need_ph: '검색: 경영 보고, 아키텍처, 장애 복기, 논문, 레이더, PRISMA...',
    exp_ph: '제목 / 번호 / 태그 검색...',
    flt_dom: '전체 Domain (5)', flt_str: '전체 Structure (4)', flt_sty: '전체 Style (7)', flt_tier: '전체 Tier',
    exp_cnt_pre: '표시 중', exp_cnt_post: '146개 순수 SVG',
    need_empty: '일치하는 도표가 없습니다. 다른 키워드를 입력해 보세요.',
    card_hover: 'Agent에 전달', card_action: '골격 재사용 →', stage_hover: '확대 / Agent 전달',
    pipe_h2: '자동화 파이프라인 & Agent Skill 가이드',
    pipe_p: 'Claude Code / Cursor / Antigravity / Codex 즉시 연동 — 기본 Zero-MCP, Feishu CLI 및 외부 MCP 브리지 지원',
    mcp1_eye: 'ARCHITECTURE · DEFAULT', mcp1_h3: 'Zero-MCP가 기본인 이유',
    mcp1_p: '상주 서버나 포트 설정이 필요 없습니다. <code>~/.diagram-atlas/skills/diagram-atlas/SKILL.md</code>만 배치하면 Agent가 146개 골격과 로컬 검증 스크립트를 바로 실행합니다.',
    mcp2_eye: 'BRIDGE · OPTIONAL', mcp2_h3: 'Feishu CLI / 외부 MCP 연동 (선택)',
    mcp2_p: '표준 <code>DiagramIR JSON</code>과 호환 SVG를 생성합니다. <code>--sink feishu-whiteboard</code> 또는 <code>--sink cmd --sink-cmd "..."</code>로 외부 도구와 연결할 수 있습니다.',
    inst_eye: 'QUICK START · 30 SECONDS', inst_h3: '30초 설치 및 검증', inst_btn: '설치 명령 복사',
    wf1_h3: '골격 선택 / 문서 입력', wf1_p: '스튜디오에서 골격을 고르거나 PRD·코드·논문 초안을 Agent에 전달합니다.',
    wf2_h3: 'Skill 읽기 & 마스킹 IR', wf2_p: '<code>SKILL.md</code>를 읽고 이메일/전화/키를 마스킹해 <code>DiagramIR</code>을 추출합니다.',
    wf3_h3: '테마 렌더링 & QA 검증', wf3_p: '선택한 Design System으로 렌더링하고 <code>scripts/svg_qa_check.py</code>로 경고 0건을 확인합니다.',
    wf4_h3: '다중 출력 & Live Sync', wf4_p: '<code>.svg</code> 저장 및 <code>source_hash</code> 기반 증분 동기화를 <code>watch</code>/GitHub Actions로 자동화합니다.',
    rc1_h3: 'PRD / 문서 → 아키텍처 SVG', rc1_p: '문서에 맞는 5×4×7 골격을 자동으로 선택해 SVG를 생성합니다.',
    rc1_prompt: '~/.diagram-atlas/skills/diagram-atlas/SKILL.md를 읽고 [PATH] 문서를 분석해 최적 골격으로 Feishu 호환 SVG를 생성하고 svg_qa_check.py로 검증해 주세요.',
    rc2_h3: '코드베이스 Live Sync 설정', rc2_p: 'source_hash 기반 cron / GitHub Actions 정기 동기화를 생성합니다.',
    rc2_prompt: '~/.diagram-atlas/skills/diagram-atlas/SKILL.md를 읽고 pipeline/run_pipeline.py --mode schedule --emit-cron으로 [DIR]의 Live Sync를 설정해 주세요.',
    rc3_h3: '논문 Method / 실험 도표', rc3_p: 'Okabe-Ito 화이트 캔버스로 Overleaf용 벡터 도표를 생성합니다.',
    rc3_prompt: '~/.diagram-atlas/skills/diagram-atlas/SKILL.md 및 #206–#229 academic-paper를 참고해 다음 논문 내용의 벡터 SVG를 생성해 주세요: [DESCRIBE].',
    rc_copy: '프롬프트 복사',
    ls_eye: 'LIVE SYNC · ONE-CLICK INSTRUCTION',
    ls_h3: 'Live Sync 원클릭 지침 (Agent 전달용)',
    ls_btn: 'Live Sync 지침 복사',
    ls_prompt: '~/.diagram-atlas/skills/diagram-atlas/SKILL.md를 읽고 [PATH]에 Live Sync를 설정해 주세요:\\n1. pipeline/run_pipeline.py --input <PATH> --mode once --theme default --sink svg-file --out /tmp/live_sync 실행 후 svg_qa_check.py 경고 0건 확인;\\n2. source_hash 기반 변경 없음 건너뛰기 활성화;\\n3. Feishu 연동은 --sink feishu-whiteboard --token <TOKEN>, 자동 감시/예약은 --mode watch 또는 --mode schedule --emit-cron 사용.',
    pipe_cta: 'Zero-MCP Skill 지침 복사',
    pipe_skill_prompt: '~/.diagram-atlas/skills/diagram-atlas/SKILL.md의 5 Domain × 4 Structure × 7 Style 규칙에 따라 다이어그램을 생성해 주세요.',
    crumb_home: '홈', crumb_studio: '스튜디오', btn_back: '← 뒤로',
    btn_fit: '화면 맞춤', btn_100: '1:1', btn_180: '180%', btn_dl: '현재 테마 SVG 저장',
    drawer_collapse: 'Agent 숨기기', drawer_expand: 'Agent 보기',
    agent_h4: 'Design System 전환 & Agent 전달',
    topic_ph: '선택: 문서 경로 또는 주제 입력',
    btn_copy_prompt: '전체 프롬프트 복사', btn_copy_path: '경로 복사',
    related_h3: '같은 영역 / 구조 추천', toast: '복사되었습니다',
    prompt_topic_default: '[문서 경로, 데이터 표 또는 요구사항을 여기에 붙여넣으세요]',
    sc_exec: '경영 보고', sc_arch: '아키텍처 리뷰', sc_postmortem: 'P0 장애 복기', sc_bp: '투자 / 재무',
    sc_presales: 'B2B 프리세일즈', sc_content: '인포그래픽 / 에디토리얼', sc_paper: '학술 논문 도표 (24)',
    sc_bigtech: '빅테크 랩 (5)', sc_onboarding: '온보딩',
    role_cto_n: 'CTO / 아키텍트', role_cto_d: '시스템 진화, 경계, 보안 위협, 데이터 계보',
    role_ceo_n: 'CEO / 창업자', role_ceo_d: '전략 하우스, 플라이휠, ARR, P&L',
    role_pm_n: 'PM', role_pm_d: '문제 정의, 퍼널, 서비스 블루프린트, OST',
    role_ai_n: 'AI / ML 엔지니어', role_ai_d: '학습/추론, Multi-Agent × MCP, 4D 병렬',
    role_sre_n: '개발 / SRE', role_sre_d: '시공간도, Quorum, 플레임그래프, OTel',
    role_biz_n: '운영 / 프리세일즈', role_biz_d: 'Wardley Map, TAM/GTM, MEDDPICC',
    role_mgmt_n: 'HR / 매니저', role_mgmt_d: '캘리브레이션, 팀 토폴로지, VSM',
    role_paper_n: '연구자 / 논문 저자', role_paper_d: 'Okabe-Ito 24종: AI/시스템/서베이/인과추론',
    b1_1:'#001 전략 하우스', b1_2:'#119 ARR 브릿지', b1_3:'#174 P&L 생키', b1_4:'#183 Cap Table',
    b2_1:'#002 진화 전경', b2_2:'#168 Multi-Agent', b2_3:'#196 공격 트리', b2_4:'#165 OTel 추적',
    b3_1:'#206 Method 개요', b3_2:'#218 레이더 차트', b3_3:'#225 분류 트리', b3_4:'#228 포레스트 플롯',
    end_cta_title:'골격을 선택해 바로 시작해 볼까요?', end_cta_studio:'146개 도표 모두 보기 →', end_cta_pipe:'10초 Agent 설치 →', io_in_h3:'Markdown / 지표 입력', io_out_h3:'편집 가능 SVG 출력',
    btn_copy_png:'PNG 복사', btn_share:'공유', footer_txt:'© 2026 DiagramAtlas · MIT License · 5 Domain × 4 Structure × 7 Style · 146 S+A SVG · 외부 CDN 없음',
  }},
  es: {{
    doc_title: 'DiagramAtlas · 146 Diagramas Vectoriales S+A y Agent Skill',
    nav_home: 'Inicio', nav_live: 'IR en Vivo',
    live_h2: 'Motor DiagramIR en Vivo · 6 Estructuras',
    live_p: 'Cambiar el idioma redibuja el texto interno del SVG; cambiar el Design System recalcula bordes, radios y fuentes en vivo',
    live_ir_h4: 'DiagramIR JSON (Editable · Agent)', live_reset: 'Restablecer',
    live_dl_ir: 'Exportar IR JSON', live_cp_ir: 'Copiar IR JSON', live_dl_svg: 'Exportar SVG', live_cp_ag: 'Copiar Prompt', nav_studio: 'Estudio (146)', nav_pipeline: 'Pipeline y Skill',
    nav_copy_guide: 'Guía Agent',
    nav_guide_prompt: '/diagram-atlas Lee ~/.diagram-atlas/skills/diagram-atlas/SKILL.md y elige el mejor esqueleto de los 146 SVG S+A para generar un diagrama SVG 100% compatible con Feishu.',
    theme_title: 'Cambiar tema claro/oscuro',
    hero_badge: '146 SVG S+A · 5 Domain × 4 Structure × 7 Style · Zero MCP',
    hero_h1: 'El modelo ya sabe dibujar.<span class="grad"><br/>Le faltaba el marco adecuado.</span>',
    hero_lead: 'Elige entre 146 esqueletos por rol y escenario y entrega el prompt a tu Agent: SVGs estandarizados para Feishu, Overleaf o MCP.',
    hero_search_ph: 'Buscar: estrategia, Multi-Agent, ataque, paper...', hero_search_btn: 'Buscar', hero_cta_cmd: 'Instalar Agent en 1 línea', hero_cta1: 'Ver 146 Diagramas →', hero_cta2: 'Ver escenarios ↓',
    stat1_v: '146', stat1_l: 'SVG Puros S+A', stat2_v: '24', stat2_l: 'Figuras Académicas',
    stat3_v: '7 Estilos', stat3_l: 'incl. Okabe-Ito', stat4_v: 'Zero MCP', stat4_l: 'Basado en Skill',
    ba_eye: 'BEFORE / AFTER · SAME DOC, TWO PASSES', ba_h2: 'El mismo doc: prompt directo vs. DiagramAtlas', ba_before_tag: 'BEFORE · Prompt directo', ba_before_p: 'Cajas grises planas sin jerarquía ni perspectiva.', ba_after_tag: 'AFTER · /diagram-atlas', ba_after_p: 'Esqueleto por rol, presupuesto de contexto, 6 Design Systems e importación directa a Feishu/Lark.',
    s1_eye: 'SCENE 01 · ESTRATEGIA Y EJECUTIVOS',
    s1_h2: 'Explica estrategia, ingresos<br/>y runway en una sola página',
    s1_p: 'Olvida presentaciones saturadas. Elige Casa Estratégica, puente ARR, Sankey de P&L o Cap Table y pásale tus cifras al Agent.',
    s1_cta: 'Abrir Estudio Ejecutivo →',
    s2_eye: 'SCENE 02 · ARQUITECTURA, SRE E IA',
    s2_h2: 'Buses ortogonales y actualización<br/>incremental al cambiar la fuente',
    s2_p: 'Incluye evolución Mobility OS, Multi-Agent × MCP, árboles de ataque OR/AND y trazas OTel con pipeline Live Sync de 3 etapas.',
    s2_cta: 'Abrir Estudio Técnico →',
    s3_eye: 'SCENE 03 · FIGURAS ACADÉMICAS',
    s3_h2: '24 figuras Okabe-Ito fondo blanco<br/>IA, Sistemas, Survey y Causal',
    s3_p: 'Aptas para daltonismo e impresión en blanco y negro: Method, radar, CDF de latencia, taxonomías, PRISMA y forest plots.',
    s3_cta: 'Abrir Estudio Académico →',
    studio_h2: 'Estudio de Diagramas · 146 SVG S+A',
    studio_p: 'Filtra por escenario, rol o 3 ejes ortogonales — haz clic para generar el prompt de Agent.',
    tab_need: 'Por Escenario', tab_role: 'Por Rol', tab_explorer: 'Explorar 146',
    need_ph: 'Buscar: estrategia, arquitectura, postmortem, paper, radar, PRISMA...',
    exp_ph: 'Buscar título / ID / etiquetas...',
    flt_dom: 'Todos Domain (5)', flt_str: 'Todos Structure (4)', flt_sty: 'Todos Style (7)', flt_tier: 'Todos Tier',
    exp_cnt_pre: 'Mostrando', exp_cnt_post: '146 diagramas SVG',
    need_empty: 'Sin coincidencias. Prueba otra palabra clave.',
    card_hover: 'Enviar a Agent', card_action: 'Usar esqueleto →', stage_hover: 'Ampliar / Enviar a Agent',
    pipe_h2: 'Pipeline Live Sync y Guía Agent Skill',
    pipe_p: 'Conecta en segundos con Claude Code, Cursor, Antigravity o Codex — Zero-MCP por defecto con puente opcional a Feishu CLI y MCP',
    mcp1_eye: 'ARCHITECTURE · DEFAULT', mcp1_h3: 'Por qué Zero-MCP (Recomendado)',
    mcp1_p: 'Sin servidor residente, puertos ni OAuth. Coloca <code>~/.diagram-atlas/skills/diagram-atlas/SKILL.md</code> en tu carpeta de skills y el Agent usará los 146 esqueletos y scripts locales.',
    mcp2_eye: 'BRIDGE · OPTIONAL', mcp2_h3: 'Puente Feishu CLI / MCP (Opcional)',
    mcp2_p: 'Genera <code>DiagramIR JSON</code> y SVG compatible. Envía mediante <code>--sink feishu-whiteboard</code> o enlaza cualquier CLI / MCP externo con <code>--sink cmd --sink-cmd "..."</code>.',
    inst_eye: 'QUICK START · 30 SECONDS', inst_h3: 'Instalación y prueba en 30 segundos', inst_btn: 'Copiar comandos',
    wf1_h3: 'Elige esqueleto o documento', wf1_p: 'Selecciona un esqueleto en el Estudio o entrega tu PRD, repo o borrador al Agent.',
    wf2_h3: 'Leer Skill y anonimizar IR', wf2_p: 'El Agent lee <code>SKILL.md</code>, oculta correos/teléfonos/claves y genera <code>DiagramIR</code>.',
    wf3_h3: 'Estilos y control QA', wf3_p: 'Renderiza en el Design System elegido y valida con <code>scripts/svg_qa_check.py</code> (0 alertas).',
    wf4_h3: 'Publicación y Live Sync', wf4_p: 'Exporta <code>.svg</code> o sincroniza por <code>source_hash</code> con Feishu usando <code>watch</code> / GitHub Actions.',
    rc1_h3: 'PRD / Doc a SVG', rc1_p: 'Empareja el mejor esqueleto 5×4×7 y genera SVG editable.',
    rc1_prompt: 'Lee ~/.diagram-atlas/skills/diagram-atlas/SKILL.md, analiza mi documento en [RUTA], elige el mejor esqueleto y genera un SVG compatible con Feishu validado con svg_qa_check.py.',
    rc2_h3: 'Live Sync del repositorio', rc2_p: 'Genera cron / GitHub Actions con hash incremental.',
    rc2_prompt: 'Lee ~/.diagram-atlas/skills/diagram-atlas/SKILL.md y usa pipeline/run_pipeline.py --mode schedule --emit-cron para configurar Live Sync en [DIR].',
    rc3_h3: 'Figuras académicas (Okabe-Ito)', rc3_p: 'Crea vectores listos para Overleaf con fondo blanco puro.',
    rc3_prompt: 'Lee ~/.diagram-atlas/skills/diagram-atlas/SKILL.md, toma como base #206–#229 academic-paper y genera un SVG vectorial para: [DESCRIPCIÓN].',
    rc_copy: 'Copiar prompt',
    ls_eye: 'LIVE SYNC · ONE-CLICK INSTRUCTION',
    ls_h3: 'Instrucción Live Sync (Enviar al Agent)',
    ls_btn: 'Copiar instrucción Live Sync',
    ls_prompt: 'Lee ~/.diagram-atlas/skills/diagram-atlas/SKILL.md y activa Live Sync para [RUTA, ej. docs/arch.md]:\\n1. Ejecuta pipeline/run_pipeline.py --input <RUTA> --mode once --theme default --sink svg-file --out /tmp/live_sync y valida con scripts/svg_qa_check.py (0 alertas);\\n2. Usa source_hash para omitir sin cambios;\\n3. Publica en Feishu con --sink feishu-whiteboard --token <TOKEN> o programa con --mode watch / --mode schedule --emit-cron.',
    pipe_cta: 'Copiar instrucción Zero-MCP Skill',
    pipe_skill_prompt: 'Lee ~/.diagram-atlas/skills/diagram-atlas/SKILL.md y sigue sus reglas 5 Domain × 4 Structure × 7 Style y compatibilidad Feishu.',
    crumb_home: 'Inicio', crumb_studio: 'Estudio', btn_back: '← Volver',
    btn_fit: 'Ajustar', btn_100: '1:1', btn_180: '180%', btn_dl: 'Descargar SVG',
    drawer_collapse: 'Ocultar Agent', drawer_expand: 'Mostrar Agent',
    agent_h4: 'Design System en vivo y Agent',
    topic_ph: 'Opcional: ruta del doc o tema',
    btn_copy_prompt: 'Copiar Prompt Completo', btn_copy_path: 'Copiar ruta',
    related_h3: 'Relacionados por Dominio / Estructura', toast: 'Copiado al portapapeles',
    prompt_topic_default: '[Pega aquí la ruta, datos o descripción]',
    sc_exec: 'Informe Ejecutivo', sc_arch: 'Revisión Arquitectura', sc_postmortem: 'Postmortem P0', sc_bp: 'Finanzas / BP',
    sc_presales: 'Preventa B2B', sc_content: 'Infografía / Editorial', sc_paper: 'Suite Académica (24)',
    sc_bigtech: 'Laboratorios Big-Tech (5)', sc_onboarding: 'Onboarding',
    role_cto_n: 'CTO / Arquitecto', role_cto_d: 'Evolución, límites, amenazas y linaje',
    role_ceo_n: 'CEO / Fundador', role_ceo_d: 'Estrategia, flywheel, ARR, P&L y runway',
    role_pm_n: 'Product Manager', role_pm_d: 'Problemas, embudo, blueprint, OST y viaje',
    role_ai_n: 'Ingeniero IA / ML', role_ai_d: 'Train/infer, Multi-Agent × MCP y evals',
    role_sre_n: 'SWE / SRE', role_sre_d: 'Espacio-tiempo, Quorum, flamegraph y OTel',
    role_biz_n: 'GTM / Preventa', role_biz_d: 'Wardley Map, TAM/GTM y MEDDPICC',
    role_mgmt_n: 'HR / Manager', role_mgmt_d: 'Calibración, topologías de equipo y VSM',
    role_paper_n: 'Investigador', role_paper_d: '24 figuras Okabe-Ito: IA, Sistemas, Survey y Causal',
    b1_1:'#001 Casa Estratégica', b1_2:'#119 Puente ARR', b1_3:'#174 Sankey P&L', b1_4:'#183 Cap Table',
    b2_1:'#002 Panorama', b2_2:'#168 Multi-Agent', b2_3:'#196 Árbol Ataque', b2_4:'#165 OTel Trace',
    b3_1:'#206 Método', b3_2:'#218 Radar', b3_3:'#225 Taxonomía', b3_4:'#228 Forest Plot',
    end_cta_title:'¿Listo para elegir un esqueleto y crear tu diagrama?', end_cta_studio:'Ver los 146 diagramas →', end_cta_pipe:'Instalar Skill en 10s →', io_in_h3:'Entrada Markdown / Métricas', io_out_h3:'Salida SVG editable',
    btn_copy_png:'Copiar PNG', btn_share:'Compartir', footer_txt:'© 2026 DiagramAtlas · MIT License · 5 Domain × 4 Structure × 7 Style · 146 SVG S+A · Sin CDN externos',
  }},
}};

let curLang = 'zh';
function resolveLang(pref) {{
  if (pref && pref !== 'auto' && I18N[pref]) return pref;
  const list = (navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || 'en']);
  for (const raw of list) {{
    const l = String(raw || '').toLowerCase();
    if (l.startsWith('zh')) return 'zh';
    if (l.startsWith('ja')) return 'ja';
    if (l.startsWith('ko')) return 'ko';
    if (l.startsWith('es')) return 'es';
    if (l.startsWith('en')) return 'en';
  }}
  return 'en';
}}
function t(k) {{ return (I18N[curLang] && I18N[curLang][k]) || I18N.zh[k] || k; }}
function setLang(pref) {{
  localStorage.setItem('da-lang', pref);
  applyLang();
}}
function applyLang() {{
  const pref = localStorage.getItem('da-lang') || 'auto';
  curLang = resolveLang(pref);
  document.documentElement.lang = curLang === 'zh' ? 'zh-CN' : curLang;
  document.title = t('doc_title');
  const sel = document.getElementById('lang-sel');
  if (sel) sel.value = pref;
  const tt = document.getElementById('theme-toggle');
  if (tt) tt.title = t('theme_title');
  document.querySelectorAll('[data-i18n]').forEach(el => {{ el.textContent = t(el.dataset.i18n); }});
  document.querySelectorAll('[data-i18n-html]').forEach(el => {{ el.innerHTML = t(el.dataset.i18nHtml); }});
  document.querySelectorAll('[data-i18n-ph]').forEach(el => {{ el.placeholder = t(el.dataset.i18nPh); }});
  const d = document.getElementById('agent-drawer');
  const b = document.getElementById('drawer-btn');
  if (d && b) b.innerHTML = ico('sparkles') + ' ' + (d.classList.contains('collapsed') ? t('drawer_expand') : t('drawer_collapse'));
  const lsBox = document.getElementById('livesync-prompt-box');
  if (lsBox) lsBox.textContent = t('ls_prompt');
  renderHomeVisuals();
  renderNeed();
  renderRole();
  renderExplorer();
  if (document.getElementById('page-detail').classList.contains('active')) renderDetail(curDetailId);
}}

function itemTitle(x) {{ return curLang === 'zh' ? x.title : (x.title_en || x.title); }}
function ico(n) {{ return `<svg class="ico" aria-hidden="true"><use href="#i-${{n}}"/></svg>`; }}

function cardHtml(x) {{
  const bc = x.tier === 'S' ? 'badge-s' : 'badge-a';
  return `<div class="card" onclick="openModal(${{x.id}})" onmousemove="trackGlow(event,this)">
    <div class="thumb"><img loading="lazy" src="${{x.svg_url}}" alt="${{itemTitle(x)}}"/><span class="hover-pill" style="display:inline-flex;align-items:center;gap:4px">${{ico('sparkles')}}${{t('card_hover')}}</span></div>
    <div class="meta">
      <div class="row"><span>#${{String(x.id).padStart(3,'0')}} · ${{x.domain}}</span><span class="${{bc}}">${{x.tier}}-Tier · ${{x.style}}</span></div>
      <h3>${{itemTitle(x)}}</h3>
      <p>${{x.structure}} · ${{t('card_action')}}</p>
    </div>
  </div>`;
}}

function trackGlow(e, el) {{
  const r = el.getBoundingClientRect();
  el.style.setProperty('--mx', (e.clientX - r.left) + 'px');
  el.style.setProperty('--my', (e.clientY - r.top) + 'px');
}}

function applyTheme(t) {{
  if (t === 'light') {{
    document.documentElement.setAttribute('data-theme', 'light');
    document.getElementById('theme-toggle').innerHTML = ico('moon');
  }} else {{
    document.documentElement.removeAttribute('data-theme');
    document.getElementById('theme-toggle').innerHTML = ico('sun');
  }}
  localStorage.setItem('ds-theme', t);
}}
function toggleTheme() {{
  const isLight = document.documentElement.getAttribute('data-theme') === 'light';
  applyTheme(isLight ? 'dark' : 'light');
}}
applyTheme(localStorage.getItem('ds-theme') || 'light');

function renderHomeVisuals() {{
  const hf = document.getElementById('hero-floats');
  if (hf) {{
    const floats = [
      {{id: 1,   css: 'width:300px;top:14%;left:-40px;--rot:-8deg;animation-delay:0s'}},
      {{id: 2,   css: 'width:320px;top:18%;right:-50px;--rot:7deg;animation-delay:1.5s'}},
      {{id: 168, css: 'width:290px;bottom:8%;left:3%;--rot:5deg;animation-delay:2.6s'}},
      {{id: 206, css: 'width:310px;bottom:10%;right:2%;--rot:-6deg;animation-delay:0.8s'}},
    ];
    hf.innerHTML = floats.map(f => {{
      const x = BY_ID[f.id];
      return x ? `<div class="float-card" style="${{f.css}}"><img src="${{x.svg_url}}" alt=""/></div>` : '';
    }}).join('');
  }}

  const fillMosaic = (elId, ids) => {{
    const el = document.getElementById(elId);
    const activeId = ids[0];
    const renderM = (selId) => {{
      const cur = BY_ID[selId] || BY_ID[ids[0]];
      const thumbs = ids.map(id => {{
        const x = BY_ID[id];
        return x ? `<div class="mosaic-card ${{id===selId?'active':''}}" onclick="event.stopPropagation();window['__sel_${{elId}}'](${{x.id}})">
          <div class="mosaic-thumb"><img loading="lazy" src="${{x.svg_url}}" alt="${{itemTitle(x)}}"/></div>
          <div class="mosaic-cap" style="padding:6px 8px;font-size:10.5px">${{itemTitle(x).slice(0,12)}}<span>#${{String(x.id).padStart(3,'0')}}</span></div>
        </div>` : '';
      }}).join('');
      el.innerHTML = `<div class="feat-stage" onclick="openModal(${{cur.id}})"><img src="${{cur.svg_url}}" alt="${{itemTitle(cur)}}"/><span class="hover-pill" style="opacity:1;transform:none;display:inline-flex;align-items:center;gap:5px">${{ico('zoom')}}${{t('stage_hover')}}</span></div><div class="feat-strip">${{thumbs}}</div>`;
    }};
    window['__sel_' + elId] = renderM;
    renderM(activeId);
  }};
  fillMosaic('mosaic-biz',   [1, 119, 174, 183]);
  fillMosaic('mosaic-arch',  [2, 168, 196, 165]);
  fillMosaic('mosaic-paper', [206, 218, 225, 228]);
}}


let __studioHydrating = false;
function syncStudioUrl() {{
  if (__studioHydrating) return;
  const sp = document.getElementById('page-studio');
  if (!sp || !sp.classList.contains('active')) return;
  const activeTab = document.querySelector('.tab-btn.active')?.dataset?.tab || 'need';
  const ps = new URLSearchParams();
  ps.set('tab', activeTab);
  if (activeTab === 'need') {{
    ps.set('sc', curScenario);
    const nq = document.getElementById('need-q')?.value.trim();
    if (nq) ps.set('nq', nq);
  }} else if (activeTab === 'role') {{
    ps.set('role', curRole);
  }} else {{
    const q = document.getElementById('exp-q')?.value.trim(); if (q) ps.set('q', q);
    const dom = document.getElementById('exp-dom')?.value; if (dom && dom !== 'ALL') ps.set('dom', dom);
    const str = document.getElementById('exp-str')?.value; if (str && str !== 'ALL') ps.set('str', str);
    const sty = document.getElementById('exp-sty')?.value; if (sty && sty !== 'ALL') ps.set('sty', sty);
    const tier = document.getElementById('exp-tier')?.value; if (tier && tier !== 'ALL') ps.set('tier', tier);
  }}
  history.replaceState(null, '', '#/studio?' + ps.toString());
}}

function setStudioTab(tab) {{
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.toggle('active', b.dataset.tab === tab));
  document.querySelectorAll('.panel').forEach(p => p.classList.toggle('active', p.id === 'tab-' + tab));
  syncStudioUrl();
}}

function renderNeed() {{
  document.getElementById('scenario-chips').innerHTML = SCENARIOS.map(s =>
    `<button class="chip ${{s.id===curScenario?'active':''}}" style="display:inline-flex;align-items:center;gap:5px" onclick="curScenario='${{s.id}}';document.getElementById('need-q').value='';renderNeed()">${{s.id==='bigtech'?ico('building'):''}}${{t('sc_'+s.id) || s.name}}</button>`
  ).join('');
  const q = document.getElementById('need-q').value.trim().toLowerCase();
  let list = [];
  if (q) {{
    const terms = q.split(/\\s+/);
    list = ITEMS.filter(x => terms.every(t => (x.title+' '+(x.title_en||'')+' '+x.domain+' '+x.structure+' '+x.style+' '+x.tags.join(' ')+' '+x.use_when).toLowerCase().includes(t))).slice(0, 18);
  }} else {{
    const sc = SCENARIOS.find(s => s.id === curScenario) || SCENARIOS[0];
    list = sc.ids.map(id => BY_ID[id]).filter(Boolean);
  }}
  if (document.getElementById('tab-need')?.classList.contains('active')) modalList = list.map(x => x.id);
  document.getElementById('need-grid').innerHTML = list.map(cardHtml).join('') || `<p style="color:var(--muted)">${{t('need_empty')}}</p>`;
  syncStudioUrl();
}}

function renderRole() {{
  document.getElementById('role-cards').innerHTML = ROLES.map(r =>
    `<div class="role-card ${{r.id===curRole?'active':''}}" onclick="curRole='${{r.id}}';renderRole()"><h4>${{t('role_'+r.id+'_n') || r.name}}</h4><p>${{t('role_'+r.id+'_d') || r.desc}}</p></div>`
  ).join('');
  const role = ROLES.find(r => r.id === curRole) || ROLES[0];
  const list = role.ids.map(id => BY_ID[id]).filter(Boolean);
  if (document.getElementById('tab-role')?.classList.contains('active')) modalList = list.map(x => x.id);
  document.getElementById('role-grid').innerHTML = list.map(cardHtml).join('');
  syncStudioUrl();
}}

function renderExplorer() {{
  const q = document.getElementById('exp-q').value.trim().toLowerCase();
  const dom = document.getElementById('exp-dom').value;
  const str = document.getElementById('exp-str').value;
  const sty = document.getElementById('exp-sty').value;
  const tier = document.getElementById('exp-tier').value;
  const list = ITEMS.filter(x => (dom==='ALL'||x.domain===dom) && (str==='ALL'||x.structure===str) && (sty==='ALL'||x.style===sty) && (tier==='ALL'||x.tier===tier) && (!q || (x.id+' '+x.title+' '+(x.title_en||'')+' '+x.tags.join(' ')+' '+x.use_when).toLowerCase().includes(q)));
  if (document.getElementById('tab-explorer')?.classList.contains('active')) modalList = list.map(x => x.id);
  document.getElementById('exp-cnt').textContent = list.length;
  document.getElementById('exp-grid').innerHTML = list.map(cardHtml).join('');
  syncStudioUrl();
}}

const SVG_CACHE = {{}};
const THEME_PALETTES = {{
  anthropic: {{
    card:'#FFFDF9', canvas:'#FAF7F2', surface:'#F3ECE2', border:'#DDD2C4', muted:'#78716C', ink2:'#44403C', ink:'#292524',
    blue:'#C96442', blueTint:'#F5EAE4', green:'#57534E', greenTint:'#F3EFEA', red:'#B4532A', redTint:'#FAEEE8',
    amber:'#9A6324', amberTint:'#F8F1E7', purple:'#7C5C4A', purpleTint:'#F2ECE6',
  }},
  apple: {{
    card:'#FFFFFF', canvas:'#F5F5F7', surface:'#ECECEF', border:'#D2D2D7', muted:'#6E6E73', ink2:'#2C2C2E', ink:'#1D1D1F',
    blue:'#0071E3', blueTint:'#E8F2FC', green:'#248A3D', greenTint:'#EAF7EE', red:'#D70015', redTint:'#FDECEC',
    amber:'#B25000', amberTint:'#FFF3E6', purple:'#5E5CE6', purpleTint:'#EFEFFD',
    font:"-apple-system,'SF Pro Display','PingFang SC','Helvetica Neue',sans-serif", uniformRadius:14, strokeWidth:'1px',
  }},
  academic: {{
    card:'#FFFFFF', canvas:'#FFFFFF', surface:'#F8FAFC', border:'#CBD5E1', muted:'#64748B', ink2:'#334155', ink:'#1E293B',
    blue:'#0072B2', blueTint:'#EFF6FF', green:'#009E73', greenTint:'#ECFDF5', red:'#D55E00', redTint:'#FFF7ED',
    amber:'#E69F00', amberTint:'#FEFCE8', purple:'#CC79A7', purpleTint:'#FDF2F8',
  }},
  editorial: {{
    card:'#FDFBF5', canvas:'#FBF7EE', surface:'#F3EDE0', border:'#C7BFA9', muted:'#57534E', ink2:'#292524', ink:'#111827',
    blue:'#991B1B', blueTint:'#F7ECE9', green:'#1F4E5F', greenTint:'#EBF2F4', red:'#991B1B', redTint:'#F9ECEC',
    amber:'#854D0E', amberTint:'#F8F2E4', purple:'#57534E', purpleTint:'#F2EFEA',
    font:"Georgia,'Songti SC','Noto Serif SC','Times New Roman',serif", sharpCorners:true, hairline:true,
  }},
  sketch: {{
    card:'#FFFDF8', canvas:'#FFFDF4', surface:'#FBF6E8', border:'#475569', muted:'#64748B', ink2:'#334155', ink:'#1F2937',
    blue:'#2563EB', blueTint:'#DBEAFE', green:'#059669', greenTint:'#D1FAE5', red:'#DC2626', redTint:'#FEE2E2',
    amber:'#D97706', amberTint:'#FEF3C7', purple:'#7C3AED', purpleTint:'#EDE9FE',
    font:"'Chalkboard SE','Comic Neue','Marker Felt','PingFang SC',cursive,sans-serif", sketchStroke:true, sketchWobble:true,
  }},
}};
let curBlobUrl = null;
let curThemedSvg = '';

function hexToHsl(hex) {{
  const r = parseInt(hex.slice(1,3),16)/255, g = parseInt(hex.slice(3,5),16)/255, b = parseInt(hex.slice(5,7),16)/255;
  const max = Math.max(r,g,b), min = Math.min(r,g,b), l = (max+min)/2;
  let h = 0, s = 0;
  if (max !== min) {{
    const d = max - min;
    s = l > 0.5 ? d / (2 - max - min) : d / (max + min);
    switch (max) {{
      case r: h = (g - b) / d + (g < b ? 6 : 0); break;
      case g: h = (b - r) / d + 2; break;
      case b: h = (r - g) / d + 4; break;
    }}
    h *= 60;
  }}
  return [h, s, l];
}}

function mapHexSemantic(hex, p) {{
  const u = hex.toUpperCase();
  if (u === '#FFFFFF' || u === '#FEFEFE') return p.card;
  if (u === '#F8FAFC' || u === '#FAFAF9' || u === '#FAFAFA') return p.canvas;
  if (u === '#F1F5F9' || u === '#F3F4F6' || u === '#F4F4F5' || u === '#F5F5F4') return p.surface;
  if (u === '#E2E8F0' || u === '#CBD5E1' || u === '#E5E7EB' || u === '#D1D5DB' || u === '#D4D4D8') return p.border;
  if (u === '#94A3B8' || u === '#64748B' || u === '#9CA3AF' || u === '#6B7280') return p.muted;
  if (u === '#475569' || u === '#334155' || u === '#374151' || u === '#4B5563') return p.ink2;
  if (u === '#1E293B' || u === '#0F172A' || u === '#111827' || u === '#020617') return p.ink;
  const [h, s, l] = hexToHsl(u);
  if (s <= 0.28) {{
    if (l >= 0.95) return p.canvas;
    if (l >= 0.88) return p.surface;
    if (l >= 0.68) return p.border;
    if (l >= 0.32) return p.muted;
    if (l >= 0.16) return p.ink2;
    return p.ink;
  }}
  if (l < 0.14) return p.ink;
  if (l < 0.22) return p.ink2;
  if (l >= 0.96) return p.canvas;
  let hue = 'blue';
  if (h < 22 || h >= 330) hue = 'red';
  else if (h < 75) hue = 'amber';
  else if (h < 195) hue = 'green';
  else if (h < 258) hue = 'blue';
  else hue = 'purple';
  return l >= 0.68 ? p[hue + 'Tint'] : p[hue];
}}

function rethemeSvg(raw, theme) {{
  const p = THEME_PALETTES[theme];
  if (!p) return raw;
  let out = raw.replace(/#[0-9a-fA-F]{{6}}\\b/g, m => mapHexSemantic(m, p));
  if (p.sharpCorners) {{
    out = out.replace(/<rect\\b([^>]*?)(\\s*\\/?)>/gi, (all, attrs, close) => {{
      const a = attrs.replace(/\\s+(rx|ry)=["'][^"']*["']/gi, '');
      return `<rect${{a}} rx="0" ry="0"${{close}}>`;
    }});
  }} else if (typeof p.uniformRadius === 'number') {{
    out = out.replace(/<rect\\b([^>]*?)(\\s*\\/?)>/gi, (all, attrs, close) => {{
      const a = attrs.replace(/\\s+(rx|ry)=["'][^"']*["']/gi, '');
      return `<rect${{a}} rx="${{p.uniformRadius}}" ry="${{p.uniformRadius}}"${{close}}>`;
    }});
  }}
  const css = [];
  if (p.font) css.push(`text,tspan{{font-family:${{p.font}} !important;}}`);
  if (p.sketchStroke) css.push(`rect,path,line,polygon,circle,ellipse{{stroke-linecap:round;stroke-linejoin:round;}} rect[stroke],path[stroke],line[stroke]{{stroke-width:1.85px;}}`);
  if (p.hairline) css.push(`rect[stroke],path[stroke],line[stroke]{{stroke-width:0.9px;}}`);
  if (p.strokeWidth) css.push(`rect[stroke],path[stroke],line[stroke]{{stroke-width:${{p.strokeWidth}};}}`);
  let inject = '';
  if (p.sketchWobble) {{
    inject += `<defs><filter id="da-sketch" filterUnits="userSpaceOnUse" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.6" xChannelSelector="R" yChannelSelector="G"/></filter></defs>`;
    css.push(`rect,path,line,polygon,circle,ellipse{{filter:url(#da-sketch);}}`);
  }}
  if (css.length) inject += `<style>${{css.join('')}}</style>`;
  if (inject) {{
    out = out.replace(/(<svg\\b[^>]*>)/i, `$1${{inject}}`);
  }}
  return out;
}}

async function applyLiveSvgTheme() {{
  const x = BY_ID[curDetailId];
  if (!x) return;
  const img = document.getElementById('d-img');
  if (curTheme === 'default') {{
    curThemedSvg = '';
    if (curBlobUrl) {{ URL.revokeObjectURL(curBlobUrl); curBlobUrl = null; }}
    img.src = x.svg_url;
    return;
  }}
  if (!SVG_CACHE[x.id]) {{
    const res = await fetch(x.svg_url);
    SVG_CACHE[x.id] = await res.text();
  }}
  const themed = rethemeSvg(SVG_CACHE[x.id], curTheme);
  curThemedSvg = themed;
  if (curBlobUrl) URL.revokeObjectURL(curBlobUrl);
  curBlobUrl = URL.createObjectURL(new Blob([themed], {{type: 'image/svg+xml;charset=utf-8'}}));
  img.src = curBlobUrl;
}}

async function downloadCurrentSvg() {{
  const x = BY_ID[curDetailId];
  if (!x) return;
  let txt = curThemedSvg;
  if (!txt) {{
    if (!SVG_CACHE[x.id]) SVG_CACHE[x.id] = await (await fetch(x.svg_url)).text();
    txt = SVG_CACHE[x.id];
  }}
  txt = txt.replace(/<defs><filter id="da-sketch">[\\s\\S]*?<\\/filter><\\/defs>/gi, '').replace(/filter:url\\(#da-sketch\\);?/gi, '');
  const url = URL.createObjectURL(new Blob([txt], {{type: 'image/svg+xml;charset=utf-8'}}));
  const a = document.createElement('a');
  a.href = url;
  a.download = `${{String(x.id).padStart(3,'0')}}-${{curTheme}}.svg`;
  a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}}

function isThemeSupported(x, themeKey) {{
  if (!x) return true;
  if (x.style === 'dark-cockpit' && themeKey !== 'default') return false;
  return true;
}}

function renderDsPicker() {{
  const cur = BY_ID[curDetailId];
  document.getElementById('ds-picker').innerHTML = DS_THEMES.map(t => {{
    const dis = !isThemeSupported(cur, t.k);
    const lbl = curLang === 'zh' ? t.zh : t.en;
    if (dis) {{
      const tip = curLang === 'zh' ? '深色座舱图仅支持默认暗色主题' : 'Dark cockpit diagram keeps its native dark theme';
      return `<button class="chip" disabled title="${{tip}}" style="padding:5px 10px;font-size:11px;opacity:0.42;cursor:not-allowed">${{lbl}}</button>`;
    }}
    return `<button class="chip ${{t.k===curTheme?'active':''}}" style="padding:5px 10px;font-size:11px" onclick="curTheme='${{t.k}}';renderDsPicker();applyLiveSvgTheme();updateAgentPrompt()">${{lbl}}</button>`;
  }}).join('');
}}

function updateAgentPrompt() {{
  const x = BY_ID[curDetailId];
  if (!x) return;
  const topic = document.getElementById('agent-topic').value.trim() || t('prompt_topic_default');
  const prompt = curLang === 'zh' ? [
    `/diagram-atlas 请按以下规格生成图谱：`,
    `1. Skill 规范：~/.diagram-atlas/skills/diagram-atlas/SKILL.md`,
    `2. 参考骨架：~/.diagram-atlas/${{x.source}}  （#${{String(x.id).padStart(3,'0')}} · ${{x.domain}} · ${{x.structure}}）`,
    `3. 我的内容：${{topic}}`,
    `4. 设计系统：${{curTheme}}（通过 ~/.diagram-atlas/pipeline/run_pipeline.py --theme ${{curTheme}} 或 design_tokens.py 换肤）`,
    `5. 输出语言：中文（图内标题与节点文案使用简体中文）`,
    `6. 输出要求：100% 飞书白板兼容纯净 SVG（禁 opacity 与禁用标签，<polygon> 箭头），并用 ~/.diagram-atlas/scripts/svg_qa_check.py 校验 0 告警。`,
  ].join('\\n') : [
    `/diagram-atlas Generate a diagram with the following spec:`,
    `1. Skill: ~/.diagram-atlas/skills/diagram-atlas/SKILL.md`,
    `2. Skeleton: ~/.diagram-atlas/${{x.source}}  (#${{String(x.id).padStart(3,'0')}} · ${{x.domain}} · ${{x.structure}})`,
    `3. Input: ${{topic}}`,
    `4. Design System: ${{curTheme}} (re-theme via ~/.diagram-atlas/pipeline/run_pipeline.py --theme ${{curTheme}} or design_tokens.py)`,
    `5. Target Language: ${{curLang}} (write all diagram labels/titles in ${{curLang}})`,
    `6. Output: 100% clean editable SVG (no opacity, no forbidden tags, <polygon> arrows). Validate with ~/.diagram-atlas/scripts/svg_qa_check.py (0 warnings).`,
  ].join('\\n');
  document.getElementById('agent-prompt').value = prompt;
}}

let curZoom = 1.0;
let zoomMode = 'fit';
let curDetailId = 1;

function applyZoom() {{
  const img = document.getElementById('d-img');
  const vp = document.getElementById('d-viewport');
  const lbl = document.getElementById('z-read');
  const x = BY_ID[curDetailId];
  const baseW = (x && x.w) ? x.w : (img.naturalWidth > 400 ? img.naturalWidth : 1440);
  const baseH = (x && x.h) ? x.h : (img.naturalHeight > 300 ? img.naturalHeight : 860);
  const availW = Math.max(480, vp.clientWidth - 40);
  const availH = Math.max(360, vp.clientHeight - 40);
  if (zoomMode === 'fit') {{
    const ratio = Math.min(availW / baseW, availH / baseH);
    curZoom = Math.max(0.25, Math.min(2.5, ratio));
    img.style.width = Math.round(baseW * curZoom) + 'px';
    lbl.textContent = 'Fit ' + Math.round(curZoom * 100) + '%';
  }} else {{
    const refW = Math.max(baseW, availW);
    img.style.width = Math.round(refW * curZoom) + 'px';
    lbl.textContent = Math.round(curZoom * 100) + '%';
  }}
}}
function setZoomMode(m) {{ zoomMode = m; applyZoom(); }}
function setZoomAbs(z) {{ zoomMode = 'abs'; curZoom = Math.max(0.25, Math.min(4.0, z)); applyZoom(); }}
function stepZoom(delta) {{ zoomMode = 'abs'; curZoom = Math.max(0.25, Math.min(4.0, curZoom + delta)); applyZoom(); }}
function toggleDrawer() {{
  const d = document.getElementById('agent-drawer');
  const b = document.getElementById('drawer-btn');
  const collapsed = d.classList.toggle('collapsed');
  b.innerHTML = ico('sparkles') + ' ' + (collapsed ? t('drawer_expand') : t('drawer_collapse'));
  if (zoomMode === 'fit') setTimeout(applyZoom, 30);
}}

(function bindPanZoom() {{
  const vp = document.getElementById('d-viewport');
  let down = false, sx = 0, sy = 0, sl = 0, st = 0;
  vp.addEventListener('mousedown', e => {{
    down = true; vp.classList.add('dragging');
    sx = e.clientX; sy = e.clientY; sl = vp.scrollLeft; st = vp.scrollTop;
  }});
  window.addEventListener('mousemove', e => {{
    if (!down) return;
    vp.scrollLeft = sl - (e.clientX - sx);
    vp.scrollTop = st - (e.clientY - sy);
  }});
  window.addEventListener('mouseup', () => {{ down = false; vp.classList.remove('dragging'); }});
}})();

function openModal(id) {{
  location.hash = '#/diagram/' + id;
}}

function renderDetail(id) {{
  const x = BY_ID[id] || ITEMS[0];
  curDetailId = x.id;
  curModalId = x.id;
  curSource = x.source;
  if (!isThemeSupported(x, curTheme)) curTheme = 'default';
  const domEnc = encodeURIComponent(x.domain);
  document.getElementById('d-crumbs').innerHTML =
    `<a href="#/">${{t('crumb_home')}}</a> <span>/</span> <a href="#/studio">${{t('crumb_studio')}}</a> <span>/</span> <a href="#/studio?tab=explorer&dom=${{domEnc}}">${{x.domain}}</a> <span>/</span> <strong style="color:var(--ink)">#${{String(x.id).padStart(3,'0')}} · ${{itemTitle(x)}}</strong>`;
  document.getElementById('d-title').textContent = `#${{String(x.id).padStart(3,'0')}} · ${{itemTitle(x)}}`;
  document.getElementById('d-meta').textContent = `${{x.domain}} · ${{x.structure}} · ${{x.style}} · ${{x.tier}}-Tier`;
  const img = document.getElementById('d-img');
  zoomMode = 'fit';
  img.onload = () => applyZoom();
  renderDsPicker();
  applyLiveSvgTheme();
  updateAgentPrompt();
  const rel = ITEMS.filter(r => r.id !== x.id && (r.domain === x.domain || r.structure === x.structure)).slice(0, 4);
  document.getElementById('related-grid').innerHTML = rel.map(cardHtml).join('');
  window.scrollTo({{top: 0, behavior: 'smooth'}});
}}

function stepDetail(delta) {{
  const pool = modalList.length ? modalList : ITEMS.map(x => x.id);
  const idx = Math.max(0, pool.indexOf(curDetailId));
  openModal(pool[(idx + delta + pool.length) % pool.length]);
}}
function goBack() {{
  if (history.length > 1) history.back();
  else location.hash = '#/studio';
}}
async function copyText(txt) {{
  let ok = false;
  try {{
    if (navigator.clipboard && navigator.clipboard.writeText) {{
      await navigator.clipboard.writeText(txt);
      ok = true;
    }}
  }} catch (e) {{}}
  if (!ok) {{
    try {{
      const ta = document.createElement('textarea');
      ta.value = txt; ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      ok = document.execCommand('copy');
      document.body.removeChild(ta);
    }} catch (e) {{}}
  }}
  if (ok) {{
    const el = document.getElementById('toast');
    el.style.display = 'block';
    setTimeout(() => el.style.display = 'none', 1500);
  }}
}}

function handleRoute() {{
  const raw = location.hash || '#/';
  if (raw.startsWith('#/diagram/')) {{
    const [pathPart, qPart] = raw.split('?');
    const id = parseInt(pathPart.split('/')[2], 10);
    if (qPart) {{
      const p = new URLSearchParams(qPart);
      if (p.get('t')) curTheme = p.get('t');
      if (p.get('l') && I18N[p.get('l')]) {{ curLang = p.get('l'); localStorage.setItem('da-lang', curLang); }}
    }}
    showPage('detail');
    renderDetail(id);
    return;
  }}
  if (raw === '#scene-compare' || raw === '#scene-biz' || raw === '#scene-arch' || raw === '#scene-paper') {{
    showPage('home');
    setTimeout(() => document.querySelector(raw)?.scrollIntoView({{behavior:'smooth'}}), 40);
    return;
  }}
  if (raw.startsWith('#/studio')) {{
    showPage('studio');
    const qStr = raw.split('?')[1] || '';
    const params = new URLSearchParams(qStr);
    __studioHydrating = true;
    const reqTab = params.get('tab') || (params.get('q') || params.get('dom') || params.get('str') || params.get('sty') || params.get('tier') ? 'explorer' : (params.get('role') ? 'role' : 'need'));
    setStudioTab(reqTab);
    if (params.get('sc')) curScenario = params.get('sc');
    if (params.get('nq')) document.getElementById('need-q').value = params.get('nq');
    if (params.get('role')) curRole = params.get('role');
    if (params.get('q')) document.getElementById('exp-q').value = params.get('q');
    if (params.get('dom')) document.getElementById('exp-dom').value = params.get('dom');
    if (params.get('str')) document.getElementById('exp-str').value = params.get('str');
    if (params.get('sty')) document.getElementById('exp-sty').value = params.get('sty');
    if (params.get('tier')) document.getElementById('exp-tier').value = params.get('tier');
    renderNeed(); renderRole(); renderExplorer();
    __studioHydrating = false;
  }} else if (raw.startsWith('#/pipeline')) {{
    showPage('pipeline');
  }} else {{
    showPage('home');
    window.scrollTo({{top: 0, behavior: 'smooth'}});
  }}
}}

function showPage(name) {{
  document.documentElement.classList.toggle('home-snap', name === 'home');
  document.querySelectorAll('.page').forEach(p => p.classList.toggle('active', p.id === 'page-' + name));
  document.querySelectorAll('.nav-link').forEach(a => a.classList.toggle('active', a.id === 'nav-' + (name === 'detail' ? 'studio' : name)));
}}

window.addEventListener('hashchange', handleRoute);
document.addEventListener('keydown', e => {{
  if (!document.getElementById('page-detail').classList.contains('active')) return;
  if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
  if (e.key === 'Escape') goBack();
  if (e.key === 'ArrowRight') stepDetail(1);
  if (e.key === 'ArrowLeft') stepDetail(-1);
}});



let __expTimer = null;
function debouncedExplorer() {{ clearTimeout(__expTimer); __expTimer = setTimeout(renderExplorer, 120); }}

async function svgToPngBlob(svgStr, scale = 2) {{
  const blob = new Blob([svgStr], {{type: 'image/svg+xml;charset=utf-8'}});
  const url = URL.createObjectURL(blob);
  const img = new Image();
  await new Promise((res, rej) => {{ img.onload = res; img.onerror = rej; img.src = url; }});
  const mVb = svgStr.match(/viewBox=["']\\s*[-\\d.]+\\s+[-\\d.]+\\s+([\\d.]+)\\s+([\\d.]+)/i);
  const w = mVb ? Math.round(parseFloat(mVb[1])) : (img.naturalWidth || 1200);
  const h = mVb ? Math.round(parseFloat(mVb[2])) : (img.naturalHeight || 720);
  const c = document.createElement('canvas');
  c.width = w * scale; c.height = h * scale;
  const ctx = c.getContext('2d');
  ctx.fillStyle = '#FFFFFF'; ctx.fillRect(0, 0, c.width, c.height);
  ctx.drawImage(img, 0, 0, c.width, c.height);
  URL.revokeObjectURL(url);
  return await new Promise(res => c.toBlob(res, 'image/png'));
}}
async function svgToPngDownload(svgStr, filename, scale = 2) {{
  const b = await svgToPngBlob(svgStr, scale);
  if (!b) return;
  const pu = URL.createObjectURL(b);
  const a = document.createElement('a'); a.href = pu; a.download = filename; a.click();
  setTimeout(() => URL.revokeObjectURL(pu), 1000);
}}
async function copyCurrentPng() {{
  const x = BY_ID[curDetailId]; if (!x) return;
  let txt = curThemedSvg;
  if (!txt) {{
    if (!SVG_CACHE[x.id]) SVG_CACHE[x.id] = await (await fetch(x.svg_url)).text();
    txt = SVG_CACHE[x.id];
  }}
  const b = await svgToPngBlob(txt, 2);
  if (!b) return;
  try {{
    if (navigator.clipboard && window.ClipboardItem) {{
      await navigator.clipboard.write([new ClipboardItem({{'image/png': b}})]);
      const el = document.getElementById('toast');
      el.style.display = 'block';
      setTimeout(() => el.style.display = 'none', 1500);
      return;
    }}
  }} catch (e) {{}}
  const pu = URL.createObjectURL(b);
  const a = document.createElement('a'); a.href = pu; a.download = `${{String(x.id).padStart(3,'0')}}-${{curTheme}}.png`; a.click();
  setTimeout(() => URL.revokeObjectURL(pu), 1000);
}}

async function downloadCurrentPng() {{
  const x = BY_ID[curDetailId]; if (!x) return;
  let txt = curThemedSvg;
  if (!txt) {{
    if (!SVG_CACHE[x.id]) SVG_CACHE[x.id] = await (await fetch(x.svg_url)).text();
    txt = SVG_CACHE[x.id];
  }}
  await svgToPngDownload(txt, `${{String(x.id).padStart(3,'0')}}-${{curTheme}}.png`, 2);
}}

function copyDetailShareLink() {{
  const u = `${{location.origin}}${{location.pathname}}#/diagram/${{curDetailId}}?t=${{encodeURIComponent(curTheme)}}&l=${{encodeURIComponent(curLang)}}`;
  copyText(u);
}}


function heroSearch() {{
  const q = (document.getElementById('hero-q')?.value || '').trim();
  location.hash = q ? ('#/studio?tab=explorer&q=' + encodeURIComponent(q)) : '#/studio';
}}
function toggleHeroInstall() {{
  const el = document.getElementById('hero-install');
  if (el) el.style.display = el.style.display === 'none' ? 'block' : 'none';
}}

applyLang();
handleRoute();

(function bindScreenRail() {{
  const dots = document.querySelectorAll('.rail-dot');
  const secs = ['scene-hero','scene-compare','scene-biz','scene-arch','scene-paper'].map(id => document.getElementById(id)).filter(Boolean);
  if (!dots.length || !secs.length || typeof IntersectionObserver === 'undefined') return;
  const io = new IntersectionObserver(entries => {{
    entries.forEach(en => {{
      if (en.isIntersecting) {{
        dots.forEach(d => d.classList.toggle('active', d.dataset.sec === en.target.id));
      }}
    }});
  }}, {{ threshold: 0.45 }});
  secs.forEach(s => io.observe(s));
}})();
</script>
</body>
</html>"""

    (DOCS / "index.html").write_text(html, encoding="utf-8")
    print(f"WROTE {DOCS / 'index.html'} ({len(html):,} bytes), {len(items)} SVGs in {SVGS_DIR}")


if __name__ == "__main__":
    main()
