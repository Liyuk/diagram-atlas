# -*- coding: utf-8 -*-
"""Generate Chapter 14: Feishu Reference Doc & Wiki MECE Style Showcase (103-110).

Anonymized synthesis of 8 distinct visual archetypes discovered from Feishu
reference documents (no internal PII, no real colleague names, no filler words).
Pure Feishu native-editable SVG (zero filter/clipPath/mask/pattern/foreignObject/
script/opacity, no marker-end on lines with stroke-width > 4).
"""
import math
import sys
import xml.sax.saxutils as sx
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from design_tokens import FORBIDDEN_SVG_TAGS  # noqa: E402

OUT_DIR = ROOT / "sources"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Reference soft pastel 5-color semantic palette
PAL = {
    "blue":   {"bg": "#EFF6FF", "br": "#93C5FD", "fg": "#2563EB", "dark": "#1D4ED8"},
    "green":  {"bg": "#ECFDF5", "br": "#86EFAC", "fg": "#16A34A", "dark": "#15803D"},
    "amber":  {"bg": "#FFF7ED", "br": "#FDBA74", "fg": "#EA580C", "dark": "#C2410C"},
    "purple": {"bg": "#F5F3FF", "br": "#C4B5FD", "fg": "#7C3AED", "dark": "#6D28D9"},
    "gray":   {"bg": "#F8FAFC", "br": "#CBD5E1", "fg": "#475569", "dark": "#334155"},
    "coral":  {"bg": "#FEF2F2", "br": "#FCA5A5", "fg": "#DC2626", "dark": "#B91C1C"},
    "ink": "#111827",
    "sub": "#4B5563",
    "muted": "#6B7280",
    "border": "#E5E7EB",
    "slate": "#0F172A",
}


def esc(s: str) -> str:
    return sx.escape(s)


class RefSVG:
    def __init__(self, w: int, h: int, title: str, subtitle: str, footer: str):
        self.w = w
        self.h = h
        self.p = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">',
            "<defs>",
            self._mk("arr-gray", "#475569"),
            self._mk("arr-blue", "#2563EB"),
            self._mk("arr-green", "#16A34A"),
            self._mk("arr-amber", "#EA580C"),
            self._mk("arr-purple", "#7C3AED"),
            self._mk("arr-coral", "#DC2626"),
            "</defs>",
            # Pure white outer canvas framed by subtle rounded container
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="#FFFFFF"/>',
            f'<rect x="16" y="16" width="{w - 32}" height="{h - 32}" rx="16" fill="#FFFFFF" stroke="{PAL["border"]}" stroke-width="1.5"/>',
            # Clean editorial header
            f'<text x="48" y="60" font-size="22" font-weight="700" fill="{PAL["ink"]}">{esc(title)}</text>',
            f'<text x="48" y="86" font-size="13" fill="{PAL["muted"]}">{esc(subtitle)}</text>',
            f'<line x1="48" y1="100" x2="{w - 48}" y2="100" stroke="{PAL["border"]}" stroke-width="1.2"/>',
            # Footer caption reserved
            f'<line x1="48" y1="{h - 54}" x2="{w - 48}" y2="{h - 54}" stroke="{PAL["border"]}" stroke-width="1"/>',
            f'<text x="48" y="{h - 32}" font-size="11" fill="{PAL["muted"]}">{esc(footer)}</text>',
        ]

    @staticmethod
    def _mk(mid: str, color: str) -> str:
        return (
            f'<marker id="{mid}" markerWidth="9" markerHeight="9" refX="7.5" refY="4" orient="auto">'
            f'<path d="M0 0 L8 4 L0 8 z" fill="{color}"/></marker>'
        )

    def r(self, x, y, w, h, fill="#FFFFFF", stroke="#E5E7EB", sw=1.3, rx=8, dash=""):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.p.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'
        )

    def c(self, cx, cy, rad, fill="#FFFFFF", stroke="#E5E7EB", sw=1.5, dash=""):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.p.append(
            f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'
        )

    def t(self, x, y, s, fs=12, c="#111827", a="middle", b=False, lh=1.3):
        fw = ' font-weight="700"' if b else ""
        ls = s.split("\n")
        st = fs * lh
        top = y - (len(ls) - 1) * st / 2
        for i, ln in enumerate(ls):
            self.p.append(
                f'<text x="{x}" y="{top + i * st:.1f}" text-anchor="{a}" '
                f'font-size="{fs}"{fw} fill="{c}">{esc(ln)}</text>'
            )

    def l(self, x1, y1, x2, y2, stroke="#475569", sw=1.6, arrow=False, mk="arr-gray", dash=""):
        assert not (arrow and sw > 4), f"marker-end forbidden on sw={sw}"
        m = f' marker-end="url(#{mk})"' if arrow else ""
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.p.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
            f'stroke-width="{sw}"{da}{m}/>'
        )

    def pl(self, pts, stroke="#475569", sw=1.8, arrow=False, mk="arr-gray", dash=""):
        assert not (arrow and sw > 4), f"marker-end forbidden on sw={sw}"
        m = f' marker-end="url(#{mk})"' if arrow else ""
        da = f' stroke-dasharray="{dash}"' if dash else ""
        pstr = " ".join(f"{x},{y}" for x, y in pts)
        self.p.append(
            f'<polyline points="{pstr}" fill="none" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linejoin="round"{da}{m}/>'
        )

    def pill(self, x, y, w, h, text, bg, fg, br=None, fs=10.8, b=True):
        self.r(x, y, w, h, fill=bg, stroke=br or bg, sw=1.1, rx=h / 2)
        self.t(x + w / 2, y + h / 2 + 3.8, text, fs=fs, c=fg, b=b)

    def save(self, name: str):
        self.p.append("</svg>")
        svg = "\n".join(self.p)
        for tag in FORBIDDEN_SVG_TAGS:
            assert f"<{tag}" not in svg, f"Forbidden tag <{tag}> in {name}"
        assert "opacity=" not in svg, f"Forbidden opacity attribute in {name}"
        out = OUT_DIR / name
        out.write_text(svg, encoding="utf-8")
        print(f"SAVED {name} ({len(svg)} bytes)")


