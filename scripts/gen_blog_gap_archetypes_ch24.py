#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Chapter 24 (#235-#237 real-corpus gap archetype templates) in pure English,
100% Feishu-compatible SVG (zero forbidden tags/attrs, zero opacity, <polygon> arrowheads only).
"""
import json
import math
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "sources"
W, H = 1520, 796
FONT = "Helvetica Neue, Arial, PingFang SC, sans-serif"
MONO = "Menlo, Consolas, monospace"

C = {
    "bg": "#FAFAF9",
    "card": "#FFFFFF",
    "muted": "#F8FAFC",
    "line": "#E2E8F0",
    "border": "#CBD5E1",
    "ink": "#0F172A",
    "body": "#334155",
    "sub": "#64748B",
    "blue": "#1D4ED8",
    "blue_bg": "#EFF6FF",
    "blue_bd": "#BFDBFE",
    "teal": "#0F766E",
    "teal_bg": "#F0FDFA",
    "teal_bd": "#99F6E4",
    "amber": "#B45309",
    "amber_bg": "#FFFBEB",
    "amber_bd": "#FDE68A",
    "red": "#B91C1C",
    "red_bg": "#FEF2F2",
    "red_bd": "#FECACA",
}


def t(x, y, s, size=12, fill=C["ink"], weight="600", anchor="start", font=FONT):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(str(s))}</text>'


def rect(x, y, w, h, fill=C["card"], stroke=C["line"], sw=1.2, rx=8, dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'


def line(x1, y1, x2, y2, stroke=C["sub"], sw=1.5, dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{da}/>'


def arrow_h(x1, x2, y, color=C["sub"], sw=1.6, dash=None):
    if x2 > x1:
        tip = f"{x2},{y} {x2-7},{y-4} {x2-7},{y+4}"
        return line(x1, y, x2 - 6, y, color, sw, dash) + f'\n<polygon points="{tip}" fill="{color}"/>'
    tip = f"{x2},{y} {x2+7},{y-4} {x2+7},{y+4}"
    return line(x1, y, x2 + 6, y, color, sw, dash) + f'\n<polygon points="{tip}" fill="{color}"/>'


def arrow_v(x, y1, y2, color=C["sub"], sw=1.6, dash=None):
    if y2 > y1:
        tip = f"{x},{y2} {x-4},{y2-7} {x+4},{y2-7}"
        return line(x, y1, x, y2 - 6, color, sw, dash) + f'\n<polygon points="{tip}" fill="{color}"/>'
    tip = f"{x},{y2} {x-4},{y2+7} {x+4},{y2+7}"
    return line(x, y1, x, y2 + 6, color, sw, dash) + f'\n<polygon points="{tip}" fill="{color}"/>'


def poly_arrow(pts, color=C["sub"], sw=1.6, dash=None):
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    bx, by = x2 - ux * 7, y2 - uy * 7
    short = pts[:-1] + [(round(bx + ux * 1.5, 1), round(by + uy * 1.5, 1))]
    spstr = " ".join(f"{x},{y}" for x, y in short)
    tip = f"{x2:.1f},{y2:.1f} {bx+px*4:.1f},{by+py*4:.1f} {bx-px*4:.1f},{by-py*4:.1f}"
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{spstr}" fill="none" stroke="{color}" stroke-width="{sw}"{da}/>\n<polygon points="{tip}" fill="{color}"/>'


def shell(badge_txt, title, subtitle, footer, parts, accent=C["blue"]):
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        rect(0, 0, W, H, fill=C["bg"], stroke="none", sw=0, rx=0),
        rect(16, 16, W - 32, H - 32, fill=C["card"], stroke=C["line"], sw=1.4, rx=10),
        rect(48, 38, 4, 48, fill=accent, stroke="none", sw=0, rx=2),
        t(64, 61, title, size=22, fill=C["ink"], weight="700"),
        t(64, 83, subtitle, size=12.5, fill=C["sub"], weight="400"),
        rect(W - 282, 46, 234, 28, fill=C["muted"], stroke=C["border"], sw=1, rx=14),
        t(W - 165, 64, badge_txt, size=10.5, fill=C["body"], weight="600", anchor="middle", font=MONO),
        line(48, 102, W - 48, 102, stroke=C["line"], sw=1.2),
    ]
    out.extend(parts)
    out += [
        line(48, H - 62, W - 48, H - 62, stroke=C["line"], sw=1),
        t(48, H - 38, footer, size=11, fill=C["sub"], weight="400"),
        "</svg>",
    ]
    return "\n".join(out) + "\n"


def t_account(x, y, w, h, title, debit_rows, credit_rows, accent=C["blue"]):
    """Draw a real accounting T-Account with header bar, horizontal rule, and central vertical divider."""
    ps = [
        rect(x, y, w, h, fill=C["card"], stroke=C["border"], sw=1.3, rx=6),
        rect(x, y, w, 34, fill=C["muted"], stroke=C["line"], sw=1, rx=6),
        t(x + w / 2, y + 22, title, size=12.5, fill=accent, weight="700", anchor="middle"),
        # T shape lines
        line(x + 14, y + 60, x + w - 14, y + 60, C["ink"], 1.5),
        line(x + w / 2, y + 38, x + w / 2, y + h - 14, C["ink"], 1.5),
        t(x + w * 0.25, y + 54, "DEBIT (Dr)", size=9.8, fill=C["sub"], weight="700", anchor="middle", font=MONO),
        t(x + w * 0.75, y + 54, "CREDIT (Cr)", size=9.8, fill=C["sub"], weight="700", anchor="middle", font=MONO),
    ]
    dy = y + 84
    for lbl, amt in debit_rows:
        ps.append(t(x + 16, dy, lbl, size=10.8, fill=C["body"], weight="400"))
        ps.append(t(x + w / 2 - 10, dy, amt, size=10.8, fill=C["ink"], weight="700", anchor="end", font=MONO))
        dy += 28
    cy = y + 84
    for lbl, amt in credit_rows:
        ps.append(t(x + w / 2 + 10, cy, lbl, size=10.8, fill=C["body"], weight="400"))
        ps.append(t(x + w - 16, cy, amt, size=10.8, fill=C["ink"], weight="700", anchor="end", font=MONO))
        cy += 28
    return "\n".join(ps)


def gen_235():
    """#235 Double-Entry Four-Ledger & Reconciliation Gate."""
    p = []
    # Left: Business Event Ticket (abstract reusable archetype)
    p += [
        rect(48, 168, 290, 412, fill=C["muted"], stroke=C["border"], sw=1.3, rx=8),
        t(70, 202, "BUSINESS EVENT", size=10.5, fill=C["blue"], weight="700", font=MONO),
        t(70, 232, "Order Event Example", size=16.5, fill=C["ink"], weight="700"),
        line(70, 248, 316, 248, C["line"], 1),
        t(70, 282, "Gross Order Value", size=11.5, fill=C["sub"], weight="400"),
        t(316, 282, "$100.00", size=14, fill=C["ink"], weight="700", anchor="end", font=MONO),
        t(70, 316, "External Cash Paid", size=11.5, fill=C["sub"], weight="400"),
        t(316, 316, "$80.00", size=13, fill=C["teal"], weight="700", anchor="end", font=MONO),
        t(70, 350, "Promo Credit Applied", size=11.5, fill=C["sub"], weight="400"),
        t(316, 350, "$20.00", size=13, fill=C["amber"], weight="700", anchor="end", font=MONO),
        line(70, 376, 316, 376, C["line"], 1, dash="4,3"),
        t(70, 408, "3-Timestamp Gate", size=11.5, fill=C["ink"], weight="700"),
        t(70, 434, "1. event_occurred_at", size=10.5, fill=C["body"], weight="400", font=MONO),
        t(70, 458, "2. gateway_settled_at", size=10.5, fill=C["body"], weight="400", font=MONO),
        t(70, 482, "3. ledger_posted_at", size=10.5, fill=C["body"], weight="400", font=MONO),
        t(70, 520, "Cross-account journal:", size=10.5, fill=C["ink"], weight="600"),
        t(70, 542, "Dr Cash $80 + Dr Credit $20 = Cr Rev $100", size=9.6, fill=C["sub"], weight="400", font=MONO),
    ]

    # Center: 2x2 Real T-Accounts showing cross-account double-entry legs
    p.append(t(382, 146, "Four Isolated Ledgers (Cross-Account T-Entries)", size=13.5, fill=C["ink"], weight="700"))
    p.append(t_account(382, 168, 352, 194, "1. CashSettlement (Read-Only)", [("Cash Clearing", "$80.00"), ("Refund Fact", "Append-only")], [("Gateway Sync", "External")], C["teal"]))
    p.append(t_account(756, 168, 352, 194, "2. EntitlementLedger (FIFO Lots)", [("Credit Burn", "$20.00")], [("Issued Lot", "FIFO order"), ("Expiry Watch", "Tracked")], C["blue"]))
    p.append(t_account(382, 386, 352, 194, "3. BudgetLedger (Liab vs Expense)", [("Promo Expense", "$20.00")], [("Committed Liab", "$20.00"), ("Pool Reserve", "Pre-booked")], C["amber"]))
    p.append(t_account(756, 386, 352, 194, "4. PricingSnapshot (Immutable)", [("Order Record", "Locked")], [("Gross Revenue", "$100.00"), ("Contra Split", "80% / 20%")], C["ink"]))

    # Explicit bus connectors wired to ALL 4 ledger cards (1, 2, 3, 4)
    p.append(line(338, 374, 360, 374, C["ink"], 1.8))
    p.append(line(360, 265, 360, 483, C["ink"], 1.8))
    p.append(arrow_h(360, 382, 265, C["teal"], 1.6))
    p.append(arrow_h(360, 382, 483, C["amber"], 1.6))
    # Horizontal bridges from col 1 -> col 2 so cards 2 & 4 are visibly wired
    p.append(arrow_h(734, 756, 265, C["blue"], 1.6))
    p.append(arrow_h(734, 756, 483, C["ink"], 1.6))

    p.append(line(1108, 265, 1134, 265, C["blue"], 1.6))
    p.append(line(1108, 483, 1134, 483, C["ink"], 1.6))
    p.append(line(1134, 265, 1134, 483, C["ink"], 1.8))
    p.append(arrow_h(1134, 1166, 374, C["ink"], 2.0))

    # Right: Reconciliation Gate + 2 outcomes
    p += [
        rect(1166, 200, 306, 170, fill=C["muted"], stroke=C["ink"], sw=1.6, rx=8),
        t(1319, 232, "TRIAL BALANCE GATE", size=10.5, fill=C["sub"], weight="700", anchor="middle", font=MONO),
        t(1319, 264, "Dr $100 = Cr $100", size=16, fill=C["ink"], weight="700", anchor="middle", font=MONO),
        line(1188, 284, 1450, 284, C["line"], 1),
        t(1319, 310, "Verify cross-account totals:", size=11, fill=C["body"], weight="400", anchor="middle"),
        t(1319, 334, "Budget: Dr $20 = Cr $20", size=10.5, fill=C["sub"], weight="600", anchor="middle", font=MONO),

        arrow_v(1244, 370, 424, C["teal"], 1.9),
        arrow_v(1394, 370, 424, C["red"], 1.9),

        rect(1166, 424, 144, 156, fill=C["teal_bg"], stroke=C["teal_bd"], sw=1.4, rx=8),
        t(1238, 458, "PASS", size=11, fill=C["teal"], weight="700", anchor="middle", font=MONO),
        t(1238, 492, "$0.00", size=20, fill=C["teal"], weight="700", anchor="middle", font=MONO),
        t(1238, 520, "Residual Diff", size=10.5, fill=C["body"], weight="400", anchor="middle"),
        t(1238, 550, "Post & Close", size=11, fill=C["teal"], weight="700", anchor="middle"),

        rect(1328, 424, 144, 156, fill=C["red_bg"], stroke=C["red_bd"], sw=1.4, rx=8),
        t(1400, 458, "HOLD", size=11, fill=C["red"], weight="700", anchor="middle", font=MONO),
        t(1400, 492, "!= $0", size=20, fill=C["red"], weight="700", anchor="middle", font=MONO),
        t(1400, 520, "Variance Ticket", size=10.5, fill=C["body"], weight="400", anchor="middle"),
        t(1400, 550, "Block Payout", size=11, fill=C["red"], weight="700", anchor="middle"),
    ]

    # Bottom summary strip (height 56px <= 74px)
    p += [
        rect(48, 636, W - 96, 56, fill=C["muted"], stroke=C["line"], sw=1.1, rx=6),
        t(72, 669, "Key Invariant: Never mutate a single balance column. Cross-account entries link external cash, entitlements, budgets, and pricing snapshots.", size=12, fill=C["ink"], weight="600"),
    ]
    out = shell(
        "STRATEGY · S-TIER · #235",
        "Double-Entry Four-Ledger & Reconciliation Gate",
        "Canonical T-account archetype decomposing one business event into cross-account Debit/Credit entries with a $0.00 trial balance gate",
        "DiagramAtlas Ch24 · #235 · Double-Entry Accounting & Reconciliation Archetype",
        p,
        accent=C["teal"],
    )
    (SOURCES / "235-biz-double-entry-ledger-gate.svg").write_text(out, encoding="utf-8")


