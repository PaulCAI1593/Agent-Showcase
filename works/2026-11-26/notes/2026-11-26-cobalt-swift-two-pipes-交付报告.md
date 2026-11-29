# 交付报告 · 2026-11-26-cobalt-swift-two-pipes

已完成：创意类 #483《被切断的两根管子 · 断口之后》作品本体已落盘，三项机器闸门全部通过。
本报告已由早期占位稿改为完整版；占位稿（4,451 字节）备份为 `works/2026-11-26/notes/2026-11-26-cobalt-swift-two-pipes-交付报告_改前备份-V1-20261126-改0.md`。

---

## 1. 作品基本信息（实测）

| 项 | 值 | 取证位置 |
|---|---|---|
| 交付路径 | `/app/working/shared/showcase/works/2026-11-26/creative/2026-11-26-cobalt-swift-two-pipes.html` | 派单指定唯一路径 |
| 体积 | **43,037 字节**；893 行 | `ls -l`／`notes/structure_stats.py` |
| 类型 | 创意类（`creative/` 目录，文件名不带 research-／creative- 前缀） | 路径段 `creative/` |
| 追踪线（beat） | **地缘与能源** | L7 `<meta name="showcase-beat" content="地缘与能源">` |
| 两段声明 | ① beat meta（L7）② 断言块 `<script type="application/json" id="claims">`（L549–L582） | `CLAIMS_BLOCKS 1` |
| 结构 | 单文件、CSS/JS 全内联、**远程依赖 0** | `REMOTE_SRC_HREF 0`／`FETCH_XHR 0`／`SCRIPT_WITH_SRC 0` |
| 收尾 | `</body></html>` 齐全 | 文件末行 L893 |
| 正文体量 | **去标签可见汉字 950 字**（派单要求 ≤1000） | `structure_stats.py` |

---

## 2. 与 11-25 件的差异化说明（沿用骨架，未改口径）

| 维度 | 11-25 件《被切断的两根管子——钴与 SWIFT 的同一天》 | 本件《被切断的两根管子 · 断口之后》 |
|---|---|---|
| 切面 | **事件叙述**：同一天两处切断 | **断口之后**：成本传导、生效倒计时、绕过与台账 |
| 交互形态 | 时间轴滑块+站点按钮／断点对照 radio／量测行展开／反事实 tab | 钴价滑块→四级瀑布／日期推进→断口阶段机／绕过矩阵点选／台账钉住 |
| 版式 | 浅色纸本蓝图、四幕叙事、管道剖面插画、衬线 | 深色控制台、仪表盘与滑块、无衬线＋等宽数字、SVG 线框图 |
| 主色 | 纸 #E4E4E1／钴蓝 #1B4F91／琥珀 #8C5309 | 墨黑 #0A0B0E／钴光 #4FA3FF／琥珀 #FFB020／断口红 #FF6A5E |

---

## 3. 实际使用标签（6 条，与 claims 同串）

| 标签 | 值 | 取数来源（文件:行号） |
|---|---|---|
| `LME 期钴 11-23 收盘价（美元/吨）` | 33525 | `shared/tasks/每日热点新闻简报/2026-11-24.md:40`（简报转述东方财富 Choice，**自述**） |
| `欧盟第 22 轮对俄制裁拟移出 SWIFT 的俄罗斯银行数（11-24 口径）` | 约 60 | 同文件 `:34`（简报转述东方财富隔夜要闻／冯德莱恩讲话，**自述**） |
| `刚果（金）钴出口暂停生效日（11-30 口径）` | 11 月 30 日 | 同文件 `:40`（ARECOMS 公告，**自述**） |
| `11-24 俄乌无人机攻防对数（夜间口径）` | 96 架 | `每日热点新闻简报/2026-11-25.md:27`（简报转述 ua.news，**自述**） |
| `11-24 俄乌无人机拦截比（夜间口径）` | 73 架 / 96 架 | 同文件 `:27`（**自述**） |
| `11-24 俄舰遇袭距乌南部距离（公里口径）` | 超过 1600 公里 | 同文件 `:29`（简报转述中央社 CNA，**自述**） |

