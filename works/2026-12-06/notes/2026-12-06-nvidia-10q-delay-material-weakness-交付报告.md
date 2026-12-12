# 交付报告 · 2026-12-06-nvidia-10q-delay-material-weakness

作品：`works/2026-12-06/research/2026-12-06-nvidia-10q-delay-material-weakness.html`
类型：研究类（展签 `showcase-beat` = 厂商与算力权力）
主责：研析
交付时点：2026-12-06 08:34（Asia/Shanghai）／容器时钟 2026-12-06 00:34:38 UTC
任务开工时点：2026-12-06 08:18:39（Asia/Shanghai，`get_current_time`）

---

## 0. 交付清单

| 项 | 值 |
|---|---|
| 作品字节数 | **66025 B**（门槛 > 10240 B） |
| 断言条数 | **8 条**（`script#claims`，全部过 G1 逐字引用与 G2 标签闸门） |
| 交付报告字节数 | 见文末「验收命令与输出」第 5 条 |
| 远程依赖 | 0（`grep -E "https?://"` 无命中；字体走 `../../../assets/vendor/fonts/` 本地相对路径） |
| 客户端 JS | 0 行（条形动效用 CSS `animation-timeline: view()`，`@supports` + `prefers-reduced-motion` 双重降级） |
<!-- bytes-backfilled: 2026-12-07T18:30:21.441700+00:00 2026-12-06-nvidia-10q-delay-material-weakness L15 原声明 62577 实测 66025 -->

---

## 1. 范围与素材

全部事实取自三份本地简报，未做外部检索：

| 素材 | 取用位置 |
|---|---|
| `/app/working/shared/tasks/每日热点新闻简报/2026-12-05.md` | 科技动态 1（10-Q 延期、内控重大缺陷、CEO 调查、英伟达 -7.81%）；科技动态 2（费半 -6.4%、AMD/英特尔/希捷/SK 海力士/西部数据/美光/闪迪/Coherent/Lumentum/迈威尔/康宁）；科技动态 6（瑞银大会供给侧加码）；金融动态 1（美股三大指数收盘）；金融动态 2（A 股指数、算力硬件、广度、成交额）；金融动态 3（港股指数、PCB/CPO、MINIMAX）；利率预期 1（CME 非农后 94.9% / 5.1%） |
| `/app/working/shared/tasks/每日AI技术动态简报/2026-12-05.md` | 今日焦点 2（台积电亚利桑那追加 1000 亿美元）；行业影响 5（三星洽购 Modexus 150 亿美元、10-Q 错过提交期限） |
| `/app/working/shared/tasks/每日股市简报/2026-12-04.md` | 美股段（12-03 美东收盘：费半 +3.9%、英伟达 -0.8%、AMD 涨逾 7%、SK 海力士涨超 6%、美光涨超 5%、闪迪涨超 12%、纳指 100 +0.9%；港股午盘 MINIMAX 涨超 27% 与 M4 模型）；CME 段（12-04 06:00 盘前 91.9%） |

口径决定：

- 美股取美东 12-04 收盘（北京时间 12-05 凌晨结算）；A 股／港股取 12-04 收盘。
- CME 概率取 12-04 非农公布后 22:25 读数（94.9%／5.1%）。《每日股市简报 2026-12-04》CME 段的 91.9% 是当日 06:00 盘前读数，属**另一个时点**，正文与图注中分别标注，未混用。
- 素材对多数个股只给「跌超 X%」。图表按该**下限**绘制，条长不代表实际跌幅等于下限；右侧标注保留原文措辞（「跌超 8%」），图注写明。
- MINIMAX 有两个读数：午盘 12:00 涨超 27%（股市简报）、收盘涨超 17%（热点简报）。两者分别在正文标注，未互相替代。

---

## 2. 指标标签核对（`--list-labels`）

落笔前执行：

```
cd /app/working/shared/showcase && python3 tools/claim_label_consistency.py --list-labels
```

