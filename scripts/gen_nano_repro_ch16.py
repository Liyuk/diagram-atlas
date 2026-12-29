#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 8 Design System v2 Feishu native-editable SVG boards (#157-#164):
  157: MMO Real-Time Game Engine & Distributed Server Architecture (Nano repro)
  158: Modern Optimizing Compiler & Tiered JIT Runtime Architecture (Nano repro)
  159: Global Multi-Region Distributed Database Kernel Architecture (Nano repro)
  160: Modern Multi-Process Browser & V8 JS Engine Internals (Nano repro)
  161: Geospatial Tech Hub & Radiation Cluster Map (Editorial infographic)
  162: Enterprise Digital Mega-Atlas (500+ nodes stress-test board)
  163: Excalidraw Hand-Drawn Style + AI Streaming JSON Pipeline
  164: Draw.io / diagrams.net Cloud-Native Multi-AZ VPC Architecture
"""
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "sources"
FONT = "PingFang SC, -apple-system, BlinkMacSystemFont, Helvetica Neue, sans-serif"

BG = "#FAFAF9"
SURF = "#FFFFFF"
SLATE = "#0F172A"
SLATE2 = "#1E293B"
BORDER = "#E2E8F0"
BORDER_DARK = "#CBD5E1"
INK = "#0F172A"
MUTED = "#475569"
SUB = "#64748B"

BLUE = "#2563EB"
INDIGO = "#4F46E5"
TEAL = "#0D9488"
EMERALD = "#059669"
AMBER = "#D97706"
CORAL = "#E11D48"
CORAL_BG = "#FFF1F2"
CORAL_BD = "#FECDD3"
PURPLE = "#7C3AED"


def esc(s: str) -> str:
    return (
        str(s)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def header(W, H, title, subtitle, badge="DESIGN SYSTEM v2"):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="16" fill="{BG}"/>',
        f'<rect x="16" y="16" width="{W-32}" height="{H-32}" rx="14" fill="{SURF}" stroke="{BORDER}" stroke-width="1.5"/>',
        f'<rect x="16" y="16" width="{W-32}" height="90" rx="14" fill="{SLATE}"/>',
        f'<rect x="16" y="70" width="{W-32}" height="36" fill="{SLATE}"/>',
        f'<text x="48" y="56" font-family="{FONT}" font-size="25" font-weight="700" fill="#FFFFFF">{esc(title)}</text>',
        f'<text x="48" y="83" font-family="{FONT}" font-size="13" fill="#CBD5E1">{esc(subtitle)}</text>',
        f'<rect x="{W-256}" y="42" width="208" height="34" rx="17" fill="{SLATE2}" stroke="#475569" stroke-width="1.2"/>',
        f'<text x="{W-152}" y="64" font-family="{FONT}" font-size="11.5" font-weight="600" fill="#93C5FD" text-anchor="middle">{esc(badge)}</text>',
    ]


def arrow_h(x1, x2, y, color="#64748B", sw=1.8, size=6.5, dashed=False):
    dash = ' stroke-dasharray="5,4"' if dashed else ""
    if x2 > x1:
        poly = f"{x2},{y} {x2-size},{y-size*0.65} {x2-size},{y+size*0.65}"
        return f'<line x1="{x1}" y1="{y}" x2="{x2-size+1}" y2="{y}" stroke="{color}" stroke-width="{sw}"{dash}/><polygon points="{poly}" fill="{color}"/>'
    poly = f"{x2},{y} {x2+size},{y-size*0.65} {x2+size},{y+size*0.65}"
    return f'<line x1="{x1}" y1="{y}" x2="{x2+size-1}" y2="{y}" stroke="{color}" stroke-width="{sw}"{dash}/><polygon points="{poly}" fill="{color}"/>'


def arrow_v(x, y1, y2, color="#64748B", sw=1.8, size=6.5, dashed=False):
    dash = ' stroke-dasharray="5,4"' if dashed else ""
    if y2 > y1:
        poly = f"{x},{y2} {x-size*0.65},{y2-size} {x+size*0.65},{y2-size}"
        return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-size+1}" stroke="{color}" stroke-width="{sw}"{dash}/><polygon points="{poly}" fill="{color}"/>'
    poly = f"{x},{y2} {x-size*0.65},{y2+size} {x+size*0.65},{y2+size}"
    return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2+size-1}" stroke="{color}" stroke-width="{sw}"{dash}/><polygon points="{poly}" fill="{color}"/>'


def accent_card(x, y, w, h, title, sub1="", sub2="", accent=BLUE, fill=SURF, border=BORDER):
    out = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{border}" stroke-width="1.3"/>',
        f'<rect x="{x}" y="{y}" width="5" height="{h}" rx="2.5" fill="{accent}"/>',
        f'<text x="{x+14}" y="{y+24}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{INK}">{esc(title)}</text>',
    ]
    if sub1:
        out.append(f'<text x="{x+14}" y="{y+43}" font-family="{FONT}" font-size="10.8" font-weight="600" fill="{MUTED}">{esc(sub1)}</text>')
    if sub2:
        out.append(f'<text x="{x+14}" y="{y+60}" font-family="{FONT}" font-size="10" fill="{SUB}">{esc(sub2)}</text>')
    return "\n".join(out)


def kpi_tile(x, y, w, h, label, value, accent=BLUE):
    return "\n".join([
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{SURF}" stroke="{BORDER_DARK}" stroke-width="1.2"/>',
        f'<rect x="{x}" y="{y}" width="5" height="{h}" rx="2.5" fill="{accent}"/>',
        f'<text x="{x+16}" y="{y+26}" font-family="{FONT}" font-size="11" font-weight="600" fill="{SUB}">{esc(label)}</text>',
        f'<text x="{x+16}" y="{y+56}" font-family="{FONT}" font-size="22" font-weight="800" fill="{INK}">{esc(value)}</text>',
    ])


# ==============================================================================
# 157 · MMO Real-Time Game Engine & Distributed Server Architecture (Nano repro)
# ==============================================================================
def gen_157_mmo_game_arch() -> str:
    W, H = 1600, 960
    L = header(
        W, H,
        "MMO Real-Time Game Engine & Distributed Server Architecture",
        "60Hz Client Runtime · Stateless UDP/QUIC Edge · 20–30Hz Sharded Simulation · Event-Sourced Persistence",
        "NANO REPRO · #157"
    )
    tiers = [
        ("TIER 1 — CLIENT RUNTIME (16.6ms / 60Hz Frame Budget)", BLUE, [
            ("ECS World & Archetypes", "Cache-Line SoA", "Entity Component System", BLUE),
            ("Rigid-Body Physics", "SIMD / Spatial Hash", "Continuous Collision", BLUE),
            ("Animation & IK Solver", "Pose Blending", "Bone Retargeting", BLUE),
            ("PBR Render Graph", "Shadow / GBuffer", "Lighting / Post-FX", BLUE),
            ("Client Prediction", "Input Buffer Queue", "Local Speculative Sim", CORAL),
            ("Reconciliation", "Error Smoothing", "Remote Interpolation", BLUE),
        ]),
        ("TIER 2 — EDGE GATEWAYS & SECURITY (UDP / QUIC)", INDIGO, [
            ("Anycast PoP & GLB", "Geo-Routing / BGP", "Low-Latency Ingress", INDIGO),
            ("Stateless UDP/QUIC", "Connection Migration", "Multipath Failover", INDIGO),
            ("Session Auth (TLS 1.3)", "JWT / Handshake", "Zero-RTT Replay Guard", INDIGO),
            ("Packet Batching", "Bit-Packed Delta", "Huffman Compression", INDIGO),
            ("Authoritative Anti-Cheat", "Anomaly Detection", "Telemetry Validation", CORAL),
            ("Rate Limit & DDoS", "Token Bucket", "IP / ASN Filtering", INDIGO),
        ]),
        ("TIER 3 — DISTRIBUTED WORLD SIMULATION (20–30Hz Tick)", TEAL, [
            ("World Shard Manager", "Dynamic Zoning", "Hot-Spot Rebalance", TEAL),
            ("Spatial AOI Grid", "Quadtree / Visibility", "Broadcast Culling", TEAL),
            ("Lockstep & Sync Loop", "Fixed Timestep", "Delta Snapshot Gen", CORAL),
            ("Combat & Ability DAG", "Hit Registration", "Damage Resolution", TEAL),
            ("AI Behavior Trees", "NavMesh Pathfinding", "Crowd Simulation", TEAL),
            ("Cross-Shard Handoff", "Entity Migration", "Boundary Sync", TEAL),
        ]),
        ("TIER 4 — PERSISTENCE, TELEMETRY & REPLAY", AMBER, [
            ("Hot State Cache", "Redis Cluster", "Session & AOI Cache", AMBER),
            ("Sharded Game DB", "Player / Inventory", "Guild & Economy", AMBER),
            ("Event Bus & Replay", "Kafka Append Log", "Match Telemetry", AMBER),
            ("Offline Matchmaking", "Elo / MMR Service", "Queue Grouping", AMBER),
            ("Observability Stack", "Prometheus / OTel", "Tick-Time Heatmap", AMBER),
            ("Disaster Recovery", "Incremental Backup", "Point-in-Time Restore", AMBER),
        ]),
    ]
    ty = 128
    th = 148
    gap = 38
    card_w = 232
    card_gap = 16
    for idx, (tlabel, tcol, cards) in enumerate(tiers):
        L.append(f'<rect x="44" y="{ty}" width="{W-88}" height="{th}" rx="12" fill="{BG}" stroke="{BORDER_DARK}" stroke-width="1.3"/>')
        L.append(f'<rect x="60" y="{ty+12}" width="10" height="10" rx="3" fill="{tcol}"/>')
        L.append(f'<text x="78" y="{ty+22}" font-family="{FONT}" font-size="13" font-weight="700" fill="{INK}">{esc(tlabel)}</text>')
        for i, (ct, s1, s2, acc) in enumerate(cards):
            cx = 60 + i * (card_w + card_gap)
            cy = ty + 38
            cfill = CORAL_BG if acc == CORAL else SURF
            cbd = CORAL_BD if acc == CORAL else BORDER
            L.append(accent_card(cx, cy, card_w, 86, ct, s1, s2, acc, cfill, cbd))
            if i < len(cards) - 1:
                L.append(arrow_h(cx + card_w + 2, cx + card_w + card_gap - 2, cy + 43, tcol, 1.5, 5.5))
        if idx == 0:
            L.append(arrow_v(760, ty + th + 2, ty + th + gap - 2, INK, 1.6, 5.5))
            L.append(f'<text x="748" y="{ty+th+23}" font-family="{FONT}" font-size="10.5" font-weight="600" fill="{MUTED}" text-anchor="end">Input Commands (60Hz)</text>')
            L.append(arrow_v(840, ty + th + gap - 2, ty + th + 2, INK, 1.6, 5.5))
            L.append(f'<text x="852" y="{ty+th+23}" font-family="{FONT}" font-size="10.5" font-weight="600" fill="{MUTED}">Delta Snapshots (20–30Hz)</text>')
        elif idx == 1:
            L.append(arrow_v(760, ty + th + 2, ty + th + gap - 2, INK, 1.6, 5.5))
            L.append(f'<text x="748" y="{ty+th+23}" font-family="{FONT}" font-size="10.5" font-weight="600" fill="{MUTED}" text-anchor="end">Validated Commands</text>')
            L.append(arrow_v(840, ty + th + gap - 2, ty + th + 2, INK, 1.6, 5.5))
            L.append(f'<text x="852" y="{ty+th+23}" font-family="{FONT}" font-size="10.5" font-weight="600" fill="{MUTED}">AOI State Deltas</text>')
        elif idx == 2:
            L.append(arrow_v(760, ty + th + 2, ty + th + gap - 2, AMBER, 1.6, 5.5, dashed=True))
            L.append(f'<text x="748" y="{ty+th+23}" font-family="{FONT}" font-size="10.5" font-weight="600" fill="{MUTED}" text-anchor="end">Async Event Stream &amp; Flush</text>')
            L.append(arrow_v(840, ty + th + gap - 2, ty + th + 2, TEAL, 1.6, 5.5))
            L.append(f'<text x="852" y="{ty+th+23}" font-family="{FONT}" font-size="10.5" font-weight="600" fill="{MUTED}">State Hydration</text>')
        ty += th + gap

    # Bottom Legend + 4 SLO Tiles
    by = 852
    L.append(f'<rect x="44" y="{by}" width="720" height="78" rx="10" fill="{BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    L.append(f'<text x="64" y="{by+24}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{INK}">LEGEND</text>')
    legs = [
        (64, 46, BLUE, "Client Runtime"),
        (214, 46, INDIGO, "Edge & Security"),
        (364, 46, TEAL, "World Simulation"),
        (514, 46, AMBER, "Persistence"),
        (64, 68, CORAL, "Critical Hot Path (Coral)"),
        (264, 68, SLATE2, "Solid: Real-Time Sync"),
        (464, 68, AMBER, "Dashed: Async Flush"),
    ]
    for lx, ly, lc, lt in legs:
        L.append(f'<rect x="{lx}" y="{by+ly-9}" width="11" height="11" rx="2.5" fill="{lc}"/>')
        L.append(f'<text x="{lx+17}" y="{by+ly}" font-family="{FONT}" font-size="11" fill="{MUTED}">{esc(lt)}</text>')

    slos = [
        ("Tick P99", "< 16ms", TEAL),
        ("Network RTT", "< 45ms", BLUE),
        ("Concurrent CCU", "500k / Reg", INDIGO),
        ("State Sync Delta", "< 2.4KB/s", SLATE),
    ]
    for i, (sl, sv, sc) in enumerate(slos):
        L.append(kpi_tile(784 + i * 195, by, 185, 84, sl, sv, sc))

    L.append("</svg>")
    return "\n".join(L)


# ==============================================================================
# 158 · Modern Optimizing Compiler & Tiered JIT Runtime (Nano repro)
# ==============================================================================
def gen_158_compiler_jit() -> str:
    W, H = 1600, 920
    L = header(
        W, H,
        "Modern Optimizing Compiler & Tiered JIT Runtime Architecture",
        "End-to-End Compilation Pipeline · SSA Optimization Passes · Code Generation & Speculative Runtime",
        "NANO REPRO · #158"
    )
    cols = [
        ("1. FRONTEND", INDIGO, [
            ("Source Code", "UTF-8 Stream / Modules", INDIGO),
            ("Lexer / Tokenizer", "DFA / Trivia / Comments", INDIGO),
            ("Pratt / RD Parser", "Precedence Climbing", INDIGO),
            ("AST Construction", "Typed Syntax Tree", INDIGO),
            ("Macro Expansion", "Hygienic Desugaring", INDIGO),
            ("Source Map & Spans", "Byte Offset Diagnostics", INDIGO),
        ]),
        ("2. SEMANTIC ANALYSIS", BLUE, [
            ("Symbol Resolution", "Lexical Scopes / Imports", BLUE),
            ("Type Inference", "Hindley-Milner / Unify", BLUE),
            ("Trait / Interface Solver", "Coherence & Dispatch", BLUE),
            ("Borrow Checker", "Lifetime Regions (NLL)", BLUE),
            ("Ownership & Move", "Drop Elaboration Graph", BLUE),
            ("Error Recovery", "Multi-Error Diagnostics", BLUE),
        ]),
        ("3. MID-END IR & OPT", TEAL, [
            ("HIR -> MIR Lowering", "CFG + SSA Form (Phi)", TEAL),
            ("MLIR Dialect Lowering", "Affine / Linalg / SCF", TEAL),
            ("LLVM IR Passes", "Inline / SCCP / GVN / LICM", TEAL),
            ("Escape Analysis", "Scalar Replacement", TEAL),
            ("Auto-Vectorization", "SIMD Loop Unrolling", TEAL),
            ("PGO Feedback", "Branch & Call Profiles", AMBER),
        ]),
        ("4. BACKEND CODEGEN", AMBER, [
            ("Instruction Selection", "DAG / GlobalISel", AMBER),
            ("Machine IR (MIR)", "Target-Specific Ops", AMBER),
            ("Register Allocation", "Graph-Color / Linear-Scan", AMBER),
            ("Peephole & Schedule", "Pipeline Latency Hide", AMBER),
            ("Target Emission", "x86-64 / ARM64 / WASM", AMBER),
            ("Linker & Relocation", "ELF / Mach-O / DWARF", AMBER),
        ]),
        ("5. TIERED JIT & GC", EMERALD, [
            ("Interpreter", "Fast Bytecode Startup", EMERALD),
            ("Baseline JIT + IC", "Inline Caches / Monomorphic", EMERALD),
            ("Optimizing JIT", "Speculative Types + Guards", EMERALD),
            ("OSR & Deopt Bailout", "Fallback to Interpreter", CORAL),
            ("Generational GC", "Concurrent Mark-Sweep", EMERALD),
            ("Safepoints & Maps", "Stack Maps / Read Barrier", EMERALD),
        ]),
    ]
    cw = 278
    cg = 30
    cy0 = 132
    ch = 602
    for idx, (ctitle, ccol, nodes) in enumerate(cols):
        cx = 44 + idx * (cw + cg)
        L.append(f'<rect x="{cx}" y="{cy0}" width="{cw}" height="{ch}" rx="12" fill="{BG}" stroke="{BORDER_DARK}" stroke-width="1.3"/>')
        L.append(f'<rect x="{cx}" y="{cy0}" width="{cw}" height="46" rx="12" fill="{ccol}"/>')
        L.append(f'<rect x="{cx}" y="{cy0+30}" width="{cw}" height="16" fill="{ccol}"/>')
        L.append(f'<text x="{cx+16}" y="{cy0+29}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#FFFFFF">{esc(ctitle)}</text>')
        ny = cy0 + 62
        for j, (nt, ns, na) in enumerate(nodes):
            nfill = CORAL_BG if na == CORAL else SURF
            nbd = CORAL_BD if na == CORAL else BORDER
            L.append(accent_card(cx + 14, ny, cw - 28, 72, nt, ns, "", na, nfill, nbd))
            if j < len(nodes) - 1:
                L.append(arrow_v(cx + cw // 2, ny + 72, ny + 88, MUTED, 1.4, 5))
            ny += 88
        if idx < len(cols) - 1:
            L.append(arrow_h(cx + cw + 2, cx + cw + cg - 2, cy0 + 23, ccol, 2.0, 6))
            L.append(arrow_h(cx + cw + 2, cx + cw + cg - 2, cy0 + 300, ccol, 1.8, 6))

    # Coral Deopt Bailout feedback arc inside Stage 5 (right edge)
    s5_rx = 44 + 4 * (cw + cg) + cw - 14
    L.append(f'<polyline points="{s5_rx},{cy0+362} {s5_rx+18},{cy0+362} {s5_rx+18},{cy0+98} {s5_rx+2},{cy0+98}" fill="none" stroke="{CORAL}" stroke-width="2.0"/>')
    L.append(arrow_h(s5_rx + 10, s5_rx - 1, cy0 + 98, CORAL, 2.0, 5.5))
    L.append(f'<text x="{s5_rx+20}" y="{cy0+234}" font-family="{FONT}" font-size="10" font-weight="700" fill="{CORAL}" transform="rotate(90 {s5_rx+20} {cy0+234})" text-anchor="middle">Deopt Bailout</text>')

    # Bottom Trade-off Chart + 4 KPIs
    by = 758
    L.append(f'<rect x="44" y="{by}" width="728" height="122" rx="10" fill="{BG}" stroke="{BORDER_DARK}" stroke-width="1.2"/>')
    L.append(f'<text x="64" y="{by+26}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{INK}">Compilation Tier Trade-off: Startup Latency vs Peak Throughput</text>')
    L.append(f'<line x1="120" y1="{by+96}" x2="730" y2="{by+96}" stroke="{MUTED}" stroke-width="1.4"/>')
    L.append(f'<line x1="120" y1="{by+96}" x2="120" y2="{by+40}" stroke="{MUTED}" stroke-width="1.4"/>')
    L.append(f'<polyline points="140,{by+86} 310,{by+86} 360,{by+68} 520,{by+68} 570,{by+48} 710,{by+48}" fill="none" stroke="{TEAL}" stroke-width="2.6"/>')
    for px, py, pl in [(225, by + 86, "Interpreter"), (440, by + 68, "Baseline JIT"), (640, by + 48, "Optimizing JIT")]:
        L.append(f'<circle cx="{px}" cy="{py}" r="5" fill="{SLATE}"/>')
        L.append(f'<text x="{px}" y="{py-10}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{INK}" text-anchor="middle">{esc(pl)}</text>')
    L.append(f'<text x="425" y="{by+113}" font-family="{FONT}" font-size="10.5" fill="{SUB}" text-anchor="middle">Peak Throughput / Execution Speed →</text>')

    kpis = [
        ("Cold Start", "< 15ms", INDIGO),
        ("SSA Opt Passes", "45+", TEAL),
        ("Deopt Rate", "< 0.2%", CORAL),
        ("GC Pause P99", "< 1.5ms", EMERALD),
    ]
    for i, (kl, kv, kc) in enumerate(kpis):
        L.append(kpi_tile(792 + i * 194, by + 18, 182, 86, kl, kv, kc))

    L.append("</svg>")
    return "\n".join(L)


# ==============================================================================
# 159 · Global Multi-Region Distributed Database Kernel (Nano repro)
# ==============================================================================
def gen_159_distributed_db() -> str:
    W, H = 1600, 920
    L = header(
        W, H,
        "Global Multi-Region Distributed Database Kernel Architecture",
        "Distributed SQL · Hybrid Time & 2PC · Multi-Raft Consensus · LSM-Tree Storage · Geo-Replication",
        "NANO REPRO · #159"
    )
    layers = [
        ("1. SQL & QUERY ENGINE LAYER", TEAL, [
            ("Client Wire Protocol", "PG / MySQL v8", TEAL),
            ("Parser & Binder", "AST & Catalog Lookup", TEAL),
            ("Cost-Based Optimizer", "Stats & Plan Search", TEAL),
            ("Vectorized Executor", "Batch / SIMD Eval", TEAL),
            ("Distributed Shuffle", "Hash Join / Agg", TEAL),
            ("Txn Coordinator", "Plan Dispatch", TEAL),
        ]),
        ("2. DISTRIBUTED TRANSACTION & TIME LAYER", BLUE, [
            ("MVCC Isolation", "Snapshot / Serializable", BLUE),
            ("HLC & TrueTime", "Uncertainty Window", BLUE),
            ("Parallel Commits", "2PC Protocol", BLUE),
            ("Write Intents", "Lock Table Records", AMBER),
            ("Deadlock Detection", "Conflict Retry Loop", CORAL),
        ]),
        ("3. CONSENSUS & SHARDING LAYER (MULTI-RAFT)", INDIGO, [
            ("Range Router", "Placement Driver", INDIGO),
            ("Multi-Raft Groups", "Leader/Follower/Learner", INDIGO),
            ("Leader Lease Reads", "Quorum Check", INDIGO),
            ("Fencing Tokens", "Split-Brain Guard", CORAL),
            ("Dynamic Split/Merge", "Auto Rebalancing", INDIGO),
        ]),
        ("4. STORAGE ENGINE (LSM-TREE)", SLATE, [
            ("Write-Ahead Log", "WAL & Group Commit", SLATE),
            ("MemTable Layers", "Active + Immutable", SLATE),
            ("SSTable Levels", "L0->Ln + Bloom Filter", SLATE),
            ("Compaction Engine", "Background Rate Limit", AMBER),
            ("Block Cache", "Direct I/O & Prefetch", SLATE),
        ]),
    ]
    lw = 1140
    ly = 132
    lh = 140
    lgap = 24
    for idx, (llabel, lcol, cards) in enumerate(layers):
        L.append(f'<rect x="44" y="{ly}" width="{lw}" height="{lh}" rx="12" fill="{BG}" stroke="{BORDER_DARK}" stroke-width="1.3"/>')
        L.append(f'<rect x="44" y="{ly}" width="6" height="{lh}" rx="3" fill="{lcol}"/>')
        L.append(f'<text x="66" y="{ly+26}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}">{esc(llabel)}</text>')
        n = len(cards)
        cw = (lw - 44 - (n - 1) * 14) // n
        for i, (ct, cs, ca) in enumerate(cards):
            cx = 66 + i * (cw + 14)
            cfill = CORAL_BG if ca == CORAL else SURF
            cbd = CORAL_BD if ca == CORAL else BORDER
            L.append(accent_card(cx, ly + 42, cw, 80, ct, cs, "", ca, cfill, cbd))
            if i < n - 1:
                L.append(arrow_h(cx + cw + 1, cx + cw + 13, ly + 82, MUTED, 1.4, 5))
        if idx < len(layers) - 1:
            for ax in [200, 500, 800, 1040]:
                L.append(arrow_v(ax, ly + lh, ly + lh + lgap, lcol, 1.5, 5.5))
        ly += lh + lgap

    # Right Pillar: 5. Geo-Replication & DR
    rx, ry, rw, rh = 1216, 132, 340, 632
    L.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="12" fill="{BG}" stroke="{BORDER_DARK}" stroke-width="1.3"/>')
    L.append(f'<rect x="{rx}" y="{ry}" width="6" height="{rh}" rx="3" fill="{TEAL}"/>')
    L.append(f'<text x="{rx+22}" y="{ry+30}" font-family="{FONT}" font-size="14" font-weight="700" fill="{INK}">5. Geo-Replication &amp; DR</text>')
    # Topology mini-panel
    L.append(f'<rect x="{rx+20}" y="{ry+52}" width="{rw-40}" height="240" rx="10" fill="{SURF}" stroke="{BORDER}" stroke-width="1.2"/>')
    L.append(f'<text x="{rx+rx*0+rw//2}" y="{ry+76}" font-family="{FONT}" font-size="12" font-weight="700" fill="{MUTED}" text-anchor="middle">Multi-Region Topology</text>')
    regions = [(rx + 84, ry + 130, "US-East"), (rx + 256, ry + 130, "EU-West"), (rx + 170, ry + 240, "AP-South")]
    L.append(arrow_h(rx + 130, rx + 210, ry + 130, TEAL, 1.6, 5))
    L.append(f'<text x="{rx+170}" y="{ry+120}" font-family="{FONT}" font-size="9.5" fill="{SUB}" text-anchor="middle">Sync Quorum</text>')
    L.append(f'<line x1="{rx+96}" y1="{ry+152}" x2="{rx+152}" y2="{ry+218}" stroke="{TEAL}" stroke-width="1.5"/>')
    L.append(f'<line x1="{rx+244}" y1="{ry+152}" x2="{rx+188}" y2="{ry+218}" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="4,3"/>')
    L.append(f'<text x="{rx+92}" y="{ry+198}" font-family="{FONT}" font-size="9" fill="{SUB}" text-anchor="middle">Sync</text>')
    L.append(f'<text x="{rx+252}" y="{ry+198}" font-family="{FONT}" font-size="9" fill="{SUB}" text-anchor="middle">Async Read</text>')
    for qx, qy, ql in regions:
        L.append(f'<rect x="{qx-44}" y="{qy-20}" width="88" height="40" rx="8" fill="{SURF}" stroke="{TEAL}" stroke-width="1.5"/>')
        L.append(f'<text x="{qx}" y="{qy+5}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{INK}" text-anchor="middle">{esc(ql)}</text>')

    L.append(accent_card(rx + 20, ry + 318, rw - 40, 82, "Cross-Region CDC Stream", "Changefeed to Kafka / Iceberg", "Zero-impact async tailing", TEAL))
    L.append(accent_card(rx + 20, ry + 422, rw - 40, 82, "Point-in-Time Recovery", "PITR & Incremental Snapshots", "S3 / GCS immutable backup", INDIGO))
    L.append(f'<rect x="{rx+20}" y="{ry+532}" width="{rw-40}" height="64" rx="10" fill="{SLATE}"/>')
    L.append(f'<text x="{rx+rw//2}" y="{ry+571}" font-family="{FONT}" font-size="15.5" font-weight="800" fill="#FFFFFF" text-anchor="middle">RPO = 0   |   RTO &lt; 30s</text>')

    # Arrows from left layers to right DR pillar
    for ay in [200, 366, 530, 694]:
        L.append(arrow_h(1184, 1216, ay, TEAL, 1.8, 5.5))

    # Bottom 4 SLO tiles
    slos = [
        ("Local Read P99", "< 4ms", TEAL),
        ("Cross-Region Write P99", "< 65ms", BLUE),
        ("Consistency Level", "External / Serializable", INDIGO),
        ("Availability SLA", "99.999%", SLATE),
    ]
    for i, (sl, sv, sc) in enumerate(slos):
        L.append(kpi_tile(44 + i * 384, 792, 360, 86, sl, sv, sc))

    L.append("</svg>")
    return "\n".join(L)


# ==============================================================================
# 160 · Modern Multi-Process Browser & V8 JS Engine Internals (Nano repro)
# ==============================================================================
def gen_160_browser_v8() -> str:
    W, H = 1600, 920
    L = header(
        W, H,
        "Modern Multi-Process Browser & V8 JS Engine Internals",
        "Chromium / Blink / V8 — Process Isolation, 120Hz Rendering Pipeline & Speculative JIT Compilation",
        "NANO REPRO · #160"
    )
    # Left Col: Browser Process & Network/Utility Process
    L.append(f'<rect x="44" y="132" width="290" height="310" rx="12" fill="{BG}" stroke="{BLUE}" stroke-width="1.6"/>')
    L.append(f'<text x="64" y="162" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}">Browser Process (Privileged)</text>')
    bp_items = ["UI / Chrome Shell", "Omnibox & Tab Manager", "Navigation & Site Isolation", "Cookie Jar & Permissions", "Storage Manager (Quota)"]
    for i, txt in enumerate(bp_items):
        L.append(accent_card(60, 180 + i * 50, 258, 40, txt, "", "", BLUE))

    L.append(f'<rect x="44" y="476" width="290" height="288" rx="12" fill="{BG}" stroke="{PURPLE}" stroke-width="1.6"/>')
    L.append(f'<text x="64" y="506" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}">Network &amp; Utility Processes</text>')
    np_items = ["HTTP/3 QUIC Stack", "DNS / TLS 1.3 Cache", "Service Worker Router", "Audio & Media Decode Sandbox"]
    for i, txt in enumerate(np_items):
        L.append(accent_card(60, 526 + i * 56, 258, 44, txt, "", "", PURPLE))

    L.append(arrow_v(189, 442, 476, MUTED, 1.5, 5, dashed=True))
    L.append(f'<text x="200" y="463" font-family="{FONT}" font-size="10" font-weight="600" fill="{SUB}">Mojo IPC</text>')

    # Center: Renderer Process (Sandboxed, Per-Site)
    rx, ry, rw, rh = 400, 132, 800, 632
    L.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="12" fill="#FFF7F5" stroke="{CORAL}" stroke-width="1.8" stroke-dasharray="7,4"/>')
    L.append(f'<text x="{rx+22}" y="{ry+30}" font-family="{FONT}" font-size="14" font-weight="700" fill="{INK}">Renderer Process (Sandboxed · Per-Origin Site Isolation)</text>')

    # Rendering Pipeline sub-box
    L.append(f'<rect x="{rx+22}" y="{ry+48}" width="{rw-44}" height="240" rx="10" fill="{SURF}" stroke="{BORDER_DARK}" stroke-width="1.2"/>')
    L.append(f'<rect x="{rx+22}" y="{ry+48}" width="6" height="240" rx="3" fill="{TEAL}"/>')
    L.append(f'<text x="{rx+42}" y="{ry+76}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}">Rendering Pipeline (120Hz / 8.3ms Frame Budget)</text>')
    pipe = ["HTML -> DOM", "CSS -> CSSOM", "Style -> Layout", "Layer Tree", "Paint List"]
    pw = 128
    for i, st in enumerate(pipe):
        px = rx + 42 + i * (pw + 18)
        L.append(accent_card(px, ry + 102, pw, 62, st, "", "", TEAL))
        if i < len(pipe) - 1:
            L.append(arrow_h(px + pw + 1, px + pw + 17, ry + 133, TEAL, 1.5, 5))
    L.append(f'<rect x="{rx+42}" y="{ry+192}" width="{rw-84}" height="64" rx="8" fill="{BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    L.append(f'<rect x="{rx+42}" y="{ry+192}" width="6" height="64" rx="3" fill="{CORAL}"/>')
    L.append(f'<text x="{rx+rw//2}" y="{ry+230}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{INK}" text-anchor="middle">Main Thread Event Loop (Tasks · Microtasks · requestAnimationFrame)</text>')

    # V8 JS Engine sub-box
    L.append(f'<rect x="{rx+22}" y="{ry+312}" width="{rw-44}" height="298" rx="10" fill="{SURF}" stroke="{BORDER_DARK}" stroke-width="1.2"/>')
    L.append(f'<rect x="{rx+22}" y="{ry+312}" width="6" height="298" rx="3" fill="{AMBER}"/>')
    L.append(f'<text x="{rx+42}" y="{ry+340}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}">V8 JavaScript Engine (4-Tier Speculative JIT)</text>')
    v8s = [
        ("Parser & AST", "Syntax/Scope", SLATE),
        ("Ignition", "Bytecode Interp", BLUE),
        ("Sparkplug", "Fast Non-Opt", INDIGO),
        ("Maglev", "Mid-Tier SSA", AMBER),
        ("TurboFan", "Opt Speculative", CORAL),
    ]
    for i, (vt, vs, va) in enumerate(v8s):
        vx = rx + 42 + i * (pw + 18)
        L.append(accent_card(vx, ry + 366, pw, 72, vt, vs, "", va))
        if i < len(v8s) - 1:
            L.append(arrow_h(vx + pw + 1, vx + pw + 17, ry + 402, MUTED, 1.5, 5))

    # Feedback Vector & Orinoco GC
    L.append(accent_card(rx + 280, ry + 498, 210, 74, "Feedback Vector & ICs", "Type Profile / Call Sites", "Drives Speculation", INDIGO))
    L.append(accent_card(rx + 516, ry + 498, 236, 74, "Orinoco GC", "Scavenge + Mark-Compact", "Concurrent Sweeping", PURPLE))

    # FIXED Deoptimization Bailout arrow originating DIRECTLY from TurboFan -> Ignition!
    tf_x = rx + 42 + 4 * (pw + 18) + pw // 2
    ig_x = rx + 42 + 1 * (pw + 18) + pw // 2
    L.append(f'<polyline points="{tf_x},{ry+438} {tf_x},{ry+474} {ig_x},{ry+474} {ig_x},{ry+444}" fill="none" stroke="{CORAL}" stroke-width="2.2"/>')
    L.append(arrow_v(ig_x, ry + 452, ry + 439, CORAL, 2.2, 6))
    L.append(f'<rect x="{rx+316}" y="{ry+460}" width="188" height="24" rx="12" fill="{CORAL_BG}" stroke="{CORAL}" stroke-width="1"/>')
    L.append(f'<text x="{rx+410}" y="{ry+476}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{CORAL}" text-anchor="middle">Deoptimization Bailout</text>')

    # Right Col: GPU & Compositor Process
    L.append(f'<rect x="1266" y="132" width="290" height="632" rx="12" fill="{BG}" stroke="{PURPLE}" stroke-width="1.6"/>')
    L.append(f'<text x="1286" y="162" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}">GPU &amp; Compositor Process</text>')
    gpus = [
        ("Compositor Thread", "Tiling & Raster Pool", PURPLE),
        ("Display List -> Tiles", "Texture Upload", PURPLE),
        ("Skia / Ganesh / Graphite", "GPU Acceleration", INDIGO),
        ("Viz Frame Aggregator", "Surface Composition", BLUE),
        ("Swapchain -> 120Hz", "Vulkan / Metal / DX12", TEAL),
    ]
    for i, (gt, gs, ga) in enumerate(gpus):
        gy = 192 + i * 112
        L.append(accent_card(1286, gy, 250, 74, gt, gs, "", ga))
        if i < len(gpus) - 1:
            L.append(arrow_v(1411, gy + 74, gy + 112, PURPLE, 1.5, 5.5))

    # Mojo IPC horizontal arrows
    L.append(arrow_h(334, 400, 290, MUTED, 1.6, 5.5, dashed=True))
    L.append(f'<text x="367" y="280" font-family="{FONT}" font-size="10" font-weight="600" fill="{SUB}" text-anchor="middle">Mojo IPC</text>')
    L.append(arrow_h(334, 400, 620, MUTED, 1.6, 5.5, dashed=True))
    L.append(f'<text x="367" y="610" font-family="{FONT}" font-size="10" font-weight="600" fill="{SUB}" text-anchor="middle">Mojo IPC</text>')
    L.append(arrow_h(1200, 1266, 448, MUTED, 1.6, 5.5, dashed=True))
    L.append(f'<text x="1233" y="438" font-family="{FONT}" font-size="10" font-weight="600" fill="{SUB}" text-anchor="middle">Mojo IPC</text>')

    # Bottom 4 KPIs
    kpis = [
        ("Frame Budget", "8.3ms @ 120Hz", TEAL),
        ("Site Isolation", "Per-Origin Process", BLUE),
        ("V8 Tiers", "4 (Ignition -> TurboFan)", AMBER),
        ("Sandbox", "Seccomp / Seatbelt", CORAL),
    ]
    for i, (kl, kv, kc) in enumerate(kpis):
        L.append(kpi_tile(44 + i * 384, 792, 360, 86, kl, kv, kc))

    L.append("</svg>")
    return "\n".join(L)


# ==============================================================================
# 161 · Geospatial Tech Hub & Radiation Cluster Map (Editorial Infographic)
# ==============================================================================
def gen_161_geo_cluster_map() -> str:
    W, H = 1600, 960
    L = header(
        W, H,
        "AI & Robotics Innovation Hub — Geospatial Cluster & Radiation Map",
        "通用科技集群地理落点与高校 20km 辐射圈 · 径向引线标注 · 分类图例 · 底部核心 KPI 卡片（参考信息图范式）",
        "INFOGRAPHIC · #161"
    )
    # Map water/land backdrop (abstract editorial bay)
    L.append(f'<rect x="44" y="130" width="1170" height="668" rx="14" fill="#EEF2F6" stroke="{BORDER_DARK}" stroke-width="1.3"/>')
    # Landmass polygons (clean stylized geography)
    L.append('<polygon points="44,130 560,130 620,270 590,410 680,530 820,620 960,720 1214,720 1214,798 44,798" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>')
    L.append('<polygon points="820,130 1214,130 1214,560 1050,510 920,400 840,260" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>')
    L.append(f'<text x="740" y="340" font-family="{FONT}" font-size="22" font-weight="700" fill="#94A3B8" text-anchor="middle">Innovation Bay</text>')

    # Two University 20km Radiation Circles (no opacity - soft solid/dashed ring)
    L.append(f'<circle cx="910" cy="250" r="115" fill="none" stroke="{INDIGO}" stroke-width="1.8" stroke-dasharray="6,5"/>')
    L.append(f'<circle cx="910" cy="250" r="12" fill="{INDIGO}"/>')
    L.append(f'<text x="874" y="220" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{INDIGO}" text-anchor="middle">North Campus (20km)</text>')

    L.append(f'<circle cx="540" cy="560" r="150" fill="none" stroke="{CORAL}" stroke-width="1.8" stroke-dasharray="6,5"/>')
    L.append(f'<circle cx="540" cy="560" r="12" fill="{CORAL}"/>')
    L.append(f'<text x="540" y="592" font-family="{FONT}" font-size="13" font-weight="700" fill="{CORAL}" text-anchor="middle">South Valley Lab (20km)</text>')

    # Highway spine
    L.append('<polyline points="420,150 510,330 560,520 710,670 980,740" fill="none" stroke="#CBD5E1" stroke-width="5"/>')

    # Nodes with radial leader lines to left/right margins
    left_nodes = [
        (510, 210, 120, 190, CORAL, "H1", "Humanoid Lab A · 人形"),
        (480, 270, 120, 252, BLUE, "F1", "Foundation AI · 具身大模型"),
        (520, 340, 120, 314, TEAL, "L1", "Logistics Bot · 仓储"),
        (500, 410, 120, 376, AMBER, "S1", "Home Service · 家用"),
        (485, 480, 120, 438, PURPLE, "C1", "Sensor & LiDAR · 传感"),
        (520, 560, 120, 500, EMERALD, "D1", "Drone Delivery · 无人机"),
    ]
    right_nodes = [
        (890, 290, 1080, 220, INDIGO, "R1", "Perception SDK"),
        (930, 355, 1080, 290, BLUE, "A1", "World Model Core"),
        (850, 480, 1080, 360, CORAL, "H2", "Actuator Robotics"),
        (760, 570, 1080, 430, TEAL, "I1", "Industrial Arm"),
        (810, 650, 1080, 500, AMBER, "M1", "Mobility Auto"),
        (920, 690, 1080, 570, PURPLE, "C2", "Edge AI Silicon"),
    ]
    for nx, ny, lx, ly, col, code, label in left_nodes:
        L.append(f'<line x1="{nx}" y1="{ny}" x2="{lx+188}" y2="{ly}" stroke="#94A3B8" stroke-width="1.2"/>')
        L.append(f'<circle cx="{nx}" cy="{ny}" r="7" fill="{col}" stroke="#FFFFFF" stroke-width="2"/>')
        L.append(f'<rect x="{lx-56}" y="{ly-18}" width="244" height="36" rx="18" fill="{SURF}" stroke="{col}" stroke-width="1.4"/>')
        L.append(f'<circle cx="{lx-38}" cy="{ly}" r="12" fill="{col}"/>')
        L.append(f'<text x="{lx-38}" y="{ly+4}" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{code}</text>')
        L.append(f'<text x="{lx-20}" y="{ly+4}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{INK}">{esc(label)}</text>')

    for nx, ny, lx, ly, col, code, label in right_nodes:
        L.append(f'<line x1="{nx}" y1="{ny}" x2="{lx-110}" y2="{ly}" stroke="#94A3B8" stroke-width="1.2"/>')
        L.append(f'<circle cx="{nx}" cy="{ny}" r="7" fill="{col}" stroke="#FFFFFF" stroke-width="2"/>')
        L.append(f'<rect x="{lx-110}" y="{ly-18}" width="218" height="36" rx="18" fill="{SURF}" stroke="{col}" stroke-width="1.4"/>')
        L.append(f'<circle cx="{lx-92}" cy="{ly}" r="12" fill="{col}"/>')
        L.append(f'<text x="{lx-92}" y="{ly+4}" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{code}</text>')
        L.append(f'<text x="{lx-74}" y="{ly+4}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{INK}">{esc(label)}</text>')

    # Inset cluster box bottom-left
    L.append(f'<rect x="64" y="576" width="290" height="200" rx="10" fill="{SURF}" stroke="{BORDER_DARK}" stroke-width="1.3"/>')
    L.append(f'<text x="82" y="604" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{INK}">高密度核心区放大（6 家代表节点）</text>')
    inset = [("1", "Autonomous Fleet", EMERALD), ("2", "Warehouse UAV", TEAL), ("3", "Site Layout Bot", AMBER), ("4", "Dexterous Hand", INDIGO), ("5", "VLA Policy Engine", BLUE), ("6", "Force-Ctrl Arm", CORAL)]
    for i, (num, nm, nc) in enumerate(inset):
        iy = 630 + i * 24
        L.append(f'<circle cx="90" cy="{iy-4}" r="8" fill="{nc}"/>')
        L.append(f'<text x="90" y="{iy}" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{num}</text>')
        L.append(f'<text x="108" y="{iy}" font-family="{FONT}" font-size="11" fill="{MUTED}">{esc(nm)}</text>')

    # Right Category Legend panel
    L.append(f'<rect x="1238" y="130" width="318" height="320" rx="12" fill="{BG}" stroke="{BORDER_DARK}" stroke-width="1.3"/>')
    L.append(f'<text x="1260" y="164" font-family="{FONT}" font-size="14" font-weight="700" fill="{INK}">集群分类统计（示例数据）</text>')
    cats = [
        (CORAL, "人形机器人 (Humanoid)", "6"),
        (AMBER, "服务 / 家用 / 配送", "10"),
        (TEAL, "工业 / 物流 / 农业", "16"),
        (EMERALD, "无人机 / 自动驾驶", "12"),
        (BLUE, "具身大模型与软件", "13"),
        (PURPLE, "传感器 / 芯片 / 部件", "7"),
        (SLATE, "平台型科技生态", "3"),
    ]
    for i, (cc, cl, cn) in enumerate(cats):
        cy = 198 + i * 33
        L.append(f'<circle cx="1268" cy="{cy-4}" r="6" fill="{cc}"/>')
        L.append(f'<text x="1284" y="{cy}" font-family="{FONT}" font-size="12" fill="{MUTED}">{esc(cl)}</text>')
        L.append(f'<text x="1530" y="{cy}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{INK}" text-anchor="end">{cn}</text>')

    # Method note card
    L.append(f'<rect x="1238" y="472" width="318" height="326" rx="12" fill="{BG}" stroke="{BORDER_DARK}" stroke-width="1.3"/>')
    L.append(f'<text x="1260" y="506" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}">地图信息图设计公式</text>')
    tips = [
        "1. 底图做极简抽象（水域 + 陆地 + 主干线）",
        "2. 2 个核心高校 / 枢纽 20km 辐射虚线圆",
        "3. 密集点位用径向引线引出到左右空白带",
        "4. 超密子区单独拉出编号放大框 (Inset)",
        "5. 右上角分类色点 + 精确计数形成对照",
        "6. 底部 4 张大数字 KPI 卡一秒给结论",
    ]
    for i, tp in enumerate(tips):
        L.append(f'<text x="1260" y="{544+i*36}" font-family="{FONT}" font-size="11.5" fill="{MUTED}">{esc(tp)}</text>')

    # Bottom 4 KPI stat cards
    stats = [
        ("集群上榜节点", "67 家", SLATE),
        ("北区高校 20km", "17 家", INDIGO),
        ("南谷枢纽 20km", "38 家", BLUE),
        ("人形本体赛道", "6 家", CORAL),
    ]
    for i, (sl, sv, sc) in enumerate(stats):
        L.append(kpi_tile(44 + i * 384, 824, 360, 96, sl, sv, sc))

    L.append("</svg>")
    return "\n".join(L)


# ==============================================================================
# 162 · 500+ Node Enterprise Digital Mega-Atlas (Stress-Test Board)
# ==============================================================================
def gen_162_mega_atlas_500() -> str:
    W, H = 3600, 2200
    L = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="20" fill="{BG}"/>',
        f'<rect x="24" y="24" width="{W-48}" height="{H-48}" rx="18" fill="{SURF}" stroke="{BORDER}" stroke-width="2"/>',
        f'<rect x="24" y="24" width="{W-48}" height="120" rx="18" fill="{SLATE}"/>',
        f'<rect x="24" y="100" width="{W-48}" height="44" fill="{SLATE}"/>',
        f'<text x="72" y="80" font-family="{FONT}" font-size="38" font-weight="700" fill="#FFFFFF">Enterprise Digital Mega-Atlas · 504 节点全景压测图（6 层 × 24 域）</text>',
        f'<text x="72" y="122" font-family="{FONT}" font-size="20" fill="#CBD5E1">Feishu Native Whiteboard Density Stress-Test · 真实验证飞书画板单图数百节点渲染上限与可编辑性能</text>',
        f'<rect x="{W-360}" y="58" width="290" height="50" rx="25" fill="{SLATE2}" stroke="#475569" stroke-width="1.5"/>',
        f'<text x="{W-215}" y="90" font-family="{FONT}" font-size="18" font-weight="700" fill="#93C5FD" text-anchor="middle">STRESS TEST · 504 NODES</text>',
    ]
    tiers = [
        ("L1 · 触点与渠道层 (Touchpoints)", BLUE, ["Web 门户", "iOS 客户端", "Android 客户端", "小程序生态"]),
        ("L2 · 增长与用户运营层 (Growth)", INDIGO, ["拉新获客", "会员权益", "营销触达", "内容社区"]),
        ("L3 · 核心业务中台层 (Business)", TEAL, ["商品中心", "交易订单", "支付结算", "履约调度"]),
        ("L4 · 数据与 AI 智能层 (Data & AI)", PURPLE, ["数仓治理", "特征平台", "推荐排序", "Agent 平台"]),
        ("L5 · 研发与质量效能层 (DevEx)", AMBER, ["CI/CD 流水线", "可观测监控", "发布灰度", "安全合规"]),
        ("L6 · 云原生基础设施层 (Infra)", SLATE, ["容器调度", "存储引擎", "网络网关", "多活容灾"]),
    ]
    # 6 tiers x 4 domains x 21 leaf nodes (3 cols x 7 rows) = 504 leaf nodes!
    total_nodes = 0
    ty = 180
    th = 304
    tgap = 20
    for ti, (tname, tcol, doms) in enumerate(tiers):
        L.append(f'<rect x="64" y="{ty}" width="{W-128}" height="{th}" rx="14" fill="{BG}" stroke="{BORDER_DARK}" stroke-width="1.6"/>')
        L.append(f'<rect x="64" y="{ty}" width="10" height="{th}" rx="5" fill="{tcol}"/>')
        L.append(f'<text x="92" y="{ty+34}" font-family="{FONT}" font-size="20" font-weight="700" fill="{INK}">{esc(tname)}</text>')
        dw = 830
        dgap = 22
        for di, dname in enumerate(doms):
            dx = 92 + di * (dw + dgap)
            dy = ty + 48
            dh = th - 64
            L.append(f'<rect x="{dx}" y="{dy}" width="{dw}" height="{dh}" rx="10" fill="{SURF}" stroke="{BORDER}" stroke-width="1.2"/>')
            L.append(f'<text x="{dx+14}" y="{dy+24}" font-family="{FONT}" font-size="14" font-weight="700" fill="{tcol}">{esc(dname)}</text>')
            # 3 cols x 7 rows = 21 leaf module pills
            nw = 258
            nh = 24
            for r in range(7):
                for c in range(3):
                    total_nodes += 1
                    nx = dx + 14 + c * (nw + 14)
                    ny = dy + 36 + r * (nh + 5)
                    is_hot = (total_nodes % 19 == 0)
                    nf = CORAL_BG if is_hot else "#F8FAFC"
                    nb = CORAL if is_hot else BORDER_DARK
                    L.append(f'<rect x="{nx}" y="{ny}" width="{nw}" height="{nh}" rx="4" fill="{nf}" stroke="{nb}" stroke-width="0.9"/>')
                    L.append(f'<rect x="{nx}" y="{ny}" width="4" height="{nh}" rx="2" fill="{CORAL if is_hot else tcol}"/>')
                    L.append(f'<text x="{nx+12}" y="{ny+16}" font-family="{FONT}" font-size="11" font-weight="600" fill="{INK}">{esc(f"M{total_nodes:03d} · {dname[:2]}能力_{r+1}-{c+1}")}</text>')
        ty += th + tgap

    L.append(f'<text x="72" y="{H-46}" font-family="{FONT}" font-size="16" font-weight="600" fill="{MUTED}">Total leaf nodes rendered: {total_nodes} | Domains: 24 | Tiers: 6 | Coral highlights: {total_nodes // 19} priority bottleneck modules</text>')
    L.append("</svg>")
    return "\n".join(L)


# ==============================================================================
# 163 · Excalidraw Hand-Drawn Style + AI Streaming JSON Pipeline
# ==============================================================================
def gen_163_excalidraw_pipeline() -> str:
    W, H = 1520, 860
    L = header(
        W, H,
        "Excalidraw 手绘风技术图 + AI 流式 JSON 画图管线",
        "蒸馏自腾讯云 AI+Excalidraw 实践：6 大图元原语 · 粗手绘边框 · 流式 Brace-Depth JSON 实时渲染",
        "COMMUNITY TOOL · #163"
    )
    # Left / Top: Streaming AI -> Excalidraw 3-Stage Pipeline (parchment-tinted playful canvas)
    L.append(f'<rect x="44" y="132" width="1432" height="330" rx="14" fill="#FFFDF7" stroke="#E5DEC9" stroke-width="1.6"/>')
    L.append(f'<text x="72" y="168" font-family="{FONT}" font-size="16" font-weight="700" fill="{INK}">A. 流式自然语言 → Excalidraw 画板架构（无 Markdown 围栏实时解析）</text>')

    stages = [
        (76, "1. 用户自然语言输入", "“画 Redis 单线程模型”", "#E7F5FF", "#1971C2", "Prompt 约束：禁输出 ```"),
        (416, "2. LLM 流式吐出 JSON", "{\"type\":\"rectangle\",...}", "#FFF4E6", "#D9480F", "逐对象流式输出"),
        (756, "3. Brace-Depth Parser", "括号深度栈实时切分", "#EBFBEE", "#2B8A3E", "补全默认值 / 宽高计算"),
        (1096, "4. Excalidraw Canvas", "roughness=1 · 随机 seed", "#F3F0FF", "#6741D9", "双端文字绑定实时上屏"),
    ]
    for i, (sx, st, ss, sbg, sbd, note) in enumerate(stages):
        # Playful sketchy double-stroke effect
        L.append(f'<rect x="{sx+3}" y="206" width="290" height="148" rx="14" fill="{sbd}"/>')
        L.append(f'<rect x="{sx}" y="203" width="290" height="148" rx="14" fill="{sbg}" stroke="#1E1E1E" stroke-width="2.2"/>')
        L.append(f'<text x="{sx+145}" y="250" font-family="{FONT}" font-size="15.5" font-weight="700" fill="#1E1E1E" text-anchor="middle">{esc(st)}</text>')
        L.append(f'<text x="{sx+145}" y="286" font-family="{FONT}" font-size="12.5" fill="#495057" text-anchor="middle">{esc(ss)}</text>')
        L.append(f'<rect x="{sx+36}" y="308" width="218" height="28" rx="14" fill="#FFFFFF" stroke="{sbd}" stroke-width="1.3"/>')
        L.append(f'<text x="{sx+145}" y="326" font-family="{FONT}" font-size="11" font-weight="600" fill="{sbd}" text-anchor="middle">{esc(note)}</text>')
        if i < len(stages) - 1:
            L.append(arrow_h(sx + 294, sx + 338, 277, "#1E1E1E", 2.4, 8))

    L.append(f'<text x="72" y="424" font-family="{FONT}" font-size="12.5" fill="#5C5F66">工程关键：中文字符宽于英文，自动计算 textWidth 避免文字溢出边框；实时解析需容忍半截 JSON 字符串。</text>')

    # Bottom: 6 Primitive Archetypes + Style Spec
    L.append(f'<rect x="44" y="486" width="1432" height="330" rx="14" fill="{BG}" stroke="{BORDER_DARK}" stroke-width="1.4"/>')
    L.append(f'<text x="72" y="522" font-family="{FONT}" font-size="16" font-weight="700" fill="{INK}">B. Excalidraw 6 大核心图元原语（JSON Element Types）与视觉默认值</text>')

    prims = [
        (76, "rectangle", "模块 / 服务节点", "#A5D8FF", "#1971C2"),
        (306, "ellipse", "起止 / 角色 / 数据库", "#B2F2BB", "#2F9E44"),
        (536, "diamond", "条件分支 / 网关判断", "#FFEC99", "#F08C00"),
        (766, "text", "中文标注 / 标题注释", "#FFFFFF", "#1E1E1E"),
        (996, "arrow", "相对坐标连线与绑定", "#FFC9C9", "#E03131"),
        (1226, "line", "分隔线 / 虚线边界", "#E5DBFF", "#7048E8"),
    ]
    for px, ptype, pdesc, pbg, pbd in prims:
        L.append(f'<rect x="{px}" y="548" width="206" height="162" rx="12" fill="{SURF}" stroke="{BORDER}" stroke-width="1.3"/>')
        if ptype == "rectangle":
            L.append(f'<rect x="{px+52}" y="576" width="102" height="58" rx="8" fill="{pbg}" stroke="#1E1E1E" stroke-width="2.2"/>')
        elif ptype == "ellipse":
            L.append(f'<ellipse cx="{px+103}" cy="605" rx="54" ry="30" fill="{pbg}" stroke="#1E1E1E" stroke-width="2.2"/>')
        elif ptype == "diamond":
            L.append(f'<polygon points="{px+103},568 {px+156},605 {px+103},642 {px+50},605" fill="{pbg}" stroke="#1E1E1E" stroke-width="2.2"/>')
        elif ptype == "text":
            L.append(f'<text x="{px+103}" y="614" font-family="{FONT}" font-size="22" font-weight="700" fill="#1E1E1E" text-anchor="middle">Abc 中文</text>')
        elif ptype == "arrow":
            L.append(arrow_h(px + 42, px + 164, 605, pbd, 2.8, 9))
        else:
            L.append(f'<line x1="{px+42}" y1="605" x2="{px+164}" y2="605" stroke="{pbd}" stroke-width="2.8" stroke-dasharray="8,5"/>')
        L.append(f'<text x="{px+103}" y="668" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}" text-anchor="middle">{ptype}</text>')
        L.append(f'<text x="{px+103}" y="692" font-family="{FONT}" font-size="11" fill="{SUB}" text-anchor="middle">{esc(pdesc)}</text>')

    L.append(f'<rect x="76" y="732" width="1356" height="58" rx="10" fill="{SLATE}"/>')
    L.append(f'<text x="754" y="767" font-family="{FONT}" font-size="13" font-weight="600" fill="#E2E8F0" text-anchor="middle">默认视觉签名：strokeColor=&quot;#1e1e1e&quot;  ·  strokeWidth=2  ·  roughness=1 (手绘抖动)  ·  fillStyle=&quot;solid&quot;  ·  Keynote 草图替代：羊皮纸底色 + 手札体</text>')
    L.append("</svg>")
    return "\n".join(L)


# ==============================================================================
# 164 · Draw.io / diagrams.net Cloud-Native Multi-AZ VPC Architecture
# ==============================================================================
def gen_164_drawio_cloud_vpc() -> str:
    W, H = 1520, 880
    L = header(
        W, H,
        "Draw.io / diagrams.net · 经典云原生多可用区 VPC 架构",
        "嵌套容器范式：Region → VPC → AZ-a / AZ-b → Public / Private / Data Subnets → 托管网关与灾备",
        "COMMUNITY TOOL · #164"
    )
    # Edge / Internet top row
    L.append(accent_card(44, 134, 240, 74, "Users & Mobile Clients", "HTTPS / HTTP/3", "Global Traffic", SLATE))
    L.append(accent_card(336, 134, 260, 74, "Route 53 / Cloud DNS", "Geo-Routing + HealthCheck", "Anycast Edge", BLUE))
    L.append(accent_card(648, 134, 260, 74, "WAF & CDN Edge Shield", "DDoS / Bot Protection", "TLS 1.3 Offload", CORAL, CORAL_BG, CORAL_BD))
    L.append(accent_card(960, 134, 260, 74, "API Gateway / ALB", "JWT Auth · Rate Limit", "Multi-AZ Entry", INDIGO))
    L.append(accent_card(1272, 134, 204, 74, "SIEM / OTel Ops", "Metrics · Logs · Trace", "CloudWatch / Prom", AMBER))
    for x1, x2 in [(284, 336), (596, 648), (908, 960)]:
        L.append(arrow_h(x1, x2, 171, BLUE, 2.0, 6))

    # Region & VPC Outer Container
    L.append(f'<rect x="44" y="246" width="1432" height="588" rx="14" fill="#F8FAFC" stroke="{BLUE}" stroke-width="2" stroke-dasharray="10,5"/>')
    L.append(f'<rect x="64" y="232" width="320" height="28" rx="6" fill="{BLUE}"/>')
    L.append(f'<text x="224" y="251" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">Cloud Region · Production VPC (10.0.0.0/16)</text>')

    L.append(arrow_v(1090, 208, 286, INDIGO, 2.0, 6.5))

    # Two AZ containers
    for az_idx, (az_x, az_name, db_role) in enumerate([(74, "Availability Zone A (Primary)", "RDS Primary · Sync Write"), (782, "Availability Zone B (Standby)", "RDS Standby · Auto Failover")]):
        L.append(f'<rect x="{az_x}" y="286" width="664" height="516" rx="12" fill="{SURF}" stroke="{INDIGO}" stroke-width="1.6" stroke-dasharray="6,4"/>')
        L.append(f'<text x="{az_x+22}" y="316" font-family="{FONT}" font-size="14" font-weight="700" fill="{INDIGO}">{esc(az_name)}</text>')

        # Public Subnet
        L.append(f'<rect x="{az_x+20}" y="336" width="624" height="118" rx="10" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="1.3"/>')
        L.append(f'<text x="{az_x+36}" y="360" font-family="{FONT}" font-size="12" font-weight="700" fill="{EMERALD}">Public Subnet (10.0.{az_idx*10+1}.0/24)</text>')
        L.append(accent_card(az_x + 36, 374, 280, 64, "NAT Gateway", "Egress Elastic IP", "", EMERALD))
        L.append(accent_card(az_x + 344, 374, 280, 64, "Ingress NLB Node", "TCP/TLS Passthrough", "", EMERALD))

        # Private App Subnet
        L.append(f'<rect x="{az_x+20}" y="476" width="624" height="148" rx="10" fill="#EFF6FF" stroke="{BLUE}" stroke-width="1.3"/>')
        L.append(f'<text x="{az_x+36}" y="500" font-family="{FONT}" font-size="12" font-weight="700" fill="{BLUE}">Private App Subnet · EKS / K8s Cluster (10.0.{az_idx*10+2}.0/24)</text>')
        L.append(accent_card(az_x + 36, 518, 184, 84, "Core API Pods", "HPA 4–32 Replicas", "Go / Java gRPC", BLUE))
        L.append(accent_card(az_x + 240, 518, 184, 84, "Worker & Async", "Kafka Consumers", "Idempotent Jobs", BLUE))
        L.append(accent_card(az_x + 444, 518, 180, 84, "Service Mesh", "mTLS / Sidecar", "Envoy / Istio", INDIGO))

        # Isolated Data Subnet
        L.append(f'<rect x="{az_x+20}" y="646" width="624" height="134" rx="10" fill="#FFFBEB" stroke="{AMBER}" stroke-width="1.3"/>')
        L.append(f'<text x="{az_x+36}" y="670" font-family="{FONT}" font-size="12" font-weight="700" fill="{AMBER}">Isolated Data Subnet · No Direct Internet (10.0.{az_idx*10+3}.0/24)</text>')
        L.append(accent_card(az_x + 36, 688, 280, 74, db_role, "PostgreSQL 16 · Multi-AZ", "Encrypted KMS", AMBER))
        L.append(accent_card(az_x + 344, 688, 280, 74, "Redis Cluster Node", "Sub-ms Session / Cache", "TLS In-Transit", TEAL))

        # Intra-AZ vertical flow
        L.append(arrow_v(az_x + 484, 438, 476, EMERALD, 1.8, 6))
        L.append(arrow_v(az_x + 176, 602, 688, AMBER, 1.8, 6))
        L.append(arrow_v(az_x + 484, 602, 688, TEAL, 1.8, 6))

    # Cross-AZ Sync Replication arrow
    L.append(arrow_h(718, 802, 725, CORAL, 2.2, 6.5))
    L.append(f'<rect x="720" y="692" width="80" height="22" rx="11" fill="{CORAL_BG}" stroke="{CORAL}" stroke-width="1"/>')
    L.append(f'<text x="760" y="707" font-family="{FONT}" font-size="10" font-weight="700" fill="{CORAL}" text-anchor="middle">Sync WAL</text>')

    L.append("</svg>")
    return "\n".join(L)


def main():
    jobs = [
        ("157-nano-mmo-game-engine-arch.svg", gen_157_mmo_game_arch),
        ("158-nano-compiler-jit-arch.svg", gen_158_compiler_jit),
        ("159-nano-distributed-db-kernel.svg", gen_159_distributed_db),
        ("160-nano-browser-v8-internals.svg", gen_160_browser_v8),
        ("161-infographic-geospatial-cluster-map.svg", gen_161_geo_cluster_map),
        ("162-mega-atlas-500-nodes.svg", gen_162_mega_atlas_500),
        ("163-tool-excalidraw-sketch-arch.svg", gen_163_excalidraw_pipeline),
        ("164-tool-drawio-cloud-vpc-arch.svg", gen_164_drawio_cloud_vpc),
    ]
    for fname, fn in jobs:
        svg = fn()
        p = OUT_DIR / fname
        p.write_text(svg, encoding="utf-8")
        # Strict XML parse check
        ET.parse(p)
        print(f"OK {fname} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
