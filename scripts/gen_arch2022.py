# -*- coding: utf-8 -*-
"""Generate all 7 native-editable SVGs reconstructing 架构图2022.zip."""
import xml.sax.saxutils as sx

def esc(s): return sx.escape(s)

# 2022 Official 6-color Module semantics
PAL = {
    'R': ('#F4A6A6', '#B85A5A', ''),             # 重点投入方向 (红/粉)
    'Y': ('#FCE79B', '#C9A23D', ''),             # 持续建设，长期项目 (黄)
    'G': ('#C2E0B0', '#6A9955', ''),             # 已经建设，低成本维护 (绿)
    'B': ('#B5D2F2', '#5B84B5', ''),             # 基础服务，公共工具 (蓝)
    'X': ('#E5E7EB', '#6B7280', '4,3'),          # 暂未启动 (灰虚线)
    'W': ('#FFFFFF', '#4B5563', ''),             # 无需染色的基本概念 (白)
}

class SVG:
    def __init__(self, w, h, bg='#FFFFFF'):
        self.w, self.h = w, h
        self.p = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">',
            '<defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="4" orient="auto" markerUnits="strokeWidth"><path d="M0 0 L9 4 L0 8 z"/></marker></defs>',
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="{bg}"/>'
        ]
    def rect(self, x, y, w, h, fill='#FFFFFF', stroke='#4B5563', sw=1.2, rx=4, dash=''):
        da = f' stroke-dasharray="{dash}"' if dash else ''
        self.p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>')
    def text(self, x, y, txt, fs=12, color='#1F2329', anchor='middle', bold=False):
        fw = ' font-weight="700"' if bold else ''
        lines = txt.split('\n')
        lh = fs * 1.25
        top = y - (len(lines)-1)*lh/2
        for i, ln in enumerate(lines):
            self.p.append(f'<text x="{x:.1f}" y="{top+i*lh:.1f}" text-anchor="{anchor}" font-size="{fs}"{fw} fill="{color}">{esc(ln)}</text>')
    def line(self, x1, y1, x2, y2, stroke='#475569', sw=1.5, arrow=False, dash=''):
        mk = ' marker-end="url(#arrow)"' if arrow else ''
        da = f' stroke-dasharray="{dash}"' if dash else ''
        self.p.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"{da}{mk}/>')
    def mod(self, x, y, w, h, label, code='W', fs=10.5, rx=5):
        fill, stroke, dash = PAL[code]
        self.rect(x, y, w, h, fill, stroke, 1.2, rx, dash)
        self.text(x+w/2, y+h/2+fs*0.34, label, fs, '#1F2329')
    def grid(self, x, y, w, items, cols, ch=28, gx=6, gy=6, fs=10.0, rx=5):
        cw = (w - gx*(cols-1))/cols
        for i, it in enumerate(items):
            lbl, code = it if isinstance(it, tuple) else (it, 'W')
            r, c = i // cols, i % cols
            self.mod(x + c*(cw+gx), y + r*(ch+gy), cw, ch, lbl, code, fs, rx)
    def legend2022(self, x=24, y=14):
        self.text(x, y+12, '针对Module统一标注含义', 11, '#1F2329', 'start', True)
        items = [('R','重点投入方向'),('Y','持续建设，长期项目'),('G','已经建设，低成本维护'),('B','基础服务，公共工具'),('X','暂未启动'),('W','无需染色的基本概念')]
        for i, (c, txt) in enumerate(items):
            col, row = i % 2, i // 2
            bx, by = x + col*166, y + 20 + row*24
            self.mod(bx, by, 38, 17, '', c, 9, 2)
            self.text(bx+46, by+12, txt, 10, '#1F2329', 'start')
    def save(self, path):
        self.p.append('</svg>')
        s = '\n'.join(self.p)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(s)
        print('Saved', path, len(s), 'bytes')

# ==================== 1. 社区业务前端架构图 (arch2022_1) ====================
g = SVG(1680, 1140)
g.legend2022(28, 16)
g.text(840, 56, '社区业务前端架构图（2022 还原）', 24, bold=True)

# 业务层
g.rect(28, 108, 1624, 412, '#F9FAFB', '#6B7280', 1.4, 6)
g.text(840, 128, '业务层', 14, bold=True)

# C端
g.rect(44, 140, 1592, 240, '#FFFFFF', '#9CA3AF', 1.2, 4, '4,3')
g.text(64, 260, 'C端', 13, bold=True)

# Lemon8
g.rect(86, 152, 756, 216, '#F4FBF6', '#6A9955', 1.2, 4)
g.text(464, 170, 'Lemon8', 13, bold=True)
l8_cols = [
    ('消费侧', [('发现页','Y'),('推人页','Y'),('站内信','Y'),('多国家','R'),('定制资源位','Y'),('反馈页','Y')]),
    ('搜索', [('多入口','Y'),('搜索首屏/SUG','Y'),('搜索结果页','R'),('搜索彩蛋','Y'),('定制混排卡片','Y'),('阿拉丁卡片','Y')]),
    ('创作侧', [('魔方征稿/抽奖','Y'),('测肤玩法','R'),('换发色玩法','Y'),('模板快速发文','Y'),('TT授权SDK','R'),('PC创作站点','X')]),
    ('Web', [('Feed/首页','W'),('文章/用户/话题','W'),('搜索功能','W'),('Discover页','W'),('热点词聚合页','Y'),('法务/举报','W')]),
    ('UG', [('多国家裂变','R'),('SEO','Y'),('投放落地页','Y'),('营销','Y'),('回流页','Y'),('导流','Y')]),
]
for i, (t, its) in enumerate(l8_cols):
    cx = 98 + i*128
    g.rect(cx, 180, 120, 178, '#FFFDF5', '#9CA3AF', 1.0, 4, '3,2')
    g.text(cx+60, 196, t, 11, bold=True)
    g.grid(cx+6, 204, 108, its, 1, ch=21, gy=4, fs=9.2)
g.rect(738, 180, 92, 84, '#FFFFFF', '#9CA3AF', 1.0, 4, '3,2')
g.text(784, 210, '商业化', 11, bold=True); g.text(784, 232, '筹备中', 10, '#4E5969')
g.rect(738, 272, 92, 86, '#FFFFFF', '#9CA3AF', 1.0, 4, '3,2')
g.text(784, 304, '电商', 11, bold=True); g.text(784, 326, '未来计划中', 10, '#4E5969')

