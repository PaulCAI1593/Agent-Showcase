# -*- coding: utf-8 -*-
"""构建分片 B：第二本账（价格对照）、第三本账（吞吐账本）、第四本账（变现账本）。"""

from tbl import table

PART_B = r"""
<!-- ── 第二本账：价格对照 ──────────────────────────────────── -->
<section>
  <div class="shell">
    <h2>第二本账：价格对照</h2>
    <span class="rule-draw" aria-hidden="true"></span>
    <p class="lede">第二本账把 51.09 万元摊开：它对应多少吞吐，折成进口方案又是多大数量。</p>

__TBL_PRICE__

    <figure class="fig">
      <div class="bar">
        <div class="bar-head">
          <span class="bar-label">国产侧实得：52160 张昇腾 950DT（266.47 亿元，12-17 口径）</span>
          <span class="bar-val">52160 张</span>
        </div>
        <div class="bar-track"><span class="bar-fill" style="width:100%"></span></div>
      </div>
      <div class="bar">
        <div class="bar-head">
          <span class="bar-label">进口侧等效：按 12-12 口径折算的 GB300 吞吐量级</span>
          <span class="bar-val">约 17387 张</span>
        </div>
        <div class="bar-track"><span class="bar-fill outline" style="width:100%"></span></div>
      </div>
      <div class="legend">
        <span><i></i>国产侧实得（采购实数）</span>
        <span><i class="outline"></i>进口侧等效（吞吐折算，本篇推算）</span>
      </div>
      <p class="scale-note">两条等长：这是 12-12 报道的 3 倍吞吐关系折算出来的等效量，不是价格换算。折算依据：昇腾 950DT 在 100 TPS 输出时吞吐达 GB300 上 Kimi-K3.1 的 3 倍。</p>
      <figcaption class="fig-cap"><b>本篇推算</b>：52160 ÷ 3 ≈ 17387 张 GB300 的吞吐量级。这句话能说的只是「同量级」，不能说的有两件：一是两张卡的绝对单价没有公开可比口径，等效的是吞吐不是价格；二是测量条件不同：3 倍关系测的是 100 TPS 输出时的吞吐，上面的 1321 词元/秒是单请求解码峰值，两者不能混用。同一份 12-12 报道还给了反向的一条：昇腾 950DT 的 HBM 容量与算力仅为 GB300 的 50% 与 13%。</figcaption>
    </figure>

    <p class="note"><b>口径提醒。</b>51.09 万元是集采口径下的「卡」单价，不等于芯片单价。华为昇腾 AI 芯片 2026 年出货破 100 万颗、2026 年业务规模预计超 1500 亿美元，是另一套口径（含芯片之外的整机与业务），与 51.09 万元不可直接相除。报道也没有公布「卡」的硬件组成：是否含整机集成、配套网络与存储，尚属未确认。</p>

    <p class="note"><b>背景（素材日期 2026-12-15，滞后 3 天，仅作背景）。</b>12-14 美东收盘芯片股集体下挫，费城半导体指数收跌 3.07% 报 8886.08 点，英伟达收报 123.62 美元创年内收盘新低，英特尔跌 5.11%、高通跌 4.69%、阿斯麦跌 3.16%。进口侧的价格锚同期走弱，国产侧同期完成 266.47 亿元成交，两侧同时变，是这个时点值得单独记一笔的原因。</p>
  </div>
</section>

<!-- ── 第三本账：吞吐账本 ──────────────────────────────────── -->
<section>
  <div class="shell">
    <h2>第三本账：吞吐账本</h2>
    <span class="rule-draw" aria-hidden="true"></span>
    <p class="lede">第三本账在推理侧。它与采购账本的时间窗不重叠、计量对象也不同。放在一页不是为了加总，而是为了照出缺口。</p>

    <div class="calibers">
      <div class="caliber">
        <div class="caliber-k">采购口径</div>
        <div class="caliber-v">52160 卡</div>
        <div class="caliber-l">买到的件数</div>
        <div class="caliber-d">中国移动第二批超节点集采 · 12-17</div>
      </div>
      <div class="caliber">
        <div class="caliber-k">算力口径</div>
        <div class="caliber-v">425 TFLOPS</div>
        <div class="caliber-l">昇腾 950 预填充吞吐（425 TFLOPS，11-30 报道口径）</div>
        <div class="caliber-d">同一报道另给解码 372 TFLOPS · 腾讯新闻 / 同花顺财经 · 11-30</div>
      </div>
      <div class="caliber">
        <div class="caliber-k">推理口径</div>
        <div class="caliber-v">1321 词元/秒</div>
        <div class="caliber-l">清程极智 8×昇腾 950DT 跑 DeepSeek V4.1 Flash 单请求峰值输出速度</div>
        <div class="caliber-d">凤凰网科技 / 稀土掘金 · 12-17</div>
      </div>
      <div class="caliber-block"><b>三套口径不可相除。</b>采购按卡数、算力按预填充算力、推理按单请求解码速度，它们量的是不同的东西。相除没有物理意义。本篇因此只做并排对照，并把缺口列在文末的清单里。</div>
    </div>

    <figure class="fig">
      <div class="bar">
        <div class="bar-head">
          <span class="bar-label">豆包日均 Token 调用量（12-16 报道口径）</span>
          <span class="bar-val">400 万亿 <small>词元/日</small></span>
        </div>
        <div class="bar-track"><span class="bar-fill ink" style="width:100%"></span></div>
      </div>
      <div class="bar">
        <div class="bar-head">
          <span class="bar-label">8 张 950DT 按单请求峰值串行满载一天的产出（本篇推算）</span>
          <span class="bar-val">约 1.14 亿 <small>词元/日</small></span>
        </div>
        <div class="bar-track"><span class="bar-fill rust" style="width:0.03%;min-width:4px"></span></div>
      </div>
      <p class="scale-note">刻度：0 至 400 万亿词元/日。下条已按比例绘制，宽度 4px 是可见下限，不代表真实比例。</p>
      <figcaption class="fig-cap"><b>本篇推算</b>：1321 词元/秒 × 86400 秒 = 114134400 词元，约 1.14 亿词元/日。两者相差约 <b>350 万倍</b>。<b>这个倍数不是算力差距，是披露口径差距。</b>单请求峰值不等于集群并发吞吐。真实集群靠并发摊薄单请求成本，公开材料目前只给到单请求级。没有集群口径，就无法从卡级推到集群级。</figcaption>
    </figure>

    <p class="note"><b>这张图为什么不放更大。</b>把 1.14 亿词元画成 400 万亿旁边的一根线，是为了让读者看见披露的缺口有多大，而不是为了暗示硬件差了多少。真实集群的日产能取决于并发度、批处理策略与上下文长度，这些数字目前都没有公开口径可比。</p>
  </div>
</section>

<!-- ── 第四本账：变现账本 ──────────────────────────────────── -->
<section>
  <div class="shell">
    <h2>第四本账：变现账本</h2>
    <span class="rule-draw" aria-hidden="true"></span>
    <p class="lede">第四本账在需求侧。它决定这一笔 266.47 亿元花得值不值，也决定明年的集采还打不打得响。</p>

    <div class="metrics">
      <div class="metric">
        <div class="metric-value wd">超 500 亿元</div>
        <div class="metric-label">字节大模型业务 ARR（超 500 亿元，12-16 报道口径）</div>
        <div class="metric-source">每日AI技术动态简报 2026-12-17.md:22 · 钛媒体 / 凤凰网 · 12-16 · 截至 11 月底</div>
      </div>
      <div class="metric">
        <div class="metric-value">400 万亿</div>
        <div class="metric-label">豆包日均 Token 调用量（400 万亿词元/日，12-16 报道口径）</div>
        <div class="metric-source">每日AI技术动态简报 2026-12-17.md:22 · 钛媒体 / 凤凰网 · 12-16 · 同比增 6 倍</div>
      </div>
      <div class="metric">
        <div class="metric-value">45.1%</div>
        <div class="metric-label">火山引擎中国 MaaS 营收份额（45.1%，12-16 报道口径）</div>
        <div class="metric-source">每日AI技术动态简报 2026-12-17.md:37 · 钛媒体 / 雷峰网 · 12-16 · 居中国 MaaS 第一</div>
      </div>
      <div class="metric">
        <div class="metric-value">300 亿元</div>
        <div class="metric-label">阿里 MaaS ARR（破 300 亿元，12-17 报道口径）</div>
        <div class="metric-source">每日AI技术动态简报 2026-12-17.md:12 · 雷峰网 · 12-17</div>
      </div>
    </div>

    <figure class="fig">
      <div class="bar">
        <div class="bar-head">
          <span class="bar-label">中国移动第二批超节点集采金额</span>
          <span class="bar-val">266.47 亿元 <small>支出</small></span>
        </div>
        <div class="bar-track"><span class="bar-fill" style="width:53.3%"></span></div>
      </div>
      <div class="bar">
        <div class="bar-head">
          <span class="bar-label">阿里 MaaS ARR</span>
          <span class="bar-val">300 亿元 <small>年收入</small></span>
        </div>
        <div class="bar-track"><span class="bar-fill slate" style="width:60%"></span></div>
      </div>
      <div class="bar">
        <div class="bar-head">
          <span class="bar-label">字节大模型业务 ARR</span>
          <span class="bar-val">超 500 亿元 <small>年收入</small></span>
        </div>
        <div class="bar-track"><span class="bar-fill ink" style="width:100%"></span></div>
      </div>
      <p class="scale-note">刻度：0 至 500 亿元。</p>
      <figcaption class="fig-cap"><b>本篇推算</b>：266.47 ÷ 300 = <b>88.8%</b>，266.47 ÷ 500 = <b>53.3%</b>。运营商一笔超节点集采的金额，等于阿里 MaaS 全年经常性收入的 88.8%，等于字节大模型业务全年经常性收入的 53.3%。三者同为人民币亿元，是量级对照，不构成因果。采购额与年化收入不是同一种钱。</figcaption>
    </figure>

    <p class="note"><b>需求侧的两个读法。</b>其一，当一家云厂商的年化收入体量已经能单独覆盖一笔数百亿元的算力采购，采购的驱动力就从「年度预算」变成了「调用量」：豆包日均 400 万亿词元、同比增 6 倍，是这批订单的真实下游。其二，采购会向少数几家集中：火山引擎以 45.1% 营收份额居中国 MaaS 第一，采购方与被采购方的集中度是同向的。</p>

    <p class="note"><b>补贴也在改口径。</b>12-17 报道的成都词元券对单个主体补贴不超过实付金额 30%、小微企业不超过 50%，全年最高 200 万元，2027 年 1 月 16 日生效。补贴从「发资源」转向「按调用计费」，与整篇的判断同向：算力的分配方式正在向用量付费靠拢。</p>
  </div>
</section>
"""

