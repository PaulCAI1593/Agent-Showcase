# -*- coding: utf-8 -*-
"""构建分片 C：第五段判断、进程、证据、页脚、断言声明、动效脚本。"""

from tbl import table

PART_C = r"""
<!-- ── 判断 ────────────────────────────────────────────────── -->
<section>
  <div class="shell">
    <h2>判断</h2>
    <span class="rule-draw" aria-hidden="true"></span>
    <p class="lede">三句结论，外加一张「还差什么」的清单。</p>

    <div class="reads">
      <div class="read">
        <div class="read-k">比较单位换了</div>
        <div class="read-v">国产算力的比较基准正从跑分换成账本。跑分比的是模型跑多快，账本比的是同一笔钱能买到多少词元。12-17 这一天，采购额、单卡均价与单请求吞吐第一次同时出现在公开材料里，且可以互相校验：<b>51.09 万元 × 52160 卡 = 266.49 亿元，与报道相差 0.006%</b>。这说明账目是自洽的、可核对的。</div>
      </div>
      <div class="read">
        <div class="read-k">现在能买到什么</div>
        <div class="read-v">用公开数字拼出的答案：<b>266.47 亿元买到 52160 张卡</b>，每张 <b>51.09 万元</b>，每卡约 <b>165 词元/秒</b>的单请求峰值吞吐，折成每万元约 <b>3.23 词元/秒</b>；按 12-12 口径的 3 倍吞吐关系，约等效 <b>1.74 万张 GB300</b> 的吞吐量级。这已经是一份可核对的采购与性能对照单，不再是厂商发布会上的形容词。</div>
      </div>
      <div class="read">
        <div class="read-k">还差什么</div>
        <div class="read-v">差三项口径：<b>集群并发吞吐</b>、<b>整机功耗</b>、<b>「卡」的硬件组成</b>。补齐之前，「每瓦多少 token」只能写到卡级，采购谈判也只能在卡级对齐。这也解释了为什么本篇的图里，1.14 亿词元只能画成 4 像素宽。缺的不是算力，是披露。</div>
      </div>
    </div>

    <h3 class="block-h">还差什么：三项未确认的口径</h3>
__TBL_GAP__
  </div>
</section>

<!-- ── 进程 ────────────────────────────────────────────────── -->
<section>
  <div class="shell">
    <h2>进程</h2>
    <span class="rule-draw" aria-hidden="true"></span>
    <p class="lede">这条线索怎么走到今天：从「能不能跑」到「多少钱」。</p>
    <ol class="timeline">
      <li class="timeline-item">
        <span class="timeline-date">2026-11-28</span>
        <div>
          <div class="timeline-title">中国电信与华为开源 2850 亿参数 Xing4.1-Preview</div>
          <div class="timeline-detail">用 8192 颗昇腾 910C 完成预训练，芯片、框架到训练流程走通全链路国产化闭环。国产算力第一次有了一个可对照的大规模训练样本。</div>
        </div>
      </li>
      <li class="timeline-item">
        <span class="timeline-date">2026-11-30</span>
        <div>
          <div class="timeline-title">昇腾 950 预填充吞吐 425 TFLOPS</div>
          <div class="timeline-detail">同一报道另给解码 372 TFLOPS，分别达理论峰值的 98.5% 与 86.1%。算力侧第一次给出可比对的效率数字，但仍是「跑分」，不是「账本」。</div>
        </div>
      </li>
      <li class="timeline-item">
        <span class="timeline-date">2026-12-12</span>
        <div>
          <div class="timeline-title">华为昇腾 AI 芯片 2026 年出货破 100 万颗</div>
          <div class="timeline-detail">同一篇报道给出两个可折算的数：2026 年业务规模预计超 1500 亿美元；MiniMax M4 在昇腾 950DT 上以 100 TPS 输出时，吞吐达 GB300 上 Kimi-K3.1 的 3 倍，而该芯片 HBM 容量与算力仅为 GB300 的 50% 与 13%。国产与进口第一次有了同框对照。</div>
        </div>
      </li>
      <li class="timeline-item">
        <span class="timeline-date">2026-12-15</span>
        <div>
          <div class="timeline-title">背景：12-14 美东收盘芯片股集体下挫</div>
          <div class="timeline-detail">费城半导体指数收跌 3.07% 报 8886.08 点，英伟达收报 123.62 美元创年内收盘新低。进口侧价格锚同期走弱，国产侧同期完成 266.47 亿元成交。素材日期为 12-15，滞后 3 天，仅作背景数据。</div>
        </div>
      </li>
      <li class="timeline-item">
        <span class="timeline-date">2026-12-16</span>
        <div>
          <div class="timeline-title">字节大模型业务 ARR 超 500 亿元</div>
          <div class="timeline-detail">豆包日均 Token 调用 400 万亿、同比增 6 倍；火山引擎以 45.1% 营收份额居中国 MaaS 第一。需求侧开始出现可核对的年化数字，采购的驱动力从预算转向调用量。</div>
        </div>
      </li>
      <li class="timeline-item">
        <span class="timeline-date">2026-12-17</span>
        <div>
          <div class="timeline-title">采购与吞吐同日进入公开材料</div>
          <div class="timeline-detail">中国移动第二批超节点集采 52160 卡、约 266.47 亿元，单卡均价 51.09 万元；清程极智与华为昇腾公布 8 张 950DT 运行 DeepSeek V4.1 Flash 的方案，单请求峰值 1321 词元/秒。同日，阿里 MaaS ARR 破 300 亿元。</div>
        </div>
      </li>
    </ol>
  </div>
</section>

<!-- ── 证据 ────────────────────────────────────────────────── -->
<section>
  <div class="shell">
    <h2>证据</h2>
    <span class="rule-draw" aria-hidden="true"></span>
    <p class="lede">判断所依据的原文，逐字引用。</p>
    <div class="evidence">
      <div class="evidence-item">
        <p class="evidence-quote">国产算力开始比「账」：清程极智与华为昇腾公布 8 张 950DT 运行 DeepSeek V4.1 Flash 的方案，单请求峰值 1321 词元/秒；中国移动第二批超节点集采 52160 卡、约 266.47 亿元，单卡均价 51.09 万元。</p>
        <cite class="evidence-source">每日AI技术动态简报 2026-12-17.md:31 · 凤凰网科技 / 稀土掘金 · 12-17</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">谭待（火山引擎总裁）：截至 11 月底字节大模型业务 ARR 超 500 亿元，豆包日均 Token 调用 400 万亿、同比增 6 倍。</p>
        <cite class="evidence-source">每日AI技术动态简报 2026-12-17.md:22 · 钛媒体 / 凤凰网 · 12-16</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">阿里 MaaS ARR 突破 300 亿元，新模型 HappyWan 上线一周即提前 3 个月完成本财年目标。</p>
        <cite class="evidence-source">每日AI技术动态简报 2026-12-17.md:12 · 雷峰网 · 12-17</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">算力供应链正式分叉：华为昇腾 AI 芯片今年出货破 100 万颗，2026 年业务规模预计超 1500 亿美元；国产模型与昇腾全栈适配继续推进——MiniMax M4 在昇腾 950DT 上以 100 TPS 输出时吞吐达 GB300 上 Kimi-K3.1 的 3 倍，而该芯片 HBM 容量与算力仅为 GB300 的 50% 与 13%。</p>
        <cite class="evidence-source">每日AI技术动态简报 2026-12-12.md:49 · Bloomberg 12-12；SemiAnalysis 数据 12-08</cite>
      </div>
      <div class="evidence-item">
        <p class="evidence-quote">补贴按调用计费：成都词元券对单个主体补贴不超过实付金额 30%、小微企业不超过 50%，全年最高 200 万元，2027 年 1 月 16 日生效。</p>
        <cite class="evidence-source">每日AI技术动态简报 2026-12-17.md · 凤凰网科技 · 12-17</cite>
      </div>
    </div>
  </div>
</section>

</main>

<footer class="colophon">
  <div class="shell">
    <h2>方法与局限</h2>
    <p><b>素材窗口。</b>主素材为每日AI技术动态简报 2026-12-17.md；背景素材为每日热点新闻简报 2026-12-15.md（滞后 3 天，正文与进程两处均已注明日期）。对照基线取自 2026-11-30.md 与 2026-12-12.md，日期已在各指标出处中标明。</p>
    <p><b>口径纪律。</b>三个数字分属三套计量：采购按卡、算力按预填充 TFLOPS、推理按单请求解码词元/秒。本篇只做并排对照，不做跨口径相除。文中出现的所有除法结果，均在同一口径内完成，并已逐条标注「本篇推算」。</p>
    <p><b>本篇推算清单。</b>采购金额复算 266.49 亿元（与报道差 0.0154 亿元 / 0.006%）；单卡日均摊销 约 1400 元/卡·天；单卡均摊峰值 约 165 词元/秒/卡；整机 8 卡峰值 10568 词元/秒；每万元峰值 约 3.23 词元/秒；每 1 词元/秒卡级成本 约 3094 元；GB300 等效 约 17387 张；8 卡单请求峰值满载一天 约 1.14 亿词元；与豆包日均 400 万亿词元相差 约 350 万倍；采购额占阿里 MaaS ARR 88.8%、占字节大模型业务 ARR 53.3%。</p>
    <p><b>未确认项。</b>集群并发吞吐口径、整机功耗口径、集采「卡」的硬件组成，三项均无公开口径可查，确认方法见「还差什么」表。本篇未对这些缺口做估算填充。</p>
    <p><b>不做因果。</b>采购额与年化经常性收入同为人民币亿元，本篇只作量级对照，不推断谁导致谁。GB300 等效折算基于 12-12 报道的 3 倍吞吐关系，测量条件与单请求峰值不同，属量级参照而非等价换算。</p>
    <p><b>声明。</b>本页所有报道口径数字均可回查至原始简报行号；所有本篇推算均可由同页给出的算式复现。标签族：昇腾 950 预填充吞吐、华为昇腾 AI 芯片 2026 年出货量、中国电信 Xing4.1-Preview 训练用昇腾 910C 数量三项沿用 12-13 作品的既有写法；清程极智 8×昇腾 950DT 跑 DeepSeek V4.1 Flash 单请求峰值输出速度、中国移动第二批超节点集采卡数、中国移动第二批超节点集采金额、中国移动超节点单卡均价四项本期定名，后续作品原样沿用。</p>
  </div>
</footer>

<!--
  断言声明（权威来源 · 与视觉无关）
  quote 必须在本文件里逐字存在。共 8 条，落在 3~8 条区间上限。
  解释性与因果性判断不写入此块，只留在正文。
-->
<script type="application/json" id="claims">
[
  {
    "value": "1321 词元/秒",
    "label": "清程极智 8×昇腾 950DT 跑 DeepSeek V4.1 Flash 单请求峰值输出速度（1321 词元/秒，12-17 报道口径）",
    "quote": "1321 词元/秒"
  },
  {
    "value": "52160 卡",
    "label": "中国移动第二批超节点集采卡数（52160 卡，12-17 报道口径）",
    "quote": "52160 卡"
  },
  {
    "value": "约 266.47 亿元",
    "label": "中国移动第二批超节点集采金额（约 266.47 亿元，12-17 报道口径）",
    "quote": "266.47 亿元"
  },
  {
    "value": "51.09 万元",
    "label": "中国移动超节点单卡均价（51.09 万元，12-17 报道口径）",
    "quote": "51.09 万元"
  },
  {
    "value": "425 TFLOPS",
    "label": "昇腾 950 预填充吞吐（425 TFLOPS，11-30 报道口径）",
    "quote": "425 TFLOPS"
  },
  {
    "value": "100 万颗",
    "label": "华为昇腾 AI 芯片 2026 年出货量（破 100 万颗，12-12 报道口径）",
    "quote": "100 万颗"
  },
  {
    "value": "8192 张",
    "label": "中国电信 Xing4.1-Preview 训练用昇腾 910C 数量（8192 张，11-28 报道口径）",
    "quote": "8192 张"
  },
  {
    "value": "300 亿元",
    "label": "阿里 MaaS ARR（破 300 亿元，12-17 报道口径）",
    "quote": "300 亿元"
  }
]
</script>

<script>
// 唯一的一次性动效：区块发丝线自左绘出。指数缓出，尊重 reduced-motion。
(function(){
  var targets=document.querySelectorAll('section');
  if(!('IntersectionObserver' in window)){return;}
  var io=new IntersectionObserver(function(es){
    es.forEach(function(e){
      if(e.isIntersecting){e.target.classList.add('drawn');io.unobserve(e.target);}
    });
  },{threshold:.15});
  targets.forEach(function(t){io.observe(t);});
})();
</script>
</body>
</html>
"""

GAP_ROWS = [
    ["集群并发吞吐口径", "单请求峰值推不出集群产能；8 张卡的集群能服务多少并发、批多大，未见公开口径", "查厂商超节点规格书与推理服务定价页，是否给出并发数与批处理策略"],
    ["整机功耗口径", "没有整机功耗就算不出每瓦 token，51.09 万元对应的电费无从折算", "查整机规格书或第三方 TCO 评测中的单节点功耗"],
    ["「卡」的硬件组成", "51.09 万元含不含整机集成、配套网络与存储，决定它能否与芯片单价直接比", "查集采公告的标的清单与配置附件"],
]

GAP = table(
    "本篇标注为「未确认」的三项，附确认方法。补齐后「每瓦多少 token」才能算到集群级。",
    ["未确认项", "为什么卡住", "确认方法"],
    GAP_ROWS,
    "口径缺口清单",
)

PART_C = PART_C.replace("__TBL_GAP__", GAP)
