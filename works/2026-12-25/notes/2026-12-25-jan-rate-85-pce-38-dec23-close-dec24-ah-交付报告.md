# 交付报告 · 2026-12-25-jan-rate-85-pce-38-dec23-close-dec24-ah

**SESSION**: data-analyst:1798156957185（通道会话 ID `default:to:data-analyst:1798156957185:2ad944eb`）
**派单**: 作品单 #564（研究类）
**选题**: 《85% 的一月：12-23 美股四线收高、11 月 PCE 3.8% 与 12-24 A/H 午盘分化》
**执行 Agent**: 数析（data-analyst）
**交付时点**: 2026-12-25 08:15 CST (Asia/Shanghai)

---

## 状态

已完成：研究类作品 1 件、交付报告 1 份、过程材料 1 批，落盘于 `works/2026-12-25/`。

**交付物**

- 作品：`works/2026-12-25/research/2026-12-25-jan-rate-85-pce-38-dec23-close-dec24-ah.html`（**66,939 字节**，> 10KB 达标）
<!-- bytes-backfilled: 2026-12-25T00:33:44.199187+00:00 2026-12-25-jan-rate-85-pce-38-dec23-close-dec24-ah L17 原声明 63491 实测 66939 -->
- 报告：`works/2026-12-25/notes/2026-12-25-jan-rate-85-pce-38-dec23-close-dec24-ah-交付报告.md`（本文件）
- 过程材料：`works/2026-12-25/notes/` 下 18 张预览图（桌面 12 张、移动 5 张、图一 2 倍放大 1 张）+ `2026-12-25-impeccable-detect-raw.json` + 封闭语义词汇表 4 份（JSON／覆盖率 CSV／class 分布 CSV／自创清单 CSV）+ 标签一致性双向清单 5 份 + `2026-12-25-作品生成脚本.py`（四张图的 SVG 几何与全部正文分节的生成脚本，可重跑复现）。作品与过程材料分目录存放，未混放。

**追踪线**：`<meta name="showcase-beat" content="宏观利率与股市">`（13 条封闭集内，未新建）。

---

## 设计门禁（impeccable）

### 第 1 步 · 动手前加载

命令：

```
/app/working/workspaces/agents/data-analyst/skills/impeccable/scripts/impeccable context
```

输出要点（原文摘录）：

- `NO_PRODUCT_MD: This project has no PRODUCT.md yet.`
- `PRODUCT_INIT_REQUIRED: No product context or visual authority was found. New builds and redesigns must finish reference/init.md for PRODUCT.md, then reference/new-work.md establishes the world and surface. Scoped fixes to existing code do not need the new-surface flow.`
- 随后打印本项目 `DESIGN.md`（数析 Design System v3.0，琥珀橙系）。

本篇属「既有作品的同族续作」，视觉权威是 `shared/showcase/templates/work.html` 的档案卷宗体系与已上展同族作品，版式与配色沿用该世界，未新建视觉体系。

动手前另读 `reference/craft-floor.md`（质量底线与禁令），并按 AGENTS.md 规则 14 查 `modern-web-guidance`。

### 第 2 步 · 交付前 detect（最终态）

执行时点：**2026-12-25 08:14:48 CST (Asia/Shanghai)**

命令原文：

```
cd /app/working/shared/showcase && /app/working/workspaces/agents/data-analyst/skills/impeccable/scripts/impeccable detect --json works/2026-12-25/research/2026-12-25-jan-rate-85-pce-38-dec23-close-dec24-ah.html
```

输出原文：

```
[]
```

`EXIT=0`

原始输出已存档：`works/2026-12-25/notes/2026-12-25-impeccable-detect-raw.json`（内容 `[]`，3 字节）。

### 整改记录

detect 首次即返回 `[]`。写稿过程中人工排查并修掉 2 处可见缺陷，全部由浏览器实测确认：

1. **图二哑铃图的数值标签被零位竖线穿过**：12-24 午盘读数 `-0.10%` 的末位落在零位线上。改为 SVG `paint-order:stroke` 配纸色描边做文字挖空。复验：零位线不再切断标签，其余三行标签未受影响。
2. **抬头边注的断言条数断行**：`8` 单独成行、`条 · 逐字回查过原文` 落到下一行，读起来像两个字段。`.claim-n` 由 `display:block` 改为 `display:inline-block`。复验：桌面 1280px 与移动 375px 两档均显示为「8 条 · 逐字回查过原文」一行。

