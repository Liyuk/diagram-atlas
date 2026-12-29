# -*- coding: utf-8 -*-
"""Generate Chapter 10: 6 remaining archived tech planning reconstructions (71-76)."""
import xml.sax.saxutils as sx

def esc(s): return sx.escape(s)

class S:
    def __init__(self, w, h, title, subtitle):
        self.p = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">',
            '<defs><marker id="arr" markerWidth="10" markerHeight="10" refX="8" refY="4" orient="auto"><path d="M0 0 L9 4 L0 8 z" fill="#475569"/></marker></defs>',
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="#FAFAF9"/>',
            f'<text x="44" y="46" font-size="22" font-weight="700" fill="#111827">{esc(title)}</text>',
            f'<text x="44" y="72" font-size="13" fill="#4B5563">{esc(subtitle)}</text>',
        ]
    def r(self, x, y, w, h, fill='#FFFFFF', stroke='#DFE3EA', sw=1.4, rx=8, dash=''):
        da = f' stroke-dasharray="{dash}"' if dash else ''
        self.p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>')
    def bar(self, x, y, w, h, fill, rx=3):
        self.p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>')
    def t(self, x, y, s, fs=12.5, c='#111827', a='middle', b=False, lh=1.3):
        fw = ' font-weight="700"' if b else ''
        ls = s.split('\n'); st = fs*lh; top = y - (len(ls)-1)*st/2
        for i, ln in enumerate(ls):
            self.p.append(f'<text x="{x}" y="{top+i*st:.1f}" text-anchor="{a}" font-size="{fs}"{fw} fill="{c}">{esc(ln)}</text>')
    def l(self, x1, y1, x2, y2, stroke='#475569', sw=1.8, arrow=False):
        mk = ' marker-end="url(#arr)"' if arrow else ''
        self.p.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{mk}/>')
    def card(self, x, y, w, h, title, body, acc='#2B5CE6', bg='#FFFFFF', br='#DFE3EA'):
        self.r(x, y, w, h, bg, br, 1.4, 8); self.bar(x, y, w, 5, acc, 2)
        self.t(x+w/2, y+30, title, 14, '#111827', 'middle', True)
        self.t(x+w/2, y+30+(h-34)/2, body, 11.8, '#4B5563', 'middle', False, 1.35)
    def save(self, name):
        self.p.append('</svg>')
        open(f'<REPO_ROOT>/sources/{name}', 'w', encoding='utf-8').write('\n'.join(self.p))
        print('SAVED', name)

# 71. 057 LSFE 2025H1
g = S(1320, 620, '057 · TikTok LSFE 2025H1 技术规划重构', '反向抽取自 057 文档：2024 复盘与挑战应对 → 2025 年度 OKR → H1 前端全链路架构')
g.card(44, 112, 380, 210, '2024 Overall Review', '生服前端业务概览\nSpotlight 核心突破\nLearnings 复盘沉淀\n多国开城与交易闭环初建', '#0F8A6C', '#ECF7F4', '#9AD6C5')
g.card(44, 344, 380, 210, '2024 三维挑战应对', '业务发展：多国多模式并行\n技术挑战：跨端/性能/稳定性\n组织挑战：跨团队协作边界', '#D9533F', '#FDF2F0', '#F2B6AD')
g.l(424, 330, 470, 330, arrow=True)
g.card(476, 112, 370, 442, '2025H1 前端架构演进', '演进思路：\n业务场景抽象 + 底座统一复用\n\n重点业务：\n内容 / POI · 交易导购 · 商家平台 · 达人联盟\n\n全链路分析：\n流量入口 → 承接 → 提单 → 核销', '#2B5CE6', '#EEF2FF', '#B8C8FA')
g.l(846, 330, 892, 330, arrow=True)
g.card(898, 112, 378, 210, '2025 Annual OKR 落点', '稳定运行与资损防控基线\n核心交易链路性能达标\n活动与开国效率持续提升', '#0F172A')
g.card(898, 344, 378, 210, '附录：全业务架构资产', '从 2024 全业务盘点\n承接 2025H1 → 2025H2 → 2026\n形成连续架构演进档案', '#B87314', '#FEF7EB', '#EED09D')
g.save('71-archive-057-lsfe2025h1.svg')

