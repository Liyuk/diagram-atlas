#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Chapter 22 (#218-#229, 12 Cross-Disciplinary Academic / Paper Figures).
Completes the 24-board `academic-paper` suite covering AI/ML, Systems/Hardware,
Robotics, Survey/SoK, Medicine/Meta-Analysis (PRISMA/Forest), and Causal Inference.
Pure white #FFFFFF canvas, Okabe-Ito colorblind-safe, 100% Feishu SVG compatible.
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
        f'<text x="92" y="54" font-family="{FONT}" font-size="11.2" font-weight="700" fill="{BLU}" text-anchor="middle">{esc(fig_tag)}</text>',
        f'<text x="154" y="55" font-family="{FONT}" font-size="18.2" font-weight="700" fill="{INK}">{esc(title)}</text>',
        f'<text x="44" y="80" font-family="{FONT}" font-size="11.6" fill="{MUT}">{esc(subtitle)}</text>',
        f'<rect x="{W-244}" y="38" width="200" height="24" rx="3" fill="#F8FAFC" stroke="{BDR}" stroke-width="1"/>',
        f'<text x="{W-144}" y="54" font-family="{FONT}" font-size="10.2" font-weight="600" fill="{INK2}" text-anchor="middle">{esc(domain_tag)}</text>',
    ]


def caption_bar(W, H, text):
    return "\n".join([
        f'<line x1="44" y1="{H-62}" x2="{W-44}" y2="{H-62}" stroke="{BDR}" stroke-width="1"/>',
        f'<text x="44" y="{H-38}" font-family="{FONT}" font-size="10.6" fill="{INK2}">{esc(text)}</text>',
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
        f'<text x="{x+w/2}" y="{y+h/2-4 if sub else y+h/2+4}" font-family="{FONT}" font-size="11.8" font-weight="700" fill="{INK}" text-anchor="middle">{esc(title)}</text>',
    ]
    if sub:
        out.append(f'<text x="{x+w/2}" y="{y+h/2+15}" font-family="{MONO}" font-size="9.8" fill="{INK2}" text-anchor="middle">{esc(sub)}</text>')
    if tag:
        out.append(f'<text x="{x+w/2}" y="{y-7}" font-family="{MONO}" font-size="9.3" font-weight="600" fill="{col}" text-anchor="middle">{esc(tag)}</text>')
    return "\n".join(out)


# 218 · Radar / Spider Multi-Benchmark Chart
def gen_218() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 10", "Multi-Benchmark Capability Radar (Spider Chart)",
                     "Normalized performance across 7 core benchmarks comparing Ours vs. Dense and Open-Weight baselines",
                     "ACADEMIC · AI/ML · #218")
    cx, cy, R = 520, 412, 225
    axes = ["MMLU", "GSM8K", "HumanEval", "BBH", "LongCtx", "IFEval", "Safety"]
    n = len(axes)
    for ring in (0.25, 0.5, 0.75, 1.0):
        pts = []
        for i in range(n):
            ang = -math.pi / 2 + 2 * math.pi * i / n
            pts.append(f"{cx + R*ring*math.cos(ang):.1f},{cy + R*ring*math.sin(ang):.1f}")
        L.append(f'<polygon points="{" ".join(pts)}" fill="none" stroke="{GRD}" stroke-width="1.2"/>')
        L.append(f'<text x="{cx+6}" y="{cy - R*ring + 4:.1f}" font-family="{MONO}" font-size="9.2" fill="{MUT}">{int(ring*100)}</text>')
    for i, name in enumerate(axes):
        ang = -math.pi / 2 + 2 * math.pi * i / n
        ax, ay = cx + R * math.cos(ang), cy + R * math.sin(ang)
        lx, ly = cx + (R + 30) * math.cos(ang), cy + (R + 28) * math.sin(ang)
        L.append(f'<line x1="{cx}" y1="{cy}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{BDR}" stroke-width="1"/>')
        L.append(f'<text x="{lx:.1f}" y="{ly+4:.1f}" font-family="{FONT}" font-size="12" font-weight="700" fill="{INK}" text-anchor="middle">{esc(name)}</text>')

    series = [
        ("Dense-7B Baseline", [0.64, 0.58, 0.52, 0.55, 0.44, 0.61, 0.69], GRY, "4,4", 1.8),
        ("Open-MoE-16B",      [0.76, 0.74, 0.68, 0.72, 0.63, 0.74, 0.78], BLU, "7,3", 2.2),
        ("Ours (Full) ★",     [0.88, 0.89, 0.84, 0.85, 0.87, 0.86, 0.91], VER, "",    2.8),
    ]
    for name, vals, col, dash, sw in series:
        pts = []
        for i, v in enumerate(vals):
            ang = -math.pi / 2 + 2 * math.pi * i / n
            pts.append((cx + R * v * math.cos(ang), cy + R * v * math.sin(ang)))
        d = f' stroke-dasharray="{dash}"' if dash else ""
        L.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="none" stroke="{col}" stroke-width="{sw}"{d}/>')
        for x, y in pts:
            L.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{col}" stroke="#FFFFFF" stroke-width="1"/>')

    # Right numeric summary table
    L.append(f'<rect x="900" y="148" width="570" height="516" rx="6" fill="#F8FAFC" stroke="{BDR}"/>')
    L.append(f'<text x="926" y="182" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}">Normalized Scores (0–100) &amp; Legend</text>')
    hdr = [("Benchmark", 926), ("Dense-7B", 1120), ("MoE-16B", 1245), ("Ours ★", 1375)]
    for h, hx in hdr:
        L.append(f'<text x="{hx}" y="220" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{INK2}">{esc(h)}</text>')
    L.append(f'<line x1="920" y1="230" x2="1450" y2="230" stroke="{AX}" stroke-width="1.2"/>')
    for r, ax in enumerate(axes):
        ry = 262 + r * 42
        L.append(f'<text x="926" y="{ry}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{INK}">{esc(ax)}</text>')
        L.append(f'<text x="1120" y="{ry}" font-family="{MONO}" font-size="11.5" fill="{GRY}">{int(series[0][1][r]*100)}</text>')
        L.append(f'<text x="1245" y="{ry}" font-family="{MONO}" font-size="11.5" fill="{BLU}">{int(series[1][1][r]*100)}</text>')
        L.append(f'<text x="1375" y="{ry}" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{VER}">{int(series[2][1][r]*100)} (+{int((series[2][1][r]-series[1][1][r])*100)})</text>')
    L.append(f'<line x1="920" y1="548" x2="1450" y2="548" stroke="{BDR}"/>')
    L.append(f'<text x="926" y="582" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{VER}">── Ours (solid)  ·  Mean = 87.4 (+14.3 vs MoE-16B)</text>')
    L.append(f'<text x="926" y="610" font-family="{FONT}" font-size="11.2" fill="{BLU}">- - Open-MoE-16B (dashed)  ·  Mean = 73.1</text>')
    L.append(f'<text x="926" y="636" font-family="{FONT}" font-size="11.2" fill="{GRY}">··· Dense-7B Baseline (dotted)  ·  Mean = 57.6</text>')
    L.append(caption_bar(W, H, "Figure 10. Seven-axis radar comparison across reasoning, coding, long-context, instruction following, and safety. Line styles distinguish curves in grayscale."))
    L.append("</svg>")
    return "\n".join(L)


