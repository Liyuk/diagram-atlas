#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Zero-dependency Python stdio MCP Server (JSON-RPC 2.0) for diagram-atlas.

Exposes 6 tools:
  - list_golden_templates (optional pillar/domain filter)
  - search_diagrams (tokenized multi-keyword search with AND priority + Golden boost)
  - validate_svg (path or board_ids, optional check_geometry=True)
  - get_template_source (board_id -> metadata + source code)
  - get_design_tokens (Design System v2 TOKENS + Feishu SVG safety rules)
  - sync_feishu_board (action: push|preview, board_ids)
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import sync_to_feishu as cli
from design_tokens import TOKENS, FORBIDDEN_SVG_TAGS
from scripts import svg_qa_check


def _build_tools() -> list[dict]:
    cat = cli.load_catalog()
    total = len(cat)
    golden_n = sum(1 for c in cat if c.get("golden_path"))
    return [
        {
            "name": "list_golden_templates",
            "description": f"List curated Golden {golden_n} Design System v2 SVG templates with paths and usage triggers.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "structure": {"type": "string", "description": "Optional: hierarchy-topology | flow-sequence | loop-feedback | matrix-compare"},
                    "pillar": {"type": "string", "description": "Deprecated alias for structure"},
                    "domain": {"type": "string", "description": "Optional: Strategy & Finance | Product, Market & Sales | Software & Cloud Arch | AI, LLM & Data | Org, Mgmt & Career"},
                    "style": {"type": "string", "description": "Optional: ds-executive | editorial-journal | sketch-handdrawn | tool-native | dark-cockpit | isometric-metaphor | academic-paper"},
                },
            },
        },
        {
            "name": "search_diagrams",
            "description": f"Tokenized multi-keyword search across all {total} diagram templates in catalog.json (AND priority, Golden boost).",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "limit": {"type": "integer", "default": 10},
                    "style": {"type": "string"},
                    "tier": {"type": "string", "description": "Optional Astra utility tier: S | A | B"},
                    "curated_only": {"type": "boolean", "default": False},
                },
                "required": ["query"],
            },
        },
        {
            "name": "validate_svg",
            "description": "Validate an SVG file path or board IDs against Feishu native-editable SVG rules (with optional geometry overflow check).",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Absolute or repo-relative SVG file path"},
                    "board_ids": {"type": "array", "items": {"type": "integer"}},
                    "check_geometry": {"type": "boolean", "default": False},
                },
            },
        },
        {
            "name": "get_template_source",
            "description": "Return full metadata and SVG/Mermaid/PlantUML source code for a board_id.",
            "inputSchema": {
                "type": "object",
                "properties": {"board_id": {"type": "integer"}},
                "required": ["board_id"],
            },
        },
        {
            "name": "get_design_tokens",
            "description": "Return Design System v2 color tokens and Feishu native-editable SVG forbidden tag rules.",
            "inputSchema": {"type": "object", "properties": {}},
        },
        {
            "name": "sync_feishu_board",
            "description": "Push or export preview JPGs for Feishu whiteboard IDs via sync_to_feishu.py.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["push", "preview"]},
                    "board_ids": {"type": "array", "items": {"type": "integer"}},
                },
                "required": ["action", "board_ids"],
            },
        },
    ]


def score_search(query: str, catalog: list[dict], limit: int = 10) -> list[dict]:
    terms = [t for t in query.strip().lower().split() if t]
    if not terms:
        return catalog[:limit]
    scored = []
    for c in catalog:
        hay = " ".join([
            c.get("title", ""), c.get("domain", ""), c.get("structure", ""), c.get("style", ""),
            c.get("chapter", ""), c.get("use_when", ""), " ".join(c.get("tags", [])),
        ]).lower()
        hits = sum(1 for t in terms if t in hay)
        if hits == 0:
            continue
        score = hits * 10
        if hits == len(terms):
            score += 50  # AND match priority
        if c.get("golden_path"):
            score += 8   # Golden boost
        tier = c.get("tier", "B")
        if tier == "S":
            score += 12  # Astra S-Tier boost
        elif tier == "A":
            score += 6   # Astra A-Tier boost
        if query.strip().lower() in c.get("title", "").lower():
            score += 12
        scored.append((score, c["id"], c))
    scored.sort(key=lambda x: (-x[0], x[1]))
    return [x[2] for x in scored[:limit]]