# ---------------------------------------------------------------------------
# #103 Layered Knowledge Catalog Map
# ---------------------------------------------------------------------------
def gen_103():
    g = RefSVG(
        1400, 780,
        "分层知识目录地图（Layered Knowledge Catalog Map）",
        "以横向柔彩泳道组织技术专题：左侧锚定层级定位与篇目统计，右侧以均匀胶囊网格索引全部模块",
        "风格提炼：参考技术手册总览地图样式（已脱敏，通用 LLM 工程知识结构）",
    )

    lanes = [
        ("L1 · 模型基础层", "6 篇", "Transformer · 注意力 · 算子直觉", PAL["blue"], [
            ("01", "Token 与词表"), ("02", "Self-Attention 机制"), ("03", "RoPE 位置编码"),
            ("04", "KV Cache 原理"), ("05", "MoE 稀疏路由"), ("06", "量化数值格式"),
        ]),
        ("L2 · 系统与引擎层", "6 篇", "推理运行时 · 显存调度 · 并行通信", PAL["green"], [
            ("07", "PagedAttention"), ("08", "Continuous Batching"), ("09", "RadixAttention 复用"),
            ("10", "TP / PP / EP 并行"), ("11", "PD 分离调度"), ("12", "Speculative Decoding"),
        ]),
        ("L3 · 工程与评测层", "6 篇", "训练流水线 · 可观测 · 基准压测", PAL["amber"], [
            ("13", "SFT 与 Packing"), ("14", "RLHF / GRPO 对齐"), ("15", "吞吐与 TTFT 压测"),
            ("16", "GPU Profiling 剖析"), ("17", "自动化评测集"), ("18", "红队与安全护栏"),
        ]),
        ("L4 · 业务与场景层", "6 篇", "RAG · Agent · 生产落地范式", PAL["purple"], [
            ("19", "Hybrid RAG 检索"), ("20", "Tool Use 沙箱"), ("21", "多智能体编排"),
            ("22", "语义缓存与路由"), ("23", "多租户成本核算"), ("24", "上线灰度与回滚"),
        ]),
        ("交叉索引 · 横向主题", "4 篇", "跨层贯穿的工程权衡与速查清单", PAL["gray"], [
            ("X1", "Roofline 速查卡"), ("X2", "显存估算公式表"), ("X3", "常见故障诊断树"),
            ("X4", "术语与缩略词表"),
        ]),
    ]

    ly = 122
    for i, (lt, cnt, sub, tok, items) in enumerate(lanes):
        lh = 114 if i < 4 else 88
        g.r(48, ly, 1304, lh, fill=tok["bg"], stroke=tok["br"], sw=1.4, rx=14)
        # Left title column
        g.t(74, ly + (36 if i < 4 else 30), lt, 15, tok["dark"], "start", True)
        g.pill(74, ly + (48 if i < 4 else 44), 60, 22, cnt, "#FFFFFF", tok["fg"], tok["br"], fs=10.5)
        g.t(74, ly + (90 if i < 4 else 74), sub, 11, PAL["sub"], "start", False)
        g.l(332, ly + 18, 332, ly + lh - 18, tok["br"], 1.2)

        # Uniform grid of white pill cards
        if i < 4:
            cols = 3
            pw, ph = 308, 34
            gx, gy = 24, 14
            sx = 360
            sy = ly + 16
            for idx, (num, label) in enumerate(items):
                r_i, c_i = divmod(idx, cols)
                px = sx + c_i * (pw + gx)
                py = sy + r_i * (ph + gy)
                g.r(px, py, pw, ph, fill="#FFFFFF", stroke=tok["br"], sw=1.2, rx=17)
                g.pill(px + 6, py + 5, 36, 24, num, tok["bg"], tok["dark"], tok["bg"], fs=10.2)
                g.t(px + 54, py + 21, label, 12, PAL["ink"], "start", True)
        else:
            pw, ph = 228, 36
            gx = 20
            sx = 360
            sy = ly + 26
            for idx, (num, label) in enumerate(items):
                px = sx + idx * (pw + gx)
                g.r(px, sy, pw, ph, fill="#FFFFFF", stroke=tok["br"], sw=1.2, rx=18)
                g.pill(px + 6, sy + 6, 36, 24, num, tok["bg"], tok["dark"], tok["bg"], fs=10.2)
                g.t(px + 54, sy + 22, label, 12, PAL["ink"], "start", True)

        ly += lh + 14

    g.save("103-ref-layered-knowledge-map.svg")


