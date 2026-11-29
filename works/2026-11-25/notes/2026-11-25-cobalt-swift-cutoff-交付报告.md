# 交付报告 · 2026-11-25-cobalt-swift-cutoff

已完成：创意类 #479《被切断的两根管子——钴与 SWIFT 的同一天》作品本体已交付到指定路径，三项机器闸门全部通过；本报告为规则 14 补交付的留痕记录。本轮**未改动作品文件一个字节**（作品 mtime 仍为 2026-11-25 03:17:28，字节数 319,471）。

---

## 1. 作品基本信息

| 项 | 值 | 取证位置 |
|---|---|---|
| 交付路径 | `/app/working/shared/showcase/works/2026-11-25/creative/2026-11-25-cobalt-swift-cutoff.html` | 派单指定唯一路径 |
| 体积 | **319,471 字节**；1,087 行 | `structure_stats.py` |
| 类型 | **创意类**（`creative/` 目录表达，文件名不带 research-／creative- 前缀） | 路径段 `creative/` |
| 追踪线（beat） | **地缘与能源** | L7 `<meta name="showcase-beat" content="地缘与能源">` |
| 表达口径 | 文字做减法、媒介做加法；不套研究类模板 | 作品四幕结构见第 3 节 |
| 故事线 | 开场（悬念）→ 发展（时间轴递进）→ 高潮（断点对照）→ 收尾（反事实分岔） | 4 个 `<section>`：L523／L593／L741／L851 |
| 两段声明 | ① beat meta（L7）② 断言块 `<script type="application/json" id="claims">`（L954–L972） | `CLAIMS_BLOCKS 1` |
| 结构完整性 | 单文件、CSS/JS 全内联、零远程依赖 | 见第 2 节 |

---

## 2. 结构实测（脚本统计）

统计脚本：`works/2026-11-25/notes/structure_stats.py`（只读，不写作品）。
命令：`python3 notes/structure_stats.py`
输出原文：

```
FILE /app/working/shared/showcase/works/2026-11-25/creative/2026-11-25-cobalt-swift-cutoff.html
BYTES 319471
LINES 1087
VISIBLE_CHARS_NO_SPACE 2217
VISIBLE_CHARS_WITH_SPACE 2557
VISIBLE_CJK_CHARS 1544
VISIBLE_LATIN_TOKENS 29
VISIBLE_NUM_TOKENS 130

TAG_SECTION 4
TAG_BUTTON 10
TAG_SVG 10
TAG_IMG 0
TAG_VIDEO 0
TAG_CANVAS 0
TAG_H1 1
TAG_H2 3
TAG_H3 3
TAG_P 34
TAG_LI 4
TAG_SPAN 65
TAG_RADIO_INPUT 3
TAG_RANGE_INPUT 1

ADDEVENTLISTENER_TOTAL 6
  BIND L1028 range.addEventListener(input)
  BIND L1030 b.addEventListener(click)
  BIND L1057 r.addEventListener(change)
  BIND L1064 m.addEventListener(click)
  BIND L1075 b.addEventListener(click)

INLINE_SVG_ROOTS 10
  SHAPE_RECT 83
  SHAPE_CIRCLE 3
  SHAPE_PATH 29
  SHAPE_LINE 158
  SHAPE_POLYGON 16
  SHAPE_TEXT 25
  SHAPE_DEFS 1
BASE64_DATA_URI 53
BASE64_PAYLOAD_BYTES 238656
NON_BASE64_DATA_URI 1
BASE64_FONT_FACE 53

REMOTE_SRC_HREF 0
REMOTE_URL_CSS 0
FETCH_XHR 0
SCRIPT_WITH_SRC 0
ALL_HTTP_URLS 1

SHOWCASE_BEAT_META ['<meta name="showcase-beat" content="地缘与能源">']
CLAIMS_BLOCKS 1
METRIC_LABEL_SPANS 3
```

要点：

