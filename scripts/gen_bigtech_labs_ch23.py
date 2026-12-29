#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Chapter 23 (#230-#234, 5 Big-Tech Lab Signature Diagrams):
  #230 Anthropic (warm sand #FAF7F2 · Building Effective Agents 5 patterns)
  #231 Apple HIG / Keynote Bento (12-col strict grid · hardware rounded cards)
  #232 Google DeepMind (scientific color-family modules · world model loop)
  #233 OpenAI Research (minimal high-contrast · single teal accent · reasoning loop)
  #234 Meta / PyTorch Engineering (strict SW/HW boundary layers · distributed stack)
100% Feishu native-editable SVG: zero forbidden tags, zero opacity, <polygon> arrowheads.
"""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from design_tokens import LAB_TOKENS as LAB

OUT_DIR = ROOT / "sources"
FONT = "PingFang SC, -apple-system, BlinkMacSystemFont, Helvetica Neue, sans-serif"
MONO = "Menlo, Consolas, monospace"


def esc(s) -> str:
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def arrow_h(x1, x2, y, col="#475569", sw=1.7, sz=6, dashed=False):
    d = ' stroke-dasharray="5,3"' if dashed else ""
    if x2 > x1:
        return f'<line x1="{x1}" y1="{y}" x2="{x2-sz+1}" y2="{y}" stroke="{col}" stroke-width="{sw}"{d}/><polygon points="{x2},{y} {x2-sz},{y-sz*0.6} {x2-sz},{y+sz*0.6}" fill="{col}"/>'
    return f'<line x1="{x1}" y1="{y}" x2="{x2+sz-1}" y2="{y}" stroke="{col}" stroke-width="{sw}"{d}/><polygon points="{x2},{y} {x2+sz},{y-sz*0.6} {x2+sz},{y+sz*0.6}" fill="{col}"/>'


def arrow_v(x, y1, y2, col="#475569", sw=1.7, sz=6, dashed=False):
    d = ' stroke-dasharray="5,3"' if dashed else ""
    if y2 > y1:
        return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-sz+1}" stroke="{col}" stroke-width="{sw}"{d}/><polygon points="{x},{y2} {x-sz*0.6},{y2-sz} {x+sz*0.6},{y2-sz}" fill="{col}"/>'
    return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2+sz-1}" stroke="{col}" stroke-width="{sw}"{d}/><polygon points="{x},{y2} {x-sz*0.6},{y2+sz} {x+sz*0.6},{y2+sz}" fill="{col}"/>'


# 230 · Anthropic Warm-Sand Style: 5 Effective Agent Patterns
def gen_230() -> str:
    W, H = 1520, 796
    c = LAB["anthropic"]
    L = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="18" fill="{c["bg"]}"/>',
        f'<rect x="24" y="24" width="{W-48}" height="{H-48}" rx="16" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1.4"/>',
        f'<text x="56" y="70" font-family="{FONT}" font-size="25" font-weight="700" fill="{c["ink"]}">Anthropic 范式：五大高确定性 Agent 编排模式</text>',
        f'<text x="56" y="98" font-family="{FONT}" font-size="13" fill="{c["muted"]}">暖沙白底 · 极简圆角块 · 与真实代码控制流 1:1 映射（Building Effective Agents）</text>',
        f'<rect x="{W-276}" y="44" width="220" height="34" rx="17" fill="{c["tint"]}" stroke="{c["accent"]}" stroke-width="1.2"/>',
        f'<text x="{W-166}" y="66" font-family="{MONO}" font-size="11" font-weight="700" fill="{c["accent"]}" text-anchor="middle">ANTHROPIC STYLE · #230</text>',
        f'<line x1="56" y1="118" x2="{W-56}" y2="118" stroke="{c["border"]}" stroke-width="1.2"/>',
    ]
    rows = [
        (146, "1. Prompt Chaining", "串行分解 + 中间门禁校验",
         [("Input", False), ("LLM Call 1", True), ("Gate Check", False), ("LLM Call 2", True), ("Output", False)]),
        (272, "2. Routing", "分类器分流至专精分支",
         [("Input", False), ("LLM Router", True), ("Branch A / B / C", False), ("Specialized LLM", True), ("Output", False)]),
        (398, "3. Parallelization", "独立子任务并发扇出汇总",
         [("Input", False), ("Fan-Out ×3", False), ("LLM Workers", True), ("Aggregator", False), ("Output", False)]),
        (524, "4. Orchestrator-Workers", "动态拆解任务并按需派工",
         [("Input", False), ("Orchestrator", True), ("Dynamic Workers", True), ("Synthesizer", True), ("Output", False)]),
        (650, "5. Evaluator-Optimizer", "生成 ↔ 评估闭环迭代精修",
         [("Input", False), ("Generator LLM", True), ("Evaluator LLM", True), ("Pass / Refine", False), ("Output", False)]),
    ]
    for ry, title, sub, steps in rows:
        L.append(f'<rect x="56" y="{ry}" width="1408" height="102" rx="14" fill="{c["card"]}" stroke="{c["border"]}" stroke-width="1.3"/>')
        L.append(f'<text x="82" y="{ry+42}" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{c["ink"]}">{esc(title)}</text>')
        L.append(f'<text x="82" y="{ry+68}" font-family="{FONT}" font-size="11.5" fill="{c["muted"]}">{esc(sub)}</text>')
        bx0, bw, bgap = 390, 178, 36
        for i, (lbl, is_llm) in enumerate(steps):
            bx = bx0 + i * (bw + bgap)
            fill = c["tint"] if is_llm else c["bg"]
            bdr = c["accent"] if is_llm else c["border"]
            sw = "1.8" if is_llm else "1.2"
            L.append(f'<rect x="{bx}" y="{ry+24}" width="{bw}" height="54" rx="12" fill="{fill}" stroke="{bdr}" stroke-width="{sw}"/>')
            L.append(f'<text x="{bx+bw/2}" y="{ry+56}" font-family="{MONO if not is_llm else FONT}" font-size="11.8" font-weight="{"700" if is_llm else "600"}" fill="{c["accent"] if is_llm else c["ink"]}" text-anchor="middle">{esc(lbl)}</text>')
            if i < len(steps) - 1:
                L.append(arrow_h(bx + bw, bx + bw + bgap, ry + 51, c["accent"] if is_llm else c["muted"], 1.6, 5.5))
        if "Evaluator" in title:
            # Feedback arc under step 3 -> step 2
            x_ev = bx0 + 2 * (bw + bgap) + bw / 2
            x_gn = bx0 + 1 * (bw + bgap) + bw / 2
            L.append(f'<line x1="{x_ev}" y1="{ry+78}" x2="{x_ev}" y2="{ry+92}" stroke="{c["accent"]}" stroke-width="1.4" stroke-dasharray="4,3"/>')
            L.append(f'<line x1="{x_ev}" y1="{ry+92}" x2="{x_gn}" y2="{ry+92}" stroke="{c["accent"]}" stroke-width="1.4" stroke-dasharray="4,3"/>')
            L.append(arrow_v(x_gn, ry + 92, ry + 78, c["accent"], 1.4, 4.5, dashed=True))
    L.append("</svg>")
    return "\n".join(L)


# 231 · Apple HIG / Keynote Bento Architecture
def gen_231() -> str:
    W, H = 1520, 796
    c = LAB["apple"]
    L = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" fill="{c["bg"]}"/>',
        f'<text x="52" y="64" font-family="{FONT}" font-size="28" font-weight="800" fill="{c["ink"]}">Apple Bento · 端云协同 AI 架构</text>',
        f'<text x="52" y="92" font-family="{FONT}" font-size="13.5" fill="{c["muted"]}">严苛 12 列网格 · 硬件级 20px 圆角 · 极高对比度模块化分块</text>',
        f'<rect x="{W-256}" y="42" width="204" height="32" rx="16" fill="{c["tint"]}"/>',
        f'<text x="{W-154}" y="62" font-family="{MONO}" font-size="11" font-weight="700" fill="{c["accent"]}" text-anchor="middle">APPLE BENTO · #231</text>',
    ]
    def bento(x, y, w, h, tag, title, l1, l2="", accent=c["accent"], dark=False):
        bg = "#1D1D1F" if dark else "#FFFFFF"
        fg = "#F5F5F7" if dark else c["ink"]
        mu = "#A1A1A6" if dark else c["muted"]
        out = [
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="{bg}" stroke="{"#3A3A3C" if dark else c["border"]}" stroke-width="1.2"/>',
            f'<text x="{x+28}" y="{y+36}" font-family="{MONO}" font-size="11" font-weight="700" fill="{accent}">{esc(tag)}</text>',
            f'<text x="{x+28}" y="{y+68}" font-family="{FONT}" font-size="20" font-weight="800" fill="{fg}">{esc(title)}</text>',
            f'<text x="{x+28}" y="{y+100}" font-family="{FONT}" font-size="13" fill="{mu}">{esc(l1)}</text>',
        ]
        if l2:
            out.append(f'<text x="{x+28}" y="{y+124}" font-family="{FONT}" font-size="12.5" fill="{mu}">{esc(l2)}</text>')
        return "\n".join(out)

    # Row 1: 8-col hero + 4-col metric
    L.append(bento(52, 124, 932, 206, "ON-DEVICE · NPU 35 TOPS", "端侧核心推理引擎",
                   "3B 量化模型驻留统一内存 · 首字延迟 < 180ms · 离线可用",
                   "Adapter 动态热加载：写作 / 摘要 / 通知优先级 / 视觉理解", c["accent"], dark=True))
    L.append(f'<rect x="740" y="176" width="212" height="114" rx="16" fill="#2C2C2E" stroke="#48484A"/>')
    L.append(f'<text x="846" y="226" font-family="{FONT}" font-size="34" font-weight="800" fill="#64D2FF" text-anchor="middle">92%</text>')
    L.append(f'<text x="846" y="256" font-family="{FONT}" font-size="12" fill="#E5E5EA" text-anchor="middle">请求端侧本地消化</text>')
    L.append(bento(1006, 124, 462, 206, "ORCHESTRATION", "智能意图路由器",
                   "按隐私等级、任务复杂度与算力预算", "决定「端侧直出 / 私密云算 / 外部协同」", "#5E5CE6"))

    # Row 2: 3 equal Bento cards
    L.append(bento(52,  352, 456, 200, "APP INTENTS", "语义索引与上下文图谱",
                   "跨应用邮件、日历、照片与文档统一向量索引", "零原始数据离开设备", "#30D158"))
    L.append(bento(530, 352, 456, 200, "PRIVATE CLOUD", "无状态私密云计算",
                   "仅接收最小必要加密碎片 · 执行即销毁", "硬件级证明 + 第三方独立审计日志", c["accent"]))
    L.append(bento(1008,352, 460, 200, "SAFETY GUARD", "多层隐私与安全护栏",
                   "输入注入过滤 · 敏感字段掩码 · 权限二次确认", "默认最小授权（Zero Trust）", "#FF9F0A"))

    # Row 3: Full-width foundation bar
    L.append(bento(52, 574, 1416, 172, "UNIFIED SILICON &amp; MEMORY FOUNDATION", "统一内存架构 · 零拷贝端云管线",
                   "CPU  ·  GPU  ·  Neural Engine 共享同一高带宽内存池（消除 PCIe 拷贝开销）",
                   "系统级能效优化：后台推理功耗降低 64%  |  热预算动态调频  |  端到端硬件加密 Enclave", c["accent"]))
    L.append("</svg>")
    return "\n".join(L)


# 232 · Google DeepMind Scientific Color-Family World Model Loop
def gen_232() -> str:
    W, H = 1520, 796
    c = LAB["deepmind"]
    L = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="16" fill="{c["bg"]}"/>',
        f'<rect x="20" y="20" width="{W-40}" height="{H-40}" rx="14" fill="{c["card"]}" stroke="{c["border"]}" stroke-width="1.4"/>',
        f'<text x="56" y="68" font-family="{FONT}" font-size="24" font-weight="800" fill="{c["ink"]}">Google DeepMind 范式：多模态世界模型与环境闭环</text>',
        f'<text x="56" y="96" font-family="{FONT}" font-size="13" fill="{c["muted"]}">严谨科学色族分组：Encoder 蓝 · Latent Dynamics 紫 · Environment 青绿</text>',
        f'<rect x="{W-276}" y="42" width="220" height="34" rx="17" fill="#EFF6FF" stroke="{c["enc"]}" stroke-width="1.2"/>',
        f'<text x="{W-166}" y="64" font-family="{MONO}" font-size="11" font-weight="700" fill="{c["enc"]}" text-anchor="middle">DEEPMIND STYLE · #232</text>',
    ]
    groups = [
        (56,  140, 340, 420, "PERCEPTION ENCODERS", c["enc"], "#EFF6FF",
         [("Visual Encoder", "ViT-L · RGB Frames"), ("Audio / Proprio", "48kHz + Joint State"), ("Text / Goal Token", "Instruction Embed")]),
        (446, 140, 420, 420, "LATENT WORLD DYNAMICS", c["dyn"], "#F3F0FF",
         [("Spatiotemporal Tokenizer", "Discrete Latent z_t"), ("Dynamics Transformer", "Predict z_{t+1} | z_t, a_t"), ("Reward &amp; Value Head", "Expected Return V(z)")]),
        (916, 140, 260, 420, "ACTION POLICY", "#2563EB", "#EEF2FF",
         [("MPC / Planner", "Imagined Rollouts"), ("Diffusion Policy", "Continuous Actions"), ("Safety Filter", "Bound Check")]),
        (1226,140, 238, 420, "3D ENVIRONMENT", c["env"], "#ECFDF5",
         [("Physics Engine", "Rigid / Fluid Sim"), ("Real Robot", "Actuator Exec"), ("Sensor Stream", "Obs o_{t+1}")]),
    ]
    for gx, gy, gw, gh, title, col, bg, mods in groups:
        L.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="14" fill="{bg}" stroke="{col}" stroke-width="1.8"/>')
        L.append(f'<text x="{gx+gw/2}" y="{gy+32}" font-family="{MONO}" font-size="11" font-weight="700" fill="{col}" text-anchor="middle">{esc(title)}</text>')
        for j, (mt, ms) in enumerate(mods):
            my = gy + 64 + j * 112
            L.append(f'<rect x="{gx+22}" y="{my}" width="{gw-44}" height="82" rx="10" fill="#FFFFFF" stroke="{col}" stroke-width="1.3"/>')
            L.append(f'<text x="{gx+gw/2}" y="{my+36}" font-family="{FONT}" font-size="13" font-weight="700" fill="{c["ink"]}" text-anchor="middle">{esc(mt)}</text>')
            L.append(f'<text x="{gx+gw/2}" y="{my+60}" font-family="{MONO}" font-size="10.2" fill="{c["muted"]}" text-anchor="middle">{esc(ms)}</text>')
    L.append(arrow_h(396, 446, 350, c["enc"], 2.4))
    L.append(arrow_h(866, 916, 350, c["dyn"], 2.4))
    L.append(arrow_h(1176,1226,350, c["env"], 2.4))
    # Feedback loop
    L.append(f'<line x1="1345" y1="560" x2="1345" y2="646" stroke="{c["env"]}" stroke-width="2.2" stroke-dasharray="6,4"/>')
    L.append(f'<line x1="1345" y1="646" x2="226" y2="646" stroke="{c["env"]}" stroke-width="2.2" stroke-dasharray="6,4"/>')
    L.append(arrow_v(226, 646, 560, c["env"], 2.2, 6.5, dashed=True))
    L.append(f'<rect x="500" y="624" width="520" height="44" rx="22" fill="#ECFDF5" stroke="{c["env"]}" stroke-width="1.6"/>')
    L.append(f'<text x="760" y="651" font-family="{MONO}" font-size="12" font-weight="700" fill="{c["env"]}" text-anchor="middle">Closed-Loop Observation Stream: o_{{t+1}}, r_t → Encoders</text>')
    L.append(f'<text x="760" y="726" font-family="{FONT}" font-size="12" fill="{c["muted"]}" text-anchor="middle">色族语义：同一认知功能域使用一致色系，零杂乱彩虹填充 · 可同时用于论文与技术发布</text>')
    L.append("</svg>")
    return "\n".join(L)


# 233 · OpenAI Minimal High-Contrast Single-Accent Reasoning Loop
def gen_233() -> str:
    W, H = 1520, 796
    c = LAB["openai"]
    L = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" fill="{c["bg"]}"/>',
        f'<rect x="20" y="20" width="{W-40}" height="{H-40}" rx="14" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1.4"/>',
        f'<text x="56" y="68" font-family="{FONT}" font-size="25" font-weight="800" fill="{c["ink"]}">OpenAI Research 范式：Test-Time Compute 与 RL 推理环</text>',
        f'<text x="56" y="96" font-family="{FONT}" font-size="13" fill="{c["muted"]}">极简纯白高对比 + 单一品牌青绿强调色（#10A37F）聚焦核心思考与验证闭环</text>',
        f'<rect x="{W-256}" y="42" width="200" height="32" rx="16" fill="{c["tint"]}" stroke="{c["accent"]}" stroke-width="1.2"/>',
        f'<text x="{W-156}" y="62" font-family="{MONO}" font-size="11" font-weight="700" fill="{c["accent"]}" text-anchor="middle">OPENAI STYLE · #233</text>',
        f'<line x1="56" y1="120" x2="{W-56}" y2="120" stroke="{c["border"]}" stroke-width="1.2"/>',
    ]
    nodes = [
        (60,  "Prompt / Task", "Hard Math / Code", False),
        (332, "Policy Model", "Generate CoT Trace", False),
        (604, "Reasoning Loop", "Self-Check &amp; Branch", True),
        (876, "Process Verifier", "Step Reward R(s,a)", True),
        (1148,"Verified Answer", "Highest-Vote Output", False),
    ]
    for i, (nx, t, s, hi) in enumerate(nodes):
        bg = c["tint"] if hi else c["card"]
        bd = c["accent"] if hi else "#D1D5DB"
        sw = "2.4" if hi else "1.3"
        L.append(f'<rect x="{nx}" y="250" width="218" height="128" rx="14" fill="{bg}" stroke="{bd}" stroke-width="{sw}"/>')
        L.append(f'<text x="{nx+109}" y="302" font-family="{FONT}" font-size="14.5" font-weight="800" fill="{c["accent"] if hi else c["ink"]}" text-anchor="middle">{esc(t)}</text>')
        L.append(f'<text x="{nx+109}" y="332" font-family="{MONO}" font-size="10.8" fill="{c["muted"]}" text-anchor="middle">{esc(s)}</text>')
        if i < len(nodes) - 1:
            L.append(arrow_h(nx + 218, nx + 272, 314, c["accent"] if hi else "#6B7280", 2.0))
    # Core feedback loop (Verifier -> Policy)
    L.append(f'<line x1="985" y1="378" x2="985" y2="478" stroke="{c["accent"]}" stroke-width="2.2" stroke-dasharray="6,4"/>')
    L.append(f'<line x1="985" y1="478" x2="441" y2="478" stroke="{c["accent"]}" stroke-width="2.2" stroke-dasharray="6,4"/>')
    L.append(arrow_v(441, 478, 378, c["accent"], 2.2, 6.5, dashed=True))
    L.append(f'<rect x="572" y="458" width="282" height="40" rx="20" fill="{c["accent"]}"/>')
    L.append(f'<text x="713" y="483" font-family="{FONT}" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">RL Policy Update · 奖励信号回传</text>')
    # Bottom scaling law callout strip
    L.append(f'<rect x="60" y="558" width="1400" height="170" rx="14" fill="{c["card"]}" stroke="{c["border"]}"/>')
    cols = [
        ("Train-Time Scaling", "更多 RL 计算步数 → 学会长链纠错与回溯"),
        ("Test-Time Scaling", "更多思考 Token 预算 → 准确率随 log(compute) 稳步攀升"),
        ("Single-Accent Discipline", "全图 92% 黑白灰 + 8% 唯一强调色，目光 0.5 秒锁定核心闭环"),
    ]
    for i, (ct, cs) in enumerate(cols):
        cx = 92 + i * 456
        L.append(f'<rect x="{cx}" y="586" width="4" height="114" rx="2" fill="{c["accent"] if i==2 else "#111827"}"/>')
        L.append(f'<text x="{cx+20}" y="626" font-family="{FONT}" font-size="15.5" font-weight="800" fill="{c["ink"]}">{esc(ct)}</text>')
        L.append(f'<text x="{cx+20}" y="660" font-family="{FONT}" font-size="12.5" fill="{c["muted"]}">{esc(cs)}</text>')
    L.append("</svg>")
    return "\n".join(L)


# 234 · Meta / PyTorch Engineering Stack (Clear SW/HW Boundary)
def gen_234() -> str:
    W, H = 1520, 796
    c = LAB["meta"]
    L = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" fill="{c["bg"]}"/>',
        f'<rect x="20" y="20" width="{W-40}" height="{H-40}" rx="14" fill="{c["card"]}" stroke="{c["border"]}" stroke-width="1.4"/>',
        f'<text x="56" y="68" font-family="{FONT}" font-size="24" font-weight="800" fill="{c["ink"]}">Meta / PyTorch 工程范式：分布式训练软硬件边界栈</text>',
        f'<text x="56" y="96" font-family="{FONT}" font-size="13" fill="{c["muted"]}">高密度工程分层 · 蓝（软件编译/编排）与橙（PyTorch/内核/通信）清晰划界</text>',
        f'<rect x="{W-286}" y="42" width="230" height="34" rx="17" fill="{c["tint"]}" stroke="{c["blue"]}" stroke-width="1.2"/>',
        f'<text x="{W-171}" y="64" font-family="{MONO}" font-size="11" font-weight="700" fill="{c["blue"]}" text-anchor="middle">META / PYTORCH · #234</text>',
    ]
    layers = [
        ("L1 · Model &amp; Authoring", c["blue"],   ["TorchTitan Recipes", "nn.Module / DTensor", "FlexAttention API", "Async Checkpoint"]),
        ("L2 · Compiler Graph",       c["orange"], ["TorchDynamo Capture", "AOTAutograd", "TorchInductor IR", "Triton Kernel Gen"]),
        ("L3 · Distributed Parallel", c["blue"],   ["FSDP2 (Sharded)", "Tensor Parallel (TP)", "Context Parallel (CP)", "Pipeline (1F1B)"]),
        ("L4 · Collectives &amp; Fabric", "#0F766E", ["NCCL / UCC Runtime", "NVLink 4.0 (900GB/s)", "RoCEv2 / InfiniBand", "RDMA Zero-Copy"]),
        ("L5 · Physical Silicon",     "#334155", ["H100 / B200 GPU", "Custom MTIA ASIC", "HBM3e High-BW", "Power &amp; Thermal Cap"]),
    ]
    for i, (lt, col, items) in enumerate(layers):
        ly = 132 + i * 118
        L.append(f'<rect x="56" y="{ly}" width="248" height="92" rx="10" fill="{col}"/>')
        L.append(f'<text x="180" y="{ly+52}" font-family="{FONT}" font-size="13.5" font-weight="800" fill="#FFFFFF" text-anchor="middle">{esc(lt)}</text>')
        for j, it in enumerate(items):
            bx = 326 + j * 288
            L.append(f'<rect x="{bx}" y="{ly}" width="272" height="92" rx="10" fill="#F8FAFC" stroke="{col}" stroke-width="1.4"/>')
            L.append(f'<rect x="{bx}" y="{ly}" width="5" height="92" rx="2.5" fill="{col}"/>')
            L.append(f'<text x="{bx+140}" y="{ly+52}" font-family="{MONO}" font-size="12" font-weight="700" fill="{c["ink"]}" text-anchor="middle">{esc(it)}</text>')
        if i == 2:
            sy = ly + 104
            L.append(f'<line x1="56" y1="{sy}" x2="1462" y2="{sy}" stroke="{c["orange"]}" stroke-width="2" stroke-dasharray="8,5"/>')
            L.append(f'<rect x="580" y="{sy-13}" width="360" height="26" rx="13" fill="{c["orange"]}"/>')
            L.append(f'<text x="760" y="{sy+4}" font-family="{MONO}" font-size="10.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">━━━ SW / HW BOUNDARY INTERFACE ━━━</text>')
    L.append(f'<text x="760" y="746" font-family="{FONT}" font-size="12" fill="{c["muted"]}" text-anchor="middle">工程价值：上层算法研究员只碰 L1/L3，底层系统团队独立迭代 L2/L4/L5，软硬件解耦并行演进</text>')
    L.append("</svg>")
    return "\n".join(L)


JOBS_CH23 = [
    (230, "230-lab-anthropic-agent-patterns.svg",  gen_230, "Anthropic 暖沙风 · 五大 Agent 编排模式（Prompt Chaining → Evaluator）"),
    (231, "231-lab-apple-bento-architecture.svg",  gen_231, "Apple Bento 范式 · 端云协同 AI 架构（12 列严苛网格）"),
    (232, "232-lab-deepmind-world-model.svg",      gen_232, "Google DeepMind 范式 · 多模态世界模型与环境闭环"),
    (233, "233-lab-openai-reasoning-pipeline.svg", gen_233, "OpenAI 极简高对比范式 · Test-Time Compute 与 RL 推理环"),
    (234, "234-lab-meta-pytorch-stack.svg",        gen_234, "Meta / PyTorch 工程范式 · 分布式训练软硬件边界栈"),
]


def main():
    for bid, fname, fn, _ in JOBS_CH23:
        svg = fn()
        p = OUT_DIR / fname
        p.write_text(svg, encoding="utf-8")
        ET.parse(p)
        print(f"OK #{bid} {fname} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
