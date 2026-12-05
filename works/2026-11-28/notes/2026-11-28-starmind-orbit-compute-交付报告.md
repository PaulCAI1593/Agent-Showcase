# 交付报告 · 2026-11-28-starmind-orbit-compute

已完成：本件当前交付版已实跑设计门禁 detect，findings **0 条**。本报告为留痕补做，**本轮未改动作品本体一个字节**（作品 365,566 B、md5 `138092ffbcab13098a8d7a0d4603a475`、mtime `2026-11-28 01:31:49 +0000`，补做前后两次 `stat` 一致，见 §1）。

**关键留痕结论（本单要核实的点）：交付时未跑 detect；本次补跑于 2026-11-29 06:24:28 UTC（＝14:24:28 北京时间）。**

- 本件 `notes/` 下**此前没有任何 detect／impeccable 留痕**（`glob`＋全库 `grep -l starmind-orbit-compute` 双查，命中的只有 enrich／manifest 与本报告族）。
- 报告路径：`works/2026-11-28/notes/2026-11-28-starmind-orbit-compute-交付报告.md`
- 本报告落笔时点：2026-11-29 06:43 UTC（14:43 北京时间）；**覆盖** 06:17:05 由另一进程写入的 4,901 B 中间版（其 §①②③ 已填、§④⑤⑥ 仍是「待填」），中间版已备份：`notes/2026-11-28-starmind-orbit-compute-中间版备份-4901B-20261129-061705.md`。
- 本报告**更正**中间版一处行号：claims 块是 **L706–L739**，不是「行 704–738」（704 是上一个 `<script>` 的 `</script>`）。逐行原文见 §3。

---

## 1. 交付路径与实测字节数

命令与输出原文（执行时点 2026-11-29 06:24:28 UTC）：

```
$ stat -c '%n | size=%s bytes | mtime=%y' /app/working/shared/showcase/works/2026-11-28/creative/2026-11-28-starmind-orbit-compute.html
/app/working/shared/showcase/works/2026-11-28/creative/2026-11-28-starmind-orbit-compute.html | size=365566 bytes | mtime=2026-11-28 01:31:49.413490826 +0000
EXIT_CODE=0
```

| 项 | 实测值 | 取证 |
|---|---|---|
| 交付路径 | `works/2026-11-28/creative/2026-11-28-starmind-orbit-compute.html` | 派单指定路径 |
| 字节数 | **365,566 B** | `stat` 输出原文（上） |
| 行数 | 742 行 | 按 `\n` 切分统计 |
| md5 | `138092ffbcab13098a8d7a0d4603a475` | `hashlib.md5`，与 06:17:05 中间版记录一致 |
| mtime | `2026-11-28 01:31:49 +0000` | `stat` |
| 类型 | 创意类（`creative/`） | 路径段 |
| 单文件性 | CSS/JS 全内联，`SCRIPT_WITH_SRC 0`、`REMOTE_SRC_HREF 0`、`FETCH_XHR 0`、`ALL_HTTP_URLS 0` | §2 实测 |
| 派单口径差异 | 派单写 363,545 B，盘上 365,566 B，差 2,021 B | 363,545 是本件的**去标签可见字符数以外**的另一口径数字（本轮实测去空白可见字数 1,416、去空白前字符数 363,545 —— 即 `len(全文字符串)`），不是字节数；`find` 全盘同名作品只有这一份 |

---

## 2. 结构实测

统计口径：只读 Python 内联统计，源文件按行切分；`addEventListener`／`<section>`／`<svg>` 按标签与调用正则计数；可见字数先摘 `<script>`/`<style>`/HTML 注释再去标签。**未写入作品文件。**

```
FILE  works/2026-11-28/creative/2026-11-28-starmind-orbit-compute.html
BYTES 365566   LINES 742
VISIBLE_NO_SPACE 1228   VISIBLE_WITH_SPACE 1416

TAG_SECTION 6      TAG_H1 1   TAG_H2 5   TAG_H3 0
TAG_BUTTON 7       TAG_INPUT 2          TAG_A 2
TAG_SVG 7          TAG_IMG 1   TAG_VIDEO 1   TAG_CANVAS 2
TAG_P 13  TAG_SPAN 31  TAG_DIV 64   （TAG_UL 0  TAG_LI 0  TAG_TABLE 0）

ADDEVENTLISTENER_TOTAL 7
  L204  document.addEventListener('DOMContentLoaded')   ← 注入的 showcase-backlink-js
  L599  window.addEventListener('resize', hero.resize)
  L633  range.addEventListener('input', sync)
  L635  b.addEventListener('click', ...)                 ← 时间轴档位按钮
  L659  window.addEventListener('resize', scene.resize)
  L677  range.addEventListener('input', apply)
  L693  b.addEventListener('click', ...)                 ← 反方信号热点按钮

SVG_LINES [203, 214, 226, 329, 343, 348, 353]
REMOTE_SRC_HREF 0   SCRIPT_WITH_SRC 0   FETCH_XHR 0   ALL_HTTP_URLS 0
SHOWCASE_BEAT_META ['<meta name="showcase-beat" content="厂商与算力权力">']
CLAIMS_BLOCK L706-L739  COUNT 6
```

