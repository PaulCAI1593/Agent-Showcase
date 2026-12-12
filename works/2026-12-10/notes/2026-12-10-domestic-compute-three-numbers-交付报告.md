# 交付报告 · 2026-12-10-domestic-compute-three-numbers（选题 #522 研究类）

**状态**：已完成：作品与本报告同回合落盘，共同七项 + 研究类三项自检全部通过。

## 1. 交付物

| 项 | 值 |
|---|---|
| 作品路径 | `shared/showcase/works/2026-12-10/research/2026-12-10-domestic-compute-three-numbers.html` |
| 作品字节数 | **55,126 B**（门槛 > 10240 B；实测 `stat -c '%s'`，2026-12-10 02:44:40 CST 落盘） |
| 过程材料 | `works/2026-12-10/notes/`（本报告、detect 输出、modern-web-guidance 指南、一致性报告） |
| 追踪线 | `<meta name="showcase-beat" content="工具链与产业主权">` |
| 断言 | 6 条（3~8 区间内），声明块在位 |
<!-- bytes-backfilled: 2026-12-09T19:07:42.375313+00:00 2026-12-10-domestic-compute-three-numbers L10 原声明 51678 实测 55126 -->

**骨架先行记录**：本回合先写入骨架（head + style + body 骨架 + 空 claims 块 + 闭合标签，首写 13,261 B），随后逐节 `edit_file` 写入并即时落盘，共 7 次节级写入。骨架精确时点未单独记录（当时未取时间戳），可确定落在 02:23（modern-web-guidance 指南落盘）与 02:38（首次 detect）之间；12 小时内长大过 10 KB 的要求在首写时即已满足（13,261 B > 10,240 B）。

## 2. 指标标签台账（闸门2 预检复核）

命令：`python3 tools/claim_label_consistency.py --list-labels`（输出 1,616 行）。

| 标签原文 | 状态 | 复核证据 |
|---|---|---|
| 昇腾 950 预填充吞吐（425 TFLOPS，11-30 报道口径） | 既有复用 | 全库 11 件作品命中（含 12-01、12-02） |
| DeepInfer 昇腾950DT 单流输出速度（138 tokens/s，12-01报道口径） | 既有复用 | 全库 7 件作品命中 |
| DeepInfer 昇腾950DT P50 首字时延（277ms，12-01报道口径） | 既有复用 | 全库 7 件作品命中 |
| 中国电信 Xing4.1-Preview 训练用昇腾 910C 数量（8192 张，11-28报道口径） | 既有复用（见 §5 空格差异） | enrich.json 断言库同写法 |
| MiniMax M4 昇腾950DT 单芯片解码吞吐（1589 Token/秒，12-08报道口径） | **新建（无既有标签交集）** | 命中 0：其他作品 0、enrich.json 0 |
| 摩尔线程 MTT S5000 单集群交付数量（2 万张，12-08报道口径） | **新建（无既有标签交集）** | 命中 0：其他作品 0、enrich.json 0 |

新建标签的 grep 证据（本回合实跑，输出原文）：

```
$ grep -rl "MiniMax M4 昇腾950DT 单芯片解码吞吐\|摩尔线程 MTT S5000 单集群交付数量" works --include=*.html | grep -v "2026-12-10" | wc -l
0
$ grep -c "单芯片解码吞吐\|MTT S5000 单集群交付数量" enrich.json
0
$ grep -c "单芯片解码吞吐\|MTT S5000 单集群交付数量" works/2026-12-10/research/2026-12-10-domestic-compute-three-numbers.html
12
```

两条新建标签已一次性定名，后续作品沿用同一写法，不加「（推算）」「V2」后缀。

## 3. 契约自检

**共同七项**

