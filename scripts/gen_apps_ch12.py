# -*- coding: utf-8 -*-
"""Generate Chapter 12: Dedicated Diagramming App Styles (87-94).

Strictly Feishu native-editable SVGs:
- Only <rect>, <circle>, <ellipse>, <line>, <polyline>, <path>, <text>
- NO <filter>, <clipPath>, <mask>, <pattern>, <foreignObject>, <script>
- NO opacity / fill-opacity / stroke-opacity
- NO marker-end on lines with stroke-width > 4
- Uses restrained Design System palette from design_tokens.py (except #94 dark mode)
"""
import os
import sys
import xml.sax.saxutils as sx

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from design_tokens import TOKENS

OUT_DIR = os.path.join(ROOT, "sources")
FONT = 'font-family="Inter, -apple-system, BlinkMacSystemFont, PingFang SC, Microsoft YaHei, sans-serif"'


def esc(s):
    return sx.escape(str(s))


class SVG:
    def __init__(self, w, h, title, subtitle, dark=False):
        self.w = w
        self.h = h
        self.dark = dark
        bg = "#0F172A" if dark else TOKENS["canvas"]
        title_c = "#F8FAFC" if dark else TOKENS["ink"]
        sub_c = "#94A3B8" if dark else TOKENS["ink_secondary"]
        line_c = "#334155" if dark else TOKENS["border"]
        self.p = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">',
            "<defs>",
            self._marker("arr", "#475569"),
            self._marker("arr-ind", "#2B5CE6"),
            self._marker("arr-teal", "#0F8A6C"),
            self._marker("arr-coral", "#D9533F"),
            self._marker("arr-amber", "#B87314"),
            self._marker("arr-plum", "#6D4DC4"),
            self._marker("arr-dm-blue", "#60A5FA"),
            self._marker("arr-dm-green", "#34D399"),
            self._marker("arr-dm-amber", "#FBBF24"),
            self._marker("arr-dm-coral", "#F87171"),
            self._marker("arr-dm-violet", "#A78BFA"),
            self._marker("arr-dm-slate", "#94A3B8"),
            "</defs>",
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="{bg}"/>',
            f'<text x="36" y="42" {FONT} font-size="22" font-weight="700" fill="{title_c}">{esc(title)}</text>',
            f'<text x="36" y="66" {FONT} font-size="13" fill="{sub_c}">{esc(subtitle)}</text>',
            f'<line x1="36" y1="80" x2="{w - 36}" y2="80" stroke="{line_c}" stroke-width="1"/>',
        ]

    @staticmethod
    def _marker(mid, color):
        return (
            f'<marker id="{mid}" markerWidth="8" markerHeight="8" refX="7" refY="3.5" orient="auto">'
            f'<path d="M0 0.5 L7.5 3.5 L0 6.5 z" fill="{color}"/></marker>'
        )

    def rect(self, x, y, w, h, fill="#FFFFFF", stroke="#DFE3EA", sw=1.2, rx=8, dash=""):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        st = f'stroke="{stroke}" stroke-width="{sw}"' if stroke and stroke != "none" else 'stroke="none"'
        self.p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {st}{da}/>')

    def circle(self, cx, cy, r, fill="#FFFFFF", stroke="none", sw=1.2):
        st = f'stroke="{stroke}" stroke-width="{sw}"' if stroke and stroke != "none" else 'stroke="none"'
        self.p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" {st}/>')

    def line(self, x1, y1, x2, y2, stroke="#475569", sw=1.5, dash="", arrow=None):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        mk = f' marker-end="url(#{arrow})"' if arrow else ""
        self.p.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{da}{mk}/>'
        )

    def poly(self, pts, stroke="#475569", sw=1.5, dash="", arrow=None):
        pt_str = " ".join(f"{x},{y}" for x, y in pts)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        mk = f' marker-end="url(#{arrow})"' if arrow else ""
        self.p.append(
            f'<polyline points="{pt_str}" fill="none" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linejoin="round"{da}{mk}/>'
        )

    def path(self, d, fill="none", stroke="#475569", sw=1.5, dash="", arrow=None):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        mk = f' marker-end="url(#{arrow})"' if arrow else ""
        st = f'stroke="{stroke}" stroke-width="{sw}"' if stroke and stroke != "none" else 'stroke="none"'
        self.p.append(f'<path d="{d}" fill="{fill}" {st}{da}{mk}/>')

    def text(self, x, y, s, fs=12, color="#111827", anchor="start", bold=False, lh=1.35, mono=False):
        fw = ' font-weight="700"' if bold else ""
        ff = (
            'font-family="SF Mono, Menlo, Consolas, monospace"'
            if mono
            else FONT
        )
        lines = str(s).split("\n")
        step = fs * lh
        top = y - (len(lines) - 1) * step / 2
        for i, ln in enumerate(lines):
            self.p.append(
                f'<text x="{x}" y="{top + i * step:.1f}" text-anchor="{anchor}" '
                f'{ff} font-size="{fs}"{fw} fill="{color}">{esc(ln)}</text>'
            )

    def pill(self, x, y, w, h, label, bg="#EEF2FF", fg="#2B5CE6", stroke="none", fs=10, bold=True, rx=None):
        if rx is None:
            rx = h / 2
        self.rect(x, y, w, h, fill=bg, stroke=stroke, sw=1, rx=rx)
        self.text(x + w / 2, y + h / 2 + fs * 0.34, label, fs=fs, color=fg, anchor="middle", bold=bold)

    def tag_badge(self, x, y, label, bg="#F1F5F9", fg="#475569", fs=10, h=20):
        w = max(36, len(label) * fs * 0.62 + 16)
        self.pill(x, y, w, h, label, bg=bg, fg=fg, fs=fs, bold=True, rx=4)
        return w

    def save(self, name):
        self.p.append("</svg>")
        path = os.path.join(OUT_DIR, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(self.p))
        print(f"SAVED {name}")