# Helo
g.rect(860, 152, 764, 216, '#F4FBF6', '#6A9955', 1.2, 4)
g.text(1242, 170, 'Helo', 13, bold=True)
h_cols = [
    ('社媒', [('新鲜事活动','Y'),('活动规模化','R'),('话题页重构','R'),('话题PK','W'),('话题管理','W'),('热点话题','R')]),
    ('创作者', [('作者中心','W'),('作者学院','W'),('作者变现','W'),('能力证明','W'),('社区大使','W'),('Insights','W')]),
    ('主端', [('法务规则页','W'),('反馈功能','W'),('内容举报','W'),('头像挂件','W'),('注销功能','W'),('公益活动','Y')]),
    ('Web', [('账号登录/授权','W'),('创作者后台','W'),('文章详情页','W'),('话题详情页','W'),('用户详情页','W'),('站点首页','W')]),
    ('UG', [('多国家裂变','R'),('钱包页面','W'),('节日活动','R'),('回流页','W'),('SEO','Y'),('导流','W')]),
]
for i, (t, its) in enumerate(h_cols):
    cx = 872 + i*128
    g.rect(cx, 180, 120, 178, '#FFFDF5', '#9CA3AF', 1.0, 4, '3,2')
    g.text(cx+60, 196, t, 11, bold=True)
    g.grid(cx+6, 204, 108, its, 1, ch=21, gy=4, fs=9.2)
for j, (t, st) in enumerate([('商业化','进行中'),('电商','未来计划中'),('直播','未来计划中')]):
    g.rect(1512, 180+j*60, 100, 54, '#FFFFFF', '#9CA3AF', 1.0, 4, '3,2')
    g.text(1562, 202+j*60, t, 10.5, bold=True); g.text(1562, 220+j*60, st, 9.5, '#4E5969')

# B端
g.rect(44, 392, 1592, 114, '#FFFFFF', '#9CA3AF', 1.2, 4, '4,3')
g.text(64, 449, 'B端', 13, bold=True)
g.rect(86, 404, 622, 90, '#FFFDF5', '#9CA3AF', 1.0, 4)
g.text(397, 420, 'Opera', 11.5, bold=True)
g.grid(96, 428, 602, [('统一登录','W'),('权限系统','W'),('操作日志','W'),('多国家','W'),('小程序','W'),('Oncall','W'),('搜索功能','R'),('文章管理/详情','Y'),('用户管理/详情','Y'),('话题管理/详情','Y'),('URL/Schema','W'),('客户端干预/配置','R')], 6, ch=26, gx=6, gy=6, fs=9.0)
g.rect(720, 404, 122, 90, '#FFFDF5', '#9CA3AF', 1.0, 4)
g.text(781, 420, 'IMC', 11.5, bold=True)
g.grid(730, 428, 102, [('Push','W'),('EDM','W')], 1, ch=26, gy=6, fs=9.5)
g.rect(860, 404, 764, 90, '#FFFDF5', '#9CA3AF', 1.0, 4)
g.text(1242, 420, 'TheCat', 11.5, bold=True)
g.grid(870, 428, 744, [('统一登录','W'),('权限系统','W'),('操作日志','W'),('多国家功能','W'),('搜索功能','W'),('用户文章/话题','W'),('Oncall','W'),('Push','W'),('热点生产','Y'),('热点审核/送审','Y'),('热点话题趋势','Y'),('话题Cluster聚合','Y'),('站内信','W'),('Banner','W'),('弹窗','W'),('BEE配置','W')], 8, ch=26, gx=5, gy=6, fs=8.4)

# 业务抽象层
g.rect(28, 540, 1624, 300, '#F4FBF6', '#6A9955', 1.3, 6)
g.text(840, 560, '业务抽象层', 14, bold=True)
abs_cols = [
    ('WebView', [('JSBridge/鹊桥','Y'),('Schema/OpenUrl','Y'),('WebView Params','Y'),('Framework/Mickey','Y'),('离线化 Gecko','B'),('Slardar(Web)','B'),('TEA埋点','B'),('CSR/模板生成','Y'),('Node SSR','Y')]),
    ('Lynx', [('React Lynx','R'),('Speedy/编译器','B'),('X-Element','Y'),('定制Schema注册','Y'),('业务组件库','Y'),('Lynx Devtools','B'),('GlobalProps透参','B'),('Fallback兜底','Y'),('兼容与升级策略','R')]),
    ('Native', [('Gecko/Falcon SDK','B'),('JSBridge鉴权','Y'),('Lynx SDK','B'),('Spark SDK','B'),('Hybrid Monitor','B'),('容器预加载/缓存','Y'),('请求预加载/缓存','Y'),('TNC/自动切流','Y'),('图片缓存共享','X')]),
    ('Web(PC)', [('SPA/MPA/Prefetch','G'),('Homepage','G'),('账号登录','G'),('多媒体/音视频','X'),('富文本编辑器','X'),('PC组件库','X'),('点播/直播 Player','G'),('Markdown/CMS','G'),('安全/反爬','Y')]),
    ('Wap(Mobile)', [('PWA/SW Cache','G'),('首刷SSR/切CSR','G'),('GrowthSDK','G'),('SEO/AMP/热词','G'),('移动端组件库','G'),('Universal Link','G'),('账号授权','G'),('meta识别','G'),('Google Push','X')]),
    ('中后台', [('SSO/飞书SSO','G'),('权限系统/Kani','G'),('操作日志/天穹','G'),('可配置表单','R'),('Semi Design','G'),('URL解析/Schema','G'),('敏捷流程/审批','G'),('环境分离','G'),('多国多机房','G')]),
]
for i, (t, its) in enumerate(abs_cols):
    cx = 44 + i*268
    g.rect(cx, 574, 252, 252, '#FFFFFF', '#9CA3AF', 1.1, 4)
    g.text(cx+126, 592, t, 12, bold=True)
    g.grid(cx+10, 602, 232, its, 1, ch=20, gy=4, fs=9.4)

# 基础架构层
g.rect(28, 860, 1624, 256, '#EFF6FF', '#5B84B5', 1.3, 6)
g.text(840, 880, '基础架构层', 14, bold=True)
g.rect(44, 894, 260, 206, '#FFFFFF', '#5B84B5', 1.1, 4); g.text(174, 910, '质量建设（监控 / 报警）', 11, bold=True)
g.grid(54, 920, 240, [('Slardar','B'),('数据口径','Y'),('TEA','B'),('报警机器人','Y'),('Grafana','B'),('报警规则','Y'),('Metrics','B'),('工作流报警','Y'),('Nemo','B'),('线上异常','Y'),('Logger','Y'),('定期观测','Y'),('GSC/GA','B'),('问题指派','Y')], 2, ch=21, gy=4, fs=8.8)

g.rect(318, 894, 152, 206, '#FFFFFF', '#5B84B5', 1.1, 4); g.text(394, 910, '安全', 11, bold=True)
g.grid(328, 920, 132, [('DDoS/WAF','G'),('代码合规扫描','G'),('Shark/反作弊','G'),('反爬/人机校验','G'),('CSRF/XSS','G'),('白盒扫描','G'),('TCPY改造','G'),('权限合规','G')], 1, ch=19, gy=3, fs=8.8)

g.rect(484, 894, 152, 206, '#FFFFFF', '#5B84B5', 1.1, 4); g.text(560, 910, '性能/体验', 11, bold=True)
g.grid(494, 920, 132, [('APM监控','B'),('白屏耗时','Y'),('页面有展率','R'),('漏斗转化','Y'),('FCP/TTI','Y'),('LCP/CLS','Y'),('Maiev评测','Y'),('帧率/卡顿','Y')], 1, ch=19, gy=3, fs=8.8)