- **去标签可见字数 = 2,217**（去空白口径；含空白 2,557；其中汉字 1,544，英文词 29，数字记号 130）。统计口径：先摘除 `<script>`/`<style>`/HTML 注释，再去标签，再去空白。
- `<section>` **4** 个 = 四幕；`<button>` **10** 个；`addEventListener` **6** 处（其中作者代码 **5** 处，另 1 处在注入的返回栏脚本 `showcase-backlink-js` L520 内）；`<svg>` **10** 根（作者 **9** 根 + 返回栏图标 1 根 L519）。
- **内联图 = 10 根内联矢量图**（rect 83／line 158／path 29／polygon 16／text 25／circle 3）。**位图 0**：`<img>` 0、`<video>` 0、`<canvas>` 0、base64 位图 0。
- 体积构成：base64 内联字体 **53 个 `@font-face`、238,656 字节**，占文件 **74.7%**——这是「单文件、零远程依赖」的代价，也是文件从 315,863B 变到 319,471B 的主因。
- **远程依赖 = 0**：`REMOTE_SRC_HREF 0`、`REMOTE_URL_CSS 0`、`FETCH_XHR 0`、`SCRIPT_WITH_SRC 0`。`ALL_HTTP_URLS 1` 是 favicon 的 data URI 内嵌 SVG 命名空间 `http://www.w3.org/2000/svg`（L9），**不是网络请求**。

---

## 3. 交互形式（实测 5 种 ≥ 2）

代码位置逐条给出「绑在哪个元素 / 什么事件」：

| # | 交互 | 绑定元素 | 事件 | 代码位置 | 效果 |
|---|---|---|---|---|---|
| 1 | 时间轴拖动滑块 | `#tl-range`（`<input type="range" min=0 max=4>`，L683） | `input` | L1028 `range.addEventListener("input", …)` → `render(parseInt(range.value,10))`（L995） | 移动 `#tl-cursor` 游标、切换 `.mk-c`/`.mk-a` 断口与 `.cap` 说明卡 |
| 2 | 时间轴站点按钮 | 5 个 `<button class="stop">`（L686／689／692／695／698） | `click` | L1030 `b.addEventListener("click", …)` → 写 `range.value` 后 `render(k)` | 直达 11-23 斯特拉斯堡／金沙萨、11-24 平壤／酒泉、11-25 发射窗口 |
| 3 | 断点对照开关 | 3 个 `<input type="radio" name="cutmode">`（L749／751／753）+ 对应 `<label>`（L750／752／754） | `change` | L1057 `r.addEventListener("change", …)` → `applyMode(r.value)`（L1047–L1054） | 三态：矿管／清算管／两根都切；切 `.panel` 的 `dim`/`live` 与 `#verdict` 文案 |
| 4 | 量测行展开 | 3 个 `<button class="metric">`（L804／809／840） | `click` | L1064 `m.addEventListener("click", …)` → toggle `.open` + 写 `aria-expanded` | 展开／收起 3 条量测的口径说明 |
| 5 | 反事实对照 tab | 2 个 `<button role="tab">`（L885／886） | `click` | L1075 `b.addEventListener("click", …)` → 改 `aria-selected` 与 `.doc-pane` 的 `hidden` | 切换「技术故障／政治决定」两套表格 |

### 预览图与交互态对应

**更正一处派单表述：`notes/` 下不存在 `preview-*.png` 文件。** `shoot.py` 的默认输出名是 `preview-desktop.png`，但本轮实际落盘的文件名是 `final-*`／`f-*`／`p-*`／`m1-full.png`。实际对应关系：

| 归类 | 文件 | 尺寸／字节 | 对应交互态 |
|---|---|---|---|
| desktop | `final-desktop-full.png` | 1440×4698／530,733B（00:52） | 桌面 1440 宽全页四幕，无交互态（初始渲染）。`f-desktop-full.png`（00:30）为上一版 |
| mobile | `final-mobile-full.png` | 750×9572／840,252B（00:52） | 375 CSS px × 2 倍图全页。`f-mobile-full.png`（00:30）、`m1-full.png`（750×9102，00:20）为早期版 |
| interact A | `final-climax-cobalt.png` | 1312×1147／142,829B（00:57） | **交互 3 的「矿管」态**：高潮幕裁切，右栏 SWIFT 面板变暗、左栏「断供」面板点亮，顶部开关停在「矿管」 |
| interact B | `final-close-polit.png` | 1312×1582／193,419B（00:53） | **交互 5 的「政治决定」态**：收尾幕裁切，tab 停在「如果它是一次政治决定」，右栏显示断点对照表 |
| interact C | `p4-a2.png` | 1312×808／96,597B（00:17） | **交互 1／2 的第 0 站**：时间轴游标在最左，说明卡为「11-23 斯特拉斯堡」 |
| interact D | `p4-a2-stop4.png` | 1312×808／84,115B（00:17） | **交互 1／2 的第 4 站**：游标移到 11-25「发射窗口」，火箭与上升轨迹点亮 |
| 迭代留档 | `p1-desktop.png`、`p2-desktop.png`、`p3-desktop.png`、`p5-a3.png`、`p5-a4.png` | — | 分幕／分版迭代过程截图 |