# ==============================================================================
# #87 Eraser.io Cloud / K8s Service Mesh
# ==============================================================================
def build_87():
    g = SVG(
        1400, 800,
        "87 · Eraser.io Style — Production AWS EKS Service Mesh (us-west-2)",
        "Payment & Checkout Platform · Multi-AZ VPC, Istio mTLS STRICT sidecar mesh, managed data plane, and OpenTelemetry stack",
    )
    ind, teal, amb, sl = TOKENS["indigo"], TOKENS["teal"], TOKENS["amber"], TOKENS["slate_a"]

    # Style tag
    g.pill(1196, 26, 168, 26, "STYLE · ERASER.IO", bg=ind["bg"], fg=ind["fg"], stroke=ind["border"], fs=10.5)

    # Edge Layer (left column)
    g.rect(36, 108, 210, 490, fill="#FFFFFF", stroke=TOKENS["border_strong"], sw=1.2, rx=10, dash="5,4")
    g.pill(50, 96, 114, 22, "EDGE & INGRESS", bg=amb["bg"], fg=amb["fg"], stroke=amb["border"], fs=9.5)

    edge_nodes = [
        (54, 152, "Route 53", "GeoDNS + Health Check\nactive-active failover", "DNS"),
        (54, 294, "CloudFront + WAF", "TLS edge caching\nOWASP rule group", "CDN"),
        (54, 436, "Network Load Balancer", "TLS 1.3 termination\nCross-zone L4 proxy", "NLB"),
    ]
    for x, y, title, sub, icon in edge_nodes:
        g.rect(x, y, 174, 96, fill=amb["bg"], stroke=amb["border"], sw=1.3, rx=8)
        g.rect(x + 12, y + 12, 34, 22, fill=amb["fg"], stroke="none", rx=4)
        g.text(x + 29, y + 26.5, icon, fs=9, color="#FFFFFF", anchor="middle", bold=True)
        g.text(x + 54, y + 26.5, title, fs=12, color=TOKENS["ink"], bold=True)
        g.text(x + 14, y + 60, sub, fs=10.5, color=TOKENS["ink_secondary"], lh=1.35)

    g.line(141, 248, 141, 294, stroke=amb["fg"], sw=1.6, arrow="arr-amber")
    g.line(141, 390, 141, 436, stroke=amb["fg"], sw=1.6, arrow="arr-amber")

    # VPC container
    g.rect(278, 108, 760, 490, fill="#F8FAFC", stroke="#94A3B8", sw=1.4, rx=10, dash="6,4")
    g.pill(294, 96, 224, 22, "VPC  vpc-prod-usw2 · 10.20.0.0/16", bg="#FFFFFF", fg="#334155", stroke="#94A3B8", fs=9.5)

    # EKS Control Plane banner
    g.rect(298, 134, 720, 46, fill=TOKENS["slate"], stroke="none", rx=7)
    g.pill(310, 146, 74, 22, "CONTROL", bg="#2B5CE6", fg="#FFFFFF", fs=9)
    g.text(398, 161.5, "EKS 1.30 + Istiod Control Plane  ·  mTLS STRICT  ·  SPIFFE Identity  ·  Canary Traffic Shifting", fs=12, color="#FFFFFF", bold=True)

    # AZ dashed columns
    g.rect(298, 198, 350, 382, fill="#FFFFFF", stroke=TOKENS["border_strong"], sw=1.1, rx=8, dash="4,4")
    g.text(312, 217, "us-west-2a  (Private Subnet 10.20.10.0/24)", fs=10, color=TOKENS["ink_muted"], bold=True)
    g.rect(668, 198, 350, 382, fill="#FFFFFF", stroke=TOKENS["border_strong"], sw=1.1, rx=8, dash="4,4")
    g.text(682, 217, "us-west-2b  (Private Subnet 10.20.20.0/24)", fs=10, color=TOKENS["ink_muted"], bold=True)

    # Namespace ns-ingress (spans both AZs)
    g.rect(314, 232, 688, 86, fill="#FEFCE8", stroke=amb["border"], sw=1.1, rx=7, dash="3,3")
    g.pill(326, 240, 88, 18, "ns-ingress", bg=amb["bg"], fg=amb["fg"], stroke=amb["border"], fs=9)
    g.rect(328, 264, 304, 44, fill="#FFFFFF", stroke=amb["fg"], sw=1.3, rx=6)
    g.text(342, 283, "Envoy Ingress Gateway (AZ-2a)", fs=11.5, color=TOKENS["ink"], bold=True)
    g.text(342, 298.5, "JWT verify · Rate limit · TLS passthrough", fs=9.8, color=TOKENS["ink_muted"])
    g.rect(684, 264, 304, 44, fill="#FFFFFF", stroke=amb["fg"], sw=1.3, rx=6)
    g.text(698, 283, "Envoy Ingress Gateway (AZ-2b)", fs=11.5, color=TOKENS["ink"], bold=True)
    g.text(698, 298.5, "Active replica · Connection pooling", fs=9.8, color=TOKENS["ink_muted"])

    # Namespace ns-checkout (Sidecar Mesh spanning AZs)
    g.rect(314, 336, 688, 228, fill=ind["bg"], stroke=ind["border"], sw=1.1, rx=7, dash="3,3")
    g.pill(326, 344, 152, 18, "ns-checkout · Sidecar Mesh", bg="#FFFFFF", fg=ind["fg"], stroke=ind["border"], fs=9)

    # Three core microservices cards across center
    svcs = [
        (332, 388, 198, 134, "checkout-api", "Go 1.23 · 6 pods", "Cart validation\nIdempotency keys\nOrder creation", "API"),
        (562, 388, 194, 134, "pricing-svc", "Rust · 4 pods", "Promo evaluation\nTax calculation\nFX rate lookup", "PRC"),
        (788, 388, 198, 134, "payment-orch", "Go 1.23 · 4 pods", "PSP routing\n3DS orchestration\nRefund saga", "PAY"),
    ]
    for x, y, w, h, title, meta, desc, icon in svcs:
        g.rect(x, y, w, h, fill="#FFFFFF", stroke=ind["fg"], sw=1.4, rx=8)
        g.rect(x + 12, y + 12, 32, 20, fill=ind["fg"], stroke="none", rx=4)
        g.text(x + 28, y + 25.5, icon, fs=8.8, color="#FFFFFF", anchor="middle", bold=True)
        g.text(x + 52, y + 25.5, title, fs=12.5, color=TOKENS["ink"], bold=True)
        g.text(x + 14, y + 48, meta, fs=10, color=ind["fg"], bold=True)
        g.text(x + 14, y + 81, desc, fs=10.5, color=TOKENS["ink_secondary"], lh=1.35)
        # Envoy sidecar pill
        g.pill(x + w - 66, y + h - 26, 56, 18, "envoy", bg=ind["bg"], fg=ind["fg"], stroke=ind["border"], fs=8.8)

    # Connections inside mesh
    g.poly([(228, 484), (264, 484), (264, 286), (328, 286)], stroke=amb["fg"], sw=1.6, arrow="arr-amber")
    g.pill(232, 376, 62, 18, "TLS 1.3", bg="#FFFFFF", fg=amb["fg"], stroke=amb["border"], fs=8.5)

    g.line(431, 308, 431, 388, stroke=ind["fg"], sw=1.6, arrow="arr-ind")
    g.pill(390, 358, 82, 18, "gRPC / mTLS", bg="#FFFFFF", fg=ind["fg"], stroke=ind["border"], fs=8.5)
    g.line(836, 308, 836, 388, stroke=ind["fg"], sw=1.4, dash="4,3", arrow="arr-ind")

    g.line(530, 455, 562, 455, stroke=ind["fg"], sw=1.6, arrow="arr-ind")
    g.line(756, 455, 788, 455, stroke=ind["fg"], sw=1.6, arrow="arr-ind")
    g.pill(512, 530, 92, 18, "mTLS STRICT", bg="#FFFFFF", fg=ind["fg"], stroke=ind["border"], fs=8.5)
    g.pill(734, 530, 92, 18, "mTLS STRICT", bg="#FFFFFF", fg=ind["fg"], stroke=ind["border"], fs=8.5)

    # Istiod config sync lines
    g.line(431, 180, 431, 232, stroke="#64748B", sw=1.1, dash="3,3")
    g.line(836, 180, 836, 232, stroke="#64748B", sw=1.1, dash="3,3")
    g.pill(562, 198, 128, 18, "xDS config push", bg="#FFFFFF", fg="#475569", stroke=TOKENS["border"], fs=8.8)

    # Managed Data Plane (right column)
    g.rect(1072, 108, 292, 490, fill="#FFFFFF", stroke=teal["border"], sw=1.3, rx=10, dash="5,4")
    g.pill(1088, 96, 152, 22, "MANAGED DATA PLANE", bg=teal["bg"], fg=teal["fg"], stroke=teal["border"], fs=9.5)

    stores = [
        (1092, 146, "Aurora PostgreSQL 16", "Writer (az-2a) · Reader (az-2b)\nOrders & ledger ACID state", "SQL"),
        (1092, 258, "ElastiCache Redis Cluster", "3 shards · Multi-AZ\nIdempotency & rate quotas", "KV"),
        (1092, 370, "MSK Kafka Cluster", "3 brokers · TLS + IAM auth\npayment.authorized / settled", "BUS"),
        (1092, 482, "Secrets Manager & KMS", "Envelope encryption\nAuto-rotated DB credentials", "KMS"),
    ]
    for x, y, title, sub, icon in stores:
        g.rect(x, y, 252, 92, fill=teal["bg"], stroke=teal["border"], sw=1.3, rx=8)
        g.rect(x + 12, y + 12, 36, 22, fill=teal["fg"], stroke="none", rx=4)
        g.text(x + 30, y + 26.5, icon, fs=9, color="#FFFFFF", anchor="middle", bold=True)
        g.text(x + 56, y + 26.5, title, fs=12, color=TOKENS["ink"], bold=True)
        g.text(x + 14, y + 58, sub, fs=10.5, color=TOKENS["ink_secondary"], lh=1.35)

    # Service -> Data Plane orthogonal arrows
    g.poly([(986, 412), (1050, 412), (1050, 192), (1092, 192)], stroke=teal["fg"], sw=1.5, arrow="arr-teal")
    g.pill(1012, 290, 68, 18, "SQL/TLS", bg="#FFFFFF", fg=teal["fg"], stroke=teal["border"], fs=8.5)
    g.poly([(986, 434), (1060, 434), (1060, 304), (1092, 304)], stroke=teal["fg"], sw=1.5, arrow="arr-teal")
    g.line(986, 456, 1092, 416, stroke=teal["fg"], sw=1.5, arrow="arr-teal")
    g.pill(1002, 434, 80, 18, "Async Event", bg="#FFFFFF", fg=teal["fg"], stroke=teal["border"], fs=8.5)
    g.poly([(986, 488), (1048, 488), (1048, 528), (1092, 528)], stroke="#64748B", sw=1.2, dash="4,3", arrow="arr")

    # Observability Strip (bottom)
    g.rect(36, 626, 1328, 138, fill=sl["bg"], stroke=sl["border"], sw=1.3, rx=10)
    g.pill(52, 614, 158, 22, "OBSERVABILITY PIPELINE", bg="#FFFFFF", fg=sl["fg"], stroke=sl["border"], fs=9.5)

    obs = [
        (60, 656, 208, 82, "OTel Collector", "DaemonSet + Gateway\nTail-based sampling 10%", "#334155"),
        (332, 656, 198, 82, "Prometheus", "Red/Gold metrics\nSLI burn-rate rules", "#B87314"),
        (586, 656, 198, 82, "Tempo (Traces)", "Distributed spans\nCross-mesh waterfall", "#2B5CE6"),
        (840, 656, 198, 82, "Loki (Logs)", "Structured JSON logs\nTraceID correlation", "#0F8A6C"),
        (1106, 656, 234, 82, "Grafana Unified UI", "Golden signals · P99 SLA\nPagerDuty alert routing", "#0F172A"),
    ]
    for x, y, w, h, title, sub, acc in obs:
        g.rect(x, y, w, h, fill="#FFFFFF", stroke=sl["border"], sw=1.2, rx=7)
        g.rect(x, y, 5, h, fill=acc, stroke="none", rx=2)
        g.text(x + 16, y + 28, title, fs=12.5, color=TOKENS["ink"], bold=True)
        g.text(x + 16, y + 56, sub, fs=10.5, color=TOKENS["ink_secondary"], lh=1.35)

    g.line(268, 697, 332, 697, stroke=sl["fg"], sw=1.5, arrow="arr")
    g.poly([(268, 697), (300, 697), (300, 646), (685, 646), (685, 656)], stroke=sl["fg"], sw=1.3, arrow="arr")
    g.poly([(300, 646), (939, 646), (939, 656)], stroke=sl["fg"], sw=1.3, arrow="arr")
    g.line(1038, 697, 1106, 697, stroke=sl["fg"], sw=1.5, arrow="arr")
    g.line(658, 564, 658, 626, stroke="#64748B", sw=1.4, dash="4,3", arrow="arr")
    g.pill(670, 586, 128, 20, "OTLP gRPC :4317", bg="#FFFFFF", fg="#475569", stroke=TOKENS["border"], fs=9.5)

    g.save("87-app-eraser-cloud-k8s-mesh.svg")


