# -*- coding: utf-8 -*-
"""Generate Chapter 11: 10 classic community architecture & design diagrams (77-86)."""
import xml.sax.saxutils as sx

def esc(s): return sx.escape(s)

class S:
    def __init__(self, w, h, title, subtitle):
        self.w, self.h = w, h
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
    def t(self, x, y, s, fs=12.5, c='#111827', a='middle', b=False, lh=1.28):
        fw = ' font-weight="700"' if b else ''
        ls = s.split('\n'); st = fs*lh; top = y - (len(ls)-1)*st/2
        for i, ln in enumerate(ls):
            self.p.append(f'<text x="{x}" y="{top+i*st:.1f}" text-anchor="{a}" font-size="{fs}"{fw} fill="{c}">{esc(ln)}</text>')
    def l(self, x1, y1, x2, y2, stroke='#475569', sw=1.8, arrow=False, dash=''):
        mk = ' marker-end="url(#arr)"' if arrow else ''
        da = f' stroke-dasharray="{dash}"' if dash else ''
        self.p.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{da}{mk}/>')
    def card(self, x, y, w, h, title, sub='', accent='#2B5CE6', bg='#FFFFFF', br='#DFE3EA'):
        self.r(x, y, w, h, bg, br, 1.4, 8)
        self.bar(x, y, w, 5, accent, 2)
        if sub:
            self.t(x+w/2, y+h*0.40, title, 13.5, '#111827', 'middle', True)
            self.t(x+w/2, y+h*0.72, sub, 11, '#4B5563', 'middle', False)
        else:
            self.t(x+w/2, y+h/2+4, title, 13.5, '#111827', 'middle', True)
    def save(self, name):
        self.p.append('</svg>')
        out = f'<REPO_ROOT>/sources/{name}'
        open(out, 'w', encoding='utf-8').write('\n'.join(self.p))
        print('SAVED', name)

# 77. C4 Model (Context + Container)
g = S(1320, 680, 'C4 Model：System Context + Container 双层架构视图', 'Simon Brown 经典分层法：先看外部角色与依赖系统，再展开核心系统内部容器')
g.card(44, 130, 210, 86, 'C 端消费者', '浏览种草 / 下单核销', '#0F172A', '#EEF2FF', '#B8C8FA')
g.card(44, 290, 210, 86, '商家 / 运营人员', '管理商品 / 活动 / 结算', '#0F172A', '#EEF2FF', '#B8C8FA')
# System boundary
g.r(320, 108, 670, 520, '#F4F5F7', '#94A3B8', 1.8, 12, '6,4')
g.t(344, 132, 'System Boundary：本地生活交易平台（Container View）', 13, '#111827', 'start', True)
g.card(356, 160, 190, 86, 'Mobile / Web App', 'Lynx · React · H5', '#2B5CE6')
g.card(356, 286, 190, 86, 'Merchant Console', 'Micro-Frontend SPA', '#2B5CE6')
g.card(596, 224, 174, 96, 'API Gateway / BFF', 'HTTPS / JSON · Auth', '#0F8A6C')
g.card(810, 160, 152, 82, 'Trade Service', 'Go / gRPC · 订单', '#6D4DC4')
g.card(810, 266, 152, 82, 'Catalog & SKU', 'Go / gRPC · 商品', '#6D4DC4')
g.card(810, 372, 152, 82, 'Async Worker', 'Kafka Consumer', '#B87314')
g.card(356, 488, 186, 86, 'Primary DB', 'MySQL 主从集群', '#475569', '#ECF7F4', '#9AD6C5')
g.card(570, 488, 186, 86, 'Cache Cluster', 'Redis 热点与会话', '#475569', '#ECF7F4', '#9AD6C5')
g.card(784, 488, 178, 86, 'Event Bus', 'Kafka 领域事件流', '#475569', '#FEF7EB', '#EED09D')
# External systems
g.card(1062, 160, 214, 86, '支付渠道（外部）', 'Stripe / 本地钱包', '#64748B', '#F1F5F9', '#CBD5E1')
g.card(1062, 290, 214, 86, '消息推送（外部）', 'Push / SMS / Email', '#64748B', '#F1F5F9', '#CBD5E1')
g.card(1062, 420, 214, 86, '地图与风控（外部）', 'LBS / Anti-Fraud', '#64748B', '#F1F5F9', '#CBD5E1')
# Connectors
g.l(254, 173, 352, 198, arrow=True); g.l(254, 333, 352, 330, arrow=True)
g.l(546, 203, 592, 258, arrow=True); g.l(546, 329, 592, 286, arrow=True)
g.l(770, 252, 806, 208, arrow=True); g.l(770, 286, 806, 304, arrow=True)
g.l(886, 348, 886, 368, arrow=True); g.l(886, 454, 886, 484, arrow=True)
g.l(962, 201, 1058, 201, arrow=True); g.l(962, 307, 1058, 333, arrow=True); g.l(962, 413, 1058, 463, arrow=True)
g.save('77-comm-c4-model.svg')