# 219 · Embedding Manifold Before vs After (t-SNE/UMAP)
def gen_219() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 11", "Embedding Manifold Separation (t-SNE / UMAP Before vs. After)",
                     "Contrastive representation alignment transforms entangled latent clusters into linearly separable classes",
                     "ACADEMIC · AI/ML · #219")
    panels = [
        (56,  "(a) Before Alignment (Pre-trained Baseline)", "Silhouette = 0.21  ·  Overlap = High", GRY),
        (792, "(b) After Contrastive Fine-Tuning (Ours)",   "Silhouette = 0.78  ·  Margin = Clear", GRN),
    ]
    for px, ptitle, psub, pc in panels:
        L.append(f'<rect x="{px}" y="138" width="672" height="534" rx="5" fill="#F8FAFC" stroke="{pc}" stroke-width="1.5"/>')
        L.append(f'<text x="{px+24}" y="168" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}">{esc(ptitle)}</text>')
        L.append(f'<text x="{px+24}" y="190" font-family="{MONO}" font-size="10.8" font-weight="600" fill="{pc}">{esc(psub)}</text>')
        L.append(f'<rect x="{px+32}" y="208" width="608" height="428" rx="4" fill="#FFFFFF" stroke="{BDR}"/>')
    # Before points (mixed)
    pts_a = [
        (240,360,BLU,"c"),(290,410,VER,"s"),(330,350,GRN,"t"),(380,420,AMB,"d"),
        (420,380,BLU,"c"),(450,450,VER,"s"),(310,470,GRN,"t"),(490,340,AMB,"d"),
        (360,310,VER,"s"),(410,480,BLU,"c"),(270,480,AMB,"d"),(460,400,GRN,"t"),
        (350,410,BLU,"c"),(395,355,VER,"s"),(440,320,GRN,"t"),(325,515,AMB,"d"),
        (510,435,BLU,"c"),(225,435,VER,"s"),(530,390,GRN,"t"),(475,505,AMB,"d"),
    ]
    # After points (4 crisp clusters + dashed decision boundary)
    pts_b = [
        (945,305,BLU,"c"),(980,285,BLU,"c"),(965,335,BLU,"c"),(1010,315,BLU,"c"),(935,340,BLU,"c"),
        (1245,300,VER,"s"),(1285,320,VER,"s"),(1260,348,VER,"s"),(1310,295,VER,"s"),(1225,335,VER,"s"),
        (955,520,GRN,"t"),(995,500,GRN,"t"),(975,552,GRN,"t"),(1020,535,GRN,"t"),(940,560,GRN,"t"),
        (1250,515,AMB,"d"),(1290,535,AMB,"d"),(1265,565,AMB,"d"),(1315,510,AMB,"d"),(1235,550,AMB,"d"),
    ]
    # Separator cross in panel (b)
    L.append(f'<line x1="1128" y1="220" x2="1128" y2="624" stroke="{AX}" stroke-width="1.3" stroke-dasharray="6,4"/>')
    L.append(f'<line x1="836" y1="422" x2="1420" y2="422" stroke="{AX}" stroke-width="1.3" stroke-dasharray="6,4"/>')
    for cx, cy, r, col, lbl in [(968,315,62,BLU,"Class A"),(1265,320,62,VER,"Class B"),(978,530,62,GRN,"Class C"),(1272,535,62,AMB,"Class D")]:
        L.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="1.3" stroke-dasharray="4,3"/>')
        L.append(f'<text x="{cx}" y="{cy-r-8}" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{col}" text-anchor="middle">{lbl}</text>')
    for x, y, col, sh in pts_a + pts_b:
        if sh == "c": L.append(f'<circle cx="{x}" cy="{y}" r="6.5" fill="{col}"/>')
        elif sh == "s": L.append(f'<rect x="{x-6}" y="{y-6}" width="12" height="12" fill="{col}"/>')
        elif sh == "t": L.append(f'<polygon points="{x},{y-7.5} {x+7},{y+6} {x-7},{y+6}" fill="{col}"/>')
        else: L.append(f'<polygon points="{x},{y-8} {x+7},{y} {x},{y+8} {x-7},{y}" fill="{col}"/>')
    L.append(caption_bar(W, H, "Figure 11. 2D UMAP projections of 4 semantic classes before (a) and after (b) contrastive alignment. Distinct marker shapes preserve class identity in grayscale."))
    L.append("</svg>")
    return "\n".join(L)