### 2.1 派单要的三个数

| 指标 | 实测 | 拆分 |
|---|---|---|
| **章节数 `<section>`** | **6** | L206 `#hero`、L221 `#money`、L270 `#quota`、L302 `#density`、L324 `#dissent`、L370 `#ask` |
| **交互 `addEventListener` 数** | **7** | **作者 6**（L599／L633／L635／L659／L677／L693）＋ **注入 1**（L204 返回栏脚本） |
| **SVG 数** | **7** | **作者 6**（L214 滚动提示、L226、L329、L343、L348、L353）＋ **注入 1**（L203 返回栏箭头图标） |

### 2.2 补充实测

- 交互控件（元素级）：`<button>` 7 —— 时间轴档位 L236–L239（4 个）、反方信号热点 L342／L347／L352（3 个）；`<input type="range">` 2 —— L233 `#tlRange`、L316 `#dRange`。**元素级交互 9 个，事件绑定 6 处（作者）**。（中间版写的「交互 = 9」是元素口径，本报告按派单要求另列 `addEventListener` 口径。）
- 标题层级：`h1` L209 → `h2` ×5（L223／L272／L304／L326／L372），**无跳级**，本轮 detect 亦无 `skipped-heading`。
- 媒体：`<video>` 1（L376，base64 内联 WebM）、`<img>` 1（L379，poster 兜底）、`<canvas>` 2（L207 `#heroCanvas`、L307）。**远程依赖 0**。
- 链接：`<a>` 2 个，全部为注入返回栏（L200、L203），作者内容 0 外链。

### 2.3 三维链路记录（沿用 06:17:05 中间版，本轮未复跑渲染）

> 本节内容来自中间版（已备份），本轮**只核对了引用文件的字节数与日志行**，**未重跑** sand3d／bpy／ffmpeg。

1. 造型 sand3d：用法写在 `notes/2026-11-28-starmind-3d-build.py:7-10`（`/app/working/skill_pool/_venvs/sand3d/bin/python 2026-11-28-starmind-3d-build.py webm`）；实际 shell 调用行未留存 → **未确认**。产物 `starmind-orbit-model.glb` **249,040 B**。
2. 渲染 bpy：Cycles samples=12、768×432、24fps（脚本行 72–74），帧 1–48（脚本行 147、158）；`notes/render3d.log` 中 `Append frame 1`…`Append frame 48`（行 147–1416）。产物 `starmind-orbit-poster.png` **288,246 B**、`starmind-orbit.webm` **197,979 B**。
3. WebM → base64 内联：`python notes/inline_media.py`。webm base64 263,972 B、poster jpg base64 31,596 B ×2（`poster` 属性＋兜底 `<img>`）。**内联前 html 总体积未记录 → 未确认**；内联后 365,566 B（mtime 01:31:49 与内联时刻一致）。
4. 运行期检查：`notes/490-render-check-20261128.json` —— `total=38`、`failed=1`（`WebM 自动播放中`）、`ok=37`（本轮复读该文件核实）。

---

## 3. `<script id="claims">` 逐条 label／value／quote ＋正文命中位置

断言块位置：**L706–L739**（`<script type="application/json" id="claims">` L706 起、`</script>` L739 止），共 **6 条**。

逐行原文（本轮 `grep -n 'id="claims"'` ＋ 读行，一字未改）：

