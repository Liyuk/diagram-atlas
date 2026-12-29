#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""3-Stage End-to-End Diagram Pipeline (Zero-Dependency Python):

  Stage 1 · Input (--mode once | watch | schedule)
      Reads Markdown (.md), CSV (.csv), JSON (.json), or a Git/source directory.
      Computes deterministic source_hash and compares with board_state.json
      for idempotent Live Sync (skips unchanged runs unless --force).

  Stage 2 · Understand + Sanitize + Canonical DiagramIR -> 100% Feishu SVG
      - Extracts title, layered groups, nodes (with stable node_id), edges, KPIs.
      - Redacts emails, phone numbers, AK/SK secrets, and custom --redact terms.
      - Emits Design System v2 SVG (1520x796, #FAFAF9 canvas, #0F172A header,
        4px left-accent cards, connected orthogonal arrows, <polygon> arrowheads,
        zero forbidden tags/opacity).
      - Hard-gates every output SVG with scripts/svg_qa_check.lint_one().

  Stage 3 · Pluggable Output Sinks (--sink svg-file | feishu-whiteboard | feishu-doc | cmd)
      - svg-file: writes ir.json, diagram.svg, board_state.json, report.json.
      - feishu-whiteboard: stages SVG to /tmp/ and pushes via lark-cli whiteboard +update.
      - feishu-doc: emits Feishu XML block (and optionally appends to --doc <id>).
      - cmd: pipes {ir} and {svg} paths to any external CLI / MCP bridge command.