# 220 · Attention / Token Attribution Heatmap
def gen_220() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 12", "Cross-Attention &amp; Token Attribution Heatmap (Interpretability)",
                     "Normalized attention weights showing grounded alignment between generated output tokens and input evidence",
                     "ACADEMIC · NLP/XAI · #220")
    src_toks = ["The", "patient", "showed", "elevated", "troponin", "I", "levels", "after", "surgery"]
    tgt_toks = ["Elevated", "biomarker", "troponin", "indicates", "cardiac", "stress"]
    mat = [
        [0.02, 0.04, 0.08, 0.78, 0.04, 0.01, 0.02, 0.01, 0.00],
        [0.01, 0.03, 0.05, 0.14, 0.42, 0.12, 0.21, 0.01, 0.01],
        [0.01, 0.02, 0.02, 0.06, 0.82, 0.05, 0.01, 0.01, 0.00],
        [0.03, 0.05, 0.18, 0.12, 0.24, 0.04, 0.14, 0.10, 0.10],
        [0.01, 0.08, 0.04, 0.10, 0.56, 0.08, 0.06, 0.03, 0.04],
        [0.02, 0.05, 0.06, 0.22, 0.18, 0.04, 0.11, 0.12, 0.20],
    ]
    x0, y0, cw, ch = 200, 176, 118, 72
    for c, tk in enumerate(src_toks):
        L.append(f'<text x="{x0+c*cw+cw/2}" y="{y0-14}" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{INK}" text-anchor="middle">{esc(tk)}</text>')
    for r, tk in enumerate(tgt_toks):
        L.append(f'<text x="{x0-16}" y="{y0+r*ch+ch/2+4}" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{INK}" text-anchor="end">{esc(tk)}</text>')
        for c, v in enumerate(mat[r]):
            if v >= 0.55: bg, fg = BLU, "#FFFFFF"
            elif v >= 0.25: bg, fg = SKY, INK
            elif v >= 0.10: bg, fg = SKY_BG, INK2
            else: bg, fg = "#F8FAFC", MUT
            L.append(f'<rect x="{x0+c*cw}" y="{y0+r*ch}" width="{cw-3}" height="{ch-3}" rx="3" fill="{bg}" stroke="{VER if v>=0.75 else "#FFFFFF"}" stroke-width="{"2.4" if v>=0.75 else "1"}"/>')
            L.append(f'<text x="{x0+c*cw+cw/2-1.5}" y="{y0+r*ch+ch/2+4}" font-family="{MONO}" font-size="11.5" font-weight="{"700" if v>=0.25 else "500"}" fill="{fg}" text-anchor="middle">{v:.2f}</text>')
    # Colorbar legend
    L.append(f'<text x="1310" y="210" font-family="{FONT}" font-size="12" font-weight="700" fill="{INK}">Attention α_ij</text>')
    for i, (bg, lbl) in enumerate([(BLU,"0.55–1.00 (High)"),(SKY,"0.25–0.54"),(SKY_BG,"0.10–0.24"),("#F8FAFC","0.00–0.09")]):
        L.append(f'<rect x="1310" y="{228+i*36}" width="26" height="24" rx="2" fill="{bg}" stroke="{BDR}"/>')
        L.append(f'<text x="1346" y="{245+i*36}" font-family="{MONO}" font-size="10.2" fill="{INK2}">{esc(lbl)}</text>')
    L.append(f'<rect x="1310" y="400" width="166" height="106" rx="4" fill="{VER_BG}" stroke="{VER}" stroke-width="1.3"/>')
    L.append(f'<text x="1324" y="428" font-family="{FONT}" font-size="11" font-weight="700" fill="{VER}">Peak Grounding</text>')
    L.append(f'<text x="1324" y="454" font-family="{FONT}" font-size="10.2" fill="{INK2}">troponin → troponin</text>')
    L.append(f'<text x="1324" y="476" font-family="{MONO}" font-size="11" font-weight="700" fill="{VER}">α = 0.82 (argmax)</text>')
    L.append(caption_bar(W, H, "Figure 12. Head-averaged cross-attention matrix (Layer 18). Vermilion borders mark top attribution anchors exceeding α ≥ 0.75."))
    L.append("</svg>")
    return "\n".join(L)


# 221 · Multi-Stage RLHF / GRPO Training Curriculum
def gen_221() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 13", "Multi-Stage Post-Training Curriculum (PT → SFT → RM → GRPO)",
                     "Explicit visual encoding of frozen vs. trainable parameters, data mixtures, and reward signals per stage",
                     "ACADEMIC · LLM · #221")
    stages = [
        ("Stage 1 · Pre-Training", "2T web + code tokens", [("Backbone", "TRAIN", VER, VER_BG), ("Embed", "TRAIN", VER, VER_BG), ("LM Head", "TRAIN", VER, VER_BG)], "Loss: Next-Token CE"),
        ("Stage 2 · SFT", "120K verified traces", [("Backbone", "TRAIN", BLU, BLU_BG), ("Embed", "FROZEN", GRY, GRY_BG), ("LM Head", "TRAIN", BLU, BLU_BG)], "Loss: Masked CE (LoRA/Full)"),
        ("Stage 3 · Reward Model", "80K pref pairs (y+ > y-)", [("Backbone", "FROZEN", GRY, GRY_BG), ("RM Proj", "TRAIN", AMB, AMB_BG), ("Ref Policy", "FROZEN", GRY, GRY_BG)], "Loss: Bradley-Terry Rank"),
        ("Stage 4 · GRPO / RL", "Online rollouts (G=8)", [("Policy π_θ", "TRAIN", GRN, GRN_BG), ("Ref π_ref", "FROZEN", GRY, GRY_BG), ("Verifier", "FROZEN", GRY, GRY_BG)], "Obj: Clipped Adv − β·KL"),
    ]
    for i, (st, data, mods, obj) in enumerate(stages):
        sx = 48 + i * 366
        L.append(f'<rect x="{sx}" y="152" width="326" height="458" rx="6" fill="#F8FAFC" stroke="{AX}" stroke-width="1.4"/>')
        L.append(f'<rect x="{sx}" y="152" width="326" height="58" rx="6" fill="{[VER,BLU,AMB,GRN][i]}"/>')
        L.append(f'<text x="{sx+163}" y="178" font-family="{FONT}" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(st)}</text>')
        L.append(f'<text x="{sx+163}" y="199" font-family="{MONO}" font-size="9.8" fill="#FFFFFF" text-anchor="middle">{esc(data)}</text>')
        for j, (mn, status, col, bg) in enumerate(mods):
            my = 240 + j * 98
            dashed = status == "FROZEN"
            L.append(box(sx + 24, my, 278, 72, mn, f"[{status}]", "", col, bg, 1.5, dashed=dashed))
        L.append(f'<rect x="{sx+20}" y="544" width="286" height="46" rx="4" fill="#FFFFFF" stroke="{BDR}"/>')
        L.append(f'<text x="{sx+163}" y="571" font-family="{MONO}" font-size="10.2" font-weight="700" fill="{INK}" text-anchor="middle">{esc(obj)}</text>')
        if i < 3:
            L.append(arrow_h(sx + 326, sx + 366, 381, AX, 2.0))
    # Legend bar
    L.append(f'<rect x="48" y="636" width="1424" height="48" rx="5" fill="#F8FAFC" stroke="{BDR}"/>')
    L.append(f'<text x="760" y="665" font-family="{FONT}" font-size="12" font-weight="600" fill="{INK2}" text-anchor="middle">Solid colored box = Trainable parameters (updated via AdamW)    |    Dashed gray box = Frozen parameters (stop-gradient / inference only)</text>')
    L.append(caption_bar(W, H, "Figure 13. Four-stage training curriculum explicitly separating trainable (solid) and frozen (dashed) modules across PT, SFT, RM, and GRPO."))
    L.append("</svg>")
    return "\n".join(L)


