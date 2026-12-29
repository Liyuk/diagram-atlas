# -*- coding: utf-8 -*-
"""Generate 62-ai-native-engineering-system.svg (1:1 poster reconstruction)."""
import xml.sax.saxutils as sx

def esc(t): return sx.escape(t)

W, H = 2000, 1290
p = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">',
    '<defs><marker id="arr" markerWidth="10" markerHeight="10" refX="8" refY="4" orient="auto"><path d="M0 0 L9 4 L0 8 z" fill="#0B1554"/></marker>',
    '<marker id="arrW" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0 L7 3 L0 6 z" fill="#FFFFFF"/></marker></defs>',
    f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>',
]

def rect(x, y, w, h, fill='#FFFFFF', stroke='none', sw=1.2, rx=8, dash=''):
    da = f' stroke-dasharray="{dash}"' if dash else ''
    p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>')

def txt(x, y, s, fs=13, color='#111827', anchor='middle', bold=False, lh=1.28):
    fw = ' font-weight="700"' if bold else ''
    lines = s.split('\n')
    step = fs * lh
    top = y - (len(lines)-1)*step/2
    for i, ln in enumerate(lines):
        p.append(f'<text x="{x:.1f}" y="{top+i*step:.1f}" text-anchor="{anchor}" font-size="{fs}"{fw} fill="{color}">{esc(ln)}</text>')

def line(x1, y1, x2, y2, stroke='#0B1554', sw=1.8, marker=''):
    mk = f' marker-end="url(#{marker})"' if marker else ''
    p.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"{mk}/>')

def badge_num(cx, cy, num, color):
    p.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="{color}"/>')
    txt(cx, cy+5, str(num), 14, '#FFFFFF', 'middle', True)

# ==================== LEFT RAIL (Deep Navy #0B1554) ====================
rect(24, 24, 178, 250, '#0B1554', 'none', 0, 14)
txt(113, 72, 'Ultimate Goal', 16, '#FFFFFF', 'middle', True)
line(52, 88, 174, 88, '#3B4D9B', 1.2)
txt(113, 128, 'Build an AI-Native\nEngineering\nOrganization', 14, '#FFFFFF', 'middle', True, 1.35)
txt(113, 212, 'Where Human + AI\nteams build software\nfaster, smarter and\ncontinuously evolve.', 11.5, '#CBD5E1', 'middle', False, 1.35)

rect(24, 286, 178, 560, '#0B1554', 'none', 0, 14)
txt(113, 316, '5 Core Capability Chain', 13, '#FFFFFF', 'middle', True)
line(44, 330, 182, 330, '#3B4D9B', 1.2)
chain_items = [
    ('Knowledge', '(What we know)', '#0F8A6C'),
    ('Understanding', '(How it works)', '#2B5CE6'),
    ('Memory', '(Why we did it)', '#6D4DC4'),
    ('Learning', '(How we improve)', '#B87314'),
    ('Execution', '(Can we act safely)', '#2563EB'),
]
for i, (t, sub, col) in enumerate(chain_items):
    cy = 376 + i * 96
    rect(38, cy - 26, 36, 48, col, 'none', 0, 8)
    txt(56, cy + 4, str(i+1), 15, '#FFFFFF', 'middle', True)
    txt(84, cy - 6, t, 13.5, '#FFFFFF', 'start', True)
    txt(84, cy + 14, sub, 10.5, '#CBD5E1', 'start', False)
    if i < 4:
        line(113, cy + 32, 113, cy + 62, '#94A3B8', 1.6, 'arrW')

rect(24, 860, 178, 124, '#EEF2F8', '#CBD5E1', 1.2, 10)
txt(113, 922, 'This chain enables AI\nto become a true\nengineering contributor,\nnot just a task executor.', 11.5, '#1E293B', 'middle', True, 1.38)

rect(24, 1002, 178, 132, '#0B1554', 'none', 0, 12)
txt(113, 1068, 'AI Capability\nEvolution', 16, '#FFFFFF', 'middle', True, 1.35)

