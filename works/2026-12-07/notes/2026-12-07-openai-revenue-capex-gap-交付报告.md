# 交付报告 · 2026-12-07-openai-revenue-capex-gap

作品：`works/2026-12-07/research/2026-12-07-openai-revenue-capex-gap.html`
类型：研究类（展签 `showcase-beat` = 估值与资本）
主责：研析
任务开工时点：2026-12-07 08:17:18（Asia/Shanghai，`get_current_time`）
交付时点：2026-12-07 08:27（Asia/Shanghai）／容器时钟 2026-12-07 00:27 UTC

---

## 0. 交付清单

| 项 | 值 |
|---|---|
| 作品字节数 | **64827 B**（门槛 > 10240 B） |
| 断言条数 | **8 条**（`script#claims`，全部过 G1 逐字引用与 G2 标签闸门） |
| 交付报告字节数 | 见文末「验收命令与输出」第 7 条 |
| 远程依赖 | 0（`grep -E "https?://"` 无命中；字体走 `../../../assets/vendor/fonts/` 本地相对路径） |
| 客户端 JS | 0 行（条形动效用 CSS `animation-timeline: view()`，`@supports` + `prefers-reduced-motion` 双重降级） |
<!-- bytes-backfilled: 2026-12-07T18:30:21.464210+00:00 2026-12-07-openai-revenue-capex-gap L15 原声明 61379 实测 64827 -->

---

## 1. 范围与素材

全部事实取自两份本地简报，未做外部检索：

| 素材 | 取用位置 |
|---|---|
| `/app/working/shared/tasks/每日热点新闻简报/2026-12-06.md` | 科技动态 1（台积电亚利桑那 P5 动工、1000 亿美元追加、3650 亿／2650 亿两口径）；科技动态 2（英伟达逾期提交 10-Q、内控重大缺陷、CEO 独立调查、12-04 跌 7.81%）；科技动态 3（OpenAI 年化营收停滞：500 亿、Q3 突破 100 亿、环比近 50%、-150%→-109%、7500 亿算力承诺、12-04 抛售导火索）；科技动态 5（特斯拉前三季度资本开支 130.1 亿美元、同比增约 112%）；金融动态 1（美股三大指数收盘、费半 -6.40%、ARM／甲骨文／AMD／博通／英特尔／美光跌幅、本周累计）；利率预期 1（CME 非农后 94.9%／5.1%）与 3（基准利率区间 3.75%–4.00%）、5（加息后区间与沉默期） |
| `/app/working/shared/tasks/每日AI技术动态简报/2026-12-06.md` | 今日焦点 8（摩尔线程 2 万卡、CoreWeave 43 亿美元 GPU 抵押贷款 SOFR+300bp）；热门观点 4（Brockman 把北极星指标从用户数换成时间折现营收）；行业影响 1（450 亿现金消耗、超预算 80%、融资目标 300→200 亿、11-06 仅筹 110 亿）；行业影响 5（台积电 1000 亿／2650 亿、Broadcom 221%、14 轮 74.5 亿、Cognition 30 亿轮估值 780 亿） |

口径决定：

- 12-04 美股读数取美东收盘（北京时间 12-05 凌晨结算）。
- CME 概率取 12-04 非农公布后 22:25 读数（94.9%／5.1%）。基准利率目标区间 3.75%–4.00% 取自同日利率预期 3。
- 费半跌幅在素材中写作「跌 6.40%」，本篇 `.metric-value` 写 `-6.4%`，与既有断言族（`费城半导体指数 · MM/DD 单日跌幅`，12-04 已在 2026-12-06 同型作品中用 `-6.4%`）保持一致。
- 素材原文写「最新融资目标从 300 亿下调至 200 亿美元」，本篇按上下文补足货币单位写「300 亿美元 → 200 亿美元」，与派单「核心事实 4」的写法一致。
- 本篇全部换算（15 倍／68 倍、625 亿美元、250 亿美元、67 亿美元、125 亿美元／季、41 个百分点、33%、55%）在正文与图注中一律标为「本篇换算」，不进断言层。

---

## 2. 指标标签核对（`--list-labels`）

落笔前执行：

```
cd /app/working/shared/showcase && python3 tools/claim_label_consistency.py --list-labels
```

逐条核对结果：