### 交互运行证据

`notes/qa-audit-postinject.json`（本轮 15:1x 用 `qa_audit.py` 的副本重跑，**跑在当前交付版本上**，输出文件改名以免覆盖原 `qa-audit.json`）：

```
"timeline_click_stop4": { "value": "4", "rocket": true, "traj": "1" }      ← 交互 2
"switch_cobalt": { "swift_dim": true,
                   "verdict": "断供：产地关掉阀门。矿留在矿坑里，价格留在盘面上" }  ← 交互 3
"metric_expand": { "open": true, "noteVisible": "block" }                 ← 交互 4
"tabs": { "faultHidden": true, "polHidden": false }                       ← 交互 5
"timeline_keyboard": { "before": "0", "after": "1", "caption": "金沙萨", "ok": true }
"touch_drag": { "v0": "0", "v1": "3", "caption": "酒泉", "ok": true }
"js_errors_desktop": []
"hscroll_desktop": 0,  "hscroll_mobile": 0
```

---

## 4. claims 3 条与逐字命中核对

作品内断言块 L954–L972；正文 `.metric-label` 三处（L805／L810／L841）。

| # | label（逐字） | value | quote（逐字） | 正文逐字命中行 | `.metric-label` 行 / 值行 |
|---|---|---|---|---|---|
| 1 | `LME 期钴 11-23 收盘价（美元/吨）` | `33525` | `LME 期钴 11-23 收盘 33525 美元/吨` | **L812** | L810 / L811 |
| 2 | `欧盟第 22 轮对俄制裁拟移出 SWIFT 的俄罗斯银行数（11-24 口径）` | `约 60` | `拟将约 60 家俄罗斯银行移出 SWIFT 系统` | **L709、L843** | L841 / L842 |
| 3 | `刚果（金）钴出口暂停生效日（11-30 口径）` | `11 月 30 日` | `自 11 月 30 日起暂停所有钴出口直至另行通知` | **L715、L807** | L805 / L806 |

核对脚本：`works/2026-11-25/notes/claim_verify.py`（只读）。
命令：`python3 notes/claim_verify.py`
输出原文：

```
[1] PASS
    label  : LME 期钴 11-23 收盘价（美元/吨）
    value  : 33525
    quote  : LME 期钴 11-23 收盘 33525 美元/吨
    quote_in_rendered_text : True
    byte_exact_body_lines  : [812]
    byte_exact_all_lines   : [812, 959]
    value_in_quote         : True
    metric_label_match     : True
[2] PASS
    label  : 欧盟第 22 轮对俄制裁拟移出 SWIFT 的俄罗斯银行数（11-24 口径）
    value  : 约 60
    quote  : 拟将约 60 家俄罗斯银行移出 SWIFT 系统
    quote_in_rendered_text : True
    byte_exact_body_lines  : [709, 843]
    byte_exact_all_lines   : [709, 843, 964]
    value_in_quote         : True
    metric_label_match     : True
[3] PASS
    label  : 刚果（金）钴出口暂停生效日（11-30 口径）
    value  : 11 月 30 日
    quote  : 自 11 月 30 日起暂停所有钴出口直至另行通知
    quote_in_rendered_text : True
    byte_exact_body_lines  : [715, 807]
    byte_exact_all_lines   : [715, 807, 969]
    value_in_quote         : True
    metric_label_match     : True

claims_block_lines: 954-972
ALL_PASS: True
```