# 78. DDD Bounded Context Map
g = S(1320, 640, 'DDD 限界上下文映射图（Bounded Context Map）', '清晰定义上游/下游（U/D）、防腐层（ACL）、开放主机服务（OHS）与共享内核边界')
g.card(60, 128, 300, 160, '内容与 POI 上下文', 'Upstream · 权威源\n定义 POI、评分、榜单', '#2B5CE6', '#EEF2FF', '#B8C8FA')
g.card(510, 128, 300, 160, '交易订单上下文（核心域）', 'Core Domain · Single Owner\nOrder / PriceSnapshot / Lock', '#0F172A', '#FFFFFF', '#0F172A')
g.card(960, 128, 300, 160, '营销权益上下文', 'Generic Subdomain\nCoupon / Campaign / Budget', '#B87314', '#FEF7EB', '#EED09D')
g.card(60, 390, 300, 160, '商户与供给上下文', 'OHS / Published Language\nMerchant / SKU / Stock', '#0F8A6C', '#ECF7F4', '#9AD6C5')
g.card(510, 390, 300, 160, '履约核销上下文', 'Downstream\nVoucher / Redemption', '#6D4DC4', '#F3F0FC', '#C9BAF2')
g.card(960, 390, 300, 160, '三方 OTA 开环系统', 'External Legacy\n异构协议与状态码', '#64748B', '#F1F5F9', '#CBD5E1')
# Relationships with pattern badges
def rel(x1, y1, x2, y2, lbl):
    g.l(x1, y1, x2, y2, '#475569', 2, True)
    mx, my = (x1+x2)/2, (y1+y2)/2
    g.r(mx-48, my-13, 96, 26, '#FFFFFF', '#CBD5E1', 1.2, 13)
    g.t(mx, my+4, lbl, 10.5, '#111827', 'middle', True)
rel(360, 208, 506, 208, 'U / D · OHS')
rel(960, 208, 814, 208, 'U / D · 算价')
rel(360, 440, 506, 250, 'U / D · 快照')
rel(660, 288, 660, 386, 'Domain Event')
rel(810, 470, 956, 470, 'ACL 防腐层')
g.r(60, 576, 1200, 42, '#F4F5F7', '#DFE3EA', 1, 6)
g.t(660, 602, '铁律：外部开环字段变更只允许修改 ACL 适配层，禁止污染交易核心域的实体与状态机。', 12.5, '#4B5563')
g.save('78-comm-ddd-context-map.svg')