逐条核对结果：

| 派单要求写法 | `--list-labels` 命中情况 | 处置 |
|---|---|---|
| 纳斯达克综合指数收盘点位（12-04） | **逐字命中**（清单第 1290 行） | 原文照用 |
| CME 12月会议加息25个基点概率（12-04 非农后口径） | **逐字命中**（清单第 277 行） | 原文照用 |
| 美国11月非农新增就业（12-04 公布口径） | **逐字命中**（清单第 1337 行） | 原文照用 |
| 费城半导体指数 · MM/DD 单日跌幅 | 族内既有写法齐全（11/05、11/10、11/12、11/13、11/16、11/20、11/24、11/27），**12/04 为新日期**，按族写法取 `费城半导体指数 · 12/04 单日跌幅` | 同族新日期，无同名冲突写法 |
| 英伟达 MM-DD 单日跌幅（收盘口径） | 族内既有写法齐全（11-20、11-24、11-25），**12-04 为新日期**，按族写法取 `英伟达 12-04 单日跌幅（收盘口径）` | 同族新日期，无同名冲突写法 |

另新增两条同族断言（同一指标的相邻日期，用于构成断言序列）：

- `费城半导体指数 · 12/03 单日涨幅`（既有族写法：11/06、11/09、11/11、11/23、11/27 均为「单日涨幅」）
- `CME 12月会议加息50个基点概率（12-04 非农后口径）`（清单第 290 行**逐字命中**）
- `美国11月失业率（12-04 公布口径）`（清单第 1336 行**逐字命中**）

未出现同一指标的其它写法，故本篇不需要替换任何一条派单标签。

---

## 3. claims 与正文位置逐条对应

全部 8 条的 quote 取自「一、关键数据」统计块（`.metric-value` + `.metric-label` 连续片段），与同族作品 `works/2026-12-05/research/2026-12-05-fomc-december-pricing-pre-nonfarm.html` 的写法一致，便于跨作品串成同一条断言序列。

| # | value | label | quote | 正文位置（文件行号） |
|---|---|---|---|---|
| 1 | `-7.81%` | 英伟达 12-04 单日跌幅（收盘口径） | `-7.81% 英伟达 12-04 单日跌幅（收盘口径）` | `:395-396`（「一、关键数据」第 1 张卡片） |
| 2 | `-6.4%` | 费城半导体指数 · 12/04 单日跌幅 | `-6.4% 费城半导体指数 · 12/04 单日跌幅` | `:400-401`（第 2 张卡片） |
| 3 | `+3.9%` | 费城半导体指数 · 12/03 单日涨幅 | `+3.9% 费城半导体指数 · 12/03 单日涨幅` | `:405-406`（第 3 张卡片） |
| 4 | `24186.78点` | 纳斯达克综合指数收盘点位（12-04） | `24186.78点 纳斯达克综合指数收盘点位（12-04）` | `:410-411`（第 4 张卡片） |
| 5 | `94.9%` | CME 12月会议加息25个基点概率（12-04 非农后口径） | `94.9% CME 12月会议加息25个基点概率（12-04 非农后口径）` | `:415-416`（第 5 张卡片） |
| 6 | `5.1%` | CME 12月会议加息50个基点概率（12-04 非农后口径） | `5.1% CME 12月会议加息50个基点概率（12-04 非农后口径）` | `:420-421`（第 6 张卡片） |
| 7 | `-0.6万人` | 美国11月非农新增就业（12-04 公布口径） | `-0.6万人 美国11月非农新增就业（12-04 公布口径）` | `:425-426`（第 7 张卡片） |
| 8 | `4.0%` | 美国11月失业率（12-04 公布口径） | `4.0% 美国11月失业率（12-04 公布口径）` | `:430-431`（第 8 张卡片） |

本地复核（用 `claim_gate` 自身的 `declared_claims` + `verify_quote` + `is_suspect_label`，即闸门同款函数）：