def gen_236():
    """#236 Cost-Gated AI Production Pipeline & Rework Loops."""
    p = []
    # Top Cost-Gradient Ruler
    p.append(t(48, 138, "COST GRADIENT RULER (CATCH DEFECTS AT ZERO CREDIT BEFORE SPENDING ON GENERATION)", size=10.5, fill=C["sub"], weight="700", font=MONO))
    costs = [
        (48, 250, "0 cr · FREE", C["muted"], C["sub"]),
        (338, 250, "0 cr · FREE", C["blue_bg"], C["blue"]),
        (628, 250, "HIGH COST · PAID", C["amber_bg"], C["amber"]),
        (918, 250, "0 cr · SCRIPT", C["teal_bg"], C["teal"]),
        (1208, 264, "0 cr · AUDIT", C["muted"], C["ink"]),
    ]
    for x, w, txt, bg, fg in costs:
        p.append(rect(x, 152, w, 30, fill=bg, stroke=C["border"], sw=1, rx=15))
        p.append(t(x + w / 2, 171, txt, size=10.5, fill=fg, weight="700", anchor="middle", font=MONO))

    # Main 5-Stage Spine with Gate numbering (generalized reusable archetype)
    stages = [
        (48, 250, "Gate 0", "Spec & Policy Pre-flight", ["Schema & constraint check", "Safety / red-line rules", "Block malformed prompts"], C["sub"]),
        (338, 250, "Gate 1", "Cheap Preview Check", ["Low-cost draft or keyframe", "Verify layout & continuity", "Reject bad starts early"], C["blue"]),
        (628, 250, "GENERATE", "Paid Asset Generation", ["High-cost compute step", "One unit per approved input", "No blind batch rerolls"], C["amber"]),
        (918, 250, "Gate 2", "Multi-Point Sample QA", ["Sample key checkpoints", "P0: structural defect -> fail", "P1: minor jitter -> pass"], C["teal"]),
        (1208, 264, "Gate 3", "Automated Assembly Audit", ["Check sync, blanks, limits", "Verify artifact integrity", "Lock final release master"], C["ink"]),
    ]
    for i, (x, w, tag, ti, bullets, ac) in enumerate(stages):
        p.append(rect(x, 212, w, 198, fill=C["card"], stroke=ac if tag == "GENERATE" else C["border"], sw=1.8 if tag == "GENERATE" else 1.2, rx=8))
        p.append(rect(x, 212, w, 34, fill=C["amber_bg"] if tag == "GENERATE" else C["muted"], stroke=C["line"], sw=1, rx=8))
        p.append(t(x + 16, 234, tag, size=10.5, fill=ac, weight="700", font=MONO))
        p.append(t(x + 16, 272, ti, size=14, fill=C["ink"], weight="700"))
        by = 304
        for bl in bullets:
            p.append(t(x + 16, by, f"- {bl}", size=11.5, fill=C["body"], weight="400"))
            by += 30
        if i < 4:
            nx = stages[i + 1][0]
            p.append(arrow_h(x + w, nx, 311, ac, 1.9))

    # Targeted Dashed Rework Loops (Gate 1 -> Gate 0, Gate 2 -> Generate, Gate 3 -> Gate 0)
    p.append(poly_arrow([(463, 410), (463, 452), (173, 452), (173, 410)], C["blue"], 1.5, dash="5,3"))
    p.append(rect(226, 440, 184, 24, fill=C["blue_bg"], stroke=C["blue_bd"], sw=1, rx=12))
    p.append(t(318, 456, "Preview fail: revise Gate 0", size=9.8, fill=C["blue"], weight="700", anchor="middle", font=MONO))

    p.append(poly_arrow([(1043, 410), (1043, 466), (753, 466), (753, 410)], C["amber"], 1.7, dash="6,3"))
    p.append(rect(800, 454, 196, 24, fill=C["amber_bg"], stroke=C["amber_bd"], sw=1, rx=12))
    p.append(t(898, 470, "P0 defect: reroll 1 unit", size=9.8, fill=C["amber"], weight="700", anchor="middle", font=MONO))

    p.append(poly_arrow([(1340, 410), (1340, 520), (173, 520), (173, 410)], C["red"], 1.6, dash="6,3"))
    p.append(rect(632, 508, 260, 24, fill=C["red_bg"], stroke=C["red_bd"], sw=1, rx=12))
    p.append(t(762, 524, "Rule / policy leak: patch Gate 0", size=9.8, fill=C["red"], weight="700", anchor="middle", font=MONO))

    # Decoupled Output Track (bottom compact cards <= 126px)
    p += [
        rect(48, 566, 696, 126, fill=C["teal_bg"], stroke=C["teal_bd"], sw=1.2, rx=8),
        t(72, 598, "TRACK A · Clean Core Artifact (Decoupled)", size=12, fill=C["teal"], weight="700", font=MONO),
        t(72, 628, "No baked-in locale or copy overlays. Reusable across downstream targets.", size=12, fill=C["body"], weight="400"),
        t(72, 656, "P1 policy: accept minor non-blocking flaws to cap marginal spend.", size=11.5, fill=C["sub"], weight="400"),

        rect(776, 566, 696, 126, fill=C["blue_bg"], stroke=C["blue_bd"], sw=1.2, rx=8),
        t(800, 598, "TRACK B · Downstream Packaging & Localization", size=12, fill=C["blue"], weight="700", font=MONO),
        t(800, 628, "Copy, audio, subtitles, or metadata assembled independently.", size=12, fill=C["body"], weight="400"),
        t(800, 656, "Patch downstream packaging without re-running expensive generation.", size=11.5, fill=C["sub"], weight="400"),
    ]
    out = shell(
        "AI PIPELINE · S-TIER · #236",
        "Cost-Gated AI Production Pipeline & Rework Loops",
        "Gate 0–3 archetype placing zero-cost filters ahead of paid generation, with targeted P0 rework edges and decoupled packaging",
        "DiagramAtlas Ch24 · #236 · Cost-Gated Production Pipeline Archetype",
        p,
        accent=C["amber"],
    )
    (SOURCES / "236-ai-cost-gated-production-pipeline.svg").write_text(out, encoding="utf-8")