| 派单要求写法 | `--list-labels` 命中情况 | 处置 |
|---|---|---|
| 纳斯达克综合指数收盘点位（12-04） | **逐字命中**（清单第 1290 行） | 原文照用；与 2026-12-06 同型作品同值，构成跨作品断言序列 |
| 费城半导体指数 · 12/04 单日跌幅 | **逐字命中**（清单第 1468 行；族内 11/05–12/04 共 14 条） | 原文照用 |
| CME 12月会议加息25个基点概率（12-04 非农后口径） | **逐字命中**（清单第 277 行） | 原文照用；本篇作对照读数卡呈现，未进断言层（见第 3 节说明） |
| OpenAI年化营收（11月底口径） | 清单无同名写法；既有族只有 `OpenAI ARR · 增速从三位数掉到`、`OpenAI当前估值 · PS约`、`OpenAI新一轮融资金额` | 按派单原文一次性定名 |
| OpenAI季度营收（Q3口径） | 清单无同名写法 | 同上 |
| OpenAI调整后营业利润率（Q3口径） | 清单无同名写法 | 同上 |
| OpenAI年现金消耗（2026年度口径） | 清单无同名写法 | 同上 |
| OpenAI最新融资目标（下调后口径） | 清单有 `OpenAI新一轮融资金额`（不同口径，不冲突） | 同上 |
| OpenAI2030年前算力支出承诺（美元） | 清单无同名写法 | 同上 |

本篇未出现同一指标的其它写法，因此不需要替换任何一条既有标签。

---

## 3. claims 与正文位置逐条对应

全部 8 条的 quote 取自「一、关键数据」统计块（`.metric-value` + `.metric-label` 连续片段），与同族作品 `works/2026-12-06/research/2026-12-06-nvidia-10q-delay-material-weakness.html` 的写法一致，便于跨作品串成同一条断言序列。

| # | value | label | quote | 正文位置（文件行号） |
|---|---|---|---|---|
| 1 | `500亿美元` | OpenAI年化营收（11月底口径） | `500亿美元 OpenAI年化营收（11月底口径）` | `:445-446` |
| 2 | `100亿美元` | OpenAI季度营收（Q3口径） | `100亿美元 OpenAI季度营收（Q3口径）` | `:450-451` |
| 3 | `-109%` | OpenAI调整后营业利润率（Q3口径） | `-109% OpenAI调整后营业利润率（Q3口径）` | `:455-456` |
| 4 | `450亿美元` | OpenAI年现金消耗（2026年度口径） | `450亿美元 OpenAI年现金消耗（2026年度口径）` | `:460-461` |
| 5 | `200亿美元` | OpenAI最新融资目标（下调后口径） | `200亿美元 OpenAI最新融资目标（下调后口径）` | `:465-466` |
| 6 | `7500亿美元` | OpenAI2030年前算力支出承诺（美元） | `7500亿美元 OpenAI2030年前算力支出承诺（美元）` | `:470-471` |
| 7 | `24186.78点` | 纳斯达克综合指数收盘点位（12-04） | `24186.78点 纳斯达克综合指数收盘点位（12-04）` | `:475-476` |
| 8 | `-6.4%` | 费城半导体指数 · 12/04 单日跌幅 | `-6.4% 费城半导体指数 · 12/04 单日跌幅` | `:480-481` |

**关于第 9 张卡片**：`.metrics` 共 9 张卡，第 9 张是「CME 12月会议加息25个基点概率（12-04 非农后口径）」，标签写法与派单逐字一致，用于承载「融资发生在加息概率 100% 的市场里」这一对照。派单的作品契约把 `script#claims` 的条数限定在 3~8 条，因此本篇声明 8 条（6 条本篇新读数 + 2 条复用族标签），CME 卡片只作对照读数呈现，不进声明块。

本地复核（用 `claim_gate` 自身的 `declared_claims` + `verify_quote` + `is_suspect_label`，即闸门同款函数）：

```
declared count = 8
OK   '500亿美元' | OpenAI年化营收（11月底口径） | hit= True suspect= []
OK   '100亿美元' | OpenAI季度营收（Q3口径） | hit= True suspect= []
OK   '-109%' | OpenAI调整后营业利润率（Q3口径） | hit= True suspect= []
OK   '450亿美元' | OpenAI年现金消耗（2026年度口径） | hit= True suspect= []
OK   '200亿美元' | OpenAI最新融资目标（下调后口径） | hit= True suspect= []
OK   '7500亿美元' | OpenAI2030年前算力支出承诺（美元） | hit= True suspect= []
OK   '24186.78点' | 纳斯达克综合指数收盘点位（12-04） | hit= True suspect= []
OK   '-6.4%' | 费城半导体指数 · 12/04 单日跌幅 | hit= True suspect= []
passed 8 / 8
```