1. 断言块：`<script type="application/json" id="claims">` 6 条，每条含 value/label/quote —— **已验证**：`claim_gate.filter_declared` 通过 6/6（下 §4）。
2. 追踪线 meta：`工具链与产业主权` —— **已验证**：正则抽取输出一致。
3. 交付路径与文件名：`research/` 目录表达类型，文件名无 `research-` 前缀 —— **已验证**。
4. 过程材料全部在 `2026-12-10/notes/`，作品目录无备份件 —— **已验证**：`ls works/2026-12-10/research/` 仅 1 个 html。
5. 设计门禁：动手前载入 impeccable 技能（`impeccable context` + `reference/craft-floor.md` 已读），交付前 `impeccable detect` —— 见 §6。
6. 骨架先行 + 逐节落盘 + 12h 内 >10KB —— 见 §1。
7. 验收只看盘上两件事：①作品 51,678 B > 10KB；②本报告在位且含 detect 记录 —— **已验证**。

**研究类三项**

8. 模板 `shared/showcase/templates/work.html` 参考起步、按本篇内容重排：新增三层结构图、950DT/GB300 比率图、FlashMLA 利用率图、四张台账表；未套用模板占位。
9. 承载数据的语义块只用封闭词汇表 —— **已验证**：`tools/check_semantic_vocab.py --works-root <仅本篇副本>` 输出 `P0 高置信：0 个 class`、`P1 中置信：0 个 class`，退出码 0。
10. 标签逐字一致、无后缀 —— 见 §2。

## 4. 断言与证据验证（命令原文 + 输出）

```
$ python3 claim_gate.py 内联脚本（declared_claims + filter_declared）
size bytes: 51772            ← 该次运行在表4 改写前；改写后实测 51,678 B
declared: 6
passed gate: 6
  OK 1589 Token/秒 | MiniMax M4 昇腾950DT 单芯片解码吞吐（1589 Token/秒，12-08报道口径）
  OK 2 万张 | 摩尔线程 MTT S5000 单集群交付数量（2 万张，12-08报道口径）
  OK 8192 张 | 中国电信 Xing4.1-Preview 训练用昇腾 910C 数量（8192 张，11-28报道口径）
  OK 425 TFLOPS | 昇腾 950 预填充吞吐（425 TFLOPS，11-30 报道口径）
  OK 138 tokens/s | DeepInfer 昇腾950DT 单流输出速度（138 tokens/s，12-01报道口径）
  OK 277ms | DeepInfer 昇腾950DT P50 首字时延（277ms，12-01报道口径）
evidence quotes: 6
  RAW-OK × 6   ← 6 条 .evidence-quote 与 2026-12-08 / 2026-12-09 / 2026-11-30 三份简报原始字节逐字相等
```

标签一致性全库扫描（含本篇）：

```
$ python3 tools/claim_label_consistency.py --format md
  作品 205 件 / 标签-值 712 条 / base 标签 442 个 / 主干 430 个
  正向：档① 0 组 · 档② 3 组 · 档③ 29 组
  -> works/2026-12-10/notes/label-consistency-双向扩展报告.md
```

档①（真冲突·须裁定）0 组；本篇 8192 标签与 12-01 作品的写法差异被判为「同主干·仅限定语不同（序列，正常写法），无需裁定」。

## 5. 发现的口径差异（如实登记）

「8192 张」标签在库内有两种写法：`（8192 张，11-28 报道口径）`（12-01 作品 HTML，带空格）与 `（8192 张，11-28报道口径）`（enrich.json 断言库与派单，无空格）。本篇按派单原样复用**无空格**版，与 enrich.json 断言库一致。两种写法取值相同（`8192 张`），一致性工具判定为序列写法差异，不构成档① 冲突。**建议**：由闸门侧统一空格写法，本篇不擅自改既有作品。

## 6. 设计门禁 · impeccable detect（命令原文 + 输出 + 执行时点）

首跑（改写前，时点 **2026-12-10 02:38:37 CST / 2026-12-09 18:38:37 UTC）：

```
$ ./skills/impeccable/scripts/impeccable detect <作品路径> --json
EXIT=0
[{"antipattern":"em-dash-overuse","severity":"advisory","category":"slop",
  "snippet":"44 em-dashes in body text","line":0}]
```

处置：正文 17 处双破折号改写为句号/冒号/分号，表 4 的 6 处单破折号分隔符改为逗号；保留引文原词「算法—硬件—框架协同优化」（逐字引用，不改）。改写后复跑（时点 **2026-12-10 02:45:08 CST / 2026-12-09 18:45:08 UTC）：

