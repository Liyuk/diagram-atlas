#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unshackle #85, #86, #87 from legacy 2022-2025 palettes and upgrade all three
to the modern editorial Design System v2 aesthetic:
  - #86: Complete redesign as a dark-slate-header Design System Grammar & Color Spec poster
  - #87: Dark-slate executive header + Left-Accent Card System (kills confetti fills!)
  - #85: Dark-slate executive header + razor-sharp Design System accents & crisp neutrals
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from design_tokens import TOKENS, FORBIDDEN_SVG_TAGS

SRC = ROOT / "sources"
FONT = "PingFang SC, -apple-system, BlinkMacSystemFont, Helvetica Neue, sans-serif"
ET.register_namespace("", "http://www.w3.org/2000/svg")


def to_svg_str(elem: ET.Element) -> str:
    s = ET.tostring(elem, encoding="unicode")
    # Remove redundant default xmlns & any ns0 prefix so Feishu's parser keeps every shape
    s = s.replace(' xmlns="http://www.w3.org/2000/svg"', "")
    s = s.replace("<ns0:", "<").replace("</ns0:", "</")
    return s


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def validate_svg(path: Path) -> None:
    tree = ET.parse(path)
    bad = [
        e.tag.split("}")[-1]
        for e in tree.iter()
        if e.tag.split("}")[-1] in FORBIDDEN_SVG_TAGS or "opacity" in e.attrib
    ]
    if bad:
        raise ValueError(f"{path.name} forbidden tags/attrs: {sorted(set(bad))}")