# ==============================================================================
# #88 ByteByteGo Distributed Rate-Limiter & Multi-Tier Cache
# ==============================================================================
def build_88():
    g = SVG(
        1400, 800,
        "88 · ByteByteGo Style — Distributed Rate-Limiter & Multi-Tier Cache",
        "High-QPS API Protection (500K QPS peak) · GET /v2/catalog/item/{id} · Hot-path read flow, 429 guard, CDC invalidation",
    )
    ind, teal, amb, cor, plum, sl = (
        TOKENS["indigo"], TOKENS["teal"], TOKENS["amber"], TOKENS["coral"], TOKENS["plum"], TOKENS["slate_a"]
    )
    g.pill(1182, 26, 182, 26, "STYLE · BYTEBYTEGO", bg=ind["bg"], fg=ind["fg"], stroke=ind["border"], fs=10.5)

    # Main pipeline boxes
    steps = [
        (36, 178, 134, 152, None, "Client Traffic", "500K QPS peak\nMobile & Web\nTLS HTTP/3", sl["bg"], sl["border"], sl["fg"]),
        (206, 178, 148, 152, "1", "CDN Edge Cache", "Hit: 68%\nTTL: 60s\n~160K QPS pass", amb["bg"], amb["border"], amb["fg"]),
        (390, 178, 168, 152, "2", "API Gateway +\nToken Bucket", "Redis Lua window\nPer-tenant quota\nBurst allowance 2×", ind["bg"], ind["border"], ind["fg"]),
        (594, 178, 152, 152, "3", "L1 In-Process\nCache", "Caffeine / Ristretto\n512 MB · TTL 5s\nHit 22% · ~0.05ms", teal["bg"], teal["border"], teal["fg"]),
        (782, 178, 156, 152, "4", "L2 Distributed\nCache", "Redis Cluster 32sh\nConsistent hashing\nHit 8.5% · ~1.2ms", teal["bg"], teal["border"], teal["fg"]),
        (974, 178, 148, 152, "5", "Singleflight\nCoalescer", "Mutex per hot key\nDedup stampede\nMax 1 DB flight", plum["bg"], plum["border"], plum["fg"]),
        (1158, 178, 206, 152, "6", "Origin Service +\nRead Replica", "Postgres / MySQL\n1.5% miss = 7.5K QPS\nLatency ~18ms P95", "#FFFFFF", TOKENS["navy"], TOKENS["navy"]),
    ]
    for x, y, w, h, num, title, sub, bg, br, acc in steps:
        g.rect(x, y, w, h, fill=bg, stroke=br, sw=1.5, rx=10)
        g.rect(x, y, w, 6, fill=acc, stroke="none", rx=2)
        if num:
            g.circle(x + 22, y + 26, 13, fill=acc, stroke="#FFFFFF", sw=1.5)
            g.text(x + 22, y + 30.5, num, fs=12, color="#FFFFFF", anchor="middle", bold=True)
            g.text(x + w / 2 + 8, y + 48, title, fs=12, color=TOKENS["ink"], anchor="middle", bold=True, lh=1.2)
        else:
            g.text(x + w / 2, y + 46, title, fs=12.5, color=TOKENS["ink"], anchor="middle", bold=True)
        g.text(x + w / 2, y + 106, sub, fs=10.5, color=TOKENS["ink_secondary"], anchor="middle", lh=1.4)

    # Hot-path arrows
    arrow_xs = [(170, 206), (354, 390), (558, 594), (746, 782), (938, 974), (1122, 1158)]
    labels = ["500K", "160K", "158K", "50K", "7.5K", "7.5K"]
    for (x1, x2), lbl in zip(arrow_xs, labels):
        g.line(x1, 254, x2, 254, stroke=TOKENS["ink"], sw=2.1, arrow="arr")
        g.pill((x1 + x2) / 2 - 20, 224, 40, 18, lbl, bg="#FFFFFF", fg=TOKENS["ink"], stroke=TOKENS["border"], fs=8.8)

    # Rejection branch from ② API Gateway
    g.line(474, 330, 474, 390, stroke=cor["fg"], sw=1.8, arrow="arr-coral")
    g.rect(384, 394, 180, 74, fill=cor["bg"], stroke=cor["fg"], sw=1.5, rx=8)
    g.text(474, 418, "429 Too Many Requests", fs=12, color=cor["fg"], anchor="middle", bold=True)
    g.text(474, 439, "Retry-After: 2s header", fs=10.5, color=TOKENS["ink_secondary"], anchor="middle")
    g.text(474, 456, "Quota drop ~1.2% peak spikes", fs=9.8, color=TOKENS["ink_muted"], anchor="middle")

    # Guardrail chips beside step 4/5
    g.rect(594, 394, 152, 74, fill=ind["bg"], stroke=ind["border"], sw=1.2, rx=8)
    g.text(670, 418, "Bloom Filter Guard", fs=11.5, color=ind["fg"], anchor="middle", bold=True)
    g.text(670, 441, "Blocks invalid IDs\nStops cache penetration", fs=9.8, color=TOKENS["ink_secondary"], anchor="middle", lh=1.35)
    g.line(670, 394, 670, 330, stroke=ind["fg"], sw=1.3, dash="4,3", arrow="arr-ind")

    g.rect(782, 394, 156, 74, fill=amb["bg"], stroke=amb["border"], sw=1.2, rx=8)
    g.text(860, 418, "Circuit Breaker", fs=11.5, color=amb["fg"], anchor="middle", bold=True)
    g.text(860, 441, "Open on DB error > 5%\nServes stale L2 fallback", fs=9.8, color=TOKENS["ink_secondary"], anchor="middle", lh=1.35)
    g.line(860, 394, 860, 330, stroke=amb["fg"], sw=1.3, dash="4,3", arrow="arr-amber")

    # Bottom Async Write / Invalidation Row
    g.rect(36, 514, 880, 240, fill="#FFFFFF", stroke=TOKENS["border_strong"], sw=1.2, rx=10)
    g.pill(54, 502, 224, 22, "ASYNC WRITE & CACHE INVALIDATION", bg=amb["bg"], fg=amb["fg"], stroke=amb["border"], fs=9.5)

    cdc_nodes = [
        (60, 558, 178, 86, "Primary DB Write", "Update item row\nEmit WAL / binlog"),
        (280, 558, 178, 86, "CDC (Debezium)", "Zero app dual-write\nOrdered offset stream"),
        (500, 558, 170, 86, "Kafka Topic", "catalog.item.updated\n12 partitions by id"),
        (712, 558, 180, 86, "Cache Invalidator", "Pub/Sub L1 EVICT\n+ Redis DEL + Warm"),
    ]
    for x, y, w, h, title, sub in cdc_nodes:
        g.rect(x, y, w, h, fill=amb["bg"], stroke=amb["border"], sw=1.3, rx=8)
        g.text(x + w / 2, y + 30, title, fs=12, color=TOKENS["ink"], anchor="middle", bold=True)
        g.text(x + w / 2, y + 60, sub, fs=10.5, color=TOKENS["ink_secondary"], anchor="middle", lh=1.35)

    g.line(238, 601, 280, 601, stroke=amb["fg"], sw=1.6, dash="5,3", arrow="arr-amber")
    g.line(458, 601, 500, 601, stroke=amb["fg"], sw=1.6, dash="5,3", arrow="arr-amber")
    g.line(670, 601, 712, 601, stroke=amb["fg"], sw=1.6, dash="5,3", arrow="arr-amber")
    # Invalidation back-arrows up to L1/L2
    g.poly([(802, 558), (802, 488), (696, 488), (696, 330)], stroke=amb["fg"], sw=1.4, dash="5,3", arrow="arr-amber")
    g.poly([(802, 558), (802, 488), (898, 488), (898, 330)], stroke=amb["fg"], sw=1.4, dash="5,3", arrow="arr-amber")
    g.pill(696, 478, 146, 18, "Broadcast L1 Evict / L2 DEL", bg="#FFFFFF", fg=amb["fg"], stroke=amb["border"], fs=8.8)

    g.rect(60, 668, 832, 64, fill=TOKENS["tint"], stroke=TOKENS["border"], sw=1, rx=7)
    g.text(
        80, 695,
        "Consistency Strategy:  Cache-Aside + Delayed Double-Delete via CDC guarantees eventual consistency < 250ms P99.",
        fs=11.5, color=TOKENS["ink"], bold=True
    )
    g.text(
        80, 716,
        "Hot-key Protection:  TTL jitter (±15%) prevents avalanche; logical expiration avoids synchronous cold misses on viral items.",
        fs=11, color=TOKENS["ink_secondary"]
    )

    # Right-side Editorial Summary Callout: Hit-Rate Funnel & Latency Budget
    g.rect(942, 514, 422, 240, fill="#FFFFFF", stroke=TOKENS["navy"], sw=1.4, rx=10)
    g.rect(942, 514, 422, 34, fill=TOKENS["navy"], stroke="none", rx=8)
    g.rect(942, 534, 422, 14, fill=TOKENS["navy"], stroke="none")
    g.text(962, 536, "Traffic Funnel & Latency Budget", fs=12.5, color="#FFFFFF", bold=True)

    bars = [
        ("CDN Edge (68% hit)", 340, "500K → 160K QPS", amb["fg"]),
        ("L1 In-Process (22% hit)", 200, "158K → 50K QPS", teal["fg"]),
        ("L2 Redis (8.5% hit)", 110, "50K → 7.5K QPS", ind["fg"]),
        ("Origin DB (1.5% miss)", 32, "7.5K QPS · ~18ms", cor["fg"]),
    ]
    for i, (lbl, bw, val, col) in enumerate(bars):
        by = 572 + i * 42
        g.text(962, by, lbl, fs=10.5, color=TOKENS["ink"], bold=True)
        g.text(1344, by, val, fs=10, color=TOKENS["ink_secondary"], anchor="end")
        g.rect(962, by + 7, 382, 14, fill="#F1F5F9", stroke="none", rx=4)
        g.rect(962, by + 7, bw, 14, fill=col, stroke="none", rx=4)

    g.text(962, 742, "Effective Blended Read Latency: 0.41ms  ·  DB Load Reduced: 98.5%", fs=10.5, color=teal["fg"], bold=True)

    # Pipeline timeline note
    g.text(36, 128, "Hot Read Path (sync, numbered ①–⑥)  ·  Dashed amber = async invalidation  ·  Coral = rate-limit shed", fs=12, color=TOKENS["ink_muted"])
    g.save("88-app-bytebytego-ratelimit-cache.svg")


