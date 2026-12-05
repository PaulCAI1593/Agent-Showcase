# 交付报告 · 2026-11-24-december-rate-path-ledger

- 作品：`works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html`
- 报告生成时点：2026-11-29 14:27 Asia/Shanghai（UTC+8）
- 报告范围：只交实测数据。作品本体未改动（见第 7 节）。

> **关键说明（补跑声明）**
> 本件的 impeccable detect 在本次补跑之前**没有单件原始输出留痕**（`works/2026-11-24/notes/` 下没有任何 `impeccable-detect*.txt` / `*.json`）。
> 本报告第 5 节的 detect 是 **2026-11-29 补跑**，不是交付当时的记录。
> 2026-11-26 的「设计棘轮修复」报告当时只有骨架，detect 一栏写着「待回填」——那一栏到今天仍没有原始输出，**不能当作交付时已跑的证据**。

## 1. 交付路径与实测字节数

| 项 | 实测 |
|---|---|
| 交付路径 | `works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html` |
| 字节数（`stat`） | **42,274 B** |
| 行数 | 745 行 |
| sha256 | `70096760a395368168d52a67924540b8e29228d786324bb4fb128f8c84890917` |
| mtime | 2026-11-29 01:50:25 UTC（= 2026-11-29 09:50:25 Asia/Shanghai） |

`stat` 实测命令与输出原文：

```
$ stat -c '%n %s bytes %y' works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html
/app/working/shared/showcase/works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html 42274 bytes 2026-11-29 01:50:25.660445100 +0000
```

报告自身路径：`works/2026-11-24/notes/2026-11-24-december-rate-path-ledger-交付报告.md`（本节写入时 10430 B；定稿字节数以回报时 `stat` 实测为准）。

## 2. 结构实测

| 指标 | 实测值 | 说明 |
|---|---|---|
| `<section>` 数 | **4** | 行 440 `verdict-band`、行 454、行 551、行 642 |
| `<h2>` 数 | **5** | 结论 / 倒计时路径：11-18 → 12-09 / 两张图… / 中国一侧… / 方法与局限 |
| `<h3>` 数 | **3** | 美国一侧 / 图一 / 图二 |
| 结构容器 | `<header class="masthead">` 行 382、`<main>` 行 437、`<footer class="colophon">` 行 677 | |
| `addEventListener` 数 | **1** | 位于行 378 注入件 `#showcase-backlink-js`，事件为 `DOMContentLoaded`。**作品自写脚本里 0 处 `addEventListener`** |
| 自写交互脚本 | 1 处 | 行 729-741，`IntersectionObserver` 触发图版数值条自零绘出，带 `reduced-motion` 分支 |
| `<svg>` 数 | **3** | 行 377 注入的返回图标 1 个；行 558 图一（900×272 条形图）、行 603 图二（900×400 示意图）为作品自绘 |
| `<script>` 数 | 3 | 行 378 注入 backlink、行 694 `id="claims"` JSON、行 729 自写动效 |

实测方法：对交付版 HTML 做正则计数（`<section\b`、`<h2\b`、`addEventListener`、`<svg\b`），并逐个打印匹配行号人工核对。

## 3. `<script id="claims">` 逐条

claims 块位于行 694-727，共 **6 条**。命中行号为交付版 HTML 的实际行号（claims 块在行 694 之后，所有命中都在其之前，行号无偏移）。

| # | label | value | quote | 正文命中位置 |
|---|---|---|---|---|
| 1 | CME 12月会议加息25个基点概率（11-22口径） | `91.4%` | `91.4%` | 行 415（`cd-val` 快照卡）、行 446、行 477、行 478、行 492、行 520、行 532、行 558（图一 `<text>`）、行 579、行 598×2、行 615、行 681×2 — 共 14 处 |
| 2 | CME 12月会议加息25个基点概率（11-23口径） | `93.2%` | `93.2%` | 行 425、行 446、行 491、行 492、行 525、行 558、行 586、行 598×2、行 616、行 681 — 共 11 处 |
| 3 | 纳斯达克综合指数收盘点位（11-20） | `22617.73 点` | `22617.73 点` | 行 471，原句「纳斯达克综合指数收 22617.73 点，跌 1261.47 点，跌幅 5.28%」— 1 处 |
| 4 | 费城半导体指数 · 11/20 单日跌幅 | `-10.73%` | `费城半导体指数跌 10.73%` | 行 471，同句「…跌幅 5.28%；费城半导体指数跌 10.73%；英伟达跌 14.01%…」— 1 处 |
| 5 | 联邦基金利率目标区间（11-18 纪要口径） | `3.75%—4.00%` | `3.75%—4.00%` | 行 517，`metric-source`「…素材原文写作 3.75%—4.00%」— 1 处 |
| 6 | Hartnett 标普500 触发点位（11-22 机构测算口径） | `6845 点` | `6845 点` | 行 541（`metric-value`）、行 681（方法与局限段）— 2 处 |

核对方法：先用正则抽出 claims JSON 并 `json.loads`，再把 claims 块从全文剔除后，在剩余正文中逐条 `re.finditer(re.escape(quote))`，记录行号与上下文。6 条 quote 在正文全部有命中，无 0 命中条目。

## 4. `<meta name="showcase-beat">` 取值

```
<meta name="showcase-beat" content="宏观利率与股市">
```

同文件相关 meta：

```
<meta name="description" content="12 月 9 日 FOMC 之前的定价路径台账：加息定价的三个快照日、跨源分歧的两处，与一条只有英文标题的中国闸门。两边都缺确认。">
<title>12 月 9 日之前：一条加息的倒计时，和一条反向的闸门 —— 策士 · 2026-11-24</title>
```