g.rect(650, 894, 168, 206, '#FFFFFF', '#5B84B5', 1.1, 4); g.text(734, 910, '跨端建设', 11, bold=True)
g.grid(660, 920, 148, [('容器统一/Spark','R'),('Bridge一致性','Y'),('Schema一致性','Y'),('离线化基建','G'),('预加载/预请求','Y'),('跨产品一致性','R'),('Open Platform','Y'),('组件库建设','Y')], 1, ch=19, gy=3, fs=8.8)

g.rect(832, 894, 164, 206, '#FFFFFF', '#5B84B5', 1.1, 4); g.text(914, 910, '基础架构', 11, bold=True)
g.grid(842, 920, 144, [('Mickey/Eden','R'),('ByteCycle/Devops','B'),('BOE/PPE','B'),('Nodejs/Docker','B'),('CDN/TLB','B'),('PaaS/FaaS','B'),('Garfish','G'),('esbuild/rollup','G')], 1, ch=19, gy=3, fs=8.8)

# 右侧 6 个小块 (SEO / 魔方 / D2C / Design System / 运营效率 / 多媒体)
sub6 = [
    ('SEO', [('TDK','G'),('Indexing','R'),('AMP','G'),('拓词/热点','G'),('GSC','B'),('SSR','B')]),
    ('魔方', [('Actions','G'),('Components','G'),('Magic API','G'),('Analysis','G'),('OpenUrl','G'),('Server API','G')]),
    ('D2C', [('Pendah','G'),('Figma2Code','G'),('Deploy','G'),('GenCode','G'),('组件映射','G'),('逻辑简化','G')]),
    ('Design System', [('Color','Y'),('Fonts','Y'),('Icons','Y'),('Components','Y'),('编译与加载','Y'),('App/Lynx/H5','Y')]),
    ('运营效率', [('微前端','G'),('BFF','G'),('小程序','G'),('TCC','G'),('多机房','G'),('多国化','R')]),
    ('多媒体', [('Uploader','G'),('Player','G'),('Editor','G'),('ImageEditor','G'),('VideoEditor','X'),('Cache/Prefetch','G')]),
]
for i, (t, its) in enumerate(sub6):
    r, c = i // 3, i % 3
    bx, by = 1012 + c*210, 894 + r*106
    g.rect(bx, by, 200, 98, '#FFFFFF', '#9CA3AF', 1.0, 4)
    g.text(bx+100, by+15, t, 10.5, bold=True)
    g.grid(bx+8, by+22, 184, its, 2, ch=20, gx=5, gy=4, fs=8.8)

g.save('/tmp/feishu-diagrams-showcase/arch2022-1.svg')

# ==================== 2. SEO业务&技术架构图 (arch2022_2) ====================
g = SVG(1480, 1060)
g.legend2022(28, 16)
g.text(740, 56, 'SEO 业务&技术架构图（2022 还原）', 24, bold=True)
# Workflow
g.rect(28, 108, 1424, 80, '#F9FAFB', '#9CA3AF', 1.2, 6)
g.text(740, 128, 'Search Engine Workflow (e.g. Google Search)', 12.5, bold=True)
wf = [('Crawling','R'),('Indexing','Y'),('Ranking','B'),('Imprs/Clicks','G')]
for i, (lbl, c) in enumerate(wf):
    bx = 78 + i*350
    g.mod(bx, 140, 270, 36, lbl, c, 12.5)
    if i < 3:
        g.line(bx+272, 158, bx+348, 158, '#475569', 1.8, True)
# Product
g.rect(28, 202, 1424, 114, '#FFFDF5', '#C9A23D', 1.2, 6)
g.text(740, 222, 'Product', 12.5, bold=True)
g.rect(48, 234, 710, 70, '#FEF9E7', '#C9A23D', 1.0, 4, '3,2'); g.text(403, 250, 'Lemon8 (WAP)', 11, bold=True)
g.grid(60, 258, 686, ['Feed','User','Article','Hashtag','Search','Comment','Search Results','AMP Story','Discover'], 6, ch=19, gx=5, gy=4, fs=8.8)
g.rect(778, 234, 654, 70, '#FEF9E7', '#C9A23D', 1.0, 4, '3,2'); g.text(1105, 250, 'Helo (PC Web / WAP)', 11, bold=True)
g.grid(790, 258, 630, ['HomePage','Studio','User','Article','Hashtag','AMP Story','Discover'], 5, ch=19, gx=5, gy=4, fs=8.8)
# 站内能力
g.rect(28, 330, 1424, 66, '#FFFFFF', '#6B7280', 1.1, 6, '4,3')
g.text(98, 366, '站内能力\nFeatures', 11, bold=True)
g.grid(164, 346, 1270, [('搜索结果聚合页','Y'),('话题内容聚合页','Y'),('PC/Mobile响应式','G'),('站内评论','G'),('onelink导流','G'),('站点首页','G'),('登录态','X')], 7, ch=32, gx=8, fs=10)
# 基础建设
g.rect(28, 410, 1424, 152, '#F4FBF6', '#6A9955', 1.2, 6)
g.text(98, 488, '基础建设\nFoundation', 11, bold=True)
g.rect(164, 424, 240, 124, '#E8F5E9', '#6A9955', 1.0, 4, '3,2'); g.text(284, 440, '数据观测', 11, bold=True)
g.grid(176, 448, 216, [('Google Search Console','B'),('Google Analysis','B'),('TEA SEO导流','G'),('Ahrefs, etc.','B')], 1, ch=21, gy=4, fs=9.2)
g.rect(420, 424, 410, 124, '#E8F5E9', '#6A9955', 1.0, 4, '3,2'); g.text(625, 440, 'Sitemap', 11, bold=True)
g.grid(432, 448, 386, [('视频详情页','G'),('文章详情页','G'),('话题详情页','G'),('用户详情页','G'),('搜索聚合','G'),('话题聚合','G'),('AMP','Y'),('Discover','R')], 2, ch=21, gx=6, gy=4, fs=9.2)
g.rect(846, 424, 588, 124, '#E8F5E9', '#6A9955', 1.0, 4, '3,2'); g.text(1140, 440, '基础优化', 11, bold=True)
g.grid(858, 448, 564, [('全站内链铺设','G'),('TDK规范化','G'),('URL语义化','G'),('canonical设置','G'),('标签语义化','G'),('Robot.txt','G'),('外链nofollow','G'),('消除soft 404','Y'),('清理500','Y'),('PWA落地','G'),('全站SSR','G')], 3, ch=21, gx=6, gy=4, fs=9.2)
# 技术探索
g.rect(28, 576, 1424, 198, '#FAF8FD', '#8B6BB8', 1.2, 6)
g.text(98, 676, '技术探索\nTech Explorer', 11, bold=True)
tech_ex = [
    ('Rebranding/Redirect', [('301 redirect','G'),('GSC提交','G'),('新旧Sitemap','G'),('Owner认证','G')]),
    ('多国化', [('内链带region','G'),('CDN域名分流','G'),('canonical region','G'),('hreflang多语言','G'),('多语言TDK','G')]),
    ('Indexing API', [('top query拓词','Y'),('top query AMP','Y'),('API quota','Y'),('定时Hive提交','X')]),
    ('JSON-LD', [('Breadcrumb','G'),('文章结构化','G'),('视频结构化','G'),('图片结构化','G')]),
    ('AMP', [('AMP Story聚合','G'),('AMP Web页','Y'),('Cache更新','X')]),
    ('Performance', [('LCP','G'),('CLS','Y'),('网络优化','X')]),
    ('转化App DNU', [('蒙层引导下载','G'),('强制引导下载','X'),('裂变活动','X')]),
    ('工程化', [('SEO CI/CD','X'),('SSR Cache/SSG','X'),('Libra A/B','Y'),('独立SEO集群','X'),('日志/监控/报警','Y'),('Bot机制梳理','X')]),
]
for i, (t, its) in enumerate(tech_ex):
    r, c = i // 4, i % 4
    bx, by = 164 + c*320, 588 + r*88
    g.rect(bx, by, 308, 80, '#F3EEFA', '#9CA3AF', 1.0, 4, '3,2')
    g.text(bx+154, by+15, t, 10.5, bold=True)
    g.grid(bx+8, by+22, 292, its, 2 if len(its)<=4 else 3, ch=22, gx=5, gy=4, fs=8.8)