# 72. 098 Lemon8 Growth 2024
g = S(1320, 560, '098 · Lemon8 Growth 2024 技术规划重构', '反向抽取自 098 文档：Value Chain 价值链 · TT Synergy 协同 · SEO 与获客链路')
g.card(44, 120, 286, 360, 'Value Chain & Areas', '2023 总结回顾\n关键指标 (DAU / DNU)\n多国进展拆解\nH2 → 2024 业务规划', '#2B5CE6', '#EEF2FF', '#B8C8FA')
g.l(330, 300, 364, 300, arrow=True)
g.card(368, 120, 286, 360, 'TT Synergy 协同', 'TikTok 站内导流\n锚点与挂载承接\n跨端归因口径对齐\n重点指标闭环追踪', '#0F8A6C', '#ECF7F4', '#9AD6C5')
g.l(654, 300, 688, 300, arrow=True)
g.card(692, 120, 286, 360, 'SEO 与自然增长', '端外站点收录优化\n核心页面 SSR 性能\n结构化数据与外链\n新客转化承接页', '#B87314', '#FEF7EB', '#EED09D')
g.l(978, 300, 1012, 300, arrow=True)
g.card(1016, 120, 260, 360, '新客获客工程流程', 'Acquisition Pipeline\n投放落地页 → 端内承接\n回流与激活链路\nTimeline & 人员排期', '#6D4DC4', '#F3F0FC', '#C9BAF2')
g.save('72-archive-098-lemon8-growth2024.svg')

# 73. 099 Lemon8 Search 2023H2
g = S(1320, 560, '099 · Lemon8 Search 2023H2 技术规划重构', '核心架构升级：全 Lynx 搜索结果页 → 客户端容器嵌套 Lynx 混合架构')
g.card(44, 128, 360, 280, '改造前（2023H1 现状）', '全 Lynx 渲染搜索结果页\n搜索核心页面与卡片\n\n暴露问题：\n首屏与滑动性能瓶颈\n复杂原生能力桥接成本高', '#D9533F', '#FDF2F0', '#F2B6AD')
g.l(404, 268, 468, 268, arrow=True)
g.card(474, 128, 376, 280, '架构升级（2023H2 方案）', '客户端原生容器\n+ 嵌套 Lynx 动态卡片\n\n工程要点：\n• 保证跨容器埋点准确性\n• 已上线优化策略复用\n• 卡片级降级与稳定性兜底', '#2B5CE6', '#EEF2FF', '#B8C8FA')
g.l(850, 268, 914, 268, arrow=True)
g.card(920, 128, 356, 280, '目标与质量保障', '搜索核心数据指标\n首屏与列表流畅度\n搜索质量与稳定性\n工程 Review 闭环', '#0F8A6C', '#ECF7F4', '#9AD6C5')
g.r(44, 444, 1232, 62, '#F4F5F7', '#DFE3EA', 1.2, 8)
g.t(660, 480, '架构判断：原生容器负责稳定与滚动框架，Lynx 负责动态卡片迭代效率，各守擅长边界。', 13, '#4B5563')
g.save('73-archive-099-lemon8-search2023h2.svg')

# 74. 100 Lemon8 Growth 2023H2
g = S(1320, 560, '100 · Lemon8 Growth 2023H2 业务与工程全景', '反向抽取自 100 文档：四大增长抓手 × 新客获客工程蓝图')
for i, (t, b, col, bg, br) in enumerate([
    ('TT 协同（锚点）', 'TikTok 内容导流\n端内挂载与跳转\n转化归因校验', '#2B5CE6', '#EEF2FF', '#B8C8FA'),
    ('SEO 自然流量', '搜索收录与聚合页\n多国语言与 TDK\n端外到端内承接', '#0F8A6C', '#ECF7F4', '#9AD6C5'),
    ('Sharing 社交分享', '裂变分享卡片\n落地页与回流\n社交渠道归因', '#B87314', '#FEF7EB', '#EED09D'),
    ('Push 召回触达', '多场景触达策略\n召回与活跃留存\n防打扰频控边界', '#6D4DC4', '#F3F0FC', '#C9BAF2'),
]):
    g.card(44+i*314, 130, 290, 240, t, b, col, bg, br)