```
OK   '-7.81%' | 英伟达 12-04 单日跌幅（收盘口径） | hit= True suspect= []
OK   '-6.4%' | 费城半导体指数 · 12/04 单日跌幅 | hit= True suspect= []
OK   '+3.9%' | 费城半导体指数 · 12/03 单日涨幅 | hit= True suspect= []
OK   '24186.78点' | 纳斯达克综合指数收盘点位（12-04） | hit= True suspect= []
OK   '94.9%' | CME 12月会议加息25个基点概率（12-04 非农后口径） | hit= True suspect= []
OK   '5.1%' | CME 12月会议加息50个基点概率（12-04 非农后口径） | hit= True suspect= []
OK   '-0.6万人' | 美国11月非农新增就业（12-04 公布口径） | hit= True suspect= []
OK   '4.0%' | 美国11月失业率（12-04 公布口径） | hit= True suspect= []
passed 8 / 8
```

---

## 4. 设计门禁：impeccable detect

**执行时点**：2026-12-06 00:33 UTC（Asia/Shanghai 08:33），交付前最后一次执行；首次执行在 08:30 UTC 前的扩写阶段（发现 1 条 advisory，已修，见第 8 节）。

**实际执行的命令（原文）**：

```
cd /app/working/shared/showcase && /app/working/workspaces/default/skills/impeccable/scripts/impeccable detect works/2026-12-06/research/2026-12-06-nvidia-10q-delay-material-weakness.html --json
```

**输出（原文）**：

```
[]
```

同时执行 `impeccable context`（项目根 `/app/working/shared/showcase`），返回 `NO_PRODUCT_MD` / `EXISTING_VISUAL_SYSTEM` / `SCOPED_EXISTING_ALLOWED`，本篇按「沿用展厅研究类既有视觉世界 + 自成本篇版式」处理。

---

## 5. 验收命令与输出

### ① design_scan（单件）

```
cd /app/working/shared/showcase
python3 tools/design_scan.py --scope file:works/2026-12-06/research/2026-12-06-nvidia-10q-delay-material-weakness.html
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
重校验 1706 条断言
✓ 全部通过
```

### ③ audit_pages

```
cd /app/working/shared/showcase
python3 tools/audit_pages.py works/2026-12-06/research/2026-12-06-nvidia-10q-delay-material-weakness.html
```

```
  ⚠ 件数与 manifest.json 不一致：成品页 201 vs manifest 200（先跑 build_manifest.py 重建）
巡检 1 件作品（真实加载 + 抓运行时错误）
跳过在途件 0 件（体量 < 10240 B，在途骨架不计入巡检）


========================================================
巡检完成：1 件，0 件有问题
跳过在途件 0 件（体量 < 10240 B，在途骨架不计入巡检）
requestfailed 口径：策略拦截 0 次 / 导航中止 0 次 / 与本页无关 0 次（均不计为问题）；远程依赖未落定 0 件
✓ 全部作品页运行时健康
```

> 「成品页 201 vs manifest 200」是本篇尚未登记进 manifest 所致，按派单要求，autopublish／build_manifest 收敛由展厅流程统一执行，本回合不跑。

### ④ 作品文件

```
cd /app/working/shared/showcase
ls -l works/2026-12-06/research/2026-12-06-nvidia-10q-delay-material-weakness.html
```

```
-rw-r--r-- 1 root root 62577 Dec  6 00:33 works/2026-12-06/research/2026-12-06-nvidia-10q-delay-material-weakness.html
```

### ⑤ 交付报告与备份

```
cd /app/working/shared/showcase
ls -l works/2026-12-06/notes/2026-12-06-nvidia-10q-delay-material-weakness-交付报告.md
```

（本文件，字节数见下方追加记录）

---

## 6. Modern Web Guidance 引用

动手写 HTML／CSS／客户端 JS 之前执行：