# ==============================================================================
# #89 Event Storming Sticky-Note Wall
# ==============================================================================
def build_89():
    g = SVG(
        1400, 800,
        "89 · Event Storming Sticky-Note Wall — SaaS Subscription Checkout & Fulfillment",
        "Strict left → right domain timeline · Canonical color grammar (Command / Aggregate / Event / Policy / Read Model / Hotspot)",
    )
    ind, teal, amb, cor, plum = TOKENS["indigo"], TOKENS["teal"], TOKENS["amber"], TOKENS["coral"], TOKENS["plum"]
    g.pill(1160, 26, 204, 26, "STYLE · EVENT STORMING", bg=cor["bg"], fg=cor["fg"], stroke=cor["border"], fs=10.5)

    # Phase headers + subtle vertical dividers
    phases = [
        (36, 326, "PHASE 1 · Trial & Cart"),
        (376, 326, "PHASE 2 · Payment & Capture"),
        (716, 326, "PHASE 3 · Provisioning"),
        (1056, 308, "PHASE 4 · Renewal & Dunning"),
    ]
    for i, (px, pw, title) in enumerate(phases):
        g.rect(px, 102, pw, 34, fill=TOKENS["slate"], stroke="none", rx=6)
        g.text(px + pw / 2, 123.5, title, fs=12, color="#FFFFFF", anchor="middle", bold=True)
        if i > 0:
            g.line(px - 7, 102, px - 7, 680, stroke=TOKENS["border_strong"], sw=1.2, dash="5,5")

    # Timeline arrow across top
    g.line(36, 152, 1364, 152, stroke="#94A3B8", sw=1.6, arrow="arr")
    g.pill(630, 142, 140, 20, "TIMELINE  →", bg="#FFFFFF", fg=TOKENS["ink_muted"], stroke=TOKENS["border"], fs=9.5)

    def sticky(x, y, w, h, kind, title, sub=""):
        styles = {
            "cmd": (ind["bg"], ind["border"], ind["fg"], "CMD"),
            "agg": (amb["bg"], amb["border"], amb["fg"], "AGG"),
            "evt": (cor["bg"], cor["border"], cor["fg"], "EVT"),
            "pol": (plum["bg"], plum["border"], plum["fg"], "POLICY"),
            "rm":  (teal["bg"], teal["border"], teal["fg"], "READ"),
            "hot": ("#FEE2E2", "#DC2626", "#991B1B", "HOTSPOT"),
        }
        bg, br, acc, badge = styles[kind]
        g.rect(x, y, w, h, fill=bg, stroke=br, sw=1.3, rx=4)
        g.rect(x, y, w, 5, fill=acc, stroke="none", rx=2)
        g.text(x + 10, y + 20, badge, fs=8.5, color=acc, bold=True)
        g.text(x + 10, y + 40, title, fs=12, color=TOKENS["ink"], bold=True, lh=1.25)
        if sub:
            g.text(x + 10, y + 68, sub, fs=10, color=TOKENS["ink_secondary"], lh=1.3)

    # Phase 1: Trial & Cart
    sticky(52, 182, 136, 94, "rm", "Pricing Matrix", "Tier table & seat\nannual discounts")
    sticky(210, 182, 136, 94, "cmd", "SelectPlan", "Actor: Buyer\nseatCount, cycle")
    sticky(130, 314, 144, 96, "agg", "Subscription", "Guards seat limits\n& active status")
    sticky(52, 448, 136, 96, "evt", "PlanSelected", "plan_id locked\nfor checkout")
    sticky(210, 448, 136, 96, "evt", "PromoApplied", "20% annual code\nvalidated")
    g.line(188, 229, 210, 229, stroke=TOKENS["ink_muted"], sw=1.4, arrow="arr")
    g.line(240, 276, 220, 314, stroke=ind["fg"], sw=1.4, arrow="arr-ind")
    g.line(180, 410, 128, 448, stroke=cor["fg"], sw=1.4, arrow="arr-coral")
    g.line(224, 410, 268, 448, stroke=cor["fg"], sw=1.4, arrow="arr-coral")

    # Phase 2: Payment & Capture
    sticky(392, 182, 140, 94, "cmd", "SubmitPayment", "Actor: Buyer\ntoken + billing zip")
    sticky(548, 182, 138, 94, "agg", "PaymentIntent", "Idempotent charge\nPSP state machine")
    sticky(392, 314, 140, 96, "evt", "CardAuthorized", "Hold placed on\ncard network")
    sticky(548, 314, 138, 96, "hot", "3DS Timeout\nWindow?", "Retry vs cancel\nUX after 180s?")
    sticky(466, 450, 148, 94, "evt", "InvoicePaid", "Funds captured\nReceipt generated")
    g.line(346, 496, 392, 232, stroke=TOKENS["ink_muted"], sw=1.2, dash="4,3", arrow="arr")
    g.line(532, 229, 548, 229, stroke=ind["fg"], sw=1.4, arrow="arr-ind")
    g.line(588, 276, 470, 314, stroke=cor["fg"], sw=1.4, arrow="arr-coral")
    g.line(462, 410, 520, 450, stroke=cor["fg"], sw=1.4, arrow="arr-coral")
    g.line(548, 362, 532, 362, stroke="#DC2626", sw=1.3, dash="3,2")

    # Phase 3: Provisioning
    sticky(732, 182, 294, 86, "pol", "Whenever InvoicePaid → Provision", "Automated reactive policy · Retry with backoff\nEmits ActivateSeats command immediately")
    sticky(732, 304, 138, 96, "cmd", "ActivateSeats", "System actor\ntenant_id, tier")
    sticky(888, 304, 138, 96, "agg", "TenantWorkspace", "Quotas, SSO flags\nRBAC seed roles")
    sticky(732, 444, 138, 100, "evt", "Workspace\nActivated", "Live URL ready\nAPI keys issued")
    sticky(888, 444, 138, 100, "evt", "WelcomeEmail\nQueued", "Onboarding link\nAdmin checklist")
    g.poly([(614, 497), (702, 497), (702, 225), (732, 225)], stroke=plum["fg"], sw=1.5, arrow="arr-plum")
    g.line(801, 268, 801, 304, stroke=ind["fg"], sw=1.4, arrow="arr-ind")
    g.line(870, 352, 888, 352, stroke=ind["fg"], sw=1.4, arrow="arr-ind")
    g.line(926, 400, 816, 444, stroke=cor["fg"], sw=1.4, arrow="arr-coral")
    g.line(957, 400, 957, 444, stroke=cor["fg"], sw=1.4, arrow="arr-coral")

    # Phase 4: Renewal & Dunning
    sticky(1070, 182, 280, 86, "pol", "T-7d Before Expiry → Notify", "Scheduled reminder policy\nTriggers upcoming renewal preview")
    sticky(1070, 304, 132, 96, "evt", "RenewalFailed", "Card expired or\ninsufficient funds")
    sticky(1218, 304, 132, 96, "cmd", "StartDunning\nRetry", "Day 1 / 3 / 7\nSmart card update")
    sticky(1070, 444, 132, 100, "evt", "GracePeriod\nStarted", "14d read-only\nwarning banner")
    sticky(1218, 444, 132, 100, "rm", "Churn Risk\nDashboard", "CSM rescue list\nMRR at risk")
    g.line(1136, 268, 1136, 304, stroke=cor["fg"], sw=1.3, dash="4,3", arrow="arr-coral")
    g.line(1202, 352, 1218, 352, stroke=ind["fg"], sw=1.4, arrow="arr-ind")
    g.line(1284, 400, 1160, 444, stroke=cor["fg"], sw=1.4, arrow="arr-coral")
    g.line(1202, 494, 1218, 494, stroke=teal["fg"], sw=1.4, arrow="arr-teal")

    # Workshop metrics callout bar
    g.rect(36, 580, 1328, 72, fill="#FFFFFF", stroke=TOKENS["border"], sw=1.2, rx=8)
    stats = [
        ("Domain Events", "8 past-tense facts", cor["fg"]),
        ("Commands", "4 triggers (3 user / 1 sys)", ind["fg"]),
        ("Aggregates", "3 consistency boundaries", amb["fg"]),
        ("Policies", "2 reactive automations", plum["fg"]),
        ("Read Models", "2 decision views", teal["fg"]),
        ("Open Hotspots", "1 blocking Q (3DS retry)", "#DC2626"),
    ]
    for i, (k, v, c) in enumerate(stats):
        sx_x = 56 + i * 218
        g.rect(sx_x, 598, 4, 36, fill=c, stroke="none", rx=2)
        g.text(sx_x + 14, 612, k, fs=11, color=TOKENS["ink"], bold=True)
        g.text(sx_x + 14, 629, v, fs=10, color=TOKENS["ink_muted"])

    # Legend bar at bottom
    g.rect(36, 686, 1328, 74, fill=TOKENS["tint"], stroke=TOKENS["border"], sw=1.2, rx=8)
    g.text(56, 712, "EVENT STORMING GRAMMAR:", fs=10.5, color=TOKENS["ink"], bold=True)
    leg = [
        ("Command (User/Sys)", ind["bg"], ind["border"], ind["fg"]),
        ("Aggregate (Boundary)", amb["bg"], amb["border"], amb["fg"]),
        ("Domain Event (Fact)", cor["bg"], cor["border"], cor["fg"]),
        ("Policy (Whenever X→Y)", plum["bg"], plum["border"], plum["fg"]),
        ("Read Model (View)", teal["bg"], teal["border"], teal["fg"]),
        ("Hotspot (Risk / Q)", "#FEE2E2", "#DC2626", "#991B1B"),
    ]
    for i, (lbl, bg, br, fg) in enumerate(leg):
        lx = 56 + i * 214
        g.rect(lx, 724, 18, 18, fill=bg, stroke=br, sw=1.3, rx=3)
        g.rect(lx, 724, 18, 4, fill=fg, stroke="none", rx=1)
        g.text(lx + 26, 737, lbl, fs=10.5, color=TOKENS["ink_secondary"])
    g.save("89-app-event-storming-wall.svg")