# 222 · Systems Tail-Latency CDF (P50 / P95 / P99)
def gen_222() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 14", "Tail-Latency Cumulative Distribution Function (CDF)",
                     "SOSP/OSDI standard view highlighting P50, P95, and P99 tail reduction across concurrent loads",
                     "SYSTEMS · OSDI · #222")
    x0, y0, pw, ph = 140, 152, 980, 500
    for i in range(6):
        gy = y0 + i * (ph / 5)
        L.append(f'<line x1="{x0}" y1="{gy}" x2="{x0+pw}" y2="{gy}" stroke="{GRD}"/>')
        L.append(f'<text x="{x0-12}" y="{gy+4}" font-family="{MONO}" font-size="10.5" fill="{INK2}" text-anchor="end">{100-i*20}%</text>')
    for i in range(6):
        gx = x0 + i * (pw / 5)
        L.append(f'<line x1="{gx}" y1="{y0}" x2="{gx}" y2="{y0+ph}" stroke="{GRD}"/>')
        L.append(f'<text x="{gx}" y="{y0+ph+22}" font-family="{MONO}" font-size="10.5" fill="{INK2}" text-anchor="middle">{i*100}ms</text>')
    # Horizontal percentile guide lines
    for pct, lbl in [(0.50, "P50"), (0.95, "P95"), (0.99, "P99")]:
        py = y0 + ph * (1 - pct)
        L.append(f'<line x1="{x0}" y1="{py}" x2="{x0+pw}" y2="{py}" stroke="{MUT}" stroke-width="1" stroke-dasharray="4,4"/>')
        L.append(f'<text x="{x0+pw+10}" y="{py+4}" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{INK2}">{lbl}</text>')
    # CDF curves
    base_pts = [(0,0),(45,0.12),(90,0.34),(140,0.52),(210,0.74),(300,0.88),(390,0.95),(470,0.99),(500,1.0)]
    opt_pts  = [(0,0),(30,0.22),(65,0.52),(100,0.76),(145,0.91),(185,0.95),(225,0.99),(290,1.0),(500,1.0)]
    def to_xy(pts):
        return " ".join(f"{x0 + ms*pw/500:.1f},{y0 + ph*(1-p):.1f}" for ms, p in pts)
    L.append(f'<polyline points="{to_xy(base_pts)}" fill="none" stroke="{BLU}" stroke-width="2.4" stroke-dasharray="6,4"/>')
    L.append(f'<polyline points="{to_xy(opt_pts)}" fill="none" stroke="{VER}" stroke-width="2.8"/>')
    # P99 gap annotation
    p99y = y0 + ph * 0.01
    L.append(arrow_h(x0 + 225*pw/500, x0 + 470*pw/500, p99y + 26, VER, 1.8, 6))
    L.append(f'<text x="{x0 + 347*pw/500:.1f}" y="{p99y+48}" font-family="{MONO}" font-size="11" font-weight="700" fill="{VER}" text-anchor="middle">−52% P99 Tail (470→225ms)</text>')
    L.append(f'<line x1="{x0}" y1="{y0+ph}" x2="{x0+pw}" y2="{y0+ph}" stroke="{AX}" stroke-width="1.8"/>')
    L.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0+ph}" stroke="{AX}" stroke-width="1.8"/>')
    L.append(f'<text x="{x0+pw/2}" y="{y0+ph+50}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{INK}" text-anchor="middle">Request Latency (ms)</text>')
    L.append(f'<text x="56" y="{y0+ph/2}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{INK}" text-anchor="middle" transform="rotate(-90 56 {y0+ph/2})">CDF — Fraction of Requests</text>')
    # Summary card
    L.append(f'<rect x="1186" y="152" width="290" height="320" rx="5" fill="#F8FAFC" stroke="{BDR}"/>')
    L.append(f'<text x="1208" y="186" font-family="{FONT}" font-size="13" font-weight="700" fill="{INK}">Tail Metrics</text>')
    for i, (t, col) in enumerate([("── Ours (solid)", VER), ("- - Baseline (dashed)", BLU), ("P50: 65ms vs 136ms", INK2), ("P95: 185ms vs 390ms", INK2), ("P99: 225ms vs 470ms", VER)]):
        L.append(f'<text x="1208" y="{228+i*42}" font-family="{MONO}" font-size="11.5" font-weight="{"700" if i in (0,4) else "500"}" fill="{col}">{esc(t)}</text>')
    L.append(caption_bar(W, H, "Figure 14. End-to-end latency CDF under 1,000 RPS sustained load. Left-shifted solid curve confirms lower median and tail latency."))
    L.append("</svg>")
    return "\n".join(L)


