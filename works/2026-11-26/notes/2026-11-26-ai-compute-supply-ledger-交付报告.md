# 2026-11-26 AI 算力供给台账 · 交付报告（留痕补做）

- 作品：`works/2026-11-26/creative/2026-11-26-ai-compute-supply-ledger.html`
- 报告：`works/2026-11-26/notes/2026-11-26-ai-compute-supply-ledger-交付报告.md`
- 补做单：2026-11-29 留痕补做（只交报告，不动作品本体）
- 报告生成时点：2026-11-29 14:27–14:31 北京时间
- 口径：只写实测数字与命令原文。不改版式、不改数值、不改 claims、不联网、不跑全量门禁。

---

## 0. 结论先行

- **交付时未跑 detect，本次补跑于 2026-11-29 14:27:05 北京时间。** 本件在交付当时没有任何 impeccable / design_scan 留痕；本报告第五节记录的是补跑结果，不是当初的记录。
- **findings：design_scan 0 条；impeccable detect 0 条。** 两条均为本次补跑的实测输出。
- **作品本体未被本单改动**：交付版 sha256 前后一致；`git status --porcelain -- works/2026-11-26/creative/2026-11-26-ai-compute-supply-ledger.html` 输出为空。本次 `git status` 只有报告 md 一个 `M`。

---

## 一、交付路径与实测字节数

命令原文：

```bash
stat -c "%n | %s bytes | mtime %y" /app/working/shared/showcase/works/2026-11-26/creative/2026-11-26-ai-compute-supply-ledger.html
```

输出原文：

```
/app/working/shared/showcase/works/2026-11-26/creative/2026-11-26-ai-compute-supply-ledger.html | 118144 bytes | mtime 2026-11-29 01:50:25.665937591 +0000
```

| 项 | 实测值 |
|---|---|
| 交付路径 | `works/2026-11-26/creative/2026-11-26-ai-compute-supply-ledger.html` |
| 字节数 | **118144 bytes** |
| mtime | 2026-11-29 01:50:25 +0000（= 2026-11-29 09:50:25 北京时间） |
| 行数 | 1555 行 |
| sha256 | `9557ee07e240702a54f41ae3a46e1abb3f9dc0e90ce900a40e6b0e47c0ab8ec8` |

补做前后复测：本单执行结束时重算 sha256，仍为 `9557ee07…0ab8ec8`，与执行前一致；`git -c safe.directory=… status --porcelain -- works/2026-11-26/creative/2026-11-26-ai-compute-supply-ledger.html` 输出为空。结论：本单未改动作品。

---

## 二、结构实测（章节数／交互数／SVG 数）

计数脚本口径：对交付版原文做正则计数，逐项给出模式。

| 指标 | 实测 | 计数模式 / 位置 |
|---|---|---|
| 章节数 `<section class="chapter">` | **6** | `L734 ch-permit`、`L832 ch-chip`、`L957 ch-machine`、`L1031 ch-power`、`L1065 ch-map`、`L1216 ch-close` |
| 二级标题 `<h2>` | **6** | L737 一纸许可 / L835 一颗芯片 / L960 一台机器 / L1034 一度电 / L1068 谁在供货 / L1219 交割单 |
| 三级标题 `<h3>` | **14** | `re.findall(r'<h3\b[^>]*>(.*?)</h3>')` |
| 交互 `addEventListener` | **13** | L675（showcase-backlink-js 内 DOMContentLoaded）+ 主脚本 12 处：L1330、L1366、L1373、L1376、L1397、L1488、L1498、L1511、L1512、L1542、L1546、L1547 |
| SVG `<svg>` 开／闭 | **11 / 11** | 开闭配对，无悬空标签 |
| claims 块 | `<script type="application/json" id="claims">`，L1279–L1290，JSON 数组 8 条 | 见第三节 |

交互明细（13 处）：返回顶部按钮 click、章节切换 click、时间轴 input + change、两处按钮 click、VRAM 滑块 input、供应链节点 click + keydown、按钮 click、视频 play + pause 两个状态回调。

---

## 三、claims 逐条（label／value／quote／正文命中位置）

数据源：`works/2026-11-26/creative/2026-11-26-ai-compute-supply-ledger.html` L1279–L1290 的 `<script type="application/json" id="claims">`，共 **8 条**（契约要求 3–8 条，达标）。

**命中口径说明（重要）**：8 条 quote 作为**连续字符串**在正文中**不是单行出现**。正文中 quote 由相邻两行拼成：上一行是 `<span class="metric-value">…</span>`，下一行是 `<span class="metric-label">…</span>`；去掉 HTML 标签、把两行用一个空格连接后，与 quote **逐字一致**。逐条验证结果如下（行号为交付版原文行号）。

