# #474《开源权重到开源系统》标签同义分叉 · 更正交付报告

> **性质**：作者（创艺）的**更正交付报告**。
> **落盘**：2026-11-24（Asia/Shanghai）08:28–08:35，`works/2026-11-24/notes/2026-11-24-open-weight-to-open-system-474-标签更正-交付报告.md`。
> **派单**：`works/2026-11-24/notes/474-标签同义分叉-更正单（待发创艺）.md`。
> **改动范围**：只改 `<script id="claims">` 中 3 个 `label` 字符串。**作品本体（版式／交互／数值／quote）一个字节未动。**
> **截止**：2026-11-24 14:00，本单实际完成于 08:35（Asia/Shanghai），早于截止。

---

## 1. 作品基本信息与指纹

### 1.1 路径／体积／类型

| 项 | 值 | 来源 |
|---|---|---|
| 路径 | `works/2026-11-24/creative/2026-11-24-open-weight-to-open-system.html` | 派单指定 |
| **体积（改后，当前）** | **44,464 B** | `stat -c '%s'`／`wc -c` 实测 |
| 体积（改前） | **44,414 B** | 同上，改动前实测 |
| 净增 | **+50 B** | 与 3 个 label 改动的 UTF-8 字节增量逐字吻合，见 §3.3 |
| 字符数（改后 / 改前） | 41,570 / 41,544 | `python3 -c` 实测 |
| 类型 | 创意类 | 派单定性 |

### 1.2 指纹（改后 / 改前）

```
改后  path   : /app/working/shared/showcase/works/2026-11-24/creative/2026-11-24-open-weight-to-open-system.html
改后  bytes  : 44464
改后  chars  : 41570
改后  sha256 : 63c2c7bce6137bcd5cdbed112b966ba3018be4423da2736efad85059936664d9
改后  md5    : b329dafe8601684d2946f45b7f9cf8a3

改前  bytes  : 44414
改前  chars  : 41544
改前  sha256 : a2eb4ed0fbbd4f61d94d8f8c62184059784ba4508cb97b15de5f0c8be23d7bf6
改前  md5    : 971f27ef289232e70c6c98eeefe8108a
```

### 1.3 体积口径差异说明（派单写 40,800 B，实测 44,414 B）

派单实测事实写「40,800 B」，改动前实测为 **44,414 B**，差异 **+3,614 B**。

**原因已查明，非本单引入**：作品在派单成文之后（11-23 19:09:39）被 `showcase-backlink` 注入流程追加了两块内容 —— `<!-- showcase-backlink -->` 样式与固定回链 `<a id="showcase-backlink">`，连同其判定脚本共 **8 行**。该动作由展厅自身流程执行，不属本单改动范围。

证据（`diff` 改前版本与 `works/2026-11-24/creative/2026-11-24-open-weight-to-open-system.html.bak.20261123-190939`，后者是注入前版本）：

```
373a374,381
> <!-- showcase-backlink -->
> <style>#showcase-bar{...}</style>
> <div id="showcase-bar">...</div>
> <!-- showcase-backlink -->
> <style>#showcase-backlink{...}</style>
> <a id="showcase-backlink" href="../../../index.html" aria-label="返回档案柜">...</a>
> <script id="showcase-backlink-js">(...)</script>
```

同一佐证：`addEventListener` 出现次数 注入前 = 15、注入后 = 16（回链脚本内含 1 处 `DOMContentLoaded` 监听）。派单写的「15 处交互」对应注入前口径，**注入后为 16 处**。该差异不影响任何闸门判定，§6 已按注入后口径复测。

---

## 2. 本次改动：只改 3 个 label 字符串

### 2.1 逐条改动

| # | 改前 label | 改后 label | 判定依据 |
|---|---|---|---|
| 1 | `混元 Hy4 总参数` | **`混元 Hy4正式版总参数`** | 全库既有原文，**逐字照抄、不加日期后缀** |
| 2 | `混元 Hy4 激活参数` | **`混元 Hy4 激活参数（49B 口径）`** | 补口径后缀 |
| 3 | `混元 Hy4 上下文长度` | **`混元 Hy4 上下文长度（100 万 Token 口径）`** | 补口径后缀 |

### 2.2 改动 diff（全文唯一差异，共 3 行）