# 79. Hexagonal / Ports & Adapters
g = S(1320, 660, '六边形 / 端口与适配器架构（Hexagonal Architecture）', '业务核心零外部依赖；所有 Web / MQ / DB / 三方 SDK 都通过端口与适配器热插拔')
g.r(44, 128, 300, 460, '#EEF2FF', '#B8C8FA', 1.5, 12)
g.t(194, 160, 'Driving Adapters（输入端）', 13.5, '#111827', 'middle', True)
g.card(72, 194, 244, 72, 'HTTP / REST Controller', 'Gin / Next.js Route', '#2B5CE6')
g.card(72, 290, 244, 72, 'gRPC Server', '内部微服务 RPC', '#2B5CE6')
g.card(72, 386, 244, 72, 'Kafka Consumer', '领域事件驱动', '#2B5CE6')
g.card(72, 482, 244, 72, 'CLI / Cron Job', '定时对账与补偿', '#2B5CE6')

# Core Application + Domain
g.r(410, 128, 500, 460, '#F3F0FC', '#C9BAF2', 2, 16)
g.t(660, 162, 'Application Layer（Inbound / Outbound Ports）', 13.5, '#111827', 'middle', True)
g.r(470, 206, 380, 310, '#FFFFFF', '#0F172A', 2.4, 14)
g.t(660, 246, 'Domain Core（纯业务核心）', 16, '#0F172A', 'middle', True)
g.card(502, 274, 316, 60, 'Entities & Aggregates', 'Order · Price · Inventory', '#0F172A', '#FAFAF9', '#DFE3EA')
g.card(502, 348, 316, 60, 'Domain Services & Rules', '算价 · 校验 · 状态迁移', '#0F172A', '#FAFAF9', '#DFE3EA')
g.card(502, 422, 316, 60, 'Domain Events', 'OrderPaid · StockReleased', '#0F172A', '#FAFAF9', '#DFE3EA')
g.t(660, 554, '依赖方向永远指向内部（Dependency Inversion）', 12, '#4B5563', 'middle', True)

g.r(976, 128, 300, 460, '#ECF7F4', '#9AD6C5', 1.5, 12)
g.t(1126, 160, 'Driven Adapters（输出端）', 13.5, '#111827', 'middle', True)
g.card(1004, 194, 244, 72, 'MySQL Repository', 'GORM / SQL Adapter', '#0F8A6C')
g.card(1004, 290, 244, 72, 'Redis Cache Adapter', '热点缓存 / 分布式锁', '#0F8A6C')
g.card(1004, 386, 244, 72, 'Payment SDK Adapter', 'Stripe / 钱包网关', '#0F8A6C')
g.card(1004, 482, 244, 72, 'Kafka Producer', 'Outbox 事件投递', '#0F8A6C')

for y in [230, 326, 422, 518]:
    g.l(316, y, 406, y, '#2B5CE6', 1.8, True)
    g.l(914, y, 1000, y, '#0F8A6C', 1.8, True)
g.save('79-comm-hexagonal.svg')

# 80. CQRS + Transactional Outbox
g = S(1320, 620, '事件驱动 CQRS + Transactional Outbox 一致性架构', '彻底消除“写库成功但发消息失败”的双写不一致问题，读写模型独立扩缩容')
g.r(44, 112, 1232, 204, '#FFFFFF', '#DFE3EA', 1.5, 10)
g.bar(44, 112, 6, 204, '#2B5CE6', 3)
g.t(68, 138, '写路径 Command Side（强一致事务）', 14, '#111827', 'start', True)
g.card(72, 174, 190, 96, 'Client Command', 'POST /orders', '#2B5CE6')
g.card(312, 174, 210, 96, 'Command Handler', '同一本地 DB 事务', '#2B5CE6')
g.card(572, 160, 210, 124, 'Write DB + Outbox', 'orders 表 + outbox_events\n原子提交 Commit', '#0F172A', '#EEF2FF', '#B8C8FA')
g.card(832, 174, 180, 96, 'CDC / Relay', 'Debezium 轮询', '#B87314')
g.card(1062, 174, 184, 96, 'Kafka Topic', 'order.events.v1', '#B87314', '#FEF7EB', '#EED09D')
g.l(262, 222, 308, 222, arrow=True); g.l(522, 222, 568, 222, arrow=True)
g.l(782, 222, 828, 222, arrow=True); g.l(1012, 222, 1058, 222, arrow=True)