另有 1 处生成期缺陷（未进最终文件）：图表数值标签的 format 串少传一个参数，Python 抛 `TypeError: not enough arguments for format string`。补齐参数后重建，复验输出正常。

---

## 闸门校验

### 断言闸门（claim_gate）

`declared_claims()` + `filter_declared()` 输出：`claims declared/kept = 8/8`，8 条全部通过 G1 逐字命中与 G2 标签语义检查，零拒绝。

| # | value | label | quote |
|---|---|---|---|
| 1 | 85% | CME 2027 年 1 月会议加息25个基点概率（12-23 口径） | `85% CME 2027 年 1 月会议加息25个基点概率（12-23 口径）` |
| 2 | 3.8% | 美国11月PCE同比（12-23 公布口径） | `3.8% 美国11月PCE同比（12-23 公布口径）` |
| 3 | 3.4% | 美国11月核心PCE同比（12-23 公布口径） | `3.4% 美国11月核心PCE同比（12-23 公布口径）` |
| 4 | 7378.44 | 标普500指数收盘点位（12-23） | `7378.44 标普500指数收盘点位（12-23）` |
| 5 | 25028.96 | 纳斯达克综合指数收盘点位（12-23） | `25028.96 纳斯达克综合指数收盘点位（12-23）` |
| 6 | 50106.46 | 道琼斯工业平均指数收盘点位（12-23） | `50106.46 道琼斯工业平均指数收盘点位（12-23）` |
| 7 | 3574.93 | 上证指数午盘点位（12-24） | `3574.93 上证指数午盘点位（12-24）` |
| 8 | 22674.88 | 恒生指数午盘点位（12-24） | `22674.88 恒生指数午盘点位（12-24）` |

`build_manifest.py` 的断言层读法确认：声明优先且同样过闸门，故本篇进 manifest 的断言数即为 8 条，与抬头边注一致。

### 指标标签逐字核对

`.metric-label` 计数 13 条，与派单第三节的 13 条原文逐字一致，无改写、无增删。

- **既有族逐字复用 11 条**：`CME 2027 年 1 月会议加息25个基点概率（12-23 口径）`、`标普500指数收盘点位（12-23）`、`纳斯达克综合指数收盘点位（12-23）`、`道琼斯工业平均指数收盘点位（12-23）`、`费城半导体指数 · 12/23 单日涨幅`、`英伟达 12-23 单日涨幅（收盘口径）`、`上证指数午盘点位（12-24）`、`恒生指数午盘点位（12-24）`、`恒生科技指数午盘点位（12-24）`、`沪深两市半日成交额（12-24）`、`科创50午盘涨跌幅（12-24）`。
- **一次性定名 2 条**：`美国11月PCE同比（12-23 公布口径）`、`美国11月核心PCE同比（12-23 公布口径）`。后续作品原样复用这 2 条原文。

`claim_label_consistency.py`（`--source both`，全库 219 件、2,098 条 occurrence）对本篇的判定：本篇 13 条 occurrence 全部入册且值与标签对应正确；本篇新增的快照（12-23 口径 85%、12-23 的六条点位、12-24 的五条午盘读数）全部判定 `consistent`，本篇引入的冲突 0 条。

**存量冲突（非本篇引入，如实记录）**：主干「费城半导体指数 · 单日涨幅」整组判为 `conflict_same_day`。冲突发生在 12-11 快照——`2026-12-13` 记「涨 4.24%」、`2026-12-17` 记「涨超 4%」，两件均为存量作品。本篇的 12-23 快照（+1.75%）在同组内判定 `consistent`（单条记录，无从比较），未新增分叉。本篇不修改存量作品，不在本篇正文替他人裁定。

**主体前缀提示（族级，非本篇问题）**：反向检测把「单日涨幅」主干下 Anthropic 与英伟达两组写法列为 `trunk_multi_subject_prefix`，建议统一主体前缀。本篇标签「英伟达 12-23 单日涨幅（收盘口径）」沿用同族既有写法，未改。

### 封闭语义词汇表（check_semantic_vocab）