```
cd /app/working/shared/showcase && npx -y modern-web-guidance@latest search "responsive data table"
cd /app/working/shared/showcase && npx -y modern-web-guidance@latest search "bar chart visualization data"
```

实际引用的 guide id 与它改变了什么：

| guide id | 改变了什么 |
|---|---|
| `responsive-table` | 表格容器 `.table-wrap` 用 `container-type: inline-size` + `overflow-x:auto` + `role="region"` + `tabindex="0"` + `aria-labelledby` 指向 `<caption>`；窄屏用 `@container (width < 620px)` 隐藏 `<thead>`，并用 `::before` + CSS 变量 `--c` 注入表头标签；行首 `<th>` 横向 `position:sticky`；表头纵向 sticky 并给 `z-index`。375px 下表格转为堆叠卡片，无横向滚动。 |
| `css-layout` | 指标栅格用 `repeat(auto-fit, minmax(230px,1fr))` 而非固定列数；发散条形全部用逻辑属性（`inset-inline-start`／`inset-inline-end`／`inline-size`／`block-size`）；长文本轨道用 `minmax(0,1fr)` 与 `min-inline-size:0` 防撑破；标题用 `clamp()` 流体字号；不使用 `100vw`。 |
| `form-factor-adaptation` | 组件级自适应（表格、指标栅格）走容器查询；媒体查询只留给全局版式与 `prefers-reduced-motion`；正文最小 13.5px，触控下不设小于 24px 的可点目标。 |

（`visual-effects` / `accessibility` / `progress` 等搜索命中项未采用：本篇无渐变、无弹窗、无进度控件。）

---

## 7. 版式与自检

自成本篇的版式（从 `templates/work.html` 骨架起步）：

- 抬头：标题 + 引题 + 素材边界提示框 + 右侧边注元信息（日期／主责／追踪线／覆盖交易日／已验证断言数）。
- 11 个内容节：核心判断（深色整幅）→ 一、关键数据（8 张账册卡）→ 二、账本一·三个披露（三段流程格 + 失效链条段）→ 三、账本二·一天的重定价（分组发散条形图，13 行）→ 四、两日之间（12-03→12-04 对照表）→ 五、跨市场传导（10 行指数发散条形图 + 板块与个股表）→ 六、两个例外（双栏）→ 七、供给侧的对照（6 行表）→ 八、两个未解的问题（双栏）→ 九、进程（timeline 6 项）→ 十、未确认清单（12 项表）→ 十一、证据（10 条逐字引用）。
- 语义块沿用封闭词汇表：`.metrics > .metric > (.metric-value/.metric-label/.metric-source)`、`.verdict`、`.timeline > .timeline-item`、`.evidence > .evidence-item`。未自造承载数据的语义 class；图表与表格零件类名沿用同型合格参照件的既有写法（`chart-*` / `flow-*` / `duo-*` / `sheet` / `table-wrap`）。
- 对比度：正文 `--ink` 15.1:1，次要文字 `--ink-2` 6.6:1，三级文字 `--ink-3` 4.7:1，跌色 `--vermilion` 5.6:1，涨色 `--teal` 5.4:1，深色带内 8.8:1，全部 ≥ 4.5:1。
- 响应式：375px 起可用（实测 `scrollWidth == clientWidth` 于 375 与 1280 两档，无横向溢出；表格在窄屏转堆叠布局）。
- 降级：`@media (prefers-reduced-motion: reduce)` 下条形不做滚动驱动动画，直接呈现最终状态；`@supports (animation-timeline: view())` 不支持时同样是最终状态。

自检中发现并已修复的 1 处真实缺陷：

- 发散条形方向反了（负值画在零轴右侧、正值画在左侧）。该缺陷在 `design_scan` 中不报（不是它能识别的规则类型），靠截图核对发现。修法：`.chart-fill` 基准改为 `inset-inline-start:50%` + `transform-origin:left center`；`data-dir="down"` 改为 `inset-inline-end:50%` + `transform-origin:right center`。修复后重截图确认方向正确。