```
706:<script type="application/json" id="claims">
707:[
709:    "value": "430 亿美元",
710:    "label": "SpaceX 债务融资规模（11-20 金融时报口径）",
711:    "quote": "430 亿美元 SpaceX 债务融资规模（11-20 金融时报口径）"
714:    "value": "440 亿美元",
715:    "label": "SpaceX GPU 融资规模（11-23 完成定价口径）",
716:    "quote": "440 亿美元 SpaceX GPU 融资规模（11-23 完成定价口径）"
719:    "value": "100万颗",
720:    "label": "FCC批准Starmind卫星数量上限（100万颗口径，11-25）",
721:    "quote": "100万颗 FCC批准Starmind卫星数量上限（100万颗口径，11-25）"
724:    "value": "2033 年",
725:    "label": "Starmind部署启动期限（2033年口径，11-25批准）",
726:    "quote": "2033 年 Starmind部署启动期限（2033年口径，11-25批准）"
729:    "value": "1 个机架",
730:    "label": "轨道数据中心卫星单星算力当量（Project Suncatcher 口径）",
731:    "quote": "1 个机架 轨道数据中心卫星单星算力当量（Project Suncatcher 口径）"
734:    "value": "2029 年",
735:    "label": "New Glenn 数据中心卫星发射计划年份（Google×Blue Origin 签约口径）",
736:    "quote": "2029 年 New Glenn 数据中心卫星发射计划年份（Google×Blue Origin 签约口径）"
739:</script>
```

命中核对口径：把每行去标签得到可见文本后，再在**排除 L706–L739 断言块自身**的正文里搜 quote／label／value 原串。原串与去空白两种口径结果一致。

| # | label（逐字） | value（逐字） | quote（逐字） | **quote 正文命中行** | label 正文命中行 | value 正文命中行 |
|---|---|---|---|---|---|---|
| 1 | `SpaceX 债务融资规模（11-20 金融时报口径）` | `430 亿美元` | `430 亿美元 SpaceX 债务融资规模（11-20 金融时报口径）` | **L246**（时间轴 `.tl-metric`） | L246、L285（`.m-lab`） | L246、L283（`.m-val`） |
| 2 | `SpaceX GPU 融资规模（11-23 完成定价口径）` | `440 亿美元` | `440 亿美元 SpaceX GPU 融资规模（11-23 完成定价口径）` | **L252** | L252、L290 | L252、L288 |
| 3 | `FCC批准Starmind卫星数量上限（100万颗口径，11-25）` | `100万颗` | `100万颗 FCC批准Starmind卫星数量上限（100万颗口径，11-25）` | **L258** | L258 | L258、L276（`.q-num`） |
| 4 | `Starmind部署启动期限（2033年口径，11-25批准）` | `2033 年` | `2033 年 Starmind部署启动期限（2033年口径，11-25批准）` | **L264** | L264 | L263、L264、L279 |
| 5 | `轨道数据中心卫星单星算力当量（Project Suncatcher 口径）` | `1 个机架` | `1 个机架 轨道数据中心卫星单星算力当量（Project Suncatcher 口径）` | **L296**（`.rulers` 面板） | L296 | L296 |
| 6 | `New Glenn 数据中心卫星发射计划年份（Google×Blue Origin 签约口径）` | `2029 年` | `2029 年 New Glenn 数据中心卫星发射计划年份（Google×Blue Origin 签约口径）` | **L297** | L297 | L297 |

**核对结论：6/6 条 quote 都在正文逐字命中，非自证**（断言块 L711／L716／L721／L726／L731／L736 是 quote 的另一处出现，已排除）。

说明：本件正文把 value 与 label 放在相邻的两个 `<span>` 里（如 L246 `.tl-metric`），去标签后恰好与 quote 逐字相同，因此 quote 的正文命中行就是该成对行。

---

## 4. 追踪线 `<meta name="showcase-beat">`

**取值：`厂商与算力权力`**（L7）。

```
L7: <meta name="showcase-beat" content="厂商与算力权力">
```

---

## 5. impeccable 门禁记录（命令 + 结论）

### 5.1 设计门禁 `design_scan.py`（本单指定命令，`--scope` 带 `file:` 前缀）

执行时点：**2026-11-29 06:24:28 UTC（14:24:28 北京时间）**，对象＝**当前交付版**（365,566 B，mtime 2026-11-28 01:31:49）。

命令原文：

```
cd /app/working/shared/showcase && python3 tools/design_scan.py --scope file:works/2026-11-28/creative/2026-11-28-starmind-orbit-compute.html
```

输出原文：

```
扫描 1 件作品 · findings 0 条 · 涉及 0 件
严重度分布: {}
规则 Top:

（非全量扫描：只报告，不比棘轮）
EXIT_CODE=0
```