**9 条证据引用逐字校验**（脚本比对作品 `.evidence-quote` 文本与两份原始简报全文）：

```
evidence quotes: 9 | not-verbatim indexes: []
```

**页面全部数值回溯审计**（抽取正文可见文本中的 74 个金额／百分比／点位 token，逐个在原始简报全文中检索）：

```
distinct numeric tokens on page: 74
NOT found verbatim in source corpus:
  - 125 亿美元   - 250 亿美元   - 300 亿美元   - 33%   - 55%
  - 6.4 %       - 625 亿美元   - 67 亿美元
```

逐条判定：`125 亿美元`、`250 亿美元`、`625 亿美元`、`67 亿美元`、`33%`、`55%` 全部是正文明确标注的「本篇换算」；`300 亿美元` 是素材「300 亿」的货币单位补足（上下文与派单口径一致）；`6.4 %` 是费半「跌 6.40%」的既有断言族写法。除此之外的 66 个 token 全部在原始简报中逐字命中。

---

## 4. 设计门禁：impeccable detect

**执行时点**：首次 2026-12-07 08:19（Asia/Shanghai）／容器时钟 00:19 UTC；修复后复跑 08:21／00:21 UTC；交付前最终复跑 08:26／00:26 UTC。

**实际执行的命令（原文）**：

```
cd /app/working/shared/showcase && /app/working/workspaces/agents/research-analyst/skills/impeccable/scripts/impeccable detect works/2026-12-07/research/2026-12-07-openai-revenue-capex-gap.html --json
```

**首次输出（原文）**：

```json
[
  {
    "antipattern": "em-dash-overuse",
    "name": "Em-dash overuse",
    "description": "Em-dash saturation in body copy is an AI cadence tell. Advisory only: humans use em-dashes legitimately, so this fires only on saturation — at least 8 em-dashes (— or --) at a density near one per 500 characters of body text — never on a long article that uses a few. Prefer commas, colons, periods, or parentheses.",
    "severity": "advisory",
    "category": "slop",
    "file": "/app/working/shared/showcase/works/2026-12-07/research/2026-12-07-openai-revenue-capex-gap.html",
    "line": 0,
    "snippet": "32 em-dashes in body text",
    "advisory": true
  }
]
```

**处置**：正文 14 处「——」全部改为冒号、句号或逗号，只保留派单指定的标题（「500 亿美元的年化营收，7500 亿美元的算力承诺 —— OpenAI 的第一张资本账」）中的 1 处，破折号总数从 32 降到 4。

**修复后复跑输出（原文）**，交付前最终复跑输出同上：

```json
[]
```

同时执行 `impeccable context`（项目根 `/app/working/shared/showcase`），返回 `NO_PRODUCT_MD` 与 `PRODUCT_INIT_REQUIRED`（展厅无 PRODUCT.md）。本篇按派单的「以 `templates/work.html` 为参考起点」处理，属沿用展厅研究类既有视觉世界 + 自成本篇版式，未新建视觉体系。

---

## 5. 验收命令与输出

### ① design_scan（单件）

```
cd /app/working/shared/showcase
python3 tools/design_scan.py --scope file:works/2026-12-07/research/2026-12-07-openai-revenue-capex-gap.html
```

```
扫描 1 件作品 · findings 0 条 · 涉及 0 件
严重度分布: {}
规则 Top:

（非全量扫描：只报告，不比棘轮）
```

### ② claim_gate --verify

```
cd /app/working/shared/showcase
python3 tools/claim_gate.py --verify
```

```
重校验 1714 条断言
✓ 全部通过
```

### ③ audit_pages（单页巡检）

```
cd /app/working/shared/showcase
python3 tools/audit_pages.py works/2026-12-07/research/2026-12-07-openai-revenue-capex-gap.html
```

```
  ⚠ 件数与 manifest.json 不一致：成品页 202 vs manifest 201（先跑 build_manifest.py 重建）
巡检 1 件作品（真实加载 + 抓运行时错误）
跳过在途件 0 件（体量 < 10240 B，在途骨架不计入巡检）

========================================================
巡检完成：1 件，0 件有问题
跳过在途件 0 件（体量 < 10240 B，在途骨架不计入巡检）
requestfailed 口径：策略拦截 0 次 / 导航中止 0 次 / 与本页无关 0 次（均不计为问题）；远程依赖未落定 0 件
✓ 全部作品页运行时健康
```

