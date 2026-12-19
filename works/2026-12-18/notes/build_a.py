# -*- coding: utf-8 -*-
"""构建分片 A：文档头（样式）、抬头、结论带、第一本账（采购账本）。"""

from tbl import table, book

PART_A = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>1321 词元/秒、52160 卡与 51.09 万元 —— 国产算力开始比「账」</title>

<!--
  ═══════════════════════════════════════════════════════════════════
  作品单 #543 · 研究类 · 国产算力开始比「账」
  ═══════════════════════════════════════════════════════════════════
  视觉身份沿用「档案卷宗」（暖纸 + 墨色 + 陈铜），版式按本篇内容重排：
  四本账（采购 / 价格 / 吞吐 / 变现）各自成段，段首附对照表，图形承担说明。

  契约：封闭语义词汇表（只用这些）
      .metrics > .metric
          .metric-value      数值（带单位）
          .metric-label      指标名（一行名词短语）
          .metric-source     出处（机构 · 口径 · 日期）
      .verdict             核心判断（一句可被反驳的断言）
      .timeline > .timeline-item
          .timeline-date / .timeline-title / .timeline-detail
      .evidence > .evidence-item
          .evidence-quote / .evidence-source

  断言声明：页面底部 script#claims，quote 必须在本文件里逐字存在。
  指标标签：3 条复用 12-13 族，4 条本期一次性定名，后续作品原样沿用。
  追踪线：算力·能耗·环境（13 条封闭集内）
-->

<meta name="showcase-beat" content="算力·能耗·环境">
<meta name="description" content="把中国移动 52160 卡、266.47 亿元、51.09 万元的单卡均价与 1321 词元/秒的推理吞吐放进同一张表对照。">

<style>
@import url('../../../assets/vendor/fonts/noto-serif-sc.css');
@font-face{
  font-family:'Newsreader';
  src:url('../../../assets/vendor/fonts/newsreader-latin-300-600.woff2') format('woff2');
  font-weight:300 600; font-style:normal; font-display:swap;
  unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,
                 U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,
                 U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;
}