# ==================== TITLE & SDLC BAND ====================
txt(1010, 62, 'AI-Native Engineering System', 38, '#0B1554', 'middle', True)
txt(1010, 98, 'An AI-Native Foundation that Enables AI to Understand, Remember, Learn and Act Across the Entire SDLC', 16.5, '#1E3A8A', 'middle', True)
txt(1010, 126, 'Core Capability Chain:  Knowledge  →  Understanding  →  Memory  →  Self-Evolution  →  Execution', 14.5, '#111827', 'middle', True)

# AI-ENHANCED SDLC
rect(226, 150, 1502, 166, '#FFFFFF', '#CBD5E1', 1.6, 12)
rect(226, 150, 1502, 34, '#F1F5F9', '#CBD5E1', 1, 10)
txt(977, 172, 'AI-ENHANCED SDLC  (AI Agents Participate at Every Stage)', 14, '#0B1554', 'middle', True)

sdlc = [
    ('PRD', 'Requirement\nDefinition', 'Why are we\nbuilding this?'),
    ('Design', 'Solution\nDesign', 'What is the best\nsolution?'),
    ('ERD', 'Data Modeling\n& ERD', 'How is the data\nstructured?'),
    ('Coding', 'Implementation\n(AI Coding)', 'How do we\nbuild it?'),
    ('Testing', 'Test & Quality\nAssurance', 'Does it work\ncorrectly?'),
    ('Deploy', 'Release &\nDeployment', 'How do we release\nsafely?'),
    ('Operate', 'Monitoring &\nOptimization', 'How is it\nperforming?'),
]
for i, (name, sub, q) in enumerate(sdlc):
    bx = 248 + i * 212
    rect(bx, 194, 180, 108, '#FAFAF9', '#DFE3EA', 1.2, 8)
    txt(bx + 90, 218, name, 15, '#0B1554', 'middle', True)
    txt(bx + 90, 246, sub, 11.5, '#4B5563', 'middle', False, 1.22)
    txt(bx + 90, 282, q, 11, '#2B5CE6', 'middle', True, 1.22)
    if i < 6:
        line(bx + 183, 248, bx + 207, 248, '#0B1554', 1.8, 'arr')

rect(680, 306, 594, 24, '#FFFFFF', '#DFE3EA', 1, 12)
txt(977, 322, 'AI Agents enhance Input / Output / Decision at every stage', 12, '#0B1554', 'middle', True)

# ==================== RIGHT RAIL (Expected Outcomes) ====================
rect(1752, 344, 224, 622, '#FFFFFF', '#CBD5E1', 1.5, 12)
rect(1752, 344, 224, 42, '#0B1554', 'none', 0, 10)
txt(1864, 370, 'Expected Outcomes', 15, '#FFFFFF', 'middle', True)

outcomes = [
    ('Higher Efficiency', 'Accelerate delivery\nand productivity', '#2B5CE6'),
    ('Better Quality', 'Reduce defects and\nimprove quality', '#0F8A6C'),
    ('Knowledge Asset', 'Reusable and\niterative knowledge', '#6D4DC4'),
    ('Full Traceability', 'Decisions, changes\nand impact traceable', '#B87314'),
    ('Continuous Evolution', 'Data-driven learning\nand self-improvement', '#2563EB'),
    ('Stable & Scalable', 'More stable, reliable\nand efficient', '#475569'),
]
for i, (t, d, col) in enumerate(outcomes):
    oy = 404 + i * 92
    rect(1766, oy, 196, 78, '#FAFAF9', '#DFE3EA', 1.2, 8)
    rect(1766, oy, 6, 78, col, 'none', 0, 3)
    txt(1786, oy + 26, t, 13.5, '#111827', 'start', True)
    txt(1786, oy + 54, d, 11.2, '#4B5563', 'start', False, 1.25)

# ==================== CENTER 5 CAPABILITY LAYERS ====================
txt(977, 348, 'AI-NATIVE ENGINEERING FOUNDATION  (CORE CAPABILITIES)', 15.5, '#0B1554', 'middle', True)

col_w, gap, start_x, top_y, col_h = 286, 18, 226, 366, 480