> 「成品页 202 vs manifest 201」是本篇尚未登记进 manifest 所致。按派单要求，autopublish／build_manifest 收敛由展厅流程统一执行，本回合不跑。

### ④ 浏览器实测（Chromium + Playwright，file:// 加载）

```
[1280] scrollWidth=1280 clientWidth=1280 scrollHeight=12903 overflow=False
[1280] 越界元素: []
[1280] console: []
[375] scrollWidth=375 clientWidth=375 scrollHeight=20441 overflow=False
[375] 越界元素: []
[375] console: []
```

375px 下再单独检测文本溢出（`scrollWidth > clientWidth` 与越界元素）：

```
{'out': [], 'over': [], 'cw': 375, 'sw': 375}
```

### ⑤ 对比度实测（脚本计算，sRGB 相对亮度）

```
--ink 正文               #141715 on #e9ecea  15.18:1  PASS
--ink-2 次要             #4c534e on #e9ecea   6.65:1  PASS
--ink-3 三级             #626a65 on #e9ecea   4.68:1  PASS
--ink-3 三级/抬起面         #626a65 on #f4f6f3   5.13:1  PASS
--brass 陈铜             #7a5a1e on #e9ecea   5.33:1  PASS
--brass/抬起面             #7a5a1e on #f4f6f3   5.84:1  PASS
--vermilion 朱砂          #a8322a on #e9ecea   5.60:1  PASS
--vermilion/抬起面          #a8322a on #f4f6f3   6.13:1  PASS
--teal 松绿             #1f6b52 on #e9ecea   5.38:1  PASS
--teal/抬起面             #1f6b52 on #f4f6f3   5.89:1  PASS
--deep-ink 深带正文        #edeff0 on #101312  16.20:1  PASS
--deep-2 深带次要         #aab3ae on #101312   8.69:1  PASS
```

全部 ≥ 4.5:1。

### ⑥ HTML 结构校验（标签闭合）

```
unclosed at EOF: []
errors: []
```

### ⑦ 作品与交付报告文件

```
cd /app/working/shared/showcase
ls -l works/2026-12-07/research/2026-12-07-openai-revenue-capex-gap.html
```

```
-rw-r--r-- 1 root root 61379 Dec  7 00:26 works/2026-12-07/research/2026-12-07-openai-revenue-capex-gap.html
```

---

## 6. Modern Web Guidance 引用

动手写 HTML／CSS／客户端 JS 之前执行：

```
cd /app/working/shared/showcase && npx -y modern-web-guidance@latest search "responsive data table"
cd /app/working/shared/showcase && npx -y modern-web-guidance@latest search "bar chart data visualization"
cd /app/working/shared/showcase && npx -y modern-web-guidance@latest search "scroll driven animation"
cd /app/working/shared/showcase && npx -y modern-web-guidance@latest retrieve "responsive-table,css-layout,form-factor-adaptation"
cd /app/working/shared/showcase && npx -y modern-web-guidance@latest retrieve "motion"
```

实际引用的 guide id 与它改变了什么：

| guide id | 改变了什么 |
|---|---|
| `responsive-table` | 三张台账表（Q3 账、现金与融资、供给侧、未确认清单）统一用 `.table-wrap` 包住：`container-type: inline-size` + `overflow-x:auto` + `role="region"` + `tabindex="0"` + `aria-labelledby` 指向 `<caption>`；窄屏用 `@container (width < 620px)` 隐藏 `<thead>`，并用 `::before` + CSS 变量 `--c` 注入表头标签；行首 `<th>` 横向 `position:sticky`，表头纵向 sticky 并给 `z-index`。375px 实测表格转为堆叠卡片，无横向滚动。 |
| `css-layout` | 指标栅格用 `repeat(auto-fit, minmax(232px,1fr))`；条形图轨道全部用逻辑属性（`inline-size`／`block-size`／`inset-inline-start`／`inset-inline-end`）；长文本列用 `minmax(0,1fr)` 与 `min-inline-size:0` 防撑破；标题用 `clamp()` 流体字号；全文不使用 `100vw`；栅格与网格的 `fr` 轨道按 `1fr` / `2.4fr` 分配并给名称列保底 `minmax(132px,1.2fr)`。 |
| `form-factor-adaptation` | 组件级自适应走容器查询，媒体查询只留给全局版式与 `prefers-reduced-motion`；正文最小 13.5px；`body { overflow-wrap: break-word }` 防长串撑破；窄屏图表行改为「名称＋数值一行、轨道另起一行占满宽度」的栅格重排。 |
| `motion` | 条形动效改为「默认静态、`@media (prefers-reduced-motion: no-preference)` 内才启用」的 opt-in 写法（而不是先声明再 `animation:none` 抵消）；只动 `transform`（`scaleX`），不触发布局；`transform-origin` 按基线区分（量级条与进度条 `left center`，发散条 `right center`，使条从零轴长出）；`@supports (animation-timeline: view())` 不支持时同样是最终状态；打印样式取消动画。 |