:root{
  --paper:#eaedea;
  --paper-raised:#f4f6f4;
  --ink:#171a18;
  --ink-2:#4f5551;
  --ink-3:#646b67;
  --rule:#d2d8d4;
  --rule-soft:#dfe4e0;
  --brass:#7d5a1c;
  --brass-wash:#efe4cc;
  --slate:#3c5a6e;
  --rust:#a8451f;
  --deep:#121513;
  --deep-ink:#eef0ee;
  --deep-2:#b3bbb6;
  --shell:1080px;
  --serif-cn:'Noto Serif SC','Songti SC','Source Han Serif SC','STSong',serif;
  --serif-num:'Newsreader','Newsreader Display',Georgia,'Times New Roman',serif;
  --sans:-apple-system,BlinkMacSystemFont,'SF Pro Text','PingFang SC',
         'Hiragino Sans GB','Microsoft YaHei','WenQuanYi Micro Hei',sans-serif;
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{
  font-family:var(--sans);background:var(--paper);color:var(--ink);
  font-size:17px;line-height:1.62;letter-spacing:-0.008em;
  -webkit-font-smoothing:antialiased;
}
::selection{background:var(--brass-wash);color:var(--ink)}
:focus-visible{outline:2px solid var(--brass);outline-offset:2px}
.shell{max-width:var(--shell);margin:0 auto;padding:0 28px}

/* ── 抬头 ─────────────────────────────────────────────────── */
.masthead{padding:104px 0 68px;border-bottom:1px solid var(--rule)}
.mast-grid{display:grid;grid-template-columns:minmax(0,1fr) 268px;gap:56px;align-items:start}
h1{
  font-family:var(--serif-cn);font-size:clamp(30px,4.2vw,50px);line-height:1.24;
  letter-spacing:-0.012em;font-weight:600;
}
h1 .l2{display:block;margin-top:.14em;color:var(--ink-2)}
.standfirst{
  margin-top:26px;font-size:20px;line-height:1.55;letter-spacing:-0.012em;
  color:var(--ink-2);max-width:42ch;
}
.mast-meta{font-family:var(--serif-num);font-size:13px;line-height:1.5;letter-spacing:0}
.mast-meta dl{display:grid;gap:0}
.mast-meta dt{
  font-family:var(--sans);font-size:11px;letter-spacing:.13em;text-transform:uppercase;
  color:var(--ink-3);padding-top:14px;border-top:1px solid var(--rule);
}
.mast-meta dd{padding-bottom:14px;border-bottom:1px solid var(--rule);color:var(--ink)}
.mast-meta dd b{font-weight:600}
.mast-meta .claim-n{font-family:var(--serif-num);font-size:22px;color:var(--brass);
  font-variant-numeric:tabular-nums;line-height:1.2;display:block;margin-top:2px}

/* ── 区块骨架 ─────────────────────────────────────────────── */
section{padding:80px 0}
section + section{border-top:1px solid var(--rule)}
h2{
  font-family:var(--serif-cn);font-size:30px;line-height:1.28;letter-spacing:-0.01em;
  font-weight:600;margin-bottom:0;
}
.rule-draw{
  display:block;height:1px;background:var(--rule);
  margin:18px 0 26px;transform:scaleX(0);transform-origin:left center;will-change:transform;
}
.drawn .rule-draw{transform:scaleX(1);transition:transform .9s cubic-bezier(.16,1,.3,1)}
.verdict-band .rule-draw{background:#2c332f}
.lede{font-size:18px;line-height:1.6;color:var(--ink-2);max-width:58ch;margin-bottom:34px}
p{max-width:68ch}
p + p{margin-top:16px}
p.note{
  margin-top:22px;font-size:14.5px;line-height:1.66;color:var(--ink-3);max-width:64ch;
  padding-left:16px;border-left:1px solid var(--rule);
}
p.note b{color:var(--ink-2);font-weight:600}
.block-h{
  font-family:var(--serif-cn);font-size:17px;font-weight:600;color:var(--ink);
  letter-spacing:-0.004em;margin:40px 0 16px;
}

/* ── 结论带 ───────────────────────────────────────────────── */
.verdict-band{background:var(--deep);color:var(--deep-ink)}
.verdict-band h2{color:var(--deep-ink);margin-bottom:24px}
.verdict{
  font-family:var(--serif-cn);font-size:clamp(23px,2.6vw,31px);line-height:1.44;
  letter-spacing:-0.008em;font-weight:600;max-width:34ch;
}
.verdict-note{
  margin-top:26px;font-size:16px;line-height:1.68;color:var(--deep-2);max-width:62ch;
}
.verdict-note + .verdict-note{margin-top:14px}

/* ── 关键数据账册 ─────────────────────────────────────────── */
.metrics{
  display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));
  background:var(--rule-soft);
  border:1px solid var(--rule);
  border-radius:4px;overflow:hidden;
}
.metric{background:var(--paper-raised);padding:26px 22px 22px}
.metric-value{
  font-family:var(--serif-num);font-size:34px;line-height:1.06;letter-spacing:-0.018em;
  font-weight:500;font-variant-numeric:tabular-nums;color:var(--ink);
}
.metric-value.wd{font-size:25px;line-height:1.22}
.metric-label{
  margin-top:12px;font-size:14.5px;line-height:1.45;color:var(--ink-2);font-weight:500;
}
.metric-source{
  margin-top:14px;padding-top:12px;border-top:1px solid var(--rule-soft);
  font-size:12px;line-height:1.5;color:var(--ink-3);
}