# 内容探索
g.rect(28, 788, 1424, 118, '#FEF5F5', '#B85A5A', 1.2, 6)
g.text(98, 848, '内容探索\nContent Explorer', 11, bold=True)
for i, (t, its) in enumerate([
    ('E-A-T backlink', [('专业性','Y'),('权威性','Y'),('可信赖','Y')]),
    ('站内内容', [('具有权威性','X'),('高CES互动','X'),('高流量内容','X'),('站内活动外放','X'),('强吸引力','X'),('爆款话题','X')]),
    ('Keyword/拓词', [('Google Trends','G'),('Ins/Twitter','Y'),('Ahrefs分析','X'),('Rel Keywords','X'),('站内Trends','Y'),('High Quality','Y')]),
    ('Data/Recommend', [('词汇生成器','X'),('特征向量','X'),('用户画像','X')]),
]):
    bx = 164 + i*320
    g.rect(bx, 800, 308, 94, '#FDECEC', '#B85A5A', 1.0, 4, '3,2')
    g.text(bx+154, 816, t, 10.5, bold=True)
    g.grid(bx+8, 824, 292, its, 2 if len(its)>3 else 1, ch=19, gx=5, gy=4, fs=8.8)
# 基础服务
g.rect(28, 920, 1424, 122, '#EFF6FF', '#5B84B5', 1.2, 6)
g.text(98, 982, '基础服务\nServices', 11, bold=True)
g.rect(164, 932, 1270, 52, '#DCEBFC', '#5B84B5', 1.0, 4); g.text(799, 946, 'Bytedance', 10.5, bold=True)
g.grid(176, 952, 1246, [('Goofy','B'),('Dorado/Hive','B'),('TOS','B'),('Gulu','B'),('MySQL','B'),('Mickey','B'),('TCE','B'),('Metrics','B'),('Slardar','B'),('Nemo','B'),('SCM','B'),('TLB','B'),('CDN','B')], 13, ch=24, gx=4, fs=8.4)
g.rect(164, 992, 1270, 40, '#DCEBFC', '#5B84B5', 1.0, 4); g.text(799, 1005, 'Third-Party', 10.5, bold=True)
g.grid(176, 1011, 1246, [('Google Search Console / Indexing API','B'),('Google Analytics','B'),('AppsFlyer','B'),('Ahrefs','B')], 4, ch=17, gx=8, fs=8.8)
g.save('/tmp/feishu-diagrams-showcase/arch2022-2.svg')

