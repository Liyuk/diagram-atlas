#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate upgraded #91 Before / Migration Bridge / After Hybrid Architecture Evolution Diagram.
Strict Feishu native-editable SVG (no filter/clipPath/mask/pattern/foreignObject/script/opacity).
"""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from design_tokens import TOKENS, FORBIDDEN_SVG_TAGS

OUT = ROOT / "sources" / "91-past-before-after-arch-upgrade.svg"
FONT = "PingFang SC, -apple-system, BlinkMacSystemFont, Helvetica Neue, sans-serif"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def arrow_h(x1: float, x2: float, y: float, color: str, size: float = 7) -> str:
    if x2 > x1:
        pts = f"{x2},{y} {x2-size},{y-size*0.65} {x2},{y} {x2-size},{y+size*0.65}"
        poly = f"{x2},{y} {x2-size},{y-size*0.65} {x2-size},{y+size*0.65}"
        return f'<line x1="{x1}" y1="{y}" x2="{x2-size+1}" y2="{y}" stroke="{color}" stroke-width="2"/><polygon points="{poly}" fill="{color}"/>'
    else:
        poly = f"{x2},{y} {x2+size},{y-size*0.65} {x2+size},{y+size*0.65}"
        return f'<line x1="{x1}" y1="{y}" x2="{x2+size-1}" y2="{y}" stroke="{color}" stroke-width="2"/><polygon points="{poly}" fill="{color}"/>'


def arrow_v(x: float, y1: float, y2: float, color: str, size: float = 6) -> str:
    poly = f"{x},{y2} {x-size*0.65},{y2-size} {x+size*0.65},{y2-size}"
    return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-size+1}" stroke="{color}" stroke-width="1.6"/><polygon points="{poly}" fill="{color}"/>'


def main():
    W, H = 1440, 860
    t = TOKENS
    L = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="16" fill="{t["canvas"]}"/>',
        f'<rect x="18" y="18" width="{W-36}" height="{H-36}" rx="14" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5"/>',
        # Header
        f'<text x="52" y="64" font-family="{FONT}" font-size="24" font-weight="700" fill="{t["ink"]}">高并发搜索与信息流架构演进（Before → After 深度对照）</text>',
        f'<text x="52" y="92" font-family="{FONT}" font-size="13" fill="{t["ink_muted"]}">从「单体全跨端渲染」升级为「原生容器 + 隔离动态卡片 + 边缘流式预取」混合架构</text>',
        f'<rect x="1088" y="42" width="300" height="32" rx="16" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["border"]}" stroke-width="1.2"/>',
        f'<text x="1238" y="63" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["indigo"]["fg"]}" text-anchor="middle">架构演进对照 · 含迁移路径与 SLO 量化收益</text>',
        f'<line x1="52" y1="112" x2="{W-52}" y2="112" stroke="{t["border"]}" stroke-width="1"/>',
    ]

    # === LEFT PANEL: BEFORE ===
    lx, ly, lw, lh = 52, 134, 430, 502
    L.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="12" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["border"]}" stroke-width="1.6"/>')
    L.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="44" rx="12" fill="{t["coral"]["fg"]}"/>')
    L.append(f'<rect x="{lx}" y="{ly+26}" width="{lw}" height="18" fill="{t["coral"]["fg"]}"/>')
    L.append(f'<text x="{lx+lw/2}" y="{ly+28}" font-family="{FONT}" font-size="14.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">BEFORE · 单体全跨端渲染（旧架构）</text>')

    # Tier 1 inside BEFORE
    L.append(f'<rect x="{lx+22}" y="{ly+64}" width="{lw-44}" height="68" rx="8" fill="{t["surface"]}" stroke="{t["coral"]["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="{lx+lw/2}" y="{ly+90}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">App 容器入口  →  单实例跨端引擎</text>')
    L.append(f'<text x="{lx+lw/2}" y="{ly+113}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">串行初始化 · Bridge 通信阻塞 ~380ms</text>')
    L.append(arrow_v(lx + lw/2, ly + 132, ly + 156, t["coral"]["fg"]))

    # Tier 2 inside BEFORE
    L.append(f'<rect x="{lx+22}" y="{ly+156}" width="{lw-44}" height="106" rx="8" fill="{t["surface"]}" stroke="{t["coral"]["fg"]}" stroke-width="1.8"/>')
    L.append(f'<text x="{lx+lw/2}" y="{ly+184}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">全量动态列表渲染（主线程争抢）</text>')
    L.append(f'<text x="{lx+lw/2}" y="{ly+207}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">同步 Hydration + 图片解码争抢主线程</text>')
    # Warning pills
    L.append(f'<rect x="{lx+54}" y="{ly+222}" width="150" height="26" rx="13" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["fg"]}" stroke-width="1.2"/>')
    L.append(f'<text x="{lx+129}" y="{ly+239}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">★ FMP 1,420ms</text>')
    L.append(f'<rect x="{lx+224}" y="{ly+222}" width="150" height="26" rx="13" fill="{t["coral"]["bg"]}" stroke="{t["coral"]["fg"]}" stroke-width="1.2"/>')
    L.append(f'<text x="{lx+299}" y="{ly+239}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["coral"]["fg"]}" text-anchor="middle">★ 滑动 42fps</text>')
    L.append(arrow_v(lx + lw/2, ly + 262, ly + 286, t["coral"]["fg"]))

    # Tier 3 inside BEFORE
    L.append(f'<rect x="{lx+22}" y="{ly+286}" width="{lw-44}" height="74" rx="8" fill="{t["surface"]}" stroke="{t["coral"]["border"]}" stroke-width="1.3"/>')
    L.append(f'<text x="{lx+lw/2}" y="{ly+314}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">直连单体聚合源站（无流式分块）</text>')
    L.append(f'<text x="{lx+lw/2}" y="{ly+338}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">长尾 RT 980ms · 单卡片异常触发整页白屏</text>')

    # Root-cause box inside BEFORE
    L.append(f'<rect x="{lx+22}" y="{ly+378}" width="{lw-44}" height="104" rx="8" fill="#FFFFFF" stroke="{t["coral"]["border"]}" stroke-width="1.2" stroke-dasharray="5,3"/>')
    L.append(f'<text x="{lx+38}" y="{ly+403}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["coral"]["fg"]}">核心根因瓶颈</text>')
    for bi, btxt in enumerate([
        "1. 渲染与容器强耦合，滚动掉帧不可局部优化",
        "2. 无卡片级沙箱隔离，爆炸半径波及整页",
        "3. 串行请求与全量水合，弱网首屏劣化严重",
    ]):
        L.append(f'<text x="{lx+38}" y="{ly+426+bi*21}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}">{esc(btxt)}</text>')

    # === CENTER COLUMN: 3 MIGRATION BRIDGES ===
    cx, cw = 526, 290
    L.append(f'<text x="{cx+cw/2}" y="{ly+22}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">3 大演进跃迁动作</text>')
    bridges = [
        (ly + 58, t["indigo"], "跃迁 1 · 职责边界重切", "原生接管骨架、导航与滚动容器", "动态引擎下沉为微卡片槽位"),
        (ly + 204, t["amber"], "跃迁 2 · 边缘流式预取", "Edge BFF 拆包 + Chunked 流式直出", "离线包预热 + 首屏并行拉取"),
        (ly + 350, t["teal"], "跃迁 3 · 契约与熔断护栏", "版本化 Schema 协议解耦双端", "跨容器埋点对齐 + 卡片级降级"),
    ]
    for by, acc, bt, bl1, bl2 in bridges:
        bh = 114
        L.append(arrow_h(lx + lw + 4, cx - 2, by + bh/2, acc["fg"]))
        L.append(f'<rect x="{cx}" y="{by}" width="{cw}" height="{bh}" rx="10" fill="{acc["bg"]}" stroke="{acc["fg"]}" stroke-width="1.6"/>')
        L.append(f'<rect x="{cx}" y="{by}" width="5" height="{bh}" rx="2.5" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{cx+cw/2+2}" y="{by+32}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(bt)}</text>')
        L.append(f'<text x="{cx+cw/2+2}" y="{by+62}" font-family="{FONT}" font-size="11.5" fill="{t["ink"]}" text-anchor="middle">{esc(bl1)}</text>')
        L.append(f'<text x="{cx+cw/2+2}" y="{by+86}" font-family="{FONT}" font-size="11.5" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(bl2)}</text>')
        L.append(arrow_h(cx + cw + 2, 860 - 4, by + bh/2, acc["fg"]))

    # === RIGHT PANEL: AFTER ===
    rx, ry, rw, rh = 860, 134, 528, 502
    L.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="12" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["border"]}" stroke-width="1.6"/>')
    L.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="44" rx="12" fill="{t["teal"]["fg"]}"/>')
    L.append(f'<rect x="{rx}" y="{ry+26}" width="{rw}" height="18" fill="{t["teal"]["fg"]}"/>')
    L.append(f'<text x="{rx+rw/2}" y="{ry+28}" font-family="{FONT}" font-size="14.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">AFTER · 原生容器 + 动态卡片混合架构（目标架构）</text>')

    # Tier 1 inside AFTER: Native Shell
    L.append(f'<rect x="{rx+22}" y="{ry+64}" width="{rw-44}" height="96" rx="8" fill="{t["surface"]}" stroke="{t["indigo"]["fg"]}" stroke-width="1.6"/>')
    L.append(f'<text x="{rx+rw/2}" y="{ry+89}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["indigo"]["fg"]}" text-anchor="middle">Native Shell 原生容器层</text>')
    native_items = [("原生路由与预加载", "零冷启阻塞"), ("120Hz 列表复用池", "内存与帧率可控"), ("统一埋点与性能 SDK", "跨容器口径对齐")]
    niw, nig = 144, 12
    for ni, (nt, ns) in enumerate(native_items):
        nx = rx + 36 + ni * (niw + nig)
        L.append(f'<rect x="{nx}" y="{ry+102}" width="{niw}" height="46" rx="6" fill="{t["indigo"]["bg"]}" stroke="{t["indigo"]["border"]}" stroke-width="1"/>')
        L.append(f'<text x="{nx+niw/2}" y="{ry+122}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(nt)}</text>')
        L.append(f'<text x="{nx+niw/2}" y="{ry+139}" font-family="{FONT}" font-size="10.5" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(ns)}</text>')
    L.append(arrow_v(rx + rw/2, ry + 160, ry + 184, t["indigo"]["fg"]))

    # Tier 2 inside AFTER: Hybrid Card Slots (3 isolated cards)
    L.append(f'<rect x="{rx+22}" y="{ry+184}" width="{rw-44}" height="150" rx="8" fill="{t["surface"]}" stroke="{t["teal"]["fg"]}" stroke-width="1.6"/>')
    L.append(f'<text x="{rx+rw/2}" y="{ry+210}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">Hybrid Card Slot 隔离动态卡片层（热更免发版）</text>')
    cards = [
        ("营销 / 广告卡", "活动模板动态下发", t["amber"]),
        ("AI 摘要 / 问答卡", "流式输出与交互", t["plum"]),
        ("商业化异形卡", "多业务线按需插拔", t["indigo"]),
    ]
    cw3, cg3 = 144, 12
    for ci, (ct, cs, acc) in enumerate(cards):
        kx = rx + 36 + ci * (cw3 + cg3)
        L.append(f'<rect x="{kx}" y="{ry+226}" width="{cw3}" height="94" rx="7" fill="{acc["bg"]}" stroke="{acc["border"]}" stroke-width="1.3"/>')
        L.append(f'<text x="{kx+cw3/2}" y="{ry+254}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(ct)}</text>')
        L.append(f'<text x="{kx+cw3/2}" y="{ry+275}" font-family="{FONT}" font-size="10.5" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(cs)}</text>')
        L.append(f'<rect x="{kx+14}" y="{ry+289}" width="{cw3-28}" height="21" rx="10" fill="#FFFFFF" stroke="{acc["fg"]}" stroke-width="1"/>')
        L.append(f'<text x="{kx+cw3/2}" y="{ry+303}" font-family="{FONT}" font-size="9.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">沙箱隔离 · 降级兜底</text>')
    L.append(arrow_v(rx + rw/2, ry + 334, ry + 358, t["teal"]["fg"]))

    # Tier 3 inside AFTER: Edge Streaming BFF
    L.append(f'<rect x="{rx+22}" y="{ry+358}" width="{rw-44}" height="124" rx="8" fill="{t["surface"]}" stroke="{t["teal"]["border"]}" stroke-width="1.4"/>')
    L.append(f'<text x="{rx+rw/2}" y="{ry+384}" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}" text-anchor="middle">Edge Streaming BFF 边缘流式层</text>')
    edges = [("首屏流式直出", "Chunked 分块返回"), ("离线包预取缓存", "版本化命中率 >92%"), ("空闲异步水合", "非关键卡延后加载")]
    ew, eg = 144, 12
    for ei, (et, es) in enumerate(edges):
        ex = rx + 36 + ei * (ew + eg)
        L.append(f'<rect x="{ex}" y="{ry+400}" width="{ew}" height="64" rx="6" fill="{t["teal"]["bg"]}" stroke="{t["teal"]["border"]}" stroke-width="1"/>')
        L.append(f'<text x="{ex+ew/2}" y="{ry+427}" font-family="{FONT}" font-size="12" font-weight="700" fill="{t["teal"]["fg"]}" text-anchor="middle">{esc(et)}</text>')
        L.append(f'<text x="{ex+ew/2}" y="{ry+449}" font-family="{FONT}" font-size="10.5" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(es)}</text>')
        if ei < 2:
            L.append(f'<line x1="{ex+ew}" y1="{ry+432}" x2="{ex+ew+eg}" y2="{ry+432}" stroke="{t["teal"]["fg"]}" stroke-width="1.5"/>')

    # === QUANTIFIED SLO IMPACT ROW ===
    ky, kh, kw, kg = 660, 96, 316, 24
    kpis = [
        ("首屏 FMP (P95)", "1,420ms → 520ms", "↓ 63% 首屏耗时", t["teal"]),
        ("列表滑动帧率", "42 fps → 58.8 fps", "↑ 40% 流畅度", t["indigo"]),
        ("动态卡片发版周期", "14 天 → 2 小时", "热更免发版上线", t["amber"]),
        ("白屏 / 崩溃率", "0.38% → 0.02%", "卡片级故障熔断", t["plum"]),
    ]
    for ki, (kl, kv, kb, acc) in enumerate(kpis):
        kx = 52 + ki * (kw + kg)
        L.append(f'<rect x="{kx}" y="{ky}" width="{kw}" height="{kh}" rx="10" fill="{t["surface"]}" stroke="{acc["border"]}" stroke-width="1.5"/>')
        L.append(f'<rect x="{kx}" y="{ky}" width="{kw}" height="4" rx="2" fill="{acc["fg"]}"/>')
        L.append(f'<text x="{kx+20}" y="{ky+29}" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["ink_muted"]}">{esc(kl)}</text>')
        L.append(f'<text x="{kx+20}" y="{ky+59}" font-family="{FONT}" font-size="19" font-weight="700" fill="{t["ink"]}">{esc(kv)}</text>')
        L.append(f'<rect x="{kx+20}" y="{ky+68}" width="122" height="20" rx="10" fill="{acc["bg"]}"/>')
        L.append(f'<text x="{kx+81}" y="{ky+82}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{acc["fg"]}" text-anchor="middle">{esc(kb)}</text>')

    # === BOTTOM ARCHITECTURAL INVARIANT BANNER ===
    L.append(f'<rect x="52" y="776" width="1336" height="48" rx="10" fill="{t["slate"]}"/>')
    L.append(
        f'<text x="720" y="805" font-family="{FONT}" font-size="13.5" font-weight="600" fill="#F8FAFC" text-anchor="middle">'
        f'架构不变量：原生容器守住首屏、滚动流畅度与崩溃隔离底线；动态卡片承接高频业务与 AI 创新；所有跨端能力通过版本化 Schema 契约解耦。</text>'
    )
    L.append("</svg>")

    svg_text = "\n".join(L)
    OUT.write_text(svg_text, encoding="utf-8")

    # Validate
    tree = ET.parse(OUT)
    bad = [e.tag.split("}")[-1] for e in tree.iter() if e.tag.split("}")[-1] in FORBIDDEN_SVG_TAGS or "opacity" in e.attrib]
    if bad:
        raise ValueError(f"Forbidden SVG tags/attrs: {sorted(set(bad))}")
    print(f"GENERATED & VALIDATED: {OUT} ({len(svg_text)} bytes)")


if __name__ == "__main__":
    main()