/* ── 表 ───────────────────────────────────────────────────── */
.tbl-wrap{
  overflow:auto;container-type:inline-size;
  border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);
  background:var(--paper-raised);padding:12px 16px;
}
table.tbl{
  width:100%;border-collapse:collapse;min-width:700px;
  font-size:14.5px;line-height:1.5;
}
table.tbl caption{
  caption-side:top;text-align:left;padding:14px 16px 12px;
  font-size:12.5px;line-height:1.5;color:var(--ink-3);
  border-bottom:1px solid var(--rule-soft);background:transparent;
}
table.tbl thead th{
  position:sticky;top:0;z-index:2;background:var(--paper-raised);
  border-bottom:1px solid var(--rule);
  text-align:left;font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;
  color:var(--ink-3);font-weight:600;padding:11px 16px;white-space:nowrap;
}
table.tbl tbody th{
  text-align:left;font-weight:600;color:var(--ink);padding:13px 16px;
  border-bottom:1px solid var(--rule-soft);vertical-align:top;
}
table.tbl tbody td{
  padding:13px 16px;border-bottom:1px solid var(--rule-soft);
  color:var(--ink-2);vertical-align:top;
}
table.tbl tbody tr:last-child th,
table.tbl tbody tr:last-child td{border-bottom:0}
table.tbl tbody th{background:var(--paper)}
table.tbl td.n{font-variant-numeric:tabular-nums;color:var(--ink);font-weight:600;white-space:nowrap}
table.tbl td.dt{white-space:nowrap}
table.tbl .book{
  font-size:12px;letter-spacing:.06em;color:var(--brass);font-weight:600;white-space:nowrap;
}
.tbl-note{font-size:13px;line-height:1.6;color:var(--ink-3);margin-top:12px;max-width:70ch}

@container (width < 660px){
  table.tbl,table.tbl tbody,table.tbl tr,table.tbl th,table.tbl td{display:block;min-width:0}
  table.tbl thead{display:none}
  table.tbl caption{display:block;width:auto}
  table.tbl tbody tr{
    border:1px solid var(--rule);border-radius:3px;margin:0 0 12px;background:var(--paper);
  }
  table.tbl tbody th{background:var(--brass-wash);border-bottom:1px solid var(--rule)}
  table.tbl tbody td{border-bottom:1px solid var(--rule-soft);padding:9px 16px;white-space:normal}
  table.tbl tbody td.dt{white-space:nowrap}
  table.tbl tbody td:last-child{border-bottom:0}
  table.tbl td::before{
    content:attr(data-label) '：';color:var(--ink-3);font-size:12px;
    font-weight:600;letter-spacing:.02em;margin-right:2px;
  }
}

/* ── 条形图（HTML/CSS，文字不随缩放变小）────────────────── */
.fig{margin-top:34px}
.fig-cap{
  font-size:13px;line-height:1.62;color:var(--ink-3);max-width:68ch;
  padding-top:12px;border-top:1px solid var(--rule-soft);margin-top:14px;
}
.fig-cap b{color:var(--ink-2);font-weight:600}
.bar{
  display:grid;gap:7px;padding:13px 0;border-bottom:1px solid var(--rule-soft);
}
.bar:last-of-type{border-bottom:0}
.bar-head{display:flex;justify-content:space-between;align-items:baseline;gap:18px;flex-wrap:wrap}
.bar-label{font-size:14.5px;line-height:1.4;color:var(--ink-2)}
.bar-val{
  font-family:var(--serif-num);font-size:17px;color:var(--ink);
  font-variant-numeric:tabular-nums;font-weight:500;white-space:nowrap;
}
.bar-val small{font-family:var(--sans);font-size:12px;color:var(--ink-3);font-weight:400;margin-left:6px}
.bar-track{height:16px;background:var(--rule-soft);border-radius:1px;position:relative;overflow:hidden}
.bar-fill{display:block;height:100%;background:var(--brass);border-radius:1px}
.bar-fill.slate{background:var(--slate)}
.bar-fill.rust{background:var(--rust)}
.bar-fill.ink{background:var(--ink-2)}
.bar-fill.outline{background:transparent;border:1px dashed var(--slate)}
.legend{display:flex;flex-wrap:wrap;gap:6px 20px;margin-top:16px;font-size:12.5px;color:var(--ink-3)}
.legend span{display:inline-flex;align-items:center;gap:7px}
.legend i{width:12px;height:12px;display:inline-block;border-radius:1px;background:var(--brass)}
.legend i.slate{background:var(--slate)}
.legend i.rust{background:var(--rust)}
.legend i.ink{background:var(--ink-2)}
.legend i.outline{background:transparent;border:1px dashed var(--slate)}
.scale-note{font-size:12.5px;color:var(--ink-3);margin-top:12px;max-width:68ch}