# 223 · Hardware Microarch (Systolic Array x SRAM/HBM)
def gen_223() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 15", "Hardware Microarchitecture &amp; On-Chip Memory Dataflow",
                     "ISCA/ASPLOS style accelerator diagram showing HBM3 → Global SRAM → Systolic Array PE grid",
                     "SYSTEMS · HW · #223")
    # HBM3
    L.append(box(56, 176, 200, 444, "HBM3 Stack", "80 GB · 3.35 TB/s", "Off-Chip DRAM", GRY, GRY_BG, 1.8))
    L.append(arrow_h(256, 366, 398, BLU, 2.2))
    L.append(f'<text x="311" y="384" font-family="{MONO}" font-size="9.5" fill="{BLU}" text-anchor="middle">DMA / Tile</text>')
    # Global SRAM
    L.append(box(366, 176, 240, 444, "Global SRAM", "50 MB · 19 TB/s", "Double-Buffered", BLU, BLU_BG, 1.8))
    L.append(arrow_h(606, 706, 280, VER, 1.9))
    L.append(arrow_h(606, 706, 510, GRN, 1.9))
    L.append(f'<text x="656" y="268" font-family="{MONO}" font-size="9.2" fill="{VER}" text-anchor="middle">W tile</text>')
    L.append(f'<text x="656" y="498" font-family="{MONO}" font-size="9.2" fill="{GRN}" text-anchor="middle">A tile</text>')
    # Systolic Array PE Grid (4x4)
    L.append(f'<rect x="706" y="156" width="460" height="484" rx="6" fill="#F8FAFC" stroke="{AX}" stroke-width="1.8"/>')
    L.append(f'<text x="936" y="186" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}" text-anchor="middle">Systolic Array (128×128 MACs · 4×4 tile view)</text>')
    for r in range(4):
        for c in range(4):
            px, py = 746 + c * 100, 212 + r * 98
            L.append(f'<rect x="{px}" y="{py}" width="80" height="76" rx="4" fill="{VER_BG if (r+c)%2==0 else "#FFFFFF"}" stroke="{VER}" stroke-width="1.3"/>')
            L.append(f'<text x="{px+40}" y="{py+34}" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{INK}" text-anchor="middle">PE</text>')
            L.append(f'<text x="{px+40}" y="{py+52}" font-family="{MONO}" font-size="9" fill="{MUT}" text-anchor="middle">[{r},{c}]</text>')
            if c < 3: L.append(arrow_h(px + 80, px + 100, py + 38, GRN, 1.1, 4))
            if r < 3: L.append(arrow_v(px + 40, py + 76, py + 98, BLU, 1.1, 4))
    # Post-processing unit
    L.append(arrow_h(1166, 1236, 398, AX, 2.0))
    L.append(box(1236, 224, 228, 150, "Vector SFU", "Softmax / GELU", "FP16 → BF16", AMB, AMB_BG, 1.6))
    L.append(arrow_v(1350, 374, 428, AMB, 1.8))
    L.append(box(1236, 428, 228, 146, "Accumulator", "FP32 Output Buf", "Write-back", GRN, GRN_BG, 1.6))
    L.append(caption_bar(W, H, "Figure 15. Output-stationary systolic array accelerator. Arrows depict horizontal activation broadcast (green) and vertical weight streaming (blue)."))
    L.append("</svg>")
    return "\n".join(L)


# 224 · Robotics Perception-Planning-Control Closed Loop
def gen_224() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 16", "Robotics Perception–Planning–Control Closed Loop",
                     "ICRA/RSS/CoRL style control loop annotated with frame transforms (SE(3)) and loop frequencies",
                     "ACADEMIC · ROBOTICS · #224")
    blocks = [
        (56,  "Sensors", "LiDAR · RGB-D\nIMU · Encoders", "100–200 Hz", SKY, SKY_BG),
        (340, "Perception &amp; SLAM", "BEV + Pose Est.\nT_world←cam", "30 Hz", BLU, BLU_BG),
        (624, "World Model &amp; Plan", "Trajectory Opt.\nMPC / Diffusion", "10–20 Hz", PRP, PRP_BG),
        (908, "Whole-Body Ctrl", "Inverse Dyn.\nT_base←ee", "250 Hz", GRN, GRN_BG),
        (1192,"Actuators", "Joint Torques\nτ_des (Nm)", "1 kHz", VER, VER_BG),
    ]
    for i, (bx, t, s, hz, col, bg) in enumerate(blocks):
        L.append(box(bx, 240, 232, 144, t, s.replace("\n", " · "), hz, col, bg, 1.7))
        if i < len(blocks) - 1:
            L.append(arrow_h(bx + 232, bx + 284, 312, AX, 2.0))
    # Feedback loop back to Sensors / SLAM
    L.append(f'<line x1="1308" y1="384" x2="1308" y2="548" stroke="{VER}" stroke-width="2.0" stroke-dasharray="6,4"/>')
    L.append(f'<line x1="1308" y1="548" x2="172" y2="548" stroke="{VER}" stroke-width="2.0" stroke-dasharray="6,4"/>')
    L.append(arrow_v(172, 548, 384, VER, 2.0, 6.5, dashed=True))
    L.append(f'<rect x="520" y="528" width="480" height="40" rx="20" fill="{VER_BG}" stroke="{VER}" stroke-width="1.4"/>')
    L.append(f'<text x="760" y="553" font-family="{MONO}" font-size="11.2" font-weight="700" fill="{VER}" text-anchor="middle">Physical World Feedback  ·  State x_{{t+1}} = f(x_t, u_t) + w_t</text>')
    # Safety monitor
    L.append(box(624, 608, 400, 62, "Real-Time Safety Shield (CBF)", "Hard collision &amp; torque bounds", "", AMB, AMB_BG, 1.5))
    L.append(arrow_v(1024, 608, 384, AMB, 1.4, 5, dashed=True))
    L.append(caption_bar(W, H, "Figure 16. Hierarchical robot autonomy loop with explicit SE(3) coordinate frame transforms and multi-rate execution frequencies."))
    L.append("</svg>")
    return "\n".join(L)