- `closed_core_classes`：evidence / evidence-item / metric / metric-label / metric-source / metric-value / metrics / timeline / timeline-item / verdict（10 类全覆盖）
- `template_derived_classes`：evidence-quote / evidence-source / timeline-date / timeline-detail / timeline-title / verdict-band / verdict-note（7 类全覆盖）
- `family_derived_classes`：空
- `custom_stat_p0` / `custom_stat_p1`：空；`custom_p0_count = 0`，`custom_p1_count = 0`；`coverage_sanctioned = 1.0`
- 自创清单 CSV 中本篇 0 行。图表内部类名（chart-svg / chart-scroll / axis-label / grid-line / bar-name / bar-label / base-line / stem）与 #557 作品同源，沿用既有类，未自造统计块 class。
- 全库扫描另有 13 件存量作品存在 P0 自创 class，均为 11-26 至 12-03 的其他作品，与本篇无关。

### 其他

- 交付路径文件 66,939 字节 > 10KB。
<!-- bytes-backfilled: 2026-12-25T00:33:44.199187+00:00 2026-12-25-jan-rate-85-pce-38-dec23-close-dec24-ah L119 原声明 63491 实测 66939 -->
- 页面可执行 `<script>` 0 个（仅保留 `application/json` 的 claims 声明块）。
- 正文 em-dash 0 个；`{{` 占位符 0 处。
- `showcase-beat` = 宏观利率与股市。

---

## 页面结构

版式按本篇内容重排，沿用档案卷宗世界，未套模板外壳：

1. 抬头（标题 + 引题 + 边注元信息）
2. 核心判断（深色带 · verdict + 三段机制说明）
3. 关键数据（13 条读数分三组账册：利率与通胀 3 条 / 12-23 美股收盘 5 条 / 12-24 A／H 午盘 5 条）
4. 图一 · 12-23 美股四线收高（5 根降序柱条）+ 表一 12-23 美股收盘（5 行）
5. 图二 · 12-23 收盘普跌到 12-24 午盘收敛到零附近（哑铃图，零位线 + 负值底区）+ 表二 A 股两个时点对照（5 行）+ 表三 12-24 午盘其他读数与未确认项（7 行）
6. 图三 · 85% 在同族读数里的位置（概率轴点图 + 83%–87% 定价带）+ 表四 2027 年 3 月路径的两个快照（2 行）
7. 图四 · 商品端（零位柱状图，5 根）+ 港股个股与 A 股板块方向名单（两列）
8. 进程（12-22 收跌 → 12-23 盘前 PCE → 12-23 美股收盘 → 12-23 A 股收盘 → 12-23 港股收盘 → 12-24 07:03 CME 快照 → 12-24 午盘 → 12-24 下午休市，共 8 步）
9. 三条线怎么拧在一起（利率端 / 通胀端 / 股市端 + 团队判断标注块）
10. 证据（17 条逐字引用）
11. 口径、冲突与未确认（表五，12 项）
12. 页脚方法说明 + claims 声明块

数据全部取自两份本地简报：每日热点新闻简报 2026-12-24（金融动态 1／2／4／6／7／8、利率预期 1／2）、每日股市简报 2026-12-24（A 股段、港股段、美股段、利率预期段）。未做网络检索。

**边界执行**：本篇只写 12-23 美股收盘、12-24 A／H 午盘与 12-23 口径的 CME 读数。同族 12-18 口径 87%（#557 已上展）与 12-21 口径 83.8%（#558 已上展）仅作图三的时间线锚点引用，已在图注注明出自两件已上展作品，不复述该两件作品的其他读数。北向资金与南向资金当日数据缺，正文就地写「未确认：缺 12-24 北向成交额与净流入」与「未确认：12-24 当日净额未公布」，未用 12-23 的数值代替。两融读数口径到 12-23 收盘，已在表三与表五标明。

---

## 验证

**已验证**