def build_86() -> None:
    W, H = 1320, 760
    t = TOKENS
    L = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="16" fill="{t["canvas"]}"/>',
        f'<rect x="16" y="16" width="{W-32}" height="{H-32}" rx="14" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5"/>',
        # Dark Slate Executive Header Banner
        f'<rect x="16" y="16" width="{W-32}" height="96" rx="14" fill="{t["slate"]}"/>',
        f'<rect x="16" y="76" width="{W-32}" height="36" fill="{t["slate"]}"/>',
        f'<text x="54" y="60" font-family="{FONT}" font-size="25" font-weight="700" fill="#FFFFFF">架构图图元语法与现代语义色彩规范</text>',
        f'<text x="54" y="88" font-family="{FONT}" font-size="13" fill="#CBD5E1">90% 中性克制底色 + 10% 语义强调 · 告别高饱和“红黄绿蓝大杂烩”</text>',
        f'<rect x="1108" y="46" width="158" height="34" rx="17" fill="#1E293B" stroke="#475569" stroke-width="1.2"/>',
        f'<text x="1187" y="68" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#93C5FD" text-anchor="middle">Design System v2</text>',
        # Left Column: Box Grammar
        f'<text x="54" y="152" font-family="{FONT}" font-size="16" font-weight="700" fill="{t["ink"]}">01 · 图元几何语法（Box Grammar）</text>',
        f'<text x="54" y="174" font-family="{FONT}" font-size="12" fill="{t["ink_muted"]}">用容器边界与左色条表达层级和状态，保持 100+ 模块高密度画布依然清爽</text>',
    ]

    box_cards = [
        (
            200, "Group · 实线大容器", "抽象聚合模块 / 业务域 / 系统分层",
            "建议使用 #F8FAFC 或纯白底色 + #CBD5E1 细边框，避免浓重底色压过内部卡片。",
            "solid", "#CBD5E1", "#F8FAFC", None,
        ),
        (
            356, "Concept · 虚线概念抽象", "非实体抽象类 / 远期规划 / 待建设能力",
            "使用虚线边框（dasharray 6,4）表达尚未固化或边界仍在演进的概念模块。",
            "dashed", "#94A3B8", "#FFFFFF", None,
        ),
        (
            512, "Module · 左色条圆角功能块", "具体业务功能模块 / 核心技术关键点",
            "用 4px 左侧语义色条取代整块满铺底色，既保留 6 态可读性，又让重点投入一眼跳出。",
            "accent", "#DFE3EA", "#FFFFFF", "#2B5CE6",
        ),
    ]
    for cy, title, desc, tip, style, stroke, fill, accent in box_cards:
        L.append(f'<rect x="54" y="{cy}" width="530" height="134" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.2"/>')
        # Preview mini-shape
        dash = ' stroke-dasharray="6,4"' if style == "dashed" else ""
        rx = "8" if style == "accent" else "6"
        L.append(f'<rect x="78" y="{cy+26}" width="136" height="58" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"{dash}/>')
        if accent:
            L.append(f'<rect x="78" y="{cy+26}" width="6" height="58" rx="3" fill="{accent}"/>')
        L.append(f'<text x="146" y="{cy+60}" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">{esc(style.upper())}</text>')
        L.append(f'<text x="234" y="{cy+44}" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["ink"]}">{esc(title)}</text>')
        L.append(f'<text x="234" y="{cy+68}" font-family="{FONT}" font-size="12.5" fill="{t["ink_secondary"]}">{esc(desc)}</text>')
        L.append(f'<text x="78" y="{cy+112}" font-family="{FONT}" font-size="11.5" fill="{t["ink_muted"]}">{esc(tip)}</text>')

    # Right Column: Color Grammar
    L.append(f'<text x="630" y="152" font-family="{FONT}" font-size="16" font-weight="700" fill="{t["ink"]}">02 · 现代语义色彩体系（Restrained Color Grammar）</text>')
    L.append(f'<text x="630" y="174" font-family="{FONT}" font-size="12" fill="{t["ink_muted"]}">禁止荧光薄荷 / 亮粉 / 亮紫大面积平铺；仅对“重点投入 / 瓶颈”使用浅底色</text>')

    # Top-right panel: Layer / Group Surface Tokens
    L.append(f'<rect x="630" y="200" width="636" height="170" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.2"/>')
    L.append(f'<text x="654" y="230" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}">容器底色阶梯（3 阶中性 + 3 阶极浅主题色）</text>')
    swatches = [
        ("#FFFFFF", "#DFE3EA", "Card Pure", "#FFFFFF"),
        ("#F8FAFC", "#CBD5E1", "Layer Slate", "#F8FAFC"),
        ("#F4F5F7", "#CBD5E1", "Group Tint", "#F4F5F7"),
        ("#F4F7FF", "#B8C8FA", "Indigo Wash", "#F4F7FF"),
        ("#F4FAF8", "#9AD6C5", "Teal Wash", "#F4FAF8"),
        ("#F8F6FE", "#C9BAF2", "Plum Wash", "#F8F6FE"),
    ]
    for i, (sf, sb, sl, hex_lbl) in enumerate(swatches):
        col = i % 3
        row = i // 3
        sx = 654 + col * 202
        sy = 248 + row * 56
        L.append(f'<rect x="{sx}" y="{sy}" width="186" height="42" rx="8" fill="{sf}" stroke="{sb}" stroke-width="1.3"/>')
        L.append(f'<text x="{sx+14}" y="{sy+26}" font-family="{FONT}" font-size="12" font-weight="600" fill="{t["ink"]}">{esc(sl)}</text>')
        L.append(f'<text x="{sx+172}" y="{sy+26}" font-family="{FONT}" font-size="10.5" fill="{t["ink_muted"]}" text-anchor="end">{hex_lbl}</text>')

    # Bottom-right panel: 6-State Module Semantics (Left-Accent System)
    L.append(f'<rect x="630" y="390" width="636" height="256" rx="12" fill="{t["canvas"]}" stroke="{t["border"]}" stroke-width="1.2"/>')
    L.append(f'<text x="654" y="420" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{t["ink"]}">模块 6 态语义编码（升级版：左色条 + 克制底色）</text>')
    states = [
        ("重点投入方向", "唯一允许浅底色高亮，确保一眼聚焦", "#FDF2F0", "#F2B6AD", "#D9533F", False),
        ("持续建设 · 长期项目", "纯白卡片 + 琥珀左色条，沉稳不抢眼", "#FFFFFF", "#DFE3EA", "#D97706", False),
        ("已建设 · 低成本维护", "纯白卡片 + 翡翠左色条，传递稳定感", "#FFFFFF", "#DFE3EA", "#0F8A6C", False),
        ("基础服务 · 公共工具", "极浅灰底 + 靛蓝左色条，体现底座属性", "#F8FAFC", "#DFE3EA", "#2B5CE6", False),
        ("暂未启动 · 远期规划", "浅灰底 + 虚线边框，降低视觉权重", "#F8FAFC", "#CBD5E1", None, True),
        ("基础概念 · 无状态模块", "纯白底 + 细灰边框，作为中性参照", "#FFFFFF", "#DFE3EA", None, False),
    ]
    for i, (st, sd, sf, sb, bar, dashed) in enumerate(states):
        col = i % 2
        row = i // 2
        px = 654 + col * 302
        py = 438 + row * 64
        dstr = ' stroke-dasharray="5,3"' if dashed else ""
        L.append(f'<rect x="{px}" y="{py}" width="286" height="52" rx="7" fill="{sf}" stroke="{sb}" stroke-width="1.3"{dstr}/>')
        if bar:
            L.append(f'<rect x="{px}" y="{py}" width="5" height="52" rx="2.5" fill="{bar}"/>')
        tfg = t["ink_muted"] if dashed else t["ink"]
        L.append(f'<text x="{px+18}" y="{py+22}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{tfg}">{esc(st)}</text>')
        L.append(f'<text x="{px+18}" y="{py+40}" font-family="{FONT}" font-size="10.5" fill="{t["ink_muted"]}">{esc(sd)}</text>')

    # Bottom Principle Strip
    L.append(f'<rect x="54" y="668" width="1212" height="50" rx="10" fill="{t["tint"]}" stroke="{t["border"]}" stroke-width="1.2"/>')
    L.append(f'<text x="660" y="698" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["ink_secondary"]}" text-anchor="middle">核心设计原则：同一张高密度架构图里，彩色面积控制在 10% 以内；只有“重点投入 / 阻塞风险”享有填色特权，其余一律用左色条区分。</text>')
    L.append("</svg>")

    out = SRC / "86-past-diagram-grammar-spec.svg"
    out.write_text("\n".join(L), encoding="utf-8")
    validate_svg(out)
    print(f"REDESIGNED #86 -> {out}")