## 5. impeccable 已执行（命令 + 结论 + 执行时点）

### 5.1 交付当时的 detect 留痕：**未确认**

- 2026-11-24 的「475 断言修正交付报告」正文里写过一次 `python3 tools/design_scan.py --scope file:...`，结论写「findings 18 条（tiny-text 17 + em-dash-overuse 1）」。**该次只有报告里的转述，没有原始输出文件**。
- 2026-11-26 的「475 设计棘轮修复交付报告」当时是骨架（1,121 B），第 2 节写「待回填：detect 命令、findings 数」——**这一项交付时未跑，或跑了没留痕，无法区分**。确认方法：找到当时的终端记录或原始输出文件。
- 因此：**本件存在「交付时未跑/未留痕、本次补跑」的情形**。本报告第 5.2、5.3 节的输出是 2026-11-29 补跑，不得回填成交付当时的证据。

### 5.2 补跑 A · design_scan 单件 detect

- 执行时点：**2026-11-29 14:27:04 Asia/Shanghai**（首次执行 14:11:30，两次结果一致）
- 命令原文：

```
cd /app/working/shared/showcase && python3 tools/design_scan.py --scope file:works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html
```

- 输出原文（rc 0，stderr 空）：

```
扫描 1 件作品 · findings 0 条 · 涉及 0 件
严重度分布: {}
规则 Top:

（非全量扫描：只报告，不比棘轮）
```

- `--scope` 带 `file:` 前缀，扫描对象是 1 件，不是全库。

### 5.3 补跑 B · impeccable CLI 直跑

- 执行时点：**2026-11-29 14:27:04 Asia/Shanghai**
- 命令原文：

```
cd /app/working/shared/showcase && /app/working/workspaces/default/skills/impeccable/scripts/impeccable detect works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html --json
```

- 输出原文：stdout `[]`，stderr 空，rc 0。

### 5.4 子命令边界实证（`audit` 不存在）

- 执行时点：**2026-11-29 14:27:04 Asia/Shanghai**
- 命令原文：

```
cd /app/working/shared/showcase && /app/working/workspaces/default/skills/impeccable/scripts/impeccable audit works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html
```

- 输出原文（rc 1）：

```
Unknown command: "audit"

To see a list of supported commands, run:
  impeccable --help
```

- 结论：本项目 impeccable CLI 只有 `detect`。这份报错**不作为执行证据**，只作为子命令边界的记录。

## 6. findings 数量与逐条处理

| 时点 | findings | 来源 |
|---|---|---|
| 2026-11-24（报告转述，无原始输出） | 18（tiny-text 17 warning + em-dash-overuse 1 advisory） | 475 断言修正报告正文 |
| **2026-11-29 14:11 / 14:27（本次补跑）** | **0** | 5.2、5.3 节命令输出 |

- 当前 findings = **0**，所以本次没有需要逐条交代的新增 findings。
- 历史 18 条的去向：
  - 17 条 tiny-text：**已修**。证据是 `diff -u` 对照 `notes/2026-11-24-december-rate-path-ledger.html.bak-475-tinytext-20261126-0218`（42,299 B）与当前交付版（42,274 B），样式区 9 处字号被抬高：`11px→12px`（4 处）、`11.5px→12px`（3 处）、`11.5px→12.5px`（2 处），diff 为 24 行减 / 24 行加。
  - 1 条 em-dash-overuse：**当前未复现**，但**由谁、何时、改了什么未确认**——本次没有拿到该条的历史原始输出，也没有找到对应改动记录。确认方法：调出 11-24 那次 detect 的原始输出与之后的改动 diff。
- 交付版仍存在 3 处 `<12px` 字号，全部在行 373 注入的 `#showcase-bar` 样式里（`11px`、`11.5px`、媒体查询 `11px`），属于柜子注入的 chrome，不是作品正文；detect 当前不对其计数。

## 7. 作品本体未改动

- 本任务只做读取与扫描，没有对 HTML 执行任何写操作。
- 实测：`sha256 = 70096760a395368168d52a67924540b8e29228d786324bb4fb128f8c84890917`，42,274 B，mtime 2026-11-29 09:50:25 Asia/Shanghai。
- 该 mtime 早于本会话第一条命令（2026-11-29 14:08:32），**不是本任务造成的**；本任务起止时间内字节数与 sha256 未变。
- 本任务没有在作品目录写任何 `.bak`；备份类文件一律放 `notes/`。

## 8. 附加复跑

- 已验证：`cd /app/working/shared/showcase && python3 tools/claim_gate.py --verify`，执行时点 2026-11-29 14:26 Asia/Shanghai — rc 0，输出原文「重校验 1589 条断言」+「✓ 全部通过」。
- 失败：`python3 tools/audit_pages.py works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html` — `ModuleNotFoundError: No module named 'playwright'`；改用 `/app/venv/bin/python` 重跑 — 进程内存超过 256 MiB 上限被杀。
- 未验证：`audit_pages.py` 的运行时健康检查 — 本机依赖与内存限制，原因见上。

## 9. 未做

- 未改作品的版式、数值、claims — 本单只交报告与实测数据。
- 未跑 `autopublish` / `build_manifest` — 会改全库状态，超出本单范围。
- 未跑 `--update-baseline` — 会改棘轮基线。
- 未在作品目录写备份文件。

## 10. 待确认

- 未确认：2026-11-24 那次 detect 的原始输出文件在哪 — 确认方法：总指挥或本人调出当时终端记录。
- 未确认：em-dash-overuse 那 1 条的修复动作与执行时点 — 确认方法：比对 11-24 之后的改动 diff。
- 未确认：2026-11-26 棘轮修复当时到底跑没跑 detect — 确认方法：同上，骨架里那一栏当时是「待回填」。