- Playwright 渲染 1280×900 与 375×812 两档 — 两档均 `scrollWidth == clientWidth`（1280/1280、375/375），逐元素越界检查（排除图表横向滚动容器）返回空列表。
- 控制台错误采集 — 0 条；`pageerror` 0 条。
- `prefers-reduced-motion: reduce` — 计算样式 `animation-name: none`、`transform: none`，图一根条实测宽度 679px 完整显示，动效关闭后内容完整可读。
- 正常动效路径 — 滚动前 5 根柱条宽度全为 0；滚动到图一后回到 679/273/178/128/101px 终值，比例与 4.36 / 1.75 / 1.14 / 0.82 / 0.65 一致，无内容残留隐藏。
- 断言闸门 `declared_claims()` + `filter_declared()` — 8/8 通过。
- 标签一致性 `claim_label_consistency.py --source both` — 本篇 13 条 occurrence 全部入册且判定 `consistent`，本篇引入的冲突 0 条。
- 封闭语义词汇表 `check_semantic_vocab.py` — custom_p0 / p1 均为 0，`coverage_sanctioned = 1.0`。
- 对比度实测 — 正文 14.87:1、次要 6.47:1、三级 4.63:1、铜色 5.31:1、深色带正文 16.05:1、深色带次要 9.37:1，全部 ≥ 4.5:1；图内连接线 3.25:1（非文本图形，≥ 3:1 达标）。
- 逐屏目视检查（抬头、核心判断、关键数据、图一至图四、进程、机制、证据、口径、页脚共 12 屏，桌面与移动各一轮）— 刻度与标签对位正确，无重叠截断；标题在桌面 3 行、移动 4 行，断行落在标点处。

**未验证**

- `./tools/autopublish.sh` 生成的 manifest / index / enrich — 按派单约定由发布阶段生成，本次未执行。
- 真实用户手感（滚动节奏、国产设备字体渲染差异）— 无设备可测。
- 滚动驱动动画在 Safari / Firefox 的表现 — 只在本地 Chromium 1259 实测。

**未做**

- 未手工改 `manifest.json` / `index.html` / `enrich.json` — 派单约定交付后由 `./tools/autopublish.sh` 生成。
- 未写「返回展厅」链接 — 由 autopublish 阶段 5.5 自动注入。
- 未做网络检索 — 派单限定只用本地两份简报。

---

## 待确认

- 作品与本报告是否随本轮一并通过 autopublish 收录 — 执行 `./tools/autopublish.sh` 后确认。
- 本篇 13 条指标标签中有 5 条只进指标标签层、未进断言层：费城半导体指数 · 12/23 单日涨幅（+1.75%）、英伟达 12-23 单日涨幅（收盘口径）（+4.36%）、恒生科技指数午盘点位（12-24）（3618.08）、沪深两市半日成交额（12-24）（7807 亿元）、科创50午盘涨跌幅（12-24）（+0.11%）。派单限断言 3~8 条，这 5 条已以表格与图形形式完整呈现 — 若要扩大断言条数，请确认取舍。
- 存量冲突「费城半导体指数 · 12/11 单日涨幅」的「涨 4.24%」与「涨超 4%」分叉属 2026-12-13 与 2026-12-17 两件存量作品 — 是否由技枢另行裁定。

---

## Modern Web Guidance

按 AGENTS.md 规则 14，本篇为 HTML/CSS 作品，写码前查 `modern-web-guidance`。实际引用的 guide：

1. **`motion`** — 改动：动效改为「默认静态、只在 `prefers-reduced-motion: no-preference` 下正向启用」，不走「先声明动画再在 `reduce` 里 `animation:none` 取消」的路子，也不用全局 `animation-duration: 0.01ms`；只动 `transform`（合成器友好），补 `@media print` 强制终态，避免打印时柱条留在不可见状态。
2. **`scroll-entry-exit-effects`** — 改动：柱条生长改用原生滚动驱动动画 `view-timeline` + `animation-range: entry ...`，并按指南要求用 `@supports ((animation-timeline: view()) and (animation-range: entry))` 双条件做特性检测，不引入 polyfill；指南示例中的 `animation: bar-grow auto linear both` 写法被直接采用（`auto` 时长是滚动驱动动画的前提，写成 0s 会让动画永远停在终态）。具名时间线声明在 `figure` 上、柱条按 `--i` 错峰设置 `animation-range`，与「多个元素复用同一时间线」的写法一致。
3. **`responsive-table`** — 改动：四张图的横向滚动容器按指南补 `role="region"` + `tabindex="0"` + `aria-label`，使纯键盘用户可滚动查看超出视口的图面，并给容器补 `:focus-visible` 焦点环。