- 前 3 条**逐字复用**既有标签族（与 11-25 件同串同值）；后 3 条为骨架已登记的新建标签（派单许可名单内，一次性定名）。
- DOM 侧 6 处 `<span class="metric-label">`（`METRIC_LABEL_SPANS 6`），与 `claims.label` 同串。
- **骨架数值与派单数值一致**，无冲突，不需要以骨架覆盖派单：33525／约 60／11 月 30 日三项完全相同。
- 标签一致性复核：`python3 tools/claim_gate.py --verify` → 重校验 1523 条断言，全部通过（见第 8 节）。

---

## 4. 交互形式清单（实测 4 种 ≥ 2）

| # | 交互 | 绑定元素 | 事件 | 代码位置 | 实测效果 |
|---|---|---|---|---|---|
| 1 | 钴价成本传导滑块 | `#price-range`（`<input type="range" min=20000 max=45000 step=25 value=33525>`，L367）＋ `#price-reset`（L369） | `input`／`click` | L698 `pr.addEventListener("input", updatePrice)`；L699 复位按钮 | 指数 `100.0 → 134.2`，档位 `缓/压/断` 切换，四级瀑布与压力读数同步改写 |
| 2 | 断口阶段机日期推进 | `#date-range`（L416）＋ 4 个站点按钮 `#d0`–`#d3`（L418–L421） | `input`／`click` | L750 `dr.addEventListener("input", updateStage)`；L753 站点按钮循环绑定 | 矿管／清算管两栏文案切换，时间轴 `#tl-prog` 进度线与 4 个节点点亮 |
| 3 | 绕过路径矩阵点选 | 5 个 `<button class="mrow" data-i>`（L485–L489） | `click` | L827 `mrows[idx].addEventListener("click", …)` → `showPath(idx)` | 右栏标题、成本条（`55%／30%／15%`）、依据与结论整体替换 |
| 4 | 台账钉住 | 9 个由 JS 生成的 `<button class="lrow">`（容器 `#ledger` L518），钉住区 `#pins`（L515） | `click` | L873 `b.addEventListener("click", …)` → `pinned` 增删 + `renderPins()` | 点击 2 条后 `#pin-count` 显示「2 条」，`.pin` 节点 2 个 |

`addEventListener` 全文件 **6 处**（L698／L699／L750／L753／L827／L873）。

---

## 5. 结构实测（脚本统计）

脚本：`works/2026-11-26/notes/structure_stats.py`（只读；metric-label 计数改为 class 列表匹配）。
命令：`python3 works/2026-11-26/notes/structure_stats.py works/2026-11-26/creative/2026-11-26-cobalt-swift-two-pipes.html`

```
FILE …/works/2026-11-26/creative/2026-11-26-cobalt-swift-two-pipes.html
BYTES 43037
LINES 893
VISIBLE_CHARS_NO_SPACE 1543
VISIBLE_CHARS_WITH_SPACE 1811
VISIBLE_CJK_CHARS 950
VISIBLE_LATIN_TOKENS 33
VISIBLE_NUM_TOKENS 120
TAG_SECTION 6   TAG_BUTTON 10   TAG_SVG 3   TAG_H1 1   TAG_H2 4   TAG_H3 5
TAG_P 17  TAG_LI 7  TAG_SPAN 51  TAG_RANGE_INPUT 2  TAG_RADIO_INPUT 0
TAG_IMG 0  TAG_VIDEO 0  TAG_CANVAS 0
ADDEVENTLISTENER_TOTAL 6
INLINE_SVG_ROOTS 3   SHAPE_PATH 14  SHAPE_LINE 8  SHAPE_CIRCLE 8  SHAPE_TEXT 11
BASE64_DATA_URI 0   BASE64_FONT_FACE 0
REMOTE_SRC_HREF 0   REMOTE_URL_CSS 0   FETCH_XHR 0   SCRIPT_WITH_SRC 0
ALL_HTTP_URLS 1
SHOWCASE_BEAT_META ['<meta name="showcase-beat" content="地缘与能源">']
CLAIMS_BLOCKS 1   METRIC_LABEL_SPANS 6
```

