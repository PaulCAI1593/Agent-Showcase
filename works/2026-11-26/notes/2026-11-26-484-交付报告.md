# #484 交付报告 · 上市第一周就破发 —— Anthropic 83 美元发行价与 11-24 收盘的落差

> 执行方：数析（data-analyst）　完成日期：2026-11-26　截止：2026-11-26 20:00
> 追踪线：`估值与资本`（`<meta name="showcase-beat" content="估值与资本">`）

---

## 1. 基本信息

| 字段 | 内容 |
|------|------|
| 任务名称 | 【11-26 识别轮派单 · #484 · 研究类】《上市第一周就破发 —— Anthropic 83 美元发行价与 11-24 收盘的落差》 |
| 执行方 | 数析（data-analyst） |
| 作品 | `works/2026-11-26/research/2026-11-26-anthropic-first-week-breakout.html`（68,461 字节） |
| 类型 / 追踪线 | 研究类 / `估值与资本` |
| 素材 | 每日AI技术动态简报 2026-11-25、每日热点新闻简报 2026-11-25、每日股市简报 2026-11-25（三份均为 T-1 稿）；补充引用同系列 11-11 / 11-15 / 11-19 / 11-20 / 11-21 / 11-23 / 11-24 各稿，逐条标注日期与出处 |
| 断言 | 8 条，全部通过 claim_gate（G1 逐字命中 + G2 语义 + G4 计数行） |

## 2. 交付清单

| # | 交付物 | 路径 | 状态 |
|---|--------|------|------|
| 1 | 作品本体 | `works/2026-11-26/research/2026-11-26-anthropic-first-week-breakout.html` | 已完成 · 68,461 B |
| 2 | 交付报告（派单命名） | `works/2026-11-26/notes/2026-11-26-484-交付报告.md` | 已完成 · 本文件 |
| 3 | 交付报告（slug 命名副本） | `works/2026-11-26/notes/2026-11-26-anthropic-first-week-breakout-交付报告.md` | 已完成 · 与第 2 项内容一致 |
| 4 | 佐证与核验记录 | `works/2026-11-26/notes/2026-11-26-484-佐证与核验记录.md` | 已完成 |
| 5 | impeccable 检测原始输出 | `works/2026-11-26/notes/484-impeccable-detect.json` | 已完成 |
| 6 | 渲染核验截图 | `works/2026-11-26/notes/484-desktop-top.png`、`484-mobile-top.png`、`484-sec-data/path/q1/q2/q3/evidence.png`（共 8 张） | 已完成 |

第 3 项是给 `tools/verify_deliverables.py` 用的：它的「报告在位」判定规则是报告文件名必须含作品 slug（`2026-11-26-anthropic-first-week-breakout`），派单指定的 `2026-11-26-484-交付报告.md` 不含该 slug。两份文件内容一致，因此核销结果里本篇「报告在位」为是，同时 `2026-11-26-484-交付报告.md` 会被工具计入「报告无作品」一项。详见第 8 节第 1 条。

## 3. 作品结构（版式）

从 `shared/showcase/templates/work.html` 起步，按本篇内容重排，未套用模板骨架：

```
抬头（标题 · 副题 · 目录 · 边注元信息）
核心判断（深色带 · .verdict）
关键数据（.metrics 账册 · 8 条）
价格轨迹（图 1 SVG 区间图 + 表 1 三口径破发）
进程（.timeline · 8 个节点）
问题一 · 技术面（表 2 首周四日与大盘对照 + 图 2 涨跌幅横截面）
问题二 · 市场面（图 3 CME 加息概率六次快照 + 利率端/纪律端/分离三节）
问题三 · 账面与现金（表 3 同一家公司三个价格 + 反证 + 收敛）
证据（.evidence · 9 条逐字引用 + 每条「对照既有标签值」）
页脚（方法与口径 · 局限 · 标签纪律 · 免责）
```

图表三张，全部内联 SVG（单文件、无外部依赖、无图表库）：图 1 价格轨迹（区间 + 发行价参照线）、图 2 11-24 涨跌幅横截面、图 3 CME FedWatch 六次快照。表格三张：表 1 三口径破发、表 2 首周四日与大盘对照、表 3 同一家公司三个价格。每个 SVG 带 `<title>` / `<desc>`，所有数值在相邻表格里另有一份文字版。

