# -*- coding: utf-8 -*-
"""Centralized Design System palette for Feishu native-editable whiteboards.

Restrained editorial-product palette (no rainbow fills, no alpha/opacity,
no gradients/filters that degrade in Feishu's SVG parser).
"""

TOKENS = {
    # Surfaces & Neutrals
    "canvas": "#FAFAF9",       # Warm alabaster
    "surface": "#FFFFFF",      # Pure card surface
    "tint": "#F4F5F7",         # Subtle grouped surface
    "border": "#DFE3EA",       # Hairline border
    "border_strong": "#C4CBD7",
    "ink": "#111827",          # Primary text (neutral ink)
    "ink_secondary": "#4B5563",
    "ink_muted": "#6B7280",
    "ink_inverse": "#FFFFFF",
    "navy": "#0B1554",         # Deep strategic navy
    "slate": "#0F172A",        # Executive banner slate

    # Restrained Brand & Semantic Accents
    "indigo": {"fg": "#2B5CE6", "bg": "#EEF2FF", "border": "#B8C8FA", "ribbon": "#CBD7FD"},
    "teal":   {"fg": "#0F8A6C", "bg": "#ECF7F4", "border": "#9AD6C5", "ribbon": "#BEE5DA"},
    "coral":  {"fg": "#D9533F", "bg": "#FDF2F0", "border": "#F2B6AD", "ribbon": "#F7CDC7"},
    "amber":  {"fg": "#B87314", "bg": "#FEF7EB", "border": "#EED09D", "ribbon": "#F4DFBA"},
    "plum":   {"fg": "#6D4DC4", "bg": "#F3F0FC", "border": "#C9BAF2", "ribbon": "#DBD1F8"},
    "slate_a":{"fg": "#475569", "bg": "#F1F5F9", "border": "#CBD5E1", "ribbon": "#DCE3EC"},
}

FORBIDDEN_SVG_TAGS = ("filter", "clipPath", "mask", "pattern", "foreignObject", "script")

# 7th Style: Academic / Paper Figures (Okabe-Ito colorblind-safe + pure white canvas)
ACADEMIC_TOKENS = {
    "canvas": "#FFFFFF",
    "surface": "#FFFFFF",
    "tint": "#F8FAFC",
    "border": "#CBD5E1",
    "border_strong": "#334155",
    "ink": "#0F172A",
    "ink_secondary": "#334155",
    "ink_muted": "#64748B",
    "grid": "#E2E8F0",
    "axis": "#1E293B",
    "blue":      {"fg": "#0072B2", "bg": "#EFF6FF"},
    "vermilion": {"fg": "#D55E00", "bg": "#FFF7ED"},
    "green":     {"fg": "#009E73", "bg": "#ECFDF5"},
    "amber":     {"fg": "#E69F00", "bg": "#FEFCE8"},
    "purple":    {"fg": "#CC79A7", "bg": "#FDF2F8"},
    "sky":       {"fg": "#56B4E9", "bg": "#F0F9FF"},
    "gray":      {"fg": "#64748B", "bg": "#F1F5F9"},
}

# Big-Tech Lab Diagramming Palettes (Anthropic / Apple / DeepMind / OpenAI / Meta-PyTorch)
LAB_TOKENS = {
    "anthropic": {"bg": "#FAF7F2", "card": "#FFFFFF", "border": "#E3DBD0", "ink": "#1C1917", "muted": "#78716C", "accent": "#C96442", "tint": "#F5EAE4"},
    "apple":     {"bg": "#F5F5F7", "card": "#FFFFFF", "border": "#D2D2D7", "ink": "#1D1D1F", "muted": "#6E6E73", "accent": "#0071E3", "tint": "#E8F2FC"},
    "deepmind":  {"bg": "#F8FAFF", "card": "#FFFFFF", "border": "#CBD5E1", "ink": "#0F172A", "muted": "#475569", "enc": "#1A73E8", "dyn": "#7B61FF", "env": "#0D9488"},
    "openai":    {"bg": "#FFFFFF", "card": "#F9FAFB", "border": "#E5E7EB", "ink": "#111827", "muted": "#6B7280", "accent": "#10A37F", "tint": "#E7F6F2"},
    "meta":      {"bg": "#F6F8FC", "card": "#FFFFFF", "border": "#CBD5E1", "ink": "#0F172A", "muted": "#475569", "blue": "#0866FF", "orange": "#EE4C2C", "tint": "#EBF2FF"},
}

# Distilled Sketch Craft Tokens (safe pure-vector mode for Feishu/Lark + optional local fills)
SKETCH_TOKENS = {
    "paper": "#FCFBF7",
    "paper_border": "#DFD8C8",
    "offset_shadow": "#E4DEC9",
    "highlighter": "#FFE66D",
    "ink": "#2B2D42",
    "muted": "#5C6378",
    "feishu_safe": ["warm_paper_rect", "offset_shadow_rect", "highlighter_swipe_rect", "double_offset_outline"],
    "local_enhanced": ["dotgrid_pattern", "hachure_diagonal_fill", "wobble_filter"],
}

# Distilled Editorial Craft Tokens (Economist / FT inspired, 100% Feishu/Lark safe)
EDITORIAL_TOKENS = {
    "canvas": "#FFFFFF",
    "paper": "#FBF7EE",
    "top_rule": "#DC2626",       # 8px top editorial bar
    "top_rule_height": 8,
    "badge_bg": "#DC2626",       # solid category badge (e.g. DATA BRIEFING)
    "badge_ink": "#FFFFFF",
    "headline_rule": "#0F172A",  # 2px ink rule under headline/subtitle
    "headline_rule_width": 2,
    "gridline": "#DFE3EA",       # horizontal hairlines only, no vertical box borders
    "ink": "#0F172A",
    "muted": "#4B5563",
    "radius": 0,
}