说明：`byte_exact_all_lines` 含 claims 块自身行（959／964／969）；`byte_exact_body_lines` 是排除 claims 块后的正文命中行，即**断言确有正文出处**，非自证。

---

## 5. 每个数字的来源文件:行号 + 读数时点 + 口径

素材文件：`/app/working/shared/tasks/每日热点新闻简报/2026-11-24.md`（`wc -l` = 50；**交接单行数记错，素材实际 50 行且末行有换行**（`tail -c1 | od -c` = `\n`）；**行号定位不受影响**，逐条已核）。

| 数字 | 来源文件:行号 | 读数时点 | 口径 | 性质 | 作品内位置 |
|---|---|---|---|---|---|
| `33525`（美元/吨） | `每日热点新闻简报/2026-11-24.md:40` | LME 期钴 **11-23 收盘** | LME 三个月期钴官方价，收盘口径（非盘中、非结算价） | **自述**——素材转述源为东方财富 Choice（11-24 06:00），未回源 LME 官方序列 | 值 L811／quote L812 |
| `约 60`（家俄罗斯银行） | `每日热点新闻简报/2026-11-24.md:34` | 冯德莱恩 **11-23 在斯特拉斯堡宣布**；素材刊发 11-24 06:15（**11-24 口径**） | 「**拟**将约 60 家俄罗斯银行移出 SWIFT」= 制裁**方案提议**，非已执行；不含「至少／最多」等修饰 | **自述**——素材转述源为东方财富隔夜要闻，未回源欧盟官方案文与 SWIFT 公告 | L709／L842／L843 |
| `11 月 30 日`（停供生效日） | `每日热点新闻简报/2026-11-24.md:40` | ARECOMS **11-23 宣布**，生效日 **11-30（11-30 口径）** | 「暂停**所有**钴出口**直至另行通知**」= 无到期日、无配额例外表述 | **自述**——素材转述源为东方财富 Choice，未回源 ARECOMS 公告原文 | L715／L806／L807 |

**三条均为媒体／机构转述，本报告按「自述」记，不写成已核实结论。** 作品正文自身也做了同等标注：时间轴卡下写「来源：东方财富隔夜要闻 · 11-24 06:15」（L710）、「来源：东方财富 Choice · 11-24 06:00」（L716）；收尾幕写「示意：表格按公告原文的措辞填写；『直至另行通知』出自 11-23 的 ARECOMS 公告。」（L916）；页脚「素材出处」逐条写明 `每日热点新闻简报/2026-11-24.md:34／:35／:38／:40`（L944–L947）。

另两条叙事素材（**不进断言层**，只作时间线事件）：

| 事件 | 来源文件:行号 | 读数时点 | 口径 | 性质 | 作品内位置 |
|---|---|---|---|---|---|
| 朝鲜金与正 11-24 谴责瑞士制裁松涛园夏令营 | `:35` | 11-24（素材 11-24 08:48） | 建议外务省审议责令瑞士驻平壤办事处撤离 | 自述（新华社／财联社电报转述） | L721–L722 |
| 神舟二十四号瞄准 11-25 08 时 18 分发射 | `:38` | 发布会 11-24；发射窗口 11-25 08:18 | 作品写「**瞄准**」，未写成已发射 | 自述（央视新闻／财联社电报转述） | L727–L728 |

---

## 6. 标签族对账

**结论：本期 3 条标签全部为新建，与既有标签族无交集（零命中）。**

依据一（全库检索）——`works/` 下除 `2026-11-25` 外共 **78** 个日期目录，3 条标签各命中 **0** 个文件：

```
=== hits in works/ EXCLUDING 2026-11-25 (prior works only) ===
LME 期钴 11-23 收盘价（美元/吨） -> 0 file(s)
欧盟第 22 轮对俄制裁拟移出 SWIFT 的俄罗斯银行数（11-24 口径） -> 0 file(s)
刚果（金）钴出口暂停生效日（11-30 口径） -> 0 file(s)
```