g.r(44, 356, 1232, 196, '#F4F5F7', '#DFE3EA', 1.5, 10)
g.bar(44, 356, 6, 196, '#0F8A6C', 3)
g.t(68, 382, '读路径 Query Side（最终一致 · 高并发查询）', 14, '#111827', 'start', True)
g.card(1062, 412, 184, 96, 'Projector 消费', '幂等消费 + 重试', '#0F8A6C')
g.card(780, 412, 224, 96, 'Read Projection', 'ES / ClickHouse / Redis', '#0F8A6C', '#ECF7F4', '#9AD6C5')
g.card(460, 412, 260, 96, 'Query API / BFF', '订单列表 / 仪表盘 / 搜索', '#0F8A6C')
g.card(116, 412, 264, 96, 'C端 / B端 查询', 'P99 低延迟 · 零拖垮主库', '#475569')
g.l(1154, 270, 1154, 408, '#B87314', 2, True)
g.l(1062, 460, 1008, 460, '#0F8A6C', 2, True)
g.l(780, 460, 724, 460, '#0F8A6C', 2, True)
g.l(460, 460, 384, 460, '#0F8A6C', 2, True)
g.t(660, 586, '关键契约：Outbox 事件必带 event_id、version 与 trace_id，消费端严格按幂等键去重。', 12.5, '#4B5563')
g.save('80-comm-cqrs-outbox.svg')

# 81. Multi-Region Active-Active
g = S(1320, 640, '多地域双活容灾部署拓扑（Multi-Region Active-Active）', 'RTO < 30s · 单元化就近路由 + 全局流量调度 + 跨区异步复制')
g.card(450, 98, 420, 68, 'Global Traffic / GeoDNS / Anycast', '健康探测 · 毫秒级摘除故障 Region', '#0F172A', '#0F172A', '#0F172A')
# Override white text on dark card
g.p.pop(); g.p.pop()
g.t(660, 126, 'Global Traffic / GeoDNS / Anycast', 14.5, '#FFFFFF', 'middle', True)
g.t(660, 148, '健康探测 · 毫秒级摘除故障 Region', 11.5, '#CBD5E1', 'middle', False)

for idx, (rx, label, col, bg, br) in enumerate([
    (60, 'Region A（US-West · 主单元）', '#2B5CE6', '#EEF2FF', '#B8C8FA'),
    (690, 'Region B（EU / APAC · 活单元）', '#0F8A6C', '#ECF7F4', '#9AD6C5'),
]):
    g.r(rx, 212, 570, 360, '#FFFFFF', br, 1.8, 12)
    g.bar(rx, 212, 570, 6, col, 3)
    g.t(rx+285, 244, label, 15, '#111827', 'middle', True)
    g.card(rx+32, 270, 506, 62, 'Edge / CDN / API Gateway', 'WAF · 限流熔断 · TLS 卸载', col, bg, br)
    g.card(rx+32, 356, 242, 86, 'AZ-1 Stateless Pods', '交易 · 导购 · BFF', col)
    g.card(rx+296, 356, 242, 86, 'AZ-2 Stateless Pods', '跨可用区多副本', col)
    g.card(rx+32, 466, 242, 78, 'Regional DB Primary', '本单元用户强一致写入', '#475569')
    g.card(rx+296, 466, 242, 78, 'Redis & Kafka', '本地缓存与事件流', '#B87314')
    g.l(660, 166, rx+285, 208, '#475569', 2, True)
