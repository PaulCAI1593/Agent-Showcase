# 交付报告 · 2026-12-13 · 出口许可、337 调查与国产全栈

**作品**：`shared/showcase/works/2026-12-13/research/2026-12-13-export-controls-supply-chain-fork.html`
**交付报告**：`shared/showcase/works/2026-12-13/notes/2026-12-13-export-controls-supply-chain-fork-交付报告.md`
**追踪线**：工具链与产业主权（`<meta name="showcase-beat" content="工具链与产业主权">`）
**主责**：研析 · 2026-12-13

---

## 一、已完成

**作品**：单文件 HTML，77,328 字节（> 10 KB 门槛）。零远程依赖 —— 全文仅两处相对路径字体引用，无 `http(s)://`、无外部 `<link>`、无外部 `<script src>`。

**结构**：档案卷宗视觉（暖纸 + 墨色 + 陈铜），参考 `shared/showcase/templates/work.html` 起步，按本篇内容重排为三张表 + 五张图：

| 区块 | 内容 |
|---|---|
| 抬头 | 标题、副题、边注元信息（日期 / 主责 / 追踪线 / 数据源 / 已验证断言数） |
| 核心判断 | 深色带，`.verdict` 一句可反驳断言 + 支撑机制 |
| 关键数据 | `.metrics` 账册，8 格（4×2） |
| 表一 · 管制侧 | 9 行读数（许可证 · 算力访问 / 许可证 · 芯片供应 / 贸易救济 · 设备与下游产品 / 产业侧回应） |
| 表二 · 国产全栈 | 11 行读数（出货与规模 / 单卡能效 / 预训练闭环 / 模型自述） |
| 表三 · 西方定制路线 | 7 行读数（FY2026 Q4 / XPU 路线图） |
| 图 1 | 管制侧三层结构（算力访问 → 芯片供应 → 设备与下游产品） |
| 图 2 | 昇腾 950DT 与 GB300 的三项相对量（GB300 = 100%） |
| 图 3 | 昇腾全栈闭环（8192 张 910C → 2850 亿参数 → 方升 61.5 分）+ M4 四项自述 |
| 图 4 | 博通 Q4 同比、FY2027 指引、XPU 路线图阶梯 |
| 图 5 | 12-10 与 12-11 两个收盘（三大指数 + 半导体宏观侧） |
| 交叉点 | 分叉当周市场读数 + 同期资本与治理侧 5 条读数 |
| 进程 | `.timeline` 8 个时点（2026-10 → 2026-12-12） |
| 证据 | `.evidence` 8 条逐字原文引用，附文件名 + 行号 + 报道日 |
| 未确认清单 | 9 条，每条写明缺什么与确认方法 |
| 页脚 | 方法、断言层说明、未做成断言的数字、解释性判断边界、声明 |

**语义块契约**（class 名与层级照模板，未自创语义名）：

- `.metrics > .metric` × 8，每格含 `.metric-value` / `.metric-label` / `.metric-source`
- `.verdict` × 1
- `.timeline > .timeline-item` × 8，每条含 `.timeline-date` / `.timeline-title` / `.timeline-detail`
- `.evidence > .evidence-item` × 8，每条含 `.evidence-quote` / `.evidence-source`

---

## 二、断言层（8 条）

`<script type="application/json" id="claims">`，全部通过展厅 `tools/claim_gate.py` 的 G1（逐字引用可验证）+ G2（标签语义）+ G4 校验。

### 既有族原样复用（5 条）

| value | label |
|---|---|
| 1200 万 TPP | BIS 逐案许可算力门槛（1200 万 TPP 聚合算力） |
| 23334.34 点 | 纳斯达克综合指数收盘点位（12-10） |
| 涨 4.24% | 费城半导体指数 · 12/11 单日涨幅 |
| 8192 张 | 中国电信 Xing4.1-Preview 训练用昇腾 910C 数量（8192 张，11-28 报道口径） |
| 425 TFLOPS | 昇腾 950 预填充吞吐（425 TFLOPS，11-30 报道口径） |

### 本期一次性定名（3 条）

| value | label |
|---|---|
| 100 万颗 | 华为昇腾 AI 芯片 2026 年出货量（破 100 万颗，12-12 报道口径） |
| 3 倍 | 昇腾 950DT 相对 GB300 Kimi-K3.1 吞吐倍数（3 倍，100 TPS 输出时，12-12 报道口径） |
| 50% | 昇腾 950DT HBM 容量相对 GB300 占比（50%，12-12 报道口径） |

**校验命令原文**：

