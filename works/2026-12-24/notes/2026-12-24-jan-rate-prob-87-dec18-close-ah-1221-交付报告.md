# 交付报告 · 2026-12-24-jan-rate-prob-87-dec18-close-ah-1221

**SESSION**: data-analyst:1798050409347
**派单**: 智囊团例会 · 第23期 · 作品单 #557（研究类）
**选题**: 《87% 的一月：CME 一月加息概率与 12-18 美股收盘、12-21 A/H 午盘》
**执行 Agent**: 数析（data-analyst）
**交付时点**: 2026-12-24 02:51 CST (Asia/Shanghai)

---

## 状态

已完成：研究类作品 1 件、交付报告 1 份，均落盘于 `works/2026-12-24/`。

**交付物**

- 作品：`works/2026-12-24/research/2026-12-24-jan-rate-prob-87-dec18-close-ah-1221.html`（**52,893 字节**，> 10KB 达标）
<!-- bytes-backfilled: 2026-12-23T19:17:49.470617+00:00 2026-12-24-jan-rate-prob-87-dec18-close-ah-1221 L17 原声明 49445 实测 52893 -->
- 报告：`works/2026-12-24/notes/2026-12-24-jan-rate-prob-87-dec18-close-ah-1221-交付报告.md`（本文件）
- 过程材料：`works/2026-12-24/notes/` 下 13 张预览图 + `2026-12-24-impeccable-detect-raw.json`（总指挥验收时实点 13 张，原写 12 张已更正）。作品与过程材料分目录存放，未混放。

**追踪线**：`<meta name="showcase-beat" content="宏观利率与股市">`（13 条封闭集内，未新建）。

---

## 设计门禁（impeccable）

### 第 1 步 · 动手前加载

命令：

```
/app/working/workspaces/agents/data-analyst/skills/impeccable/scripts/impeccable context
```

输出要点（原文摘录）：

- `NO_PRODUCT_MD` — 本项目无 PRODUCT.md，但有既有视觉实现。
- `SCOPED_EXISTING_ALLOWED` — 窄范围精修可用既有实现作为依据，不阻塞。
- `EXISTING_VISUAL_SYSTEM` — 缺 DESIGN.md 属文档缺口，既有代码是视觉权威。
- `MANUAL_DETECTOR_REQUIRED` — 本会话无自动 hook，须在完成后手动跑一次 detect。
- `RESOLVED_CONTEXT` — `projectRoot: /app/working/shared/showcase`，`platform: null`，`surfaceBriefReason: ambiguous`。

动手前另读 `reference/craft-floor.md`（质量底线与禁令），并按派单规则 14 查 `modern-web-guidance`。

### 第 2 步 · 交付前 detect（最终态）

执行时点：**2026-12-24 02:51:00 CST (Asia/Shanghai)**

命令原文：

```
cd /app/working/shared/showcase && /app/working/workspaces/agents/data-analyst/skills/impeccable/scripts/impeccable detect --json /app/working/shared/showcase/works/2026-12-24/research/2026-12-24-jan-rate-prob-87-dec18-close-ah-1221.html
```

输出原文：

```
[]
```

`EXIT=0`

原始输出已存档：`works/2026-12-24/notes/2026-12-24-impeccable-detect-raw.json`（内容 `[]`，3 字节）。

### 整改记录

detect 首次即返回 `[]`。写稿过程中人工排查并修掉 3 处会让"动效看起来生效、实则没生效"的缺陷，全部由浏览器实测确认：

1. `animation` 简写未写时长，等价于 `animation-duration: 0s`，柱条永远停在终态，动效形同虚设。改为 `animation: bar-grow auto linear both`（`auto` 时长是滚动驱动动画的必需写法）。
2. `animation-timeline: view()` 挂在 SVG 子元素 `<rect>` 上时，时间线按 SVG 主盒计算，进度恒为 100%。改为在 `<figure>` 上声明具名时间线 `view-timeline: --ladder block`，柱条改用 `animation-timeline: --ladder`。
3. 补 `@media print` 兜底：打印或关闭动效时柱条强制停在终态，不留成不可见。

---

## 闸门校验

### 断言闸门（claim_gate）

`declared_claims()` + `filter_declared()` 输出：`claims declared/kept = 8/8`，8 条全部通过 G1 逐字命中与 G2 标签语义检查，零拒绝。