def layer_shell(idx, num, title, sub, desc, accent, bg, border, takeaway):
    x = start_x + idx * (col_w + gap)
    rect(x, top_y, col_w, col_h, '#FFFFFF', border, 1.8, 12)
    rect(x, top_y, col_w, 6, accent, 'none', 0, 3)
    badge_num(x + 30, top_y + 34, num, accent)
    txt(x + 52, top_y + 39, title, 16, '#111827', 'start', True)
    txt(x + col_w/2, top_y + 62, sub, 12, '#4B5563', 'middle', True)
    txt(x + col_w/2, top_y + 94, desc, 11.2, '#4B5563', 'middle', False, 1.28)
    # Bottom takeaway bar
    rect(x + 12, top_y + col_h - 54, col_w - 24, 42, bg, 'none', 0, 8)
    txt(x + col_w/2, top_y + col_h - 32, takeaway, 11.2, '#111827', 'middle', True, 1.25)
    return x

# Col 1: Knowledge Layer
x = layer_shell(0, 1, 'Knowledge Layer', '(What we know)',
                'Provide AI with high-quality, structured,\nup-to-date organizational knowledge.',
                '#0F8A6C', '#ECF7F4', '#9AD6C5',
                'Make knowledge easy to access,\neasy to understand, easy to reuse.')
rect(x+14, top_y+128, col_w-28, 166, '#FAFAF9', '#DFE3EA', 1.2, 8)
txt(x+col_w/2, top_y+148, 'TTKC Knowledge Cycle', 11.8, '#0F8A6C', 'middle', True)
steps = ['Capture','Learn','Decide','Execute','Feedback','Re-learn']
for i, st in enumerate(steps):
    r, c = i // 3, i % 3
    rect(x+26+c*80, top_y+164+r*44, 72, 34, '#FFFFFF', '#9AD6C5', 1.1, 6)
    txt(x+62+c*80, top_y+185+r*44, st, 10.5, '#111827', 'middle', True)
txt(x+col_w/2, top_y+274, 'Domain · Standards · Best Practices · Arch · History', 9.6, '#4B5563', 'middle', False)
rect(x+14, top_y+312, 122, 88, '#ECF7F4', '#9AD6C5', 1.2, 8)
txt(x+75, top_y+346, 'TTKC', 13, '#111827', 'middle', True)
txt(x+75, top_y+370, 'Knowledge Base', 10.5, '#4B5563', 'middle', False)
rect(x+146, top_y+312, 126, 88, '#EEF2FF', '#B8C8FA', 1.2, 8)
txt(x+209, top_y+346, 'Feishu', 13, '#111827', 'middle', True)
txt(x+209, top_y+370, 'Docs / Wiki / PRD', 10.5, '#4B5563', 'middle', False)

# Col 2: Understanding Layer
x = layer_shell(1, 2, 'Understanding Layer', '(How it works)',
                'Enable AI to understand systems,\ncodebases and dependencies accurately.',
                '#2B5CE6', '#EEF2FF', '#B8C8FA',
                'Understand complex systems\nlike an experienced engineer.')
rect(x+14, top_y+128, col_w-28, 126, '#EEF2FF', '#B8C8FA', 1.2, 8)
txt(x+col_w/2, top_y+150, 'AI Friendly (SE Model)', 11.8, '#2B5CE6', 'middle', True)
for i, tag in enumerate(['Repo\nDiscovery','Dep\nAnalysis','Arch\nModel','API\nDiscovery','Context\nGraph']):
    r, c = i // 3, i % 3
    tw = 74
    ox = x + (26 if r == 0 else 66) + c * 82
    rect(ox, top_y+164+r*42, tw, 36, '#FFFFFF', '#B8C8FA', 1, 6)
    txt(ox+tw/2, top_y+182+r*42, tag, 9.6, '#111827', 'middle', True, 1.15)
bullets2 = [
    '• Unified code repos (GitHub / GitLab)',
    '• Unified standards & conventions',
    '• Centralized dependency registry',
    '• Cross-domain recognition & mapping',
    '• Multi-team / domain collaboration',
]
for i, b in enumerate(bullets2):
    txt(x+20, top_y+286+i*25, b, 11, '#374151', 'start', False)