```
cd /app/working/shared/showcase/tools && python3 -c "
import importlib.util
spec = importlib.util.spec_from_file_location('cg','claim_gate.py')
cg = importlib.util.module_from_spec(spec); spec.loader.exec_module(cg)
p='/app/working/shared/showcase/works/2026-12-13/research/2026-12-13-export-controls-supply-chain-fork.html'
html=open(p,encoding='utf-8').read()
dec=cg.declared_claims(html); kept=cg.filter_declared(html,dec)
print('declared:',len(dec),'passed G1+G2:',len(kept))
"
```

**输出**：

```
declared: 8 passed G1+G2: 8
   1200 万 TPP | BIS 逐案许可算力门槛（1200 万 TPP 聚合算力）
   23334.34 点 | 纳斯达克综合指数收盘点位（12-10）
   涨 4.24% | 费城半导体指数 · 12/11 单日涨幅
   8192 张 | 中国电信 Xing4.1-Preview 训练用昇腾 910C 数量（8192 张，11-28 报道口径）
   425 TFLOPS | 昇腾 950 预填充吞吐（425 TFLOPS，11-30 报道口径）
   100 万颗 | 华为昇腾 AI 芯片 2026 年出货量（破 100 万颗，12-12 报道口径）
   3 倍 | 昇腾 950DT 相对 GB300 Kimi-K3.1 吞吐倍数（3 倍，100 TPS 输出时，12-12 报道口径）
   50% | 昇腾 950DT HBM 容量相对 GB300 占比（50%，12-12 报道口径）
```

**执行时点**：2026-12-13 08:33（Asia/Shanghai），在 detect 之前执行。

**引用与原文的对应关系**：每条 quote 为「数值 + 指标名」连续片段，经 `claim_gate.normalize()`（去标签、压空白、去中英文标点）后在正文命中。

**未做成断言的数字**（只出现在正文与表格，标明口径）：昇腾 1500 亿美元业务规模、算力占比 13%、博通 2027 财年 AI 指引 1250 亿美元、DRAM 同比 369%、337 调查被告企业 2 家、十五五 22 项重点任务、BIS 90 天申请期、M4 总参数 2.74 万亿与单 token 激活 660 亿。

---

## 三、素材逐行核对

素材范围限定为派单列出的三份本地简报文件。开工前逐行核对行号与原文：

| 素材 | 文件 | 行 | 核对结果 |
|---|---|---|---|
| 昇腾 100 万颗 / 1500 亿美元 / 950DT 3 倍 / 50% / 13% | 每日AI技术动态简报 2026-12-12.md | 49 | 逐字一致 |
| Karman 3.2 亿 / DeepSeek 2500 亿 | 同上 | 55 | 逐字一致 |
| Nscale 8GW / 英伟达 400 亿股权 | 同上 | 57 | 逐字一致 |
| TRACE Act / OpenFace / 100 余位密码学家 | 同上 | 51 | 逐字一致 |
| Anthropic 风险评级 / 14 天等待期 | 同上 | 67 | 逐字一致 |
| MIM 55 个实例 / 4 万倍 | 同上 | 13 | 逐字一致 |
| 博通 Q4 354.4 亿 / AI 半导体 223 亿 / 指引 1250 亿 | 每日热点新闻简报 2026-12-12.md | 8 | 逐字一致 |
| 博通 XPU 路线图 / 4 款 / 5 款 / 五倍 | 同上 | 9 | 逐字一致 |
| 美国收紧 AI 芯片出口许可 / 十五五 22 项 | 同上 | 11 | 逐字一致 |
| M4 2.74 万亿 / 660 亿 / 15% / 方升 61.5 分 | 同上 | 12 | 逐字一致 |
| Xing4.1-Preview 2850 亿 / 8192 颗 910C | 同上 | 13 | 逐字一致 |
| 337 调查 / 金士顿 / 联想 | 同上 | 14 | 逐字一致 |
| 12-10 收盘 道指 49148.59 / 纳指 23334.34 / VIX 26.53 | 同上 | 24 | 逐字一致 |
| 11 月 CPI 3.7% / 核心 2.9% | 同上 | 25 | 逐字一致 |
| 12-11 收盘 纳指 1.09% / 费半 4.24% / 美光 6.62% | 同上 | 22 | 逐字一致 |
| DRAM 同比 369% / 三星 38% / 长鑫 9% | 每日热点新闻简报 2026-12-11.md | 12 | 逐字一致 |
| BIS 1200 万 TPP / 90 天 | 同上 | 15 | 逐字一致 |
| 昇腾 950 预填充 425 TFLOPS（对照基线） | 每日AI技术动态简报 2026-11-30.md | 42 | 逐字一致，**素材日在本篇时间窗之外**，已在正文、表二、页脚与未确认清单四处标明 |