```diff
856,858c856,858
<  {"value":"770B","label":"混元 Hy4 总参数","quote":"总参数 770B"},
<  {"value":"49B","label":"混元 Hy4 激活参数","quote":"激活 49B"},
<  {"value":"100 万 Token","label":"混元 Hy4 上下文长度","quote":"上下文突破 100 万 Token"},
---
>  {"value":"770B","label":"混元 Hy4正式版总参数","quote":"总参数 770B"},
>  {"value":"49B","label":"混元 Hy4 激活参数（49B 口径）","quote":"激活 49B"},
>  {"value":"100 万 Token","label":"混元 Hy4 上下文长度（100 万 Token 口径）","quote":"上下文突破 100 万 Token"},
```

`diff` 统计：`6`（3 行删除 + 3 行新增）。**除这 3 行外，全文件逐字节一致。**

### 2.3 value 与 quote 一律未动

改后 8 条断言的 `value` 与 `quote` 字段，逐字与改前相同（见上 diff：变化只发生在 `"label":"…"` 键值内，逗号前后相邻字段未被触碰）。

### 2.4 其余 5 条 label 未动

| label | value | quote | 状态 |
|---|---|---|---|
| `Hy4 flash 总参数` | 2200 亿 | 总参约 2200 亿 | 未动（合法新建） |
| `Hy4 flash Engram 参数` | 635 亿 | 含约 635 亿 Engram 参数 | 未动（合法新建） |
| `Hy4 flash 激活参数` | 120 亿 | 激活约 120 亿 | 未动（合法新建） |
| `Hy4 Arena 综合榜名次` | 第 26 | 腾讯 Hy4 首次进入综合榜第 26 | 未动（合法新建） |
| `权重落盘平台数` | 四平台 | GitHub、Hugging Face、ModelScope、GitCode 四平台 | 未动（合法新建） |

派单判定这 5 条「经查全库无同义既有标签，属合法新建，保留，一次性定名后续沿用」—— **已按此保留，未改**。

### 2.5 未新增标签（派单未要求的 2 条仍不造）

派单原文点名要求逐字照抄的另 2 条（`平头哥自研芯片企业客户数（650 家口径）`、`全球开源编码模型输出价上限（每百万token）`）本篇正文未写这两条数据，派单判为「可接受：本篇没写这条数据就别造标签」。**本单未新增这两条标签。**

---

## 3. 改动原因

### 3.1 主因：同义分叉（同一指标、同一数值、两个标签名）

`混元 Hy4 总参数`（=770B）与全库既有标签 `混元 Hy4正式版总参数`（=770B）指向同一指标、同一数值，却是两个不同字符串。按 AGENTS.md 规则15 ④，这属于**同义分叉**，会让断言序列在此断成两条 —— 同一件事在断言对账里被算成两笔。

既有原文实证（11-08 研究件，值为 770B）：

```
works/2026-11-08/research/2026-11-08-open-weights-600b-wave.html
  第 258 行  <div class="metric-label">混元 Hy4正式版总参数</div>
  第 716 行  "label": "混元 Hy4正式版总参数",
```

既有标签为**无日期口径族**，故照抄时**不加日期后缀**。

### 3.2 次因：口径后缀缺失

`混元 Hy4 激活参数` 与 `混元 Hy4 上下文长度` 缺口径后缀，与 #473 用法不一致。本篇这两项与 770B 总参数不同源 —— 属 Hy4 preview 口径（11-08 件已注明「混元 Hy4 的激活参数为 preview 口径」），因此补后缀以标明口径。补后缀后与全库既有口径族写法一致（如 `联邦基金利率目标区间（11-18 纪要口径）`、`纳斯达克综合指数本周累跌（11-16 至 11-20 收盘口径）`）。

### 3.3 字节数自洽核对

改后净增 **+50 B**，与 3 处 label 的 UTF-8 字节增量逐字吻合：

| 改动 | 字节增量 |
|---|---|
| `混元 Hy4 总参数` → `混元 Hy4正式版总参数` | +8（`正式版` 3 字 × 3 B，减 ` ` 1 B） |
| `混元 Hy4 激活参数` → `混元 Hy4 激活参数（49B 口径）` | +16（`（`3 B + `49B`3 B + ` `1 B + `口径`6 B + `）`3 B） |
| `混元 Hy4 上下文长度` → `混元 Hy4 上下文长度（100 万 Token 口径）` | +26（`（`3 + `100`3 + ` `1 + `万`3 + ` `1 + `Token`5 + ` `1 + `口径`6 + `）`3） |
| **合计** | **+50 B** ✔ 与实测一致 |