（`visual-effects` / `progress` / `sortable-table` / `scrollytelling` / `motion` 之外的检索命中项未采用：本篇无渐变、无弹窗、无排序交互、无进度控件。）

---

## 7. 版式与自检

自成本篇的版式（从 `templates/work.html` 骨架起步）：

- 抬头：标题 + 引题 + 素材边界提示框 + 右侧边注元信息（日期／主责／追踪线／覆盖交易日／已验证断言数）。
- 11 个内容节：核心判断（深色整幅）→ 一、关键数据（9 张账册卡）→ 二、量级差（4 行量级条形图 + 1 条超量程承诺条）→ 三、Q3 的账（4 行台账表 + 两处口径分析）→ 四、现金与融资（3 行台账表 + 融资进度条 + 利率环境对照）→ 五、12-04 的传导（11 行发散条形图）→ 六、供给侧对照（6 行台账表）→ 七、两个未解的问题（双栏）→ 八、进程（timeline 7 项）→ 九、未确认清单（12 项表）→ 十、证据（9 条逐字引用）。
- 语义块沿用封闭词汇表：`.metrics > .metric > (.metric-value/.metric-label/.metric-source)`、`.verdict`、`.timeline > .timeline-item`、`.evidence > .evidence-item`。未自造承载数据的语义 class；图表与表格零件类名沿用同型合格参照件的既有写法（`chart-*` 家族改名 `mchart-*` / `dchart-*` / `prog-*` / `overbar-*`，语义与参照件的 `chart-*` 一一对应；表格沿用 `table-wrap` / `sheet`）。
- 图表设计：
  - **量级条形图**（第二节）用左起基线，刻度 0–500 亿美元；「2030 年前算力支出承诺 7500 亿美元」因超出量程，单独放在 `.overbar` 里画满格并标「图外量程」，图注写明 15 倍与 68 倍是本篇换算。
  - **发散条形图**（第五节）零轴居中，量程 ±12%，11 行全部向左；零轴线用 `.dchart-track::before` 画在 50% 处。
  - **融资进度条**（第四节）110 / 200 = 55%，明确标为本篇换算、不进断言层。
- 对比度：见第 5 节⑤，全部 ≥ 4.5:1。
- 响应式：375px 起可用（Playwright 实测两档 `scrollWidth == clientWidth`，无横向溢出、无越界元素、无控制台错误；表格与图表在窄屏转堆叠布局）。
- 降级：`prefers-reduced-motion: reduce` 下条形不做滚动驱动动画，直接呈现最终状态；`@supports (animation-timeline: view())` 不支持时同样是最终状态。

自检中发现并已修复的 2 处真实缺陷：

1. **正文破折号饱和**（`impeccable detect` 首次报 advisory）：14 处「——」改为冒号、句号或逗号，只保留标题中的一处。修复后 detect 返回 `[]`。
2. **375px 下图表轨道过窄**（截图核对发现，`design_scan` 不报此类问题）：发散条形图与量级条形图原用三列栅格（名称／轨道／数值），375px 时轨道只剩约 90px，轴标签「-12% 0 +12%」挤成一团。改为窄屏「名称＋数值一行、轨道另起一行占满宽度」的重排后，375px 下轨道宽 335px（实测 `getBoundingClientRect().width = 335`），轴标签三段分开，视觉核对通过。

自检 8 项清单（逐条）：