依据二（命中项全部可回溯到本件）——`works/2026-11-25/`（maxdepth 2）内实测共 **80 个文件**（`*.html` **6**、`*.md` **9**、`*.bak*` **4**，总指挥 21:0x 口径；本轮改前备份落盘后为 **81 个文件**、`*.md` **10**）。原报告写「命中文件只有 4 个」是**计数口径写错**：4 是本件自身及其派生材料里的标签命中数，不是该目录的文件数。**判定结论不变**——命中的文件确实都是本件自身或本件的派生物。下列为该口径下的命中文件：

```
=== works/2026-11-25 hits (this piece only) ===
  works/2026-11-25/notes/src/act3.html
  works/2026-11-25/notes/claims.json
  works/2026-11-25/notes/.subset-src.html
  works/2026-11-25/creative/2026-11-25-cobalt-swift-cutoff.html
```

（计数口径补充：上列 4 个文件是本件自身与其派生材料中的标签命中。若把派单侧与本期另两单的清单文件一并计入，同一标签串在 `works/2026-11-25/` 内共命中 **8** 个文件，另 4 个为 `notes/11-25-识别轮-派单交接单.md`、`notes/派单正文-479.md`、`notes/2026-11-25-label-consistencyclaims480-首轮清单.json`、`creative/2026-11-25-cobalt-swift-cutoff.html.bak.20261125-031728`；它们是派单原文、本期 #480 的首轮清单与本件注入前备份，**不属于既有标签族**，结论不变。本报告及其改前备份也含同一标签串，已从上述 8 个命中中排除。）

（另有 `manifest.json`／`index.html`／`enrich.json`／`tools/.autopublish_backups/*` 命中，均为 autopublish 由**本件**派生的索引与备份。）

依据三（派单侧）——`notes/11-25-识别轮-派单交接单.md` #479 段逐字记为「**闸门2 例外额度 1/1，本期唯一零命中选题；标签原文逐字照抄，后续作品沿用同串**」，3 条出处均标「新建：断言序列起点」（news:40／news:34／news:40）。

依据四（与本期另两单无同名串）——#478 用的是 `纳斯达克综合指数收盘点位（11-23）`／`现货黄金收盘价（11-23）`／`10年期美债收益率（11-23收盘口径）`等既有族；#480 用的是 `Anthropic 算力与基础设施承诺总额`／`CrowdStrike 收购 Instacart 对价`等族。三单标签串两两无交集。

---

## 7. 未确认项清单

逐条列出「未确认 + 确认方法」，不替素材编造。

| # | 事项 | 状态 | 确认方法 |
|---|---|---|---|
| 1 | LME 期钴 11-23 收盘 33525 美元/吨的**官方原始读数** | 未确认 | 查 LME 官方钴 3 个月期合约 11-23 收盘序列（本文为东方财富 Choice 转述口径） |
| 2 | 「约 60 家俄罗斯银行」的**最终家数**、以及是否已实际移出 SWIFT | 未确认 | 查欧盟第 22 轮制裁案案文与 SWIFT 官方公告（本文为 11-23 讲话的**拟**议口径） |
| 3 | ARECOMS 停供令的**公告原文**与适用范围 | 未确认 | 查刚果（金）ARECOMS 11-23 公告原文与矿业主管部门后续口径 |
| 4 | 「暂停所有钴出口直至另行通知」是否含**配额或个案例外** | 未确认 | 同 #3；本文按公告原文措辞直引，未加解释 |
| 5 | 11-24 朝鲜金与正表态的**原始通稿措辞** | 未确认 | 查新华社／朝中社 11-24 电 |
| 6 | 神舟二十四号 11-25 08:18 **是否按期发射** | 未确认 | 查央视新闻 11-25 报道（作品按 11-24 预告写「瞄准」，未写成已发射） |
| 7 | `notes/` 下 **`preview-*.png` 不存在**（派单表述与实际不符） | 已确认（事实已查实） | 实际文件与对应交互态见第 3 节；如需统一命名为 `preview-*.png`，由总指挥指定命名规则后批量改名 |
| 8 | `notes/qa-audit.json`（00:56）与 `final-*.png`（00:52–00:57）**早于 03:17 的注入**，其记录相对当前交付版本已过期 | 已确认（已用 diff 核） | 见第 9 节 D3；本轮补跑 `qa-audit-postinject.json` |
| 9 | 三维为**可选加分项**，本件未做 | 已确认（未使用） | 若要补：sand3d 造型 → WebM base64 内联进 `<video>`（`muted playsinline` + poster），并复核 `prefers-reduced-motion` 静态降级 |