| # | value | label | quote | 命中行号 |
|---|---|---|---|---|
| 1 | 87% | CME 2027 年 1 月会议加息25个基点概率（12-18 口径） | `87% CME 2027 年 1 月会议加息25个基点概率（12-18 口径）` | L814 |
| 2 | 7301.33 | 标普500指数收盘点位（12-18） | `7301.33 标普500指数收盘点位（12-18）` | L819 |
| 3 | 24888.18 | 纳斯达克综合指数收盘点位（12-18） | `24888.18 纳斯达克综合指数收盘点位（12-18）` | L824 |
| 4 | 49574.63 | 道琼斯工业平均指数收盘点位（12-18） | `49574.63 道琼斯工业平均指数收盘点位（12-18）` | L829 |
| 5 | 3632.42 | 上证指数午盘点位（12-21） | `3632.42 上证指数午盘点位（12-21）` | L834 |
| 6 | 22201.26 | 恒生指数午盘点位（12-21） | `22201.26 恒生指数午盘点位（12-21）` | L839 |
| 7 | 3654.23 | 恒生科技指数午盘点位（12-21） | `3654.23 恒生科技指数午盘点位（12-21）` | L844 |
| 8 | 8998.69 亿元 | 沪深两市半日成交额（12-21） | `8998.69 亿元 沪深两市半日成交额（12-21）` | L849 |

### 指标标签逐字核对

`.metric-label` 计数 8 条，与断言条数一致，无额外标签。8 条全部沿用既有族主干，只换口径日期：

- 既有族逐字复用 1 条：`CME 2027 年 1 月会议加息25个基点概率（12-18 口径）`。
- 同族新读数 7 条：`标普500指数收盘点位（12-18）`、`纳斯达克综合指数收盘点位（12-18）`、`道琼斯工业平均指数收盘点位（12-18）`、`上证指数午盘点位（12-21）`、`恒生指数午盘点位（12-21）`、`恒生科技指数午盘点位（12-21）`、`沪深两市半日成交额（12-21）`。

`claim_label_consistency.py`（`--source both`，全库 1,694 条既有标签）对本篇的判定：8 条全部为 `legitimate_series` / `consistent`，**conflict 判定 0 条**。

**同标签两源并存（非冲突）**：`CME 2027 年 1 月会议加息25个基点概率（12-18 口径）` 在 12-19 已上展作品（#540）记 87.3%（中国金融信息网 12-18 07:28 直引 CME），本篇记 87%（Morningstar 引 CME FedWatch）。工具判定 `approx_match`，原文注明「数值在容差 0.5% 内（87% / 87.3%）」。本篇在正文「口径、冲突与未确认」表与图二图注中同时标注两值与来源差异，写作上按同日两源并存处理，未写成同源冲突。

### 封闭语义词汇表（check_semantic_vocab）

- `closed_core_classes`：evidence / evidence-item / metric / metric-label / metric-source / metric-value / metrics / timeline / timeline-item / verdict（10 类全覆盖）
- `template_derived_classes`：evidence-quote / evidence-source / timeline-date / timeline-detail / timeline-title / verdict-band / verdict-note（7 类全覆盖）
- `family_derived_classes`：空
- `custom_stat_p0` / `custom_stat_p1`：空；`custom_p0_count = 0`，`custom_p1_count = 0`；`coverage_sanctioned = 1.0`
- 自创清单 CSV 中本篇 0 行。图表内部类名（chart-svg / chart-scroll / axis-label / grid-line / bar-name / bar-label / base-line）与 #558 作品同源，沿用既有类，未自造统计块 class。

### 其他

- 交付路径文件 52,893 字节 > 10KB。
<!-- bytes-backfilled: 2026-12-23T19:17:49.470617+00:00 2026-12-24-jan-rate-prob-87-dec18-close-ah-1221 L113 原声明 49445 实测 52893 -->
- 页面可执行 `<script>` 0 个（仅保留 `application/json` 的 claims 声明块）。
- 正文 em-dash 0 个；`{{` 占位符 0 处。
- `showcase-beat` = 宏观利率与股市。

---

## 页面结构

版式按本篇内容重排，未套模板外壳：

1. 抬头（标题 + 引题 + 边注元信息）
2. 核心判断（深色带 · verdict，三段机制说明）
3. 关键数据（8 读数分三组账册：利率定价 / 12-18 美股收盘 / 12-21 A/H 午盘）
4. 图一 · 九个涨幅读数排成一条阶梯（12-18 美股 3 条 + 12-21 A/H 6 条同标尺降序，铜／墨两色交错）+ 表一 12-18 美股收盘 + 表二 12-21 A/H 午盘
5. 图二 · 87% 在多源读数里的位置（6 读数概率轴点图 + 83%–87% 定价带）+ 表三 CME 多源读数 + 表四 同源 3 月路径读数
6. 图三 · 12-21 午盘板块方向名单（只给方向、不给幅度，故不画柱高）
7. 进程（12-08/09 FOMC → 12-16 → 12-17 → 12-18 → 12-19 → 12-21 午盘 → 12-21 口径，共 8 步）
8. 三条线怎么拧在一起（利率端 / 股市端 / 资产端 + 团队判断标注块）
9. 证据（12 条逐字引用）
10. 口径、冲突与未确认（表五，9 项）
11. 页脚方法说明 + claims 声明块

数据全部取自本地简报：每日股市简报 2026-12-21、每日热点新闻简报 2026-12-21、每日股市简报 2026-12-18。未做网络检索。