# ==============================================================================
# #90 Whimsical User Flow + Low-Fi Wireframe
# ==============================================================================
def build_90():
    g = SVG(
        1400, 820,
        "90 · Whimsical Style — User Flow + Low-Fi Wireframe (Self-Serve Onboarding)",
        "Dual-panel product spec: decision-branch user flow (top) linked directly to annotated low-fi skeleton wireframes (bottom)",
    )
    ind, teal, amb, sl = TOKENS["indigo"], TOKENS["teal"], TOKENS["amber"], TOKENS["slate_a"]
    g.pill(1192, 26, 172, 26, "STYLE · WHIMSICAL", bg=ind["bg"], fg=ind["fg"], stroke=ind["border"], fs=10.5)

    # Top panel: User Flow
    g.rect(36, 98, 1328, 252, fill="#FFFFFF", stroke=TOKENS["border"], sw=1.2, rx=10)
    g.pill(54, 110, 128, 22, "PART A · USER FLOW", bg=ind["bg"], fg=ind["fg"], stroke=ind["border"], fs=9.5)

    # Rounded pills
    def flow_pill(x, y, w, h, label, bg=ind["bg"], br=ind["border"], fg=ind["fg"]):
        g.rect(x, y, w, h, fill=bg, stroke=br, sw=1.4, rx=h / 2)
        g.text(x + w / 2, y + h / 2 + 4, label, fs=11.5, color=fg, anchor="middle", bold=True)

    def diamond(cx, cy, rw, rh, label):
        pts = f"{cx},{cy - rh} {cx + rw},{cy} {cx},{cy + rh} {cx - rw},{cy}"
        g.p.append(f'<polygon points="{pts}" fill="{amb["bg"]}" stroke="{amb["fg"]}" stroke-width="1.4"/>')
        g.text(cx, cy + 4, label, fs=10.5, color=amb["fg"], anchor="middle", bold=True, lh=1.2)

    flow_pill(58, 198, 146, 48, "Marketing CTA\nEntry", bg=sl["bg"], br=sl["border"], fg=sl["fg"])
    flow_pill(242, 198, 148, 48, "Signup Screen\n(Frame 1)", bg=ind["bg"], br=ind["fg"], fg=ind["fg"])
    diamond(486, 222, 62, 42, "Email\nVerified?")
    flow_pill(426, 290, 120, 36, "Resend Link", bg=TOKENS["coral"]["bg"], br=TOKENS["coral"]["border"], fg=TOKENS["coral"]["fg"])
    flow_pill(598, 198, 146, 48, "Plan Picker\n(Frame 2)", bg=ind["bg"], br=ind["fg"], fg=ind["fg"])
    diamond(844, 222, 62, 42, "Free vs\nPro?")
    flow_pill(960, 152, 166, 46, "Empty Workspace\n+ Checklist (F3)", bg=teal["bg"], br=teal["fg"], fg=teal["fg"])
    flow_pill(960, 248, 166, 46, "Stripe Checkout\n(14-Day Trial)", bg=TOKENS["plum"]["bg"], br=TOKENS["plum"]["fg"], fg=TOKENS["plum"]["fg"])
    flow_pill(1176, 200, 164, 48, "Activated\nTeam Hub", bg=teal["fg"], br="none", fg="#FFFFFF")

    g.line(204, 222, 242, 222, stroke=TOKENS["ink_muted"], sw=1.5, arrow="arr")
    g.line(390, 222, 424, 222, stroke=TOKENS["ink_muted"], sw=1.5, arrow="arr")
    g.line(486, 264, 486, 290, stroke=TOKENS["coral"]["fg"], sw=1.4, arrow="arr-coral")
    g.text(500, 279, "No", fs=9.5, color=TOKENS["coral"]["fg"], bold=True)
    g.poly([(426, 308), (316, 308), (316, 246)], stroke=TOKENS["coral"]["fg"], sw=1.3, dash="4,3", arrow="arr-coral")
    g.line(548, 222, 598, 222, stroke=teal["fg"], sw=1.5, arrow="arr-teal")
    g.text(566, 212, "Yes", fs=9.5, color=teal["fg"], bold=True)
    g.line(744, 222, 782, 222, stroke=TOKENS["ink_muted"], sw=1.5, arrow="arr")
    g.poly([(844, 180), (844, 175), (960, 175)], stroke=teal["fg"], sw=1.5, arrow="arr-teal")
    g.text(874, 168, "Free", fs=9.5, color=teal["fg"], bold=True)
    g.poly([(844, 264), (844, 271), (960, 271)], stroke=TOKENS["plum"]["fg"], sw=1.5, arrow="arr-plum")
    g.text(874, 286, "Pro", fs=9.5, color=TOKENS["plum"]["fg"], bold=True)
    g.poly([(1126, 175), (1152, 175), (1152, 216), (1176, 216)], stroke=teal["fg"], sw=1.5, arrow="arr-teal")
    g.poly([(1126, 271), (1152, 271), (1152, 232), (1176, 232)], stroke=TOKENS["plum"]["fg"], sw=1.5, arrow="arr-plum")

    # Bottom panel: 3 Low-Fi Wireframe Frames
    g.rect(36, 384, 1328, 404, fill=TOKENS["tint"], stroke=TOKENS["border"], sw=1.2, rx=10)
    g.pill(54, 396, 198, 22, "PART B · LOW-FI WIREFRAMES", bg="#FFFFFF", fg=TOKENS["ink_secondary"], stroke=TOKENS["border"], fs=9.5)

    # Dashed callout links from flow to frames
    g.line(316, 246, 244, 428, stroke=ind["border"], sw=1.3, dash="4,4")
    g.line(671, 246, 700, 428, stroke=ind["border"], sw=1.3, dash="4,4")
    g.line(1043, 198, 1146, 428, stroke=teal["border"], sw=1.3, dash="4,4")

    # Helper for browser/device frame chrome
    def frame_chrome(x, y, w, h, label):
        g.rect(x, y, w, h, fill="#FFFFFF", stroke=TOKENS["border_strong"], sw=1.5, rx=10)
        g.rect(x, y, w, 28, fill="#F1F5F9", stroke="none", rx=9)
        g.rect(x, y + 18, w, 10, fill="#F1F5F9", stroke="none")
        g.line(x, y + 28, x + w, y + 28, stroke=TOKENS["border"], sw=1)
        for i, col in enumerate(["#FCA5A5", "#FCD34D", "#6EE7B7"]):
            g.circle(x + 16 + i * 14, y + 14, 4, fill=col)
        g.text(x + w / 2, y + 18, label, fs=10, color=TOKENS["ink_muted"], anchor="middle", bold=True)

    # Frame 1: Create Workspace
    fx1, fy, fw, fh = 64, 428, 368, 336
    frame_chrome(fx1, fy, fw, fh, "Frame 1 · Create Workspace")
    # Stepper dots 1/3
    for i in range(3):
        c = ind["fg"] if i == 0 else "#CBD5E1"
        g.circle(fx1 + 164 + i * 20, fy + 52, 5, fill=c)
    g.text(fx1 + fw / 2, fy + 76, "Set up your team workspace", fs=13, color=TOKENS["ink"], anchor="middle", bold=True)
    # Input 1
    g.text(fx1 + 36, fy + 104, "Workspace Name", fs=10, color=TOKENS["ink_secondary"], bold=True)
    g.rect(fx1 + 36, fy + 112, 296, 32, fill="#F8FAFC", stroke=TOKENS["border_strong"], sw=1.1, rx=5)
    g.rect(fx1 + 48, fy + 125, 118, 6, fill="#CBD5E1", stroke="none", rx=3)
    # Input 2
    g.text(fx1 + 36, fy + 164, "Work Email", fs=10, color=TOKENS["ink_secondary"], bold=True)
    g.rect(fx1 + 36, fy + 172, 296, 32, fill="#F8FAFC", stroke=TOKENS["border_strong"], sw=1.1, rx=5)
    g.rect(fx1 + 48, fy + 185, 154, 6, fill="#CBD5E1", stroke="none", rx=3)
    # SSO buttons
    g.rect(fx1 + 36, fy + 220, 140, 32, fill="#FFFFFF", stroke=TOKENS["border_strong"], sw=1.1, rx=5)
    g.text(fx1 + 106, fy + 240, "Google SSO", fs=10.5, color=TOKENS["ink_secondary"], anchor="middle", bold=True)
    g.rect(fx1 + 192, fy + 220, 140, 32, fill="#FFFFFF", stroke=TOKENS["border_strong"], sw=1.1, rx=5)
    g.text(fx1 + 262, fy + 240, "SAML SSO", fs=10.5, color=TOKENS["ink_secondary"], anchor="middle", bold=True)
    # Primary CTA
    g.rect(fx1 + 36, fy + 272, 296, 38, fill=ind["fg"], stroke="none", rx=6)
    g.text(fx1 + fw / 2, fy + 295.5, "Continue", fs=12, color="#FFFFFF", anchor="middle", bold=True)

    # Frame 2: Plan Picker
    fx2 = 468
    frame_chrome(fx2, fy, 464, fh, "Frame 2 · Choose Plan")
    # Toggle
    g.rect(fx2 + 126, fy + 44, 212, 28, fill="#F1F5F9", stroke=TOKENS["border"], sw=1, rx=14)
    g.text(fx2 + 178, fy + 62, "Monthly", fs=10, color=TOKENS["ink_muted"], anchor="middle")
    g.rect(fx2 + 230, fy + 47, 105, 22, fill="#FFFFFF", stroke=TOKENS["border"], sw=1, rx=11)
    g.text(fx2 + 282, fy + 62, "Annual -20%", fs=9.5, color=ind["fg"], anchor="middle", bold=True)
    # 3 Plan cards
    plans = [
        (fx2 + 22, "Starter", "$0 / mo", False, "#CBD5E1"),
        (fx2 + 166, "Pro", "$24 / seat", True, ind["fg"]),
        (fx2 + 310, "Enterprise", "Custom", False, "#CBD5E1"),
    ]
    for px, name, price, hi, br in plans:
        g.rect(px, fy + 92, 132, 180, fill=ind["bg"] if hi else "#FFFFFF", stroke=br, sw=1.6 if hi else 1.1, rx=8)
        if hi:
            g.pill(px + 24, fy + 82, 84, 18, "RECOMMENDED", bg=ind["fg"], fg="#FFFFFF", fs=8)
        g.text(px + 66, fy + 118, name, fs=12, color=TOKENS["ink"], anchor="middle", bold=True)
        g.text(px + 66, fy + 140, price, fs=12.5, color=ind["fg"] if hi else TOKENS["ink_secondary"], anchor="middle", bold=True)
        for j in range(4):
            g.circle(px + 18, fy + 168 + j * 20, 3.5, fill=ind["fg"] if hi else "#CBD5E1")
            g.rect(px + 28, fy + 165 + j * 20, 82 - (j % 2) * 18, 6, fill="#CBD5E1", stroke="none", rx=3)
    # CTA
    g.rect(fx2 + 132, fy + 286, 200, 34, fill=ind["fg"], stroke="none", rx=6)
    g.text(fx2 + 232, fy + 307.5, "Start 14-Day Trial", fs=11.5, color="#FFFFFF", anchor="middle", bold=True)

    # Frame 3: Onboarding Hub
    fx3 = 968
    frame_chrome(fx3, fy, 368, fh, "Frame 3 · Onboarding Hub")
    # Mini sidebar
    g.rect(fx3 + 1, fy + 29, 64, fh - 30, fill="#F8FAFC", stroke="none")
    g.line(fx3 + 65, fy + 29, fx3 + 65, fy + fh, stroke=TOKENS["border"], sw=1)
    for i in range(4):
        g.rect(fx3 + 14, fy + 52 + i * 32, 36, 16, fill=ind["bg"] if i == 0 else "#E2E8F0", stroke="none", rx=4)
    # Progress bar 2/4
    g.text(fx3 + 82, fy + 56, "Setup Progress  2 / 4", fs=11, color=TOKENS["ink"], bold=True)
    g.rect(fx3 + 82, fy + 66, 264, 10, fill="#E2E8F0", stroke="none", rx=5)
    g.rect(fx3 + 82, fy + 66, 132, 10, fill=teal["fg"], stroke="none", rx=5)
    # 4 Checklist rows
    rows = [("Connect Git repo", True), ("Invite team members", True), ("Run first data sync", False), ("Configure alert rules", False)]
    for i, (lbl, done) in enumerate(rows):
        ry = fy + 94 + i * 40
        g.rect(fx3 + 82, ry, 264, 32, fill="#FFFFFF", stroke=TOKENS["border"], sw=1, rx=6)
        g.circle(fx3 + 100, ry + 16, 7, fill=teal["fg"] if done else "#FFFFFF", stroke=teal["fg"] if done else "#94A3B8", sw=1.4)
        g.text(fx3 + 116, ry + 20, lbl, fs=10.5, color=TOKENS["ink_muted"] if done else TOKENS["ink"], bold=not done)
    # Bottom stat mini-cards
    for i, (k, v) in enumerate([("Seats", "5 / 10"), ("Syncs", "Active")]):
        g.rect(fx3 + 82 + i * 138, fy + 266, 126, 48, fill="#F8FAFC", stroke=TOKENS["border"], sw=1, rx=6)
        g.text(fx3 + 94 + i * 138, fy + 285, k, fs=9.5, color=TOKENS["ink_muted"])
        g.text(fx3 + 94 + i * 138, fy + 303, v, fs=12.5, color=TOKENS["ink"], bold=True)

    g.save("90-app-whimsical-userflow-wireframe.svg")