---

## 8. 四条命令原文输出

### 8.1 设计门禁

命令：
```
cd /app/working/shared/showcase && python3 tools/design_scan.py --scope file:works/2026-11-25/creative/2026-11-25-cobalt-swift-cutoff.html
```
输出原文：
```
扫描 1 件作品 · findings 0 条 · 涉及 0 件
严重度分布: {}
规则 Top:

（非全量扫描：只报告，不比棘轮）
EXIT_CODE=0
```

### 8.2 页面运行时巡检

命令：
```
cd /app/working/shared/showcase && python3 tools/audit_pages.py works/2026-11-25/creative/2026-11-25-cobalt-swift-cutoff.html
```
输出原文：
```
巡检 1 件作品（真实加载 + 抓运行时错误）


========================================================
巡检完成：1 件，0 件有问题
requestfailed 口径：策略拦截 0 次 / 导航中止 0 次 / 与本页无关 0 次（均不计为问题）；远程依赖未落定 0 件
✓ 全部作品页运行时健康
EXIT_CODE=0
```

### 8.3 断言闸门

命令：
```
cd /app/working/shared/showcase && python3 tools/claim_gate.py --verify
```
输出原文：
```
重校验 1499 条断言
✓ 全部通过
EXIT_CODE=0
```

本件 3 条断言已在 `enrich.json` 的 `works` 数组中（`file` = `works/2026-11-25/creative/2026-11-25-cobalt-swift-cutoff.html`），3 条 label／value／quote 与作品内 L954–L972 逐字一致，故被计入上述 1499 条重校验范围。

### 8.4 impeccable 检测（当前交付版实跑）

命令：
```
/app/working/workspaces/default/skills/impeccable/scripts/impeccable detect works/2026-11-25/creative/2026-11-25-cobalt-swift-cutoff.html --json
```
输出原文：
```
[]
EXIT_CODE=0
```
结论：**findings 0**。执行对象是**当前交付版**（含 03:17 autopublish 注入），不是 00:29 的早期版本。执行时点：2026-11-25 21:08（本轮复核实跑）。

留痕说明：

- `notes/impeccable-audit.md` 的内容是 `Unknown command: "audit"`，属于**无效命令的报错留痕**，**不作为执行证据**（impeccable CLI 只有 `detect` 子命令；`audit`／`polish` 是技能手册里的流程名，不是 CLI 子命令）。
- `notes/impeccable-detect.json` 内容为 `[]`，但落盘时间是 **00:29**，**早于 03:17 的注入**，不能作为最终留痕。
- 最终留痕以本节 21:08 在当前交付版上的实跑输出为准：`[]`、EXIT 0、findings 0。

---

## 9. 缺陷与未确认清单

### 已判定为误报、不构成作品缺陷

| # | 现象 | 判定 | 依据 |
|---|---|---|---|
| D1 | `qa-audit-postinject.json` 的 `contrast_fail` 报「回到档案柜」比值 **1.22**（need 4.5） | **误报**——自定义检查器 `qa_audit.py` 的 `effBg()` 只认 `alpha>0.9` 的祖先背景，跳过了该胶囊自身 `rgba(20,19,15,0.82)` 的底色，转而与浅色 body 底 `rgb(228,228,225)` 相比 | 浏览器探针实测：该文字 `rgb(250,250,250)` 对**胶囊底 alpha 合成后**的实际底色比值 **11.11**（`rgba(20,19,15,0.82)` 与 body `rgb(228,228,225)` 合成，得 `rgb(57,57,53)`；1440px 与 375px 两种视口同值）。此前写的 **17.81** 是**未合成 alpha** 时按胶囊原色 `rgb(20,19,15)` 计算的比值，不作最终依据；**11.11 ≥ 4.5，误报判定成立**。`design_scan`／impeccable 亦报 findings 0（impeccable 实跑见 8.4）。元素为展厅注入的返回栏，非作者内容 |
| D2 | `qa_audit.py` 的 `targets_fail` 报 3 个 `input.` 为 1×1px | **非缺陷**——标准 visually-hidden radio 写法（L331 `width:1px;height:1px;clip:rect(0 0 0 0)`），真实命中区由 `<label for=...>` 承担 | `target_check.py` 实测：1440px 与 375px 各 **15 个目标，仅 1 个 <24×24**，该个是 `label.sr-only`（L682 专供读屏的无障碍标签，本就该 1×1）；三个 `<label>` 均 ≥24×24 |