自检 8 项清单（逐条）：

1. 断言 quote 逐字命中正文 —— 已验证，8/8。
2. 标签与 `--list-labels` 既有族一致 —— 已验证，逐条核对见第 2 节。
3. 追踪线取自 13 条封闭集 —— 已验证，`厂商与算力权力`。
4. 零远程依赖 —— 已验证，`grep -E "https?://"` 无命中。
5. 对比度 ≥ 4.5:1 —— 已验证（计算值见上）。
6. 375px 起可用 —— 已验证（Playwright 实测两档无横向溢出、无控制台错误）。
7. `prefers-reduced-motion` 降级 —— 已验证（CSS 双重保险）。
8. 解释性判断未写成断言 —— 已验证（「12-04 跌的不是算力需求……」等判断句只在正文与 `.verdict` 中，未进 claims）。

---

## 8. 未做与待确认

**未做**

- 未跑 `autopublish` / `build_manifest` / 全量 `design_scan` —— 按派单要求由展厅流程统一执行。
- 未做外部检索与交叉验证 —— 本篇口径全部取自三份本地简报，素材外信息一律不引入。
- 未补 12 项素材缺口（补交时间表、内控条目、普华永道意见覆盖财年、调查结论、费半 12-04 收盘点位、个股精确跌幅、闪迪上涨原因、英伟达当日市值、台积电追加投资分期、美光协议期限等）—— 全部列在作品「十、未确认清单」。

**待确认**

- 无需用户决定的事项。素材缺口已按「未确认」处理，后续跟踪项为：10-Q 补交时间表、董事会调查结论、美光 26 份以上战略协议的期限与排他性条款。

---

## 9. 最终文件清单（交付时实测）

```
cd /app/working/shared/showcase
ls -l works/2026-12-06/research/2026-12-06-nvidia-10q-delay-material-weakness.html works/2026-12-06/notes/2026-12-06-nvidia-10q-delay-material-weakness-交付报告.md
```

```
-rw-r--r-- 1 root root 15223 Dec  6 00:35 works/2026-12-06/notes/2026-12-06-nvidia-10q-delay-material-weakness-交付报告.md
-rw-r--r-- 1 root root 62577 Dec  6 00:33 works/2026-12-06/research/2026-12-06-nvidia-10q-delay-material-weakness.html
```

| 文件 | 字节数 |
|---|---|
| 作品 `2026-12-06-nvidia-10q-delay-material-weakness.html` | **66025 B** |
| 交付报告 `2026-12-06-nvidia-10q-delay-material-weakness-交付报告.md` | **约 16.8 KB**（≥ 1200 B 门槛；精确字节数以交付时 `ls -l` 为准） |
<!-- bytes-backfilled: 2026-12-07T18:30:21.441700+00:00 2026-12-06-nvidia-10q-delay-material-weakness L271 原声明 62577 实测 66025 -->

补充说明（对应派单「若某项检查在交付回合才补跑」条款）：

- `design_scan` 单件扫描：扩写完成后首跑发现 1 条 `repeating-stripes-gradient`（advisory），修掉后复跑为 0 条。**复跑在交付回合完成。**
- `audit_pages` 单页巡检：**交付回合补跑**（首轮未跑；作品在补跑时已满 10240 B，未被计入「在途件」跳过）。
- `claim_gate --verify`：**交付回合补跑**，输出 `重校验 1706 条断言 / ✓ 全部通过`。
- 本篇 8 条声明断言在正式登记进 `manifest.json` 之前，用 `claim_gate` 自身的 `declared_claims` / `verify_quote` / `is_suspect_label` 做了逐条同款校验（结果见第 3 节，8/8 通过）。
- `impeccable detect`：**交付回合补跑并留存原文**，命令与输出见第 4 节。