# ==================== 3. Cross-Platform Architecture (arch2022_3) ====================
g = SVG(1480, 1140)
g.legend2022(28, 16)
g.text(740, 56, 'Cross-Platform Architecture（2022 还原）', 24, bold=True)
# Product
g.rect(28, 104, 1424, 58, '#FFFFFF', '#6B7280', 1.2, 6)
g.text(740, 120, 'Product', 11.5, bold=True)
g.mod(48, 128, 680, 26, 'Lemon8', 'G', 12); g.mod(752, 128, 680, 26, 'Helo', 'G', 12)
# Business
g.rect(28, 174, 1424, 106, '#FFFDF5', '#C9A23D', 1.2, 6)
g.text(740, 190, 'Business', 11.5, bold=True)
g.rect(48, 200, 680, 68, '#FEF9E7', '#C9A23D', 1.0, 4); g.text(388, 214, 'WebView', 11, bold=True)
g.grid(58, 222, 660, ['magic activity','special festival','routine features','privacy','report','landing page','authorization','etc.'], 4, ch=19, gx=6, gy=4, fs=8.8)
g.rect(752, 200, 680, 68, '#FEF9E7', '#C9A23D', 1.0, 4); g.text(1092, 214, 'Lynx', 11, bold=True)
g.grid(762, 222, 660, ['feed card','banner card','full page','hybrid page','rich application','dynamic icon','animation','etc.'], 4, ch=19, gx=6, gy=4, fs=8.8)
# Foundation (Left col, Center FE Runtime + Native, Right col)
g.rect(28, 294, 1424, 558, '#F9FAFB', '#6B7280', 1.2, 6)
g.text(740, 312, 'Foundation', 12.5, bold=True)
# Left side
g.rect(46, 326, 208, 134, '#E8F5E9', '#6A9955', 1.1, 4); g.text(150, 344, 'Data Platform', 11, bold=True)
g.grid(58, 354, 184, [('Aeolus','B'),('TEA','B'),('Libra A/B test','G')], 1, ch=26, gy=6, fs=9.5)
g.rect(46, 474, 208, 152, '#E8F5E9', '#6A9955', 1.1, 4); g.text(150, 492, 'Devtools', 11, bold=True)
g.grid(58, 502, 184, [('Chrome Devtools','B'),('Lynx Devtools','B'),('Charles','B'),('vconsole','B')], 1, ch=24, gy=6, fs=9.5)
g.rect(46, 640, 208, 198, '#FDECEC', '#B85A5A', 1.1, 4); g.text(150, 658, 'Workflow', 11, bold=True)
g.grid(58, 668, 184, [('Git flow','G'),('ByteCycle/Devops','B'),('CI/CD','B'),('Lint','G'),('Performance','Y'),('Security','G'),('Debug tools','B')], 1, ch=20, gy=3, fs=9.0)
# Right side
g.rect(1226, 326, 208, 152, '#E8F5E9', '#6A9955', 1.1, 4); g.text(1330, 344, 'APM', 11, bold=True)
g.grid(1238, 354, 184, [('Native Slardar','B'),('Hybrid Monitor','B'),('Business Log','Y'),('Tech Log','Y')], 1, ch=24, gy=6, fs=9.5)
g.rect(1226, 492, 208, 146, '#FDECEC', '#B85A5A', 1.1, 4); g.text(1330, 510, 'Dev Platform', 11, bold=True)
g.grid(1238, 520, 184, [('Testing','Y'),('Proxy','Y'),('Mock','Y'),('Sandbox','X')], 1, ch=23, gy=5, fs=9.5)
g.rect(1226, 652, 208, 186, '#E8F5E9', '#6A9955', 1.1, 4); g.text(1330, 670, 'Mid-Platform', 11, bold=True)
g.grid(1238, 680, 184, [('Lynx','B'),('React Lynx','B'),('Spark','B'),('Gecko','B'),('JSB/Queqiao','G'),('Schema/Roma','Y'),('Magic','Y')], 1, ch=19, gy=3, fs=9.0)
# Center top: FE Runtime
g.rect(272, 326, 936, 224, '#EFF6FF', '#5B84B5', 1.1, 4, '4,3'); g.text(740, 344, 'FE Runtime', 12, bold=True)
g.mod(292, 354, 896, 26, 'Business Code', 'Y', 11)
g.rect(292, 388, 896, 46, '#F3EEFA', '#8B6BB8', 1.0, 4); g.text(740, 400, 'Services', 10, bold=True)
g.grid(304, 406, 872, [('Gecko','R'),('TCE','B'),('CDN','B'),('TLB','B')], 4, ch=22, gx=12, fs=9.8)
g.rect(292, 442, 896, 46, '#FDECEC', '#B85A5A', 1.0, 4); g.text(740, 454, 'Functions', 10, bold=True)
g.grid(304, 460, 872, [('i18n','Y'),('JSB','Y'),('Schema','Y'),('Log','G'),('Props','Y'),('Sentry','B'),('Permission','G')], 7, ch=22, gx=6, fs=9.2)
g.mod(292, 494, 896, 22, 'JS Runtime / UI Thread', 'B', 10.5)
g.grid(292, 522, 896, [('Vendor','G'),('Common','G'),('Lib','G')], 3, ch=22, gx=12, fs=9.8)
# Center bottom: Native
g.rect(272, 566, 936, 272, '#F4FBF6', '#6A9955', 1.1, 4, '4,3'); g.text(740, 584, 'Native', 12, bold=True)
g.rect(292, 594, 896, 74, '#FEF9E7', '#C9A23D', 1.0, 4); g.text(740, 608, 'Render', 10.5, bold=True)
g.grid(304, 616, 872, [('WebView','G'),('BDWebView','G'),('Lynx','G'),('Spark-Lynx','R'),('BD-Lynx','G'),('UGWebView','G'),('Spark-WebView','X'),('etc.','W')], 4, ch=21, gx=8, gy=4, fs=9.2)
g.rect(292, 682, 220, 144, '#DCEBFC', '#5B84B5', 1.0, 4); g.text(402, 698, 'Feature SDK', 10.5, bold=True)
g.grid(304, 706, 196, [('Gecko/Falcon','B'),('JSBridge','Y'),('Lynx SDK','B'),('Slardar','B'),('X-Element','R')], 1, ch=20, gy=4, fs=9.0)
g.rect(532, 682, 416, 144, '#FDECEC', '#B85A5A', 1.0, 4); g.text(740, 698, 'Adapter', 10.5, bold=True)
g.grid(544, 706, 392, [('Schema','Y'),('JSB','Y'),('Prefetch','Y'),('Preload','Y'),('Image','X'),('Login','Y'),('Storage','G'),('Monitor','B'),('Logger','G')], 3, ch=28, gx=8, gy=6, fs=9.2)
g.rect(968, 682, 220, 144, '#E8F5E9', '#6A9955', 1.0, 4); g.text(1078, 698, 'System', 10.5, bold=True)
g.grid(980, 706, 196, [('Settings','Y'),('TNC','G'),('Database','G'),('KV','G'),('Cache','Y'),('Thread Pool','G')], 1, ch=17, gy=3, fs=8.8)
g.line(512, 754, 532, 754, '#475569', 1.6, True)
g.line(968, 754, 948, 754, '#475569', 1.6, True)
g.line(740, 682, 740, 668, '#475569', 1.6, True)
# Cross-Platform Dev System
g.rect(28, 868, 1424, 248, '#F9FAFB', '#6B7280', 1.2, 6)
g.text(740, 886, 'Cross-Platform Dev System', 12.5, bold=True)
g.rect(48, 898, 1384, 62, '#DCEBFC', '#5B84B5', 1.0, 4); g.text(108, 932, 'Components', 10.5, bold=True)
g.grid(168, 906, 1250, [('Design System','Y'),('App/Lynx/H5 Components','B'),('Third-Party Lib','B'),('Tools Lib','B'),('BD-xxx etc.','B'),('Universal Link / AppLink','G')], 5, ch=21, gx=8, gy=4, fs=9.0)
g.rect(48, 970, 1384, 42, '#F9FAFB', '#6B7280', 1.0, 4); g.text(108, 994, 'Architecture', 10.5, bold=True)
g.grid(168, 979, 1250, [('Lynx Dev','B'),('Mickey Eco-sys','B'),('Remote Debugging','B'),('Magic Dev','Y'),('UG Dev','Y')], 5, ch=24, gx=8, fs=9.2)
# 5 Pillars
pillars = [
    ('User Experience', 'Core Data Metrics\nTech Data Metrics\nUser Feedback'),
    ('Performance', 'Slardar\nAnti-deterioration\nLighthouse\nData Insights'),
    ('Stability', 'Monitor\nAlarm\nFallback'),
    ('Cost', 'Schedule\nProcess Quality\nOnline Quality'),
    ('Security', 'DDoS\nCSRF\nXSS\nShark'),
]
g.line(48, 1034, 1432, 1034, '#6A9955', 5, True)
for i, (t, body) in enumerate(pillars):
    px = 186 + i*276
    g.text(px, 1024, t, 11, bold=True)
    g.text(px, 1072, body, 9.5, '#374151')
    if i < 4:
        g.line(px+138, 1038, px+138, 1106, '#9CA3AF', 1.0, False, '3,3')
g.save('/tmp/feishu-diagrams-showcase/arch2022-3.svg')