g.l(302, 505, 720, 505, '#D9533F', 2, True, '6,4')
g.r(574, 488, 172, 30, '#FDF2F0', '#F2B6AD', 1.2, 15)
g.t(660, 508, '跨区异步双向复制', 11.5, '#111827', 'middle', True)
g.t(660, 608, '合规隔离：区域数据驻留（US-TTP / EU-TTP）严格遵循本地监管边界，仅同步脱敏元数据。', 12.5, '#4B5563')
g.save('81-comm-multi-region.svg')

# 82. Modern LLM / Agentic System Architecture
g = S(1320, 660, 'Modern LLM / Agentic System 参考架构', '生产级 Agent 不止是 Prompt：必须具备路由、RAG、沙箱工具、记忆、护栏与离线评测闭环')
g.card(44, 248, 164, 108, 'User / Trigger', 'Chat · Webhook\nCron · API', '#0F172A')
g.card(256, 248, 176, 108, 'Guardrails\n& Input Router', 'PII 脱敏 · 意图识别\n模型大小分流', '#D9533F', '#FDF2F0', '#F2B6AD')
g.r(480, 118, 430, 384, '#EEF2FF', '#B8C8FA', 1.8, 12)
g.t(695, 148, 'Agent Orchestrator（核心编排运行时）', 14.5, '#111827', 'middle', True)
g.card(508, 176, 374, 72, 'Planner & State Machine', '任务拆解 · 预算控制 · Human Gate', '#2B5CE6')
g.card(508, 266, 178, 92, 'Tool Calling', 'MCP / CLI / SQL\n最小权限沙箱', '#6D4DC4')
g.card(704, 266, 178, 92, 'RAG Retrieval', 'Hybrid Search\nRerank · 引用', '#0F8A6C')
g.card(508, 378, 374, 92, 'Memory & Context Manager', '短期会话 · 长期事实 · 摘要压缩', '#B87314', '#FEF7EB', '#EED09D')

g.card(970, 148, 304, 102, 'LLM Gateway（多模型路由）', '主备容灾 · Token 限额 · 成本追踪', '#0F172A')
g.card(970, 276, 304, 102, 'Observability & Traces', 'Span 耗时 · 幻觉率 · 工具成功率', '#475569')
g.card(970, 404, 304, 102, 'Offline Eval & Golden Set', '回归评测 · 提示词版本门禁', '#0F8A6C', '#ECF7F4', '#9AD6C5')

g.l(208, 302, 252, 302, arrow=True); g.l(432, 302, 476, 302, arrow=True)
g.l(910, 210, 966, 198, arrow=True); g.l(910, 326, 966, 326, arrow=True); g.l(910, 434, 966, 452, arrow=True)
g.r(44, 540, 1230, 56, '#F4F5F7', '#DFE3EA', 1.2, 8)
g.t(660, 573, '上线门槛：所有 Prompt 与模型切换必须先过 Golden Set 回归评测，禁止仅凭单次 demo 直接全量。', 12.5, '#4B5563')
g.save('82-comm-agentic-llm.svg')

# 83. Medallion Data Lakehouse
g = S(1320, 560, '现代数据湖仓 Medallion 架构（Bronze → Silver → Gold）', '分层治理原始日志、清洗事实表与业务指标集市，保障口径唯一与可回溯重算')
g.card(44, 190, 186, 190, 'Source Systems', '业务 DB (CDC)\n埋点日志 (BTM)\n三方 API / 账单', '#475569', '#F1F5F9', '#CBD5E1')
g.card(284, 150, 286, 270, 'Bronze（原始层）', '原样 Append-Only 落盘\nSchema 演进容忍\n保留全量历史便于重算', '#B87314', '#FEF7EB', '#EED09D')
g.card(626, 150, 286, 270, 'Silver（明细清洗层）', '去重 · 关联维表 · 时区统一\n唯一任务 ID 关联\n强契约数据质量校验', '#64748B', '#F1F5F9', '#CBD5E1')
g.card(968, 150, 308, 270, 'Gold（指标与服务层）', '业务宽表 / 漏斗 / 留存\nBI 看板 · 实验平台\n特征工程 · AI 检索', '#0F8A6C', '#ECF7F4', '#9AD6C5')
g.l(230, 285, 280, 285, arrow=True); g.l(570, 285, 622, 285, arrow=True); g.l(912, 285, 964, 285, arrow=True)
g.r(44, 464, 1232, 58, '#0F172A', 'none', 0, 8)
g.t(660, 498, '横向治理：统一元数据目录（Catalog） ·  血缘追踪（Lineage） ·  PII 加密分级  ·  成本与生命周期（TTL）', 13, '#FFFFFF', 'middle', True)
g.save('83-comm-medallion-lakehouse.svg')