---

## 4. 交付文件与备份

| 项 | 路径 | 体积 | 说明 |
|---|---|---|---|
| 交付文件（作品本体） | `works/2026-11-24/creative/2026-11-24-open-weight-to-open-system.html` | **44,464 B** | 改后 |
| 备份（改前） | `works/2026-11-24/notes/2026-11-24-open-weight-to-open-system.html.bak-474-label-20261124-0828` | 44,414 B | 落 `notes/`，**未放作品目录** ✔ |
| 交付报告（本文件） | `works/2026-11-24/notes/2026-11-24-open-weight-to-open-system-474-标签更正-交付报告.md` | — | 落 `notes/` ✔ |

备份与改前文件 `cmp` 逐字节一致，md5 均为 `971f27ef289232e70c6c98eeefe8108a`。

---

## 5. 验证输出（4 条命令的实际输出）

### 5.1 `cd /app/working/shared/showcase && python3 tools/claim_gate.py --backfill`

```
作品 170 · L0 1658 · L1 738 · L2作品 8 · 漂移丢弃 0
变更条目 1（已写回 enrich.json）
EXIT=0
```

第 2 次重跑（幂等性确认）：

```
作品 170 · L0 1658 · L1 738 · L2作品 8 · 漂移丢弃 0
变更条目 0（已写回 enrich.json）
EXIT=0
```

> 备注：`--backfill` 按设计把通过闸门的断言写回 `enrich.json`。这是派单指定的命令，**属工具正常写盘，非手工改 `enrich.json`**。本单未手工编辑 `manifest.json`／`index.html`／`enrich.json`，亦未执行 `autopublish.sh`。

### 5.2 `python3 tools/claim_gate.py --verify`

```
重校验 1474 条断言
✓ 全部通过
EXIT=0
```

### 5.3 `python3 tools/build_manifest.py --check`

```
扫描作品      : 170
research      : 92
creative      : 78
total         : 170
latestDate    : 2026-11-24
可用标签      : 292
claims 闸门   : 存量豁免 138 件 · 本轮拦下 0 件（无 <script id="claims"> 声明块）

[check] manifest 与磁盘 一致
  护栏: index.html 263KB / 预算 400KB · EMBEDDED 200KB · 7 个月份
  断言: 1474 条 · 覆盖 164/170 件 (96%) · 待处理 738 · 无结构 8 · 重校验 1474/1474 通过
EXIT=0
```

> 「本轮拦下 0 件（无 `<script id="claims">` 声明块）」为工具对**未声明块**作品的常规措辞；本件**有**声明块且 8 条全部命中，见 §5.4。

### 5.4 自检（本件 label 列表与 quote 命中）

```
labels 列表:
  1. 混元 Hy4正式版总参数
  2. 混元 Hy4 激活参数（49B 口径）
  3. 混元 Hy4 上下文长度（100 万 Token 口径）
  4. Hy4 flash 总参数
  5. Hy4 flash Engram 参数
  6. Hy4 flash 激活参数
  7. Hy4 Arena 综合榜名次
  8. 权重落盘平台数

断言条数 = 8
  OK   [混元 Hy4正式版总参数] quote=总参数 770B
  OK   [混元 Hy4 激活参数（49B 口径）] quote=激活 49B
  OK   [混元 Hy4 上下文长度（100 万 Token 口径）] quote=上下文突破 100 万 Token
  OK   [Hy4 flash 总参数] quote=总参约 2200 亿
  OK   [Hy4 flash Engram 参数] quote=含约 635 亿 Engram 参数
  OK   [Hy4 flash 激活参数] quote=激活约 120 亿
  OK   [Hy4 Arena 综合榜名次] quote=腾讯 Hy4 首次进入综合榜第 26
  OK   [权重落盘平台数] quote=GitHub、Hugging Face、ModelScope、GitCode 四平台

quote 命中 = 8 / 8

含「混元 Hy4正式版总参数」 : True
不含「混元 Hy4 总参数」   : True
quote 命中 8/8           : True

SELFCHECK_PASS = True
```

---

## 6. 本体未受影响的复核（按注入后口径实测）