# ==============================================================================
# #91 FigJam Product Retro & Affinity Cluster
# ==============================================================================
def build_91():
    g = SVG(
        1400, 820,
        "91 · FigJam Style — Q3 Product Retrospective & Affinity Cluster",
        "Release: \"Checkout v3 & Latency Stabilization\" · Vote-ranked notes, theme clustering, and prioritized action items",
    )
    ind, teal, amb, cor = TOKENS["indigo"], TOKENS["teal"], TOKENS["amber"], TOKENS["coral"]
    g.pill(1204, 26, 160, 26, "STYLE · FIGJAM", bg=teal["bg"], fg=teal["fg"], stroke=teal["border"], fs=10.5)

    def zone(x, y, w, h, title, bg, br, fg):
        g.rect(x, y, w, h, fill=bg, stroke=br, sw=1.3, rx=12)
        g.pill(x + 14, y + 14, w - 28, 28, title, bg=fg, fg="#FFFFFF", fs=11.5, rx=14)

    def note(x, y, w, h, text, role, votes, acc, bg="#FFFFFF"):
        g.rect(x, y, w, h, fill=bg, stroke=TOKENS["border_strong"], sw=1.1, rx=8)
        g.text(x + 14, y + 36, text, fs=11.2, color=TOKENS["ink"], lh=1.35)
        g.pill(x + 12, y + h - 28, 36, 19, role, bg="#F1F5F9", fg=TOKENS["ink_secondary"], fs=9)
        g.pill(x + w - 48, y + h - 28, 36, 19, f"+{votes}", bg=acc, fg="#FFFFFF", fs=9.5)

    # 4 Affinity Columns
    zone(36, 102, 316, 466, "Went Well  ·  Momentum", teal["bg"], teal["border"], teal["fg"])
    note(54, 162, 280, 112, "Zero-downtime Aurora DB\nmigration completed in 18 min\nwith zero dropped orders.", "BE", 9, teal["fg"])
    note(54, 294, 280, 112, "Feature-flag canary caught 2\ncheckout pricing edge bugs\nbefore 100% GA rollout.", "FE", 6, teal["fg"])
    note(54, 426, 280, 112, "Runbook game-day drill cut\nincident MTTR from 42m to 14m\nacross payment services.", "SRE", 5, teal["fg"])

    zone(374, 102, 316, 466, "Friction & Pain Points", cor["bg"], cor["border"], cor["fg"])
    note(392, 162, 280, 112, "Staging env drifted from prod\nRedis/flag configs, masking\ntwo release regressions.", "SRE", 11, cor["fg"])
    note(392, 294, 280, 112, "Flaky E2E checkout specs\nfailed intermittently and\nblocked merge queue twice.", "QA", 8, cor["fg"])
    note(392, 426, 280, 112, "On-call alert noise from raw\nRedis CPU spikes woke team\nwithout real user impact.", "BE", 5, cor["fg"])

    zone(712, 102, 316, 466, "Root Cause Clusters", amb["bg"], amb["border"], amb["fg"])
    # Cluster A
    g.rect(730, 186, 280, 148, fill="#FFFFFF", stroke=amb["fg"], sw=1.5, rx=10)
    g.pill(746, 200, 112, 20, "CLUSTER A", bg=amb["bg"], fg=amb["fg"], stroke=amb["border"], fs=9)
    g.text(746, 240, "Env & Test Parity Gap", fs=13, color=TOKENS["ink"], bold=True)
    g.text(746, 272, "Shared static staging +\nbrittle UI selectors erode\nrelease confidence & speed.", fs=11, color=TOKENS["ink_secondary"], lh=1.35)
    g.pill(746, 304, 128, 18, "19 votes grouped", bg=amb["bg"], fg=amb["fg"], fs=9)
    # Cluster B
    g.rect(730, 366, 280, 148, fill="#FFFFFF", stroke=amb["fg"], sw=1.5, rx=10)
    g.pill(746, 380, 112, 20, "CLUSTER B", bg=amb["bg"], fg=amb["fg"], stroke=amb["border"], fs=9)
    g.text(746, 420, "Alert Signal-to-Noise", fs=13, color=TOKENS["ink"], bold=True)
    g.text(746, 452, "Resource-based thresholds\npage humans instead of\nSLO user-impact burn rate.", fs=11, color=TOKENS["ink_secondary"], lh=1.35)
    g.pill(746, 484, 128, 18, "5 votes grouped", bg=amb["bg"], fg=amb["fg"], fs=9)

    # Affinity connector lines (Friction -> Root Cause)
    g.poly([(672, 218), (702, 218), (702, 248), (730, 248)], stroke=amb["fg"], sw=1.4, dash="4,3", arrow="arr-amber")
    g.poly([(672, 350), (702, 350), (702, 274), (730, 274)], stroke=amb["fg"], sw=1.4, dash="4,3", arrow="arr-amber")
    g.poly([(672, 482), (702, 482), (702, 440), (730, 440)], stroke=amb["fg"], sw=1.4, dash="4,3", arrow="arr-amber")

    zone(1050, 102, 314, 466, "Ideas & Experiments", ind["bg"], ind["border"], ind["fg"])
    note(1068, 162, 278, 112, "Spin up ephemeral preview\nenvironments per PR using\nKubernetes namespaces.", "SRE", 7, ind["fg"])
    note(1068, 294, 278, 112, "Auto-quarantine flaky E2E\nspecs exceeding 3% failure\nrate across 7-day window.", "QA", 6, ind["fg"])
    note(1068, 426, 278, 112, "Replace raw CPU alerts with\nmulti-window burn-rate SLOs\ntied to checkout success.", "PM", 9, ind["fg"])

    # Bottom Zone: Prioritized Action Items Table Strip
    g.rect(36, 594, 1328, 192, fill="#FFFFFF", stroke=TOKENS["navy"], sw=1.4, rx=10)
    g.rect(36, 594, 1328, 36, fill=TOKENS["navy"], stroke="none", rx=9)
    g.rect(36, 616, 1328, 14, fill=TOKENS["navy"], stroke="none")
    g.text(56, 617, "PRIORITIZED ACTION ITEMS  ·  Committed for Q4 Sprint 1–2", fs=12.5, color="#FFFFFF", bold=True)

    cols = [(56, 460, "Action Item"), (536, 180, "Owner"), (736, 160, "Target"), (916, 420, "Success Metric / Exit Criteria")]
    g.rect(38, 631, 1324, 30, fill=TOKENS["tint"], stroke="none")
    for cx, cw, title in cols:
        g.text(cx, 650, title, fs=11, color=TOKENS["ink_secondary"], bold=True)

    actions = [
        ("Ephemeral preview env pilot on checkout-api PRs", "Platform Eng", "Week 2", "Config-drift incidents = 0 across 30 merges"),
        ("Migrate Redis / Checkout alerts to burn-rate SLOs", "SRE On-Call", "Week 3", "Off-hours pages/wk reduced by 60%"),
        ("Introduce CI E2E flake budget & auto-quarantine", "QA + FE Leads", "Week 4", "Main-branch CI green rate > 97%"),
    ]
    for i, row in enumerate(actions):
        ry = 661 + i * 40
        if i > 0:
            g.line(38, ry, 1362, ry, stroke=TOKENS["border"], sw=1)
        g.text(56, ry + 25, row[0], fs=11.5, color=TOKENS["ink"], bold=True)
        g.pill(536, ry + 10, 108, 22, row[1], bg=ind["bg"], fg=ind["fg"], fs=9.5)
        g.pill(736, ry + 10, 82, 22, row[2], bg=amb["bg"], fg=amb["fg"], fs=9.5)
        g.text(916, ry + 25, row[3], fs=11, color=teal["fg"], bold=True)

    g.save("91-app-figjam-retro-affinity.svg")


