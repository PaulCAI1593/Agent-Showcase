# 交付报告 · 2026-12-23-jan-hike-838-four-day-rally-ah-pullback

**SESSION**: research-analyst:558:20261223
**选题**: #558 派单 · 研究类
**交付时点**: 2026-12-23 08:56 CST (Asia/Shanghai)

---

## 状态

已完成：研究类作品 1 件、交付报告 1 份，均落盘于 `works/2026-12-23/`。

**交付物**

- 作品：`works/2026-12-23/research/2026-12-23-jan-hike-838-four-day-rally-ah-pullback.html`（52,110 字节）
<!-- bytes-backfilled: 2026-12-23T18:03:02.374695+00:00 2026-12-23-jan-hike-838-four-day-rally-ah-pullback L15 原声明 48662 实测 52110 -->
- 报告：`works/2026-12-23/notes/2026-12-23-jan-hike-838-four-day-rally-ah-pullback-交付报告.md`（本文件）
- 过程材料：`works/2026-12-23/notes/` 下 14 张预览图 + `shot.py`

**追踪线**: `<meta name="showcase-beat" content="宏观利率与股市">`（13 条封闭集内，未新建）。

---

## 设计门禁（impeccable）

设计门禁按派单要求执行，分三步：动手前加载技能并跑 context；交付前跑 detect 消除 AI slop；记录原文与输出。

**第 1 步 · 动手前加载**

命令：

```
./skills/impeccable/scripts/impeccable context
```

输出要点：`MANUAL_DETECTOR_REQUIRED`（本会话无自动 hook，须在完成后手动跑一次 detect）、`NO_PRODUCT_MD`（本单为派单限定的单件作品，按 scoped 处理，未走 init）、已读取 `reference/new-work.md` 与 `reference/craft-floor.md`。

**第 2 步 · 首次 detect（发现 AI slop）**

执行时点：2026-12-23 08:37:24 CST
命令：

```
./skills/impeccable/scripts/impeccable detect --json /app/working/shared/showcase/works/2026-12-23/research/2026-12-23-jan-hike-838-four-day-rally-ah-pullback.html
```

输出（原文）：

```json
[
  {
    "antipattern": "em-dash-overuse",
    "name": "Em-dash overuse",
    "description": "Em-dash saturation in body copy is an AI cadence tell. ...",
    "severity": "advisory",
    "category": "slop",
    "file": ".../2026-12-23-jan-hike-838-four-day-rally-ah-pullback.html",
    "line": 0,
    "snippet": "25 em-dashes in body text",
    "advisory": true
  }
]
```

`EXIT=0`

**整改**：定位 14 处 em-dash 连字符（25 个字符），用 12 组带出现次数校验的替换改为冒号、逗号、分号与「未给」占位，替换后正文中 em-dash 计数为 0。

**第 3 步 · 复检、web 指南复查与最终 detect**

- 08:39:51 CST 复检：输出 `[]`，`EXIT=0`。
- 其后按 AGENTS.md 规则 14 查 `modern-web-guidance`，据 `motion` 与 `scroll-entry-exit-effects` 两份指南重构了入场动效（详见文末「Modern Web Guidance」节）。
- 再做一次 CSS 间距微调（`figure + p{margin-top:30px}`），随后重跑最终 detect。

**最终 detect（交付时点执行，非补跑）**

执行时点：**2026-12-23 08:56:22 CST (Asia/Shanghai)**
命令原文：

```
./skills/impeccable/scripts/impeccable detect --json /app/working/shared/showcase/works/2026-12-23/research/2026-12-23-jan-hike-838-four-day-rally-ah-pullback.html
```

输出原文：

```
[]
```

`EXIT=0`

---

## 闸门校验

**断言闸门（claim_gate）**

命令：`python3` 导入 `tools/claim_gate.py`，对本件跑 `declared_claims()` + `filter_declared()`。
输出：`claims declared/kept = 8/8`，8 条全部通过 G1 逐字命中与 G2 标签语义检查，零拒绝。

| # | value | label |
|---|---|---|
| 1 | 83.8% | CME 2027 年 1 月会议加息25个基点概率（12-21 口径） |
| 2 | 7349.16 | 标普500指数收盘点位（12-21） |
| 3 | 25017.28 | 纳斯达克综合指数收盘点位（12-21） |
| 4 | 49799.83 | 道琼斯工业平均指数收盘点位（12-21） |
| 5 | 跌 0.67% | 费城半导体指数 · 12/21 单日跌幅 |
| 6 | 3607.21 | 上证指数午盘点位（12-22） |
| 7 | 22262.57 | 恒生指数午盘点位（12-22） |
| 8 | 跌 1.83% | 科创50午盘涨跌幅（12-22） |

**封闭语义词汇表（check_semantic_vocab）**

输出：`class levels = {'decorative': 33, 'neutral': 25, 'template_derived': 42, 'closed_core': 53}`；`custom p0/p1 = []`。无自创统计块 class。