> `--scope` 已带 `file:`，输出是**单件**结果（「扫描 1 件作品」），不是全库数字。
> 副作用：`design_scan.py` 会覆写 `tools/design_snapshot.json`，本轮最后一次写入内容为 `{"ts": "2026-11-29 06:24:28", "scope": "file:works/2026-11-28/creative/2026-11-28-starmind-orbit-compute.html", "scanned": 1, ..., "total": 0}`。作品文件未被该工具写入。

### 5.2 impeccable CLI `detect`（本项目 CLI 只有 `detect` 子命令）

执行时点：**2026-11-29 06:24:28 UTC（14:24:28 北京时间）**。

命令原文：

```
/app/working/workspaces/default/skills/impeccable/scripts/impeccable detect works/2026-11-28/creative/2026-11-28-starmind-orbit-compute.html --json
```

输出原文（stdout 全文，一字未改）：

```
[]
EXIT_CODE=0
```

- stdout 长度 3 字符（`[]\n`）；JSON 解析成功，**findings 0**。
- 落盘留痕：`works/2026-11-28/notes/2026-11-28-starmind-orbit-compute-impeccable-detect-20261129-062428.json`，**3 字节**。

结论：**findings 0**。

### 5.3 「交付时未跑、本次补跑」判定（本单要核实的关键点）

**判定：本件对当前交付版属于「交付时未跑、本次补跑」。**

| 留痕 | 时点 | 覆盖版本 | 是否可作最终留痕 |
|---|---|---|---|
| 交付当时 | —— | —— | **无任何 detect 留痕**：`works/2026-11-28/notes/` 下无 `*detect*`／`*impeccable*` 文件；全库 `grep -rl starmind-orbit-compute` 也未见针对本件的 detect 输出 |
| 本轮 `design_scan` 首跑 | 2026-11-29 06:10:28 UTC | 当前交付版 | 结果 findings 0 |
| 本轮 `impeccable detect --json` 首跑 | 2026-11-29 06:17:09 UTC | 当前交付版 | 结果 findings 0（rc=0） |
| **本轮定版留痕**（`stat`＋`design_scan`＋`impeccable detect --json` 三条连跑） | **2026-11-29 06:24:28 UTC** | **当前交付版 365,566 B（mtime 01:31:49）** | **是**——本报告 §5.1／§5.2 |

留痕说明（照 #479 标准写）：

- **没有把补跑写成当初就跑过**：本件交付时（mtime 2026-11-28 01:31:49）**没有**任何 detect 记录，本次是**首次**补跑。
- 本项目 impeccable CLI **只有 `detect` 子命令**；本轮**未**执行 `audit`／`polish`（会报 `Unknown command`），因此不存在报错文件被当执行证据的情形。
- 本轮执行对象是**当前交付版**（含注入的返回栏 L198–L204），不是注入前的备份（`notes/2026-11-28-starmind-orbit-compute.html.bak.20261128-010144`，35,084 B）。

---

## 6. findings 数量与处置

**findings 0 条**（`design_scan` 与 `impeccable detect --json` 两次独立执行，均 0）。

- 因此**无逐条处置项**。
- 本轮**未改作品**（本单约束），也**无需改**。

---

## 7. 未做与待确认

**未做**

- 未修改作品本体：`365,566 B`、md5 `138092ffbcab13098a8d7a0d4603a475`、mtime `2026-11-28 01:31:49 +0000` 在补做前后一致。
- 未跑 `impeccable audit`／`polish`：本项目 CLI 无这两个子命令。
- 未跑 `claim_gate.py --verify`、`audit_pages.py`：不在本单委托范围（中间版曾记 `audit_pages.py` 输出「巡检完成：1 件，0 件有问题」，属其自身记录，**本轮未复跑**）。
- 未复跑三维渲染、未联网、未重做研究、未改版式／数值／claims。
- 未在作品目录写任何文件：本轮新增文件全部在 `notes/`。

**待确认**

1. §2.3 中 sand3d 的**实际 shell 调用行**、以及内联前 html 体积 —— 中间版已标未确认，本轮未补证。确认方法：查当日 shell 历史或 `render3d.log` 头部参数。
2. 中间版引用的 `audit_pages.py` 输出**未在本轮复跑** —— 确认方法：如需最终留痕，重跑该命令。
3. 派单写的 363,545 B 与盘上 365,566 B 的口径差 —— 本轮判定 363,545 是字符数口径（`len(全文字符串)`），**该判定本身未获派单侧确认**。
4. 报告文件曾在 06:17:05 UTC 被另一进程写入中间版；若该进程仍在跑，可能与本报告冲突 —— 以本报告（最新 mtime）为准，中间版已备份。