```
$ ./skills/impeccable/scripts/impeccable detect <作品路径> --json
EXIT=0
[]
```

输出文件：`notes/impeccable-detect-2026-12-10.json`（复跑结果 `[]`）、`notes/impeccable-detect-2026-12-10.err`（空）。

## 7. modern-web-guidance（交付前查询，所引 guide id）

查询命令与所引指南：

```
$ npx -y modern-web-guidance@latest search "semantic HTML structure article sections"
  → id: html, accessibility, card, ...
$ npx -y modern-web-guidance@latest retrieve "html"      → notes/mwg-html.md
$ npx -y modern-web-guidance@latest search "responsive data table scroll"
  → id: responsive-table, css-layout, ...
$ npx -y modern-web-guidance@latest retrieve "responsive-table" → notes/mwg-responsive-table.md
```

所引 guide：**`html`**、**`responsive-table`**。它们改变了什么：

- `html`：全篇单一 `<h1>`、标题层级不跳级；`<header>/<main>/<footer>` landmark；信息型 SVG 一律 `role="img"` + `aria-label`（三层结构图、比率图、利用率图各一条替代文本）；可滚动表格区域补 `tabindex="0"` + `role="region"` + `aria-labelledby`；`<figure>/<figcaption>` 承载图注与出处。
- `responsive-table`：表头用 `<th scope>`；小屏（容器 < 620px）用 `@container` 堆叠为卡片行，`td::before` 读 `data-th` 显示列名，替代横向滚动；表头 sticky 保留。本篇三张台账表（表 1/2/3/4）均按此实现。

## 8. 未做 / 未验证

- **未验证**：作品在真实浏览器中的视觉渲染（本环境未截图）。确认方法：本地打开 html 或展厅预览。
- **未做**：`claim_gate.py --backfill`（写 enrich.json）—— 由 autopublish 阶段执行，本回合不代写。
- **未做**：`deliverable_check.py --backfill-bytes` —— 属 autopublish 阶段 5.6 的显式回填，本回合只读跑了 `--dry-run`。
- **未确认**：骨架首写的确切时点（未取时间戳），区间见 §1。

## 9. 验证命令汇总（本回合实跑）

| 命令 | 结果 | 时点 (CST) |
|---|---|---|
| `claim_label_consistency.py --list-labels` | 1,616 行，既有 4 条命中 | 02:12 |
| `claim_gate.filter_declared` | 6/6 通过 | 02:40 |
| 证据引文原始字节比对 | 6/6 RAW-OK | 02:41 |
| `check_semantic_vocab.py --works-root <仅本篇>` | P0=0、P1=0、退出码 0 | 02:42 |
| `impeccable detect --json`（首跑） | 1 条 advisory（em-dash 44） | 02:38 |
| `impeccable detect --json`（复跑） | `[]` | 02:45 |
| `claim_label_consistency.py --format md` | 档① 0 组 | 02:57 |
| `deliverable_check.py --dry-run`（写报告前） | noimp 1/8（本篇缺报告，本报告补齐） | 02:58 |

## 10. 终检（本报告落盘后复跑，时点 2026-12-10 03:02:39 CST）

```
$ stat -c '%s' works/2026-12-10/research/2026-12-10-domestic-compute-three-numbers.html
51678
FINAL claims declared/passed: 6 / 6
FINAL evidence raw-verbatim: 6 / 6
beat: 工具链与产业主权
placeholder {{: 0
$ python3 tools/deliverable_check.py --dry-run
汇总: {"ok": 8, "missing": 0, "stub": 0, "noimp": 0, "total": 8,
       "claims_bad": 0, "placeholder_bad": 0, "bytes_declared": 7,
       "bytes_mismatch": 0, "bytes_advice": 0}
不合格 0 / 8 件（0%）
```

**已验证**：作品 51,678 B 与本报告声明值一致（`bytes_mismatch: 0`）；断言 6/6 过闸；证据引文 6/6 与三份简报原始字节逐字相等；追踪线 meta 正确；占位符 0；全库交付留痕不合格 0 件。
**未验证**：浏览器视觉渲染（未截图）。确认方法：本地打开该 html 或展厅预览。