# ==================== 4. 工程研发链路 (arch2022_4) ====================
g = SVG(1480, 560)
g.legend2022(28, 16)
g.text(740, 62, '工程研发链路（2022 还原）', 26, bold=True)
stages = [
    ('DEV', 28, 444, '#FEF9E7', '#C9A23D'),
    ('CI', 482, 152, '#E6F4EC', '#4E9A6F'),
    ('TESTING', 644, 152, '#E8F0FA', '#5B84B5'),
    ('MR / RELEASE', 806, 152, '#FDECEC', '#B85A5A'),
    ('STAGING', 968, 152, '#E8F0FA', '#5B84B5'),
    ('DEPLOY', 1130, 152, '#F3EEFA', '#8B6BB8'),
    ('PRODUCTION', 1292, 160, '#DCEBFC', '#4A7EB8'),
]
for name, x, w, fill, stroke in stages:
    g.rect(x, 120, w, 38, fill, stroke, 1.4, 4)
    g.text(x+w/2, 144, name, 13, bold=True)
    g.rect(x, 164, w, 314, fill, stroke, 1.2, 6, '4,3')

# DEV rows
dev_rows = [
    ('业务抽象', [('功能抽象SDK','G'),('离线化方案','G'),('多语言方案','G')]),
    ('UI/Utils', [('UI组件库','Y'),('函数库','G'),('工具脚本','G')]),
    ('框架', [('Mickey(Eden)','R'),('Eden','B'),('Jupiter(MWA)','B')]),
    ('技术栈', [('Native(iOS/And)','Y'),('React','B'),('Lynx','R')]),
]
for i, (lbl, its) in enumerate(dev_rows):
    ry = 194 + i*70
    g.text(68, ry+22, lbl, 11, bold=True)
    g.grid(108, ry, 352, its, 3, ch=48, gx=8, fs=10.0, rx=8)

# Other columns
g.grid(498, 194, 120, [('Lint','G'),('Build','G'),('Unit Test','G'),('Argus CI','G'),('自动化测试','X')], 1, ch=44, gy=12, fs=10.5, rx=8)
g.grid(660, 194, 120, [('自测','G'),('Code Review','Y'),('BOE','X'),('原子服务','Y')], 1, ch=44, gy=12, fs=10.5, rx=8)
g.grid(822, 194, 120, [('Check List','G'),('ByteBus','B'),('SCM','B')], 1, ch=44, gy=12, fs=10.5, rx=8)
g.grid(984, 194, 120, [('PPE','G'),('回归测试','G')], 1, ch=44, gy=12, fs=10.5, rx=8)
g.grid(1146, 194, 120, [('Goofy','B'),('TCE','B'),('Gecko','B'),('Bolt','Y'),('Serverless','B')], 1, ch=44, gy=12, fs=10.5, rx=8)
g.grid(1308, 194, 128, [('Slardar','B'),('TEA','B'),('Nemo','B'),('Argos(Metrics)','B'),('Grafana','B')], 1, ch=44, gy=12, fs=10.5, rx=8)

# Bottom arrows
g.rect(28, 492, 444, 42, '#FDB96D', '#C97B2B', 1.2, 6); g.text(250, 518, 'Codebase', 13, bold=True)
g.rect(482, 492, 152, 42, '#FDB96D', '#C97B2B', 1.2, 6); g.text(558, 518, 'Gitlab', 13, bold=True)
g.rect(644, 492, 808, 42, '#F99D32', '#C97B2B', 1.2, 6); g.text(1048, 518, 'DevOps  |  ByteCycle', 13, bold=True)
g.save('/tmp/feishu-diagrams-showcase/arch2022-4.svg')

# ==================== 5. 运营平台架构图 (arch2022_5) ====================
g = SVG(1480, 1140)
g.legend2022(28, 16)
g.text(740, 56, '运营平台架构图（2022 还原）', 24, bold=True)
# Right WorkFlow sidebar
g.rect(1284, 108, 168, 1004, '#F9FAFB', '#6B7280', 1.2, 6)
g.text(1368, 128, 'WorkFlow', 12, bold=True)
wf_boxes = [
    (142, 174, '#DCEBFC', 'Data Analysis TEA', [('行为分析','B'),('数据埋点','B'),('热力图','W'),('行为细查','W')]),
    (332, 174, '#DCEBFC', 'APM Slardar', [('PV/UV','G'),('自定义日志','Y'),('错误率','W'),('报警','Y')]),
    (522, 144, '#E8F5E9', 'Metrics/Grafana', [('日志','G'),('logid','W'),('报警','Y')]),
    (682, 180, '#E8F5E9', 'Nemo', [('dump','G'),('cpu','G'),('mem','G'),('heap','G')]),
    (878, 218, '#FDECEC', 'ByteCycle', [('SCM','G'),('原子服务','Y'),('流程卡点','Y'),('快速上线','G'),('快速回滚','G')]),
]
for y, h, fill, title, its in wf_boxes:
    g.rect(1300, y, 136, h, fill, '#6B7280', 1.1, 4)
    g.text(1368, y+18, title, 10.5, bold=True)
    g.grid(1312, y+28, 112, its, 1, ch=27, gy=6, fs=9.5)

# Main area x=28..1264
g.rect(28, 108, 1236, 74, '#F9FAFB', '#6B7280', 1.2, 6); g.text(78, 148, 'User', 12, bold=True)
g.grid(126, 128, 1110, ['PM','OP','Frontend','Backend','Data','Android','iOS','QA','TNS'], 9, ch=32, gx=12, fs=10.5)

g.rect(28, 194, 1236, 56, '#FFFDF5', '#C9A23D', 1.2, 6); g.text(78, 226, 'Product', 12, bold=True)
g.mod(126, 206, 540, 32, 'Lemon8', 'Y', 12); g.mod(686, 206, 550, 32, 'Helo', 'Y', 12)

g.rect(28, 264, 1236, 396, '#FFFFFF', '#6B7280', 1.2, 6, '4,3')
g.text(78, 304, 'Platform', 11.5, bold=True); g.text(78, 490, 'Function', 11.5, bold=True)
# Opera
g.rect(126, 278, 554, 368, '#F9FAFB', '#9CA3AF', 1.1, 4); g.text(403, 296, 'Opera', 12, bold=True)
g.mod(146, 308, 92, 26, 'PC Web', 'W', 10); g.mod(248, 308, 92, 26, '小程序', 'W', 10)
for i, (t, its) in enumerate([('搜索',['文章','用户','话题','URL']),('用户',['info','线索库','用户库','用户标签']),('文章',['boost','level','visibility','expired']),('话题',['info','bio','bind/pin','recommend'])]):
    bx = 146 + i*130
    g.rect(bx, 350, 120, 196, '#FEF9E7', '#C9A23D', 1.0, 4); g.text(bx+60, 368, t, 11, bold=True)
    g.grid(bx+10, 380, 100, [(k,'W') for k in its], 1, ch=32, gy=8, fs=9.5)
g.rect(146, 560, 514, 72, '#FEF9E7', '#C9A23D', 1.0, 4); g.text(403, 578, '效率工具/配置', 11, bold=True)
g.grid(160, 588, 486, ['站内信','Banner','信息主题','活动配置','etc.'], 5, ch=28, gx=8, fs=9.5)

