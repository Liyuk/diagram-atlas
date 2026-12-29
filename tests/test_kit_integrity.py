#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Zero-dependency integrity test suite for diagram-atlas."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scripts import svg_qa_check

CANONICAL_DOMAINS = {
    "Strategy & Finance",
    "Product, Market & Sales",
    "Software & Cloud Arch",
    "AI, LLM & Data",
    "Org, Mgmt & Career",
}

CANONICAL_STRUCTURES = {
    "hierarchy-topology",
    "flow-sequence",
    "loop-feedback",
    "matrix-compare",
}

CANONICAL_STYLES = {
    "ds-executive",
    "editorial-journal",
    "sketch-handdrawn",
    "tool-native",
    "dark-cockpit",
    "isometric-metaphor",
    "academic-paper",
}


class TestKitIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.boards = json.loads((ROOT / "boards.json").read_text(encoding="utf-8"))
        cls.catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))

    def test_boards_and_catalog_match(self):
        self.assertEqual(len(self.boards), len(self.catalog))
        b_triples = [(b["id"], b["token"], b["source"]) for b in self.boards]
        c_triples = [(c["id"], c["token"], c["source"]) for c in self.catalog]
        self.assertEqual(b_triples, c_triples)
        # Ensure IDs are unique
        ids = [b["id"] for b in self.boards]
        self.assertEqual(len(ids), len(set(ids)))

    def test_canonical_domains_only(self):
        bad = [
            (c["id"], c.get("domain"))
            for c in self.catalog
            if c.get("domain") not in CANONICAL_DOMAINS
        ]
        self.assertEqual(bad, [], f"Non-canonical domains found: {bad}")
        bad_styles = [
            (c["id"], c.get("style"))
            for c in self.catalog
            if c.get("style") not in CANONICAL_STYLES
        ]
        self.assertEqual(bad_styles, [], f"Non-canonical styles found: {bad_styles}")
        bad_structs = [
            (c["id"], c.get("structure"))
            for c in self.catalog
            if c.get("structure") not in CANONICAL_STRUCTURES
        ]
        self.assertEqual(bad_structs, [], f"Non-canonical structures found: {bad_structs}")
        curated = [c for c in self.catalog if c.get("curated")]
        self.assertEqual(len(curated), 146, f"Expected 146 curated S+A boards, got {len(curated)}")
        self.assertEqual(sum(1 for c in curated if c.get("tier") == "S"), 99)
        self.assertEqual(sum(1 for c in curated if c.get("tier") == "A"), 47)
        self.assertEqual(sum(1 for c in curated if c.get("tier") == "B"), 0)
        cur_file = ROOT / "curated_boards.json"
        if cur_file.exists():
            cb = json.loads(cur_file.read_text(encoding="utf-8"))
            self.assertEqual(len(cb["boards"]), 146)
            missing_toks = [b["id"] for b in cb["boards"] if not b.get("token")]
            self.assertEqual(missing_toks, [], f"Missing tokens in curated_boards.json: {missing_toks}")

    def test_no_stale_131_references(self):
        targets = [
            ROOT / "skills" / "feishu-diagram-studio" / "SKILL.md",
            ROOT / "skills" / "feishu-diagram-studio" / "references" / "feishu-svg-rules.md",
            Path.home() / ".agents" / "skills" / "feishu-diagram-studio" / "SKILL.md",
            Path.home() / ".agents" / "skills" / "feishu-diagram-studio" / "references" / "feishu-svg-rules.md",
            ROOT / "mcp_server.py",
            ROOT / "gallery.html",
            ROOT / "README.md",
        ]
        stale_hits = []
        for path in targets:
            if not path.exists():
                continue
            text = path.read_text(encoding="utf-8")
            if path.name == "README.md":
                # README legitimately references board range 126–131
                cleaned = text.replace("126–131", "").replace("126-131", "")
                if "131" in cleaned:
                    stale_hits.append(str(path))
            elif path.name == "gallery.html":
                # Only check header/title/text outside inline SVGs
                head_end = text.find("<main>")
                head_chunk = text[:head_end] if head_end != -1 else text
                if "131" in head_chunk:
                    stale_hits.append(str(path))
            else:
                if "131" in text:
                    stale_hits.append(str(path))
        self.assertEqual(stale_hits, [], f"Stale '131' references in: {stale_hits}")

    def test_sync_validate_exits_zero(self):
        res = subprocess.run(
            [sys.executable, str(ROOT / "sync_to_feishu.py"), "--validate"],
            capture_output=True, text=True,
        )
        self.assertEqual(res.returncode, 0, f"validate failed:\n{res.stdout}\n{res.stderr}")

    def test_golden_30_zero_hard_fails_and_zero_overflows(self):
        golden_files = sorted((ROOT / "golden").glob("*.svg"))
        self.assertEqual(len(golden_files), 30, f"Expected 30 golden SVGs, got {len(golden_files)}")
        hard_fails = []
        overflows = []
        for f in golden_files:
            ok, notes = svg_qa_check.lint_one(f)
            if not ok:
                hard_fails.append((f.name, notes))
            elif notes:
                overflows.append((f.name, notes))
        self.assertEqual(hard_fails, [], f"Golden hard fails: {hard_fails}")
        self.assertEqual(overflows, [], f"Golden overflow warnings: {overflows}")

    def test_mcp_server_jsonrpc(self):
        requests = [
            json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}),
            json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}),
            json.dumps({
                "jsonrpc": "2.0", "id": 3, "method": "tools/call",
                "params": {"name": "search_diagrams", "arguments": {"query": "agent mcp", "limit": 5}},
            }),
            json.dumps({
                "jsonrpc": "2.0", "id": 4, "method": "tools/call",
                "params": {"name": "get_design_tokens", "arguments": {}},
            }),
            json.dumps({
                "jsonrpc": "2.0", "id": 5, "method": "tools/call",
                "params": {"name": "get_template_source", "arguments": {"board_id": 168}},
            }),
            "{bad json",
        ]
        proc = subprocess.run(
            [sys.executable, str(ROOT / "mcp_server.py")],
            input="\n".join(requests) + "\n",
            capture_output=True, text=True,
        )
        self.assertEqual(proc.returncode, 0, f"mcp_server exited {proc.returncode}: {proc.stderr}")
        lines = [ln for ln in proc.stdout.strip().splitlines() if ln.strip()]
        self.assertEqual(len(lines), 6, f"Expected 6 JSON-RPC responses, got {len(lines)}: {lines}")
        resps = [json.loads(ln) for ln in lines]

        # 1. initialize
        self.assertEqual(resps[0]["id"], 1)
        self.assertEqual(resps[0]["result"]["serverInfo"]["name"], "feishu-diagram-studio")

        # 2. tools/list
        tools = {t["name"] for t in resps[1]["result"]["tools"]}
        self.assertIn("search_diagrams", tools)
        self.assertIn("get_design_tokens", tools)
        self.assertIn("get_template_source", tools)

        # 3. search_diagrams
        search_hits = json.loads(resps[2]["result"]["content"][0]["text"])
        self.assertTrue(any(h["id"] == 168 for h in search_hits), f"Expected #168 in search hits: {search_hits}")

        # 4. get_design_tokens
        tokens_payload = json.loads(resps[3]["result"]["content"][0]["text"])
        self.assertIn("tokens", tokens_payload)
        self.assertIn("forbidden_svg_tags", tokens_payload)

        # 5. get_template_source
        src_payload = json.loads(resps[4]["result"]["content"][0]["text"])
        self.assertEqual(src_payload["meta"]["id"], 168)
        self.assertIn("<svg", src_payload["source"])

        # 6. malformed JSON -> -32700
        self.assertIsNone(resps[5]["id"])
        self.assertEqual(resps[5]["error"]["code"], -32700)

    def test_pipeline_end_to_end_and_idempotent(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            cmd = [
                sys.executable, str(ROOT / "pipeline" / "run_pipeline.py"),
                "--input", str(ROOT / "examples" / "sample_input_prd.md"),
                "--mode", "once", "--sink", "svg-file", "--out", tmp,
            ]
            r1 = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(r1.returncode, 0, r1.stderr or r1.stdout)
            p1 = json.loads(r1.stdout)
            self.assertEqual(p1["status"], "INITIAL")
            self.assertTrue(p1["qa_ok"])
            self.assertGreaterEqual(p1["redacted_count"], 3)
            svg_txt = (Path(tmp) / "diagram.svg").read_text(encoding="utf-8")
            self.assertNotIn("example-corp", svg_txt)
            self.assertNotIn("13800138000", svg_txt)
            self.assertNotIn("AKIAIOSFODNN7EXAMPLE", svg_txt)

            r2 = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(r2.returncode, 0, r2.stderr or r2.stdout)
            p2 = json.loads(r2.stdout)
            self.assertEqual(p2["status"], "UNCHANGED")

            # Same DiagramIR struct -> different Design System themes
            r_anth = subprocess.run(cmd + ["--theme", "anthropic", "--force"], capture_output=True, text=True)
            self.assertEqual(r_anth.returncode, 0, r_anth.stderr or r_anth.stdout)
            p_anth = json.loads(r_anth.stdout)
            self.assertEqual(p_anth["source_hash"], p1["source_hash"])
            self.assertTrue(p_anth["qa_ok"])
            self.assertIn("#FAF7F2", (Path(tmp) / "diagram.svg").read_text(encoding="utf-8"))

            r_acad = subprocess.run(cmd + ["--theme", "academic", "--force"], capture_output=True, text=True)
            self.assertEqual(r_acad.returncode, 0, r_acad.stderr or r_acad.stdout)
            p_acad = json.loads(r_acad.stdout)
            self.assertEqual(p_acad["source_hash"], p1["source_hash"])
            self.assertTrue(p_acad["qa_ok"])
            self.assertIn("#0072B2", (Path(tmp) / "diagram.svg").read_text(encoding="utf-8"))

    def test_gh_pages_bundle_complete(self):
        docs = ROOT / "docs"
        self.assertTrue((docs / "index.html").exists())
        self.assertTrue((docs / ".nojekyll").exists())
        self.assertTrue((docs / "data" / "catalog_117.json").exists())
        svgs = list((docs / "svgs").glob("*.svg"))
        self.assertEqual(len(svgs), 146)

    def test_no_feishu_doc_urls_in_public_repo(self):
        targets = [
            ROOT / "docs" / "index.html",
            ROOT / "README.md",
            ROOT / "skills" / "feishu-diagram-studio" / "SKILL.md",
            ROOT / "gallery.html",
        ]
        leaks = [str(p) for p in targets if p.exists() and "my.feishu.cn" in p.read_text(encoding="utf-8")]
        self.assertEqual(leaks, [], f"Private Feishu URLs leaked into public files: {leaks}")


if __name__ == "__main__":
    unittest.main()