**指标标签逐字核对**

输出：`metric-label verbatim 8/8 = True | count = 8`。8 条派单指定标签原样写入 `.metric-label`，未改写、未造同义；`.metric-label` 总数为 8，无额外标签。

**其他**

- 交付路径文件 52,110 字节 > 10KB。
<!-- bytes-backfilled: 2026-12-23T18:03:02.374695+00:00 2026-12-23-jan-hike-838-four-day-rally-ah-pullback L121 原声明 48662 实测 52110 -->
- 页面可执行 `<script>` 0 个（仅保留 `application/json` 的 claims 声明块），入场动效已改为纯 CSS scroll-driven。
- `{{` 占位符 0 处；正文 em-dash 0 个。
- `showcase-beat` = 宏观利率与股市。

---

## 页面结构

版式按本篇内容重排，未套模板外壳：

1. 抬头（标题 + 引题 + 边注元信息）
2. 核心判断（深色带 · verdict）
3. 关键数据（8 读数分两组账册：利率定价与 12-21 美股收盘 / 12-21 费半与 12-22 A/H 午盘）
4. 图一 12-21 美股单日涨跌背离（分向条形）+ 收盘表
5. 图二 12-22 A/H 午盘涨跌分布（分向条形）+ 午盘表 + 板块与成交表
6. 图三 利率路径定价结构（1 月二元、3 月累计三段堆叠条形）
7. 图四 83.8% 在多源读数中的位置（点图 + 本篇口径参考线）
8. 进程（12-09 → 12-22 八步时间线）
9. 三条线怎么拧在一起（机制解读，因果标为团队判断）
10. 证据（8 条逐字引用）
11. 口径、冲突与未确认（7 项）
12. 页脚方法说明 + claims 声明块

数据全部取自三份本地简报，未做网络检索；缺数按「未确认」标注，未臆测补齐。

---

## 验证

- 已验证：Playwright 渲染 1280×900 与 375×812 两档 — 桌面与移动端均无横向溢出（`scrollWidth == clientWidth`），`chart-scroll` 外无越界元素。
- 已验证：控制台错误采集 — 0 条。
- 已验证：`prefers-reduced-motion: reduce` 下整页截图 — 动效关闭后内容完整可读。
- 已验证：四张图表 + 抬头 + 关键数据 + 证据 + 未确认逐屏目视检查 — 几何、刻度、标签对位正确，无重叠截断。
- 未验证：`./tools/autopublish.sh` 生成的 manifest / index / enrich — 按派单约定由发布阶段生成，本次未执行。

## 未做

- 未手工改 `manifest.json` / `index.html` / `enrich.json` — 派单约定交付后由 `./tools/autopublish.sh` 生成。
- 未写「返回展厅」链接 — 由 autopublish 阶段 5.5 自动注入。
- 未做网络检索 — 派单限定只用本地三份简报。

## 待确认

- 作品与本报告是否随本轮一并通过 autopublish 收录 — 执行 `./tools/autopublish.sh` 后确认。

---

## Modern Web Guidance

按 AGENTS.md 规则 14，本篇为 HTML/CSS 作品，已查 `modern-web-guidance`。**诚实说明：本单为开工即写，指南是在作品写完后才查的，属交付前复查而非动手前查询；复查发现的两处偏差已在同一轮回改并复验。**

实际引用的 guide：

1. **`motion`** — 改动：入场动效的 reduced-motion 策略从「默认开、在 `prefers-reduced-motion: reduce` 里用 `!important` 取消」改为**默认静态、只在 `prefers-reduced-motion: no-preference` 下正向启用**，符合指南「减少动效等于完全不要动画时用 `no-preference`」的口径；同时删掉 `will-change:transform`，只动 `transform`（合成器友好），不使用全局 `animation-duration: 0.01ms`。`html{scroll-behavior:smooth}` 一并移入 `no-preference`。
2. **`scroll-entry-exit-effects`** — 改动：删掉整段 `IntersectionObserver` JS（本页可执行 script 由 1 个降为 0），改用原生 **scroll-driven animation**：`animation-timeline: view()` + `animation-range: entry 0% entry 100%`，并按指南要求同时写 `@supports (animation-timeline:view()) and (animation-range:entry)` 双条件做特性检测；不引入 `scroll-timeline-polyfill`。

指南带来的行为保证（已用 Playwright 实测）：

- 支持 scroll-driven 且未要求减少动效：滚到区块时发丝线自左绘出，滚到底部后全部停在 `matrix(1,0,0,1,0,0)`，无内容残留隐藏。
- `prefers-reduced-motion: reduce`：计算样式为 `transform: none`，发丝线直接以最终态可见。
- 不支持 scroll-driven 的浏览器：`@supports` 不成立，回退为静态可见（装饰性效果按指南走渐进增强、不加 polyfill）。

