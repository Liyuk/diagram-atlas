# -*- coding: utf-8 -*-
"""Generate 09-panorama-restore.svg (1:1 verbatim Feishu native-editable SVG)."""
import xml.sax.saxutils as sx

W, H = 2400, 1180
out = []
out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">')
out.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>')

def esc(t):
    return sx.escape(t)

def pill(x, y, text, fill="#4E9A6F", text_color="#FFFFFF", h=22, fs=12):
    w = max(56, int(sum(1.05 if ord(c) > 127 else 0.65 for c in text) * fs) + 18)
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}"/>')
    out.append(f'<text x="{x + w/2:.1f}" y="{y + h/2 + fs*0.36:.1f}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="{text_color}">{esc(text)}</text>')
    return w

def style_for(yr):
    if yr == 25:
        return '#FFFFFF', '#4B6A88', '1.6', ''
    elif yr == 26:
        return '#FFFFFF', '#5B7FA6', '1.5', ' stroke-dasharray="5,3"'
    else:
        return '#FFFFFF', '#C9A461', '1.5', ' stroke-dasharray="4,3"'

def card(x, y, w, h, label, yr=25, fs=10.5):
    fill, stroke, sw, dash = style_for(yr)
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dash}/>')
    lines = label.split('\n')
    lh = fs * 1.28
    top = y + h/2 - (len(lines) - 1) * lh / 2 + fs * 0.35
    for i, ln in enumerate(lines):
        out.append(f'<text x="{x + w/2:.1f}" y="{top + i*lh:.1f}" text-anchor="middle" font-size="{fs}" fill="#1F2329">{esc(ln)}</text>')

def grid_cards(x, y, w, items, cols, ch=25, gx=6, gy=6, fs=10.2):
    cw = (w - gx * (cols - 1)) / cols
    for idx, (label, yr) in enumerate(items):
        r = idx // cols
        c = idx % cols
        card(x + c * (cw + gx), y + r * (ch + gy), cw, ch, label, yr, fs)
    rows = (len(items) + cols - 1) // cols
    return rows * ch + max(0, rows - 1) * gy

def box(x, y, w, h, fill="#F7FAF8", stroke="#A6C8B4", sw="1.3", dash=""):
    da = f' stroke-dasharray="{dash}"' if dash else ''
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>')

# Top legend
leg_y = 18
card(26, leg_y, 178, 30, "2025年现状（持续建设）", 25, 11.5)
card(218, leg_y, 112, 30, "2026年规划", 26, 11.5)
card(344, leg_y, 112, 30, "2027年探索", 27, 11.5)

MAIN_W = 2134
LX = 24
RX = LX + MAIN_W + 20  # right sidebar x = 2178
RW = W - RX - 24       # 198

# ==================== RIGHT SIDEBAR: 组织建设 ====================
box(RX, 78, RW, 868, fill="#FAF8FD", stroke="#C6B5DF", sw="1.6")
pill(RX + 10, 67, "组织建设", fill="#8B6BB8", h=22, fs=12)

# 文化建设
cy = 104
box(RX + 10, cy, RW - 20, 294, fill="#FFFFFF", stroke="#D5C6E8", sw="1.3")
pill(RX + 16, cy - 10, "文化建设", fill="#8B6BB8", h=19, fs=10.5)
cult = [("代码风格",25),("Spec Driven",25),("流程规范",25),("More Context",25),("用户价值导向",25),("分享互助",25),("组织温度",25)]
grid_cards(RX + 20, cy + 20, RW - 40, cult, 1, ch=32, gy=7, fs=11)

# 技术影响力
cy = 418
box(RX + 10, cy, RW - 20, 210, fill="#FFFFFF", stroke="#D5C6E8", sw="1.3")
pill(RX + 16, cy - 10, "技术影响力", fill="#8B6BB8", h=19, fs=10.5)
infl = [("ByteTech团队号",25),("技术专项KO",25),("跨团队分享",26),("技术期刊",26),("对外技术标准输出",27)]
grid_cards(RX + 20, cy + 20, RW - 40, infl, 1, ch=30, gy=7, fs=10.5)