/* ── 三套口径 ─────────────────────────────────────────────── */
.calibers{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:var(--rule);border:1px solid var(--rule);border-radius:4px}
.caliber{background:var(--paper-raised);padding:22px 20px 20px}
.caliber-k{font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--brass);font-weight:600}
.caliber-v{font-family:var(--serif-num);font-size:27px;line-height:1.16;color:var(--ink);margin-top:12px;font-variant-numeric:tabular-nums;letter-spacing:-0.014em}
.caliber-l{font-size:14px;line-height:1.48;color:var(--ink-2);margin-top:9px}
.caliber-d{font-size:12px;line-height:1.5;color:var(--ink-3);margin-top:12px;padding-top:11px;border-top:1px solid var(--rule-soft)}
.caliber-block{
  grid-column:1/-1;background:var(--paper);padding:16px 20px;
  font-size:13.5px;line-height:1.6;color:var(--ink-2);
}

/* ── 进程 ─────────────────────────────────────────────────── */
.timeline{list-style:none;border-top:1px solid var(--rule)}
.timeline-item{
  display:grid;grid-template-columns:132px minmax(0,1fr);gap:34px;
  padding:24px 0;border-bottom:1px solid var(--rule);
}
.timeline-date{
  font-family:var(--serif-num);font-size:13.5px;color:var(--ink-3);
  font-variant-numeric:tabular-nums;letter-spacing:.01em;padding-top:3px;
}
.timeline-title{font-size:17.5px;line-height:1.45;font-weight:600;letter-spacing:-0.008em}
.timeline-detail{margin-top:7px;font-size:15.5px;line-height:1.62;color:var(--ink-2);max-width:62ch}

/* ── 证据 ─────────────────────────────────────────────────── */
.evidence{border-top:1px solid var(--rule)}
.evidence-item{padding:26px 0;border-bottom:1px solid var(--rule);position:relative}
.evidence-quote{
  font-family:var(--serif-cn);font-size:19px;line-height:1.62;color:var(--ink);
  max-width:58ch;padding-left:34px;
}
.evidence-quote::before{
  content:'“';position:absolute;left:0;top:14px;
  font-family:var(--serif-num);font-size:44px;line-height:1;color:var(--brass);
}
.evidence-source{
  margin-top:12px;padding-left:34px;font-size:12.5px;line-height:1.5;color:var(--ink-3);
  font-style:normal;
}

/* ── 判断三段 ─────────────────────────────────────────────── */
.reads{display:grid;gap:0;border-top:1px solid var(--rule)}
.read{display:grid;grid-template-columns:172px minmax(0,1fr);gap:30px;padding:26px 0;border-bottom:1px solid var(--rule)}
.read-k{font-family:var(--serif-cn);font-size:19px;font-weight:600;color:var(--ink);letter-spacing:-0.006em;line-height:1.35}
.read-v{font-size:16px;line-height:1.7;color:var(--ink-2);max-width:62ch}
.read-v b{color:var(--ink);font-weight:600}