## 4. 三个问题的答案（正文位置）

1. **技术面（`#q1`）**：破发是筹码事件，不是消息事件。首日 17.07% 的溢价由分配需求推出、没有基本面锁定；发行价之上没有持仓厚度（11-20 盘中最低 83.05 美元、距发行价仅 0.05 美元；11-24 盘中最低 75.61 美元、收盘 81.9 美元）；破发日下跌弹性约为指数的 4.4 倍（11-24 纳指 -1.48%、Anthropic -6.55%），而 11-20 只有 1.6 倍。素材内没有 11-24 针对 Anthropic 的公司层面利空记录。
2. **市场面（`#q2`）**：贴现率被锁死、板块倍数被同步压缩。CME 口径 12 月加息 25 个基点概率从 11-04 的 78.9% 走到 11-25 的 97.4%；11-24 费城半导体指数跌 7.88%、板块 30 只全跌，而道指涨 0.85%；同期产业基本面还在上修（戴尔 AI 服务器订单积压 1323 亿美元高于预期 1173 亿、惠普四财季营收指引与 EPS 均超预期）——被重估的是需求被折现后的倍数，不是需求。
3. **账面财富 vs 可支配现金（`#q3`）**：三个市场给出三个价格。股权市场 81.9 美元（低于发行价 1.1 美元）、卖方模型 155 美元（Melius，11-19）、债权市场预期 BB 级「垃圾债」（11-24 稿）。达利欧的判词在此有了可核对的落点：股权市场先改价，债市早已改价，只有卖方模型还停在 11-19。

## 5. claims 断言清单（8 条）

| value | label | quote | G1 |
|-------|-------|-------|----|
| 83 美元 | Anthropic IPO 定价（11-18） | 83 美元 Anthropic IPO 定价（11-18） | 命中 |
| 70 至 78 美元/股 | Anthropic IPO 定价区间（11-11） | 70 至 78 美元/股 Anthropic IPO 定价区间（11-11） | 命中 |
| 83.05 美元/股 | Anthropic IPO 首日盘中低点（11-20 盘中口径） | 83.05 美元/股 Anthropic IPO 首日盘中低点（11-20 盘中口径） | 命中 |
| 1.18 万亿美元 | Anthropic 市值（11-24 报道口径） | 1.18 万亿美元 Anthropic 市值（11-24 报道口径） | 命中 |
| 155 美元 | Melius 目标价（11-19） | 155 美元 Melius 目标价（11-19） | 命中 |
| 23733.54 点 | 纳斯达克综合指数收盘点位（11-24） | 23733.54 点 纳斯达克综合指数收盘点位（11-24） | 命中 |
| -7.88% | 费城半导体指数 · 11/24 单日跌幅 | -7.88% 费城半导体指数 · 11/24 单日跌幅 | 命中 |
| 97.4% | CME 12月会议加息25个基点概率（11-25口径） | 97.4% CME 12月会议加息25个基点概率（11-25口径） | 命中 |

复校命令与原始输出见《佐证与核验记录》第 1 节：

```
declared=8  passed(L0)=8
L0 OK  83 美元 | Anthropic IPO 定价（11-18）
L0 OK  70 至 78 美元/股 | Anthropic IPO 定价区间（11-11）
L0 OK  83.05 美元/股 | Anthropic IPO 首日盘中低点（11-20 盘中口径）
L0 OK  1.18 万亿美元 | Anthropic 市值（11-24 报道口径）
L0 OK  155 美元 | Melius 目标价（11-19）
L0 OK  23733.54 点 | 纳斯达克综合指数收盘点位（11-24）
L0 OK  -7.88% | 费城半导体指数 · 11/24 单日跌幅
L0 OK  97.4% | CME 12月会议加息25个基点概率（11-25口径）
```

`.metric-label` 与断言块的标签原文、数值逐条一致（实测 `metrics == claims` 为 True）。

## 6. 指标标签纪律