# 团队建设
cy = 648
box(RX + 10, cy, RW - 20, 198, fill="#FFFFFF", stroke="#D5C6E8", sw="1.3")
pill(RX + 16, cy - 10, "团队建设", fill="#8B6BB8", h=19, fs=10.5)
team = [("新人培养",25),("骨干培养/训练",26),("领域人才吸引",26),("领导力培训",27),("人才多元化",27)]
grid_cards(RX + 20, cy + 20, RW - 40, team, 1, ch=28, gy=7, fs=10.5)

# 字节倡导
cy = 862
box(RX + 10, cy, RW - 20, 74, fill="#FFFFFF", stroke="#D5C6E8", sw="1.3")
pill(RX + 16, cy - 10, "字节倡导", fill="#8B6BB8", h=19, fs=10.5)
adv = [("工程师文化",25),("字节范",25)]
grid_cards(RX + 20, cy + 16, RW - 40, adv, 1, ch=22, gy=6, fs=10.5)

# ==================== ROW 1: 用户层 ====================
r1y, r1h = 78, 66
# C端用户
u1w = 696
box(LX, r1y, u1w, r1h, fill="#F4FBF6", stroke="#99C8AA", sw="1.4")
pill(LX + 10, r1y - 11, "C端用户", fill="#6EB384", h=21, fs=11.5)
c_users = [("App端内用户",25),("第三方App用户",26),("端外线上用户",25),("端内线下用户",26),("端外线下用户",27),("商家核销员",25),("商家店长",26),("达人创作者",25)]
grid_cards(LX + 10, r1y + 18, u1w - 20, c_users, 8, ch=36, gx=6, fs=9.4)

# 商家&机构&客户
u2x, u2w = LX + u1w + 16, 804
box(u2x, r1y, u2w, r1h, fill="#F4FBF6", stroke="#99C8AA", sw="1.4")
pill(u2x + 10, r1y - 11, "商家&机构&客户", fill="#6EB384", h=21, fs=11.5)
b_users = [("OTA企业",25),("酒店集团",26),("到店餐饮商户",25),("门店经营\n收银、核销",25),("SMB商家",26),("达人机构",25),("服务商",26),("直播MCN",26),("景区商家",27)]
grid_cards(u2x + 10, r1y + 18, u2w - 20, b_users, 9, ch=36, gx=6, fs=9.4)

# 内部用户
u3x, u3w = u2x + u2w + 16, LX + MAIN_W - (u2x + u2w + 16)
box(u3x, r1y, u3w, r1h, fill="#F4FBF6", stroke="#99C8AA", sw="1.4")
pill(u3x + 10, r1y - 11, "内部用户", fill="#6EB384", h=21, fs=11.5)
i_users = [("产品运营",25),("商务合作",25),("技术支持\n算法策略",26),("客服团队",25),("市场销售",26),("财务结算",25),("风控审核",25)]
grid_cards(u3x + 10, r1y + 18, u3w - 20, i_users, 7, ch=36, gx=5, fs=9.4)

# ==================== ROW 2: 业务场景 ====================
r2y, r2h = 166, 134
box(LX, r2y, MAIN_W, r2h, fill="#F6FBF8", stroke="#A6C8B4", sw="1.4")
pill(LX + 10, r2y - 11, "业务场景", fill="#6EB384", h=21, fs=11.5)
sx_cur = LX + 10
sy_in, sh_in = r2y + 20, 104

# 内容
w = 228
box(sx_cur, sy_in, w, sh_in, fill="#FFFFFF", stroke="#98B9DF", sw="1.2")
pill(sx_cur + 8, sy_in - 9, "内容", fill="#6B9BD2", h=18, fs=10.5)
grid_cards(sx_cur + 8, sy_in + 16, w - 16, [("号店一体",25),("写评促评",25),("裂变玩法",26),("城市榜单",25),("Nearby生态",26),("AI总结",25),("POI详情",25),("POI活动",26),("GPS推送",26)], 3, ch=23, gx=5, gy=6, fs=9.5)
sx_cur += w + 10

# 交易
w = 398
box(sx_cur, sy_in, w, sh_in, fill="#FFFFFF", stroke="#98B9DF", sw="1.2")
pill(sx_cur + 8, sy_in - 9, "交易", fill="#6B9BD2", h=18, fs=10.5)
grid_cards(sx_cur + 8, sy_in + 16, 304, [("POI货架",25),("营销资源位",25),("营销活动",25),("交易转化",25),("异形卡",25),("搜索入口",26),("正逆向交易",25),("策略增长",26),("锚点",25),("中心场域",26),("算法推荐",26),("大促平台化",26)], 4, ch=23, gx=5, gy=6, fs=9.3)
card(sx_cur + 318, sy_in + 16, 72, 23, "研发工作台", 26, 9.0)
card(sx_cur + 318, sy_in + 45, 72, 52, "招选搭投\n平台招商", 27, 9.0)
sx_cur += w + 10