# 84. Service Blueprint
g = S(1320, 620, 'Service Blueprint 服务蓝图（端到端到店消费与核销）', '用“可见线”与“交互线”拆解用户感知、前台触点、后台流程与底层支撑系统')
cols = ['发现种草', '点击货架', '下单支付', '到店核销', '评价复购']
rows = [
    ('用户行为', '#EEF2FF', ['刷到挂载视频','浏览券后价','选择套餐支付','出示核销二维码','撰写图文评价']),
    ('前台触点\n(可见)', '#ECF7F4', ['FYP 锚点/异形卡','商详与卖点卡','收银台与确认页','核销凭证弹窗','评价激励表单']),
    ('后台流程\n(不可见)', '#FEF7EB', ['推荐召回与重排','实时算价快照','锁库存与风控','POS 验码核销','激励发券归因']),
    ('支撑系统', '#F4F5F7', ['内容/推荐中台','BFF / 营销中心','订单/支付网关','履约与对账服务','结算与积分系统']),
]
for j, cname in enumerate(cols):
    g.r(200+j*216, 102, 204, 38, '#0F172A', 'none', 0, 6)
    g.t(302+j*216, 126, cname, 13, '#FFFFFF', 'middle', True)
for i, (rname, bg, vals) in enumerate(rows):
    ry = 158 + i*108
    g.r(44, ry, 144, 92, bg, '#CBD5E1', 1.2, 6)
    g.t(116, ry+48, rname, 12.5, '#111827', 'middle', True)
    for j, v in enumerate(vals):
        g.r(200+j*216, ry, 204, 92, '#FFFFFF', '#DFE3EA', 1.2, 6)
        g.t(302+j*216, ry+48, v, 12.5, '#111827', 'middle', False)
    if i == 1:
        g.l(44, ry+100, 1272, ry+100, '#D9533F', 2, False, '6,4')
        g.r(590, ry+89, 140, 22, '#FDF2F0', '#F2B6AD', 1, 11)
        g.t(660, ry+104, '前后台可见分界线', 10.5, '#111827', 'middle', True)
g.save('84-comm-service-blueprint.svg')

# 85. Wardley Map
g = S(1320, 640, 'Wardley Map 沃德利战略演化地图（自建 vs 采购 vs 托管）', '纵轴 = 用户可见价值链；横轴 = 演化阶段（越向右越标准化商品化，越应外采/托管而非自研）')
g.l(96, 520, 1254, 520, '#0F172A', 2.4, True)
g.l(96, 520, 96, 108, '#0F172A', 2.4, True)
g.t(56, 314, '用户价值可见度', 13.5, '#111827', 'middle', True)
zones = [(96,288,'Genesis\n创生探索','#FDF2F0'), (384,288,'Custom Built\n定制自研','#FEF7EB'), (672,288,'Product / Rental\n产品化套件','#EEF2FF'), (960,288,'Commodity\n公用设施/云','#ECF7F4')]
for x, w, lbl, bg in zones:
    g.r(x, 114, w, 404, bg, '#DFE3EA', 1, 0)
    g.t(x+w/2, 548, lbl, 12, '#4B5563', 'middle', True)