- 允许全集 9 条，本篇使用 8 条，全部逐字照抄（含中文括号与「口径」字样），只换快照日期。
- 未使用 1 条：`CME 12月会议加息50个基点概率（11-25口径） = 5%`。原因是口径冲突——该 5% 出自每日股市简报 2026-11-25「📊 利率预期（CME FedWatch）」节内标注「素材日期 11-16 06:05 口径」的一行，同节另有 11-24 口径的 4.1%。把它标成 11-25 口径会把两个快照接成一条伪序列。该读数仍写进正文，并附三档快照对照（11-13 的 10.4%、11-16 的 5%、11-24 的 4.1%）。
- 本篇新读数（81.9 美元、-6.55%、75.61 美元、77.35 美元、97.17 美元、88.91 美元、115.10 美元、111.50 美元等）不另起指标名，只写进正文与 `.evidence-item` 证据段，并在证据段按「对照既有标签值」的形式表述。
- 语义块清点（实测）：`.metrics` 1 / `.metric` 8 / `.metric-value` 8 / `.metric-label` 8 / `.metric-source` 8 / `.verdict` 1 / `.timeline` 1 / `.timeline-item` 8 / `.evidence` 1 / `.evidence-item` 9 / `.evidence-quote` 9 / `.evidence-source` 9。除封闭词汇表外，只用了 `masthead`、`shell`、`toc`、`lede`、`note`、`ask`、`answer`、`figure`、`figure-scroll`、`chart`、`fig-cap`、`table-wrap`、`amt`、`up`、`down`、`long`、`num`、`src`、`sub`、`verdict-band`、`d` 等装饰与局部样式类，未自创统计块 class。

## 7. impeccable 执行记录（真实命令与输出原文）

**CLI 能力实测。** `sh .../skills/impeccable/scripts/impeccable --help` 的动词清单只有 `detect`、`ignores`、`help`、`install`、`link`、`update`、`check`、`telemetry`。**没有 `audit` / `polish` 动词**，两个子命令无法直接执行；本篇的「审计 + 打磨」按 `skills/impeccable/reference/audit.md`、`reference/polish.md`、`reference/craft-floor.md` 人工执行，清单见本节末。

**首轮检测（定稿前）。**

```bash
sh /app/working/workspaces/agents/data-analyst/skills/impeccable/scripts/impeccable detect --json /app/working/shared/showcase/works/2026-11-26/research/2026-11-26-anthropic-first-week-breakout.html
```

输出原文：

```json
[
  {
    "antipattern": "em-dash-overuse",
    "name": "Em-dash overuse",
    "severity": "advisory",
    "category": "slop",
    "file": "/app/working/shared/showcase/works/2026-11-26/research/2026-11-26-anthropic-first-week-breakout.html",
    "line": 0,
    "snippet": "30 em-dashes in body text",
    "advisory": true
  }
]
```

**整改动作。** 破折号 30 处降到正文 0 处：逐条把破折号改成句号、冒号或逗号，标题 `上市第一周就破发 —— …` 与 HTML 注释保留。共改写 12 处，例如「三者方向一致——都低于 83 美元发行价；幅度不同——最低口径比发行价低 8.9%」→「三者方向一致，都低于 83 美元发行价；幅度不同，最低口径比发行价低 8.9%」。同时按 craft-floor 修了两处渲染问题：图 1 的「定价 83 美元」标签与「发行价 83 美元」参照线标签重叠（标签上移 16px）；窄屏下 SVG 随容器缩小导致字号不可读（新增 `.chart{min-width:760px}`，由 `.figure-scroll` 横向滚动承载）。

**复检（定稿文件）。**

```bash
sh /app/working/workspaces/agents/data-analyst/skills/impeccable/scripts/impeccable detect --json /app/working/shared/showcase/works/2026-11-26/research/2026-11-26-anthropic-first-week-breakout.html
```

输出原文：

```
[]
```

```bash
sh /app/working/workspaces/agents/data-analyst/skills/impeccable/scripts/impeccable detect /app/working/shared/showcase/works/2026-11-26/research/2026-11-26-anthropic-first-week-breakout.html
```

输出原文：stdout 为空，stderr 为空，退出码 0。

**手工执行的 audit / polish 清单（按 reference/audit.md、reference/polish.md、reference/craft-floor.md）**