"""
import argparse
import csv
import hashlib
import json
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from design_tokens import TOKENS as T, ACADEMIC_TOKENS as A, LAB_TOKENS as LAB
from scripts import svg_qa_check

FONT = "PingFang SC, -apple-system, BlinkMacSystemFont, Helvetica Neue, sans-serif"

THEME_KEYS = ("default", "anthropic", "apple", "openai", "deepmind", "meta", "academic")


def get_theme_pack(theme: str) -> dict:
    if theme == "anthropic":
        c = LAB["anthropic"]
        return {
            "canvas": c["bg"], "surface": c["card"], "border": c["border"], "border_strong": c["border"],
            "ink": c["ink"], "ink_secondary": c["muted"], "ink_muted": c["muted"],
            "header_bg": c["bg"], "header_ink": c["ink"], "header_sub": c["muted"],
            "badge_bg": c["tint"], "badge_bdr": c["accent"], "badge_ink": c["accent"],
            "dark_header": False, "card_rx": 14,
            "layers": [(c["accent"], c["tint"]), ("#78716C", "#FFFFFF"), (c["accent"], c["tint"]), ("#57534E", "#FFFFFF")],
        }
    if theme == "apple":
        c = LAB["apple"]
        return {
            "canvas": c["bg"], "surface": c["card"], "border": c["border"], "border_strong": c["border"],
            "ink": c["ink"], "ink_secondary": c["muted"], "ink_muted": c["muted"],
            "header_bg": c["bg"], "header_ink": c["ink"], "header_sub": c["muted"],
            "badge_bg": c["tint"], "badge_bdr": c["accent"], "badge_ink": c["accent"],
            "dark_header": False, "card_rx": 18,
            "layers": [(c["accent"], "#FFFFFF"), ("#30D158", "#FFFFFF"), ("#5E5CE6", "#FFFFFF"), ("#FF9F0A", "#FFFFFF")],
        }
    if theme == "openai":
        c = LAB["openai"]
        return {
            "canvas": c["bg"], "surface": c["card"], "border": c["border"], "border_strong": "#D1D5DB",
            "ink": c["ink"], "ink_secondary": c["muted"], "ink_muted": c["muted"],
            "header_bg": c["bg"], "header_ink": c["ink"], "header_sub": c["muted"],
            "badge_bg": c["tint"], "badge_bdr": c["accent"], "badge_ink": c["accent"],
            "dark_header": False, "card_rx": 12,
            "layers": [(c["accent"], c["tint"]), ("#111827", "#FFFFFF"), (c["accent"], c["tint"]), ("#374151", "#FFFFFF")],
        }
    if theme == "deepmind":
        c = LAB["deepmind"]
        return {
            "canvas": c["bg"], "surface": c["card"], "border": c["border"], "border_strong": c["border"],
            "ink": c["ink"], "ink_secondary": c["muted"], "ink_muted": c["muted"],
            "header_bg": c["bg"], "header_ink": c["ink"], "header_sub": c["muted"],
            "badge_bg": "#EFF6FF", "badge_bdr": c["enc"], "badge_ink": c["enc"],
            "dark_header": False, "card_rx": 14,
            "layers": [(c["enc"], "#EFF6FF"), (c["dyn"], "#F3F0FF"), (c["env"], "#ECFDF5"), ("#2563EB", "#EEF2FF")],
        }
    if theme == "meta":
        c = LAB["meta"]
        return {
            "canvas": c["bg"], "surface": c["card"], "border": c["border"], "border_strong": c["border"],
            "ink": c["ink"], "ink_secondary": c["muted"], "ink_muted": c["muted"],
            "header_bg": c["bg"], "header_ink": c["ink"], "header_sub": c["muted"],
            "badge_bg": c["tint"], "badge_bdr": c["blue"], "badge_ink": c["blue"],
            "dark_header": False, "card_rx": 10,
            "layers": [(c["blue"], "#EBF2FF"), (c["orange"], "#FFF1EE"), ("#0F766E", "#F0FDFA"), ("#334155", "#F1F5F9")],
        }
    if theme == "academic":
        return {
            "canvas": A["canvas"], "surface": A["surface"], "border": A["border"], "border_strong": A["axis"],
            "ink": A["ink"], "ink_secondary": A["ink_secondary"], "ink_muted": A["ink_muted"],
            "header_bg": A["canvas"], "header_ink": A["ink"], "header_sub": A["ink_muted"],
            "badge_bg": A["blue"]["bg"], "badge_bdr": A["blue"]["fg"], "badge_ink": A["blue"]["fg"],
            "dark_header": False, "card_rx": 5,
            "layers": [(A["blue"]["fg"], A["blue"]["bg"]), (A["green"]["fg"], A["green"]["bg"]), (A["vermilion"]["fg"], A["vermilion"]["bg"]), (A["amber"]["fg"], A["amber"]["bg"])],
        }
    return {
        "canvas": T["canvas"], "surface": T["surface"], "border": T["border"], "border_strong": T["border_strong"],
        "ink": T["ink"], "ink_secondary": T["ink_secondary"], "ink_muted": T["ink_muted"],
        "header_bg": T["slate"], "header_ink": "#FFFFFF", "header_sub": "#CBD5E1",
        "badge_bg": "#1E293B", "badge_bdr": "#475569", "badge_ink": "#93C5FD",
        "dark_header": True, "card_rx": 10,
        "layers": [
            (T["indigo"]["fg"], T["indigo"]["bg"]),
            (T["teal"]["fg"], T["teal"]["bg"]),
            (T["plum"]["fg"], T["plum"]["bg"]),
            (T["amber"]["fg"], T["amber"]["bg"]),
        ],
    }

RE_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
RE_PHONE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")
RE_AK = re.compile(r"\b(?:AKIA|ASIA|LTAI)[0-9A-Z]{12,24}\b")
RE_SK = re.compile(r"\b(?:sk-[A-Za-z0-9_-]{16,})\b")
RE_GHP = re.compile(r"\b(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")
RE_BEARER = re.compile(r"\bBearer\s+[A-Za-z0-9._-]{16,}\b")
RE_PRIVKEY = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")
RE_KV_SECRET = re.compile(r"(?i)\b(?:password|passwd|api_secret|client_secret)\s*[:=]\s*\S+")


def esc(s: str) -> str:
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def sanitize(text: str, extra_redact: list[str]) -> tuple[str, int]:
    count = 0
    for pat, repl in [
        (RE_EMAIL, "[REDACTED_EMAIL]"),
        (RE_PHONE, "[REDACTED_PHONE]"),
        (RE_AK, "[REDACTED_KEY]"),
        (RE_SK, "[REDACTED_SECRET]"),
        (RE_GHP, "[REDACTED_GHP]"),
        (RE_BEARER, "Bearer [REDACTED_TOKEN]"),
        (RE_PRIVKEY, "[REDACTED_PRIVATE_KEY]"),
        (RE_KV_SECRET, "[REDACTED_KV_SECRET]"),
    ]:
        text, n = pat.subn(repl, text)
        count += n
    for term in extra_redact:
        t = term.strip()
        if t and t in text:
            count += text.count(t)
            text = text.replace(t, "[REDACTED]")
    return text, count


def slug_id(prefix: str, text: str) -> str:
    h = hashlib.sha1(text.encode("utf-8")).hexdigest()[:6]
    return f"{prefix}_{h}"


def parse_markdown(text: str) -> dict:
    title = "Untitled Diagram"
    subtitle = "Automated from Markdown Source · Design System v2"
    layers = []
    kpis = []
    cur_layer = None
    in_table = False
    table_rows = []

    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            if in_table and len(table_rows) >= 2:
                for row in table_rows[1:]:
                    if len(row) >= 3 and not all(set(c) <= set("-: ") for c in row):
                        kpis.append({"label": row[0], "value": f"{row[1]} -> {row[2]}" if row[1] and row[2] else (row[2] or row[1])})
            in_table = False
            table_rows = []
            continue
        if line.startswith("# ") and title == "Untitled Diagram":
            title = line[2:].strip()
            continue
        if line.startswith("> ") and subtitle.startswith("Automated"):
            subtitle = line[2:].strip()
            continue
        if line.startswith("## "):
            h = line[3:].strip()
            if any(k in h for k in ("指标", "KPI", "目标指标", "Metrics")):
                cur_layer = None
                continue
            cur_layer = {"id": slug_id("layer", h), "name": h, "nodes": []}
            layers.append(cur_layer)
            continue
        if line.startswith("|") and line.endswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if not all(set(c) <= set("-: ") for c in cells):
                in_table = True
                table_rows.append(cells)
            continue
        if (line.startswith("- ") or line.startswith("* ")) and cur_layer is not None:
            body = line[2:].strip()
            if "：" in body:
                nt, nd = body.split("：", 1)
            elif ": " in body:
                nt, nd = body.split(": ", 1)
            else:
                nt, nd = body, ""
            cur_layer["nodes"].append({
                "id": slug_id("node", f"{cur_layer['name']}::{nt.strip()}"),
                "label": nt.strip()[:28],
                "detail": nd.strip()[:44],
            })

    if in_table and len(table_rows) >= 2:
        for row in table_rows[1:]:
            if len(row) >= 3:
                kpis.append({"label": row[0], "value": f"{row[1]} -> {row[2]}"})

    layers = [ly for ly in layers if ly["nodes"]][:4]
    if not layers:
        layers = [{
            "id": "layer_default",
            "name": "Core Components",
            "nodes": [{"id": "node_main", "label": title[:26], "detail": subtitle[:42]}],
        }]
    edges = []
    for i in range(len(layers) - 1):
        src_n = layers[i]["nodes"][len(layers[i]["nodes"]) // 2]["id"]
        dst_n = layers[i + 1]["nodes"][len(layers[i + 1]["nodes"]) // 2]["id"]
        edges.append({"from": src_n, "to": dst_n, "label": "feeds"})
    return {
        "title": title[:48],
        "subtitle": subtitle[:88],
        "layers": layers,
        "edges": edges,
        "kpis": kpis[:4],
    }


def parse_directory(path: Path, extra_redact: list[str] | None = None) -> dict:
    extra = extra_redact or []
    def _clean(v: str) -> str:
        c, _ = sanitize(v, extra)
        return c
    layers = []
    for child in sorted(p for p in path.iterdir() if not p.name.startswith(".") and p.is_dir())[:4]:
        files = sorted(f.name for f in child.iterdir() if not f.name.startswith("."))[:4]
        if not files:
            continue
        cname = _clean(child.name)
        layers.append({
            "id": slug_id("dir", child.name),
            "name": cname,
            "nodes": [{"id": slug_id("f", f"{child.name}/{fn}"), "label": _clean(fn)[:26], "detail": f"in {cname}/"} for fn in files],
        })
    if not layers:
        files = sorted(f.name for f in path.iterdir() if not f.name.startswith("."))[:6]
        layers = [{
            "id": "layer_root",
            "name": _clean(path.name),
            "nodes": [{"id": slug_id("f", fn), "label": _clean(fn)[:26], "detail": "artifact"} for fn in files],
        }]
    return {
        "title": f"{_clean(path.name)} · 仓库结构快照",
        "subtitle": f"Auto-extracted from directory: {_clean(path.name)}",
        "layers": layers,
        "edges": [],
        "kpis": [{"label": "顶层目录/模块", "value": f"{len(layers)} 层"}],
    }


def parse_csv_input(text: str, name: str) -> dict:
    rows = list(csv.DictReader(text.splitlines()))
    groups: dict[str, list[dict]] = {}
    for r in rows[:24]:
        vals = list(r.values())
        g = (vals[0] if vals else "General") or "General"
        lbl = (vals[1] if len(vals) > 1 else g) or g
        det = (vals[2] if len(vals) > 2 else "") or ""
        groups.setdefault(g, []).append({"id": slug_id("csv", f"{g}::{lbl}"), "label": lbl[:26], "detail": det[:42]})
    layers = [{"id": slug_id("g", k), "name": k, "nodes": v[:4]} for k, v in list(groups.items())[:4]]
    return {
        "title": f"{name} · 数据结构视图",
        "subtitle": f"Auto-extracted from {len(rows)} CSV rows",
        "layers": layers,
        "edges": [],
        "kpis": [{"label": "数据记录数", "value": f"{len(rows)} rows"}, {"label": "分组维度", "value": f"{len(layers)} groups"}],
    }


def build_ir(input_path: Path, extra_redact: list[str]) -> tuple[dict, int]:
    if input_path.is_dir():
        raw_blob = "\n".join(sorted(str(p.relative_to(input_path)) for p in input_path.rglob("*") if ".git" not in p.parts)[:200])
        clean_blob, redacted_n = sanitize(raw_blob, extra_redact)
        parsed = parse_directory(input_path, extra_redact)
    else:
        raw_blob = input_path.read_text(encoding="utf-8")
        clean_blob, redacted_n = sanitize(raw_blob, extra_redact)
        if input_path.suffix.lower() == ".json":
            data = json.loads(clean_blob)
            if "layers" in data and "title" in data:
                parsed = data
            else:
                parsed = parse_markdown(f"# {input_path.stem}\n## Keys\n" + "\n".join(f"- {k}: {str(v)[:40]}" for k, v in list(data.items())[:4]))
        elif input_path.suffix.lower() == ".csv":
            parsed = parse_csv_input(clean_blob, input_path.stem)
        else:
            parsed = parse_markdown(clean_blob)

    source_hash = hashlib.sha256(clean_blob.encode("utf-8")).hexdigest()[:16]
    ir = {
        "schema_version": "1.0",
        "source_path": str(input_path),
        "source_hash": source_hash,
        "redacted_count": redacted_n,
        "domain": "Software & Cloud Arch",
        "structure": "hierarchy-topology",
        "style": "ds-executive",
        "title": parsed["title"],
        "subtitle": parsed["subtitle"],
        "layers": parsed["layers"],
        "edges": parsed.get("edges", []),
        "kpis": parsed.get("kpis", []),
    }
    return ir, redacted_n


def render_feishu_svg(ir: dict, theme: str = "default") -> str:
    th = get_theme_pack(theme)
    rx = th["card_rx"]
    W = 1520
    layers = ir["layers"]
    n_layers = max(1, len(layers))
    kpis = ir.get("kpis", [])
    has_kpi = len(kpis) > 0
    layer_h = 122
    layer_gap = 38
    top_y = 132
    body_h = n_layers * layer_h + (n_layers - 1) * layer_gap
    kpi_y = top_y + body_h + 26
    H = (kpi_y + 74 + 32) if has_kpi else (top_y + body_h + 34)

    L = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="16" fill="{th["canvas"]}"/>',
        f'<rect x="16" y="16" width="{W-32}" height="{H-32}" rx="14" fill="{th["surface"] if not th["dark_header"] else th["canvas"]}" stroke="{th["border"]}" stroke-width="1.4"/>',
    ]
    if th["dark_header"]:
        L.append(f'<rect x="16" y="16" width="{W-32}" height="90" rx="14" fill="{th["header_bg"]}"/>')
        L.append(f'<rect x="16" y="70" width="{W-32}" height="36" fill="{th["header_bg"]}"/>')
    else:
        L.append(f'<line x1="48" y1="106" x2="{W-48}" y2="106" stroke="{th["border_strong"]}" stroke-width="1.4"/>')
    L.extend([
        f'<text x="48" y="55" font-family="{FONT}" font-size="23" font-weight="700" fill="{th["header_ink"]}">{esc(ir["title"])}</text>',
        f'<text x="48" y="82" font-family="{FONT}" font-size="12.5" fill="{th["header_sub"]}">{esc(ir["subtitle"])}</text>',
        f'<rect x="{W-304}" y="42" width="256" height="34" rx="17" fill="{th["badge_bg"]}" stroke="{th["badge_bdr"]}" stroke-width="1.2"/>',
        f'<text x="{W-176}" y="64" font-family="{FONT}" font-size="11" font-weight="700" fill="{th["badge_ink"]}" text-anchor="middle">{esc(theme.upper())} · #{esc(ir["source_hash"][:8])}</text>',
    ])

    for i, ly in enumerate(layers):
        ly_y = top_y + i * (layer_h + layer_gap)
        fg, bg = th["layers"][i % len(th["layers"])]
        L.append(f'<rect x="48" y="{ly_y}" width="{W-96}" height="{layer_h}" rx="{rx}" fill="{bg}" stroke="{fg}" stroke-width="1.4"/>')
        L.append(f'<rect x="48" y="{ly_y}" width="6" height="{layer_h}" rx="3" fill="{fg}"/>')
        L.append(f'<text x="70" y="{ly_y+28}" font-family="{FONT}" font-size="13.5" font-weight="800" fill="{th["ink"]}">{esc(ly["name"])}</text>')

        nodes = ly["nodes"][:4]
        nc = max(1, len(nodes))
        gap = 18
        avail_w = W - 96 - 44 - (nc - 1) * gap
        cw = avail_w // nc
        for j, nd in enumerate(nodes):
            cx = 70 + j * (cw + gap)
            cy = ly_y + 42
            ch = layer_h - 56
            L.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="{max(4, rx-4)}" fill="{th["surface"]}" stroke="{th["border_strong"]}" stroke-width="1.2"/>')
            L.append(f'<rect x="{cx}" y="{cy}" width="4" height="{ch}" rx="2" fill="{fg}"/>')
            L.append(f'<text x="{cx+14}" y="{cy+26}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{th["ink"]}">{esc(nd["label"])}</text>')
            if nd.get("detail"):
                L.append(f'<text x="{cx+14}" y="{cy+48}" font-family="{FONT}" font-size="10.4" fill="{th["ink_secondary"]}">{esc(nd["detail"])}</text>')

        if i < n_layers - 1:
            ay1 = ly_y + layer_h
            ay2 = ay1 + layer_gap
            mx = W // 2
            L.append(f'<line x1="{mx}" y1="{ay1}" x2="{mx}" y2="{ay2-6}" stroke="{th["ink_muted"]}" stroke-width="2"/>')
            L.append(f'<polygon points="{mx},{ay2} {mx-6},{ay2-9} {mx+6},{ay2-9}" fill="{th["ink_muted"]}"/>')

    if has_kpi:
        kn = min(4, len(kpis))
        kgap = 20
        kw = (W - 96 - (kn - 1) * kgap) // kn
        for i, kp in enumerate(kpis[:kn]):
            kx = 48 + i * (kw + kgap)
            fg, _ = th["layers"][i % len(th["layers"])]
            L.append(f'<rect x="{kx}" y="{kpi_y}" width="{kw}" height="74" rx="{max(4, rx-4)}" fill="{th["surface"]}" stroke="{th["border_strong"]}" stroke-width="1.2"/>')
            L.append(f'<rect x="{kx}" y="{kpi_y}" width="4" height="74" rx="2" fill="{fg}"/>')
            L.append(f'<text x="{kx+14}" y="{kpi_y+24}" font-family="{FONT}" font-size="11" font-weight="600" fill="{th["ink_muted"]}">{esc(kp["label"])}</text>')
            L.append(f'<text x="{kx+14}" y="{kpi_y+52}" font-family="{FONT}" font-size="17" font-weight="800" fill="{th["ink"]}">{esc(kp["value"])}</text>')

    L.append("</svg>")
    return "\n".join(L)


def diff_ir(prev: dict | None, curr: dict) -> dict:
    if not prev:
        return {"status": "initial", "added": [n["id"] for ly in curr["layers"] for n in ly["nodes"]], "removed": []}
    if prev.get("source_hash") == curr.get("source_hash"):
        return {"status": "unchanged", "added": [], "removed": []}
    old_ids = {n["id"] for ly in prev.get("layers", []) for n in ly.get("nodes", [])}
    new_ids = {n["id"] for ly in curr.get("layers", []) for n in ly.get("nodes", [])}
    return {"status": "updated", "added": sorted(new_ids - old_ids), "removed": sorted(old_ids - new_ids)}


def run_once(args) -> int:
    inp = Path(args.input).resolve()
    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    state_file = out_dir / "board_state.json"
    prev_state = json.loads(state_file.read_text(encoding="utf-8")) if state_file.exists() else None

    ir, redacted_n = build_ir(inp, args.redact or [])
    diff = diff_ir(prev_state, ir)

    if diff["status"] == "unchanged" and not args.force:
        report = {"status": "UNCHANGED", "source_hash": ir["source_hash"], "redacted_count": redacted_n}
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    svg_text = render_feishu_svg(ir, theme=args.theme)
    svg_path = out_dir / "diagram.svg"
    ir_path = out_dir / "ir.json"
    svg_path.write_text(svg_text, encoding="utf-8")
    ir_path.write_text(json.dumps(ir, ensure_ascii=False, indent=2), encoding="utf-8")

    ok, warnings = svg_qa_check.lint_one(svg_path)
    if not ok:
        print(f"QA HARD FAIL: {warnings}", file=sys.stderr)
        return 2

    state_file.write_text(json.dumps({"source_hash": ir["source_hash"], "layers": ir["layers"], "updated_at": time.strftime("%Y-%m-%dT%H:%M:%S")}, ensure_ascii=False, indent=2), encoding="utf-8")

    sink_result = {"sink": args.sink, "status": "ok"}
    if args.sink == "feishu-whiteboard":
        if not args.token:
            print("--token is required for --sink feishu-whiteboard", file=sys.stderr)
            return 1
        if not shutil.which("lark-cli"):
            print("ERROR: `lark-cli` not found in PATH. Install Feishu/Lark CLI or use --sink svg-file.", file=sys.stderr)
            return 1
        staged = Path(tempfile.gettempdir()) / f"live_sync_{ir['source_hash'][:8]}.svg"
        shutil.copy2(svg_path, staged)
        res = subprocess.run([
            "lark-cli", "whiteboard", "+update",
            "--whiteboard-token", args.token,
            "--input_format", "svg",
            "--source", f"@{staged}",
            "--overwrite", "--as", "user",
        ], capture_output=True, text=True)
        sink_result["exit_code"] = res.returncode
        sink_result["output"] = (res.stdout or res.stderr).strip()[:400]
        if res.returncode != 0:
            return res.returncode
    elif args.sink == "feishu-doc":
        staged = Path(tempfile.gettempdir()) / f"live_sync_{ir['source_hash'][:8]}.svg"
        shutil.copy2(svg_path, staged)
        xml_block = f'<h2>{esc(ir["title"])}</h2><p>{esc(ir["subtitle"])}</p><whiteboard type="svg" path="@{staged}"/>'
        xml_path = out_dir / "feishu_doc_block.xml"
        xml_path.write_text(xml_block, encoding="utf-8")
        sink_result["xml_path"] = str(xml_path)
        if args.doc:
            if not shutil.which("lark-cli"):
                print("ERROR: `lark-cli` not found in PATH. Install Feishu/Lark CLI or omit --doc.", file=sys.stderr)
                return 1
            res = subprocess.run([
                "lark-cli", "docs", "+update",
                "--doc", args.doc, "--command", "append",
                "--doc-format", "xml", "--content", xml_block, "--as", "user",
            ], capture_output=True, text=True)
            sink_result["exit_code"] = res.returncode
            if res.returncode != 0:
                sink_result["output"] = (res.stderr or res.stdout).strip()[:400]
                return res.returncode
    elif args.sink == "cmd":
        if not args.sink_cmd:
            print("--sink-cmd is required for --sink cmd", file=sys.stderr)
            return 1
        argv = [
            tok.replace("{ir}", str(ir_path)).replace("{svg}", str(svg_path))
            for tok in shlex.split(args.sink_cmd)
        ]
        res = subprocess.run(argv, shell=False, capture_output=True, text=True)
        sink_result["exit_code"] = res.returncode
        sink_result["output"] = (res.stdout or res.stderr).strip()[:400]
        if res.returncode != 0:
            return res.returncode

    report = {
        "status": diff["status"].upper(),
        "source_hash": ir["source_hash"],
        "redacted_count": redacted_n,
        "qa_ok": ok,
        "qa_warnings": warnings,
        "added_nodes": diff["added"],
        "removed_nodes": diff["removed"],
        "ir_path": str(ir_path),
        "svg_path": str(svg_path),
        "sink": sink_result,
    }
    (out_dir / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


def main():
    ap = argparse.ArgumentParser(description="3-stage Feishu diagram pipeline (Input -> IR/Sanitize -> Multi-Sink)")
    ap.add_argument("--input", required=True, help="Markdown, CSV, JSON, or directory path")
    ap.add_argument("--mode", choices=["once", "watch", "schedule"], default="once")
    ap.add_argument("--sink", choices=["svg-file", "feishu-whiteboard", "feishu-doc", "cmd"], default="svg-file")
    ap.add_argument("--out", default=str(Path(tempfile.gettempdir()) / "feishu_pipeline_out"))
    ap.add_argument("--token", help="Feishu whiteboard token for --sink feishu-whiteboard")
    ap.add_argument("--doc", help="Feishu doc id for --sink feishu-doc")
    ap.add_argument("--sink-cmd", help="Command template for --sink cmd (supports {ir}, {svg})")
    ap.add_argument("--theme", choices=list(THEME_KEYS), default="default", help="Design System theme applied to DiagramIR struct")
    ap.add_argument("--redact", action="append", default=[], help="Extra literal strings to redact")
    ap.add_argument("--force", action="store_true", help="Force re-render/push even if source_hash unchanged")
    ap.add_argument("--interval", type=int, default=5, help="Watch polling interval (seconds)")
    ap.add_argument("--emit-cron", action="store_true", help="Print crontab & GitHub Actions snippet")
    args = ap.parse_args()

    if args.mode == "schedule" or args.emit_cron:
        cron_line = f"0 9 * * 1 cd {ROOT} && python3 pipeline/run_pipeline.py --input {args.input} --mode once --sink {args.sink} --out {args.out}"
        print("# Crontab (every Monday 09:00):")
        print(cron_line)
        print(f"# GitHub Actions workflow: {ROOT / '.github/workflows/diagram-live-sync.yml'}")
        return

    if args.mode == "watch":
        print(f"Watching {args.input} every {args.interval}s (Ctrl+C to stop)...", flush=True)
        try:
            while True:
                run_once(args)
                time.sleep(args.interval)
        except KeyboardInterrupt:
            return

    sys.exit(run_once(args))


if __name__ == "__main__":
    main()