# Col 3: Memory Layer
x = layer_shell(2, 3, 'Memory Layer', '(Why we did it)',
                'Record, organize and retrieve all engineering\ndecisions, changes and reasoning.',
                '#6D4DC4', '#F3F0FC', '#C9BAF2',
                'Preserve engineering context & reasoning.\nFindable, reusable and trustworthy.')
rect(x+14, top_y+128, col_w-28, 88, '#F3F0FC', '#C9BAF2', 1.2, 8)
txt(x+col_w/2, top_y+148, 'Story (AI Git / Eng Memory)', 11.5, '#6D4DC4', 'middle', True)
for i, tag in enumerate(['Decision','Change','Action','Impact','Version']):
    rect(x+22+i*49, top_y+162, 44, 42, '#FFFFFF', '#C9BAF2', 1, 5)
    txt(x+44+i*49, top_y+184, tag, 8.8, '#111827', 'middle', True)
txt(x+col_w/2, top_y+236, 'What It Captures', 11.5, '#6D4DC4', 'middle', True)
caps = [
    '• Why a decision was made',
    '• What alternatives were considered',
    '• What changes were made & by whom',
    '• Expected vs actual outcome',
    '• Why we rolled back or iterated',
    '• What we learned',
]
for i, c in enumerate(caps):
    txt(x+20, top_y+260+i*21, c, 10.6, '#374151', 'start', False)
rect(x+14, top_y+384, col_w-28, 28, '#F3F0FC', '#C9BAF2', 1, 6)
txt(x+col_w/2, top_y+402, 'Structured · Long-term · Queryable · Auditable', 9.6, '#111827', 'middle', True)

# Col 4: Self-Evolution Layer
x = layer_shell(3, 4, 'Self-Evolution Layer', '(How we improve)',
                'Continuously evaluate, learn and\noptimize based on outcomes.',
                '#B87314', '#FEF7EB', '#EED09D',
                'Close the loop and continuously\nimprove engineering outcomes.')
evos = [
    ('Quality Metrics', 'Code quality, test coverage, defect rate'),
    ('Efficiency Metrics', 'Cycle time, lead time, automation rate'),
    ('Impact Metrics', 'Business impact, CSAT, adoption rate'),
    ('Verification & Validation', 'AI output check, human-in-the-loop'),
    ('Feedback Loop', 'Data-driven continuous optimization'),
]
for i, (t, d) in enumerate(evos):
    ey = top_y + 132 + i * 56
    rect(x+16, ey, col_w-32, 48, '#FEF7EB', '#EED09D', 1.1, 6)
    txt(x+28, ey+19, t, 11.6, '#111827', 'start', True)
    txt(x+28, ey+37, d, 9.8, '#4B5563', 'start', False)

# Col 5: Execution Layer
x = layer_shell(4, 5, 'Execution Layer', '(Can we act safely)',
                'Enable AI to execute securely with\npermissions, governance & observability.',
                '#0B1554', '#EEF2FF', '#B8C8FA',
                'Execute safely at scale with\nenterprise-grade security & governance.')
rect(x+14, top_y+128, col_w-28, 102, '#FAFAF9', '#DFE3EA', 1.2, 8)
txt(x+col_w/2, top_y+148, 'Cloud Platform Deployment & Auth', 11.2, '#0B1554', 'middle', True)
for i, tag in enumerate(['Cloud\nDeploy','Multi-tenant\nIsolation','Scalable\nInfra','Observability\n& Monitor']):
    rect(x+22+i*61, top_y+164, 56, 54, '#FFFFFF', '#B8C8FA', 1, 6)
    txt(x+50+i*61, top_y+191, tag, 8.6, '#111827', 'middle', True, 1.2)
rect(x+14, top_y+246, col_w-28, 166, '#EEF2FF', '#B8C8FA', 1.2, 8)
txt(x+col_w/2, top_y+268, 'ByteCLI & Authorization', 12, '#0B1554', 'middle', True)
bcli = [
    '• Unified Identity & SSO',
    '• Fine-grained Permission',
    '• Resource-level Access Control',
    '• API / Tool Authorization',
    '• Audit & Access Log',
    '• Agentic Authorization Service',
]
for i, b in enumerate(bcli):
    txt(x+26, top_y+294+i*20, b, 10.6, '#111827', 'start', False)