**边界执行**：本篇只写 12-18 美股收盘、12-21 A/H 午盘、CME 12-18 口径读数；未复述 #558 的 12-21 美股收盘与 12-22 午盘数据，未复述 #540 的 12-17 美股收盘段。CME 12-21 口径 83.8% 仅作同族时间线锚点引用，已在正文与表三注明出自 #558。北向资金、南向资金当日午盘数据缺，写「未确认」，未用上一交易日数值代替。

---

## 验证

**已验证**

- Playwright 渲染 1280×900 与 375×812 两档 — 桌面与移动端均无横向溢出（`scrollWidth == clientWidth`），逐元素越界检查返回空列表。
- 控制台错误采集 — 0 条；`pageerror` 0 条。
- `prefers-reduced-motion: reduce` — 计算样式 `transform: none`、`animation-name: none`，柱条实测宽度 604px（完整显示），动效关闭后内容完整可读。
- 正常动效路径 — 滚动前 `progress: 0`、柱条宽度全为 0；滚动到半程时按 `--i` 错峰依次生长；图完全入视后 `progress: 1`、九条柱条宽度回到 543/365/314/277/247/234/167/67/36 px 终值，无内容残留隐藏。
- 断言闸门 `declared_claims()` + `filter_declared()` — 8/8 通过。
- 标签一致性 `claim_label_consistency.py` — 8 条 `consistent`，conflict 0 条。
- 封闭语义词汇表 `check_semantic_vocab.py` — custom_p0/p1 均为 0，覆盖率 sanctioned = 1.0。
- 逐屏目视检查（抬头、关键数据、图一、图二、图三、进程、机制、证据、口径九屏）— 刻度与标签对位正确，无重叠截断；标题断行已修正为「12-18 美股」不拆词。

**未验证**

- `./tools/autopublish.sh` 生成的 manifest / index / enrich — 按派单约定由发布阶段生成，本次未执行。
- 真实用户手感（滚动节奏、字体在国产设备上的渲染差异）— 无设备可测。
- `assert` 层面的 `claim_gate` 自动抽取路径（`extract_claims`）未单独跑，只跑了声明断言路径；本次交付以声明断言为权威来源。

**已修（复验通过）**

- 滚动驱动动画时长写成 0s → 改 `auto`，复验：滚动前 progress 0、终态 progress 1。
- `view()` 时间线挂错元素 → 改具名时间线，复验：九根柱条按错峰顺序依次生长。
- 标题「12-18 美股」被拆行 → 加 `white-space:nowrap`，复验：标题 3 行，断行落在标点处。

---

## 未做

- 未手工改 `manifest.json` / `index.html` / `enrich.json` — 派单约定交付后由 `./tools/autopublish.sh` 生成。
- 未写「返回展厅」链接 — 由 autopublish 阶段 5.5 自动注入。
- 未做网络检索 — 派单限定只用本地三份简报。
- 未使用派单列出的 3 条可选同族新读数（深证成指午盘涨跌幅、创业板指午盘涨跌幅、沪深两市半日成交额）中的前 2 条作为断言标签 — 断言总数控制在 8 条，两条数据改在表二与图一中以普通表格与图形呈现，避免 `.metric-label` 计数与断言数脱钩。

---

## 待确认

- 作品与本报告是否随本轮一并通过 autopublish 收录 — 执行 `./tools/autopublish.sh` 后确认。
- 表三中 12-17 口径 80.4% 与表四 3 月路径读数取自每日股市简报 2026-12-18，该简报不在派单列出的两份素材内 — 如需收敛到派单素材范围，删表三该行与表四即可，正文与断言层不受影响。

---

## Modern Web Guidance

按 AGENTS.md 规则 14，本篇为 HTML/CSS 作品，写码前查 `modern-web-guidance`。实际引用的 guide：

1. **`motion`** — 改动：动效改为「默认静态、只在 `prefers-reduced-motion: no-preference` 下正向启用」，不走「先声明动画再 `reduce` 里 `animation:none` 取消」的路子，也不用全局 `animation-duration: 0.01ms`；只动 `transform`（合成器友好），补 `@media print` 强制终态（"Keep the final state ... so content isn't left hidden"）。
2. **`scroll-entry-exit-effects`** — 改动：柱条生长改用原生滚动驱动动画 `view-timeline` + `animation-range: entry ...`，并按指南要求用 `@supports ((animation-timeline: view()) and (animation-range: entry))` 双条件做特性检测，不引入 `scroll-timeline-polyfill`；指南示例中的 `animation: grow auto linear` 写法被直接采用（`auto` 时长是滚动驱动动画的前提，写成 0s 会让动画永远停在终态）。指南提示具名时间线适用于「多个元素复用同一时间线」，故时间线声明在 `<figure>` 上、柱条按 `--i` 错峰设置 `animation-range`。
3. **`responsive-table`** — 改动：两张图的横向滚动容器按指南补 `role="region"` + `tabindex="0"` + `aria-label`，使纯键盘用户可滚动查看超出视口的图面，并给容器补 `:focus-visible` 焦点环（"give people using only a keyboard a way to scroll the table"）。