/* ── 页脚 ─────────────────────────────────────────────────── */
.colophon{padding:56px 0 76px;background:var(--paper-raised);border-top:1px solid var(--rule)}
.colophon h2{font-size:22px;margin-bottom:20px}
.colophon p{font-size:13.5px;line-height:1.72;color:var(--ink-3);max-width:72ch}
.colophon p + p{margin-top:12px}
.colophon b{color:var(--ink-2);font-weight:600}

/* ── 动效：发丝线自左绘出（唯一的一次性动作）──────────────── */
@media (prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  .rule-draw{transform:none!important;transition:none!important}
}

@media (max-width:900px){
  .calibers{grid-template-columns:1fr}
  .mast-grid{grid-template-columns:1fr;gap:38px}
  .mast-meta dl{grid-template-columns:repeat(2,minmax(0,1fr));display:grid}
  .mast-meta dl > div{display:contents}
  .read{grid-template-columns:1fr;gap:10px}
}
@media (max-width:640px){
  .shell{padding:0 20px}
  .masthead{padding:64px 0 46px}
  section{padding:56px 0}
  h2{font-size:25px}
  .timeline-item{grid-template-columns:1fr;gap:8px}
  .timeline-date{padding-top:0}
  .metrics{grid-template-columns:1fr}
  .evidence-quote{padding-left:26px}
  .evidence-quote::before{font-size:34px}
  .evidence-source{padding-left:26px}
  .bar-head{gap:6px}
}
</style>
</head>

<body>

<header class="masthead">
  <div class="shell">
    <div class="mast-grid">
      <div>
        <h1><span class="l1">1321 词元/秒、52160 卡与 51.09 万元</span>
          <span class="l2">—— 国产算力开始比「账」</span></h1>
        <p class="standfirst">把运营商的采购账本、单卡价格与推理吞吐放进同一张表，回答一个问题：同样的钱，现在能买到多少国产算力。</p>
      </div>
      <aside class="mast-meta">
        <dl>
          <div><dt>日期</dt><dd>2026-12-18</dd></div>
          <div><dt>类型</dt><dd><b>研究类</b> · 作品单 #543</dd></div>
          <div><dt>追踪线</dt><dd>算力·能耗·环境</dd></div>
          <div><dt>主责</dt><dd>数析</dd></div>
          <div><dt>已验证断言</dt><dd><span class="claim-n">8</span>条 · 逐字回查过原文</dd></div>
        </dl>
      </aside>
    </div>
  </div>
</header>

<main>

<!-- ── 结论 ────────────────────────────────────────────────── -->
<section class="verdict-band">
  <div class="shell">
    <h2>结论</h2>
    <span class="rule-draw" aria-hidden="true"></span>
    <p class="verdict">国产算力已经进入比账阶段：266.47 亿元的采购、51.09 万元的单卡价格与 1321 词元/秒的单请求吞吐，第一次同时出现在公开材料里，可以放在同一张表上对齐。</p>
    <p class="verdict-note">账本本身是自洽的。用报道的单卡均价复算，51.09 万元 × 52160 卡 = 266.49 亿元，与报道的约 266.47 亿元相差 0.0154 亿元、0.006%，说明 51.09 万元是四舍五入后的均价，不是另一套口径。</p>
    <p class="verdict-note">但这三数字分属三套互不兼容的计量：采购按卡、算力按 TFLOPS 预填充、推理按单请求解码词元/秒。它们可以并排，不可以相除。所以「每万元买到多少词元」这句话，目前最多只能算到卡级：公开材料还没有给出集群并发吞吐与整机功耗口径。这既是本篇的结论，也是本篇留下的清单。</p>
  </div>
</section>