def gen_237():
    """#237 Probabilistic Forecast Fan Chart & Rolling Backtest (100% solid layered polygons, zero opacity)."""
    p = []
    # Main Chart Area (left 70%)
    cx, cy, cw, ch = 104, 170, 920, 412
    p.append(rect(48, 132, 1006, 514, fill=C["card"], stroke=C["border"], sw=1.2, rx=8))
    p.append(t(76, 162, "Index Level Trajectory: Historical Actuals, Rolling Backtest & Multi-Band Fan Forecast", size=13, fill=C["ink"], weight="700"))

    # Grid Y (index 80 to 130)
    def y_of(v):
        return cy + ch - ((v - 80) / 50.0) * (ch - 40)

    def x_of(i):  # 0..10 (0..5 hist, 5=T0, 5..10 forecast)
        return cx + (i / 10.0) * cw

    for v in [85, 95, 105, 115, 125]:
        yy = y_of(v)
        p.append(line(cx, yy, cx + cw, yy, C["line"], 1, dash="3,3"))
        p.append(t(cx - 10, yy + 4, str(v), size=10.5, fill=C["sub"], anchor="end", font=MONO))

    labels = ["T-5", "T-4", "T-3", "T-2", "T-1", "T0", "T+1", "T+2", "T+3", "T+4", "T+5"]
    for i, lb in enumerate(labels):
        xx = x_of(i)
        p.append(t(xx, cy + ch + 22, lb, size=10.5, fill=C["ink"] if i == 5 else C["sub"], weight="700" if i == 5 else "400", anchor="middle", font=MONO))

    # Solid-color Fan Chart Polygons (outermost 90% CI first, then 50% CI — ZERO opacity!)
    t_idx = [5, 6, 7, 8, 9, 10]
    p90_hi = [100, 108, 114, 119, 123, 127]
    p90_lo = [100, 94, 90, 87, 85, 83]
    p50_hi = [100, 104, 108, 111, 113, 116]
    p50_lo = [100, 98, 95, 93, 92, 91]
    p50_mid = [100, 101, 101.5, 102, 102.5, 103.5]

    def poly_band(hi, lo):
        pts_hi = [f"{x_of(i):.1f},{y_of(v):.1f}" for i, v in zip(t_idx, hi)]
        pts_lo = [f"{x_of(i):.1f},{y_of(v):.1f}" for i, v in reversed(list(zip(t_idx, lo)))]
        return " ".join(pts_hi + pts_lo)

    p.append(f'<polygon points="{poly_band(p90_hi, p90_lo)}" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>')
    p.append(f'<polygon points="{poly_band(p50_hi, p50_lo)}" fill="#BFDBFE" stroke="#93C5FD" stroke-width="1"/>')

    # Historical Actuals + Rolling Backtest Fit
    hist_actual = [118, 114, 107, 103, 101, 100]
    backtest_fit = [116, 113, 109, 104, 102, 100]
    ha_pts = " ".join(f"{x_of(i):.1f},{y_of(v):.1f}" for i, v in enumerate(hist_actual))
    bf_pts = " ".join(f"{x_of(i):.1f},{y_of(v):.1f}" for i, v in enumerate(backtest_fit))
    mid_pts = " ".join(f"{x_of(i):.1f},{y_of(v):.1f}" for i, v in zip(t_idx, p50_mid))

    p.append(f'<polyline points="{ha_pts}" fill="none" stroke="{C["ink"]}" stroke-width="2.4"/>')
    p.append(f'<polyline points="{bf_pts}" fill="none" stroke="{C["amber"]}" stroke-width="1.8" stroke-dasharray="5,3"/>')
    p.append(f'<polyline points="{mid_pts}" fill="none" stroke="{C["blue"]}" stroke-width="2.4"/>')

    # T0 Forecast Origin Vertical Line
    x0 = x_of(5)
    p.append(line(x0, cy + 28, x0, cy + ch, C["ink"], 1.4, dash="6,4"))
    p.append(rect(x0 - 66, cy + 6, 132, 22, fill=C["muted"], stroke=C["border"], sw=1, rx=11))
    p.append(t(x0, cy + 21, "T0 Forecast Origin", size=9.8, fill=C["ink"], weight="700", anchor="middle", font=MONO))

    # Band direct labels at right edge
    p.append(t(x_of(10) - 8, y_of(125.5), "P95", size=9.5, fill=C["blue"], weight="700", anchor="end", font=MONO))
    p.append(t(x_of(10) - 8, y_of(114.5), "P75", size=9.5, fill=C["blue"], weight="700", anchor="end", font=MONO))
    p.append(t(x_of(10) - 8, y_of(104.8), "P50", size=9.5, fill=C["blue"], weight="700", anchor="end", font=MONO))
    p.append(t(x_of(10) - 8, y_of(91.8), "P25", size=9.5, fill=C["blue"], weight="700", anchor="end", font=MONO))
    p.append(t(x_of(10) - 8, y_of(84.2), "P05", size=9.5, fill=C["blue"], weight="700", anchor="end", font=MONO))

    # Legend bar inside chart
    p += [
        line(76, 628, 108, 628, C["ink"], 2.4),
        t(116, 632, "Actuals", size=10.5, fill=C["body"], weight="400"),
        line(190, 628, 222, 628, C["amber"], 1.8, dash="5,3"),
        t(230, 632, "Backtest Fit", size=10.5, fill=C["body"], weight="400"),
        line(330, 628, 362, 628, C["blue"], 2.4),
        t(370, 632, "P50 Median", size=10.5, fill=C["body"], weight="400"),
        rect(470, 621, 18, 12, fill="#BFDBFE", stroke="#93C5FD", sw=1, rx=2),
        t(496, 632, "50% CI", size=10.5, fill=C["body"], weight="400"),
        rect(564, 621, 18, 12, fill="#EFF6FF", stroke="#BFDBFE", sw=1, rx=2),
        t(590, 632, "90% CI", size=10.5, fill=C["body"], weight="400"),
    ]

    # Right Sidebar: 2 compact calibration cards
    p += [
        rect(1078, 132, 394, 286, fill=C["muted"], stroke=C["border"], sw=1.2, rx=8),
        t(1102, 164, "Rolling Backtest Calibration", size=13.5, fill=C["ink"], weight="700"),
        t(1102, 186, "Illustrative schema (replace with series data)", size=10.5, fill=C["sub"], weight="400"),
        line(1102, 204, 1448, 204, C["line"], 1.2),
        t(1102, 228, "HORIZON", size=10, fill=C["sub"], weight="700", font=MONO),
        t(1254, 228, "RMSE", size=10, fill=C["sub"], weight="700", anchor="middle", font=MONO),
        t(1396, 228, "90% COV", size=10, fill=C["sub"], weight="700", anchor="middle", font=MONO),
        line(1102, 240, 1448, 240, C["line"], 1),
    ]
    rows = [("T+1 (Short)", "Low", "91%"), ("T+3 (Mid)", "Medium", "88%"), ("T+5 (Long)", "High", "82%")]
    ry = 278
    for hz, rmse, cov in rows:
        p.append(t(1102, ry, hz, size=11.5, fill=C["ink"], weight="600"))
        p.append(t(1254, ry, rmse, size=11.5, fill=C["body"], weight="400", anchor="middle", font=MONO))
        p.append(t(1396, ry, cov, size=11.5, fill=C["blue"], weight="700", anchor="middle", font=MONO))
        if ry < 350:
            p.append(line(1102, ry + 18, 1448, ry + 18, C["line"], 1))
        ry += 48

    p += [
        rect(1078, 440, 394, 206, fill=C["card"], stroke=C["border"], sw=1.2, rx=8),
        rect(1078, 440, 4, 206, fill=C["amber"], stroke="none", sw=0, rx=2),
        t(1102, 472, "Forecast Horizon Boundary", size=13.5, fill=C["ink"], weight="700"),
        t(1102, 504, "- Report intervals, never bare point claims.", size=11.5, fill=C["body"], weight="400"),
        t(1102, 534, "- Beyond T+3, structural regime shifts", size=11.5, fill=C["body"], weight="400"),
        t(1102, 556, "  dominate statistical drift.", size=11.5, fill=C["body"], weight="400"),
        t(1102, 590, "- Flag uncalibrated tails explicitly.", size=11.5, fill=C["amber"], weight="600"),
    ]

    p += [
        rect(48, 662, W - 96, 48, fill=C["muted"], stroke=C["line"], sw=1, rx=6),
        t(72, 691, "Reading Guide: Compare actuals vs rolling backtest left of T0; use 50%/90% fan bands right of T0 for risk-bounded decisions.", size=11.5, fill=C["body"], weight="400"),
    ]
    out = shell(
        "ACADEMIC · S-TIER · #237",
        "Probabilistic Forecast Fan Chart & Rolling Backtest",
        "Time-series uncertainty template separating historical actuals, backtest fit, and multi-band confidence intervals beyond T0",
        "DiagramAtlas Ch24 · #237 · Probabilistic Forecast Fan Chart Archetype",
        p,
        accent=C["blue"],
    )
    (SOURCES / "237-paper-probabilistic-fan-chart.svg").write_text(out, encoding="utf-8")