# TheCat
g.rect(696, 278, 554, 368, '#F9FAFB', '#9CA3AF', 1.1, 4); g.text(973, 296, 'TheCat', 12, bold=True)
g.mod(716, 308, 92, 26, 'PC Web', 'W', 10); g.mod(818, 308, 104, 26, '小程序/H5', 'X', 10)
for i, (t, its) in enumerate([('搜索',['文章','用户','话题']),('用户',['info','线索库','CRM','manage']),('文章',['info','内容策略','post']),('话题',['info','enrich','bind/pin','manage'])]):
    bx = 716 + i*130
    g.rect(bx, 350, 120, 196, '#FEF9E7', '#C9A23D', 1.0, 4); g.text(bx+60, 368, t, 11, bold=True)
    g.grid(bx+10, 380, 100, [(k,'W') for k in its], 1, ch=32, gy=8, fs=9.5)
g.rect(716, 560, 514, 72, '#FEF9E7', '#C9A23D', 1.0, 4); g.text(973, 578, '热点相关', 11, bold=True)
g.grid(730, 588, 486, ['生产','送审','Cluster聚合','热榜','etc.'], 5, ch=28, gx=8, fs=9.5)

# Services
g.rect(28, 676, 1236, 286, '#F4FBF6', '#6A9955', 1.2, 6)
g.text(78, 822, 'Services', 12, bold=True)
svc_rows = [
    ('Library', [('Semi Design','B'),('Gulu','B'),('Garfish','B'),('Eden','B'),('多国化加载策略','Y'),('formily','X'),('webpack/esbuild','X')]),
    ('Gateway', [('Janus mini','G'),('IDC va & sg','G'),('域名 va & sg','Y'),('CDN','B')]),
    ('OpenApi', [('SSO','G'),('People','G'),('Feishu OpenApi','G'),('敏捷流程','Y'),('Kani','R'),('天穹','G'),('Starling','G'),('Oncall','Y'),('TCC','Y')]),
    ('BFF', [('请求转发','G'),('va/sg切换','G'),('Banner','G'),('IMC','G'),('URL转换','G'),('Bot','G'),('RPC','G')]),
    ('Infra', [('Goofy Web','B'),('Goofy Node','B'),('Slardar','B'),('TEA','B'),('Metrics','B'),('Redis','B'),('TOS','B')]),
]
for i, (lbl, its) in enumerate(svc_rows):
    ry = 690 + i*53
    g.rect(126, ry, 1120, 44, '#E8F5E9', '#6A9955', 1.0, 4)
    g.text(174, ry+26, lbl, 10.5, bold=True)
    g.grid(228, ry+9, 1004, its, len(its), ch=26, gx=6, fs=9.0, rx=10)

# Server & Data
g.rect(28, 976, 1236, 136, '#EFF6FF', '#5B84B5', 1.2, 6, '4,3')
g.text(78, 1044, 'Server\n& Data', 11.5, bold=True)
g.rect(126, 992, 1120, 48, '#DCEBFC', '#5B84B5', 1.0, 4); g.text(174, 1020, 'Services', 10.5, bold=True)
g.grid(228, 1002, 1004, [('Opera后台','B'),('TheCat后台','B'),('Banner后台','B'),('IMC','B'),('搜索中台','B'),('账户组','B'),('C端服务','B'),('视频云','B'),('TCS','B'),('推荐','B')], 10, ch=28, gx=5, fs=8.8, rx=10)
g.rect(126, 1048, 1120, 48, '#DCEBFC', '#5B84B5', 1.0, 4); g.text(174, 1076, 'Infra', 10.5, bold=True)
g.grid(228, 1058, 1004, [('Database','B'),('Redis','B'),('Hive','B'),('Cronjob','B'),('SQL','B'),('ElasticSearch','B'),('TOS','B')], 7, ch=28, gx=6, fs=9.2, rx=10)
g.save('/tmp/feishu-diagrams-showcase/arch2022-5.svg')

# ==================== 6. 结构图与染色规则示意 (arch2022_6) ====================
g = SVG(960, 1020)
g.text(480, 56, '结构图规则示意（2022 架构图规范原版还原）', 24, bold=True)
g.rect(60, 104, 210, 62, '#FFFFFF', '#1F2329', 1.8, 0)
g.text(300, 140, '矩形为抽象聚合模块，Group', 17, anchor='start')
g.rect(60, 198, 210, 62, '#FFFFFF', '#1F2329', 1.8, 0, '6,5')
g.text(300, 234, '点线矩形为非实体抽象类，而是概念抽象类', 17, anchor='start')
g.text(60, 306, '上述两种区分不是特别清晰，看情况使用。TIPS：在 BPMN 中会用虚线圆角矩形表示 Group，这里未采用。', 13.5, '#4E5969', 'start')
g.rect(60, 344, 210, 62, '#FFFFFF', '#1F2329', 1.8, 14)
g.text(300, 380, '圆角框为业务功能模块、技术关键点，Module', 17, anchor='start')

g.text(480, 468, '染色规则示意', 24, bold=True)
g.text(60, 514, '针对 Group 统一色卡', 18, anchor='start', bold=True)
swatches = ['#DCE6F9','#D5E8D4','#FFF2CC','#F8CECC','#E1D5E7','#FFCE9F','#B3FFE6','#FFC4DC','#E6B8FF']
for i, hex_c in enumerate(swatches):
    r, c = i // 3, i % 3
    g.rect(60 + c*288, 536 + r*70, 236, 48, hex_c, '#374151', 1.4, 2)
g.text(60, 772, '1. 可按 level 标准顺序着色（一级分类 / 二级分类 / 三级分类）', 14.5, '#374151', 'start')
g.text(60, 798, '2. 也可按上中下分层着色，同时保留基本色表达多级分类', 14.5, '#374151', 'start')

g.text(60, 846, '针对 Module 统一标注含义', 18, anchor='start', bold=True)
mods = [('R','重点投入方向'),('Y','持续建设，长期项目'),('G','已经建设，低成本维护'),('B','基础服务，公共工具'),('X','暂未启动'),('W','无需染色的基本概念')]
for i, (code, label) in enumerate(mods):
    r, c = i // 2, i % 2
    g.mod(60 + c*430, 868 + r*48, 140, 36, '', code, 10, 6)
    g.text(220 + c*430, 892 + r*48, label, 16, anchor='start')
g.save('/tmp/feishu-diagrams-showcase/arch2022-6.svg')