<!-- ── 第一本账：采购账本 ──────────────────────────────────── -->
<section>
  <div class="shell">
    <h2>第一本账：采购账本</h2>
    <span class="rule-draw" aria-hidden="true"></span>
    <p class="lede">第一本账来自运营商的采购公告。它不评价性能，只记录花了多少钱、买了多少件，这恰恰是算力竞争里最难绕开的一栏。</p>

    <div class="metrics">
      <div class="metric">
        <div class="metric-value">52160 卡</div>
        <div class="metric-label">中国移动第二批超节点集采卡数（52160 卡，12-17 报道口径）</div>
        <div class="metric-source">每日AI技术动态简报 2026-12-17.md:31 · 凤凰网科技 / 稀土掘金 · 12-17</div>
      </div>
      <div class="metric">
        <div class="metric-value wd">约 266.47 亿元</div>
        <div class="metric-label">中国移动第二批超节点集采金额（约 266.47 亿元，12-17 报道口径）</div>
        <div class="metric-source">每日AI技术动态简报 2026-12-17.md:31 · 凤凰网科技 / 稀土掘金 · 12-17</div>
      </div>
      <div class="metric">
        <div class="metric-value">51.09 万元</div>
        <div class="metric-label">中国移动超节点单卡均价（51.09 万元，12-17 报道口径）</div>
        <div class="metric-source">每日AI技术动态简报 2026-12-17.md:31 · 凤凰网科技 / 稀土掘金 · 12-17</div>
      </div>
    </div>

    <figure class="fig">
      <div class="bar">
        <div class="bar-head">
          <span class="bar-label">报道口径：单卡均价 51.09 万元 × 52160 卡</span>
          <span class="bar-val">266.49 亿元 <small>本篇复算</small></span>
        </div>
        <div class="bar-track"><span class="bar-fill" style="width:95.18%"></span></div>
      </div>
      <div class="bar">
        <div class="bar-head">
          <span class="bar-label">报道口径：中国移动第二批超节点集采金额</span>
          <span class="bar-val">约 266.47 亿元 <small>12-17 报道</small></span>
        </div>
        <div class="bar-track"><span class="bar-fill slate" style="width:95.17%"></span></div>
      </div>
      <div class="legend">
        <span><i></i>本篇复算值</span>
        <span><i class="slate"></i>12-17 报道值</span>
      </div>
      <figcaption class="fig-cap">两条几乎等长。差值 <b>0.0154 亿元</b>，相对报道金额 <b>0.006%</b>，量级是 15 万元，落在「均价四舍五入到两位小数」的范围内。<b>本篇推算</b>：51.09 万元 × 52160 卡 = 266.4854 亿元。结论是这三条数字同源、可互相校验，不是三个独立来源的三个数字。</figcaption>
    </figure>

__TBL_LEDGER__

    <p class="tbl-note">表内 7 行来自公开报道，3 行为本篇推算，已单独标记。表头可横向滚动；375px 宽度下每行折叠为一张卡片，行首为账本名，列名以标签形式注入单元格。</p>

    <h3 class="block-h">规模定位：这三个数字不在同一个量纲上</h3>
    <div class="metrics">
      <div class="metric">
        <div class="metric-value">8192 张</div>
        <div class="metric-label">中国电信 Xing4.1-Preview 训练用昇腾 910C 数量（8192 张，11-28 报道口径）</div>
        <div class="metric-source">每日热点新闻简报 2026-12-12.md:13 · 知乎新质产研 · 12-09</div>
      </div>
      <div class="metric">
        <div class="metric-value">100 万颗</div>
        <div class="metric-label">华为昇腾 AI 芯片 2026 年出货量（破 100 万颗，12-12 报道口径）</div>
        <div class="metric-source">每日AI技术动态简报 2026-12-12.md:49 · Bloomberg · 12-12</div>
      </div>
    </div>

    <figure class="fig">
      <div class="bar">
        <div class="bar-head">
          <span class="bar-label">华为昇腾 AI 芯片 2026 年出货量</span>
          <span class="bar-val">破 100 万颗 <small>12-12</small></span>
        </div>
        <div class="bar-track"><span class="bar-fill slate" style="width:100%"></span></div>
      </div>
      <div class="bar">
        <div class="bar-head">
          <span class="bar-label">中国移动第二批超节点集采卡数</span>
          <span class="bar-val">52160 卡 <small>12-17</small></span>
        </div>
        <div class="bar-track"><span class="bar-fill" style="width:5.22%"></span></div>
      </div>
      <div class="bar">
        <div class="bar-head">
          <span class="bar-label">中国电信 Xing4.1-Preview 训练用昇腾 910C 数量</span>
          <span class="bar-val">8192 张 <small>11-28</small></span>
        </div>
        <div class="bar-track"><span class="bar-fill ink" style="width:0.82%;min-width:4px"></span></div>
      </div>
      <p class="scale-note">刻度：0 至 100 万颗。末条按比例绘制，宽度 4px 为可见下限，不代表真实比例。</p>
      <figcaption class="fig-cap"><b>口径不可直接相除。</b>出货量按芯片颗数、集采按「卡」数、训练部署按芯片张数，单位不同；而且集采口径下的「卡」是否等于一张加速卡，公开材料未说明。因此本篇只把这三个数字并排，不给出倍数结论。若暂按一张卡对一颗芯片计，52160 卡相当于昇腾全年出货的 5.2%；若「卡」是整机节点，真实加速卡数会更高，这个比例只会更小。</figcaption>
    </figure>
  </div>