# ---------------------------------------------------------------------------
# #104 Portfolio Coverage & Progress Matrix
# ---------------------------------------------------------------------------
def gen_104():
    g = RefSVG(
        1400, 780,
        "能力域覆盖与推进进度矩阵（Portfolio Coverage Matrix）",
        "在同一行内联呈现：主题域 | 内容体量进度条 | 实操与生产成熟度方块 KPI | 优先级状态胶囊与动作",
        "风格提炼：参考系列进度矩阵样式（主线轨道蓝底高亮，方块颜色区分成熟度等级，已脱敏）",
    )

    # Column Headers
    hx = 48
    g.r(hx, 118, 1304, 38, fill="#F8FAFC", stroke=PAL["border"], sw=1.1, rx=8)
    g.t(74, 141, "主题域 / 编号", 12, PAL["sub"], "start", True)
    g.t(390, 141, "文档与专题覆盖进度（篇数）", 12, PAL["sub"], "start", True)
    g.t(762, 141, "Hands-on", 12, PAL["sub"], "middle", True)
    g.t(852, 141, "Prod 实战", 12, PAL["sub"], "middle", True)
    g.t(972, 141, "轨道定位", 12, PAL["sub"], "middle", True)
    g.t(1062, 141, "下一步关键动作", 12, PAL["sub"], "start", True)

    rows = [
        ("推理引擎内核", "T-01..06", 12, 14, 5, 4, "主线 · 加深", PAL["blue"], True, "补齐 FP8 与 PD 分离压测"),
        ("KV 缓存与调度", "T-07..10", 10, 14, 4, 3, "主线 · 加深", PAL["blue"], True, "沉淀跨实例共享缓存案例"),
        ("算子与 Profiling", "T-11..14", 8, 14, 3, 2, "主线 · 加深", PAL["blue"], True, "补充 Triton 与 Nsight 模板"),
        ("训练与对齐链路", "T-15..18", 9, 14, 2, 1, "支撑 · 按需", PAL["green"], False, "收敛 GRPO 可验证奖励清单"),
        ("RAG 检索架构", "T-19..21", 7, 14, 3, 2, "支撑 · 按需", PAL["green"], False, "维护混合检索评测基线"),
        ("Agent 运行时", "T-22..25", 6, 14, 2, 1, "支撑 · 按需", PAL["amber"], False, "完善工具调用 ACL 沙箱"),
        ("评测与安全护栏", "T-26..28", 5, 14, 1, 1, "支撑 · 按需", PAL["amber"], False, "引入自动化红队回归套件"),
        ("边缘端轻量化", "T-29..30", 3, 14, 1, 0, "收住 · 观察", PAL["gray"], False, "暂不扩展，按需求触发"),
    ]

    def badge_tok(n):
        if n >= 3:
            return PAL["green"]
        if n >= 1:
            return PAL["amber"]
        return PAL["gray"]

    ry = 170
    rh = 58
    for name, code, done, total, ho, prod, status, stok, highlight, action in rows:
        row_bg = "#EFF6FF" if highlight else "#FFFFFF"
        row_br = "#BFDBFE" if highlight else PAL["border"]
        g.r(48, ry, 1304, rh, fill=row_bg, stroke=row_br, sw=1.2, rx=9)

        # Domain name + code
        g.t(74, ry + 24, name, 13.2, PAL["ink"], "start", True)
        g.t(74, ry + 43, code, 10.6, PAL["muted"], "start", False)

        # Progress bar
        bx, by, bw, bh = 390, ry + 21, 290, 16
        g.r(bx, by, bw, bh, fill="#E5E7EB", stroke="#E5E7EB", sw=0, rx=8)
        fill_w = max(int(bw * done / total), 16)
        g.r(bx, by, fill_w, bh, fill=stok["fg"], stroke=stok["fg"], sw=0, rx=8)
        g.t(bx + bw + 14, ry + 34, f"{done}/{total}", 11.5, PAL["ink"], "start", True)

        # KPI square badges
        ht = badge_tok(ho)
        pt = badge_tok(prod)
        g.r(742, ry + 14, 40, 30, fill=ht["bg"], stroke=ht["br"], sw=1.3, rx=6)
        g.t(762, ry + 34, str(ho), 13, ht["dark"], "middle", True)

        g.r(832, ry + 14, 40, 30, fill=pt["bg"], stroke=pt["br"], sw=1.3, rx=6)
        g.t(852, ry + 34, str(prod), 13, pt["dark"], "middle", True)

        # Status pill
        g.pill(918, ry + 16, 108, 26, status, "#FFFFFF", stok["dark"], stok["br"], fs=10.8)

        # Action note
        g.t(1062, ry + 34, action, 11.5, PAL["sub"], "start", False)

        ry += rh + 8

    # Compact legend bar at bottom
    g.r(48, 694, 1304, 24, fill="#FFFFFF", stroke="#FFFFFF", sw=0, rx=0)
    g.t(48, 710, "成熟度色阶：", 11, PAL["muted"], "start", True)
    legends = [
        (148, PAL["green"], "≥ 3 篇（已成体系）"),
        (332, PAL["amber"], "1–2 篇（初步沉淀）"),
        (516, PAL["gray"], "0 篇（待排期）"),
        (676, PAL["blue"], "蓝底行 = 本季度主线加深轨道"),
    ]
    for lx, tok, ltxt in legends:
        g.r(lx, 699, 16, 14, fill=tok["bg"], stroke=tok["br"], sw=1.2, rx=3)
        g.t(lx + 24, 710, ltxt, 11, PAL["sub"], "start", False)

    g.save("104-ref-portfolio-coverage-matrix.svg")


# ---------------------------------------------------------------------------
# #105 Staircase Roadmap + Multi-Track Metro Lines
# ---------------------------------------------------------------------------
def gen_105():
    g = RefSVG(
        1400, 780,
        "阶梯式成长路线与多角色地铁图（Staircase Roadmap + Metro Tracks）",
        "上半区呈现五阶段能力爬坡阶梯与退出标准，下半区以地铁线路形式映射不同岗位的按需阅读路径",
        "风格提炼：参考 LLM 学习路线双区组合图样式（已脱敏，通用工程成长体系）",
    )

    # Top Section: 5 Ascending Dark-Header Pillar Columns
    g.t(48, 128, "A. 五阶段能力阶梯（Stage 1 → Stage 5）", 14, PAL["ink"], "start", True)
    stages = [
        ("Stage 1", "基础概念直觉", 164, PAL["blue"], ["Token & 词表", "Attention 直觉", "Prompt 基础"], "退出：手写最小调用"),
        ("Stage 2", "应用与检索工程", 150, PAL["green"], ["结构化输出", "Hybrid RAG", "Eval 集构建"], "退出：上线内部问答"),
        ("Stage 3", "推理引擎深入", 136, PAL["amber"], ["KV Cache 剖析", "批处理调度", "量化压测"], "退出：延迟达标 <200ms"),
        ("Stage 4", "训练与对齐实践", 122, PAL["purple"], ["SFT 数据配比", "LoRA / 全参", "GRPO 校验"], "退出：单域指标 +8%"),
        ("Stage 5", "生产平台治理", 108, PAL["gray"], ["PD 分离扩容", "多租户限流", "安全红队闭环"], "退出：SLA 99.95%"),
    ]
    sw = 244
    sg = 21
    sx0 = 48
    base_y = 432
    for i, (tag, name, top_offset, tok, bullets, exit_txt) in enumerate(stages):
        sx = sx0 + i * (sw + sg)
        py = 148 + (top_offset - 108)
        ph = base_y - py
        g.r(sx, py, sw, ph, fill="#FFFFFF", stroke=tok["br"], sw=1.4, rx=10)
        # Dark header pillar cap
        g.r(sx, py, sw, 48, fill=PAL["slate"], stroke=PAL["slate"], sw=1, rx=9)
        g.t(sx + 16, py + 20, tag, 10.5, "#94A3B8", "start", True)
        g.t(sx + 16, py + 38, name, 13, "#FFFFFF", "start", True)

        # Vertical numbered circle-node pills
        ny = py + 76
        for j, b in enumerate(bullets):
            g.c(sx + 28, ny, 10, fill=tok["bg"], stroke=tok["fg"], sw=1.4)
            g.t(sx + 28, ny + 3.8, str(j + 1), 10, tok["dark"], "middle", True)
            g.t(sx + 48, ny + 4, b, 11.8, PAL["ink"], "start", False)
            if j < len(bullets) - 1:
                g.l(sx + 28, ny + 11, sx + 28, ny + 31, tok["br"], 1.3)
            ny += 42

        # Green exit-criteria footer
        g.r(sx + 10, base_y - 36, sw - 20, 28, fill=PAL["green"]["bg"], stroke=PAL["green"]["br"], sw=1.1, rx=6)
        g.t(sx + sw / 2, base_y - 18, exit_txt, 10.5, PAL["green"]["dark"], "middle", True)

    # Bottom Section: Horizontal Role-Based Metro Lines
    g.r(48, 456, 1304, 246, fill="#F8FAFC", stroke=PAL["border"], sw=1.3, rx=12)
    g.t(74, 486, "B. 角色化地铁阅读线路（Role-Based Metro Tracks）", 14, PAL["ink"], "start", True)

    tracks = [
        ("应用工程师", PAL["blue"],   ["Prompt", "RAG 检索", "工具调用", "评测门禁", "灰度发布"]),
        ("推理引擎",   PAL["green"],  ["Attention", "KV Cache", "PagedMem", "批处理", "PD 分离"]),
        ("SRE / Infra", PAL["amber"], ["GPU 拓扑", "容器调度", "限流熔断", "可观测", "容量规划"]),
        ("训练 / 算法", PAL["purple"], ["数据清洗", "MoE 预训练", "SFT 打包", "GRPO 对齐", "红队评测"]),
    ]

    ty = 528
    for role, tok, stops in tracks:
        g.pill(74, ty - 13, 128, 26, role, tok["bg"], tok["dark"], tok["br"], fs=11.2)
        x_start = 264
        x_step = 236
        # Track line
        g.l(x_start, ty, x_start + (len(stops) - 1) * x_step, ty, tok["fg"], 3.5)
        for k, st in enumerate(stops):
            cx = x_start + k * x_step
            g.c(cx, ty, 9, fill="#FFFFFF", stroke=tok["fg"], sw=2.6)
            g.t(cx, ty + 23, st, 11, PAL["ink"], "middle", True)
        ty += 48

    g.save("105-ref-staircase-metro-roadmap.svg")