# ==============================================================================
# #92 ArchiMate 3-Layer Enterprise Architecture
# ==============================================================================
def build_92():
    g = SVG(
        1400, 820,
        "92 · ArchiMate 3.2 Style — 3-Layer Enterprise Quote-to-Cash Architecture",
        "Formal horizontal layer bands (Business / Application / Technology) with vertical realization traceability & Motivation strip",
    )
    ind, teal, amb, sl = TOKENS["indigo"], TOKENS["teal"], TOKENS["amber"], TOKENS["slate_a"]
    g.pill(1182, 26, 182, 26, "STYLE · ARCHIMATE 3.2", bg=amb["bg"], fg=amb["fg"], stroke=amb["border"], fs=10.5)

    def archi_box(x, y, w, h, title, sub, fill, stroke, glyph_kind):
        g.rect(x, y, w, h, fill=fill, stroke=stroke, sw=1.3, rx=5)
        # Tiny top-right ArchiMate element glyph
        gx, gy = x + w - 20, y + 8
        if glyph_kind == "actor":
            g.circle(gx + 6, gy + 4, 3.5, fill="none", stroke=stroke, sw=1.1)
            g.line(gx + 6, gy + 7.5, gx + 6, gy + 13, stroke=stroke, sw=1.1)
            g.line(gx + 2, gy + 10, gx + 10, gy + 10, stroke=stroke, sw=1.1)
        elif glyph_kind == "proc":
            g.rect(gx, gy + 2, 12, 9, fill="none", stroke=stroke, sw=1.1, rx=4)
        elif glyph_kind == "comp":
            g.rect(gx + 2, gy + 2, 11, 10, fill="none", stroke=stroke, sw=1.1, rx=1)
            g.rect(gx, gy + 4, 4, 3, fill=fill, stroke=stroke, sw=1)
            g.rect(gx, gy + 8, 4, 3, fill=fill, stroke=stroke, sw=1)
        elif glyph_kind == "data":
            g.rect(gx + 1, gy + 2, 11, 10, fill="none", stroke=stroke, sw=1.1, rx=1)
            g.line(gx + 1, gy + 5, gx + 12, gy + 5, stroke=stroke, sw=1)
        elif glyph_kind == "node":
            g.rect(gx + 1, gy + 3, 10, 9, fill="none", stroke=stroke, sw=1.1, rx=1)
            g.poly([(gx + 1, gy + 3), (gx + 4, gy), (gx + 14, gy), (gx + 14, gy + 9), (gx + 11, gy + 12)], stroke=stroke, sw=1)
        g.text(x + 12, y + 25, title, fs=11.5, color=TOKENS["ink"], bold=True)
        g.text(x + 12, y + 44, sub, fs=10, color=TOKENS["ink_secondary"])

    def layer_band(y, h, label, sub, bg, border, acc):
        g.rect(36, y, 1328, h, fill=bg, stroke=border, sw=1.3, rx=8)
        g.rect(36, y, 118, h, fill=acc, stroke="none", rx=7)
        g.rect(136, y, 18, h, fill=acc, stroke="none")
        g.text(95, y + h / 2 - 8, label, fs=13, color="#FFFFFF", anchor="middle", bold=True)
        g.text(95, y + h / 2 + 12, sub, fs=10, color="#FFFFFF", anchor="middle")

    # Layer 1: Business
    layer_band(106, 178, "BUSINESS", "Layer 1 · Value", amb["bg"], amb["border"], amb["fg"])
    g.text(172, 127, "Business Actors", fs=10, color=amb["fg"], bold=True)
    archi_box(172, 136, 168, 58, "Enterprise Buyer", "Contract signatory", "#FFFFFF", amb["fg"], "actor")
    archi_box(356, 136, 168, 58, "Account Exec", "Deal desk owner", "#FFFFFF", amb["fg"], "actor")
    archi_box(540, 136, 168, 58, "Finance Ops", "AR & reconciliation", "#FFFFFF", amb["fg"], "actor")

    g.text(742, 127, "Business Services", fs=10, color=amb["fg"], bold=True)
    archi_box(742, 136, 286, 58, "Contracted Pricing Service", "SLA tiers & volume discounts", "#FFFFFF", amb["fg"], "proc")
    archi_box(1046, 136, 294, 58, "Automated Billing Service", "Multi-currency invoicing", "#FFFFFF", amb["fg"], "proc")

    g.text(172, 211, "Core Business Processes", fs=10, color=amb["fg"], bold=True)
    procs = [
        (172, "Quote-to-Cash"), (472, "Credit Approval"),
        (772, "Invoice Reconciliation"), (1072, "Renewal Management"),
    ]
    for i, (px, name) in enumerate(procs):
        archi_box(px, 218, 268, 52, name, "End-to-end SLA tracked", "#FFFFFF", amb["fg"], "proc")
        if i < 3:
            g.line(px + 268, 244, px + 300, 244, stroke=amb["fg"], sw=1.5, arrow="arr-amber")

    # Layer 2: Application
    layer_band(318, 198, "APPLICATION", "Layer 2 · Systems", ind["bg"], ind["border"], ind["fg"])
    g.text(172, 339, "Application Components", fs=10, color=ind["fg"], bold=True)
    comps = [
        (172, "CRM Platform", "Accounts & opps"),
        (408, "CPQ Pricing Engine", "Rules & approvals"),
        (644, "Order Management", "Contract lifecycle"),
        (880, "ERP Ledger Sync", "GL posting & AR"),
        (1116, "Customer Portal", "Self-serve invoices"),
    ]
    for px, title, sub in comps:
        archi_box(px, 348, 224, 62, title, sub, "#FFFFFF", ind["fg"], "comp")

    g.text(172, 434, "Application Interfaces & Data Objects", fs=10, color=ind["fg"], bold=True)
    archi_box(172, 444, 244, 54, "REST / Webhook API", "External ERP & PSP hooks", "#FFFFFF", ind["fg"], "proc")
    archi_box(436, 444, 244, 54, "GraphQL BFF", "Portal & internal UI", "#FFFFFF", ind["fg"], "proc")
    archi_box(704, 444, 200, 54, "Data: Quote", "Versioned pricing", "#FFFFFF", ind["fg"], "data")
    archi_box(922, 444, 204, 54, "Data: Subscription", "Entitlement state", "#FFFFFF", ind["fg"], "data")
    archi_box(1144, 444, 196, 54, "Data: Invoice", "Immutable ledger", "#FFFFFF", ind["fg"], "data")

    # Layer 3: Technology
    layer_band(550, 146, "TECHNOLOGY", "Layer 3 · Infra", teal["bg"], teal["border"], teal["fg"])
    g.text(172, 571, "Nodes, System Software & Security Artifacts", fs=10, color=teal["fg"], bold=True)
    tech = [
        (172, 222, "K8s Prod Cluster", "Multi-AZ EKS runtime", "node"),
        (412, 222, "Multi-AZ Postgres", "ACID OLTP store", "node"),
        (652, 222, "API Gateway Mesh", "mTLS + rate limits", "node"),
        (892, 152, "Kafka Bus", "Async events", "data"),
        (1062, 134, "Redis Cluster", "Cache / locks", "data"),
        (1214, 126, "KMS / Vault", "SOC2 Audit", "data"),
    ]
    for tx, tw, title, sub, kind in tech:
        archi_box(tx, 582, tw, 92, title, sub, "#FFFFFF", teal["fg"], kind)

    # Vertical Cross-Layer Realization arrows (dashed)
    links = [
        (284, 582, 284, 410, "arr-teal"),
        (524, 582, 524, 410, "arr-teal"),
        (756, 582, 756, 410, "arr-teal"),
        (968, 582, 968, 410, "arr-teal"),
        (306, 348, 306, 270, "arr-ind"),
        (606, 348, 606, 270, "arr-ind"),
        (906, 348, 906, 270, "arr-ind"),
        (1206, 348, 1206, 270, "arr-ind"),
    ]
    for x1, y1, x2, y2, mk in links:
        g.line(x1, y1, x2, y2, stroke="#334155", sw=1.3, dash="4,3", arrow=mk)

    g.pill(696, 286, 120, 20, "serves / realizes ↑", bg="#FFFFFF", fg="#334155", stroke=TOKENS["border_strong"], fs=9)
    g.pill(696, 518, 120, 20, "realizes ↑", bg="#FFFFFF", fg="#334155", stroke=TOKENS["border_strong"], fs=9)

    # Bottom Motivation Strip
    g.rect(36, 720, 1328, 66, fill=sl["bg"], stroke=sl["border"], sw=1.2, rx=8)
    g.pill(54, 738, 112, 26, "MOTIVATION", bg=TOKENS["slate"], fg="#FFFFFF", fs=9.5)
    g.text(184, 755, "Driver: Reduce billing errors < 0.1%   ·   Goal: Automated quote-to-cash cycle < 4h   ·   Constraint: SOC2 Type II & GDPR residency", fs=12, color=TOKENS["ink"], bold=True)

    g.save("92-app-archimate-3layer.svg")


# ==============================================================================
# #93 D2-Style Relational + Event Data Schema
# ==============================================================================
def build_93():
    g = SVG(
        1400, 820,
        "93 · D2 Style — Multi-Tenant SaaS Billing Relational & Event Schema",
        "PostgreSQL billing_core (normalized OLTP tables) paired with Kafka Avro topics via Outbox / Debezium CDC",
    )
    ind, teal, amb, cor, sl = TOKENS["indigo"], TOKENS["teal"], TOKENS["amber"], TOKENS["coral"], TOKENS["slate_a"]
    g.pill(1204, 26, 160, 26, "STYLE · D2 SCHEMA", bg=ind["bg"], fg=ind["fg"], stroke=ind["border"], fs=10.5)

    def draw_table(x, y, w, name, header_bg, cols):
        rh = 24
        hh = 32
        h = hh + len(cols) * rh + 10
        g.rect(x, y, w, h, fill="#FFFFFF", stroke=TOKENS["border_strong"], sw=1.4, rx=7)
        g.rect(x, y, w, hh, fill=header_bg, stroke="none", rx=6)
        g.rect(x, y + hh - 8, w, 8, fill=header_bg, stroke="none")
        g.text(x + 12, y + 20.5, name, fs=12, color="#FFFFFF", bold=True, mono=True)
        for i, (fname, ftype, badge) in enumerate(cols):
            ry = y + hh + 6 + i * rh
            if i > 0:
                g.line(x + 8, ry - 3, x + w - 8, ry - 3, stroke="#F1F5F9", sw=1)
            bx = x + 12
            if badge:
                bc = amb["fg"] if badge == "PK" else (ind["fg"] if badge == "FK" else teal["fg"])
                bbg = amb["bg"] if badge == "PK" else (ind["bg"] if badge == "FK" else teal["bg"])
                g.pill(bx, ry + 1, 28, 15, badge, bg=bbg, fg=bc, fs=8, rx=3)
                bx += 35
            g.text(bx, ry + 12.5, fname, fs=10.8, color=TOKENS["ink"], mono=True)
            g.text(x + w - 12, ry + 12.5, ftype, fs=10, color=TOKENS["ink_muted"], anchor="end", mono=True)
        return h

    # Left container: PostgreSQL billing_core
    g.rect(36, 106, 780, 678, fill="#F8FAFC", stroke="#94A3B8", sw=1.4, rx=10)
    g.pill(54, 94, 218, 22, "POSTGRESQL  ·  billing_core", bg=TOKENS["navy"], fg="#FFFFFF", fs=9.5)

    h1 = draw_table(64, 144, 326, "tenants", TOKENS["slate"], [
        ("id", "uuid", "PK"),
        ("slug", "text", "UQ"),
        ("plan_tier", "text", ""),
        ("stripe_cust_id", "text", ""),
        ("status", "tenant_status", ""),
        ("created_at", "timestamptz", ""),
    ])
    h2 = draw_table(454, 144, 336, "subscriptions", TOKENS["slate"], [
        ("id", "uuid", "PK"),
        ("tenant_id", "uuid", "FK"),
        ("plan_id", "text", ""),
        ("seats", "int4", ""),
        ("billing_cycle", "cycle_enum", ""),
        ("current_period_end", "timestamptz", ""),
    ])
    h3 = draw_table(64, 444, 326, "usage_ledger", TOKENS["slate"], [
        ("id", "bigint", "PK"),
        ("tenant_id", "uuid", "FK"),
        ("metric_key", "text", ""),
        ("quantity", "numeric(18,4)", ""),
        ("idempotency_key", "text", "UQ"),
        ("recorded_at", "timestamptz", ""),
    ])
    h4 = draw_table(454, 444, 336, "invoices", TOKENS["slate"], [
        ("id", "uuid", "PK"),
        ("subscription_id", "uuid", "FK"),
        ("amount_cents", "int8", ""),
        ("currency", "char(3)", ""),
        ("status", "inv_status", ""),
        ("paid_at", "timestamptz", ""),
    ])

    # Relational connectors inside Postgres
    # tenants 1:N subscriptions
    g.line(390, 212, 454, 212, stroke=ind["fg"], sw=1.6, arrow="arr-ind")
    g.pill(401, 188, 38, 17, "1 : N", bg="#FFFFFF", fg=ind["fg"], stroke=ind["border"], fs=8.5)
    # tenants 1:N usage_ledger
    g.line(227, 144 + h1, 227, 444, stroke=ind["fg"], sw=1.6, arrow="arr-ind")
    g.pill(208, 374, 38, 17, "1 : N", bg="#FFFFFF", fg=ind["fg"], stroke=ind["border"], fs=8.5)
    # subscriptions 1:N invoices
    g.line(622, 144 + h2, 622, 444, stroke=ind["fg"], sw=1.6, arrow="arr-ind")
    g.pill(603, 374, 38, 17, "1 : N", bg="#FFFFFF", fg=ind["fg"], stroke=ind["border"], fs=8.5)

    # Bottom note inside Postgres
    g.rect(64, 672, 726, 86, fill="#FFFFFF", stroke=TOKENS["border"], sw=1.1, rx=8)
    g.text(84, 702, "Transactional Outbox Pattern", fs=12, color=TOKENS["ink"], bold=True)
    g.text(84, 724, "Mutations write to domain table + outbox_events in one ACID transaction.", fs=11, color=TOKENS["ink_secondary"])
    g.text(84, 742, "Debezium streams WAL changes at-least-once; consumers dedupe by event_id / idempotency_key.", fs=10.5, color=TOKENS["ink_muted"])

    # Right container: Kafka Event Topics
    g.rect(888, 106, 476, 678, fill=ind["bg"], stroke=ind["border"], sw=1.4, rx=10)
    g.pill(906, 94, 248, 22, "KAFKA TOPICS  ·  Avro / JSON Schema", bg=ind["fg"], fg="#FFFFFF", fs=9.5)

    draw_table(920, 148, 412, "billing.entitlement.changed.v1", ind["fg"], [
        ("event_id", "uuid", "PK"),
        ("tenant_id", "uuid", ""),
        ("feature_flags[]", "array<string>", ""),
        ("seat_limit", "int32", ""),
        ("effective_at", "timestamp-ms", ""),
    ])
    draw_table(920, 366, 412, "billing.usage.ingested.v1", teal["fg"], [
        ("event_id", "uuid", "PK"),
        ("tenant_id", "uuid", ""),
        ("metric_key", "string", ""),
        ("delta", "double", ""),
        ("source_svc", "string", ""),
        ("ts_ms", "int64", ""),
    ])
    draw_table(920, 600, 412, "billing.invoice.issued.v1", cor["fg"], [
        ("event_id", "uuid", "PK"),
        ("invoice_id", "uuid", ""),
        ("tenant_id", "uuid", ""),
        ("amount_cents", "int64", ""),
        ("due_date", "iso-date", ""),
    ])

    # Cross-boundary Outbox / Debezium dashed event connectors
    g.line(790, 234, 920, 234, stroke=ind["fg"], sw=1.6, dash="5,3", arrow="arr-ind")
    g.pill(800, 208, 108, 18, "Outbox / CDC", bg="#FFFFFF", fg=ind["fg"], stroke=ind["border"], fs=8.5)

    g.poly([(390, 560), (424, 560), (424, 398), (856, 398), (856, 466), (920, 466)], stroke=teal["fg"], sw=1.5, dash="5,3", arrow="arr-teal")
    g.pill(800, 416, 108, 18, "Outbox / CDC", bg="#FFFFFF", fg=teal["fg"], stroke=teal["border"], fs=8.5)

    g.poly([(790, 558), (842, 558), (842, 686), (920, 686)], stroke=cor["fg"], sw=1.5, dash="5,3", arrow="arr-coral")
    g.pill(800, 658, 108, 18, "Outbox / CDC", bg="#FFFFFF", fg=cor["fg"], stroke=cor["border"], fs=8.5)

    g.save("93-app-d2-relational-event-schema.svg")