PRICE_ROWS = [
    ["单卡采购价", {"v": "51.09 万元", "cls": "n"}, "报道口径", "集采的「卡」单价；报道未说明是否含整机集成与配套网络"],
    ["单卡日均摊销", {"v": "约 1400 元/卡·天", "cls": "n"}, "51.09 万元 ÷ 365 天", "本篇推算；直线摊销，不含机房、电力、网络与运维"],
    ["单卡均摊单请求峰值", {"v": "约 165 词元/秒", "cls": "n"}, "1321 词元/秒 ÷ 8 卡", "本篇推算；取 8 卡整机峰值的均摊值"],
    ["每 1 万元买到的峰值", {"v": "约 3.23 词元/秒", "cls": "n"}, "165 ÷ 51.09", "本篇推算；这是目前能算到的最细一档"],
    ["每 1 词元/秒的卡级成本", {"v": "约 3094 元", "cls": "n"}, "510900 元 ÷ 165 词元/秒", "本篇推算；不含电力与运维摊销"],
    ["采购金额复算", {"v": "266.49 亿元", "cls": "n"}, "51.09 万元 × 52160 卡", "本篇推算；与报道的约 266.47 亿元相差 0.006%"],
]

PRICE = table(
    "单卡价格的六个刻度：前两行是报道口径，后四行是本篇推算。",
    ["刻度", "数值", "算式", "说明"],
    PRICE_ROWS,
    "单卡价格换算表",
)

PART_B = PART_B.replace("__TBL_PRICE__", PRICE)