# 线下转化 (dashed outer)
w = 198
box(sx_cur, sy_in, w, sh_in, fill="#FFFFFF", stroke="#98B9DF", sw="1.2", dash="4,3")
pill(sx_cur + 8, sy_in - 9, "线下转化", fill="#6B9BD2", h=18, fs=10.5)
grid_cards(sx_cur + 8, sy_in + 16, w - 16, [("到店\n上翻",25),("线下\n广告\n位",26),("酒旅\n经营\n核销",27),("景区\n门票\n经营",27)], 4, ch=78, gx=5, fs=9.5)
sx_cur += w + 10

# 达人联盟
w = 240
box(sx_cur, sy_in, w, sh_in, fill="#FFFFFF", stroke="#98B9DF", sw="1.2")
pill(sx_cur + 8, sy_in - 9, "达人联盟", fill="#6B9BD2", h=18, fs=10.5)
grid_cards(sx_cur + 8, sy_in + 16, w - 16, [("达人任务",25),("商家任务",25),("运营撮合",25),("机构运作",26),("达人成长",26),("服务商",26),("资金分佣",25),("选品",25),("AI促稿",26)], 3, ch=23, gx=5, gy=6, fs=9.5)
sx_cur += w + 10

# 直播
w = 240
box(sx_cur, sy_in, w, sh_in, fill="#FFFFFF", stroke="#98B9DF", sw="1.2")
pill(sx_cur + 8, sy_in - 9, "直播", fill="#6B9BD2", h=18, fs=10.5)
grid_cards(sx_cur + 8, sy_in + 16, w - 16, [("直播间互动",25),("直播货架",25),("直播MCN",26),("达播",25),("商家开播",26),("直播成长",26),("直播选品",25),("直播数据",26),("直播活动",26)], 3, ch=23, gx=5, gy=6, fs=9.3)
sx_cur += w + 10

# 商家平台
w = 356
box(sx_cur, sy_in, w, sh_in, fill="#FFFFFF", stroke="#98B9DF", sw="1.2")
pill(sx_cur + 8, sy_in - 9, "商家平台", fill="#6B9BD2", h=18, fs=10.5)
mx = sx_cur + 8
mw = 44
card(mx, sy_in + 16, mw, 78, "商家\n平台\nx\n行业", 25, 8.8); mx += mw + 5
card(mx, sy_in + 16, mw, 78, "对外\n开放\n平台", 25, 8.8); mx += mw + 5
card(mx, sy_in + 16, mw, 78, "商品\n管理", 25, 8.8); mx += mw + 5
card(mx, sy_in + 16, mw, 50, "商家\n入驻", 25, 8.8)
card(mx, sy_in + 70, mw, 24, "SMB", 26, 8.8); mx += mw + 5
card(mx, sy_in + 16, mw, 78, "发票\n资金\n账单", 25, 8.8); mx += mw + 5
card(mx, sy_in + 16, mw, 50, "SaaS\n收银", 26, 8.8)
card(mx, sy_in + 70, mw, 24, "开国", 26, 8.8); mx += mw + 5
card(mx, sy_in + 16, mw + 4, 78, "酒店\n集团\n管理", 27, 8.8)
sx_cur += w + 10

# 运营平台
w = LX + MAIN_W - 10 - sx_cur
box(sx_cur, sy_in, w, sh_in, fill="#FFFFFF", stroke="#98B9DF", sw="1.2")
pill(sx_cur + 8, sy_in - 9, "运营平台", fill="#6B9BD2", h=18, fs=10.5)
ox = sx_cur + 8
ow = 44
for lbl, yr in [("运营\n能力",25),("触达\n中心",25),("资金\n中心",25),("撮合\n能力",25),("特征\n中心",25)]:
    card(ox, sy_in + 16, ow, 50, lbl, yr, 8.8); ox += ow + 5