| # | value | label | quote | 正文命中位置（value 行 + label 行） |
|---|---|---|---|---|
| 1 | 87.9 万块 | 美国对华 AI 芯片许可批准量（截至 2026-05，11-19 众议院外委会披露） | `87.9 万块 美国对华 AI 芯片许可批准量（截至 2026-05，11-19 众议院外委会披露）` | **L801–L802**（首屏 `.readout__metrics` 第 1 个 `.metric`）；重复 **L1083–L1084**（`ch-map` 许可面板）。label 仅出现在 L802、L1084 |
| 2 | 五国 | 纳入先进半导体出口许可范围的国家数（马来西亚、新加坡、印尼、泰国、巴西） | `五国 纳入先进半导体出口许可范围的国家数（马来西亚、新加坡、印尼、泰国、巴西）` | **L805–L806**；重复 **L1087–L1088**（许可面板）。label 仅出现在 L806、L1088 |
| 3 | 1200 万 TPP | BIS 逐案许可算力门槛（1200 万 TPP 聚合算力） | `1200 万 TPP BIS 逐案许可算力门槛（1200 万 TPP 聚合算力）` | **L809–L810**；重复 **L1091–L1092**（许可面板）。label 仅出现在 L810、L1092 |
| 4 | 532 亿块 | 10 月集成电路产量（11-19 国家统计局口径） | `532 亿块 10 月集成电路产量（11-19 国家统计局口径）` | **L1105–L1106**（`ch-map` 设计代工面板）。唯一命中，label 仅在 L1106 |
| 5 | 56 万颗 | 平头哥自研AI芯片累计出货量（11-13报道口径） | `56 万颗 平头哥自研AI芯片累计出货量（11-13报道口径）` | **L932–L933**（`ch-chip` `.grid-metrics`）。label 仅在 L933。value 另见 L886（stage facts）、L1236、L1250（交割单） |
| 6 | 3 倍 | 平头哥真武 V900 算力相对前代倍数（3 倍口径） | `3 倍 平头哥真武 V900 算力相对前代倍数（3 倍口径）` | **L924–L925**（`ch-chip` `.grid-metrics`）。label 仅在 L925。value 另见 L884（stage facts）、L1157（整机面板） |
| 7 | 216GB | 平头哥真武 V900 单卡显存容量（216GB 口径） | `216GB 平头哥真武 V900 单卡显存容量（216GB 口径）` | **L928–L929**（`ch-chip` `.grid-metrics`）。label 仅在 L929。value 另见 L718（链导航）、L885、L986／L991（显存货架）、L1153、L1242 |
| 8 | 50 万卡 | 阿里云 AI 超节点单集群最大扩展卡数（50 万卡口径） | `50 万卡 阿里云 AI 超节点单集群最大扩展卡数（50 万卡口径）` | **L1010–L1011**（`ch-power` `.grid-metrics`）；重复 **L1149–L1150**（整机面板）。label 仅出现在 L1011、L1150 |

校验方法：用 Python 逐条把正文每行去标签后与 quote 做「相邻两行拼接 == quote」的全行扫描（扫描范围 L1–L1278，即 claims 块之前）。结果 8/8 命中，单行直接命中 0 条（符合上面的口径说明）。

契约对照：`_private/dispatch-contract-2026-10-29.md` 第 1 条要求「quote 必须在本文件里逐字存在」。本件 quote 在文件内的逐字存在位置是 claims 块 L1281–L1288；在正文中的逐字存在形式是上表的相邻两行拼接。

---

## 四、追踪线 showcase-beat

取值（`grep` 原文）：

```html
<meta name="showcase-beat" content="工具链与产业主权">
```

封闭集核对：契约第 2 条列出 13 条封闭集 —— 地缘与能源 / 开源 vs 闭源之争 / 厂商与算力权力 / 宏观利率与股市 / Agent 与编排 / 估值与资本 / 应用落地 / 就业与劳动 / 安全与治理 / 算力·能耗·环境 / **工具链与产业主权** / 机器人与具身 / 成本与普惠。

结论：`工具链与产业主权` **在 13 条封闭集内**，一篇只属一条，合规。

---

## 五、impeccable 门禁记录（CLI 仅 detect）

### 5.1 诚实声明

**交付时未跑，本次补跑于 2026-11-29 14:27:05 北京时间。**

本件在交付当时没有跑过 detect，也没有留下任何 detect 产物。本节的全部命令与输出都是 2026-11-29 补做单执行的，**不得当作交付当时的留痕**。判定依据：

1. 补做前的报告骨架（892 字节）第五节只有括号内的占位提示语「命令原文＋输出＋执行时点」，没有任何命令、输出或时点，即留痕从未填写。
2. `git log -- works/2026-11-26/notes/2026-11-26-ai-compute-supply-ledger-交付报告.md` 只有 **1 条**提交：`c5c04f8 | 2026-11-29 06:15:26 +0000 | chore(weekly): 周度发布审查 2026-11-29（G2标签修正+署名补齐+补做报告留痕+publish-watch）`，内容即该骨架。
3. `works/2026-11-26/notes/` 内 484／486 件有 `484-impeccable-detect.json`、`impeccable-detect-486.txt`、`impeccable-detect-486-first-run.txt` 等产物；`/tmp/impeccable-detect-*` 只有 485／487／488 三组。**本件没有任何 detect 产物。**
4. `works/2026-11-26/notes/2026-11-26-484-交付报告.md` 第 9 节引用的 `verify_deliverables.py --date 2026-11-26` 输出原文，把本件列在「缺留痕（作品在盘、报告未落）」下：`- 2026-11-26-ai-compute-supply-ledger`。