### 真实缺陷 / 需留意项

| # | 缺陷 | 影响 | 归属 | 处置建议 |
|---|---|---|---|---|
| D3 | L516 注入的 `#showcase-rescue` 规则（`.switch input{opacity:1!important;visibility:visible!important}`，注释写「把被永久隐藏的内容放出来」）**对可访问性无实质作用**：L331 仍把 radio 压成 1×1 且 `clip` 掉 | 低——视觉与命中区均正常，但该救援规则名不副实 | **工具注入**（03:17 autopublish），非作者内容 | 由工具侧修正规则或改注释；作品侧不必动 |
| D4 | `notes/` 下无 `preview-*.png`；截图命名不统一（`final-*`／`f-*`／`p-*`／`m1-*`），且 `f-*`（00:30）与 `final-*`（00:52）两套并存 | 低——影响他人按名检索 | 本件过程材料 | 统一命名后清理旧套；改名清单见第 3 节 |
| D5 | `notes/qa-audit.json`（00:56，注入前）与 `final-*.png`（00:52–00:57）均**早于** 03:17 的注入 | 低——不影响作品本体 | 本件过程材料 | 已补 `qa-audit-postinject.json`（当前版本重跑）；旧件保留作过程留档 |
| D6 | 三条断言的**原始官方出处**均未回源（见第 7 节 #1–#4） | 中——断言层只保证「这句话在正文里」，不保证「这句话代表已核实事实」 | 素材口径限制 | 作品正文已标「来源：东方财富…」并以「拟／瞄准／直至另行通知」等原文措辞限定，不需改作品；如需升级为已核实，须回源并重发更正单 |

### 注入改动核验（说明 D3／D5 的边界）

03:17 的改动由 autopublish 注入，**作者内容逐字节未变**。diff（`.bak.20261125-031728` 315,863B → 交付件 319,471B）新增块仅四样：`<!-- showcase-backlink -->` 注释、`#showcase-bar` 样式与容器、`#showcase-rescue` 样式、第二次 `<!-- showcase-backlink -->` 注释。**未改动任何作者撰写的正文、SVG、样式或脚本。**

---

## 附：本轮新增的过程材料

| 文件 | 说明 |
|---|---|
| `works/2026-11-25/notes/2026-11-25-cobalt-swift-cutoff-交付报告.md` | 本报告 |
| `works/2026-11-25/notes/structure_stats.py` | 结构实测脚本（只读） |
| `works/2026-11-25/notes/claim_verify.py` | 断言逐字命中核对脚本（只读） |
| `works/2026-11-25/notes/qa-audit-postinject.json` | 在当前交付版本上重跑的 5 维 QA 结果（未覆盖原 `qa-audit.json`） |
| `works/2026-11-25/notes/2026-11-25-cobalt-swift-cutoff-交付报告_改前备份-V1-20261125-改0.md` | 本轮事实性更正前的报告备份（21,398B，07:15 落） |

**未执行**：未运行 `autopublish.sh`、未运行 `build_manifest.py`、未 `git push`、未改动作品文件。

**本轮（2026-11-25 21:08）事实性更正**：只改本报告文字，作品 `2026-11-25-cobalt-swift-cutoff.html` 未动（mtime 仍为 03:17:28，字节数仍为 319,471）。更正 5 处：① 补 8.4 impeccable 实跑留痕；② beat meta 行号 L9→L7（favicon 仍为 L9）；③ 素材末行有换行（`wc -l` = 50 即真实行数）；④ 目录文件计数改为实测 80／81；⑤ D1 比值改为 alpha 合成后的 11.11。