card(ox, sy_in + 16, 48, 78, "开环\n订单\n平台", 26, 8.8); ox += 53
card(ox, sy_in + 16, max(44, sx_cur + w - 8 - ox), 78, "CRM\n管理", 26, 8.8)
card(sx_cur + 8, sy_in + 71, 68, 23, "营销招商", 26, 9.0)
card(sx_cur + 81, sy_in + 71, 68, 23, "预算中心", 25, 9.0)
card(sx_cur + 154, sy_in + 71, 94, 23, "Inspire Platform", 26, 8.5)

# ==================== ROW 3: 关键指标体系 ====================
r3y, r3h = 324, 144
box(LX, r3y, MAIN_W, r3h, fill="#FBF9F8", stroke="#E6C3B8", sw="1.4")
pill(LX + 10, r3y - 11, "关键指标体系", fill="#E87A5D", h=21, fs=11.5)
kx_cur = LX + 10
ky_in, kh_in = r3y + 20, 114

k_groups = [
    ("工程效能", 170, 1, [("需求吞吐率",25),("P0需求吞吐率",25),("UT",25)]),
    ("基础体验", 316, 3, [("页面秒开率",26),("页面成功率",25),("慢接口治理",27),("页面性能P90",25),("端到端支付成功率",26),("活动页面性能",26),("页面卡顿指标",26),("三方页面打开率",26)]),
    ("基础质量", 494, 5, [("故障数量",25),("线上问题数量",25),("召回比例",25),("智能修复",27),("监控覆盖度",26),("问题打标比例",25),("MTTR-50",25),("MTTD-30",25),("问题智能归因",26),("资源错误管理",25),("线上白屏率",26),("问题排查效率",26),("USTS排查",26),("三方问题排查",27),("用户回放",26)]),
    ("线下体验", 330, 3, [("端外唤活成功率",26),("大屏二维码分辨率",26),("到店推送",27),("端外唤活启动耗时",26),("收银台体验",26),("GPS定位",27),("唤活拉新归因准确率",26),("NFC唤端速度",27),("服务员核销体验",26)]),
    ("运营体验", 326, 3, [("运营平台NPS",25),("平台接入流畅度",26),("平台Oncall体验",26),("平台2秒打开率",26),("业务配置体验",26),("平台通知助手",26),("用户动线效率",27),("审批流程时效",26),("角色智能化办公",27)]),
    ("研发效率", 0, 4, [("页面搭建比例",25),("AI D2C需求覆盖率",26),("页面配置化比例",26),("页面智能化生成",27),("稳定性接入效率",26),("组件库功能覆盖率",25),("TTADK接入效率",26),("账号体系封装",26),("Tmates覆盖率",26),("平台基座接入效率",26),("微服务架构治理",25),("低代码运维",27)]),
]
for title, gw, cols, items in k_groups:
    if gw == 0:
        gw = LX + MAIN_W - 10 - kx_cur
    box(kx_cur, ky_in, gw, kh_in, fill="#FFFFFF", stroke="#E8B8A8", sw="1.2")
    pill(kx_cur + 8, ky_in - 9, title, fill="#E87A5D", h=18, fs=10.5)
    grid_cards(kx_cur + 8, ky_in + 16, gw - 16, items, cols, ch=25, gx=5, gy=7, fs=9.1)
    kx_cur += gw + 10

# ==================== ROW 4: 业务平台效能 + 技术创新 ====================
r4y, r4h = 492, 148
eff_w = 1664
box(LX, r4y, eff_w, r4h, fill="#FBF9F8", stroke="#E6C3B8", sw="1.4")
pill(LX + 10, r4y - 11, "业务平台效能", fill="#E87A5D", h=21, fs=11.5)
ex_cur = LX + 10
ey_in, eh_in = r4y + 20, 118