### 5.2 能力边界

本项目 impeccable 启动器只有 `detect` 子命令。实测 `impeccable --help` 的 `Commands:` 段为 `detect` / `ignores` / `help` / `install` / `link` / `update` / `check` / `telemetry`，**没有 `audit`、没有 `polish`**。本报告只跑 `detect`，未调用不存在的子命令，因此不存在「报错文件当执行证据」的情况。

- 启动器：`/root/.impeccable/bin/0.1.17/impeccable`
- `impeccable --version` 输出：`0.1.17+engine`
- 执行时点：2026-11-29 14:27:05–14:27:06 北京时间

### 5.3 命令与输出原文

**① 单件设计门禁 detect（派单指定命令，带 `file:` 前缀）**

执行时点：2026-11-29 14:27:05 北京时间

```bash
cd /app/working/shared/showcase && python3 tools/design_scan.py --scope file:works/2026-11-26/creative/2026-11-26-ai-compute-supply-ledger.html
```

退出码 `0`。输出原文：

```
扫描 1 件作品 · findings 0 条 · 涉及 0 件
严重度分布: {}
规则 Top:

（非全量扫描：只报告，不比棘轮）
```

`--scope` 带 `file:` 前缀，输出首行「扫描 1 件作品」证明走的是单件分支，不是全量。

**② impeccable detect（文本模式）**

执行时点：2026-11-29 14:27:05 北京时间

```bash
/root/.impeccable/bin/0.1.17/impeccable detect /app/working/shared/showcase/works/2026-11-26/creative/2026-11-26-ai-compute-supply-ledger.html
```

退出码 `0`。stdout 空串，stderr 空串（`''` / `''`）。按 `impeccable detect --help` 的 `Exit status` 段：`0 = Scan completed with no primary findings`。

**③ impeccable detect --json**

执行时点：2026-11-29 14:27:06 北京时间

```bash
/root/.impeccable/bin/0.1.17/impeccable detect --json /app/working/shared/showcase/works/2026-11-26/creative/2026-11-26-ai-compute-supply-ledger.html
```

退出码 `0`。stdout 原文：

```
[]
```

### 5.4 零结果的可用性验证（排除假阴性）

为确认「0 条」不是工具失效，我用同一个启动器扫了一个我临时造的反例 `/tmp/_impeccable_sanity_check.html`（`font-size:9px` 正文、`font-size:6px` 段落、`#bbb` 文字压 `#fff` 背景）：

```bash
impeccable detect --json --no-config /tmp/_impeccable_sanity_check.html
```

退出码 `2`，findings **6** 条。

```bash
cd /app/working/shared/showcase && python3 tools/design_scan.py --scope file:/tmp/_impeccable_sanity_check.html
```

输出原文：

```
扫描 1 件作品 · findings 6 条 · 涉及 1 件
严重度分布: {'warning': 6}
对比度分档: {'<2:1 几乎不可读': 3}
规则 Top:
       3  low-contrast
       3  undersized-ui-text

（非全量扫描：只报告，不比棘轮）
```

结论：两条命令在有缺陷的文件上都能报出问题，因此在本件上报 0 是真实结果。反例文件已 `rm -f` 删除，未写入作品目录，也未写入 `notes/`。

---

## 六、findings 账目

| 检查 | findings 数 | 修了 / 没修 |
|---|---|---|
| `design_scan.py --scope file:…` | **0** | 无条目可列 |
| `impeccable detect`（文本） | **0** | 无条目可列 |
| `impeccable detect --json` | **0**（`[]`） | 无条目可列 |

findings 全为 0，因此不存在「修了还是没修、没修的原因」需要逐条说明的条目。

---

## 七、未做与待确认

**未做**

- 未改作品本体（版式、数值、claims 均未动）。sha256 前后一致，`git status` 干净。
- 未跑全量 `design_scan.py --scope all`。本单只要求单件。
- 未跑视口／渲染实测、未截图。本单只要求留痕报告。
- 未在作品目录或 `notes/` 写任何 `.bak` 备份。本单没有需要备份的改动。

**待确认**

- 本件 mtime 为 2026-11-29 01:50:25 +0000（北京时间 09:50:25），晚于原定 11-26 交付。最后一次改动由谁、为改什么而做，本单未确认 —— 确认方法：查 `git log -p -- works/2026-11-26/creative/2026-11-26-ai-compute-supply-ledger.html`。
- 若总指挥复核时需要把本节命令重跑一遍核对，命令与输出原文已逐字写在 5.3，可直接复跑比对。

---

*本报告由绘界（creative-designer）于 2026-11-29 14:27–14:31 北京时间补做。所有命令与输出均为实跑结果，未改动作品本体。*
