#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Chapter 21 (#206-#217, 12 Academic / Paper Figures).
Style #7: `academic-paper` — Pure white #FFFFFF canvas, Okabe-Ito colorblind-safe
palette, zero dark header bars, grayscale-distinguishable shapes & dashes,
Overleaf/LaTeX vector-ready & 100% Feishu native-editable SVG compatible.
"""
import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from design_tokens import ACADEMIC_TOKENS as A

OUT_DIR = ROOT / "sources"
FONT = "Helvetica Neue, Arial, PingFang SC, sans-serif"
MONO = "Menlo, Consolas, monospace"

BLU, BLU_BG = A["blue"]["fg"], A["blue"]["bg"]
VER, VER_BG = A["vermilion"]["fg"], A["vermilion"]["bg"]
GRN, GRN_BG = A["green"]["fg"], A["green"]["bg"]
AMB, AMB_BG = A["amber"]["fg"], A["amber"]["bg"]
PRP, PRP_BG = A["purple"]["fg"], A["purple"]["bg"]
SKY, SKY_BG = A["sky"]["fg"], A["sky"]["bg"]
GRY, GRY_BG = A["gray"]["fg"], A["gray"]["bg"]
INK, INK2, MUT = A["ink"], A["ink_secondary"], A["ink_muted"]
BDR, AX, GRD = A["border"], A["axis"], A["grid"]


def esc(s) -> str:
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def paper_header(W, H, fig_tag, title, subtitle, domain_tag):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>',
        f'<rect x="20" y="20" width="{W-40}" height="{H-40}" rx="4" fill="#FFFFFF" stroke="{BDR}" stroke-width="1"/>',
        f'<line x1="44" y1="92" x2="{W-44}" y2="92" stroke="{AX}" stroke-width="1.4"/>',
        f'<rect x="44" y="38" width="96" height="24" rx="3" fill="{BLU_BG}" stroke="{BLU}" stroke-width="1"/>',
        f'<text x="92" y="54" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{BLU}" text-anchor="middle">{esc(fig_tag)}</text>',
        f'<text x="154" y="55" font-family="{FONT}" font-size="18.5" font-weight="700" fill="{INK}">{esc(title)}</text>',
        f'<text x="44" y="80" font-family="{FONT}" font-size="11.8" fill="{MUT}">{esc(subtitle)}</text>',
        f'<rect x="{W-244}" y="38" width="200" height="24" rx="3" fill="#F8FAFC" stroke="{BDR}" stroke-width="1"/>',
        f'<text x="{W-144}" y="54" font-family="{FONT}" font-size="10.2" font-weight="600" fill="{INK2}" text-anchor="middle">{esc(domain_tag)}</text>',
    ]


def caption_bar(W, H, text):
    return "\n".join([
        f'<line x1="44" y1="{H-62}" x2="{W-44}" y2="{H-62}" stroke="{BDR}" stroke-width="1"/>',
        f'<text x="44" y="{H-38}" font-family="{FONT}" font-size="10.8" fill="{INK2}">{esc(text)}</text>',
    ])


def arrow_h(x1, x2, y, col=AX, sw=1.6, sz=6, dashed=False):
    d = ' stroke-dasharray="5,3"' if dashed else ""
    if x2 > x1:
        return f'<line x1="{x1}" y1="{y}" x2="{x2-sz+1}" y2="{y}" stroke="{col}" stroke-width="{sw}"{d}/><polygon points="{x2},{y} {x2-sz},{y-sz*0.6} {x2-sz},{y+sz*0.6}" fill="{col}"/>'
    return f'<line x1="{x1}" y1="{y}" x2="{x2+sz-1}" y2="{y}" stroke="{col}" stroke-width="{sw}"{d}/><polygon points="{x2},{y} {x2+sz},{y-sz*0.6} {x2+sz},{y+sz*0.6}" fill="{col}"/>'


def arrow_v(x, y1, y2, col=AX, sw=1.6, sz=6, dashed=False):
    d = ' stroke-dasharray="5,3"' if dashed else ""
    if y2 > y1:
        return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-sz+1}" stroke="{col}" stroke-width="{sw}"{d}/><polygon points="{x},{y2} {x-sz*0.6},{y2-sz} {x+sz*0.6},{y2-sz}" fill="{col}"/>'
    return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2+sz-1}" stroke="{col}" stroke-width="{sw}"{d}/><polygon points="{x},{y2} {x-sz*0.6},{y2+sz} {x+sz*0.6},{y2+sz}" fill="{col}"/>'


def box(x, y, w, h, title, sub="", tag="", col=BLU, bg="#FFFFFF", sw=1.4, dashed=False):
    d = ' stroke-dasharray="5,3"' if dashed else ""
    out = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{bg}" stroke="{col}" stroke-width="{sw}"{d}/>',
        f'<text x="{x+w/2}" y="{y+h/2-4 if sub else y+h/2+4}" font-family="{FONT}" font-size="12" font-weight="700" fill="{INK}" text-anchor="middle">{esc(title)}</text>',
    ]
    if sub:
        out.append(f'<text x="{x+w/2}" y="{y+h/2+15}" font-family="{MONO}" font-size="10" fill="{INK2}" text-anchor="middle">{esc(sub)}</text>')
    if tag:
        out.append(f'<text x="{x+w/2}" y="{y-7}" font-family="{MONO}" font-size="9.5" font-weight="600" fill="{col}" text-anchor="middle">{esc(tag)}</text>')
    return "\n".join(out)


# 206 · Method Overview (High-Freq)
def gen_206() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 1", "Method Overview: Sparse-Gated Multimodal Architecture",
                     "Tensor shapes [B, L, D], residual skip connections, dual-branch fusion, and joint training loss",
                     "ACADEMIC · HIGH · #206")
    # Dashed stage containers
    L.append(f'<rect x="280" y="138" width="520" height="456" rx="6" fill="#F8FAFC" stroke="{BDR}" stroke-width="1.2" stroke-dasharray="6,4"/>')
    L.append(f'<text x="296" y="162" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{BLU}">(a) Dual-Encoder &amp; Cross-Modal Routing  (× N layers)</text>')
    L.append(f'<rect x="850" y="138" width="380" height="456" rx="6" fill="#F8FAFC" stroke="{BDR}" stroke-width="1.2" stroke-dasharray="6,4"/>')
    L.append(f'<text x="866" y="162" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{GRN}">(b) Sparse Fusion &amp; Decoder</text>')

    # Inputs
    L.append(box(56, 214, 170, 78, "Vision Tokens", "[B, 196, 1024]", "Input X_v", SKY, SKY_BG))
    L.append(box(56, 424, 170, 78, "Text Tokens", "[B, L, 1024]", "Input X_t", PRP, PRP_BG))
    L.append(arrow_h(226, 318, 253, BLU))
    L.append(arrow_h(226, 318, 463, PRP))

    # Encoder blocks
    L.append(box(318, 214, 196, 78, "Patch Self-Attn", "[B, 196, D]", "Multi-Head (H=16)", BLU, BLU_BG))
    L.append(box(318, 424, 196, 78, "Causal Self-Attn", "[B, L, D]", "RoPE + RMSNorm", PRP, PRP_BG))
    # Residual arcs (orthogonal)
    L.append(f'<line x1="292" y1="253" x2="292" y2="188" stroke="{GRY}" stroke-width="1.2" stroke-dasharray="3,2"/>')
    L.append(f'<line x1="292" y1="188" x2="546" y2="188" stroke="{GRY}" stroke-width="1.2" stroke-dasharray="3,2"/>')
    L.append(arrow_v(546, 188, 240, GRY, 1.2, 5, dashed=True))
    L.append(f'<text x="418" y="182" font-family="{MONO}" font-size="9.2" fill="{MUT}" text-anchor="middle">residual (+)</text>')

    L.append(f'<line x1="292" y1="463" x2="292" y2="532" stroke="{GRY}" stroke-width="1.2" stroke-dasharray="3,2"/>')
    L.append(f'<line x1="292" y1="532" x2="546" y2="532" stroke="{GRY}" stroke-width="1.2" stroke-dasharray="3,2"/>')
    L.append(arrow_v(546, 532, 476, GRY, 1.2, 5, dashed=True))
    L.append(f'<text x="418" y="548" font-family="{MONO}" font-size="9.2" fill="{MUT}" text-anchor="middle">residual (+)</text>')

    # Add circles
    L.append(f'<circle cx="546" cy="253" r="13" fill="#FFFFFF" stroke="{AX}" stroke-width="1.4"/><text x="546" y="257" font-family="{MONO}" font-size="13" font-weight="700" fill="{INK}" text-anchor="middle">+</text>')
    L.append(f'<circle cx="546" cy="463" r="13" fill="#FFFFFF" stroke="{AX}" stroke-width="1.4"/><text x="546" y="467" font-family="{MONO}" font-size="13" font-weight="700" fill="{INK}" text-anchor="middle">+</text>')
    L.append(arrow_h(514, 533, 253, BLU))
    L.append(arrow_h(514, 533, 463, PRP))

    # Router gate
    L.append(box(596, 304, 174, 108, "Top-K Gate", "k=2 of E=8 experts", "Sparse Router", VER, VER_BG, 1.8))
    L.append(arrow_h(559, 596, 253, BLU))
    L.append(arrow_v(596 + 87, 253, 304, BLU))
    L.append(f'<line x1="559" y1="463" x2="683" y2="463" stroke="{PRP}" stroke-width="1.6"/>')
    L.append(arrow_v(683, 463, 412, PRP))

    # Stage (b) Fusion & Head
    L.append(arrow_h(770, 886, 358, VER, 1.9))
    L.append(box(886, 238, 160, 240, "Cross-Modal", "MoE FFN", "[B, L+K, D]", GRN, GRN_BG, 1.6))
    L.append(arrow_h(1046, 1080, 358, GRN, 1.8))
    L.append(box(1080, 274, 128, 168, "LM / Task", "Head", "[B, L, V]", AMB, AMB_BG, 1.5))

    # Losses
    L.append(arrow_h(1208, 1272, 316, VER, 1.6))
    L.append(arrow_h(1208, 1272, 404, BLU, 1.6))
    L.append(box(1272, 274, 186, 78, "L_CE (Task)", "next-token loss", "Primary", VER, VER_BG, 1.6))
    L.append(box(1272, 368, 186, 78, "L_aux (Balance)", "λ=0.01 load bal.", "Regularizer", BLU, BLU_BG, 1.4))

    # Total loss summary box
    L.append(f'<rect x="280" y="622" width="1178" height="72" rx="5" fill="#F8FAFC" stroke="{AX}" stroke-width="1.2"/>')
    L.append(f'<text x="869" y="652" font-family="{MONO}" font-size="13.5" font-weight="700" fill="{INK}" text-anchor="middle">L_total = L_CE(y_hat, y) + λ · L_aux(router_probs)   |   FLOPs ≈ 2.1× less than dense baseline</text>')
    L.append(f'<text x="869" y="676" font-family="{FONT}" font-size="11" fill="{MUT}" text-anchor="middle">Notation: B = batch size, L = sequence length, D = hidden dim (4096), K = active experts (2), V = vocab size</text>')

    L.append(caption_bar(W, H, "Figure 1. Overview of our sparse-gated multimodal architecture. Colorblind-safe Okabe-Ito palette; dashed lines denote residual skips preserved under grayscale print."))
    L.append("</svg>")
    return "\n".join(L)


# 207 · Pareto Frontier (High-Freq)
def gen_207() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 2", "Pareto Frontier: Accuracy vs. Inference Compute (FLOPs)",
                     "Upper-left dominates; solid frontier connects Pareto-optimal models (★ = Ours, grayscale-safe markers)",
                     "ACADEMIC · HIGH · #207")
    x0, y0, pw, ph = 140, 148, 920, 520
    # Grid
    for i in range(6):
        gy = y0 + i * (ph / 5)
        val = 90 - i * 6
        L.append(f'<line x1="{x0}" y1="{gy}" x2="{x0+pw}" y2="{gy}" stroke="{GRD}" stroke-width="1"/>')
        L.append(f'<text x="{x0-12}" y="{gy+4}" font-family="{MONO}" font-size="10.5" fill="{INK2}" text-anchor="end">{val}%</text>')
    for i in range(6):
        gx = x0 + i * (pw / 5)
        lbl = ["1", "2", "5", "10", "20", "50"][i]
        L.append(f'<line x1="{gx}" y1="{y0}" x2="{gx}" y2="{y0+ph}" stroke="{GRD}" stroke-width="1"/>')
        L.append(f'<text x="{gx}" y="{y0+ph+22}" font-family="{MONO}" font-size="10.5" fill="{INK2}" text-anchor="middle">{lbl}T</text>')
    # Axes
    L.append(f'<line x1="{x0}" y1="{y0+ph}" x2="{x0+pw}" y2="{y0+ph}" stroke="{AX}" stroke-width="1.8"/>')
    L.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0+ph}" stroke="{AX}" stroke-width="1.8"/>')
    L.append(f'<text x="{x0+pw/2}" y="{y0+ph+50}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{INK}" text-anchor="middle">Inference Compute (FLOPs per query, log scale)</text>')
    L.append(f'<text x="58" y="{y0+ph/2}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{INK}" text-anchor="middle" transform="rotate(-90 58 {y0+ph/2})">Benchmark Accuracy (%)</text>')

    # Shaded dominated region hint
    L.append(f'<rect x="{x0+420}" y="{y0+260}" width="470" height="220" rx="6" fill="#F8FAFC" stroke="{BDR}" stroke-dasharray="4,4"/>')
    L.append(f'<text x="{x0+655}" y="{y0+374}" font-family="{FONT}" font-size="11.5" fill="{MUT}" text-anchor="middle">Dominated Region (higher cost, lower accuracy)</text>')

    # Pareto curve (Ours)
    ours_pts = [(x0+110, y0+340, "Ours-S"), (x0+240, y0+210, "Ours-M"), (x0+410, y0+110, "Ours-L ★"), (x0+620, y0+68, "Ours-XL")]
    poly_str = " ".join(f"{px},{py}" for px, py, _ in ours_pts)
    L.append(f'<polyline points="{poly_str}" fill="none" stroke="{VER}" stroke-width="2.6"/>')
    for px, py, lbl in ours_pts:
        L.append(f'<polygon points="{px},{py-11} {px+10},{py} {px},{py+11} {px-10},{py}" fill="{VER}" stroke="#FFFFFF" stroke-width="1.5"/>')
        L.append(f'<text x="{px+14}" y="{py-10}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{VER}">{esc(lbl)}</text>')

    # Baselines
    baselines = [
        (x0+220, y0+390, "Base-A", BLU, "circle"),
        (x0+380, y0+270, "Base-B", BLU, "circle"),
        (x0+560, y0+185, "Base-C", BLU, "circle"),
        (x0+490, y0+295, "Dense-7B", GRN, "square"),
        (x0+740, y0+145, "Dense-32B", GRN, "square"),
        (x0+650, y0+225, "MoE-Prev", AMB, "tri"),
    ]
    for px, py, lbl, col, shape in baselines:
        if shape == "circle":
            L.append(f'<circle cx="{px}" cy="{py}" r="7.5" fill="{col}" stroke="#FFFFFF" stroke-width="1.2"/>')
        elif shape == "square":
            L.append(f'<rect x="{px-7}" y="{py-7}" width="14" height="14" fill="{col}" stroke="#FFFFFF" stroke-width="1.2"/>')
        else:
            L.append(f'<polygon points="{px},{py-9} {px+8},{py+7} {px-8},{py+7}" fill="{col}" stroke="#FFFFFF" stroke-width="1.2"/>')
        L.append(f'<text x="{px+12}" y="{py+4}" font-family="{FONT}" font-size="10.8" fill="{INK2}">{esc(lbl)}</text>')

    # Right summary card
    L.append(f'<rect x="1110" y="148" width="366" height="520" rx="6" fill="#F8FAFC" stroke="{BDR}" stroke-width="1.2"/>')
    L.append(f'<text x="1134" y="182" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}">Legend &amp; Key Takeaway</text>')
    legs = [
        (VER, "◆ Ours (Pareto Frontier, solid line)"),
        (BLU, "● Open Baseline Family A–C"),
        (GRN, "■ Dense Transformer (7B / 32B)"),
        (AMB, "▲ Prior Sparse MoE"),
    ]
    for i, (col, txt) in enumerate(legs):
        L.append(f'<text x="1134" y="{218+i*30}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{col}">{esc(txt)}</text>')
    L.append(f'<line x1="1134" y1="348" x2="1452" y2="348" stroke="{BDR}" stroke-width="1"/>')
    L.append(f'<text x="1134" y="382" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{VER}">★ 3.1× Compute Reduction</text>')
    L.append(f'<text x="1134" y="408" font-family="{FONT}" font-size="11" fill="{INK2}">Ours-L matches Dense-32B accuracy</text>')
    L.append(f'<text x="1134" y="428" font-family="{FONT}" font-size="11" fill="{INK2}">at 32% of the inference FLOPs.</text>')
    L.append(f'<text x="1134" y="476" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{BLU}">Iso-Accuracy Gain</text>')
    L.append(f'<text x="1134" y="502" font-family="{FONT}" font-size="11" fill="{INK2}">+6.4 pts over Base-C under the</text>')
    L.append(f'<text x="1134" y="522" font-family="{FONT}" font-size="11" fill="{INK2}">same 10T FLOPs latency budget.</text>')

    L.append(caption_bar(W, H, "Figure 2. Pareto frontier comparison across compute budgets (log x-axis). Distinct marker shapes ensure legibility when printed in black and white."))
    L.append("</svg>")
    return "\n".join(L)


# 208 · Scaling Law Log-Log + Ablation Dual Panel (High-Freq)
def gen_208() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 3", "Scaling Law (Log-Log) &amp; Component Ablation Dual Panel",
                     "(a) Power-law test loss scaling across compute; (b) Incremental ablation delta with error bars",
                     "ACADEMIC · HIGH · #208")
    # Panel (a) Log-Log Scaling
    x0, y0, pw, ph = 110, 168, 600, 480
    L.append(f'<text x="{x0}" y="142" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}">(a) Scaling Law: L(C) = (C_0 / C)^α</text>')
    for i in range(5):
        gy = y0 + i * (ph / 4)
        L.append(f'<line x1="{x0}" y1="{gy}" x2="{x0+pw}" y2="{gy}" stroke="{GRD}"/>')
        L.append(f'<text x="{x0-10}" y="{gy+4}" font-family="{MONO}" font-size="10" fill="{INK2}" text-anchor="end">{["3.2","2.7","2.3","1.9","1.6"][i]}</text>')
    for i in range(5):
        gx = x0 + i * (pw / 4)
        L.append(f'<line x1="{gx}" y1="{y0}" x2="{gx}" y2="{y0+ph}" stroke="{GRD}"/>')
        L.append(f'<text x="{gx}" y="{y0+ph+20}" font-family="{MONO}" font-size="10" fill="{INK2}" text-anchor="middle">10^{19+i}</text>')
    L.append(f'<line x1="{x0}" y1="{y0+ph}" x2="{x0+pw}" y2="{y0+ph}" stroke="{AX}" stroke-width="1.6"/>')
    L.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0+ph}" stroke="{AX}" stroke-width="1.6"/>')
    L.append(f'<text x="{x0+pw/2}" y="{y0+ph+48}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{INK}" text-anchor="middle">Training Compute (FLOPs, log scale)</text>')
    # Curves
    dense = [(x0+40,y0+60),(x0+180,y0+150),(x0+340,y0+245),(x0+500,y0+330),(x0+575,y0+370)]
    ours = [(x0+40,y0+95),(x0+180,y0+198),(x0+340,y0+305),(x0+500,y0+400),(x0+575,y0+442)]
    L.append(f'<polyline points="{" ".join(f"{a},{b}" for a,b in dense)}" fill="none" stroke="{BLU}" stroke-width="2.2" stroke-dasharray="6,4"/>')
    L.append(f'<polyline points="{" ".join(f"{a},{b}" for a,b in ours)}" fill="none" stroke="{VER}" stroke-width="2.6"/>')
    for a, b in dense:
        L.append(f'<circle cx="{a}" cy="{b}" r="4.5" fill="{BLU}"/>')
    for a, b in ours:
        L.append(f'<rect x="{a-4.5}" y="{b-4.5}" width="9" height="9" fill="{VER}"/>')
    L.append(f'<text x="{x0+390}" y="{y0+210}" font-family="{MONO}" font-size="10.5" fill="{BLU}">Dense (α = 0.051)</text>')
    L.append(f'<text x="{x0+340}" y="{y0+385}" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{VER}">Ours (α = 0.068, steeper)</text>')

    # Panel (b) Ablation bar chart
    bx0, by0, bw, bh = 810, 168, 660, 480
    L.append(f'<text x="{bx0}" y="142" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}">(b) Ablation Study (Mean ± Std, 3 seeds)</text>')
    abls = [
        ("Full Method (Ours)", 82.4, 0.4, VER),
        ("w/o Sparse Router", 79.1, 0.6, BLU),
        ("w/o Balance Loss", 77.8, 0.8, AMB),
        ("w/o Cross-Modal Attn", 74.6, 0.7, GRN),
        ("Baseline (Dense)", 72.0, 0.5, GRY),
    ]
    for i in range(5):
        gx = bx0 + 180 + i * 115
        val = 65 + i * 5
        L.append(f'<line x1="{gx}" y1="{by0}" x2="{gx}" y2="{by0+bh}" stroke="{GRD}"/>')
        L.append(f'<text x="{gx}" y="{by0+bh+20}" font-family="{MONO}" font-size="10" fill="{INK2}" text-anchor="middle">{val}%</text>')
    for i, (lbl, score, sd, col) in enumerate(abls):
        ry = by0 + 34 + i * 86
        bar_len = (score - 65) * (460 / 20)
        L.append(f'<text x="{bx0+168}" y="{ry+28}" font-family="{FONT}" font-size="11.5" font-weight="{"700" if i==0 else "500"}" fill="{INK}" text-anchor="end">{esc(lbl)}</text>')
        L.append(f'<rect x="{bx0+180}" y="{ry+6}" width="{bar_len}" height="34" rx="3" fill="{col}"/>')
        ex = bx0 + 180 + bar_len
        eh = sd * (460 / 20)
        L.append(f'<line x1="{ex-eh}" y1="{ry+23}" x2="{ex+eh}" y2="{ry+23}" stroke="{INK}" stroke-width="1.6"/>')
        L.append(f'<line x1="{ex-eh}" y1="{ry+16}" x2="{ex-eh}" y2="{ry+30}" stroke="{INK}" stroke-width="1.6"/>')
        L.append(f'<line x1="{ex+eh}" y1="{ry+16}" x2="{ex+eh}" y2="{ry+30}" stroke="{INK}" stroke-width="1.6"/>')
        L.append(f'<text x="{ex+eh+8}" y="{ry+28}" font-family="{MONO}" font-size="11" font-weight="700" fill="{col}">{score:.1f}%</text>')
    L.append(f'<line x1="{bx0+180}" y1="{by0}" x2="{bx0+180}" y2="{by0+bh}" stroke="{AX}" stroke-width="1.6"/>')
    L.append(f'<line x1="{bx0+180}" y1="{by0+bh}" x2="{bx0+bw}" y2="{by0+bh}" stroke="{AX}" stroke-width="1.6"/>')
    L.append(f'<text x="{bx0+410}" y="{by0+bh+48}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{INK}" text-anchor="middle">Score (%) — Each removed component degrades performance</text>')

    L.append(caption_bar(W, H, "Figure 3. (a) Log-log power-law fit showing steeper scaling exponent α for Ours. (b) Ablation deltas across 3 random seeds with ±1 std error bars."))
    L.append("</svg>")
    return "\n".join(L)


# 209 · Latency Breakdown Stacked Bar (High-Freq)
def gen_209() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 4", "End-to-End Request Latency Breakdown (Stacked Bar)",
                     "Stage-by-stage millisecond decomposition comparing baseline systems vs. Ours (lower is better)",
                     "SYSTEMS · HIGH · #209")
    x0, y0, pw, ph = 140, 178, 1020, 460
    # Grid
    for i in range(6):
        gy = y0 + i * (ph / 5)
        ms = 500 - i * 100
        L.append(f'<line x1="{x0}" y1="{gy}" x2="{x0+pw}" y2="{gy}" stroke="{GRD}"/>')
        L.append(f'<text x="{x0-12}" y="{gy+4}" font-family="{MONO}" font-size="10.5" fill="{INK2}" text-anchor="end">{ms}ms</text>')

    systems = [
        ("vLLM-Base",   [62, 198, 145, 58, 22]),
        ("TRT-LLM",     [54, 152, 118, 44, 18]),
        ("SGLang",      [48, 134,  92, 36, 16]),
        ("Ours (NoKV)", [44, 108,  74, 28, 14]),
        ("Ours (Full)", [38,  72,  46, 20, 11]),
    ]
    stage_cols = [(GRY, "Queueing"), (BLU, "Prefill Compute"), (VER, "KV Transfer"), (AMB, "Decode Attn"), (GRN, "Serialize/Net")]
    bw = 112
    gap = 82
    for i, (name, segs) in enumerate(systems):
        bx = x0 + 68 + i * (bw + gap)
        cy = y0 + ph
        tot = sum(segs)
        for val, (col, _) in zip(segs, stage_cols):
            sh = val * (ph / 500)
            cy -= sh
            L.append(f'<rect x="{bx}" y="{cy}" width="{bw}" height="{sh}" fill="{col}" stroke="#FFFFFF" stroke-width="1"/>')
            if sh >= 24:
                L.append(f'<text x="{bx+bw/2}" y="{cy+sh/2+4}" font-family="{MONO}" font-size="10" font-weight="700" fill="#FFFFFF" text-anchor="middle">{val}</text>')
        L.append(f'<text x="{bx+bw/2}" y="{cy-9}" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{VER if i==4 else INK}" text-anchor="middle">{tot}ms</text>')
        L.append(f'<text x="{bx+bw/2}" y="{y0+ph+24}" font-family="{FONT}" font-size="11.8" font-weight="{"700" if i==4 else "500"}" fill="{INK}" text-anchor="middle">{esc(name)}</text>')
    L.append(f'<line x1="{x0}" y1="{y0+ph}" x2="{x0+pw}" y2="{y0+ph}" stroke="{AX}" stroke-width="1.8"/>')
    L.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0+ph}" stroke="{AX}" stroke-width="1.8"/>')
    # Right legend
    L.append(f'<rect x="1196" y="178" width="280" height="310" rx="5" fill="#F8FAFC" stroke="{BDR}"/>')
    L.append(f'<text x="1220" y="210" font-family="{FONT}" font-size="13" font-weight="700" fill="{INK}">Latency Stages</text>')
    for i, (col, sl) in enumerate(stage_cols):
        L.append(f'<rect x="1220" y="{230+i*36}" width="18" height="18" rx="2" fill="{col}"/>')
        L.append(f'<text x="1248" y="{244+i*36}" font-family="{FONT}" font-size="11.5" fill="{INK2}">{esc(sl)}</text>')
    L.append(f'<line x1="1220" y1="422" x2="1452" y2="422" stroke="{BDR}"/>')
    L.append(f'<text x="1220" y="452" font-family="{FONT}" font-size="12" font-weight="700" fill="{VER}">2.6× P99 Speedup</text>')
    L.append(f'<text x="1220" y="472" font-family="{FONT}" font-size="10.8" fill="{INK2}">485ms → 187ms (KV transfer -68%)</text>')

    L.append(caption_bar(W, H, "Figure 4. Stacked P99 latency breakdown across 5 serving stacks (2K prompt / 512 decode tokens, 8×H100). Lower bars indicate better tail latency."))
    L.append("</svg>")
    return "\n".join(L)


# 210 · Related Work Feature Matrix (High-Freq)
def gen_210() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Table 1", "Related Work Feature Comparison Matrix",
                     "Standard academic capability matrix using colorblind-safe symbols: ✓ Supported, △ Partial, ✗ Absent",
                     "ACADEMIC · HIGH · #210")
    cols = ["Method / System", "Year", "Sparse Route", "Zero-Copy KV", "Deterministic", "Multi-Tenant", "Open Weights", "Tail SLA"]
    col_w = [290, 90, 175, 175, 175, 175, 175, 175]
    x0, y0 = 46, 152
    cx = x0
    L.append(f'<line x1="{x0}" y1="{y0}" x2="{x0+sum(col_w)}" y2="{y0}" stroke="{AX}" stroke-width="2"/>')
    for lbl, w in zip(cols, col_w):
        L.append(f'<text x="{cx+w/2}" y="{y0+28}" font-family="{FONT}" font-size="12" font-weight="700" fill="{INK}" text-anchor="middle">{esc(lbl)}</text>')
        cx += w
    L.append(f'<line x1="{x0}" y1="{y0+42}" x2="{x0+sum(col_w)}" y2="{y0+42}" stroke="{AX}" stroke-width="1.3"/>')

    rows = [
        ("Dense Baseline (Vaswani)", "2017", "✗", "✗", "✓", "✗", "✓", "✗"),
        ("Switch Transformer",       "2022", "✓", "✗", "△", "✗", "✓", "✗"),
        ("vLLM (PagedAttention)",    "2023", "✗", "✓", "△", "△", "✓", "△"),
        ("SGLang (RadixAttn)",       "2024", "✗", "✓", "✓", "△", "✓", "△"),
        ("DistServe (PD-Disagg)",    "2024", "✗", "△", "△", "✓", "✓", "✓"),
        ("Proprietary API-X",        "2025", "✓", "✓", "✗", "✓", "✗", "△"),
        ("Ours (Full Stack) ★",      "2026", "✓", "✓", "✓", "✓", "✓", "✓"),
    ]
    for r, row in enumerate(rows):
        ry = y0 + 42 + r * 66
        hi = r == len(rows) - 1
        if hi:
            L.append(f'<rect x="{x0}" y="{ry}" width="{sum(col_w)}" height="66" fill="{GRN_BG}"/>')
            L.append(f'<line x1="{x0}" y1="{ry}" x2="{x0+sum(col_w)}" y2="{ry}" stroke="{GRN}" stroke-width="1.5"/>')
        elif r % 2 == 1:
            L.append(f'<rect x="{x0}" y="{ry}" width="{sum(col_w)}" height="66" fill="#F8FAFC"/>')
        cx = x0
        for c, (val, w) in enumerate(zip(row, col_w)):
            col = INK
            if val == "✓": col = GRN
            elif val == "△": col = AMB
            elif val == "✗": col = VER
            fw = "700" if (hi or c == 0 or val in ("✓","△","✗")) else "500"
            fs = "17" if val in ("✓","△","✗") else "12.5"
            L.append(f'<text x="{cx+w/2}" y="{ry+39}" font-family="{FONT}" font-size="{fs}" font-weight="{fw}" fill="{col}" text-anchor="middle">{esc(val)}</text>')
            cx += w
    L.append(f'<line x1="{x0}" y1="{y0+42+len(rows)*66}" x2="{x0+sum(col_w)}" y2="{y0+42+len(rows)*66}" stroke="{AX}" stroke-width="2"/>')
    L.append(caption_bar(W, H, "Table 1. Feature comparison against prior work. Only Ours satisfies all six systems and algorithmic desiderata simultaneously (booktabs-style rules)."))
    L.append("</svg>")
    return "\n".join(L)


# 211 · Algorithm Pseudocode x Dataflow Dual Panel (High-Freq)
def gen_211() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Algorithm 1", "Algorithm Pseudocode × Visual Dataflow Dual Panel",
                     "Line-by-line correspondence between formal algorithm specification and runtime tensor pipeline",
                     "ACADEMIC · HIGH · #211")
    # Left pseudocode box
    L.append(f'<rect x="44" y="138" width="660" height="552" rx="4" fill="#F8FAFC" stroke="{AX}" stroke-width="1.4"/>')
    L.append(f'<line x1="44" y1="182" x2="704" y2="182" stroke="{AX}" stroke-width="1.1"/>')
    L.append(f'<text x="64" y="166" font-family="{FONT}" font-size="13" font-weight="700" fill="{INK}">Algorithm 1: Adaptive Sparse Routing Forward</text>')
    lines = [
        ("1:", "Input: tokens X ∈ R^{B×L×D}, experts E_1..E_n", INK2),
        ("2:", "Require: top-k budget k=2, threshold τ=0.35", MUT),
        ("3:", "H ← RMSNorm(X)                    // [B, L, D]", BLU),
        ("4:", "G ← Softmax(H · W_gate)           // [B, L, E]", VER),
        ("5:", "I, P ← TopK(G, k)                 // active idx", VER),
        ("6:", "for each expert e ∈ {1..E} in parallel do", INK),
        ("7:", "    S_e ← Dispatch(H, I == e)       // gather", GRN),
        ("8:", "    O_e ← P_e ⊙ FFN_e(S_e)          // compute", GRN),
        ("9:", "end for", INK),
        ("10:", "Y ← X + ScatterAdd({O_e})         // residual", AMB),
        ("11:", "L_aux ← E · Σ (mean(G_e) · freq(e))", PRP),
        ("12:", "return Y, L_aux", INK),
    ]
    for i, (ln, code, col) in enumerate(lines):
        ly = 218 + i * 38
        L.append(f'<text x="68" y="{ly}" font-family="{MONO}" font-size="11" fill="{MUT}">{ln}</text>')
        L.append(f'<text x="104" y="{ly}" font-family="{MONO}" font-size="11.2" font-weight="{"700" if col in (VER,GRN) else "500"}" fill="{col}">{esc(code)}</text>')

    # Right dataflow stages linked by step numbers
    steps = [
        ("Lines 1–3", "Normalize Input H", "[B, L, D]", BLU, BLU_BG),
        ("Lines 4–5", "Gate &amp; Top-K Select", "idx I, weight P", VER, VER_BG),
        ("Lines 6–9", "Parallel Expert Compute", "FFN_1 .. FFN_E", GRN, GRN_BG),
        ("Line 10",   "ScatterAdd + Residual", "Y ∈ [B, L, D]", AMB, AMB_BG),
        ("Line 11",   "Load-Balance L_aux", "scalar loss", PRP, PRP_BG),
    ]
    for i, (tag, t, s, col, bg) in enumerate(steps):
        sy = 148 + i * 112
        L.append(box(836, sy, 460, 74, f"{tag}  ·  {t}", s, "", col, bg, 1.6))
        if i < len(steps) - 1:
            L.append(arrow_v(1066, sy + 74, sy + 112, AX, 1.7, 5.5))
        # Dashed correspondence arrow from pseudocode panel
        ly_ref = 218 + [1, 4, 7, 9, 10][i] * 38 - 4
        L.append(arrow_h(704, 836, sy + 37, col, 1.3, 5, dashed=True))
    L.append(box(1332, 372, 144, 74, "Output Y", "+ L_aux", "Line 12", INK, "#F1F5F9", 1.6))
    L.append(arrow_h(1296, 1332, 409, INK, 1.6))

    L.append(caption_bar(W, H, "Algorithm 1. Side-by-side formal pseudocode and tensor dataflow diagram. Dashed horizontal links map line numbers directly to execution blocks."))
    L.append("</svg>")
    return "\n".join(L)


# 212 · Fig.1 Teaser Paradigm Compare (Mid-Freq)
def gen_212() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 1 (Teaser)", "Paradigm Comparison: Prior Multi-Pass vs. Ours Single-Pass",
                     "Side-by-side conceptual contrast emphasizing why the new paradigm simplifies and accelerates the task",
                     "ACADEMIC · MID · #212")
    # Left: Prior
    L.append(f'<rect x="48" y="138" width="680" height="538" rx="6" fill="#F8FAFC" stroke="{GRY}" stroke-width="1.4" stroke-dasharray="6,4"/>')
    L.append(f'<text x="72" y="172" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{GRY}">✗ Prior Paradigm: Fragmented 4-Stage Pipeline</text>')
    priors = [("Stage 1: Parse", "rule-based"), ("Stage 2: Retrieve", "sparse BM25"), ("Stage 3: Rerank", "cross-encoder"), ("Stage 4: Generate", "slow 70B")]
    for i, (pt, ps) in enumerate(priors):
        px = 78 + i * 158
        L.append(box(px, 286, 132, 96, pt, ps, "", GRY, "#FFFFFF", 1.3))
        if i < 3:
            L.append(arrow_h(px + 132, px + 158, 334, GRY, 1.4, 5))
    L.append(f'<rect x="78" y="438" width="620" height="196" rx="5" fill="#FFFFFF" stroke="{VER}" stroke-width="1.3"/>')
    L.append(f'<text x="102" y="474" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{VER}">Structural Bottlenecks:</text>')
    for j, t in enumerate(["• Error compounding across 4 disconnected stages (no E2E gradient)", "• High I/O latency: 4 serial RPC hops (P99 = 1,420 ms)", "• Brittle hand-tuned thresholds per domain"]):
        L.append(f'<text x="102" y="{510+j*34}" font-family="{FONT}" font-size="11.5" fill="{INK2}">{esc(t)}</text>')

    # Right: Ours
    L.append(f'<rect x="792" y="138" width="680" height="538" rx="6" fill="{GRN_BG}" stroke="{GRN}" stroke-width="1.8"/>')
    L.append(f'<text x="816" y="172" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{GRN}">✓ Ours: Unified End-to-End Differentiable Pass</text>')
    L.append(box(830, 274, 150, 120, "Raw Input", "text / code / img", "Single stream", BLU, BLU_BG, 1.6))
    L.append(arrow_h(980, 1026, 334, GRN, 2.2))
    L.append(box(1026, 250, 232, 168, "Unified Sparse Core", "jointly trained", "E2E gradients", VER, VER_BG, 2.0))
    L.append(arrow_h(1258, 1304, 334, GRN, 2.2))
    L.append(box(1304, 274, 134, 120, "Output", "+ citation", "1-shot", GRN, "#FFFFFF", 1.6))
    L.append(f'<rect x="822" y="438" width="620" height="196" rx="5" fill="#FFFFFF" stroke="{GRN}" stroke-width="1.4"/>')
    L.append(f'<text x="846" y="474" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{GRN}">Measurable Gains:</text>')
    for j, t in enumerate(["• +8.7 pts accuracy via end-to-end joint optimization", "• 3.8× lower tail latency (1,420 ms → 372 ms)", "• Zero domain-specific heuristics; generalizes across 5 benchmarks"]):
        L.append(f'<text x="846" y="{510+j*34}" font-family="{FONT}" font-size="11.5" fill="{INK2}">{esc(t)}</text>')

    L.append(caption_bar(W, H, "Figure 1. Conceptual teaser contrasting fragmented multi-pass baselines (left) against our unified single-pass architecture (right)."))
    L.append("</svg>")
    return "\n".join(L)


# 213 · Data Curation & Filtering Funnel (Mid-Freq)
def gen_213() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 5", "Dataset Curation, Deduplication &amp; Quality Filtering Funnel",
                     "Exact token counts retained at each stage from raw web crawl to verified evaluation benchmark",
                     "ACADEMIC · MID · #213")
    stages = [
        ("1. Raw Crawl", "42.0B tokens", "100%", 1180, GRY),
        ("2. Language &amp; PII Scrub", "28.4B tokens", "67.6%", 980, SKY),
        ("3. MinHash LSH Dedup", "14.2B tokens", "33.8%", 790, BLU),
        ("4. Quality Classifier", "6.8B tokens", "16.2%", 610, AMB),
        ("5. Human / Rule Verify", "2.1B tokens", "5.0%", 430, GRN),
    ]
    cx = 760
    for i, (st, tok, pct, w, col) in enumerate(stages):
        y = 148 + i * 106
        x = cx - w / 2
        L.append(f'<rect x="{x}" y="{y}" width="{w}" height="68" rx="6" fill="{col}" stroke="#FFFFFF" stroke-width="1.5"/>')
        L.append(f'<text x="{cx}" y="{y+30}" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(st)}  ·  {tok} ({pct})</text>')
        L.append(f'<text x="{cx}" y="{y+52}" font-family="{FONT}" font-size="10.5" fill="#F8FAFC" text-anchor="middle">{"initial corpus" if i==0 else f"removed {stages[i-1][1]} → {tok}"}</text>')
        if i < len(stages) - 1:
            L.append(arrow_v(cx, y + 68, y + 106, AX, 1.8, 6))
    # Right contamination check callout
    L.append(f'<rect x="1116" y="458" width="356" height="176" rx="5" fill="{VER_BG}" stroke="{VER}" stroke-width="1.4"/>')
    L.append(f'<text x="1138" y="490" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{VER}">Decontamination Gate</text>')
    for j, t in enumerate(["• 13-gram overlap vs. test sets", "• Exact URL &amp; SHA-256 hash block", "• Residual leakage &lt; 0.02%"]):
        L.append(f'<text x="1138" y="{526+j*28}" font-family="{FONT}" font-size="11.2" fill="{INK2}">{esc(t)}</text>')
    L.append(arrow_h(975, 1116, 546, VER, 1.6, 6, dashed=True))
    L.append(caption_bar(W, H, "Figure 5. Five-stage data curation pipeline yielding 2.1B high-signal tokens (5.0% retention) with audited test-set decontamination."))
    L.append("</svg>")
    return "\n".join(L)


# 214 · Error Taxonomy & Case Study Tree (Mid-Freq)
def gen_214() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 6", "Failure Mode Taxonomy &amp; Qualitative Error Distribution",
                     "Manual audit of N = 200 residual errors decomposed into 4 orthogonal failure classes",
                     "ACADEMIC · MID · #214")
    L.append(box(540, 138, 440, 62, "Residual Errors (N = 200)", "17.6% of benchmark set", "Root", VER, VER_BG, 1.8))
    L.append(f'<line x1="760" y1="200" x2="760" y2="232" stroke="{AX}" stroke-width="1.6"/>')
    L.append(f'<line x1="210" y1="232" x2="1310" y2="232" stroke="{AX}" stroke-width="1.6"/>')

    cats = [
        (56,  "A. Hallucinated Fact", "76 cases (38%)", "Unsupported citation\nor inverted relation", VER, VER_BG),
        (414, "B. Reasoning Drift",   "58 cases (29%)", "Multi-step arithmetic\nor dropped constraint", AMB, AMB_BG),
        (772, "C. Context Truncation","42 cases (21%)", "Evidence pushed past\n128K window boundary", BLU, BLU_BG),
        (1130,"D. Format Violation",  "24 cases (12%)", "Invalid JSON schema\nor missing field", PRP, PRP_BG),
    ]
    for x, ct, cnt, ex, col, bg in cats:
        L.append(arrow_v(x + 154, 232, 272, col, 1.8))
        L.append(f'<rect x="{x}" y="272" width="308" height="398" rx="6" fill="{bg}" stroke="{col}" stroke-width="1.6"/>')
        L.append(f'<text x="{x+154}" y="308" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}" text-anchor="middle">{esc(ct)}</text>')
        L.append(f'<rect x="{x+74}" y="324" width="160" height="28" rx="14" fill="{col}"/>')
        L.append(f'<text x="{x+154}" y="343" font-family="{MONO}" font-size="11" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(cnt)}</text>')
        for j, ln in enumerate(ex.split("\n")):
            L.append(f'<text x="{x+154}" y="{396+j*24}" font-family="{FONT}" font-size="11.2" fill="{INK2}" text-anchor="middle">{esc(ln)}</text>')
        L.append(f'<rect x="{x+20}" y="458" width="268" height="190" rx="4" fill="#FFFFFF" stroke="{BDR}"/>')
        L.append(f'<text x="{x+36}" y="488" font-family="{FONT}" font-size="11" font-weight="700" fill="{col}">Mitigation Path:</text>')
        mits = {
            "A": ["Grounded quote verification", "Abstain when conf < 0.65"],
            "B": ["Step-level verifier reward", "Self-consistency voting"],
            "C": ["Hierarchical summary cache", "Dynamic sparse retrieval"],
            "D": ["Constrained grammar decode", "JSON schema AST validator"],
        }[ct[0]]
        for j, m in enumerate(mits):
            L.append(f'<text x="{x+36}" y="{520+j*28}" font-family="{FONT}" font-size="10.8" fill="{INK2}">• {esc(m)}</text>')
    L.append(caption_bar(W, H, "Figure 6. Error taxonomy over N=200 audited failures. Factual hallucination (38%) and reasoning drift (29%) dominate residual error."))
    L.append("</svg>")
    return "\n".join(L)


# 215 · Experimental Testbed Topology (Mid-Freq)
def gen_215() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 7", "Experimental Testbed &amp; Network Topology (SOSP/OSDI Style)",
                     "Hardware specs, NVLink/InfiniBand bandwidth hierarchy, and isolated load-generator harness",
                     "SYSTEMS · MID · #215")
    # Load gen
    L.append(box(56, 286, 220, 176, "Load Generator", "4× 64-core Xeon\n100GbE NICs", "Open-Loop Poisson", SKY, SKY_BG, 1.5))
    L.append(arrow_h(276, 372, 374, AX, 2.0))
    L.append(f'<text x="324" y="362" font-family="{MONO}" font-size="9.5" fill="{INK2}" text-anchor="middle">100GbE</text>')

    # Spine switch
    L.append(box(372, 314, 200, 120, "ToR / Spine Switch", "400Gb/s RoCEv2", "ECN + PFC", AMB, AMB_BG, 1.6))
    # 2 GPU compute nodes
    L.append(f'<line x1="572" y1="374" x2="640" y2="374" stroke="{AX}" stroke-width="1.8"/>')
    L.append(f'<line x1="640" y1="248" x2="640" y2="500" stroke="{AX}" stroke-width="1.8"/>')
    for idx, ny in enumerate([152, 404]):
        L.append(arrow_h(640, 700, ny + 96, AX, 1.8))
        L.append(f'<rect x="700" y="{ny}" width="760" height="198" rx="6" fill="#F8FAFC" stroke="{BLU}" stroke-width="1.6"/>')
        L.append(f'<text x="724" y="{ny+30}" font-family="{FONT}" font-size="13" font-weight="700" fill="{BLU}">Compute Node {idx}  ·  8× H100 80GB HBM3 (900 GB/s NVLink 4.0)  ·  2 TB DDR5</text>')
        for g in range(4):
            gx = 724 + g * 182
            L.append(box(gx, ny + 54, 162, 118, f"GPU {idx*4+g}–{idx*4+g+1}", "HBM3 · 160GB", "NVSwitch", GRN, GRN_BG, 1.3))
    L.append(f'<rect x="372" y="544" width="248" height="104" rx="5" fill="#F8FAFC" stroke="{PRP}" stroke-width="1.4"/>')
    L.append(f'<text x="496" y="576" font-family="{FONT}" font-size="11.8" font-weight="700" fill="{PRP}" text-anchor="middle">Telemetry &amp; Clock Sync</text>')
    L.append(f'<text x="496" y="602" font-family="{MONO}" font-size="10" fill="{INK2}" text-anchor="middle">PTP &lt; 100ns skew</text>')
    L.append(f'<text x="496" y="622" font-family="{MONO}" font-size="10" fill="{INK2}" text-anchor="middle">DCGM + eBPF Trace</text>')
    L.append(caption_bar(W, H, "Figure 7. Physical testbed topology used for all systems microbenchmarks. Isolated load generators eliminate client-side queuing bias."))
    L.append("</svg>")
    return "\n".join(L)


# 216 · Hyperparam Sensitivity Heatmap (Mid-Freq)
def gen_216() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 8", "Hyperparameter Sensitivity Heatmap (Top-K × Balance Weight λ)",
                     "Cell values denote validation accuracy (%); bold bordered cell indicates selected default configuration",
                     "ACADEMIC · MID · #216")
    lams = ["λ=0.001", "λ=0.005", "λ=0.01", "λ=0.05", "λ=0.1"]
    ks = ["k=1", "k=2", "k=3", "k=4"]
    vals = [
        [76.2, 78.0, 78.8, 77.5, 74.1],
        [79.4, 81.2, 82.4, 80.9, 77.8],
        [79.1, 80.8, 81.9, 80.3, 77.2],
        [78.0, 79.5, 80.2, 78.9, 76.0],
    ]
    x0, y0, cw, ch = 220, 178, 176, 98
    for c, ll in enumerate(lams):
        L.append(f'<text x="{x0+c*cw+cw/2}" y="{y0-16}" font-family="{MONO}" font-size="12" font-weight="700" fill="{INK}" text-anchor="middle">{esc(ll)}</text>')
    for r, kl in enumerate(ks):
        L.append(f'<text x="{x0-20}" y="{y0+r*ch+ch/2+4}" font-family="{MONO}" font-size="12" font-weight="700" fill="{INK}" text-anchor="end">{esc(kl)}</text>')
        for c, v in enumerate(vals[r]):
            if v >= 82.0: bg, fg = BLU, "#FFFFFF"
            elif v >= 80.5: bg, fg = SKY, INK
            elif v >= 78.5: bg, fg = SKY_BG, INK
            else: bg, fg = GRY_BG, INK2
            best = (r == 1 and c == 2)
            L.append(f'<rect x="{x0+c*cw}" y="{y0+r*ch}" width="{cw-4}" height="{ch-4}" rx="4" fill="{bg}" stroke="{VER if best else "#FFFFFF"}" stroke-width="{"3.2" if best else "1.5"}"/>')
            L.append(f'<text x="{x0+c*cw+cw/2-2}" y="{y0+r*ch+ch/2+5}" font-family="{MONO}" font-size="16" font-weight="700" fill="{fg}" text-anchor="middle">{v:.1f}%</text>')
            if best:
                L.append(f'<text x="{x0+c*cw+cw/2-2}" y="{y0+r*ch+ch-14}" font-family="{FONT}" font-size="9.8" font-weight="700" fill="#FEFCE8" text-anchor="middle">★ DEFAULT</text>')

    L.append(f'<rect x="1156" y="178" width="318" height="390" rx="5" fill="#F8FAFC" stroke="{BDR}"/>')
    L.append(f'<text x="1180" y="212" font-family="{FONT}" font-size="13" font-weight="700" fill="{INK}">Sensitivity Analysis</text>')
    notes = [
        "• Flat plateau around k∈{2,3},",
        "  λ∈[0.005, 0.01] confirms",
        "  strong robustness.",
        "• Too large λ=0.1 forces",
        "  uniform routing (-4.6 pts).",
        "• Default (k=2, λ=0.01)",
        "  selected for best accuracy",
        "  per FLOPs trade-off.",
    ]
    for i, n in enumerate(notes):
        L.append(f'<text x="1180" y="{252+i*28}" font-family="{FONT}" font-size="11.5" fill="{INK2}">{esc(n)}</text>')
    L.append(caption_bar(W, H, "Figure 8. Grid sensitivity over active experts k and auxiliary balance weight λ (colorblind-safe sequential blue scale)."))
    L.append("</svg>")
    return "\n".join(L)


# 217 · Theorem & Lemma Dependency DAG (Mid-Freq)
def gen_217() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 9", "Theoretical Proof Structure: Theorem &amp; Lemma Dependency DAG",
                     "Directed acyclic graph guiding readers through assumptions, intermediate lemmas, and main results",
                     "THEORY · MID · #217")
    # Level 1: Assumptions
    ass = [(100, "Assumption 1", "L-Smoothness", SKY, SKY_BG), (560, "Assumption 2", "Bounded Variance σ²", SKY, SKY_BG), (1020, "Assumption 3", "Balanced Router Init", SKY, SKY_BG)]
    for x, t, s, c, bg in ass:
        L.append(box(x, 152, 340, 78, t, s, "Section 3.1", c, bg, 1.5))
    # Level 2: Lemmas
    lems = [(220, "Lemma 1", "Variance Reduction Bound", BLU, BLU_BG), (880, "Lemma 2", "Routing Entropy Drift", BLU, BLU_BG)]
    for x, t, s, c, bg in lems:
        L.append(box(x, 316, 400, 82, t, s, "Appendix A", c, bg, 1.6))
    # Arrows A -> L
    L.append(arrow_v(270, 230, 316, BLU))
    L.append(arrow_v(620, 230, 316, BLU))
    L.append(arrow_v(1020, 230, 316, BLU))
    L.append(arrow_v(1190, 230, 316, BLU))
    # Level 3: Main Theorem
    L.append(box(440, 474, 640, 86, "Theorem 1 (Main Convergence Rate)", "O(1/√T + σ²/K) under sparse routing", "Section 3.2 ★", VER, VER_BG, 2.2))
    L.append(arrow_v(520, 398, 474, VER, 2.0))
    L.append(arrow_v(1000, 398, 474, VER, 2.0))
    # Level 4: Corollary
    L.append(box(520, 616, 480, 68, "Corollary 1: Optimal k* Scales as log(E)", "Tight match with empirical Figure 3(a)", "Section 4", GRN, GRN_BG, 1.6))
    L.append(arrow_v(760, 560, 616, GRN, 1.8))
    L.append(caption_bar(W, H, "Figure 9. Proof dependency roadmap linking core assumptions (sky), technical lemmas (blue), main theorem (vermilion), and corollary (green)."))
    L.append("</svg>")
    return "\n".join(L)


JOBS = [
    (206, "206-paper-method-overview.svg",          gen_206, "论文高频 · Method Overview 方法总览图（张量维度 × 残差 × Loss）"),
    (207, "207-paper-pareto-frontier.svg",          gen_207, "论文高频 · Pareto 前沿权衡图（Accuracy vs FLOPs）"),
    (208, "208-paper-scaling-law-ablation.svg",     gen_208, "论文高频 · Scaling Law 对数曲线 + 消融实验双联图"),
    (209, "209-paper-latency-breakdown.svg",        gen_209, "论文高频 · 系统延迟拆解堆叠柱图（Latency Breakdown）"),
    (210, "210-paper-related-work-matrix.svg",      gen_210, "论文高频 · Related Work 特性对比矩阵（✓/△/✗）"),
    (211, "211-paper-algorithm-dataflow.svg",       gen_211, "论文高频 · 算法伪代码 × 张量数据流双联图"),
    (212, "212-paper-teaser-paradigm.svg",          gen_212, "论文中频 · Fig.1 Teaser 新旧范式对比图"),
    (213, "213-paper-data-curation-funnel.svg",     gen_213, "论文中频 · 数据集清洗与去污染漏斗图"),
    (214, "214-paper-error-taxonomy-tree.svg",      gen_214, "论文中频 · 错误归因分类树与分布剖析"),
    (215, "215-paper-experimental-testbed.svg",     gen_215, "论文中频 · 系统实验 Testbed 物理拓扑图"),
    (216, "216-paper-hyperparam-heatmap.svg",       gen_216, "论文中频 · 超参数敏感度热力阵"),
    (217, "217-paper-theorem-dependency-dag.svg",   gen_217, "论文中频 · 定理与引理证明依赖 DAG"),
]


def main():
    for bid, fname, fn, _ in JOBS:
        svg = fn()
        p = OUT_DIR / fname
        p.write_text(svg, encoding="utf-8")
        ET.parse(p)
        print(f"OK #{bid} {fname} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