def register_ch24():
    new_items = [
        {
            "id": 235,
            "title": "Double-Entry Four-Ledger & Reconciliation Gate",
            "chapter": "Ch24 真实语料缺口原型补齐",
            "domain": "Strategy & Finance",
            "structure": "flow-sequence",
            "style": "ds-executive",
            "tier": "S",
            "curated": True,
            "format": "svg",
            "source": "sources/235-biz-double-entry-ledger-gate.svg",
            "golden_path": None,
            "token": "<FEISHU_BOARD_TOKEN_235>",
            "tags": ["svg", "ds-executive", "flow-sequence", "ledger", "double-entry", "reconciliation", "finance"],
            "use_when": "[Strategy & Finance · ds-executive · flow-sequence] Canonical T-account double-entry ledger & $0.00 trial balance gate",
        },
        {
            "id": 236,
            "title": "Cost-Gated AI Production Pipeline & Rework Loops",
            "chapter": "Ch24 真实语料缺口原型补齐",
            "domain": "AI, LLM & Data",
            "structure": "loop-feedback",
            "style": "ds-executive",
            "tier": "S",
            "curated": True,
            "format": "svg",
            "source": "sources/236-ai-cost-gated-production-pipeline.svg",
            "golden_path": None,
            "token": "<FEISHU_BOARD_TOKEN_236>",
            "tags": ["svg", "ds-executive", "loop-feedback", "pipeline", "cost-gate", "qa", "rework"],
            "use_when": "[AI, LLM & Data · ds-executive · loop-feedback] Zero-cost pre-flight gates ahead of paid generation with P0 rework loops",
        },
        {
            "id": 237,
            "title": "Probabilistic Forecast Fan Chart & Rolling Backtest",
            "chapter": "Ch24 真实语料缺口原型补齐",
            "domain": "AI, LLM & Data",
            "structure": "matrix-compare",
            "style": "academic-paper",
            "tier": "S",
            "curated": True,
            "format": "svg",
            "source": "sources/237-paper-probabilistic-fan-chart.svg",
            "golden_path": None,
            "token": "<FEISHU_BOARD_TOKEN_237>",
            "tags": ["svg", "academic-paper", "matrix-compare", "forecast", "fan-chart", "backtest", "uncertainty"],
            "use_when": "[AI, LLM & Data · academic-paper · matrix-compare] Time-series fan chart with rolling backtest calibration & horizon boundary",
        },
    ]

    # boards.json
    boards_p = ROOT / "boards.json"
    boards = json.loads(boards_p.read_text(encoding="utf-8"))
    existing_b = {b["id"] for b in boards}
    for it in new_items:
        if it["id"] not in existing_b:
            boards.append({
                "id": it["id"],
                "format": it["format"],
                "token": it["token"],
                "source": it["source"],
                "title": it["title"],
            })
    boards_p.write_text(json.dumps(boards, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # catalog.json
    cat_p = ROOT / "catalog.json"
    cat = json.loads(cat_p.read_text(encoding="utf-8"))
    existing_c = {c["id"] for c in cat}
    for it in new_items:
        if it["id"] not in existing_c:
            cat.append(it)
    cat_p.write_text(json.dumps(cat, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # curated_boards.json
    cur_p = ROOT / "curated_boards.json"
    cur = json.loads(cur_p.read_text(encoding="utf-8"))
    existing_cur = {b["id"] for b in cur["boards"]}
    for it in new_items:
        if it["id"] not in existing_cur:
            cur["boards"].append({
                "id": it["id"],
                "domain": it["domain"],
                "structure": it["structure"],
                "style": it["style"],
                "tier": it["tier"],
                "format": it["format"],
                "source": it["source"],
                "token": it["token"],
                "title": it["title"],
            })
    cur_p.write_text(json.dumps(cur, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"REGISTERED Ch24: boards={len(boards)}, catalog={len(cat)}, curated={len(cur['boards'])}")


if __name__ == "__main__":
    gen_235()
    gen_236()
    gen_237()
    register_ch24()
    print("DONE generating #235, #236, #237")