# ---------------------------------------------------------------------------
# #106 4-Stage Level Columns with Exit-Capability Footer Cards
# ---------------------------------------------------------------------------
def gen_106():
    g = RefSVG(
        1400, 780,
        "四级能力阶梯与退出能力卡（4-Stage Level Columns + Exit Cards）",
        "等宽四列柔彩纵栏配周期胶囊与模块白卡，底部独立颜色描边退出能力卡明确每级验收标准",
        "风格提炼：参考推理引擎学习路线 L1–L4 列式卡片样式（已脱敏）",
    )

    cols = [
        ("L1 · 快速上手", "1 周", "跑通首个服务与压测基线", PAL["blue"],
         ["环境准备与镜像启动", "OpenAI 兼容接口调用", "并发与 TTFT 基准测试", "日志与基础指标查看"],
         "独立部署单机推理服务\n输出首份压测报告"),
        ("L2 · 内核剖析", "3–4 周", "理解显存与调度核心机制", PAL["green"],
         ["PagedAttention 块表源码", "Continuous Batching 循环", "Radix Tree 前缀复用", "FP8 / INT4 量化权衡"],
         "定位 OOM 与调度气泡\n给出显存配比建议"),
        ("L3 · 多机扩展", "4–6 周", "跨卡通信与 PD 分离部署", PAL["amber"],
         ["TP / PP / EP 并行切分", "NCCL / NVLink 通信优化", "Prefill 与 Decode 分离", "KV-Aware 路由策略"],
         "设计高吞吐多机拓扑\n支撑 10K+ 并发流量"),
        ("L4 · 生产治理", "持续演进", "稳定性、成本与自动化调优", PAL["purple"],
         ["投机解码与算子融合", "SLA 弹性扩缩容策略", "多租户隔离与限流熔断", "故障演练与版本回滚"],
         "保障 99.95% 可用性\n持续降低单位 Token 成本"),
    ]

    cw = 304
    cg = 29
    x0 = 48
    top_y = 126
    main_h = 434
    exit_y = top_y + main_h + 24
    exit_h = 114

    for i, (lvl, dur, desc, tok, modules, exit_cap) in enumerate(cols):
        cx = x0 + i * (cw + cg)
        # Main column card
        g.r(cx, top_y, cw, main_h, fill=tok["bg"], stroke=tok["br"], sw=1.5, rx=14)
        g.t(cx + 22, top_y + 34, lvl, 16, tok["dark"], "start", True)
        g.pill(cx + cw - 92, top_y + 18, 72, 24, dur, "#FFFFFF", tok["fg"], tok["br"], fs=10.8)
        g.t(cx + 22, top_y + 62, desc, 11.4, PAL["sub"], "start", False)

        # Stacked white module bars
        my = top_y + 92
        for m in modules:
            g.r(cx + 20, my, cw - 40, 68, fill="#FFFFFF", stroke=tok["br"], sw=1.2, rx=9)
            g.r(cx + 20, my, 6, 68, fill=tok["fg"], stroke=tok["fg"], sw=0, rx=3)
            g.t(cx + 42, my + 39, m, 12.6, PAL["ink"], "start", True)
            my += 82

        # Inter-column subtle right arrow
        if i < 3:
            g.l(cx + cw + 4, top_y + main_h / 2, cx + cw + cg - 4, top_y + main_h / 2,
                PAL["muted"], 2.0, arrow=True)

        # Down connector to exit capability card
        g.l(cx + cw / 2, top_y + main_h + 2, cx + cw / 2, exit_y - 3, tok["fg"], 1.6, arrow=True,
            mk={"#2563EB": "arr-blue", "#16A34A": "arr-green", "#EA580C": "arr-amber", "#7C3AED": "arr-purple"}[tok["fg"]])

        # Exit capability footer card
        g.r(cx, exit_y, cw, exit_h, fill="#FFFFFF", stroke=tok["fg"], sw=1.8, rx=12)
        g.pill(cx + 20, exit_y + 16, 98, 22, "退出能力验收", tok["bg"], tok["dark"], tok["br"], fs=10.2)
        g.t(cx + cw / 2, exit_y + 74, exit_cap, 12, PAL["ink"], "middle", True, lh=1.42)

    g.save("106-ref-4stage-exit-columns.svg")


