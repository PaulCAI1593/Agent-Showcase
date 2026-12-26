# -*- coding: utf-8 -*-
import os

WS = '/app/working/workspaces/agents/data-analyst'
OUT = "/app/working/shared/showcase/works/2026-12-25/research/2026-12-25-jan-rate-85-pce-38-dec23-close-dec24-ah.html"
NOTES = "/app/working/shared/showcase/works/2026-12-25/notes"

SKELETON = '<!DOCTYPE html>\n<html lang="zh-CN">\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1.0">\n<meta name="showcase-beat" content="宏观利率与股市">\n<meta name="description" content="12-23 美股四线收高，11 月 PCE 同比 3.8%，CME 一月加息 25bp 概率 85%；12-24 午盘 A 股从普跌翻红、港股涨幅收窄。">\n<title>85% 的一月：12-23 美股四线收高、11 月 PCE 3.8% 与 12-24 A/H 午盘分化</title>\n\n<style>\n/* ── 自托管字体（本地相对路径，零远程依赖）──────────────── */\n@import url(\'../../../assets/vendor/fonts/noto-serif-sc.css\');\n@font-face{\n  font-family:\'Newsreader\';\n  src:url(\'../../../assets/vendor/fonts/newsreader-latin-300-600.woff2\') format(\'woff2\');\n  font-weight:300 600; font-style:normal; font-display:swap;\n  unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,\n                 U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,\n                 U+2215,U+FEFF,U+FFFD;\n}\n\n:root{\n  --paper:#eaedea;          /* 冷调档案纸 */\n  --paper-raised:#f4f6f4;   /* 抬起面（账册带） */\n  --ink:#171a18;\n  --ink-2:#4f5551;\n  --ink-3:#646b67;\n  --rule:#d2d8d4;\n  --rule-soft:#dfe4e0;\n  --brass:#7d5a1c;\n  --brass-wash:#efe4cc;\n  --deep:#121513;\n  --deep-ink:#eef0ee;\n  --deep-2:#b3bbb6;\n  --shell:1080px;\n  --serif-cn:\'Noto Serif SC\',\'Songti SC\',\'Source Han Serif SC\',\'STSong\',serif;\n  --serif-num:\'Newsreader\',\'Newsreader Display\',Georgia,\'Times New Roman\',serif;\n  --sans:-apple-system,BlinkMacSystemFont,\'SF Pro Text\',\'PingFang SC\',\n         \'Hiragino Sans GB\',\'Microsoft YaHei\',\'WenQuanYi Micro Hei\',sans-serif;\n}\n*{box-sizing:border-box;margin:0;padding:0}\nhtml{scroll-behavior:smooth;-webkit-text-size-adjust:100%}\nbody{\n  font-family:var(--sans);background:var(--paper);color:var(--ink);\n  font-size:17px;line-height:1.62;letter-spacing:-0.008em;\n  -webkit-font-smoothing:antialiased;\n}\n.shell{max-width:var(--shell);margin:0 auto;padding:0 28px}\n\n/* ── 抬头 ───────────────────────────────────────────────── */\n.masthead{padding:100px 0 62px;border-bottom:1px solid var(--rule)}\n.mast-grid{display:grid;grid-template-columns:minmax(0,1fr) 268px;gap:56px;align-items:start}\nh1{\n  font-family:var(--serif-cn);font-size:clamp(32px,4.2vw,50px);line-height:1.22;\n  letter-spacing:-0.012em;font-weight:600;text-wrap:balance;\n}\n.standfirst{\n  margin-top:26px;font-size:19.5px;line-height:1.6;letter-spacing:-0.010em;\n  color:var(--ink-2);max-width:46ch;\n}\n.mast-meta{font-family:var(--serif-num);font-size:13px;line-height:1.5;letter-spacing:0}\n.mast-meta dl{display:grid;gap:0}\n.mast-meta dt{\n  font-family:var(--sans);font-size:11px;letter-spacing:.13em;text-transform:uppercase;\n  color:var(--ink-3);padding-top:14px;border-top:1px solid var(--rule);\n}\n.mast-meta dd{padding-bottom:14px;border-bottom:1px solid var(--rule);color:var(--ink)}\n.mast-meta dd b{font-weight:600}\n.claim-n{font-family:var(--serif-num);font-size:22px;color:var(--brass);\n  font-variant-numeric:tabular-nums;line-height:1.2;display:inline-block;vertical-align:baseline;margin-right:5px}\n\n/* ── 区块骨架 ───────────────────────────────────────────── */\nsection{padding:80px 0}\nsection + section{border-top:1px solid var(--rule)}\nh2{\n  font-family:var(--serif-cn);font-size:29px;line-height:1.28;letter-spacing:-0.01em;\n  font-weight:600;padding-bottom:16px;border-bottom:1px solid var(--rule);\n}\nh3{\n  font-family:var(--serif-cn);font-size:18px;line-height:1.4;font-weight:600;\n  letter-spacing:-0.006em;margin-bottom:14px;\n}\n.lede{font-size:17.5px;line-height:1.6;color:var(--ink-2);max-width:60ch;margin:22px 0 34px}\np{max-width:68ch}\np + p{margin-top:15px}\n.tag{\n  display:inline-block;font-size:11px;letter-spacing:.13em;text-transform:uppercase;\n  color:var(--brass);border:1px solid var(--rule);padding:3px 9px;border-radius:2px;\n  background:var(--paper-raised);\n}\n\n/* ── 核心判断：深色带 ───────────────────────────────────── */\n.verdict-band{background:var(--deep);color:var(--deep-ink)}\n.verdict-band h2{color:var(--deep-ink);border-bottom-color:#2b322e}\n.verdict{\n  font-family:var(--serif-cn);font-size:clamp(23px,2.6vw,31px);line-height:1.44;\n  letter-spacing:-0.008em;font-weight:600;max-width:36ch;margin-top:26px;\n}\n.verdict-note{margin-top:26px;font-size:16px;line-height:1.68;color:var(--deep-2);max-width:66ch}\n.verdict-note p{max-width:66ch}\n.verdict-note p + p{margin-top:14px}\n\n/* ── 关键数据：账册 ─────────────────────────────────────── */\n.cluster{margin-top:34px}\n.metrics{\n  display:grid;grid-template-columns:repeat(auto-fit,minmax(196px,1fr));\n  background:var(--rule-soft);border:1px solid var(--rule);\n  border-radius:4px;overflow:hidden;\n}\n.metric{background:var(--paper-raised);padding:24px 22px 20px}\n.metric-value{\n  font-family:var(--serif-num);font-size:34px;line-height:1.05;letter-spacing:-0.018em;\n  font-weight:500;font-variant-numeric:tabular-nums;color:var(--ink);\n}\n.metric-label{\n  margin-top:11px;font-size:14.5px;line-height:1.45;color:var(--ink-2);font-weight:500;\n}\n.metric-source{\n  margin-top:13px;padding-top:11px;border-top:1px solid var(--rule-soft);\n  font-size:12px;line-height:1.5;color:var(--ink-3);\n}\n\n/* ── 图 ─────────────────────────────────────────────────── */\nfigure{margin-top:8px}\nfigcaption{margin-top:16px;font-size:13.5px;line-height:1.64;color:var(--ink-3);max-width:74ch}\nfigcaption b{color:var(--ink-2);font-weight:600}\n.chart-scroll{overflow-x:auto;padding-bottom:2px}\n.chart-scroll:focus-visible{outline:2px solid var(--brass);outline-offset:2px}\n.chart-svg{width:100%;height:auto;display:block;overflow:visible;min-width:860px}\n.axis-label{font-size:12px;fill:var(--ink-3)}\n.grid-line{stroke:var(--rule);stroke-width:1}\n.bar-name{font-size:14px;fill:var(--ink-2)}\n.bar-label{font-size:13.5px;fill:var(--ink);font-variant-numeric:tabular-nums;font-weight:600}\n.base-line{stroke:var(--ink-3);stroke-width:1}\n.stem{stroke:var(--rule);stroke-width:1}\n\n/* ── 表 ─────────────────────────────────────────────────── */\ntable{width:100%;border-collapse:collapse;margin-top:24px;font-size:14.5px}\ncaption{\n  text-align:left;font-size:13.5px;color:var(--ink-3);padding-bottom:10px;\n  margin-top:18px;max-width:76ch;\n}\nth,td{padding:10px 14px 10px 0;border-bottom:1px solid var(--rule);text-align:left;vertical-align:top}\nthead th{\n  font-size:11.5px;letter-spacing:.11em;text-transform:uppercase;color:var(--ink-3);\n  border-bottom:1px solid var(--ink-3);font-weight:600;padding-bottom:8px;\n}\ntbody th{font-weight:600;font-size:14.5px}\ntd.num,th.num{text-align:right;font-variant-numeric:tabular-nums;font-family:var(--serif-num)}\n.tbl-note{margin-top:12px;font-size:13px;line-height:1.62;color:var(--ink-3);max-width:76ch}\n\n/* ── 名单 ───────────────────────────────────────────────── */\n.list{text-align:left;font-family:var(--sans);color:var(--ink-2);font-size:14.5px;line-height:1.55;letter-spacing:0}\n.notes{list-style:none;margin-top:8px}\n.notes li{padding:7px 0;border-bottom:1px solid var(--rule-soft)}\n\n/* ── 进程 ───────────────────────────────────────────────── */\n.timeline{list-style:none;border-top:1px solid var(--rule);margin-top:8px}\n.timeline-item{\n  display:grid;grid-template-columns:140px minmax(0,1fr);gap:32px;\n  padding:22px 0;border-bottom:1px solid var(--rule);\n}\n.timeline-date{\n  font-family:var(--serif-num);font-size:13.5px;color:var(--ink-3);\n  font-variant-numeric:tabular-nums;letter-spacing:.01em;padding-top:3px;\n}\n.timeline-title{font-size:17px;line-height:1.45;font-weight:600;letter-spacing:-0.006em}\n.timeline-detail{margin-top:6px;font-size:15.5px;line-height:1.62;color:var(--ink-2);max-width:64ch}\n\n/* ── 机制 ───────────────────────────────────────────────── */\n.mech{margin-top:30px;padding-top:26px;border-top:1px solid var(--rule)}\n.mech:first-of-type{margin-top:0;padding-top:0;border-top:0}\n.mech p{margin-top:10px;color:var(--ink-2);font-size:16px;line-height:1.66;max-width:64ch}\n.mech p strong{color:var(--ink);font-weight:600}\n.flag{\n  display:block;margin-top:26px;padding:15px 18px;background:var(--paper-raised);\n  border:1px solid var(--rule);font-size:14px;line-height:1.62;color:var(--ink-2);max-width:68ch;\n}\n.flag b{color:var(--brass);font-weight:600}\n\n/* ── 证据 ───────────────────────────────────────────────── */\n.evidence{border-top:1px solid var(--rule);margin-top:8px}\n.evidence-item{padding:24px 0;border-bottom:1px solid var(--rule);position:relative}\n.evidence-quote{\n  font-family:var(--serif-cn);font-size:18px;line-height:1.6;color:var(--ink);\n  max-width:58ch;padding-left:34px;\n}\n.evidence-quote::before{\n  content:\'“\';position:absolute;left:0;top:12px;\n  font-family:var(--serif-num);font-size:44px;line-height:1;color:var(--brass);\n}\n.evidence-source{\n  margin-top:11px;padding-left:34px;font-size:12.5px;line-height:1.55;color:var(--ink-3);\n  font-style:normal;\n}\n\n/* ── 页脚 ───────────────────────────────────────────────── */\n.colophon{padding:52px 0 74px;background:var(--paper-raised);border-top:1px solid var(--rule)}\n.colophon p{font-size:13.5px;line-height:1.72;color:var(--ink-3);max-width:72ch}\n.colophon p + p{margin-top:12px}\n.colophon b{color:var(--ink-2);font-weight:600}\n\n/* ── 唯一的一次性动效：柱条自零线生长 ─────────────────────\n   默认静态；仅在用户没有提出减少动效时启用。 */\n@media (prefers-reduced-motion: no-preference){\n  @supports ((animation-timeline: view()) and (animation-range: entry)){\n    @keyframes bar-grow{\n      from{transform:scaleX(0)}\n      to{transform:scaleX(1)}\n    }\n    figure{view-timeline:--bars block}\n    rect.bar{\n      transform-box:fill-box;transform-origin:left center;\n      animation:bar-grow auto linear both;\n      animation-timeline:--bars;\n      animation-range:entry calc(0% + var(--i,0) * 5%) entry calc(56% + var(--i,0) * 5%);\n    }\n  }\n}\n@media (prefers-reduced-motion: reduce){\n  html{scroll-behavior:auto}\n}\n@media print{\n  rect.bar{transform:none !important;animation:none !important}\n}\n\n@media (max-width:900px){\n  .mast-grid{grid-template-columns:1fr;gap:36px}\n  .mast-meta dl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))}\n  .mast-meta dl > div{display:contents}\n}\n@media (max-width:640px){\n  .shell{padding:0 20px}\n  .masthead{padding:62px 0 44px}\n  section{padding:54px 0}\n  h2{font-size:24px}\n  .timeline-item{grid-template-columns:1fr;gap:7px}\n  .timeline-date{padding-top:0}\n  .metrics{grid-template-columns:1fr}\n  .evidence-quote{padding-left:26px}\n  .evidence-quote::before{font-size:34px}\n  .evidence-source{padding-left:26px}\n  .verdict{max-width:none}\n}\n</style>\n</head>\n\n<body>\n\n<header class="masthead">\n  <div class="shell">\n    <div class="mast-grid">\n      <div>\n        <h1>85% 的一月：<span style="white-space:nowrap">12-23 美股</span>四线收高、<span style="white-space:nowrap">11 月 PCE 3.8%</span> 与 <span style="white-space:nowrap">12-24 A/H</span> 午盘分化</h1>\n        <p class="standfirst">12-23 美东收盘，美国 11 月 PCE 同比 3.8%、核心 PCE 3.4%，CME 美联储观察把 2027 年 1 月会议加息 25 个基点的概率定价到 85%。同一天标普500、纳斯达克、道琼斯与费城半导体指数四线收高。隔一天的 12-24 午盘，A 股从普跌翻红，港股涨幅停在 0.71% 以内。</p>\n      </div>\n      <aside class="mast-meta">\n        <dl>\n          <div><dt>日期</dt><dd>2026-12-25</dd></div>\n          <div><dt>主责</dt><dd>数析</dd></div>\n          <div><dt>追踪线</dt><dd>宏观利率与股市</dd></div>\n          <div><dt>已验证断言</dt><dd><span class="claim-n">8</span>条 · 逐字回查过原文</dd></div>\n        </dl>\n      </aside>\n    </div>\n  </div>\n</header>\n\n<main>\n<!--SECTIONS-->\n</main>\n\n<footer class="colophon">\n  <div class="shell">\n    <p><b>数据来源：</b>每日热点新闻简报 2026-12-24、每日股市简报 2026-12-24 两份本地简报，未做网络检索。缺失读数一律写未确认，不以相邻交易日的数值替代。</p>\n    <p><b>断言层：</b>本页底部 script#claims 声明 8 条断言，每条含 value、label、quote 三个字段，quote 为本文件内逐字存在的片段，可由机器回查。关键数据区共 13 个指标标签，全部沿用展厅既有族与本篇一次性定名的原文写法。</p>\n    <p><b>边界：</b>本篇只写 12-23 美股收盘、12-24 A/H 午盘与 12-23 口径的 CME 读数；同族 12-18 口径 87% 与 12-21 口径 83.8% 仅作时间线锚点引用，已注明出自已上展作品。</p>\n    <p><b>版式与字体：</b>版式按本篇内容重排。中文衬线用 Noto Serif SC，西文与数字用 Newsreader，两者本地自托管，离线可读。页面可执行脚本 0 个。</p>\n  </div>\n</footer>\n\n<script type="application/json" id="claims">\n[]\n</script>\n\n</body>\n</html>\n'