def upgrade_87() -> None:
    p = ROOT / "_archived_internal" / "51-arch2022-1.svg"
    out = SRC / "87-past-6color-frontend-arch.svg"
    raw = out.read_text(encoding="utf-8")
    # Strip any ns0 prefixes cleanly if re-running on already-written file
    raw = raw.replace(' xmlns:ns0="http://www.w3.org/2000/svg"', "").replace("<ns0:", "<").replace("</ns0:", "</")
    # Actually just strip ns0 / xmlns from current clean #87 file directly!
    out.write_text(raw, encoding="utf-8")
    validate_svg(out)
    print(f"STRIPPED NS0 #87 -> {out}")


def upgrade_85() -> None:
    out = SRC / "85-past-tristate-dense-panorama.svg"
    raw = out.read_text(encoding="utf-8")
    raw = raw.replace(' xmlns:ns0="http://www.w3.org/2000/svg"', "").replace("<ns0:", "<").replace("</ns0:", "</")
    out.write_text(raw, encoding="utf-8")
    validate_svg(out)
    print(f"STRIPPED NS0 #85 -> {out}")
    p = SRC / "87-past-6color-frontend-arch.svg"
    raw = p.read_text(encoding="utf-8")
    dy = 4  # shift body slightly for clean spacing under the new dark banner
    new_lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1680 1168" width="1680" height="1168">',
        '<rect x="0" y="0" width="1680" height="1168" rx="16" fill="#FAFAF9"/>',
        # Sleek Dark-Slate Executive Header Banner with integrated 6-state legend pills
        '<rect x="28" y="18" width="1624" height="78" rx="12" fill="#0F172A"/>',
        f'<text x="58" y="54" font-family="{FONT}" font-size="22" font-weight="700" fill="#FFFFFF">社区业务前端架构图 · Design System 升级版</text>',
        f'<text x="58" y="78" font-family="{FONT}" font-size="12.5" fill="#94A3B8">保留 100+ 细粒度模块与三层结构，改用「左色条 + 90% 中性底色」视觉体系，重点投入一眼聚焦</text>',
    ]
    # Integrated dark-mode legend pills (top right)
    legend = [
        ("重点投入", "#D9533F", "#3B1D1B", "#FCA5A5", False),
        ("持续建设", "#D97706", "#362511", "#FCD34D", False),
        ("低成本维护", "#0F8A6C", "#0F2F28", "#6EE7B7", False),
        ("基础工具", "#2B5CE6", "#172554", "#93C5FD", False),
        ("暂未启动", "#64748B", "#1E293B", "#CBD5E1", True),
        ("基础概念", None, "#1E293B", "#E2E8F0", False),
    ]
    lx0 = 964
    for i, (lt, bar, bg, fg, dashed) in enumerate(legend):
        lx = lx0 + i * 110
        dstr = ' stroke-dasharray="4,2"' if dashed else ""
        stroke = "#64748B" if not bar else bar
        new_lines.append(f'<rect x="{lx}" y="42" width="100" height="30" rx="15" fill="{bg}" stroke="{stroke}" stroke-width="1.2"{dstr}/>')
        if bar:
            new_lines.append(f'<circle cx="{lx+16}" cy="57" r="4" fill="{bar}"/>')
            tx = lx + 57
        else:
            tx = lx + 50
        new_lines.append(f'<text x="{tx}" y="61" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{fg}" text-anchor="middle">{lt}</text>')

    # Parse original body elements (skip root svg, defs, bg rect, old legend & old title before y=108)
    tree = ET.fromstring(raw)
    accent_map = {
        "#FDF2F0": ("#FDF2F0", "#F2B6AD", "#D9533F"),  # 重点投入: soft coral fill + coral left bar
        "#FEF7EB": ("#FFFFFF", "#DFE3EA", "#D97706"),  # 持续建设: pure white + amber left bar
        "#ECF7F4": ("#FFFFFF", "#DFE3EA", "#0F8A6C"),  # 低成本维护: pure white + teal left bar
        "#EEF2FF": ("#F8FAFC", "#DFE3EA", "#2B5CE6"),  # 基础公共工具: cool slate + indigo left bar
    }
    layer_colors = {
        "业务层": "#0F172A",
        "业务抽象层": "#2B5CE6",
        "基础架构层": "#0F8A6C",
    }

    for elem in tree:
        tag = elem.tag.split("}")[-1]
        if tag in ("defs",):
            continue
        # Skip old background rect & old legend/title (y < 105)
        y_attr = elem.attrib.get("y")
        if y_attr is not None:
            yv = float(y_attr)
            if yv < 105:
                continue
            elem.attrib["y"] = f"{yv + dy:.1f}"
        for k in ("y1", "y2", "cy"):
            if k in elem.attrib:
                elem.attrib[k] = f"{float(elem.attrib[k]) + dy:.1f}"

        if tag == "rect":
            fill = elem.attrib.get("fill", "").upper()
            w = float(elem.attrib.get("width", "0"))
            h = float(elem.attrib.get("height", "0"))
            x = float(elem.attrib.get("x", "0"))
            y = float(elem.attrib.get("y", "0"))

            # Upgrade outer layer containers to crisp neutral surfaces
            if w > 1500 and h > 200:
                elem.attrib["fill"] = "#F8FAFC"
                elem.attrib["stroke"] = "#CBD5E1"
                elem.attrib["stroke-width"] = "1.4"
                elem.attrib["rx"] = "10"
                new_lines.append(ET.tostring(elem, encoding="unicode"))
                continue

            # Upgrade module boxes to Left-Accent Design System style
            if fill in accent_map and h <= 40 and w <= 220:
                nf, ns, bar_c = accent_map[fill]
                elem.attrib["fill"] = nf
                elem.attrib["stroke"] = ns
                elem.attrib["stroke-width"] = "1.1"
                elem.attrib["rx"] = "4"
                new_lines.append(ET.tostring(elem, encoding="unicode"))
                new_lines.append(
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="4" height="{h:.1f}" rx="2" fill="{bar_c}"/>'
                )
                continue

            # Calm dashed future boxes
            if fill == "#F4F5F7":
                elem.attrib["fill"] = "#F8FAFC"
                elem.attrib["stroke"] = "#CBD5E1"
                new_lines.append(ET.tostring(elem, encoding="unicode"))
                continue

            new_lines.append(ET.tostring(elem, encoding="unicode"))

        elif tag == "text":
            txt_content = (elem.text or "").strip()
            if txt_content in layer_colors and float(elem.attrib.get("font-size", "0")) >= 13:
                tx = float(elem.attrib.get("x", "840"))
                ty = float(elem.attrib.get("y", "0"))
                lc = layer_colors[txt_content]
                new_lines.append(f'<rect x="{tx-66:.1f}" y="{ty-17:.1f}" width="132" height="24" rx="12" fill="{lc}"/>')
                elem.attrib["fill"] = "#FFFFFF"
                elem.attrib["font-size"] = "12.5"
                elem.attrib["font-family"] = FONT
                new_lines.append(ET.tostring(elem, encoding="unicode"))
                continue
            elem.attrib["font-family"] = FONT
            if elem.attrib.get("fill", "").upper() in ("#1F2329", "#000000"):
                elem.attrib["fill"] = "#111827"
            new_lines.append(ET.tostring(elem, encoding="unicode"))
        else:
            new_lines.append(ET.tostring(elem, encoding="unicode"))

    new_lines.append("</svg>")
    p.write_text("\n".join(new_lines), encoding="utf-8")
    validate_svg(p)
    print(f"UPGRADED #87 (Left-Accent DS) -> {p}")