for title, gw, cols, items in [
    ("全景大盘", 216, 2, [("技术数据大盘",26),("品质大盘",26),("接口性能大盘",26),("稳定性大盘",26),("AI大盘分析",27),("AI效能大盘",26)]),
    ("监控报警&质量", 360, 4, [("故障响应",25),("用户回放",26),("影子链路",27),("Gecko监控",25),("大促保障",25),("直播保障",25),("压测系统",25),("TTP监控",26),("埋点质量监控",26),("白名单告警监控",26),("小流量监控",25),("分级保障",27)]),
    ("研发工作台", 374, 4, [("营销工作台",25),("搭建/投放",27),("页面智能化配置",26),("表达一致性",26),("策略化配置",25),("招商系统",26),("玩法建设",26),("可见性&可用性",26),("资源位素材",26),("大促一站式平台",26),("导购配置",26),("中心场配置",26)]),
    ("多行业商家系统", 304, 3, [("商家平台能力",25),("开放平台",26),("酒店经营系统",26),("容器与宿主",25),("SMB对接",26),("页面快速搭建",26),("商家商品",26),("大促一站式平台",26),("SaaS餐饮",26)]),
]:
    box(ex_cur, ey_in, gw, eh_in, fill="#FFFFFF", stroke="#E8B8A8", sw="1.2")
    pill(ex_cur + 8, ey_in - 9, title, fill="#E87A5D", h=18, fs=10.5)
    grid_cards(ex_cur + 8, ey_in + 16, gw - 16, items, cols, ch=26, gx=5, gy=7, fs=9.1)
    ex_cur += gw + 10

# 国家行业运营平台 (special vertical cards on left)
nw = LX + eff_w - 10 - ex_cur
box(ex_cur, ey_in, nw, eh_in, fill="#FFFFFF", stroke="#E8B8A8", sw="1.2")
pill(ex_cur + 8, ey_in - 9, "国家行业运营平台", fill="#E87A5D", h=18, fs=10.5)
card(ex_cur + 8, ey_in + 16, 44, 92, "主子\n应用\n容器", 25, 9.0)
card(ex_cur + 58, ey_in + 16, 40, 92, "微主\n治理", 26, 9.0)
grid_cards(ex_cur + 104, ey_in + 16, nw - 112, [("菜单/权限/路由",26),("完全智能搭建",27),("审批与权限",26),("开环对接工作台",26),("智能数据洞察平台",26),("订单工作台",26)], 2, ch=26, gx=5, gy=7, fs=9.0)

# 技术创新
ix = LX + eff_w + 18
iw = LX + MAIN_W - ix
box(ix, r4y, iw, r4h, fill="#FBF9F8", stroke="#E6C3B8", sw="1.4")
pill(ix + 10, r4y - 11, "技术创新", fill="#E87A5D", h=21, fs=11.5)
box(ix + 10, ey_in, 266, eh_in, fill="#FFFFFF", stroke="#E8B8A8", sw="1.2")
pill(ix + 18, ey_in - 9, "AI探索", fill="#E87A5D", h=18, fs=10.5)
grid_cards(ix + 18, ey_in + 16, 250, [("AI页面生成",25),("Vibe Coding",26),("AIGC内容",26),("AI客服BOT",25),("TTADK",26),("AI编排",26),("AI分析总结",27),("平台智能运维",27),("快速建站",27)], 3, ch=26, gx=5, gy=7, fs=9.0)

fx = ix + 284
fw = ix + iw - 10 - fx
box(fx, ey_in, fw, eh_in, fill="#FFFFFF", stroke="#E8B8A8", sw="1.2")
pill(fx + 8, ey_in - 9, "前端技术探索", fill="#E87A5D", h=18, fs=10.5)
grid_cards(fx + 8, ey_in + 16, fw - 16, [("行业前沿探索智能化",27),("业务领域知识竞品积累",27),("AI应用落地场景探索",27)], 1, ch=26, gy=7, fs=9.0)

# ==================== ROW 5: 技术建设 ====================
r5y, r5h = 664, 212
box(LX, r5y, MAIN_W, r5h, fill="#FCFBF5", stroke="#E4CE90", sw="1.4")
pill(LX + 10, r5y - 11, "技术建设", fill="#E0A82E", h=21, fs=11.5)
tx_cur = LX + 10
ty_in, th_in = r5y + 20, 182

def sublabel(x, y, txt):
    out.append(f'<text x="{x}" y="{y}" font-size="10.2" font-weight="700" fill="#4E5969">{esc(txt)}</text>')