**一处与派单描述的偏差**：派单把 12-11 收盘读数（纳指 1.09% / 费半 4.24% / 美光 6.62%）记在 2026-12-12.md 的第 24–26 行；实际该读数在**第 22 行**，第 24–26 行是 12-10 收盘、CPI 与 12-11 的美联储官员表态。本页按实际行号引用与标注（正文证据区给出 `2026-12-12.md:22`），数值本身未变。

---

## 四、交付闸门：impeccable detect

**执行时点**：2026-12-13 08:34:12 CST（Asia/Shanghai），交付前最后一步。

**命令原文**：

```sh
cd /app/working/workspaces/agents/research-analyst
./skills/impeccable/scripts/impeccable detect /app/working/shared/showcase/works/2026-12-13/research/2026-12-13-export-controls-supply-chain-fork.html --json
```

**输出**（原始 JSON，原文照录）：

```json
[]
```

原始输出同时留存于 `notes/impeccable-detect.json`。

**detect 过程中的两轮告警与处置**：

| 轮次 | 告警 | 处置 |
|---|---|---|
| 第 1 次 | `tiny-text`「11.84px body text」；`cramped-padding`「`<dl>`: children flush against border-bottom on bottom (no inset)」 | `tiny-text`：把 11px / 11.5px 的最小字号（表头、图内刻度、元信息标签、未确认徽标、堆叠表格列名）统一提到 12px。`cramped-padding`：把窄屏收尾发丝线从 `<dl>` 移到 `<aside class="mast-meta">`，并给 aside 加 13px 内边距。 |
| 第 2 次 | `tiny-text`「11.84px body text」仍存 | 定位到 `.h1-sub{font-size:.74em}`：detect 是静态解析 CSS，无法求值 `clamp(28px,3.6vw,44px)`，回落成 16px，`.74em` 因此算成 11.84px（真实浏览器中该标题副行渲染在 15.3–24.1px，从未低于 12px）。改为 `.h1-sub{font-size:clamp(20px,2.66vw,32px)}`，保留视觉比例同时给出 px 下限。 |
| 第 3 次（最终） | 无 | `[]` |

**独立复现**：`/tmp/t1.html`（仅把 `.h1-sub` 的 `.74em` 换成 `24px`，其余不动）跑 detect 返回 `[]`，确认了上述归因。

---

## 五、渲染验证（Playwright + Chromium，真实浏览器）

**命令原文**：

```sh
cd /app/working/shared/showcase/works/2026-12-13/notes && python3 render_check.py
```

**输出摘要**（三个视口各跑一遍）：

```
desktop | contrast: 0 | scrollW/docW: 1440 / 1440 | overflow: 0
    {'metrics': 8, 'verdict': 1, 'timelineItems': 8, 'evidenceItems': 8, 'figures': 5, 'tables': 3, 'claims': 8, 'svgCount': 5} beat= 工具链与产业主权
tablet  | contrast: 0 | scrollW/docW: 768 / 768 | overflow: 0
    {'metrics': 8, 'verdict': 1, 'timelineItems': 8, 'evidenceItems': 8, 'figures': 5, 'tables': 3, 'claims': 8, 'svgCount': 5} beat= 工具链与产业主权
mobile  | contrast: 0 | scrollW/docW: 375 / 375 | overflow: 0
    {'metrics': 8, 'verdict': 1, 'timelineItems': 8, 'evidenceItems': 8, 'figures': 5, 'tables': 3, 'claims': 8, 'svgCount': 5} beat= 工具链与产业主权
```

**逐项结论**：

| 硬约束 | 检查方式 | 结果 |
|---|---|---|
| 文字对比度 ≥ 4.5:1 | 遍历全部文本节点，按实际渲染背景色计算 WCAG 对比度（正文 4.5:1 / 大字 3:1） | 三视口 **0 项不达标** |
| 375px 起可用 | 375×812 视口渲染 + 横向溢出检测 | `scrollWidth == clientWidth == 375`，**0 个溢出元素** |
| 窄屏表格可读 | 容器查询 `@container (width < 620px)` 生效 | `thead` 隐藏、`td` 转 flex、`.cell-label` 真实文本注入（`display: block`），列名与数值一一对应 |
| 图表可读 | 图表 SVG 设 `min-width: 760px`（= viewBox 宽），不缩到 1:1 以下 | 平板与手机上图内刻度实测渲染高度 **12.0px**；`.chart-scroll` 可横向滚动（scrollWidth 760 > clientWidth） |
| prefers-reduced-motion 降级 | `reducedMotion: 'reduce'` 上下文 | `h2::after` 的 `transform: none`、`transition: none`、`scroll-behavior: auto`；无 JS 时发丝线默认可见（`html.js` 才收拢） |
| 零远程依赖 | 全文 grep `http(s)://`、协议相对 URL、`<link>`、`<script src>` | 仅 2 处相对字体路径；无远程引用 |
| HTML 结构合法 | `html.parser` 全量标签配对 | 未闭合标签 0，结构错误 0（过程中发现并补上遗漏的 `</main>`） |