# ---------------------------------------------------------------------------
# #107 3-Process Serving Boundary Architecture (Fixed Clean Gutters!)
# ---------------------------------------------------------------------------
def gen_107():
    g = RefSVG(
        1400, 780,
        "三进程推理服务边界架构（Process-Boundary Serving Architecture）",
        "严格隔离 HTTP/分词、调度执行与反分词进程；预留 ≥72px 独立 IPC 通道杜绝标签与边界重叠",
        "风格提炼：参考多进程推理架构图样式，修复跨进程 IPC 标签重叠问题（已脱敏）",
    )

    # 3 Process Boxes with generous 72px gutters (no label overlaps!)
    # Client: x=48..178 | Gutter 72 -> P1: 250..540 | Gutter 84 -> P2: 624..986 | Gutter 84 -> P3: 1070..1352
    g.r(48, 210, 128, 240, fill=PAL["gray"]["bg"], stroke=PAL["gray"]["br"], sw=1.5, rx=12)
    g.t(112, 248, "Client", 15, PAL["ink"], "middle", True)
    g.t(112, 274, "App / SDK", 11, PAL["muted"], "middle", False)
    g.r(68, 302, 88, 44, fill="#FFFFFF", stroke=PAL["gray"]["br"], sw=1.2, rx=7)
    g.t(112, 329, "HTTP POST", 11, PAL["ink"], "middle", True)
    g.r(68, 362, 88, 44, fill="#FFFFFF", stroke=PAL["gray"]["br"], sw=1.2, rx=7)
    g.t(112, 389, "SSE Stream", 11, PAL["green"]["dark"], "middle", True)

    # Process 1: HTTP & Tokenizer
    g.r(250, 140, 290, 380, fill=PAL["blue"]["bg"], stroke=PAL["blue"]["br"], sw=1.8, rx=14)
    g.pill(270, 158, 120, 24, "Process 1 · CPU", "#FFFFFF", PAL["blue"]["dark"], PAL["blue"]["br"], fs=10.5)
    g.t(270, 208, "HTTP & Tokenizer", 15, PAL["ink"], "start", True)
    for idx, (ct, cs) in enumerate([
        ("API Gateway / FastAPI", "校验配额 · 鉴权 · 参数规范"),
        ("Tokenizer Manager", "Prompt → Token IDs 编码"),
        ("Stream State Manager", "维护并发请求 ID 与背压"),
    ]):
        cy = 232 + idx * 88
        g.r(272, cy, 246, 72, fill="#FFFFFF", stroke=PAL["blue"]["br"], sw=1.2, rx=9)
        g.t(395, cy + 28, ct, 12.6, PAL["ink"], "middle", True)
        g.t(395, cy + 50, cs, 10.8, PAL["sub"], "middle", False)

    # Process 2: Scheduler & GPU Workers
    g.r(624, 140, 362, 380, fill=PAL["green"]["bg"], stroke=PAL["green"]["br"], sw=1.8, rx=14)
    g.pill(644, 158, 140, 24, "Process 2 · GPU", "#FFFFFF", PAL["green"]["dark"], PAL["green"]["br"], fs=10.5)
    g.t(644, 208, "Scheduler & Execution Engine", 15, PAL["ink"], "start", True)
    for idx, (ct, cs) in enumerate([
        ("Batch Scheduler & RadixCache", "Continuous Batching · 前缀树匹配"),
        ("Model Runner (TP Workers)", "PagedAttention · CUDA Graphs"),
        ("Sampler & Logit Processor", "Temperature / Top-P / FSM 约束"),
    ]):
        cy = 232 + idx * 88
        g.r(646, cy, 318, 72, fill="#FFFFFF", stroke=PAL["green"]["br"], sw=1.2, rx=9)
        g.t(805, cy + 28, ct, 12.6, PAL["ink"], "middle", True)
        g.t(805, cy + 50, cs, 10.8, PAL["sub"], "middle", False)

    # Process 3: Detokenizer
    g.r(1070, 140, 282, 380, fill=PAL["purple"]["bg"], stroke=PAL["purple"]["br"], sw=1.8, rx=14)
    g.pill(1090, 158, 120, 24, "Process 3 · CPU", "#FFFFFF", PAL["purple"]["dark"], PAL["purple"]["br"], fs=10.5)
    g.t(1090, 208, "Detokenizer Manager", 15, PAL["ink"], "start", True)
    for idx, (ct, cs) in enumerate([
        ("Incremental Decoder", "Token ID → UTF-8 增量解码"),
        ("Stop Sequence Filter", "截断 EOS 与自定义停止词"),
        ("Stream Chunk Packer", "打包 JSON 增量回传网关"),
    ]):
        cy = 232 + idx * 88
        g.r(1092, cy, 238, 72, fill="#FFFFFF", stroke=PAL["purple"]["br"], sw=1.2, rx=9)
        g.t(1211, cy + 28, ct, 12.6, PAL["ink"], "middle", True)
        g.t(1211, cy + 50, cs, 10.8, PAL["sub"], "middle", False)

    # Clean dedicated IPC gutters with opaque white pill labels
    # Client -> P1
    g.l(176, 324, 246, 324, PAL["blue"]["fg"], 2.0, arrow=True, mk="arr-blue")
    g.pill(180, 294, 62, 22, "JSON", "#FFFFFF", PAL["blue"]["dark"], PAL["blue"]["br"], fs=10)

    # P1 -> P2
    g.l(540, 324, 620, 324, PAL["green"]["fg"], 2.2, arrow=True, mk="arr-green")
    g.pill(548, 294, 68, 22, "ZMQ Req", "#FFFFFF", PAL["green"]["dark"], PAL["green"]["br"], fs=10)

    # P2 -> P3
    g.l(986, 324, 1066, 324, PAL["purple"]["fg"], 2.2, arrow=True, mk="arr-purple")
    g.pill(994, 294, 68, 22, "ZMQ Out", "#FFFFFF", PAL["purple"]["dark"], PAL["purple"]["br"], fs=10)

    # Bottom Return Streaming Loop (P3 -> P1 -> Client) in dedicated channel y=560
    g.pl([(1211, 520), (1211, 568), (395, 568), (395, 524)],
         stroke=PAL["amber"]["fg"], sw=2.2, arrow=True, mk="arr-amber")
    g.pill(690, 554, 226, 28, "ZMQ Stream Return（增量文本回传）",
           "#FFFFFF", PAL["amber"]["dark"], PAL["amber"]["br"], fs=10.6)

    g.pl([(310, 520), (310, 568), (112, 568), (112, 454)],
         stroke=PAL["green"]["fg"], sw=2.0, arrow=True, mk="arr-green")
    g.pill(144, 554, 128, 28, "SSE Chunk Push", "#FFFFFF", PAL["green"]["dark"], PAL["green"]["br"], fs=10.4)

    # Full-width neutral gray bar at bottom for out-of-process concerns
    g.r(48, 616, 1304, 82, fill=PAL["gray"]["bg"], stroke=PAL["gray"]["br"], sw=1.4, rx=12)
    g.t(74, 646, "Out-of-Process 外部支撑层（不阻塞主推理进程）", 12.5, PAL["ink"], "start", True)
    ext = ["Prometheus / Metrics 采集", "分布式 Tracing（OTel）", "对象存储权重拉取", "健康检查与看门狗"]
    ex = 74
    for e in ext:
        g.pill(ex, 658, 296, 28, e, "#FFFFFF", PAL["sub"], PAL["gray"]["br"], fs=11, b=False)
        ex += 314

    g.save("107-ref-process-boundary-arch.svg")