# Nodes
nodes = [
    (220, 178, 'AI 个性化导购', '#D9533F'),
    (520, 160, '交易导购场景体验', '#2B5CE6'),
    (800, 224, '多国配置化工作台', '#2B5CE6'),
    (500, 286, '行业核心交易规则', '#B87314'),
    (820, 344, '监控与 CI/CD', '#64748B'),
    (1110, 286, 'LLM 模型 API', '#0F8A6C'),
    (1110, 412, '云存储 / CDN / 支付', '#0F8A6C'),
]
edges = [(0,1),(1,2),(1,3),(2,4),(3,6),(2,5),(4,6)]
for a, b in edges:
    g.l(nodes[a][0], nodes[a][1], nodes[b][0], nodes[b][1], '#64748B', 1.6)
for x, y, lbl, col in nodes:
    g.p.append(f'<circle cx="{x}" cy="{y}" r="10" fill="{col}" stroke="#FFFFFF" stroke-width="2"/>')
    g.r(x-72, y-38, 144, 24, '#FFFFFF', '#DFE3EA', 1, 12)
    g.t(x, y-22, lbl, 11.5, '#111827', 'middle', True)
g.t(672, 602, '战略决策准则：把工程师投入留在左侧差异化体验与核心规则，右侧基础设施优先复用与云托管。', 12.5, '#4B5563')
g.save('85-comm-wardley-map.svg')

# 86. Zero-Trust & STRIDE Defense-in-Depth
g = S(1320, 620, 'Zero-Trust 纵深防御与 STRIDE 威胁建模视图', '假设内网不可信：在每一跳强制身份验证、最小权限、加密与可审计记录')
layers = [
    (44,  '1. 边界与 WAF\n(DoS / Spoofing)', 'Bot 防护 · DDoS 清洗\nTLS 1.3 · 频率限流', '#D9533F', '#FDF2F0', '#F2B6AD'),
    (294, '2. 统一身份与鉴权\n(Elevation)', 'OIDC / SSO · mTLS\nRBAC / ABAC 细粒度', '#B87314', '#FEF7EB', '#EED09D'),
    (544, '3. 网关与输入校验\n(Tampering)', 'Schema 强校验 · 幂等键\n参数签名 · 越权拦截', '#2B5CE6', '#EEF2FF', '#B8C8FA'),
    (794, '4. 沙箱与隔离\n(Info Disclosure)', '多租户隔离 · Secret 管理\n字段级脱敏与加密', '#6D4DC4', '#F3F0FC', '#C9BAF2'),
    (1044,'5. 审计与响应\n(Repudiation)', '不可篡改审计日志\n异常告警 · 自动封禁', '#0F8A6C', '#ECF7F4', '#9AD6C5'),
]
for i, (x, t, sub, acc, bg, br) in enumerate(layers):
    g.r(x, 128, 232, 344, bg, br, 1.8, 10)
    g.bar(x, 128, 232, 7, acc, 3)
    g.t(x+116, 188, t, 14, '#111827', 'middle', True)
    g.r(x+20, 238, 192, 118, '#FFFFFF', br, 1.2, 8)
    g.t(x+116, 298, sub, 12, '#4B5563', 'middle', False, 1.45)
    g.r(x+28, 386, 176, 56, acc, 'none', 0, 8)
    g.t(x+116, 419, '永不信任 · 始终验证', 12, '#FFFFFF', 'middle', True)
    if i < 4:
        g.l(x+234, 300, x+248, 300, '#475569', 2, True)
g.r(44, 512, 1232, 58, '#0F172A', 'none', 0, 8)
g.t(660, 546, 'STRIDE 覆盖：Spoofing · Tampering · Repudiation · Information Disclosure · Denial of Service · Elevation of Privilege', 12.5, '#FFFFFF', 'middle', True)
g.save('86-comm-zero-trust-stride.svg')