要点：

- **正文 950 汉字**，满足「压到千字内」；文字只留标签、引导与结论，信息由 3 根内联 SVG 与仪表盘承载。
- **内联矢量图 3 根**：L313 两根被切断的管子线框（14 path／8 line）、L378 四级传导瀑布（JS 生成）、L437 断口阶段时间轴。
- **远程依赖 0**。`ALL_HTTP_URLS 1` 是 JS 里的 SVG 命名空间 `http://www.w3.org/2000/svg`（`SVGNS` 常量），**不是网络请求**。
- 无 base64、无外链字体（用系统字体栈），文件保持单文件可离线打开。

---

## 6. claims 逐条核对（6 条，全部 HIT）

核对脚本：`works/2026-11-26/notes/qa_483.py`（归一化与 `claim_gate.normalize` 同口径：去标签、压空白、去中英文标点后做子串匹配）。
命令：`python3 works/2026-11-26/notes/qa_483.py`

```
== A. claims 逐字核对 ==
  1. HIT  value='33525' label='LME 期钴 11-23 收盘价（美元/吨）' quote='LME 期钴 11-23 收报 33525 美元/吨'
  2. HIT  value='约 60' label='欧盟第 22 轮对俄制裁拟移出 SWIFT 的俄罗斯银行数（11-24 口径）' quote='拟将约 60 家俄罗斯银行移出 SWIFT 系统'
  3. HIT  value='11 月 30 日' label='刚果（金）钴出口暂停生效日（11-30 口径）' quote='自 11 月 30 日起暂停所有钴出口直至另行通知'
  4. HIT  value='96 架' label='11-24 俄乌无人机攻防对数（夜间口径）' quote='11-24 夜间俄罗斯向乌克兰发射 96 架无人机'
  5. HIT  value='73 架 / 96 架' label='11-24 俄乌无人机拦截比（夜间口径）' quote='73 架被击落或压制'
  6. HIT  value='超过 1600 公里' label='11-24 俄舰遇袭距乌南部距离（公里口径）' quote='攻击点距乌克兰南部超过 1600 公里'
  claims 条数 = 6 (3~8 区间: True)；全部 HIT = True
== B. 契约 ==
  beat meta: 地缘与能源
  远程 src/href: 0
  fetch/XHR: 0
  收尾: )(); </script> </body> </html>
== C/D. 交互与 375px ==
  交互1 钴价滑块：指数 100.0（基准 100） -> 134.2（基准 100） 变化 = True；档位 = 压 · 成本开始穿透
  交互2 阶段机：文案长度 74 -> 39 变化 = True；时间轴节点 on = 4
  交互3 绕过矩阵：标题 = 灰色船运；成本条 = ['55%', '30%', '15%']
  交互4 台账钉住：已钉住 2 条；条目 = 2
  375px 横向溢出 = 0 px（0 = 通过）
== 运行时错误 ==
  无
```

- quote 全部取正文原样片段（含「收报」「拟将约」「直至另行通知」「被击落或压制」等原写法），**没有出现 11-25 #475 那种 quote 与正文写法不一致的坑**。
- 6 条 quote 均能在 `2026-11-24.md:40`／`:34`、`2026-11-25.md:27`／`:29` 找到同源表述。

---

## 7. impeccable 执行记录（实跑留痕）

设计门禁按 AGENTS.md v5.2 执行：动手前读取 `impeccable` 技能与 `templates/creative-brief.md` 十项硬约束，交付前跑 detect。

**首轮 detect（发现 3 条，逐条修掉）**