# ---------------------------------------------------------------------------
# #108 Log-Log Roofline Chart + Interpretive Callout Cards
# ---------------------------------------------------------------------------
def gen_108():
    g = RefSVG(
        1400, 780,
        "Roofline 算力与访存瓶颈分析图（Log-Log Roofline + Callouts）",
        "定量图表始终配对右侧解读卡片：直观定位 Decode（访存受限）与 Prefill（算力受限）工作点",
        "风格提炼：参考 GPU 性能剖析 Roofline 图表与双色解读卡组合样式（通用 H100 量级参数）",
    )

    # Chart Plot Area: x=116..876 (log10 AI: 0..3 => 1..1000 FLOP/Byte)
    # y=154..614 (log10 Perf: 0.5..3.5 => ~3..3162 TFLOP/s)
    px0, py0, pw, ph = 116, 154, 760, 460
    g.r(px0, py0, pw, ph, fill="#F8FAFC", stroke=PAL["border"], sw=1.2, rx=6)

    def x_map(ai):
        return px0 + (math.log10(ai) - 0.0) / 3.0 * pw

    def y_map(tf):
        return py0 + ph - (math.log10(tf) - 0.5) / 3.0 * ph

    # Grid lines
    for ai in [1, 10, 100, 1000]:
        xv = x_map(ai)
        g.l(xv, py0, xv, py0 + ph, "#E2E8F0", 1.0, dash="4,4")
        g.t(xv, py0 + ph + 20, str(ai), 11, PAL["muted"], "middle")
    g.t(px0 + pw / 2, py0 + ph + 44, "算术强度 Arithmetic Intensity (FLOP / Byte, Log Scale)", 12, PAL["ink"], "middle", True)

    for tf in [10, 100, 1000]:
        yv = y_map(tf)
        g.l(px0, yv, px0 + pw, yv, "#E2E8F0", 1.0, dash="4,4")
        g.t(px0 - 12, yv + 4, f"{tf}", 11, PAL["muted"], "end")
    g.t(px0 - 52, py0 - 12, "TFLOP/s", 11, PAL["ink"], "start", True)

    # Shaded regions via crisp rect? Wait: simple vertical dashed ridge divider
    bw = 3.35  # TB/s -> 3.35 TFLOP/s per (FLOP/Byte)
    bf16_peak = 989.0
    fp8_peak = 1979.0
    ridge_bf16 = bf16_peak / bw  # ~295
    ridge_fp8 = fp8_peak / bw    # ~590

    # Bandwidth slope + BF16 roof
    pts_bf16 = [(x_map(1.5), y_map(1.5 * bw)), (x_map(ridge_bf16), y_map(bf16_peak)), (x_map(1000), y_map(bf16_peak))]
    g.pl(pts_bf16, stroke=PAL["blue"]["fg"], sw=2.8)
    g.t(x_map(940), y_map(bf16_peak) - 14, "BF16 峰值 ~989 TFLOP/s", 11, PAL["blue"]["dark"], "end", True)

    # FP8 roof extension
    pts_fp8 = [(x_map(ridge_bf16), y_map(bf16_peak)), (x_map(ridge_fp8), y_map(fp8_peak)), (x_map(1000), y_map(fp8_peak))]
    g.pl(pts_fp8, stroke=PAL["amber"]["fg"], sw=2.6, dash="6,4")
    g.t(x_map(940), y_map(fp8_peak) - 12, "FP8 峰值 ~1979 TFLOP/s", 11, PAL["amber"]["dark"], "end", True)

    # Slope label (clear white pill above-left of the blue slope line)
    g.pill(218, 376, 178, 22, "HBM 带宽斜率 (~3.35 TB/s)", "#FFFFFF", PAL["blue"]["dark"], PAL["blue"]["br"], fs=10.2)

    # Ridge point vertical marker
    g.l(x_map(ridge_bf16), py0 + 20, x_map(ridge_bf16), py0 + ph, PAL["coral"]["fg"], 1.3, dash="4,4")
    g.pill(x_map(ridge_bf16) - 56, py0 + ph - 36, 112, 24, "拐点 ~295 FLOP/B",
           PAL["coral"]["bg"], PAL["coral"]["fg"], PAL["coral"]["br"], fs=10)

    # Operating points (batch size b=1..256) with explicit non-overlapping label offsets
    samples = [
        (2, 6.2, "Decode b=1", PAL["blue"]["fg"], 0, 20, "middle"),
        (16, 48, "Decode b=8", PAL["blue"]["fg"], 0, 20, "middle"),
        (64, 195, "Decode b=32", PAL["purple"]["fg"], 0, 20, "middle"),
        (256, 720, "Mixed b=128", PAL["green"]["fg"], -12, 24, "end"),
        (640, 910, "Prefill b=256", PAL["green"]["fg"], 0, 24, "middle"),
    ]
    for ai, tf, lbl, col, dx_off, dy_off, anchor in samples:
        cx, cy = x_map(ai), y_map(tf)
        g.c(cx, cy, 7.5, fill=col, stroke="#FFFFFF", sw=2.0)
        g.t(cx + dx_off, cy + dy_off, lbl, 10.5, PAL["ink"], anchor, True)

    # Right-hand Interpretive Callout Cards (never bare charts!)
    g.r(914, 154, 438, 178, fill=PAL["blue"]["bg"], stroke=PAL["blue"]["br"], sw=1.5, rx=12)
    g.pill(936, 174, 134, 24, "Decode · 访存受限", "#FFFFFF", PAL["blue"]["dark"], PAL["blue"]["br"], fs=10.8)
    g.t(936, 224, "低算术强度（AI ≪ 295 FLOP/Byte）", 13, PAL["ink"], "start", True)
    g.t(936, 272, "• 小 batch 时 GPU 算力大量闲置\n• 性能由 HBM 带宽与权重读取主导\n• 优化抓手：FP8/INT4 量化、增大 Batch、\n  Speculative Decoding 减少访存轮次",
        11.5, PAL["sub"], "start", False, lh=1.45)

    g.r(914, 352, 438, 178, fill=PAL["green"]["bg"], stroke=PAL["green"]["br"], sw=1.5, rx=12)
    g.pill(936, 372, 134, 24, "Prefill · 算力受限", "#FFFFFF", PAL["green"]["dark"], PAL["green"]["br"], fs=10.8)
    g.t(936, 422, "高算术强度（AI ≥ 295 FLOP/Byte）", 13, PAL["ink"], "start", True)
    g.t(936, 470, "• 大矩阵乘吃满 Tensor Core 峰值算力\n• 吞吐瓶颈转为 FLOP/s 与算子效率\n• 优化抓手：FlashAttention-3、FP8 GEMM、\n  Chunked Prefill 防止长请求阻塞",
        11.5, PAL["sub"], "start", False, lh=1.45)

    g.r(914, 550, 438, 114, fill=PAL["amber"]["bg"], stroke=PAL["amber"]["br"], sw=1.5, rx=12)
    g.t(936, 580, "工程结论：为什么必须 PD 分离？", 13, PAL["amber"]["dark"], "start", True)
    g.t(936, 622, "将算力密集的 Prefill 与访存密集的 Decode 解耦至独立池，\n各自匹配最优并行度与批大小，避免相互拖累延迟与吞吐。",
        11.5, PAL["sub"], "start", False, lh=1.42)

    g.save("108-ref-roofline-callout-chart.svg")