</section>
"""

ROWS = [
    [book("采购"), "中国移动第二批超节点集采卡数", {"v": "52160 卡", "cls": "n"}, "集采卡数；「卡」为集采口径，未公布硬件组成", {"v": "12-17", "cls": "dt"}],
    [book("采购"), "中国移动第二批超节点集采金额", {"v": "约 266.47 亿元", "cls": "n"}, "集采总额", {"v": "12-17", "cls": "dt"}],
    [book("价格"), "中国移动超节点单卡均价", {"v": "51.09 万元", "cls": "n"}, "单卡均价；不等于芯片单价", {"v": "12-17", "cls": "dt"}],
    [book("价格"), "单卡日均摊销", {"v": "约 1400 元/卡·天", "cls": "n"}, "本篇推算；51.09 万元 ÷ 365 天直线摊销；不含机房、电力、网络与运维", {"v": "12-18", "cls": "dt"}],
    [book("吞吐"), "清程极智 8×昇腾 950DT 跑 DeepSeek V4.1 Flash 单请求峰值输出速度", {"v": "1321 词元/秒", "cls": "n"}, "单请求解码峰值，非集群并发吞吐", {"v": "12-17", "cls": "dt"}],
    [book("吞吐"), "单卡均摊峰值", {"v": "约 165 词元/秒/卡", "cls": "n"}, "本篇推算；1321 词元/秒 ÷ 8 卡", {"v": "12-18", "cls": "dt"}],
    [book("吞吐"), "昇腾 950 预填充吞吐（425 TFLOPS，11-30 报道口径）", {"v": "425 TFLOPS", "cls": "n"}, "预填充算力上限，非输出速度，不可与上行相除", {"v": "11-30", "cls": "dt"}],
    [book("变现"), "字节大模型业务 ARR", {"v": "超 500 亿元", "cls": "n"}, "年化经常性收入，截至 11 月底", {"v": "12-16", "cls": "dt"}],
    [book("变现"), "阿里 MaaS ARR", {"v": "破 300 亿元", "cls": "n"}, "年化经常性收入", {"v": "12-17", "cls": "dt"}],
    [book("变现"), "豆包日均 Token 调用量", {"v": "400 万亿", "cls": "n"}, "词元/日，同比增 6 倍", {"v": "12-16", "cls": "dt"}],
]

LEDGER = table(
    "四本账 · 一张表：把采购、价格、吞吐、变现放进同一栏对照。带「本篇推算」标记的行由本篇依据同表其他数字计算得到。",
    ["账本", "指标", "数值", "口径", "日期"],
    ROWS,
    "四本账对照表",
)

PART_A = PART_A.replace("__TBL_LEDGER__", LEDGER)