# 225 · Survey Taxonomy Tree (with citation tags [N])
def gen_225() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 17", "Survey Taxonomy Tree: LLM Agent Architectures (2023–2026)",
                     "Hierarchical literature organization with representative citations [n] — classic Survey/SoK Fig. 1",
                     "ACADEMIC · SURVEY · #225")
    L.append(box(44, 344, 236, 98, "LLM Agents", "Survey Taxonomy", "Root", INK, "#F1F5F9", 2.0))
    branches = [
        (140, "1. Planning",       BLU, BLU_BG, ["Chain-of-Thought [12]", "Tree-of-Thoughts [18]", "MCTS / Search [31]"]),
        (312, "2. Memory",         GRN, GRN_BG, ["Sliding Context [7]", "Vector Episodic [22]", "Structured Graph [44]"]),
        (484, "3. Tool Use &amp; MCP", VER, VER_BG, ["Function Calling [9]", "MCP Standard Bus [51]", "Code Sandbox [38]"]),
    ]
    L.append(f'<line x1="280" y1="393" x2="340" y2="393" stroke="{AX}" stroke-width="1.8"/>')
    L.append(f'<line x1="340" y1="189" x2="340" y2="533" stroke="{AX}" stroke-width="1.8"/>')
    for y, bt, col, bg, leaves in branches:
        L.append(arrow_h(340, 396, y + 49, col, 1.8))
        L.append(box(396, y, 250, 98, bt, f"{len(leaves)} paradigms", "", col, bg, 1.7))
        L.append(f'<line x1="646" y1="{y+49}" x2="704" y2="{y+49}" stroke="{col}" stroke-width="1.5"/>')
        L.append(f'<line x1="704" y1="{y+2}" x2="704" y2="{y+96}" stroke="{col}" stroke-width="1.5"/>')
        for j, lf in enumerate(leaves):
            ly = y - 16 + j * 46
            L.append(arrow_h(704, 756, ly + 18, col, 1.3, 4.5))
            L.append(f'<rect x="756" y="{ly}" width="690" height="36" rx="4" fill="#FFFFFF" stroke="{col}" stroke-width="1.1"/>')
            L.append(f'<text x="774" y="{ly+22}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{INK}">{esc(lf)}</text>')
            L.append(f'<text x="1428" y="{ly+22}" font-family="{MONO}" font-size="10" fill="{MUT}" text-anchor="end">{"2023" if j==0 else "2024" if j==1 else "2025–26"}</text>')
    L.append(caption_bar(W, H, "Figure 17. Literature taxonomy organizing LLM agent research into Planning, Memory, and Tool Use with representative citation keys [n]."))
    L.append("</svg>")
    return "\n".join(L)


# 226 · Tech Evolution Branch Timeline (2017 -> 2026)
def gen_226() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 18", "Paradigm Evolution Timeline (2017 → 2026)",
                     "Chronological milestones branching from core Transformer foundations into Reasoning &amp; Agentic tracks",
                     "ACADEMIC · SURVEY · #226")
    # Main spine
    L.append(f'<line x1="80" y1="398" x2="1440" y2="398" stroke="{AX}" stroke-width="3.2"/>')
    L.append(f'<polygon points="1456,398 1438,388 1438,408" fill="{AX}"/>')
    milestones = [
        (160,  "2017", "Transformer", "Self-Attention", "top", BLU),
        (360,  "2020", "GPT-3 / Scaling", "In-Context", "bot", BLU),
        (560,  "2022", "InstructGPT / CoT", "RLHF Alignment", "top", AMB),
        (760,  "2023", "vLLM / FlashAttn", "Efficient Serving", "bot", GRN),
        (960,  "2024", "DeepSeek / MoE", "Sparse Reasoning", "top", VER),
        (1160, "2025", "MCP &amp; Multi-Agent", "Tool Standards", "bot", PRP),
        (1340, "2026", "Live Systems ★", "Self-Evolving", "top", VER),
    ]
    for x, yr, t, s, pos, col in milestones:
        L.append(f'<circle cx="{x}" cy="398" r="10" fill="{col}" stroke="#FFFFFF" stroke-width="2.5"/>')
        if pos == "top":
            L.append(f'<line x1="{x}" y1="388" x2="{x}" y2="270" stroke="{col}" stroke-width="1.6"/>')
            L.append(box(x - 102, 174, 204, 96, f"{yr} · {t}", s, "", col, "#F8FAFC", 1.5))
        else:
            L.append(f'<line x1="{x}" y1="408" x2="{x}" y2="520" stroke="{col}" stroke-width="1.6"/>')
            L.append(box(x - 102, 520, 204, 96, f"{yr} · {t}", s, "", col, "#F8FAFC", 1.5))
    L.append(caption_bar(W, H, "Figure 18. Evolution timeline of modern foundation models and agentic systems (2017–2026)."))
    L.append("</svg>")
    return "\n".join(L)