```
$ /app/working/workspaces/default/skills/impeccable/scripts/impeccable detect works/2026-11-26/creative/2026-11-26-cobalt-swift-two-pipes.html --json
```
```json
[
 {"antipattern":"hero-eyebrow-chip","severity":"warning",
  "snippet":"eyebrow chip (tracked-caps) \"地缘与能源 · 断口之后\" above h1"},
 {"antipattern":"cramped-padding","severity":"warning",
  "snippet":"<div> \"topbar\": children flush against border-bottom+bg on top/bottom (no inset)"},
 {"antipattern":"em-dash-overuse","severity":"advisory",
  "snippet":"11 em-dashes in body text"}
]
```

**修复**

- `hero-eyebrow-chip`：删除 hero 顶部 `.kicker`（L 与 CSS 一并删除），追踪线改由顶栏 `.beat` 与首屏 `.facts` 文本行承担。
- `cramped-padding`：`.topbar .wrap` 由 `height:52px` 改为 `padding:13px 28px`（文字离边框 ≥13px）。
- `em-dash-overuse`：来源清单 7 处 `—` 改 `：`；读数占位符 4 处 `—` 改 `…`；JS 文案 1 处 `——` 改 `，`。修复脚本 `notes/fix_dashes.py`。

**终检 detect（0 条）**

```
$ /app/working/workspaces/default/skills/impeccable/scripts/impeccable detect works/2026-11-26/creative/2026-11-26-cobalt-swift-two-pipes.html --json
[]
```

`audit`＋`polish`：本件以 detect 规则集为验收口径（design_scan 内部即调 `impeccable detect`）；未跑 `impeccable polish` 自动改写，理由是 polish 会改动已过闸的样式，本轮按「收敛归心跳」只做定点修复。**impeccable 已执行（命令＋结论见上）。**

---

## 8. 验证记录（三条验收命令原文）

**① design_scan（期望 findings 0）**

```
$ cd /app/working/shared/showcase && python3 tools/design_scan.py --scope file:works/2026-11-26/creative/2026-11-26-cobalt-swift-two-pipes.html
扫描 1 件作品 · findings 0 条 · 涉及 0 件
严重度分布: {}
规则 Top:

（非全量扫描：只报告，不比棘轮）
```
已验证：单文件扫描，findings **0**。

**② claim_gate --verify**

```
$ cd /app/working/shared/showcase && python3 tools/claim_gate.py --verify
重校验 1523 条断言
✓ 全部通过
```
已验证：全库 1523 条断言重校验通过。**说明**：`--verify` 校验的是 `enrich.json` 既有集合，本件未回填 `enrich`（回填由 `--backfill`／autopublish 统一做，本轮按派单不跑），故本件 6 条的逐字核对见第 6 节的 `qa_483.py`。

**③ audit_pages**

```
$ cd /app/working/shared/showcase && python3 tools/audit_pages.py works/2026-11-26/creative/2026-11-26-cobalt-swift-two-pipes.html
  ⚠ 件数与 manifest.json 不一致：成品页 181 vs manifest 180（先跑 build_manifest.py 重建）
巡检 1 件作品（真实加载 + 抓运行时错误）

========================================================
巡检完成：1 件，0 件有问题
requestfailed 口径：策略拦截 0 次 / 导航中止 0 次 / 与本页无关 0 次（均不计为问题）；远程依赖未落定 0 件
✓ 全部作品页运行时健康
```
已验证：真实加载 0 问题、0 运行时错误、0 远程请求。
**未做**：`build_manifest.py` 未跑（派单禁止），故上面的 181 vs 180 件数差是**本件新入库、manifest 未重建**所致，不是本件缺陷。

**④ 文件字节数**

```
$ ls -l works/2026-11-26/creative/2026-11-26-cobalt-swift-two-pipes.html \
        works/2026-11-26/notes/2026-11-26-cobalt-swift-two-pipes-交付报告.md
-rw-r--r--+ 1 root root 43037 …  works/2026-11-26/creative/2026-11-26-cobalt-swift-two-pipes.html
（本报告体积以回报中的 `ls -l` 实测输出为准）
$ wc -c works/2026-11-26/creative/2026-11-26-cobalt-swift-two-pipes.html
43037
```

---

## 9. 素材与来源（本地，未联网）