# ---------------------------------------------------------------------------
# #109 2x2 Radix Tree / Prefix Cache Lifecycle
# ---------------------------------------------------------------------------
def gen_109():
    g = RefSVG(
        1400, 780,
        "Radix Tree 前缀缓存生命周期演进（2×2 State Lifecycle）",
        "四格叙事面板追踪一次完整的缓存演进：颜色编码节点状态（锁定 / 可驱逐 / 提权 / 命名空间隔离）",
        "风格提炼：参考前缀缓存 2×2 演进面板样式（橙=锁定，蓝=可驱逐，绿=高频提权，紫=隔离命名空间）",
    )

    # Legend strip
    legs = [
        (48, PAL["amber"], "锁定中 (ref > 0)"),
        (220, PAL["blue"], "可驱逐 (ref = 0)"),
        (392, PAL["green"], "命中提权 (LRU 前移)"),
        (580, PAL["purple"], "隔离命名空间 (NS)"),
    ]
    for lx, tok, txt in legs:
        g.r(lx, 112, 16, 14, fill=tok["bg"], stroke=tok["fg"], sw=1.4, rx=3)
        g.t(lx + 24, 123, txt, 11, PAL["sub"], "start", True)

    panels = [
        (48, 142, "① Insert 插入请求", "写入系统提示词与首轮问答前缀"),
        (712, 142, "② Split 部分匹配分裂", "新请求共享前段，公共节点一分为二"),
        (48, 430, "③ Unlock 释放与提权", "请求结束释放引用锁，热门前缀 LRU 提权"),
        (712, 430, "④ Evict 驱逐与隔离", "显存压力下驱逐冷叶子，多租户 NS 互不干扰"),
    ]
    pw, ph = 640, 266

    for px, py, pt, ps in panels:
        g.r(px, py, pw, ph, fill="#F8FAFC", stroke=PAL["border"], sw=1.4, rx=12)
        g.t(px + 20, py + 28, pt, 13.5, PAL["ink"], "start", True)
        g.t(px + 20, py + 48, ps, 10.8, PAL["muted"], "start", False)

    def node(x, y, w, h, label, sub, tok):
        g.r(x, y, w, h, fill=tok["bg"], stroke=tok["fg"], sw=1.6, rx=8)
        g.t(x + w / 2, y + h / 2 - (4 if sub else -3.5), label, 11.4, tok["dark"], "middle", True)
        if sub:
            g.t(x + w / 2, y + h / 2 + 12, sub, 9.8, PAL["sub"], "middle", False)

    # Panel 1: Insert
    node(296, 212, 144, 42, "ROOT", "", PAL["gray"])
    node(256, 288, 224, 48, "SysPrompt + User A", "ref=1 · Locked", PAL["amber"])
    node(256, 356, 224, 34, "Output A (Tokens 0..63)", "", PAL["amber"])
    g.l(368, 254, 368, 286, PAL["amber"]["fg"], 1.8, arrow=True, mk="arr-amber")
    g.l(368, 336, 368, 354, PAL["amber"]["fg"], 1.8, arrow=True, mk="arr-amber")

    # Panel 2: Split
    node(960, 212, 144, 42, "ROOT", "", PAL["gray"])
    node(936, 278, 192, 42, "SysPrompt (公共前缀)", "ref=2 · Split Node", PAL["amber"])
    node(768, 344, 198, 42, "User A + Out A", "ref=1 · Locked", PAL["amber"])
    node(1098, 344, 198, 42, "User B (新请求)", "ref=1 · Locked", PAL["amber"])
    g.l(1032, 254, 1032, 276, PAL["amber"]["fg"], 1.8, arrow=True, mk="arr-amber")
    g.l(988, 320, 888, 342, PAL["amber"]["fg"], 1.6, arrow=True, mk="arr-amber")
    g.l(1076, 320, 1176, 342, PAL["amber"]["fg"], 1.6, arrow=True, mk="arr-amber")

    # Panel 3: Unlock & Promote
    node(296, 500, 144, 42, "ROOT", "", PAL["gray"])
    node(272, 566, 192, 42, "SysPrompt (高频命中)", "ref=0 · LRU 提权", PAL["green"])
    node(104, 632, 198, 42, "User A + Out A", "ref=0 · Evictable", PAL["blue"])
    node(434, 632, 198, 42, "User B + Out B", "ref=0 · Evictable", PAL["blue"])
    g.l(368, 542, 368, 564, PAL["green"]["fg"], 1.8, arrow=True, mk="arr-green")
    g.l(324, 608, 224, 630, PAL["blue"]["fg"], 1.6, arrow=True, mk="arr-blue")
    g.l(412, 608, 512, 630, PAL["blue"]["fg"], 1.6, arrow=True, mk="arr-blue")

    # Panel 4: Evict & Namespace Isolation
    g.r(740, 496, 340, 184, fill="#FFFFFF", stroke=PAL["purple"]["br"], sw=1.4, rx=10, dash="5,4")
    g.pill(754, 504, 106, 20, "Tenant A (NS-1)", PAL["purple"]["bg"], PAL["purple"]["dark"], PAL["purple"]["br"], fs=9.6)
    node(836, 536, 148, 36, "SysPrompt A", "ref=0 · 保留", PAL["green"])
    node(760, 610, 134, 44, "User A (冷)", "已驱逐 Evicted", PAL["coral"])
    node(926, 610, 134, 44, "User B (热)", "ref=0 · 保留", PAL["blue"])
    g.l(886, 572, 830, 608, PAL["coral"]["fg"], 1.4, dash="3,3")
    g.l(934, 572, 990, 608, PAL["blue"]["fg"], 1.6, arrow=True, mk="arr-blue")

    g.r(1100, 496, 228, 184, fill="#FFFFFF", stroke=PAL["purple"]["br"], sw=1.4, rx=10, dash="5,4")
    g.pill(1114, 504, 106, 20, "Tenant B (NS-2)", PAL["purple"]["bg"], PAL["purple"]["dark"], PAL["purple"]["br"], fs=9.6)
    node(1126, 548, 176, 44, "SysPrompt B", "完全隔离 · 零串租户", PAL["purple"])
    node(1126, 616, 176, 42, "Private Docs", "ref=1 · Locked", PAL["amber"])
    g.l(1214, 592, 1214, 614, PAL["amber"]["fg"], 1.6, arrow=True, mk="arr-amber")

    g.save("109-ref-radix-lifecycle-2x2.svg")