# ==================== 7. 工程架构图 Mickey Core (arch2022_7) ====================
g = SVG(1480, 1140)
g.legend2022(28, 16)
g.text(740, 56, '工程架构图 · Mickey Core（2022 还原）', 24, bold=True)
# 业务支持
g.rect(28, 106, 1424, 72, '#FEF9E7', '#C9A23D', 1.2, 6); g.text(740, 124, '业务支持', 12, bold=True)
g.grid(48, 134, 1384, ['Lemon8 Web','Lemon8 Activity','Helo Web','Helo Inapp','Babe','BuzzVideo PGC','BuzzVideo Inapp','etc.'], 8, ch=32, gx=8, fs=9.8)
# 项目类型 & 工作流
g.rect(28, 196, 680, 78, '#FEF9E7', '#C9A23D', 1.2, 6); g.text(368, 214, '项目类型', 12, bold=True)
g.grid(48, 224, 640, [('SSR','W'),('CSR','W'),('MPA','W'),('SPA','W'),('ESR','X'),('SSG','X'),('etc.','W')], 7, ch=34, gx=8, fs=10)
g.rect(748, 196, 704, 116, '#EFF6FF', '#5B84B5', 1.2, 6); g.text(1100, 214, '工作流', 12, bold=True)
g.grid(768, 224, 664, [('GitLab','B'),('CI','Y'),('Codebase','B'),('ByteCycle','Y'),('Bolt Hook','Y'),('argus','G'),('maiev','G'),('e2e','X'),('Gecko','G'),('MR check','X')], 5, ch=32, gx=8, gy=8, fs=9.6)
# 工程体系 (left large box)
g.rect(28, 296, 680, 564, '#F9FAFB', '#6B7280', 1.2, 6, '4,3'); g.text(368, 316, '工程体系', 12.5, bold=True)
for i, (t, its) in enumerate([
    ('工程创建', [('项目模板','G'),('代码生成','G'),('目录规范','G'),('自定义页面','G'),('SCM自动创建','G'),('流水线自动创建','G'),('构建配置','G')]),
    ('工程开发', [('proxy','G'),('mock','G'),('tools','G'),('hmr','G'),('devtools','G'),('RDP','X')]),
    ('工程管理', [('lint','G'),('husky','G'),('prettier','G'),('依赖管理','Y'),('插件化开发','R'),('代码检测','G')]),
]):
    bx = 48 + i*218
    g.rect(bx, 330, 204, 300, '#E8F5E9', '#6A9955', 1.0, 4); g.text(bx+102, 348, t, 11.5, bold=True)
    g.grid(bx+14, 360, 176, its, 1, ch=30, gy=7, fs=9.8)
g.rect(48, 650, 420, 192, '#E8F5E9', '#6A9955', 1.0, 4); g.text(258, 668, '基础工具', 11.5, bold=True)
g.grid(62, 682, 392, [('Webpack5','B'),('Babel','B'),('yarn/pnpm','B'),('esbuild','B'),('rollup','B'),('lerna','B'),('Eden','B'),('Eden Proxy','B'),('Nodejs','B')], 3, ch=36, gx=8, gy=10, fs=10)
g.rect(488, 650, 200, 192, '#E8F5E9', '#6A9955', 1.0, 4); g.text(588, 668, '插件', 11.5, bold=True)
g.grid(502, 682, 172, [('文案优化插件','G'),('Gecko打包','G'),('Markdown','G'),('Eden插件','G')], 1, ch=30, gy=8, fs=9.6)
# Right side: 研发规范 / 服务治理 / 解决方案
right3 = [
    (336, 152, '研发规范', [('react','G'),('css','G'),('typescript','G'),('nodejs','G'),('包管理','G'),('构建规范','G'),('上线规范','G'),('Gecko发布','G'),('Code Review','Y'),('Launch Review','Y')]),
    (512, 152, '服务治理', [('服务降级','G'),('SSR fallback','G'),('日志规范','Y'),('argos','G'),('nemo','G'),('报警机制','Y'),('metrics','G'),('grafana','G'),('错误上报','G'),('集群缩扩容','G')]),
    (688, 172, '解决方案', [('多国化','Y'),('多机房','Y'),('文案shaking','Y'),('快速构建','R'),('快速部署','R'),('gecko方案','G'),('移动端preact','G'),('服务端渲染','G'),('性能优化','Y'),('monorepo','G')]),
]
for y, h, title, its in right3:
    g.rect(748, y, 704, h, '#EFF6FF', '#5B84B5', 1.2, 6); g.text(1100, y+22, title, 12, bold=True)
    g.grid(768, y+38, 664, its, 5, ch=36, gx=8, gy=10, fs=9.6)
# Bottom: Mickey Core
g.rect(28, 882, 1424, 232, '#F9FAFB', '#6B7280', 1.2, 6, '4,3'); g.text(740, 902, 'Mickey Core', 13, bold=True)
g.rect(48, 916, 360, 180, '#FEF9E7', '#C9A23D', 1.0, 4); g.text(228, 932, '业务架构', 11, bold=True)
g.mod(64, 944, 328, 28, 'Bolt快速部署平台', 'Y', 10.5)
g.rect(64, 986, 328, 98, '#FDE7C8', '#C97B2B', 1.0, 4); g.text(228, 1002, 'MickeyApp', 10.5, bold=True)
g.grid(76, 1010, 304, ['PluginA','PluginB','PluginC','etc.'], 4, ch=22, gx=5, fs=9)
g.mod(76, 1038, 304, 18, 'Vendor', 'W', 9); g.mod(76, 1060, 304, 18, 'Main', 'W', 9)
g.rect(424, 916, 176, 104, '#DCEBFC', '#5B84B5', 1.0, 4); g.text(512, 932, '部署平台', 11, bold=True)
g.grid(436, 942, 152, [('项目管理CMS','B'),('部署日志','B'),('原子服务','Y')], 1, ch=21, gy=4, fs=9)
g.rect(616, 916, 294, 104, '#DCEBFC', '#5B84B5', 1.0, 4); g.text(763, 932, '部署流程', 11, bold=True)
g.grid(628, 942, 270, [('小流量部署','G'),('预发验证','G'),('测试部署','G'),('代码回滚','G'),('线上部署','G'),('模块下线','X')], 2, ch=21, gx=6, gy=4, fs=9)
g.rect(424, 1030, 486, 66, '#DCEBFC', '#5B84B5', 1.0, 4); g.text(667, 1046, '基础服务', 11, bold=True)
g.grid(436, 1054, 462, [('FaaS','B'),('PaaS','B'),('Serverless','B'),('Gecko','B')], 4, ch=30, gx=8, fs=9.5)
g.rect(926, 916, 300, 180, '#E8F5E9', '#6A9955', 1.0, 4); g.text(1076, 932, '核心模块', 11, bold=True)
g.grid(938, 942, 276, [('@byted-mickey/build-plugins','R'),('@byted-mickey/plugin-manager','R'),('@byted-mickey/types','G'),('@byted-mickey/ssr','Y'),('@byted-mickey/toolkit','G')], 1, ch=24, gy=6, fs=9.2)
g.rect(1242, 916, 190, 180, '#E8F5E9', '#6A9955', 1.0, 4); g.text(1337, 932, '打包优化', 11, bold=True)
g.grid(1254, 942, 166, [('公共依赖','G'),('端内预埋','G'),('增量打包','G'),('增量更新','G'),('Preact','G')], 1, ch=24, gy=6, fs=9.2)
g.save('/tmp/feishu-diagrams-showcase/arch2022-7.svg')