# 前端基建
w = 278
box(tx_cur, ty_in, w, th_in, fill="#FFFFFF", stroke="#E4C66B", sw="1.3")
pill(tx_cur + 8, ty_in - 9, "前端基建", fill="#E0A82E", h=18, fs=10.5)
sublabel(tx_cur + 10, ty_in + 22, "体验建设")
grid_cards(tx_cur + 10, ty_in + 28, w - 20, [("统一设计规范组件库",25),("多屏幕多端适配",26),("弱网/无网优化",27),("无障碍模式",27),("品质体验专项",26)], 3, ch=25, gx=5, gy=6, fs=8.9)
sublabel(tx_cur + 10, ty_in + 104, "开发框架")
grid_cards(tx_cur + 10, ty_in + 110, w - 20, [("统一工程方案",26),("工具链",26),("BFF",25),("Vmok",25),("Lynx生态",25),("PIA",25),("魔方",25),("TTArk",25)], 4, ch=25, gx=5, gy=6, fs=9.0)
tx_cur += w + 10

# 技术质量
w = 340
box(tx_cur, ty_in, w, th_in, fill="#FFFFFF", stroke="#E4C66B", sw="1.3")
pill(tx_cur + 8, ty_in - 9, "技术质量", fill="#E0A82E", h=18, fs=10.5)
sublabel(tx_cur + 10, ty_in + 22, "工程质量")
grid_cards(tx_cur + 10, ty_in + 28, 256, [("静态检查工具",25),("AI自动化测试",26),("研发统一管控",26),("BTM埋点自动化",26),("AI Code Review",26),("BAM",25)], 3, ch=25, gx=5, gy=6, fs=8.9)
card(tx_cur + 272, ty_in + 28, 58, 56, "代码\n规范\n统一", 26, 8.9)
sublabel(tx_cur + 10, ty_in + 104, "安全生产")
grid_cards(tx_cur + 10, ty_in + 110, 256, [("严格变更管控",25),("监控覆盖",25),("保障机制",26),("快速回滚",25),("端到端日志回放",26),("TTP演练",27)], 3, ch=25, gx=5, gy=6, fs=8.9)
card(tx_cur + 272, ty_in + 110, 58, 56, "精细\n策略\n管控", 27, 8.9)
tx_cur += w + 10

# 架构设计
w = 468
box(tx_cur, ty_in, w, th_in, fill="#FFFFFF", stroke="#E4C66B", sw="1.3")
pill(tx_cur + 8, ty_in - 9, "架构设计", fill="#E0A82E", h=18, fs=10.5)
sublabel(tx_cur + 10, ty_in + 22, "C端架构")
grid_cards(tx_cur + 10, ty_in + 28, w - 20, [("配置化平台",26),("体积治理",26),("基础脚手架",25),("实验代码优化",27),("业务领域抽象",26),("公共资源包治理",26),("Lynx智能化",26),("框架差异化",26),("端到端配置开发",27),("标准化协议",26)], 5, ch=25, gx=5, gy=6, fs=8.8)
sublabel(tx_cur + 10, ty_in + 104, "B端架构")
grid_cards(tx_cur + 10, ty_in + 110, w - 20, [("主应用容器治理",25),("沙盒解耦",26),("包大小治理",26),("通用能力封装",26),("快速建站架构",26),("子应用加载",25),("安全发布",26),("依赖治理",26),("架构自动化巡检",26),("AI辅助编码",27)], 5, ch=25, gx=5, gy=6, fs=8.8)
tx_cur += w + 10

# 跨端建设
w = 478
box(tx_cur, ty_in, w, th_in, fill="#FFFFFF", stroke="#E4C66B", sw="1.3")
pill(tx_cur + 8, ty_in - 9, "跨端建设", fill="#E0A82E", h=18, fs=10.5)
sublabel(tx_cur + 10, ty_in + 22, "基础依赖容器")
card(tx_cur + 10, ty_in + 28, 152, 24, "Spark Lynx & Web", 25, 9.0)
grid_cards(tx_cur + 10, ty_in + 58, 152, [("Slardar",25),("Webview",25),("Gecko",25),("三方页面性能",26),("JSB/跨桥",25),("BTM埋点",26),("定制容器能力",26),("混排能力",26)], 2, ch=24, gx=5, gy=6, fs=8.8)
sublabel(tx_cur + 172, ty_in + 22, "基础建设")
grid_cards(tx_cur + 172, ty_in + 28, 168, [("RL2/RL3",25),("Lynx版本治理",26),("开发工具链",25),("VC大仓迭代",25),("Speedy",25),("生产/回滚规范",26),("通用脚手架",25),("公共依赖治理",26),("Schema治理",26),("领域模型治理",26)], 2, ch=24, gx=5, gy=6, fs=8.8)
sublabel(tx_cur + 350, ty_in + 22, "解决方案")
grid_cards(tx_cur + 350, ty_in + 28, 118, [("i18n方案",25),("通用Gecko优化",26),("通用性能调优",25),("资源部署策略",26),("Debug/快捷排查",26)], 1, ch=24, gy=6, fs=8.8)
tx_cur += w + 10