# ==============================================================================
# #94 Dark-Mode High-Contrast System Architecture
# ==============================================================================
def build_94():
    g = SVG(
        1400, 800,
        "94 · Dark-Mode High-Contrast — Real-Time Fraud Detection Engine",
        "Streaming risk decision architecture · <50ms P99 SLA · Pure contrast palette (zero glow/filter/opacity)",
        dark=True,
    )
    BG_CARD = "#1E293B"
    BR_BASE = "#334155"
    BLUE = "#60A5FA"
    GREEN = "#34D399"
    AMBER = "#FBBF24"
    CORAL = "#F87171"
    VIOLET = "#A78BFA"
    TEXT_PRI = "#F8FAFC"
    TEXT_SEC = "#CBD5E1"
    TEXT_MUT = "#94A3B8"

    g.pill(1176, 26, 188, 26, "STYLE · DARK HIGH-CONTRAST", bg="#1E293B", fg=BLUE, stroke=BLUE, fs=10)

    def dm_card(x, y, w, h, title, sub, acc, tag=""):
        g.rect(x, y, w, h, fill=BG_CARD, stroke=acc, sw=1.6, rx=9)
        g.rect(x, y, 5, h, fill=acc, stroke="none", rx=2)
        if tag:
            g.pill(x + w - len(tag) * 6.5 - 24, y + 12, len(tag) * 6.5 + 14, 18, tag, bg="#0F172A", fg=acc, stroke=acc, fs=8.5)
        g.text(x + 18, y + 30, title, fs=12.5, color=TEXT_PRI, bold=True)
        g.text(x + 18, y + 62, sub, fs=10.5, color=TEXT_SEC, lh=1.4)

    # Column labels
    g.text(146, 112, "INGESTION STREAMS", fs=10.5, color=TEXT_MUT, anchor="middle", bold=True)
    g.text(650, 112, "REAL-TIME STREAM & ML DECISION CORE", fs=10.5, color=TEXT_MUT, anchor="middle", bold=True)
    g.text(1196, 112, "ACTIONS & OFFLINE FEEDBACK", fs=10.5, color=TEXT_MUT, anchor="middle", bold=True)

    # Ingest column
    dm_card(36, 138, 222, 92, "Payment Events", "Card auth · Wire · ACH\nGeo IP & merchant MCC", AMBER)
    dm_card(36, 262, 222, 92, "Device Telemetry", "JA3 TLS fingerprint\nBehavioral cadence", AMBER)
    dm_card(36, 386, 222, 92, "Account Mutations", "Password / email reset\nNew payout beneficiary", AMBER)

    # Kafka Ingest
    g.rect(310, 174, 152, 268, fill=BG_CARD, stroke=AMBER, sw=1.8, rx=10)
    g.pill(326, 188, 120, 22, "INGEST BUS", bg="#0F172A", fg=AMBER, stroke=AMBER, fs=9)
    g.text(386, 250, "Kafka\nIngest Cluster", fs=13, color=TEXT_PRI, anchor="middle", bold=True, lh=1.3)
    g.text(386, 314, "120K msg/s peak\n64 partitions\nKey: account_id\nRetention: 7d", fs=10.5, color=TEXT_SEC, anchor="middle", lh=1.45)
    g.pill(328, 398, 116, 22, "Avro + Schema", bg="#0F172A", fg=TEXT_SEC, stroke=BR_BASE, fs=9)

    g.poly([(258, 184), (284, 184), (284, 240), (310, 240)], stroke=AMBER, sw=1.6, arrow="arr-dm-amber")
    g.line(258, 308, 310, 308, stroke=AMBER, sw=1.6, arrow="arr-dm-amber")
    g.poly([(258, 432), (284, 432), (284, 376), (310, 376)], stroke=AMBER, sw=1.6, arrow="arr-dm-amber")

    # Core dashed boundary
    g.rect(504, 130, 488, 456, fill="#111C33", stroke=BR_BASE, sw=1.3, rx=12, dash="5,4")

    # Core modules
    dm_card(530, 156, 436, 92, "Flink CEP Streaming Engine", "Tumbling/sliding velocity windows (1m / 1h / 24h)\nGraph rings: shared device ↔ card ↔ beneficiary", BLUE, "120K/s")
    dm_card(530, 274, 210, 108, "Feature Store", "Feast + Redis Cluster\nOnline read < 4ms\n380+ risk features", VIOLET, "<4ms")
    dm_card(758, 274, 208, 108, "Real-Time ML Scorer", "XGBoost + GNN embed\nTriton GPU inference\nShadow model A/B", VIOLET, "<12ms")
    dm_card(530, 412, 436, 104, "Policy Decision Engine", "Deterministic rules + ML score threshold fusion\nExplainable reason codes → ALLOW  /  STEP-UP  /  BLOCK", GREEN, "P99 <38ms")

    # Decision pills inside Policy Engine
    g.pill(550, 484, 84, 20, "ALLOW", bg="#064E3B", fg=GREEN, stroke=GREEN, fs=9)
    g.pill(646, 484, 96, 20, "STEP-UP 3DS", bg="#451A03", fg=AMBER, stroke=AMBER, fs=9)
    g.pill(754, 484, 84, 20, "BLOCK", bg="#450A0A", fg=CORAL, stroke=CORAL, fs=9)

    g.poly([(462, 308), (484, 308), (484, 202), (530, 202)], stroke=BLUE, sw=1.7, arrow="arr-dm-blue")
    g.line(635, 248, 635, 274, stroke=VIOLET, sw=1.6, arrow="arr-dm-violet")
    g.line(740, 328, 758, 328, stroke=VIOLET, sw=1.6, arrow="arr-dm-violet")
    g.line(862, 382, 862, 412, stroke=GREEN, sw=1.6, arrow="arr-dm-green")
    g.line(635, 382, 635, 412, stroke=GREEN, sw=1.4, dash="4,3", arrow="arr-dm-green")

    # Output column
    dm_card(1038, 156, 326, 98, "Auth Gateway Callback", "Synchronous decision webhook\nEnd-to-end SLA budget < 50ms P99", GREEN, "LIVE")
    dm_card(1038, 286, 326, 98, "Case Queue & Analyst Review", "High-risk STEP-UP / BLOCK triage\nChargeback dispute enrichment", CORAL, "OPS")
    dm_card(1038, 416, 326, 98, "ClickHouse Offline Store", "Full decision audit trail & features\nTraining lake for weekly retrains", BLUE, "OLAP")

    g.poly([(966, 444), (1008, 444), (1008, 205), (1038, 205)], stroke=GREEN, sw=1.8, arrow="arr-dm-green")
    g.poly([(966, 464), (1016, 464), (1016, 335), (1038, 335)], stroke=CORAL, sw=1.6, arrow="arr-dm-coral")
    g.line(966, 484, 1038, 465, stroke=BLUE, sw=1.6, arrow="arr-dm-blue")

    # Feedback loop (Label Sync -> Model Retrain)
    g.poly([(1201, 514), (1201, 558), (862, 558), (862, 516)], stroke=TEXT_MUT, sw=1.5, dash="5,4", arrow="arr-dm-slate")
    g.pill(960, 546, 178, 22, "Label Sync → Model Retrain", bg="#0F172A", fg=TEXT_SEC, stroke=BR_BASE, fs=9.5)

    # Bottom Telemetry KPI Strip
    kpis = [
        ("P99 DECISION LATENCY", "38 ms", "SLA target < 50ms", GREEN),
        ("PEAK THROUGHPUT", "120K TPS", "64 Kafka partitions", AMBER),
        ("FALSE POSITIVE RATE", "0.14 %", "-32% vs rule-only", BLUE),
        ("AVAILABILITY (30D)", "99.99 %", "Active-active 2 regions", VIOLET),
    ]
    for i, (lbl, val, sub, col) in enumerate(kpis):
        kx = 36 + i * 338
        g.rect(kx, 628, 314, 122, fill=BG_CARD, stroke=BR_BASE, sw=1.4, rx=10)
        g.rect(kx, 628, 314, 4, fill=col, stroke="none", rx=2)
        g.text(kx + 22, 658, lbl, fs=10, color=TEXT_MUT, bold=True)
        g.text(kx + 22, 702, val, fs=30, color=TEXT_PRI, bold=True)
        g.text(kx + 22, 730, sub, fs=11, color=col, bold=True)

    g.save("94-app-darkmode-high-contrast-arch.svg")


if __name__ == "__main__":
    build_87()
    build_88()
    build_89()
    build_90()
    build_91()
    build_92()
    build_93()
    build_94()