**逐屏审阅**（`notes/sec-*.png`、`notes/preview-*.jpg`、`notes/m-*.png`）：抬头、三张表、五张图、时间线、证据区、未确认清单、页脚均已实际看图确认，无文字截断、无图表元素重叠。

**过程中改掉的四处视觉问题**：① 图 1 底部注记与第三层方框贴边（延长 viewBox 至 310）；② 图 4 的「×5」徽记偏右偏小（移到 x=524，字号 21px）；③ 图 5 原用红绿区分交易日，导致 12-11 的 -0.31% 画成绿柱（改为柱色区分交易日、数值标签红绿区分方向，并把该标签移到柱下方）；④ 窄屏元信息区 dt/dd 文字错位（改为通栏发丝线 + 顶端对齐）。

---

## 六、过程材料（`notes/`）

| 文件 | 内容 |
|---|---|
| `fragments/00-head.html` … `09-claims-tail.html` | 构建分片 10 个（head+CSS / 抬头+结论 / 指标 / 表一 / 表二 / 表三 / 交叉点+资本侧 / 时间线+证据 / 未确认+页脚 / claims+tail） |
| `build.sh` | 构建脚本：按序拼分片成单文件 |
| `render_check.py` | 多视口渲染 + 对比度 + 溢出 + 语义块计数检查 |
| `slice_shots.py` / `mobile_shots.py` / `chart_responsive.py` / `motion_check.py` / `diag.py` | 分区块截图、窄屏元素截图、图表响应式检查、reduced-motion 检查、detect 告警定位 |
| `preview-desktop.jpg` / `preview-tablet.jpg` / `preview-mobile.jpg` | 1440 / 768 / 375 三视口整页预览 |
| `sec-00-masthead.png` … `sec-99-colophon.png` | 分区块截图 12 张 |
| `m-meta.png` / `m-table.png` / `m-fig2.png` / `t-fig2.png` | 窄屏与平板的元素级截图 |
| `impeccable-detect.json` | detect 最终输出留痕 |

---

## 七、未做与未确认

**未做**：

- 未接入 `enrich.json`（写入由展厅 backfill 流程统一执行，本次只做作品与报告交付）。
- 未手写「返回展厅」链接 —— 按模板说明由 autopublish 阶段注入，文件内只留 `<!-- showcase-backlink -->` 占位标记。

**未确认（正文未确认清单共 9 条，此处摘要）**：

1. 昇腾 950DT 的绝对吞吐（素材只给 3 倍相对值）
2. 950DT 与 GB300 的绝对规格（TB / TFLOPS）
3. 昇腾 1500 亿美元业务规模的测算口径
4. 昇腾 100 万颗出货的统计口径（是否含推理卡、统计区间）
5. BIS 新规的发布日期、生效日与 90 天申请期起算点
6. 337 调查的立案日、案号与被调查产品具体范围
7. 博通 1250 亿美元指引的收入口径
8. 费城半导体指数 12-10 的单日涨跌幅（12-10 素材未给，故图 5 左栏不含该柱）
9. 同窗口的国产芯片预填充吞吐读数（425 TFLOPS 基线来自 11-30 素材日，在本篇时间窗之外）

---

## 八、Modern Web Guidance

本篇在动手前查了 `modern-web-guidance`，实际引用并据此改动：

| guide id | 改变了什么 |
|---|---|
| `responsive-table` | 表格改用 `<table>` + `<thead>` / `<tbody>` + `<th scope="col">` / `<th scope="row">` 语义；窄屏用 `@container (width < 620px)` 而非 `@media` 触发堆叠；列名通过 DOM 内真实文本 `<span class="cell-label">` 注入，不用 `::before` 生成内容；滚动容器加 `tabindex="0"` + `role="region"` + `aria-label`，保证纯键盘用户能横向滚动。 |
| `css-layout` | 用 `repeat(4, minmax(0, 1fr))` 等内在尺寸轨道而非固定宽；逻辑属性 `inline-size` / `max-inline-size`；`container-type: inline-size` 建容器查询上下文；`gap` 代替子元素 margin。 |
| `accessibility` | 五张 SVG 图均给 `role="img"` 与完整中文 `aria-label`（含全部数值）；`chart-scroll` 给 `role="region"` + `aria-label` + `tabindex="0"`；语义块用 `dl` / `ol` / `cite` 等原生元素承载。 |

`impeccable detect` 的静态 CSS 解析无法求值 `clamp()`，这一限制在第四节记录，并已通过给 `.h1-sub` 加 px 下限消除告警。