# 227 · PRISMA Systematic Review Flowchart
def gen_227() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 19", "PRISMA 2020 Systematic Review Screening Flowchart",
                     "Mandatory reporting standard for Nature / Lancet / medical &amp; social-science meta-analyses",
                     "MED / SOCIAL · PRISMA · #227")
    phases = [
        ("Identification", 148, 128, SKY),
        ("Screening",      316, 170, BLU),
        ("Included",       526, 118, GRN),
    ]
    for name, y, h, col in phases:
        L.append(f'<rect x="56" y="{y}" width="170" height="{h}" rx="4" fill="{col}"/>')
        L.append(f'<text x="141" y="{y+h/2+5}" font-family="{FONT}" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(name)}</text>')
    # Main flow boxes
    L.append(box(310, 148, 420, 108, "Records Identified (n = 4,820)", "PubMed: 2,140 · ArXiv: 1,980 · IEEE: 700", "", SKY, SKY_BG, 1.5))
    L.append(arrow_h(730, 860, 202, VER))
    L.append(box(860, 158, 460, 88, "Removed Before Screening (n = 1,190)", "Duplicates (940) · Retracted / non-EN (250)", "", VER, VER_BG, 1.3, dashed=True))
    L.append(arrow_v(520, 256, 316, AX, 1.8))
    L.append(box(310, 316, 420, 150, "Records Screened (n = 3,630)", "Title &amp; abstract dual-reviewer audit", "", BLU, BLU_BG, 1.5))
    L.append(arrow_h(730, 860, 391, VER))
    L.append(box(860, 326, 460, 130, "Excluded at Full-Text (n = 3,482)", "Wrong population (1,820) · No control (1,112) · Other (550)", "", VER, VER_BG, 1.3, dashed=True))
    L.append(arrow_v(520, 466, 526, GRN, 2.0))
    L.append(box(310, 526, 420, 118, "Studies Included in Synthesis (n = 148)", "Quantitative meta-analysis: n = 64 RCTs", "", GRN, GRN_BG, 2.0))
    L.append(caption_bar(W, H, "Figure 19. PRISMA 2020 flow diagram documenting study identification, dual screening, exclusions, and final meta-analysis cohort."))
    L.append("</svg>")
    return "\n".join(L)


# 228 · Forest Plot (Meta-Analysis Effect Size + 95% CI)
def gen_228() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 20", "Meta-Analysis Forest Plot (Odds Ratio &amp; 95% CI)",
                     "Standard clinical / causal-experiment summary with vertical null line (OR = 1.0) and pooled diamond",
                     "MED / CAUSAL · #228")
    x0, w = 540, 580
    def or_x(val):
        return x0 + (math.log(val) - math.log(0.25)) / (math.log(4.0) - math.log(0.25)) * w
    # Null line OR=1.0
    nx = or_x(1.0)
    L.append(f'<line x1="{nx:.1f}" y1="146" x2="{nx:.1f}" y2="624" stroke="{AX}" stroke-width="1.6" stroke-dasharray="5,4"/>')
    for tick in [0.25, 0.5, 1.0, 2.0, 4.0]:
        tx = or_x(tick)
        L.append(f'<line x1="{tx:.1f}" y1="624" x2="{tx:.1f}" y2="634" stroke="{AX}" stroke-width="1.4"/>')
        L.append(f'<text x="{tx:.1f}" y="652" font-family="{MONO}" font-size="10.5" fill="{INK2}" text-anchor="middle">{tick}</text>')
    L.append(f'<line x1="{x0}" y1="624" x2="{x0+w}" y2="624" stroke="{AX}" stroke-width="1.6"/>')
    L.append(f'<text x="{x0+80}" y="680" font-family="{FONT}" font-size="11" font-weight="700" fill="{GRN}">← Favors Treatment</text>')
    L.append(f'<text x="{x0+w-150}" y="680" font-family="{FONT}" font-size="11" font-weight="700" fill="{VER}">Favors Control →</text>')
    # Headers
    L.append(f'<text x="64" y="160" font-family="{FONT}" font-size="12" font-weight="700" fill="{INK}">Study (Year)</text>')
    L.append(f'<text x="360" y="160" font-family="{FONT}" font-size="12" font-weight="700" fill="{INK}">Weight</text>')
    L.append(f'<text x="1180" y="160" font-family="{FONT}" font-size="12" font-weight="700" fill="{INK}">OR [95% CI]</text>')

    studies = [
        ("Chen et al. (2021)",    "14.2%", 0.62, 0.44, 0.87, 10),
        ("Patel et al. (2022)",   "18.5%", 0.74, 0.56, 0.98, 12),
        ("Müller et al. (2023)",  "11.8%", 0.88, 0.60, 1.29, 9),
        ("Kim et al. (2024)",     "21.4%", 0.58, 0.45, 0.75, 14),
        ("Okafor et al. (2024)",  "16.3%", 0.69, 0.51, 0.93, 11),
        ("Lopez et al. (2025)",   "17.8%", 0.64, 0.48, 0.85, 12),
    ]
    for i, (name, wt, est, lo, hi, sz) in enumerate(studies):
        ry = 212 + i * 58
        L.append(f'<text x="64" y="{ry+4}" font-family="{FONT}" font-size="12" fill="{INK}">{esc(name)}</text>')
        L.append(f'<text x="360" y="{ry+4}" font-family="{MONO}" font-size="11.2" fill="{INK2}">{wt}</text>')
        L.append(f'<line x1="{or_x(lo):.1f}" y1="{ry}" x2="{or_x(hi):.1f}" y2="{ry}" stroke="{BLU}" stroke-width="2"/>')
        L.append(f'<rect x="{or_x(est)-sz/2:.1f}" y="{ry-sz/2:.1f}" width="{sz}" height="{sz}" fill="{BLU}"/>')
        L.append(f'<text x="1180" y="{ry+4}" font-family="{MONO}" font-size="11.2" fill="{INK2}">{est:.2f} [{lo:.2f}, {hi:.2f}]</text>')
    # Pooled diamond
    py = 576
    L.append(f'<line x1="64" y1="538" x2="1440" y2="538" stroke="{BDR}"/>')
    L.append(f'<text x="64" y="{py+5}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{VER}">Pooled Effect (Random, I²=12%)</text>')
    L.append(f'<text x="360" y="{py+5}" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{INK}">100.0%</text>')
    L.append(f'<polygon points="{or_x(0.67):.1f},{py-13} {or_x(0.76):.1f},{py} {or_x(0.67):.1f},{py+13} {or_x(0.59):.1f},{py}" fill="{VER}"/>')
    L.append(f'<text x="1180" y="{py+5}" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{VER}">0.67 [0.59, 0.76]</text>')
    L.append(caption_bar(W, H, "Figure 20. Random-effects forest plot showing 33% odds reduction (pooled OR = 0.67, p < 0.001) with low heterogeneity (I² = 12%)."))
    L.append("</svg>")
    return "\n".join(L)