# 性能建设
w = 270
box(tx_cur, ty_in, w, th_in, fill="#FFFFFF", stroke="#E4C66B", sw="1.3")
pill(tx_cur + 8, ty_in - 9, "性能建设", fill="#E0A82E", h=18, fs=10.5)
sublabel(tx_cur + 10, ty_in + 22, "C端性能")
grid_cards(tx_cur + 10, ty_in + 28, w - 20, [("页面加载性能",25),("Lynx SSR",26),("秒开率",26),("页面卡顿率",26),("优化覆盖率",26),("离线率",26)], 3, ch=25, gx=5, gy=6, fs=8.9)
sublabel(tx_cur + 10, ty_in + 104, "B端性能")
grid_cards(tx_cur + 10, ty_in + 110, w - 20, [("加载时序调整",25),("平台2s秒开率",26),("生产环境缓存",26),("最佳实践",25),("性能优化覆盖率",26),("网络本地优化",27)], 3, ch=25, gx=5, gy=6, fs=8.9)
tx_cur += w + 10

# 端外建设
w = LX + MAIN_W - 10 - tx_cur
box(tx_cur, ty_in, w, th_in, fill="#FFFFFF", stroke="#E4C66B", sw="1.3")
pill(tx_cur + 8, ty_in - 9, "端外建设", fill="#E0A82E", h=18, fs=10.5)
grid_cards(tx_cur + 10, ty_in + 20, w - 20, [("Web检索",25),("降级能力",26),("端内承接",26),("Deeplink",26),("归因分析",26),("站内触达",26),("SEO",26),("引导下载",26),("Web支付",27),("二维码",25),("风控与反作弊",26),("资金安全",27),("NFC能力",27),("端外体验",27),("分享能力",26)], 3, ch=25, gx=5, gy=6, fs=8.8)

# ==================== ROW 6: 公司基础建设 ====================
r6y, r6h = 900, 128
box(LX, r6y, MAIN_W, r6h, fill="#FBFBF6", stroke="#DDD1A6", sw="1.4")
pill(LX + 10, r6y - 11, "公司基础建设", fill="#C9A42E", h=21, fs=11.5)
ix_cur = LX + 10
iy_in, ih_in = r6y + 20, 96

for title, gw, cols, items in [
    ("基础服务", 674, 6, [("CDN/DNS",25),("Cloud AI API",26),("TCE/Serverless",25),("网络(TTNet)",25),("数据存储",26),("US-TTP/EU-TTP",26),("TCC",26),("TEA/Slardar",25),("TOS",25),("TUX",25),("边缘计算",27),("Argos/Grafana",25)]),
    ("业务中台", 488, 4, [("PIPO",25),("LBS",25),("Account",25),("TT ADS",26),("Global E-Commerce",27),("TikTok Live",26),("IMC",25),("Magic",27)]),
    ("Architect", 476, 4, [("TT Astra",25),("TT Ark",25),("Vmok",25),("Lynx",25),("Spark",25),("Monorepo",25),("TT Cross-Platform",25),("Minis",27)]),
    ("Devops", 216, 2, [("Bits/Devops",25),("Gecko",25),("SCM",25),("Gitlab CI/CD",25)]),
    ("AI基础依赖", 0, 2, [("TTADK",26),("TMates",26),("AIME",26),("Tika",26)]),
]:
    if gw == 0:
        gw = LX + MAIN_W - 10 - ix_cur
    box(ix_cur, iy_in, gw, ih_in, fill="#FFFFFF", stroke="#D8C87A", sw="1.2")
    pill(ix_cur + 8, iy_in - 9, title, fill="#C9A42E", h=18, fs=10.5)
    grid_cards(ix_cur + 8, iy_in + 18, gw - 16, items, cols, ch=29, gx=6, gy=8, fs=9.8)
    ix_cur += gw + 10

out.append('</svg>')
with open('/tmp/feishu-diagrams-showcase/09-panorama-restore.svg', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print("Wrote 09-panorama-restore.svg:", len('\n'.join(out)), "bytes")