g.r(44, 404, 1232, 96, '#0F172A', 'none', 0, 10)
g.t(660, 440, '统一增长底座：Region DAU & DNU 分国观测  ·  New User Acquisition Process  ·  Biz Blueprint', 15, '#FFFFFF', 'middle', True)
g.t(660, 470, '承接 2023H2 业务现状与挑战，直接支撑 2024 Growth 规划迭代', 12.5, '#CBD5E1')
g.save('74-archive-100-lemon8-growth2023h2.svg')

# 75. 101 Lemon8 FE 2023H2
g = S(1320, 580, '101 · Lemon8 FE 2023H2 价值链与规划架构', '反向抽取自 101 文档：FE Value Chain → H1 Review → H2 Biz / Infra 双线规划')
g.card(44, 118, 1232, 86, 'Lemon8 FE Value Chain（前端价值链）', '覆盖端内体验、多国扩张、搜索与运营平台的全生命周期研发交付', '#0F172A', '#F4F5F7', '#DFE3EA')
g.card(44, 232, 386, 200, 'H1 OKR Brief Review', 'Highlight：关键项目交付\nLowlight：待补短板与教训\n输入 H2 关键挑战清单', '#D9533F', '#FDF2F0', '#F2B6AD')
g.l(430, 332, 466, 332, arrow=True)
g.card(472, 232, 386, 200, 'H2 业务规划（Biz）', '搜索（Search 混合架构）\n运营平台（Opera 能力建设）\n内容 / 增长协同支撑', '#2B5CE6', '#EEF2FF', '#B8C8FA')
g.l(858, 332, 894, 332, arrow=True)
g.card(900, 232, 376, 200, '技术概览与 Workflow', '基础蓝图统一\n研发工作流提效\n稳定性与质量守门', '#0F8A6C', '#ECF7F4', '#9AD6C5')
g.r(44, 466, 1232, 60, '#FFFFFF', '#DFE3EA', 1.2, 8)
g.t(660, 501, '整体目标：业务结果可度量 · 技术蓝图可持续演进 · 团队职责与 Workflow 清晰闭环', 13, '#4B5563')
g.save('75-archive-101-lemon8-fe2023h2.svg')

# 76. 105 国际化前端架构2021年规划[补]
g = S(1320, 580, '105 · 国际化前端架构 2021 规划全景重构', '反向抽取自 105 文档：现状综述 → 愿景路径与 P0/P1 OKR → 基础工程/跨端建设')
g.card(44, 120, 386, 320, '现状综述与趋势问题', '业务场景多产品并行\n工程框架与规范分散\n跨端生态与工具链待统一\n多语言/多区域复杂度攀升', '#475569', '#F1F5F9', '#CBD5E1')
g.l(430, 280, 466, 280, arrow=True)
g.card(472, 120, 386, 320, '愿景、路径与分级 OKR', '长期愿景：统一高效跨端底座\n\n核心 OKR [P0]：主干必达\n重要 OKR [P1]：规模复用\n愿景 OKR：前沿技术储备', '#2B5CE6', '#EEF2FF', '#B8C8FA')
g.l(858, 280, 894, 280, arrow=True)
g.card(900, 120, 376, 150, '基础工程 / 效率', '工程框架统一\n研发工作流规范化\nLynx 开发生态建设', '#0F8A6C', '#ECF7F4', '#9AD6C5')
g.card(900, 290, 376, 150, '跨端建设', '跨端容器与桥接标准\n基础能力复用与稳定性', '#B87314', '#FEF7EB', '#EED09D')
g.r(44, 474, 1232, 56, '#0F172A', 'none', 0, 8)
g.t(660, 507, '历史脉络：2021 工程/跨端奠基 → 2022 架构标准化（第 6 章） → 2024–2026 平台化与 AI-Native', 13.5, '#FFFFFF', 'middle', True)
g.save('76-archive-105-intl-fe2021.svg')