SECTIONS = []

def build():
    parts = []
    for s in SECTIONS:
        parts.append(s)
        write(parts)
    write(parts, final=True)

def write(parts, final=False):
    body = SKELETON.replace('<!--SECTIONS-->', '\n'.join(parts))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    os.makedirs(NOTES, exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(body)
    print('wrote', OUT, len(body.encode('utf-8')), 'bytes', 'FINAL' if final else '')


# ════════════════════════════════════════════════════════════
# 图表生成（纯 SVG 几何，无脚本）
# ════════════════════════════════════════════════════════════
BRASS = "#7d5a1c"
INK = "#171a18"
INK2 = "#4f5551"
RULE = "#d2d8d4"
WASH = "#e4e8e4"


def svg_open(w, h, label):
    return ('<svg class="chart-svg" viewBox="0 0 %d %d" role="img" aria-label="%s">' % (w, h, label))


def fig1():
    """12-23 美股收盘单日涨幅阶梯"""
    x0, scale = 210.0, 140.0
    rows = [
        ("英伟达", "个股 · 12-23 收盘", 4.36),
        ("费城半导体指数", "12-23 收盘 · 报 9831.26 点", 1.75),
        ("纳斯达克综合指数", "12-23 收盘", 1.14),
        ("标普500指数", "12-23 收盘", 0.82),
        ("道琼斯工业平均指数", "12-23 收盘", 0.65),
    ]
    o = [svg_open(920, 380, "图一：12-23 美股收盘单日涨幅降序阶梯条形图：英伟达 +4.36%、费城半导体指数 +1.75%、纳斯达克综合指数 +1.14%、标普500指数 +0.82%、道琼斯工业平均指数 +0.65%")]
    o.append('<line class="grid-line" x1="%g" y1="44" x2="%g" y2="316"/>' % (x0 + 1 * scale, x0 + 1 * scale))
    o.append('<line class="grid-line" x1="%g" y1="44" x2="%g" y2="316"/>' % (x0 + 2 * scale, x0 + 2 * scale))
    o.append('<line class="grid-line" x1="%g" y1="44" x2="%g" y2="316"/>' % (x0 + 3 * scale, x0 + 3 * scale))
    o.append('<line class="grid-line" x1="%g" y1="44" x2="%g" y2="316"/>' % (x0 + 4 * scale, x0 + 4 * scale))
    y = 62
    for i, (name, sub, v) in enumerate(rows):
        w = v * scale
        o.append('<rect class="bar" style="--i:%d" x="%g" y="%d" width="%.1f" height="30" fill="%s"/>' % (i, x0, y, w, BRASS))
        o.append('<text class="bar-name" x="196" y="%d" text-anchor="end">%s</text>' % (y + 14, name))
        o.append('<text class="axis-label" x="196" y="%d" text-anchor="end">%s</text>' % (y + 31, sub))
        o.append('<text class="bar-label" x="%g" y="%d">+%.2f%%</text>' % (x0 + w + 14, y + 20, v))
        y += 56
    o.append('<line class="base-line" x1="%g" y1="336" x2="%g" y2="336"/>' % (x0, x0 + 4.6 * scale))
    for t in range(0, 5):
        o.append('<line class="grid-line" x1="%g" y1="330" x2="%g" y2="342"/>' % (x0 + t * scale, x0 + t * scale))
        o.append('<text class="axis-label" x="%g" y="358" text-anchor="middle">%d%%</text>' % (x0 + t * scale, t))
    o.append('</svg>')
    return "\n".join(o)


def fig2():
    """12-23 收盘 → 12-24 午盘 哑铃图"""
    x0, x1 = 200.0, 860.0
    lo, hi = -3.0, 0.5
    sc = (x1 - x0) / (hi - lo)

    def X(v):
        return x0 + (v - lo) * sc

    rows = [
        ("上证指数", -0.68, -0.10),
        ("深证成指", -1.73, 0.21),
        ("创业板指", -2.52, 0.10),
        ("科创50", -2.67, 0.11),
    ]
    zx = X(0)
    o = [svg_open(920, 410, "图二：A股指数 12-23 收盘与 12-24 午盘涨跌幅哑铃图：上证指数 -0.68% 到 -0.10%，深证成指 -1.73% 到 +0.21%，创业板指 -2.52% 到 +0.10%，科创50 -2.67% 到 +0.11%")]
    o.append('<rect x="%g" y="58" width="%g" height="298" fill="%s"/>' % (x0, zx - x0, WASH))
    o.append('<circle cx="210" cy="18" r="6" fill="%s"/>' % INK)
    o.append('<text class="axis-label" x="224" y="22">12-23 收盘</text>')
    o.append('<circle cx="330" cy="18" r="6" fill="%s"/>' % BRASS)
    o.append('<text class="axis-label" x="344" y="22">12-24 午盘</text>')
    o.append('<line x1="452" y1="18" x2="482" y2="18" style="stroke:%s;stroke-width:2"/>' % INK2)
    o.append('<text class="axis-label" x="492" y="22">零位</text>')
    o.append('<line class="base-line" style="stroke:%s;stroke-width:1.5" x1="%g" y1="46" x2="%g" y2="356"/>' % (INK2, zx, zx))
    y = 96
    for name, a, b in rows:
        o.append('<text class="bar-name" x="186" y="%d" text-anchor="end">%s</text>' % (y + 5, name))
        o.append('<line class="stem" style="stroke:#7d847f;stroke-width:2" x1="%g" y1="%d" x2="%g" y2="%d"/>' % (X(a), y, X(b), y))
        o.append('<circle cx="%g" cy="%d" r="6" fill="%s"/>' % (X(a), y, INK))
        o.append('<circle cx="%g" cy="%d" r="8" fill="%s"/>' % (X(b), y, BRASS))
        o.append('<text class="axis-label" x="%g" y="%d" text-anchor="middle">%.2f%%</text>' % (X(a), y - 16, a))
        o.append('<text class="bar-label" style="paint-order:stroke;stroke:#eaedea;stroke-width:3px;stroke-linejoin:round" x="%g" y="%d" text-anchor="middle">%s%.2f%%</text>' % (X(b), y - 16, "+" if b > 0 else "", b))
        y += 80
    o.append('<line class="base-line" x1="%g" y1="376" x2="%g" y2="376"/>' % (x0, x1))
    for t in (-3.0, -2.0, -1.0, 0.0, 0.5):
        o.append('<line class="grid-line" x1="%g" y1="370" x2="%g" y2="382"/>' % (X(t), X(t)))
        o.append('<text class="axis-label" x="%g" y="398" text-anchor="middle">%s%%</text>' % (X(t), ("+" if t > 0 else "") + ("%g" % t)))
    o.append('</svg>')
    return "\n".join(o)


def fig3():
    """同族 CME 一月加息概率读数点图"""
    x0, x1 = 220.0, 800.0
    lo, hi = 82.0, 87.5

    def X(v):
        return x0 + (v - lo) / (hi - lo) * (x1 - x0)

    rows = [
        ("12-18 口径 · #557 已上展", 87.0, False),
        ("12-23 口径 · 本篇", 85.0, True),
        ("12-21 口径 · #558 已上展", 83.8, False),
    ]
    o = [svg_open(920, 300, "图三：CME 2027 年 1 月会议加息 25 个基点概率同族读数点图：12-18 口径 87%、12-23 口径 85%、12-21 口径 83.8%")]
    o.append('<rect x="%g" y="46" width="%g" height="184" fill="#efe4cc"/>' % (X(83.0), X(87.0) - X(83.0)))
    o.append('<text class="bar-label" x="%g" y="36" text-anchor="middle">83%% 至 87%% 定价带</text>' % X(85.0))
    ys = [96, 156, 216]
    for (name, v, mine), y in zip(rows, ys):
        o.append('<text class="bar-name" x="300" y="%d" text-anchor="end">%s</text>' % (y + 5, name))
        if mine:
            o.append('<circle cx="%g" cy="%d" r="9" fill="%s"/>' % (X(v), y, BRASS))
            o.append('<circle cx="%g" cy="%d" r="14" fill="none" stroke="%s" stroke-width="1"/>' % (X(v), y, BRASS))
        else:
            o.append('<circle cx="%g" cy="%d" r="6" fill="%s"/>' % (X(v), y, INK2))
        o.append('<text class="bar-label" x="%g" y="%d">%s%%</text>' % (X(v) + (22 if mine else 14), y + 5, ("%g" % v)))
    o.append('<line class="base-line" x1="%g" y1="250" x2="%g" y2="250"/>' % (x0, x1))
    for t in (82.0, 83.0, 84.0, 85.0, 86.0, 87.0):
        o.append('<line class="grid-line" x1="%g" y1="244" x2="%g" y2="256"/>' % (X(t), X(t)))
        o.append('<text class="axis-label" x="%g" y="272" text-anchor="middle">%d%%</text>' % (X(t), t))
    o.append('</svg>')
    return "\n".join(o)


def fig4():
    """12-24 商品端读数"""
    zero, scale = 626.15, 101.538
    rows = [
        ("COMEX 白银", "12-24 06:00 延时", 2.29, BRASS),
        ("伦敦银现", "12-24 06:00 延时", 1.24, BRASS),
        ("COMEX 黄金", "12-24 06:00 延时", 0.95, BRASS),
        ("伦敦金现", "12-24 06:00 延时", 0.74, BRASS),
        ("NYMEX WTI 原油", "报 81.26 美元 · 延时", -3.65, INK),
    ]
    o = [svg_open(920, 365, "图四：12-23 美东收盘商品读数条形图：COMEX 白银 +2.29%、伦敦银现 +1.24%、COMEX 黄金 +0.95%、伦敦金现 +0.74%、NYMEX WTI 原油 -3.65%")]
    o.append('<rect x="210" y="44" width="%g" height="264" fill="%s"/>' % (zero - 210, WASH))
    o.append('<rect x="210" y="14" width="13" height="13" fill="%s"/>' % BRASS)
    o.append('<text class="axis-label" x="231" y="25">上涨</text>')
    o.append('<rect x="300" y="14" width="13" height="13" fill="%s"/>' % INK)
    o.append('<text class="axis-label" x="321" y="25">下跌</text>')
    o.append('<line class="base-line" style="stroke:%s;stroke-width:1.5" x1="%g" y1="40" x2="%g" y2="308"/>' % (INK2, zero, zero))
    y = 62
    for i, (name, sub, v, col) in enumerate(rows):
        w = abs(v) * scale
        if v >= 0:
            o.append('<rect class="bar" style="--i:%d" x="%g" y="%d" width="%.1f" height="30" fill="%s"/>' % (i, zero, y, w, col))
            o.append('<text class="bar-label" x="%g" y="%d">+%.2f%%</text>' % (zero + w + 14, y + 20, v))
        else:
            o.append('<rect class="bar" style="--i:%d;transform-origin:right center" x="%g" y="%d" width="%.1f" height="30" fill="%s"/>' % (i, zero - w, y, w, col))
            o.append('<text class="bar-label" x="%g" y="%d" text-anchor="end">-3.65%%</text>' % (zero - w - 14, y + 20))
        o.append('<text class="bar-name" x="180" y="%d" text-anchor="end">%s</text>' % (y + 14, name))
        o.append('<text class="axis-label" x="180" y="%d" text-anchor="end">%s</text>' % (y + 31, sub))
        y += 54
    o.append('<line class="base-line" x1="210" y1="326" x2="860" y2="326"/>')
    for t in (-4.0, -3.0, -2.0, -1.0, 0.0, 1.0, 2.0):
        tx = zero + t * scale
        o.append('<line class="grid-line" x1="%g" y1="320" x2="%g" y2="332"/>' % (tx, tx))
        o.append('<text class="axis-label" x="%g" y="348" text-anchor="middle">%s%%</text>' % (tx, ("+" if t > 0 else "") + ("%g" % t)))
    o.append('</svg>')
    return "\n".join(o)


# ════════════════════════════════════════════════════════════
# 正文分节
# ════════════════════════════════════════════════════════════
SEC_VERDICT = r'''
<!-- 核心判断 -->
<section class="verdict-band">
  <div class="shell">
    <h2>核心判断</h2>
    <p class="verdict">PCE 同比 3.8% 高于预期 3.7% 的当天，CME 把 2027 年 1 月加息 25 个基点的概率定在 85%，美股却四线收高、半导体链涨幅最大；同一天的 A 股收盘普跌 0.68% 到 2.67%，到 12-24 午盘，跌幅全部收敛到 0.10% 到 0.21% 的窄带里。</p>
    <div class="verdict-note">
      <p>通胀读数的方向与股市方向相反，但这两件事在同一条时间轴上并不矛盾。CME 定价的对象是 2027 年 1 月会议的再一次 25 个基点；11 月 PCE 同比 3.8%、核心 PCE 3.4%（预期 3.7%）把这条路径又往前推了一格。同一天标普500 涨 0.82%、纳斯达克 涨 1.14%、道琼斯 涨 0.65%、费城半导体涨 1.75%，标普十一大板块全线上涨。把这条读数读成「风险事件要来了」，与这四根阳线对不上。</p>
      <p>更值得看的是涨幅的排序。12-23 美股内部是英伟达 +4.36% 高于费城半导体 +1.75% 高于纳斯达克 +1.14% 高于标普500 +0.82% 高于道琼斯 +0.65%，久期最长的资产涨得最多；同日 Anthropic 涨 10.92%、总市值突破 2 万亿美元，AI 热门股这条线走在最前面。</p>
      <p>A 股这一侧的方向恰好相反，并在一天之内反转。12-23 收盘沪指跌 0.68%、深证成指跌 1.73%、创业板指跌 2.52%、科创50 跌 2.67%，两市成交 1.31 万亿元、缩量 1230 亿元；12-24 午盘同一组指数变成 -0.10%、+0.21%、+0.10%、+0.11%，半日成交 7807 亿元、放量约 425 亿元。人形机器人概念领涨、30 余只成分股涨停，是这条反转的板块注脚。</p>
    </div>
  </div>
</section>
'''

SEC_METRICS = r'''
<!-- 关键数据 -->
<section>
  <div class="shell">
    <h2>关键数据</h2>
    <p class="lede">十三个读数分三组排列，全部取自已落盘的两份本地简报，逐条标注口径与出处。指标标签沿用展厅既有族的原文写法，本篇新增的两条 PCE 标签一次性定名，后续作品原样复用。</p>

    <div class="cluster">
      <h3>利率与通胀</h3>
      <div class="metrics">
        <div class="metric">
          <div class="metric-value">85%</div>
          <div class="metric-label">CME 2027 年 1 月会议加息25个基点概率（12-23 口径）</div>
          <div class="metric-source">每日经济新闻／东方财富 引 CME 美联储观察 · 2026-12-23 · 同口径维持利率不变概率 15%</div>
        </div>
        <div class="metric">
          <div class="metric-value">3.8%</div>
          <div class="metric-label">美国11月PCE同比（12-23 公布口径）</div>
          <div class="metric-source">美国商务部 · 2026-12-23 美股盘前公布 · 预期 3.7%</div>
        </div>
        <div class="metric">
          <div class="metric-value">3.4%</div>
          <div class="metric-label">美国11月核心PCE同比（12-23 公布口径）</div>
          <div class="metric-source">美国商务部 · 2026-12-23 美股盘前公布 · 预期值未记录</div>
        </div>
      </div>
    </div>

    <div class="cluster">
      <h3>12-23 美股收盘</h3>
      <div class="metrics">
        <div class="metric">
          <div class="metric-value">7378.44</div>
          <div class="metric-label">标普500指数收盘点位（12-23）</div>
          <div class="metric-source">新华社／财联社 · 美东 2026-12-23 收盘 · 当日 +0.82%</div>
        </div>
        <div class="metric">
          <div class="metric-value">25028.96</div>
          <div class="metric-label">纳斯达克综合指数收盘点位（12-23）</div>
          <div class="metric-source">新华社／财联社 · 美东 2026-12-23 收盘 · 当日 +1.14%</div>
        </div>
        <div class="metric">
          <div class="metric-value">50106.46</div>
          <div class="metric-label">道琼斯工业平均指数收盘点位（12-23）</div>
          <div class="metric-source">新华社／财联社 · 美东 2026-12-23 收盘 · 当日 +0.65%</div>
        </div>
        <div class="metric">
          <div class="metric-value">+1.75%</div>
          <div class="metric-label">费城半导体指数 · 12/23 单日涨幅</div>
          <div class="metric-source">东方财富·中国证券报 · 2026-12-23 收盘 · 报 9831.26 点</div>
        </div>
        <div class="metric">
          <div class="metric-value">+4.36%</div>
          <div class="metric-label">英伟达 12-23 单日涨幅（收盘口径）</div>
          <div class="metric-source">东方财富·中国证券报 · 2026-12-23 收盘</div>
        </div>
      </div>
    </div>

    <div class="cluster">
      <h3>12-24 A／H 午盘</h3>
      <div class="metrics">
        <div class="metric">
          <div class="metric-value">3574.93</div>
          <div class="metric-label">上证指数午盘点位（12-24）</div>
          <div class="metric-source">新华财经／财联社 · 2026-12-24 11:30 午间收盘 · 当日 -0.10%</div>
        </div>
        <div class="metric">
          <div class="metric-value">22674.88</div>
          <div class="metric-label">恒生指数午盘点位（12-24）</div>
          <div class="metric-source">财联社／每日经济新闻／人民财讯 · 2026-12-24 12:00 午盘 · 当日 +0.36%</div>
        </div>
        <div class="metric">
          <div class="metric-value">3618.08</div>
          <div class="metric-label">恒生科技指数午盘点位（12-24）</div>
          <div class="metric-source">财联社／每日经济新闻／人民财讯 · 2026-12-24 12:00 午盘 · 当日 +0.71%</div>
        </div>
        <div class="metric">
          <div class="metric-value">7807 亿元</div>
          <div class="metric-label">沪深两市半日成交额（12-24）</div>
          <div class="metric-source">财联社／格隆汇 · 2026-12-24 午盘 · 较上一交易日同期放量约 425 亿元</div>
        </div>
        <div class="metric">
          <div class="metric-value">+0.11%</div>
          <div class="metric-label">科创50午盘涨跌幅（12-24）</div>
          <div class="metric-source">新华财经／21财经 · 2026-12-24 11:30 · 对应点位 1247.58</div>
        </div>
      </div>
    </div>
  </div>
</section>
'''

SEC_FIG1 = r'''
<!-- 图一 -->
<section>
  <div class="shell">
    <h2>12-23 美股四线收高，涨幅从道指排到英伟达</h2>
    <p class="lede">把 12-23 美东收盘的四个指数与半导体链代表个股放进同一把标尺，按单日涨幅从高到低排。标普十一大板块全线上涨，科技板块涨 1.35%、工业板块涨 1.31% 领涨，通信服务涨 0.11% 涨幅最小。</p>

    <figure>
      <div class="chart-scroll" role="region" tabindex="0" aria-label="图一：12-23 美股收盘单日涨幅降序阶梯条形图，可横向滚动">
      FIG1
      </div>
      <figcaption><b>读法：</b>横轴是美东 12-23 当日单日涨幅，四个指数线全部收高，最小的一根是道琼斯 +0.65%，最大的一根是英伟达 +4.36%，费城半导体收在 9831.26 点。同一交易日 Anthropic 涨 10.92%、总市值突破 2 万亿美元，超出本图标尺未列入。来源：每日热点新闻简报 2026-12-24 金融动态 1／2／8，每日股市简报 2026-12-24 美股段。</figcaption>
    </figure>

    <table>
      <caption>表一 · 12-23 美股收盘（美东口径，点位单位为点）</caption>
      <thead>
        <tr><th scope="col">指数</th><th scope="col">收盘点位</th><th scope="col">单日涨跌幅</th><th scope="col">涨跌点数</th><th scope="col">来源</th></tr>
      </thead>
      <tbody>
        <tr><th scope="row">道琼斯工业平均指数</th><td class="num">50106.46</td><td class="num">+0.65%</td><td class="num">+325.23</td><td>澎湃新闻／财联社／中新经纬</td></tr>
        <tr><th scope="row">标普500指数</th><td class="num">7378.44</td><td class="num">+0.82%</td><td class="num">+60.37</td><td>同上</td></tr>
        <tr><th scope="row">纳斯达克综合指数</th><td class="num">25028.96</td><td class="num">+1.14%</td><td class="num">+282.98</td><td>同上</td></tr>
        <tr><th scope="row">费城半导体指数</th><td class="num">9831.26</td><td class="num">+1.75%</td><td class="num">未记录</td><td>东方财富·中国证券报</td></tr>
        <tr><th scope="row">纳斯达克中国金龙指数</th><td class="num">未记录</td><td class="num">-0.02%</td><td class="num">未记录</td><td>澎湃新闻／财联社／同花顺</td></tr>
      </tbody>
    </table>
    <p class="tbl-note">个股层面，12-23 收盘英伟达 +4.36%、高意 +5.27%、博通 +2.75%、超威半导体 +2.52%、英特尔 +1.99%，仅美光科技跌 0.37%。同一天 AI 热门股 Anthropic 涨 10.92%、总市值突破 2 万亿美元，SpaceX 涨 3.03% 成为英伟达最大客户，谷歌-A 跌 0.17%、微软涨 0.28%、苹果涨 0.26%。纳斯达克中国金龙指数当日跌 0.02%，是表内唯一收跌的读数。</p>
  </div>
</section>
'''


SEC_FIG2 = r'''
<!-- 图二 -->
<section>
  <div class="shell">
    <h2>12-23 收盘普跌，到 12-24 午盘收敛到零附近</h2>
    <p class="lede">同一组 A 股指数，两个时点，两组读数。黑点是 12-23 收盘，铜点是 12-24 午盘，竖线是零位。四条连线全部向右收敛，沪指仍在零线下 0.10%，深证成指、创业板指与科创50 已翻到零线上方。</p>

    <figure>
      <div class="chart-scroll" role="region" tabindex="0" aria-label="图二：A 股指数 12-23 收盘与 12-24 午盘涨跌幅哑铃图，可横向滚动">
      FIG2
      </div>
      <figcaption><b>读法：</b>横轴是单日涨跌幅，黑色圆点是 12-23 收盘读数，铜色圆点是 12-24 午盘读数，竖直细线是零位，浅灰底区是负值区间。四个指数的 12-23 收盘跌幅分布在 0.68% 到 2.67%，12-24 午盘全部落在 -0.10% 到 +0.21% 的窄带里。三条连线穿过零位，说明翻红来自相对 12-23 收盘的点位差，不是同一条涨幅的延续。来源：每日热点新闻简报 2026-12-24 金融动态 4，每日股市简报 2026-12-24 A 股段。</figcaption>
    </figure>

    <table>
      <caption>表二 · A 股两个时点对照（12-23 收盘与 12-24 午盘，点位单位为点）</caption>
      <thead>
        <tr><th scope="col">指数</th><th scope="col">12-23 收盘点位</th><th scope="col">12-23 涨跌幅</th><th scope="col">12-24 午盘点位</th><th scope="col">12-24 午盘涨跌幅</th></tr>
      </thead>
      <tbody>
        <tr><th scope="row">上证指数</th><td class="num">3578.63</td><td class="num">-0.68%</td><td class="num">3574.93</td><td class="num">-0.10%</td></tr>
        <tr><th scope="row">深证成指</th><td class="num">10437.29</td><td class="num">-1.73%</td><td class="num">10458.79</td><td class="num">+0.21%</td></tr>
        <tr><th scope="row">创业板指</th><td class="num">2227.33</td><td class="num">-2.52%</td><td class="num">2229.49</td><td class="num">+0.10%</td></tr>
        <tr><th scope="row">科创50</th><td class="num">1246.21</td><td class="num">-2.67%</td><td class="num">1247.58</td><td class="num">+0.11%</td></tr>
        <tr><th scope="row">北证50</th><td class="num">未记录</td><td class="num">未记录</td><td class="num">792.46</td><td class="num">+1.36%</td></tr>
      </tbody>
    </table>
    <p class="tbl-note">12-23 全天两市成交 1.31 万亿元，缩量 1230 亿元；12-24 半日成交 7807 亿元，较上一交易日同期放量约 425 亿元，两者是全天与半日两个口径，不可直接相减。12-24 午盘上涨 2634 家、下跌 2732 家，涨停 55 只、跌停 18 只。板块上，人形机器人概念领涨、30 余只成分股涨停，斯菱智驱 20CM 涨停、铁流股份 8 天 4 板；申万一级汽车 +2.17%、机械设备 +1.70%、计算机 +1.56% 领涨，煤炭 -1.55%、综合 -1.52%、石油石化 -1.24% 领跌。</p>

    <table>
      <caption>表三 · 12-24 午盘的其他读数与未确认项</caption>
      <thead>
        <tr><th scope="col">项目</th><th scope="col">读数</th><th scope="col">口径与出处</th></tr>
      </thead>
      <tbody>
        <tr><th scope="row">沪深两市半日成交额</th><td class="num">7807 亿元</td><td>12-24 午盘，较上一交易日同期放量约 425 亿元（财联社／格隆汇）</td></tr>
        <tr><th scope="row">三市口径半日成交额</th><td class="num">7857 亿元</td><td>12-24 午盘，较上日放量 429 亿元（财联社／格隆汇）</td></tr>
        <tr><th scope="row">上涨／下跌家数</th><td class="num">2634 家／2732 家</td><td>12-24 午盘（东方财富午盘播报）</td></tr>
        <tr><th scope="row">涨停／跌停</th><td class="num">55 只／18 只</td><td>12-24 午盘（东方财富午盘播报）</td></tr>
        <tr><th scope="row">沪深两市融资余额</th><td class="num">21780.45 亿元</td><td>截至 12-23 收盘，较前一交易日减少 88.12 亿元（新华财经）</td></tr>
        <tr><th scope="row">北向资金</th><td class="num">未确认</td><td>未确认：缺 12-24 北向成交额与净流入。最新可得为 12-23 收盘北向成交额 1487 亿元，其中沪股通 729 亿元、深股通 758 亿元，占当日两市成交额 5.7%</td></tr>
        <tr><th scope="row">南向资金</th><td class="num">未确认</td><td>12-24 当日净额未公布，当日下午因假期休市；最新可得为 12-23 收盘南向资金净卖出约 19.23 亿港元，其中沪港股通净流出约 26.61 亿港元、深港股通净流入约 7.38 亿港元</td></tr>
      </tbody>
    </table>
    <p class="tbl-note">北向资金一项按纪律写未确认，不以 12-23 的数值代替 12-24；南向资金同理。两融读数口径到 12-23 收盘，不是 12-24。</p>
  </div>
</section>
'''

SEC_FIG3 = r'''
<!-- 图三 -->
<section>
  <div class="shell">
    <h2>85% 在同族读数里的位置，与 3 月路径的两个快照</h2>
    <p class="lede">左图是本族「2027 年 1 月会议加息 25 个基点概率」的三次读数，本篇的 12-23 口径 85% 落在 83% 到 87% 的定价带中间。右表是同一份 CME 观察在两个不同时点对 2027 年 3 月的累计路径读数，两个快照并列，各自带出处。</p>

    <figure>
      <div class="chart-scroll" role="region" tabindex="0" aria-label="图三：CME 2027 年 1 月会议加息 25 个基点概率同族读数点图，可横向滚动">
      FIG3
      </div>
      <figcaption><b>读法：</b>每个点是一个独立来源在各自日期读到的读数，铜色大点是本篇的 12-23 口径 85%。12-18 口径 87% 与 12-21 口径 83.8% 来自已上展作品 #557 与 #558，本篇只作同族时间线锚点引用，不复述该两件作品的其他读数。点图不用面积编码，横轴从 82% 起步不会夸大差异。12-23 口径同时读到维持利率不变概率 15%，与 85% 相加为 100%，说明这一天市场对 1 月这一步的方向是二值的。来源：每日热点新闻简报 2026-12-24 利率预期段，每日股市简报 2026-12-24 利率预期段。</figcaption>
    </figure>

    <table>
      <caption>表四 · 2027 年 3 月累计路径的两个快照</caption>
      <thead>
        <tr><th scope="col">快照</th><th scope="col">时点</th><th scope="col">累计加息 50 个基点</th><th scope="col">累计加息 25 个基点</th><th scope="col">维持利率不变</th><th scope="col">来源</th></tr>
      </thead>
      <tbody>
        <tr><th scope="row">热点新闻简报快照</th><td>2026-12-23</td><td class="num">60.8%</td><td class="num">34.9%</td><td class="num">4.3%</td><td>财联社 12-23，引 CME 美联储观察</td></tr>
        <tr><th scope="row">股市简报快照</th><td>2026-12-24 07:03</td><td class="num">64.3%</td><td class="num">32%</td><td class="num">3.7%</td><td>财联社 12-24 07:03，引 CME 美联储观察</td></tr>
      </tbody>
    </table>
    <p class="tbl-note">两组读数各自合计为 100%，是同一份 CME 观察的两个时点快照，不是两个来源的冲突。两次快照相隔约 7 小时，累计加息 50 个基点的概率抬升 3.5 个百分点，累计加息 25 个基点的概率回落 2.9 个百分点，维持利率不变的概率回落 0.6 个百分点。Polymarket 当日期权隐含概率读数未取到，本篇利率预期统一采用 CME 口径。</p>
  </div>
</section>
'''

SEC_FIG4 = r'''
<!-- 图四 -->
<section>
  <div class="shell">
    <h2>商品端贵金属涨、原油跌，港股午盘涨的是 AI 与硬件链</h2>
    <p class="lede">12-23 美东收盘的五个商品读数放在一张零位图上，四个贵金属读数在右侧，WTI 原油在左侧。表格下方是 12-24 午盘港股个股与 A 股板块的方向名单。</p>

    <figure>
      <div class="chart-scroll" role="region" tabindex="0" aria-label="图四：12-23 美东收盘商品读数条形图，可横向滚动">
      FIG4
      </div>
      <figcaption><b>读法：</b>横轴是单日涨跌幅，铜色为上涨，黑色为下跌，竖线是零位。COMEX 白银 +2.29% 涨幅最大，COMEX 黄金 +0.95%、伦敦金现 +0.74%、伦敦银现 +1.24%；NYMEX WTI 原油报 81.26 美元、跌 3.65%，是五个读数里唯一的负值。四条贵金属读数与 WTI 均为北京时间 12 月 24 日 6 时左右的延时行情，不是结算价。来源：每日热点新闻简报 2026-12-24 金融动态 7。</figcaption>
    </figure>

    <figure>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:34px;margin-top:8px">
        <div>
          <p class="tag">港股 12-24 午盘个股方向</p>
          <ul class="list notes">
            <li>MINIMAX-W +7.47%</li>
            <li>优必选 +6.68%</li>
            <li>禾赛-W +5.01%</li>
            <li>立讯精密 +4.90%</li>
            <li>瑞声科技 +4.33%</li>
            <li>联想集团 +4.19%</li>
            <li>万科企业 跌超 1%</li>
            <li>哔哩哔哩 跌超 1%</li>
            <li>百度集团、中芯国际 微跌</li>
          </ul>
        </div>
        <div>
          <p class="tag">A 股 12-24 午盘板块方向</p>
          <ul class="list notes">
            <li>申万一级汽车 +2.17%</li>
            <li>申万一级机械设备 +1.70%</li>
            <li>申万一级计算机 +1.56%</li>
            <li>数据安全、3D打印、消费电子 上涨</li>
            <li>申万一级煤炭 -1.55%</li>
            <li>申万一级综合 -1.52%</li>
            <li>申万一级石油石化 -1.24%</li>
            <li>大消费、海南自贸区、油气开采、乳业、旅游酒店、白酒 下跌</li>
          </ul>
        </div>
      </div>
      <figcaption><b>读法：</b>港股午盘领涨的六只个股集中在 AI 模型、机器人和硬件链，A股午盘领涨的三个申万一级行业同样指向汽车与设备制造。简报未给每个板块或个股的完整涨跌幅分布，因此这里只列读数，不据此计算比值。来源：每日股市简报 2026-12-24 港股段与 A 股段。</figcaption>
    </figure>
  </div>
</section>
'''


SEC_TIMELINE = r'''
<!-- 进程 -->
<section>
  <div class="shell">
    <h2>进程</h2>
    <p class="lede">从 12-22 的美股收跌，到 12-24 午盘的 A/H 分化，这条线索是怎么走过来的。</p>
    <ol class="timeline">
      <li class="timeline-item">
        <span class="timeline-date">12-22 收盘</span>
        <div>
          <div class="timeline-title">美股三大指数同步收跌</div>
          <div class="timeline-detail">纳斯达克跌 1.08% 报 24745.98 点，标普500 跌 0.42% 报 7318.07 点，道琼斯跌 0.04% 报 49781.23 点；费城半导体跌 4.57%，Coherent 跌 12.67%、Tower半导体跌 8.57%。这是本篇 12-23 四线收高之前的背景读数。来源：每日热点新闻简报 2026-12-24 金融动态 3。</div>
        </div>
      </li>
      <li class="timeline-item">
        <span class="timeline-date">12-23 美股盘前</span>
        <div>
          <div class="timeline-title">美国商务部公布 11 月 PCE</div>
          <div class="timeline-detail">11 月 PCE 价格指数同比上涨 3.8%，核心 PCE 价格指数同比上涨 3.4%。简报把这条数据的直接后果写成「通胀数据强化美联储加息预期」。同日股市简报另记预期值为 3.7%，三季度 GDP 年化增长 4.3%。</div>
        </div>
      </li>
      <li class="timeline-item">
        <span class="timeline-date">12-23 收盘</span>
        <div>
          <div class="timeline-title">美股四线收高，半导体链领涨</div>
          <div class="timeline-detail">标普500 涨 0.82% 报 7378.44 点，纳斯达克 涨 1.14% 报 25028.96 点，道琼斯 涨 0.65% 报 50106.46 点，标普十一大板块全线上涨；费城半导体涨 1.75% 报 9831.26 点，英伟达 涨 4.36%，Anthropic 涨 10.92%、总市值突破 2 万亿美元。同日 CME 美联储观察记 2027 年 1 月加息 25 个基点概率 85%、维持利率不变概率 15%。</div>
        </div>
      </li>
      <li class="timeline-item">
        <span class="timeline-date">12-23 A 股收盘</span>
        <div>
          <div class="timeline-title">A 股四大指数普跌</div>
          <div class="timeline-detail">沪指跌 0.68% 收报 3578.63 点，深证成指跌 1.73% 收报 10437.29 点，创业板指跌 2.52% 收报 2227.33 点，科创50 跌 2.67% 报 1246.21 点；沪深两市成交 1.31 万亿元，缩量 1230 亿元。</div>
        </div>
      </li>
      <li class="timeline-item">
        <span class="timeline-date">12-23 港股收盘</span>
        <div>
          <div class="timeline-title">港股收涨，恒生科技领涨</div>
          <div class="timeline-detail">恒生指数涨 362.81 点收报 22593.49 点，恒生科技指数涨 1.32% 报 3592.58 点，恒生国企指数涨 1.65% 报 7706.27 点。同一天港股公告因假期 12-24 下午休市，12-25 休市一天。</div>
        </div>
      </li>
      <li class="timeline-item">
        <span class="timeline-date">12-24 07:03</span>
        <div>
          <div class="timeline-title">CME 快照：一月 85%，三月 50bp 档 64.3%</div>
          <div class="timeline-detail">2027 年 1 月维持利率不变概率 15%、加息 25 个基点概率 85%；2027 年 3 月累计加息 50 个基点概率 64.3%、累计加息 25 个基点概率 32%、维持利率不变概率 3.7%。与前一日 12-23 快照相比，三月 50 个基点档抬升 3.5 个百分点。</div>
        </div>
      </li>
      <li class="timeline-item">
        <span class="timeline-date">12-24 午盘</span>
        <div>
          <div class="timeline-title">A 股分化翻红，港股涨幅收窄</div>
          <div class="timeline-detail">A 股午盘沪指 3574.93 点跌 0.10%，深证成指 10458.79 点涨 0.21%，创业板指 2229.49 点涨 0.10%，科创50 1247.58 点涨 0.11%，北证50 涨 1.36%，半日成交 7807 亿元放量约 425 亿元，人形机器人概念领涨。港股午盘恒指 22674.88 点涨 0.36%、恒生科技 3618.08 点涨 0.71%，涨幅较 12-23 收盘的 1.32% 收窄。</div>
        </div>
      </li>
      <li class="timeline-item">
        <span class="timeline-date">12-24 下午起</span>
        <div>
          <div class="timeline-title">假期休市安排</div>
          <div class="timeline-detail">因圣诞节假期，美股 12-24 提前至北京时间 12-25 凌晨 2 时收盘，12-25 休市；港股 12-24 下午休市。因此本篇的 12-24 A／H 读数只到午盘，不存在 12-24 全天收盘口径。</div>
        </div>
      </li>
    </ol>
  </div>
</section>
'''

SEC_MECH = r'''
<!-- 机制 -->
<section>
  <div class="shell">
    <h2>三条线怎么拧在一起</h2>
    <p class="lede">利率端、通胀端、股市端各给出一条独立证据。下面把三条线放在同一页上核对，其中因果方向属于团队判断。</p>

    <div class="mech">
      <h3>利率端：85% 是「再一次加息 25 个基点」的概率，不是「要不要开始加息」</h3>
      <p>12-23 的 CME 美联储观察读数是明年 1 月维持利率不变 15%、加息 25 个基点 85%。两者相加正好 100%，说明这一天的市场对 1 月这一步没有中间档位，方向是二值的。同一份观察对 2027 年 3 月给出的却是一串加息：12-23 快照累计加息 50 个基点 60.8%、累计加息 25 个基点 34.9%、维持不变 4.3%；12-24 07:03 快照读 64.3%、32%、3.7%。</p>
      <p>这两个快照之间相隔约 7 小时，是本篇能看到的唯一一次利率定价的方向性移动：三月 50 个基点档抬升 3.5 个百分点。它们是同一口径的两个时点，不是两个来源的冲突，所以表四把两行并列写出、各自带出处，而不是挑一个当结论。</p>
    </div>

    <div class="mech">
      <h3>通胀端：3.8% 高于预期 0.1 个百分点</h3>
      <p>11 月 PCE 价格指数同比 3.8%，核心 PCE 价格指数同比 3.4%。股市简报记 11 月 PCE 的预期值是 3.7%，实际读数高出 0.1 个百分点；核心 PCE 的预期值两份简报均未记录，因此本篇不补。同日还公布了三季度 GDP 年化增长 4.3%。</p>
      <p>通胀读数本身不含方向判断，把「通胀数据强化美联储加息预期」这句归给简报原文，本篇不把它升级成自己的因果结论。能确认的只是：读数高于预期，CME 同日给出的 1 月加息概率仍是 85%，没有跳档。</p>
    </div>

    <div class="mech">
      <h3>股市端：同一天三个市场给了三种答案</h3>
      <p>美股是四线收高，且久期最长的半导体链涨幅最大：英伟达 +4.36% 高于费城半导体 +1.75% 高于纳斯达克 +1.14% 高于标普500 +0.82% 高于道琼斯 +0.65%，Anthropic 涨 10.92%。A 股是 12-23 四大指数普跌、12-24 午盘收敛翻红，涨的是人形机器人这类主题，不是权重。港股的涨幅在一天之内收窄：12-23 收盘恒生科技涨 1.32%，12-24 午盘只涨 0.71%。</p>
      <p>三个市场的排序并不一致，这比任何一个单日涨幅更值得看。例外也要写出来：纳斯达克中国金龙指数 12-23 跌 0.02%，是表一里唯一收跌的读数；商品端五个读数里只有 WTI 原油为负。上涨与下跌在同一天同时出现，本身就说明「四线收高」是市场内部的排序，不是全市场的方向。</p>
    </div>

    <p class="flag"><b>团队判断：</b>把三条线合起来读，一个能同时容纳「85% 的加息概率」「美股四线收高」「A 股次日翻红」的框架是：通胀读数强化的是一次已被充分预期的加息节奏，市场把边际定价权交给了 AI 产业链与主题叙事，而不是利率本身。这段因果解释没有独立数据可以证实，仅为团队判断，不是已验证事实。</p>
  </div>
</section>
'''

SEC_EVIDENCE = r'''
<!-- 证据 -->
<section>
  <div class="shell">
    <h2>证据</h2>
    <p class="lede">判断所依据的原文，逐字引用。所有引文来自两份本地简报。</p>
    <div class="evidence">
      <div class="evidence-item">
        <p class="evidence-quote">美联储明年1月维持利率不变概率15%、加息25个基点概率85%，市场押注明年1月继续加息</p>
        <cite class="evidence-source">每日热点新闻简报 2026-12-24 · 利率预期 1 · 每日经济新闻，12-23</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">11月PCE价格指数同比上涨3.8%，核心PCE价格指数同比上涨3.4%，通胀数据强化美联储加息预期</p>
        <cite class="evidence-source">每日热点新闻简报 2026-12-24 · 金融动态 6 · 东方财富，12-24</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">美国11月PCE同比3.8%（预期3.7%）、核心PCE同比3.4%，三季度GDP年化增长4.3%</p>
        <cite class="evidence-source">每日股市简报 2026-12-24 · 美股段数据面 · 财联社／同花顺，12-24</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">标普500指数涨0.82%报7378.44点，纳斯达克指数涨1.14%报25028.96点，道琼斯指数涨0.65%报50106.46点</p>
        <cite class="evidence-source">每日热点新闻简报 2026-12-24 · 金融动态 1 · 新华社，12-24</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">费城半导体指数涨1.75%报9831.26点；英伟达涨4.36%</p>
        <cite class="evidence-source">每日热点新闻简报 2026-12-24 · 金融动态 2 · 东方财富·中国证券报，12-24</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">AI热门股Anthropic涨10.92%，总市值突破2万亿美元</p>
        <cite class="evidence-source">每日热点新闻简报 2026-12-24 · 金融动态 8 · 央广财经早报，12-24</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">12月23日A股收盘，沪指跌0.68%收报3578.63点，深证成指跌1.73%收报10437.29点，创业板指跌2.52%收报2227.33点，科创50跌2.67%报1246.21点</p>
        <cite class="evidence-source">每日热点新闻简报 2026-12-24 · 金融动态 4 · 天山网·东方财富，12-23</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">沪深两市成交1.31万亿元，缩量1230亿元</p>
        <cite class="evidence-source">每日热点新闻简报 2026-12-24 · 金融动态 4 · 天山网·东方财富，12-23</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">上证指数午盘跌0.10%，报3574.93点；深证成指午盘涨0.21%，报10458.79点；创业板指午盘涨0.10%，报2229.49点；科创50午盘涨0.11%，报1247.58点；北证50午盘涨1.36%，报792.46点</p>
        <cite class="evidence-source">每日股市简报 2026-12-24 · A 股段 · 新华财经／财联社／21财经，12-24</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">半日成交额：沪深两市7807亿元，较上一交易日同期放量约425亿元</p>
        <cite class="evidence-source">每日股市简报 2026-12-24 · A 股段 · 财联社／格隆汇，12-24</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">截至12月23日收盘，沪深两市融资余额21780.45亿元，较前一交易日减少88.12亿元</p>
        <cite class="evidence-source">每日股市简报 2026-12-24 · A 股段两融 · 新华财经，12-24</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">恒生指数午盘涨0.36%，报22674.88点；恒生科技指数午盘涨0.71%，报3618.08点</p>
        <cite class="evidence-source">每日股市简报 2026-12-24 · 港股段 · 财联社／每日经济新闻／人民财讯，12-24</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">MINIMAX-W午盘涨7.47%、优必选+6.68%、禾赛-W+5.01%</p>
        <cite class="evidence-source">每日股市简报 2026-12-24 · 港股段 · 港股午评／第一财经，12-24</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">到明年3月维持利率不变概率4.3%，累计加息25个基点概率34.9%、累计加息50个基点概率60.8%</p>
        <cite class="evidence-source">每日热点新闻简报 2026-12-24 · 利率预期 2 · 财联社，12-23</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">2027年3月累计加息50个基点概率64.3%，累计加息25个基点概率32%，维持利率不变概率3.7%</p>
        <cite class="evidence-source">每日股市简报 2026-12-24 · 利率预期段 · CME 美联储观察，财联社 12-24 07:03 快照</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">COMEX黄金涨0.95%，伦敦金现涨0.74%，COMEX白银涨2.29%，伦敦银现涨1.24%；北京时间12月24日6时左右延时行情，NYMEX WTI原油报81.26美元、跌幅3.65%</p>
        <cite class="evidence-source">每日热点新闻简报 2026-12-24 · 金融动态 7 · 东方财富，12-24</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">因圣诞节假期，美股12-24提前至北京时间12-25凌晨2时收盘，12-25休市；港股12-24下午休市</p>
        <cite class="evidence-source">每日股市简报 2026-12-24 · 美股段交易日历 · 财联社／中国基金报，12-24</cite>
      </div>
    </div>
  </div>
</section>
'''

SEC_SCOPE = r'''
<!-- 口径 -->
<section>
  <div class="shell">
    <h2>口径、冲突与未确认</h2>
    <p class="lede">每一条读数能说什么、不能说什么，逐项写清。</p>
    <table>
      <caption>表五 · 口径清单</caption>
      <thead>
        <tr><th scope="col">项目</th><th scope="col">本篇采用</th><th scope="col">状态与来源差异</th></tr>
      </thead>
      <tbody>
        <tr>
          <th scope="row">CME 一月加息概率</th>
          <td>12-23 口径 85%，同口径维持利率不变 15%</td>
          <td>每日经济新闻（12-23）与东方财富（12-24）同引 CME 美联储观察的 12-23 数据，读数一致，不构成冲突。同族另有 12-18 口径 87%（#557 已上展）与 12-21 口径 83.8%（#558 已上展），本篇仅作时间线锚点引用。</td>
        </tr>
        <tr>
          <th scope="row">2027 年 3 月路径</th>
          <td>两个快照并列：12-23 读 60.8%、12-24 07:03 读 64.3%</td>
          <td>同一份 CME 观察的两个时点快照，合计均为 100%，不是同源冲突。表四并列写出，各带出处。</td>
        </tr>
        <tr>
          <th scope="row">PCE 口径</th>
          <td>11 月同比 3.8%、核心 3.4%</td>
          <td>2026-12-23 美股盘前由美国商务部公布。预期值 3.7% 只见于股市简报数据面，核心 PCE 的预期值两份简报均未记录，本篇不补。</td>
        </tr>
        <tr>
          <th scope="row">A 股 12-24 读数</th>
          <td>11:30 午间收盘</td>
          <td>午盘口径，不是全天收盘。北证50 只有 12-24 午盘读数，12-23 收盘读数缺，写未记录。</td>
        </tr>
        <tr>
          <th scope="row">港股 12-24 读数</th>
          <td>12:00 午盘</td>
          <td>当日下午因平安夜与圣诞节假期休市，不存在 12-24 全天收盘读数。12-23 收盘恒指 22593.49 点、恒生科技 3592.58 点属 12-23 口径，只出现在进程段。</td>
        </tr>
        <tr>
          <th scope="row">成交额</th>
          <td>12-24 半日 7807 亿元</td>
          <td>午盘口径。三市口径 7857 亿元已并列标注。12-23 的 1.31 万亿元是全天口径，两者不可直接相减。</td>
        </tr>
        <tr>
          <th scope="row">两融</th>
          <td>融资余额 21780.45 亿元，减少 88.12 亿元</td>
          <td>口径到 12-23 收盘，不是 12-24。</td>
        </tr>
        <tr>
          <th scope="row">北向资金</th>
          <td>无</td>
          <td>未确认：缺 12-24 北向成交额与净流入。未用 12-23 的 1487 亿元成交额代替。</td>
        </tr>
        <tr>
          <th scope="row">南向资金</th>
          <td>无</td>
          <td>未确认：12-24 当日净额未公布，当日下午休市。未用 12-23 的净卖出约 19.23 亿港元代替。</td>
        </tr>
        <tr>
          <th scope="row">商品</th>
          <td>12-24 06:00 左右延时行情</td>
          <td>延时行情，不是结算价。WTI 81.26 美元与涨跌 3.65% 同为该时点读数。</td>
        </tr>
        <tr>
          <th scope="row">时段</th>
          <td>12-23 美股为美东全天收盘；12-24 A 股 11:30、港股 12:00 为北京时间午盘</td>
          <td>两者不是同一时段的读数，横向比较只说明涨幅幅度，不构成跨市场归因。</td>
        </tr>
        <tr>
          <th scope="row">因果表述</th>
          <td>只作团队判断</td>
          <td>正文里所有「因为所以」式解释都已标注为团队判断，未写入断言层。</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>
'''


import json

CLAIMS = [
    {"value": "85%", "label": "CME 2027 年 1 月会议加息25个基点概率（12-23 口径）",
     "quote": "85% CME 2027 年 1 月会议加息25个基点概率（12-23 口径）"},
    {"value": "3.8%", "label": "美国11月PCE同比（12-23 公布口径）",
     "quote": "3.8% 美国11月PCE同比（12-23 公布口径）"},
    {"value": "3.4%", "label": "美国11月核心PCE同比（12-23 公布口径）",
     "quote": "3.4% 美国11月核心PCE同比（12-23 公布口径）"},
    {"value": "7378.44", "label": "标普500指数收盘点位（12-23）",
     "quote": "7378.44 标普500指数收盘点位（12-23）"},
    {"value": "25028.96", "label": "纳斯达克综合指数收盘点位（12-23）",
     "quote": "25028.96 纳斯达克综合指数收盘点位（12-23）"},
    {"value": "50106.46", "label": "道琼斯工业平均指数收盘点位（12-23）",
     "quote": "50106.46 道琼斯工业平均指数收盘点位（12-23）"},
    {"value": "3574.93", "label": "上证指数午盘点位（12-24）",
     "quote": "3574.93 上证指数午盘点位（12-24）"},
    {"value": "22674.88", "label": "恒生指数午盘点位（12-24）",
     "quote": "22674.88 恒生指数午盘点位（12-24）"},
]

SECTIONS = [
    SEC_VERDICT,
    SEC_METRICS,
    SEC_FIG1.replace('FIG1', fig1()),
    SEC_FIG2.replace('FIG2', fig2()),
    SEC_FIG3.replace('FIG3', fig3()),
    SEC_FIG4.replace('FIG4', fig4()),
    SEC_TIMELINE,
    SEC_MECH,
    SEC_EVIDENCE,
    SEC_SCOPE,
]


def save(parts):
    body = SKELETON.replace('<!--SECTIONS-->', '\n'.join(parts))
    claims = json.dumps(CLAIMS, ensure_ascii=False, indent=2)
    marker = 'id="claims">\n[]\n</script>'
    assert marker in body, 'claims marker missing'
    body = body.replace(marker, 'id="claims">\n' + claims + '\n</script>')
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(body)
    print('wrote %7d bytes  sections=%d' % (len(body.encode('utf-8')), len(parts)))


def build():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    os.makedirs(NOTES, exist_ok=True)
    save([])
    for i in range(len(SECTIONS)):
        save(SECTIONS[:i + 1])
    save(SECTIONS)
    print('DONE ->', OUT)


if __name__ == '__main__':
    build()