# ==================== CROSS-LAYER SUPPORT CAPABILITIES ====================
rect(226, 866, 1502, 118, '#FAFAF9', '#CBD5E1', 1.5, 12)
txt(977, 892, 'CROSS-LAYER SUPPORT CAPABILITIES  (ENABLING ALL LAYERS)', 13.5, '#0B1554', 'middle', True)
supports = [
    ('Unified Knowledge\nModel', 'Structured org\nknowledge'),
    ('Intelligent\nRetrieval', 'Semantic search\n& context'),
    ('Data &\nMetrics', 'Quality, monitor\n& evaluation'),
    ('Integration &\nOpen', 'API / SDK / Plugin\nopen arch'),
    ('Multi-Modal\nSupport', 'Code / Doc /\nDiagram / Flow'),
    ('Governance &\nQuality', 'Quality control\n& standards'),
    ('Security &\nCompliance', 'Data security &\ncompliance audit'),
]
for i, (t, d) in enumerate(supports):
    sx_c = 240 + i * 212
    rect(sx_c, 908, 198, 66, '#FFFFFF', '#DFE3EA', 1.2, 8)
    txt(sx_c + 99, 932, t, 10.8, '#0B1554', 'middle', True, 1.15)
    txt(sx_c + 99, 960, d, 9.5, '#4B5563', 'middle', False, 1.12)

# ==================== AI CAPABILITY EVOLUTION ====================
rect(226, 1002, 1750, 132, '#FFFFFF', '#CBD5E1', 1.5, 12)
evo_stages = [
    ('AI Assistant', '(Task-Level)', 'AI assists single tasks', '#F4F5F7', '#94A3B8'),
    ('AI Contributor', '(Project-Level)', 'Completes E2E tasks\nwith autonomy', '#EEF2FF', '#B8C8FA'),
    ('AI Team Member', '(Team-Level)', 'Collaborates across\nteams & projects', '#ECF7F4', '#9AD6C5'),
    ('AI Engineering Team', '(System-Level)', 'Agents collaborate &\norchestrate complex work', '#F3F0FC', '#C9BAF2'),
    ('AI-Native Org', '(Org-Level)', 'Human + AI co-build,\nco-learn, self-evolve', '#0B1554', '#0B1554'),
]
for i, (t, lvl, d, bg, br) in enumerate(evo_stages):
    ex = 250 + i * 344
    rect(ex, 1020, 294, 96, bg, br, 1.6, 10)
    tc = '#FFFFFF' if i == 4 else '#111827'
    dc = '#CBD5E1' if i == 4 else '#4B5563'
    txt(ex + 147, 1046, t, 15.5, tc, 'middle', True)
    txt(ex + 147, 1068, lvl, 11.5, dc, 'middle', True)
    txt(ex + 147, 1094, d, 11, dc, 'middle', False, 1.2)
    if i < 4:
        line(ex + 298, 1068, ex + 338, 1068, '#0B1554', 2, 'arr')

# ==================== BOTTOM VALUE PROPOSITION BAR ====================
rect(24, 1154, 1952, 106, '#0B1554', 'none', 0, 14)
txt(124, 1207, 'Our Value\nProposition', 17, '#FFFFFF', 'middle', True, 1.3)
line(224, 1174, 224, 1240, '#3B4D9B', 1.5)
txt(1100, 1192, 'Knowledge (Know)  +  Understanding (Understand)  +  Memory (Remember)  +  Self-Evolution (Learn)  +  Execution (Act Safely)  =  AI-Native Engineering System', 18, '#FFFFFF', 'middle', True)
txt(1100, 1228, 'Drive E2E development workflow transformation, ultimately achieve higher efficiency, stability and smarter software development.', 14, '#CBD5E1', 'middle', False)

p.append('</svg>')
out = '<REPO_ROOT>/sources/62-ai-native-engineering-system.svg'
with open(out, 'w', encoding='utf-8') as f:
    f.write('\n'.join(p))
print('Wrote', out, len('\n'.join(p)), 'bytes')