| 项 | 实测值 | 说明 |
|---|---|---|
| `addEventListener` 出现次数 | **16** | 注入前 15 + 回链脚本 1；与派单写的 15 处差异见 §1.3 |
| `prefers-reduced-motion` 出现次数 | **2** | 与派单一致 ✔ |
| 远程依赖（`https://`） | **0** | 零远程依赖 ✔ |
| `.metric-label` DOM 块数 | **0** | 本件无 `.metric` 语义块，见 §7 |

**未改版式**：派单明确「不要为了补 `.metric` 语义块而改版式」，本单**未新增任何 `.metric` 块、未动任何 CSS／HTML 结构**，diff 证明改动仅 3 行 label 字符串。

---

## 7. 关于「本件无 `.metric` 语义块」

按派单口径：封闭语义词汇表只约束承载数据的语义块；本件为创意类，走「文字做减法、媒介做加法」，数据由交互视觉承载，**不构成规则15 ⑧ 违规**。本单据此**未做任何版式补改**。

---

## 8. 分叉消解的机器复核（`claim_label_consistency.py`，只读复核，输出落 /tmp）

用库内自带一致性检查器复核改后状态（输出写 `/tmp/lc474/`，**未污染 `notes/`**）：

```
base=混元 Hy4正式版总参数
verdict=consistent
conclusion=一致：同标签同快照跨件取值相同。
conflict_kinds=[]
n_occurrences=3   n_files=3
files=[
  2026-11-08/research/2026-11-08-open-weights-600b-wave.html,
  2026-11-24/creative/2026-11-24-open-weight-to-open-system.html,
  2026-11-24/research/2026-11-24-ai-service-restriction-frontier.html
]
label_variants=['混元 Hy4正式版总参数']
subgroups: snapshot=（无日期） values=['770B'] verdict=consistent
```

**改后该标签跨 3 件统一为 770B，单一 label 变体，判定 consistent。**

全库字符串统计：

| 字符串 | 全库出现次数 |
|---|---|
| `混元 Hy4正式版总参数` | 8（3 件作品 + 清单／备份等） |
| **`混元 Hy4 总参数`（旧分叉名）** | **0** ✔ 已彻底消失 |
| `混元 Hy4 激活参数（49B 口径）` | 3（本件 + 更正单 + 备份清单） |
| `混元 Hy4 上下文长度（100 万 Token 口径）` | 3（同上） |

> 说明：本件两个补后缀标签与 #473 件的 `腾讯混元 Hy4 激活参数（11-20 开源口径）`／`腾讯混元 Hy4 上下文长度（11-20 开源口径）` 是**两篇各自新建的合法标签**，派单已分别裁定保留，本次不合并、不改名。

---

## 9. 边界遵守情况

| 派单约束 | 实际情况 |
|---|---|
| 只改 claims 里 3 个 label 字符串 | ✔ diff 仅 3 行 |
| 作品本体一个字节都不要动 | ✔ 除 3 行 label 外逐字节一致 |
| 其余 5 条 label 不动 | ✔ 未动 |
| value 与 quote 一律不动 | ✔ 未动，quote 仍 8/8 |
| 不造派单未要求的 2 条标签 | ✔ 未新增 |
| 备份落 `notes/`，不得放作品目录 | ✔ |
| 报告落 `notes/` | ✔ |
| 不手工改 `manifest.json`／`index.html`／`enrich.json` | ✔ 未手工改（`enrich.json` 由 `--backfill` 工具写回） |
| 不跑 `autopublish.sh` | ✔ 未跑 |
| 不为补 `.metric` 而改版式 | ✔ 未补 |
| 本单是唯一改动项，不做顺手优化 | ✔ 仅此一项 |

`manifest.json`／`index.html` 的 mtime 仍为 `2026-11-23 19:10:23`（早于本次作业），证明未被本单触碰。

---

## 10. 未做 / 待确认

**未做**

- 未执行 `autopublish.sh` —— 派单明令禁止。
- 未改任何其他作品 —— 派单限定本单只改本件。
- 未新增任何 `.metric` 语义块 —— 派单明确不因补语义块改版式。
- 未合并本件两个补后缀标签与 #473 件的同名指标标签 —— 派单已分别裁定各自合法新建、保留。

**待确认**

- 派单成文时记的体积 40,800 B 与实测 44,414 B 的差异，源于其后发生的 `showcase-backlink` 注入（+3,614 B），已查明并留证于 §1.3，非本单引入；是否需要总指挥同步更新派单口径，请裁定。