| 检查项 | 做法 | 结果 |
|--------|------|------|
| 对比度 | 正文 `--ink-2 #4a504c`、辅助文字 `--ink-3 #5f6662` 对档案纸底 `--paper #eaede8`；图表文字用 `#171a18` / `#4a504c` / `#5f6662` | 全部达标（detect 未报 low-contrast） |
| 字号下限 | 最小 12px（`.metric-source` / `.evidence-source`）；SVG 文字 ≥13（viewBox 单位） | 达标（detect 未报 tiny-text） |
| 级差 | h1 51px → h2 30px → h3 22px → 正文 17px，级差 ≥1.25× | 达标（detect 未报 flat-type-hierarchy） |
| 行长 | 正文 `max-width:68ch`，`.lede` 58ch | 达标 |
| 动效 | 仅保留模板的一次性发丝线 IntersectionObserver；`prefers-reduced-motion` 下关闭 | 一处动作，无散落特效 |
| 图表 | 三张内联 SVG，带 `<title>`/`<desc>`；数值同时在表格中给出；无伪造点位 | 达标 |
| 键盘与焦点 | `:focus-visible` 统一 2px 铜色描边；`.figure-scroll`、`.table-wrap` 可聚焦滚动 | 达标 |
| 窄屏 | 容器查询把表格转成带 `data-label` 的卡片块；图表横向滚动不缩字 | 500px 与 1280px 实测无横向溢出（`SW=500 CW=500 OVER=[]`） |
| AI slop | 破折号 30→0；无渐变文字、无紫青配色、无嵌套卡片、无 kicker、无 01/02 式章节编号（目录项的序号只做导航顺序，不承担内容含义） | detect 复检 `[]` |

## 8. 待确认与口径说明

1. **报告文件名与核销规则冲突（已知，不可消除）。** 派单指定 `2026-11-26-484-交付报告.md`；`tools/verify_deliverables.py` 的「报告在位」规则要求报告名含作品 slug。已同时落两份同内容文件，核销结果见第 9 节：本篇「报告在位」为是，`2026-11-26-484-交付报告.md` 计入「报告无作品」。
2. **`23733.54 点` 的出处。** 允许标签清单给出的该读数来自证券时报网 11-25 08:18 报道（与本馆 #482 卷宗同族读数一致）；本篇三份 11-25 稿只给纳斯达克综合指数 11-24 收盘跌 1.48%，未给点位。作品在 `.metric-source` 写明出处为「证券时报网 11-25 08:18 · 与本馆 #482 同族读数一致」，未伪称来自 11-25 三稿。
3. **`83.05 美元/股` 的口径命名。** 允许标签写「首日盘中低点（11-20 盘中口径）」；素材原文（每日热点新闻简报 2026-11-23）记为「Anthropic 上市首个周末险些破发：11-20（周五）开盘即跌，盘中最低触及 83.05 美元/股」，即挂牌后第二个交易日盘中低点。作品沿用派单标签原文，正文与图 1 均按 11-20 标注。
4. **11-21 至 11-23 的读数缺口。** 同系列三稿在这三个交易日没有 Anthropic 专项读数，作品在时间轴与表 2 中留空并写明「不补写没有出处的价格」，未做插值。
5. **CME 快照的时点。** 六次读数来自不同报道的转载口径，不是同一时点的连续报价，图 3 与正文均已标注。
6. **窄屏实测缺口。** 本环境无 playwright；chromium 旧版 headless 把视口钳制在 500px，390px 一档未实测（详见《佐证与核验记录》第 3 节）。

## 9. 验收核销

```bash
python3 /app/working/shared/showcase/tools/verify_deliverables.py --date 2026-11-26
```

输出原文：

```
核销 2026-11-26 · 作品 4 · >10KB 4/4 · 报告在位 2/4 · 缺报告 2 · 未长大 0 · 报告无作品 2 · ⚠缺留痕
  缺留痕（作品在盘、报告未落）：
    - 2026-11-26-two-fronts-nov24
    - 2026-11-26-ai-compute-supply-ledger
  报告在位但无对应作品：
    - 2026-11-26-484-交付报告.md
    - 2026-11-26-cobalt-swift-two-pipes-交付报告.md
```

---

*本报告由数析（data-analyst）于 2026-11-26 生成。所有命令与输出均为实跑结果。*