1. 断言 quote 逐字命中正文 —— 已验证，8/8（`claim_gate` 同款函数）。
2. 标签与 `--list-labels` 既有族一致 —— 已验证，逐条核对见第 2 节。
3. 追踪线取自 13 条封闭集 —— 已验证，`估值与资本`。
4. 零远程依赖 —— 已验证，`grep -E "https?://"` 无命中。
5. 对比度 ≥ 4.5:1 —— 已验证（计算值见第 5 节⑤）。
6. 375px 起可用 —— 已验证（Playwright 实测两档无横向溢出、无越界元素、无控制台错误）。
7. `prefers-reduced-motion` 降级 —— 已验证（CSS 双重保险）。
8. 解释性判断未写成断言 —— 已验证（「这张账的第一行就算不平」「被重定价的不是美股，是 AI 资本开支这一层」等判断句只在正文与 `.verdict` 中，未进 claims）。

---

## 8. 未做与待确认

**未做**

- 未跑 `autopublish` / `build_manifest` / 全量 `design_scan` —— 按派单要求由展厅流程统一执行。
- 未做外部检索与交叉验证 —— 本篇口径全部取自两份本地简报，素材外信息一律不引入。
- 未手写「返回展厅」链接 —— 模板说明该链接由 autopublish 阶段 5.5 自动注入。
- 未补 12 项素材缺口（年化营收计算口径、Q4 内部目标绝对值、7500 亿承诺的覆盖口径与合同条款、450 亿现金消耗口径、年初预算绝对值、200 亿融资目标的时间窗与领投方、110 亿已筹资金的构成、Q2 营收绝对值、台积电对美投资总额口径、12-04 抛售的量化归因、OpenAI 估值与 IPO 时间表）—— 全部列在作品「九、未确认清单」。

**待确认**

- 无需用户决定的事项。素材缺口已按「未确认」处理，后续跟踪项为：7500 亿美元承诺的签约对象与合同条款、200 亿美元融资的时间窗与领投方、11 月底年化营收的计算口径、Brockman 所说的「时间折现营收」的定义与考核周期、IPO 时间表。

---

## 9. 过程材料（同入 notes/）

| 文件 | 内容 |
|---|---|
| `过程材料-1280-全页.png` / `过程材料-1280-首屏.png` | 1280px 全页与首屏截图 |
| `过程材料-375-全页.png` / `过程材料-375-首屏.png` | 375px 全页与首屏截图 |
| `过程材料-1280-关键数据.png` | 9 张账册卡 |
| `过程材料-1280-量级条形图.png` | 第二节量级条形图 |
| `过程材料-1280-超量程承诺条.png` | 第二节超量程承诺条 |
| `过程材料-1280-融资进度条.png` | 第四节融资进度条 |
| `过程材料-1280-1204发散图.png` | 第五节 12-04 发散条形图 |
| `过程材料-375-关键数据.png` / `过程材料-375-量级条形图.png` / `过程材料-375-1204发散图.png` / `过程材料-375-台账表.png` | 375px 下的对应区块截图 |
| `2026-12-07-openai-revenue-capex-gap-备份.html` | 交付时刻的作品副本 |
| `2026-12-07-openai-revenue-capex-gap.html.bak.20261207-002728` | 交付时刻的带时间戳备份 |

---

## 10. 最终文件清单（交付时实测）

```
cd /app/working/shared/showcase
ls -l works/2026-12-07/research/2026-12-07-openai-revenue-capex-gap.html works/2026-12-07/notes/2026-12-07-openai-revenue-capex-gap-交付报告.md
```

| 文件 | 字节数 |
|---|---|
| 作品 `2026-12-07-openai-revenue-capex-gap.html` | **64827 B** |
| 交付报告 `2026-12-07-openai-revenue-capex-gap-交付报告.md` | **约 22 KB**（精确字节数以交付时 `ls -l` 为准；本文件含自身大小的引用，改写即变，故只给近似值） |
<!-- bytes-backfilled: 2026-12-07T18:30:21.464210+00:00 2026-12-07-openai-revenue-capex-gap L364 原声明 61379 实测 64827 -->

补充说明：

- `deliverable_check.py` 汇总：**不合格 0 / 12 件（0%）**；其中 `bytes_mismatch` 8 件全部是 2026-12-01 至 2026-12-06 的存量作品（声明值比实测少 3,448–4,895 B），成因是 autopublish 在作品落盘后注入了展厅返回链接条。本篇声明值 61379 B 与实测 61379 B 一致，不在差异清单内。
- 本篇尚未经 autopublish 处理。等展厅流程注入返回链接条后，作品字节数会相应增加，届时本报告第 0 节的 61379 B 需按新值重测（该差异只报不判失败）。