def call_tool(name: str, args: dict) -> dict:
    if name == "list_golden_templates":
        struct_alias = {"structure": "hierarchy-topology", "flow": "flow-sequence", "loop": "loop-feedback", "compare_position": "matrix-compare"}
        structure = (args.get("structure") or args.get("pillar") or "").strip().lower()
        structure = struct_alias.get(structure, structure)
        domain = (args.get("domain") or "").strip().lower()
        style = (args.get("style") or "").strip().lower()
        cat = [c for c in cli.load_catalog() if c.get("golden_path")]
        if structure:
            cat = [c for c in cat if c.get("structure", "").lower() == structure]
        if domain:
            cat = [c for c in cat if c.get("domain", "").lower() == domain]
        if style:
            cat = [c for c in cat if c.get("style", "").lower() == style]
        return {"content": [{"type": "text", "text": json.dumps(cat, ensure_ascii=False, indent=2)}]}

    if name == "search_diagrams":
        pool = cli.load_catalog()
        if args.get("curated_only"):
            pool = [c for c in pool if c.get("curated")]
        if args.get("style"):
            st = args["style"].strip().lower()
            pool = [c for c in pool if c.get("style", "").lower() == st]
        if args.get("tier"):
            tr = args["tier"].strip().upper()
            pool = [c for c in pool if c.get("tier", "").upper() == tr]
        hits = score_search(args.get("query", ""), pool, int(args.get("limit", 10)))
        return {"content": [{"type": "text", "text": json.dumps(hits, ensure_ascii=False, indent=2)}]}

    if name == "get_design_tokens":
        payload = {
            "tokens": TOKENS,
            "forbidden_svg_tags": list(FORBIDDEN_SVG_TAGS),
            "forbidden_attrs": ["opacity", "fill-opacity", "stroke-opacity", "ns0: prefix", "marker-end on stroke-width > 4"],
        }
        return {"content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False, indent=2)}]}

    if name == "get_template_source":
        bid = int(args["board_id"])
        cat_map = {c["id"]: c for c in cli.load_catalog()}
        if bid not in cat_map:
            return {"isError": True, "content": [{"type": "text", "text": f"Unknown board_id: {bid}"}]}
        meta = cat_map[bid]
        src_path = ROOT / (meta.get("golden_path") or meta["source"])
        source = src_path.read_text(encoding="utf-8") if src_path.exists() else ""
        return {"content": [{"type": "text", "text": json.dumps({"meta": meta, "source": source}, ensure_ascii=False)}]}

    if name == "validate_svg":
        check_geo = bool(args.get("check_geometry", False))
        if args.get("path"):
            p = Path(args["path"])
            if not p.is_absolute():
                p = ROOT / p
            if check_geo:
                ok, notes = svg_qa_check.lint_one(p)
                return {"content": [{"type": "text", "text": json.dumps({"path": str(p), "ok": ok, "warnings": notes}, ensure_ascii=False)}]}
            ok, msg = cli.validate_svg_file(p)
            return {"content": [{"type": "text", "text": json.dumps({"path": str(p), "ok": ok, "message": msg}, ensure_ascii=False)}]}
        boards = {b["id"]: b for b in cli.load_boards()}
        results = []
        for bid in args.get("board_ids", []):
            if bid not in boards:
                results.append({"id": bid, "ok": False, "message": "unknown board_id"})
            elif check_geo and boards[bid]["format"] == "svg":
                ok, notes = svg_qa_check.lint_one(ROOT / boards[bid]["source"])
                results.append({"id": bid, "ok": ok, "warnings": notes})
            else:
                ok, msg = cli.validate_one(boards[bid])
                results.append({"id": bid, "ok": ok, "message": msg})
        return {"content": [{"type": "text", "text": json.dumps(results, ensure_ascii=False, indent=2)}]}

    if name == "sync_feishu_board":
        action = args["action"]
        ids = ",".join(str(x) for x in args["board_ids"])
        flag = "--push" if action == "push" else "--preview"
        res = subprocess.run(
            [sys.executable, str(ROOT / "sync_to_feishu.py"), flag, ids],
            capture_output=True, text=True,
        )
        out = (res.stdout + "\n" + res.stderr).strip()
        return {"isError": res.returncode != 0, "content": [{"type": "text", "text": out}]}

    raise ValueError(f"Unknown tool: {name}")


def handle(req: dict):
    mid = req.get("id")
    method = req.get("method")
    params = req.get("params") or {}
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": mid,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "feishu-diagram-studio", "version": "2.0.0"},
            },
        }
    if method == "notifications/initialized":
        return None
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": mid, "result": {"tools": _build_tools()}}
    if method == "tools/call":
        try:
            res = call_tool(params.get("name", ""), params.get("arguments") or {})
            return {"jsonrpc": "2.0", "id": mid, "result": res}
        except Exception as e:
            return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32000, "message": str(e)}}
    if mid is None:
        return None
    return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"Method not found: {method}"}}


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as e:
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": f"Parse error: {e}"}}) + "\n")
            sys.stdout.flush()
            continue
        resp = handle(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