# 229 · Causal Inference DAG (Confounder / Mediator / Collider + do(X))
def gen_229() -> str:
    W, H = 1520, 796
    L = paper_header(W, H, "Figure 21", "Causal Inference DAG: Confounder, Mediator &amp; Collider",
                     "Pearl structural causal model contrasting backdoor adjustment vs. do(X) intervention graph",
                     "ECONOMICS / CAUSAL · #229")
    # Panel (a) Observational DAG
    L.append(f'<rect x="48" y="142" width="680" height="528" rx="6" fill="#F8FAFC" stroke="{BDR}"/>')
    L.append(f'<text x="72" y="176" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{INK}">(a) Observational Graph (Backdoor Bias Active)</text>')
    L.append(box(288, 224, 200, 68, "Z (Confounder)", "baseline health", "ADJUST", AMB, AMB_BG, 1.8))
    L.append(box(98,  384, 178, 70, "X (Treatment)", "intervention", "", BLU, BLU_BG, 1.8))
    L.append(box(316, 384, 148, 70, "M (Mediator)", "pathway", "", GRN, GRN_BG, 1.5))
    L.append(box(504, 384, 176, 70, "Y (Outcome)", "recovery", "", VER, VER_BG, 1.8))
    L.append(box(288, 540, 200, 68, "C (Collider)", "selection bias", "DO NOT COND.", PRP, PRP_BG, 1.6, dashed=True))
    L.append(arrow_v(220, 292, 384, AMB, 1.8))
    L.append(arrow_v(556, 292, 384, AMB, 1.8))
    L.append(arrow_h(276, 316, 419, GRN, 1.9))
    L.append(arrow_h(464, 504, 419, GRN, 1.9))
    L.append(arrow_v(220, 454, 540, PRP, 1.5, 5, dashed=True))
    L.append(arrow_v(556, 454, 540, PRP, 1.5, 5, dashed=True))

    # Panel (b) Interventional do(X) DAG
    L.append(f'<rect x="792" y="142" width="680" height="528" rx="6" fill="{GRN_BG}" stroke="{GRN}" stroke-width="1.6"/>')
    L.append(f'<text x="816" y="176" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{GRN}">(b) Interventional Graph under do(X) (Backdoor Cut)</text>')
    L.append(box(1032, 224, 200, 68, "Z (Confounder)", "independent of X", "", AMB, "#FFFFFF", 1.4))
    L.append(box(842,  384, 178, 70, "do(X = x)", "randomized", "INTERVENE", BLU, BLU_BG, 2.2))
    L.append(box(1060, 384, 148, 70, "M (Mediator)", "causal path", "", GRN, "#FFFFFF", 1.6))
    L.append(box(1248, 384, 176, 70, "Y (Outcome)", "E[Y | do(X)]", "", VER, VER_BG, 2.0))
    # Cut mark on Z -> X
    L.append(f'<line x1="1032" y1="292" x2="964" y2="384" stroke="{VER}" stroke-width="1.4" stroke-dasharray="4,4"/>')
    L.append(f'<text x="976" y="338" font-family="{FONT}" font-size="18" font-weight="800" fill="{VER}">✂</text>')
    L.append(arrow_v(1300, 292, 384, AMB, 1.6))
    L.append(arrow_h(1020, 1060, 419, GRN, 2.2))
    L.append(arrow_h(1208, 1248, 419, GRN, 2.2))
    L.append(f'<rect x="842" y="534" width="582" height="78" rx="5" fill="#FFFFFF" stroke="{GRN}" stroke-width="1.3"/>')
    L.append(f'<text x="1133" y="566" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{INK}" text-anchor="middle">P(Y | do(X)) = Σ_z P(Y | X, Z=z) · P(Z=z)</text>')
    L.append(f'<text x="1133" y="592" font-family="{FONT}" font-size="10.8" fill="{MUT}" text-anchor="middle">Adjust for Confounder Z; never condition on Collider C or Mediator M (for total effect)</text>')
    L.append(caption_bar(W, H, "Figure 21. Causal DAG illustrating backdoor confounding, collider bias, and structural identification via the do-operator."))
    L.append("</svg>")
    return "\n".join(L)


JOBS_CH22 = [
    (218, "218-paper-radar-benchmark.svg",        gen_218, "论文全科 · 多维能力雷达图（7 Benchmarks 对比）"),
    (219, "219-paper-embedding-manifold.svg",     gen_219, "论文全科 · Embedding 表征空间与边界对照图（UMAP）"),
    (220, "220-paper-attention-attribution.svg",  gen_220, "论文全科 · Attention / Token 归因对齐热力图"),
    (221, "221-paper-rlhf-curriculum-stages.svg", gen_221, "论文全科 · 多阶段训练 / RLHF / GRPO 参数冻结路线图"),
    (222, "222-paper-tail-latency-cdf.svg",       gen_222, "论文全科 · 系统尾延迟 CDF 曲线（P50 / P95 / P99）"),
    (223, "223-paper-hardware-systolic-hbm.svg",  gen_223, "论文全科 · 芯片微架构与片上存储层次（Systolic × HBM）"),
    (224, "224-paper-robotics-ppc-loop.svg",      gen_224, "论文全科 · 机器人感知-规划-控制闭环 × 坐标系链路"),
    (225, "225-paper-survey-taxonomy-tree.svg",   gen_225, "论文全科 · Survey 综述领域分类学树（带引用键 [n]）"),
    (226, "226-paper-evolution-timeline.svg",     gen_226, "论文全科 · 技术范式演进分支时间轴（2017→2026）"),
    (227, "227-paper-prisma-review-flow.svg",     gen_227, "论文全科 · PRISMA 2020 系统综述筛选流程图"),
    (228, "228-paper-forest-plot-meta.svg",       gen_228, "论文全科 · 临床/因果森林图（Forest Plot · 95% CI）"),
    (229, "229-paper-causal-inference-dag.svg",   gen_229, "论文全科 · 因果推断 DAG（Confounder / Collider / do(X)）"),
]


def main():
    for bid, fname, fn, _ in JOBS_CH22:
        svg = fn()
        p = OUT_DIR / fname
        p.write_text(svg, encoding="utf-8")
        ET.parse(p)
        print(f"OK #{bid} {fname} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