def upgrade_85() -> None:
    p = SRC / "85-past-tristate-dense-panorama.svg"
    raw = p.read_text(encoding="utf-8")
    dy = 42  # room for dark executive header bar

    color_map = {
        # Muddy 2025 header colors -> crisp editorial Design System tokens
        "#6EB384": "#0F8A6C",
        "#6B9BD2": "#2B5CE6",
        "#E87A5D": "#D9533F",
        "#C9A42E": "#B87314",
        "#E0A82E": "#B87314",
        "#8B6BB8": "#6D4DC4",
        # Muddy pastel container tints -> clean neutral surfaces
        "#F4FBF6": "#F8FAFC",
        "#F6FBF8": "#F8FAFC",
        "#FAF8FD": "#F8FAFC",
        "#FBF9F8": "#F8FAFC",
        "#FBFBF6": "#F8FAFC",
        "#FCFBF5": "#F8FAFC",
        # Muted strokes -> sharp Design System hairline strokes
        "#C6B5DF": "#C9BAF2",
        "#D5C6E8": "#DFE3EA",
        "#4B6A88": "#2B5CE6",
        "#5B7FA6": "#6D4DC4",
        "#C9A461": "#B87314",
        "#1F2329": "#111827",
        "#4E5969": "#4B5563",
    }

    tree = ET.fromstring(raw)
    new_lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2400 1236" width="2400" height="1236">',
        '<rect x="0" y="0" width="2400" height="1236" rx="16" fill="#FAFAF9"/>',
        # Dark Slate Executive Header with 3-state border legend
        '<rect x="26" y="16" width="2350" height="72" rx="12" fill="#0F172A"/>',
        f'<text x="58" y="50" font-family="{FONT}" font-size="24" font-weight="700" fill="#FFFFFF">全域业务与技术演进全景图 · 高密度三态盘点版</text>',
        f'<text x="58" y="74" font-family="{FONT}" font-size="13" fill="#94A3B8">保留 100+ 细粒度模块与三态框线语义（与 #02 汇报降噪版互补）· 已升级为 Design System 现代克制色阶</text>',
        # Legend pills inside header
        '<rect x="1740" y="34" width="198" height="34" rx="17" fill="#1E293B" stroke="#60A5FA" stroke-width="1.8"/>',
        f'<text x="1839" y="56" font-family="{FONT}" font-size="12.5" font-weight="600" fill="#E0F2FE" text-anchor="middle">实线 · 2025 现状（持续建设）</text>',
        '<rect x="1958" y="34" width="190" height="34" rx="17" fill="#1E293B" stroke="#C4B5FD" stroke-width="1.8" stroke-dasharray="6,3"/>',
        f'<text x="2053" y="56" font-family="{FONT}" font-size="12.5" font-weight="600" fill="#EDE9FE" text-anchor="middle">虚线 · 2026 规划</text>',
        '<rect x="2168" y="34" width="184" height="34" rx="17" fill="#1E293B" stroke="#FCD34D" stroke-width="1.8" stroke-dasharray="3,3"/>',
        f'<text x="2260" y="56" font-family="{FONT}" font-size="12.5" font-weight="600" fill="#FEF3C7" text-anchor="middle">点线 · 2027 探索</text>',
    ]

    for elem in tree:
        tag = elem.tag.split("}")[-1]
        y_attr = elem.attrib.get("y")
        if y_attr is not None:
            yv = float(y_attr)
            if yv < 52:
                continue  # skip old bg rect & old top legend
            elem.attrib["y"] = f"{yv + dy:.1f}"
        for k in ("y1", "y2", "cy"):
            if k in elem.attrib:
                elem.attrib[k] = f"{float(elem.attrib[k]) + dy:.1f}"

        for attr in ("fill", "stroke"):
            val = elem.attrib.get(attr, "").upper()
            if val in color_map:
                elem.attrib[attr] = color_map[val]

        if tag == "text":
            elem.attrib["font-family"] = FONT
        new_lines.append(ET.tostring(elem, encoding="unicode"))

    new_lines.append("</svg>")
    p.write_text("\n".join(new_lines), encoding="utf-8")
    validate_svg(p)
    print(f"UPGRADED #85 (Design System v2) -> {p}")


def main():
    build_86()
    upgrade_87()
    upgrade_85()


if __name__ == "__main__":
    main()