# ---------------------------------------------------------------------------
# #110 Diverging Butterfly Chart + Execution Timeline Comparison
# ---------------------------------------------------------------------------
def gen_110():
    g = RefSVG(
        1400, 780,
        "双向蝴蝶对比图与调度时间线（Butterfly Chart + Timeline Swimlanes）",
        "上半区用中轴双向条形图横向对比两套引擎特性，下半区用离散时间槽展示三种调度范式的吞吐差异",
        "风格提炼：参考引擎对比蝴蝶图与 PD 调度时间线组合样式（已脱敏，通用推理基准）",
    )

    # Top Section: Diverging Butterfly Chart
    g.r(48, 118, 1304, 290, fill="#F8FAFC", stroke=PAL["border"], sw=1.2, rx=12)
    g.t(74, 146, "A. 双向蝴蝶指标对比：Engine A（蓝 · 左）vs Engine B（橙 · 右）", 13.8, PAL["ink"], "start", True)
    g.pill(1042, 132, 136, 22, "Engine A（高复用）", PAL["blue"]["bg"], PAL["blue"]["dark"], PAL["blue"]["br"], fs=10.2)
    g.pill(1190, 132, 136, 22, "Engine B（大批量）", PAL["amber"]["bg"], PAL["amber"]["dark"], PAL["amber"]["br"], fs=10.2)

    center_x = 700
    label_hw = 104
    g.l(center_x - label_hw, 168, center_x - label_hw, 356, PAL["border"], 1.2)
    g.l(center_x + label_hw, 168, center_x + label_hw, 356, PAL["border"], 1.2)

    metrics = [
        ("热前缀命中吞吐", 92, "92%", 64, "64%"),
        ("长上下文 TTFT", 78, "142ms", 88, "185ms"),
        ("低并发 Decode 延迟", 86, "18ms", 70, "24ms"),
        ("极限满载吞吐", 76, "76%", 94, "94%"),
        ("冷启动编译耗时", 88, "Fast", 52, "Slow"),
    ]
    max_bar = 360
    my = 180
    for lbl, lv, lt, rv, rt in metrics:
        g.t(center_x, my + 16, lbl, 11.8, PAL["ink"], "middle", True)
        # Left bar (Engine A)
        lw = int(max_bar * lv / 100)
        g.r(center_x - label_hw - lw, my + 4, lw, 22, fill=PAL["blue"]["fg"], stroke=PAL["blue"]["fg"], sw=0, rx=5)
        g.t(center_x - label_hw - lw - 10, my + 19, lt, 11, PAL["blue"]["dark"], "end", True)
        # Right bar (Engine B)
        rw = int(max_bar * rv / 100)
        g.r(center_x + label_hw, my + 4, rw, 22, fill=PAL["amber"]["fg"], stroke=PAL["amber"]["fg"], sw=0, rx=5)
        g.t(center_x + label_hw + rw + 10, my + 19, rt, 11, PAL["amber"]["dark"], "start", True)
        my += 36

    # Green conclusion banner underneath butterfly
    g.r(74, 366, 1252, 30, fill=PAL["green"]["bg"], stroke=PAL["green"]["br"], sw=1.1, rx=7)
    g.t(700, 386, "选型结论：多轮对话 / Agent 高前缀复用场景优选 Engine A；离线批处理与满载吞吐场景可叠加 Engine B 优化策略。",
        11.2, PAL["green"]["dark"], "middle", True)

    # Bottom Section: 3 Stacked Execution Timeline Swimlanes
    g.r(48, 428, 1304, 274, fill="#FFFFFF", stroke=PAL["border"], sw=1.2, rx=12)
    g.t(74, 458, "B. 三种调度策略时间线对比（Time-Slot Swimlanes）", 13.8, PAL["ink"], "start", True)

    lanes = [
        ("Prefill-First（传统串行）", [
            ("P", 140, PAL["blue"]), ("P", 110, PAL["blue"]), ("D", 70, PAL["green"]),
            ("D", 70, PAL["green"]), ("D", 70, PAL["green"]), ("P", 130, PAL["blue"]),
            ("D", 70, PAL["green"]), ("D", 70, PAL["green"]),
        ], "长 P 阻塞 D，TPOT 抖动大"),
        ("Chunked + Mixed（分块混部）", [
            ("P1", 72, PAL["blue"]), ("D", 54, PAL["green"]), ("P2", 72, PAL["blue"]),
            ("P+D", 92, PAL["purple"]), ("D", 54, PAL["green"]), ("P+D", 92, PAL["purple"]),
            ("D", 54, PAL["green"]), ("P+D", 92, PAL["purple"]), ("D", 54, PAL["green"]),
        ], "平滑首字与字间延迟"),
        ("PD Disaggregated（分离池）", [
            ("P-Pool", 120, PAL["blue"]), ("KV", 44, PAL["amber"]), ("P-Pool", 120, PAL["blue"]),
            ("KV", 44, PAL["amber"]), ("D-Pool 连续生成", 340, PAL["green"]),
        ], "算力/访存解耦，P99 最稳"),
    ]

    ly = 486
    for title, blocks, note in lanes:
        g.t(74, ly + 22, title, 11.8, PAL["ink"], "start", True)
        bx = 290
        for btxt, bw, tok in blocks:
            g.r(bx, ly + 4, bw, 32, fill=tok["bg"], stroke=tok["fg"], sw=1.3, rx=6)
            g.t(bx + bw / 2, ly + 24, btxt, 10.6, tok["dark"], "middle", True)
            bx += bw + 8
        g.t(1108, ly + 24, note, 11, PAL["muted"], "start", False)
        ly += 52

    # Two bottom trade-off callout cards
    g.r(74, 646, 610, 42, fill=PAL["blue"]["bg"], stroke=PAL["blue"]["br"], sw=1.1, rx=8)
    g.t(94, 672, "Chunked + Mixed：适合单机/中小集群，零额外 KV 传输开销。", 11.2, PAL["blue"]["dark"], "start", True)
    g.r(716, 646, 610, 42, fill=PAL["green"]["bg"], stroke=PAL["green"]["br"], sw=1.1, rx=8)
    g.t(736, 672, "PD Disaggregated：适合大规模集群，需高速 RDMA / NVLink 支撑。", 11.2, PAL["green"]["dark"], "start", True)

    g.save("110-ref-butterfly-timeline-compare.svg")


if __name__ == "__main__":
    for fn in (gen_103, gen_104, gen_105, gen_106, gen_107, gen_108, gen_109, gen_110):
        fn()
    print("ALL CHAPTER 14 SVGs GENERATED.")