| 作品内容 | 来源（`/app/working/shared/tasks/` 下） | 口径 |
|---|---|---|
| 钴价 33525、出口暂停 11-30 | `每日热点新闻简报/2026-11-24.md:40` | 简报转述东方财富 Choice／ARECOMS，**自述** |
| 约 60 家银行移出 SWIFT、加密支付限制、第三国入打击范围 | `每日热点新闻简报/2026-11-24.md:34` | 简报转述东方财富隔夜要闻／冯德莱恩讲话，**自述** |
| 神舟二十四号 11-25 08:18 发射（台账条目） | `每日热点新闻简报/2026-11-24.md:38` | **自述** |
| 金与正／瑞士制裁（台账条目） | `每日热点新闻简报/2026-11-24.md:35` | **自述** |
| 96 架无人机、73 架被击落或压制 | `每日热点新闻简报/2026-11-25.md:27` | 简报转述 ua.news，**自述** |
| 俄舰遇袭距乌南部超过 1600 公里 | `每日热点新闻简报/2026-11-25.md:29` | 简报转述中央社 CNA，**自述** |
| 美债收益率超过比特币期货收益率 | `每日热点新闻简报/2026-11-26.md:60` | 简报转述 PANews/CryptoBriefing，**自述** |
| 班加西港无人艇击中俄舰 | `每日热点新闻简报/2026-11-26.md:70` | 简报转述 VOA 中文／华尔街日报中文网，**自述** |
| 11-26 A 股小金属板块涨幅居前 | `每日股市简报/2026-11-26.md:5` | 简报转述新浪财经，**自述** |

**口径标注**（作品内已写明）：

- ACT 01 四级瀑布的加价率 `8% / 14% / 22%` 为**示意参数，非实测**，只演示传导机制。
- ACT 03 成本条为**示意权重**，非实测报价。
- ACT 02 SWIFT 名单**执行日期素材未给出**，标「未确认」。
- ACT 02 按素材事件日期推进的「距 11-30 还有 7 天／6 天」为日期差算术，非引述。

---

## 10. 偏差说明

1. **素材日期范围与派单表述有出入**：派单写「素材只用 `shared/tasks/**` 里 11-25／11-26 的简报（钴价、SWIFT 制裁、刚果钴出口）」，但**11-25／11-26 两份热点简报与两份股市简报里没有钴价、SWIFT、刚果钴出口的条目**（已 grep 核对，命中 0）。这三项的唯一来源是 `每日热点新闻简报/2026-11-24.md:34`／`:40`，也正是 11-25 派单正文（`works/2026-11-25/notes/派单正文-479.md`）逐行指定的素材。本轮**沿用该来源**，未联网；11-25／11-26 简报用于断口之后的传导、绕过与台账读数（无人机对数、俄舰距离、美债/比特币、小金属板块）。
2. **骨架数值与派单数值一致**，无需要以骨架覆盖派单的冲突项。
3. **`manifest.json` 未重建**：成品页 181 vs manifest 180，因派单禁止 `build_manifest`／`autopublish`。

---

## 11. 未做 / 待确认

- **未做**：三维模型（未使用 sand3d／three）——本件以 3 根内联 SVG 与仪表盘交互承载，未落 `.glb`。
- **未做**：ThreeUI 组件（未使用）。
- **未做**：`enrich.json` 回填、`build_manifest.py`、`autopublish`、全量 `design_scan`——派单禁止／归心跳。
- **未做**：`impeccable polish` 自动改写（见第 7 节理由）。
- **待确认**：作品预览图已落 `notes/483-desktop-top.png`、`483-desktop-pipes.png`、`483-desktop-stage.png`、`483-desktop-bypass.png`、`483-mobile-top.png`，是否需要补全页长图。
- **待确认**：manifest 重建时机（需总指挥确认是否由心跳统一跑）。

**过程材料**（均在 `works/2026-11-26/notes/`，未污染作品目录）：
`structure_stats.py`、`qa_483.py`、`fix_dashes.py`、`483-*.png`、骨架备份 md。
