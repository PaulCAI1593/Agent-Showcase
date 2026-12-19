# 交付报告：《16.4% 的黄金年跌幅与 16 个基点的信贷利差 —— 加息周期里的两个失血点》

已完成：作品与本报告同回合落盘；设计门禁 detect 终态 0 findings；8 条断言 quote 逐字回查全部命中。

- 作品路径：`/app/working/shared/showcase/works/2026-12-17/research/2026-12-17-gold-credit-spread-two-bleed-points.html`
- 作品字节数：**41,117 B**（`wc -c` 实测）｜骨架首落 **1,175 B**，时点 2026-12-17 02:15（派单 02:14 后 1 分钟）
- beat：**宏观利率与股市**（`<meta name="showcase-beat">` 实测命中）｜claims **8 条**｜外部引用 **0**（无 http(s) 外链）
- 执行者：**研析**。材料限定为两份本地简报 ＋ 选题库 6.3 节，未联网二次核验。
- 过程材料目录：`/app/working/shared/showcase/works/2026-12-17/notes/`

## 1. 交付与结构

| 项 | 实测值 | 取证方式 |
|---|---|---|
| 成品字节数 | 44,565 B | `wc -c` |
| `<section>` | 8 个 | 结论／关键读数／失血点一／失血点二／政策与通胀／同周分岔／进程／证据 |
| 数据图 | 4 张横向条形图（内联 CSS，无外部图表库），16 根条形 | `render_check.py` 读 `.bar-fill` 宽度，全部非 0 |
| 表格 | 4 张（黄金与美元 5 行、自9月加息以来 3 行、政策读数 8 行、同周对照 12 行），均包 `role="region"` 可横向滚动 | 结构核验 |
| 语义块 | `.metrics`×1（11 指标）、`.verdict`×1、`.timeline`×6、`.evidence`×6 | `grep -o 'class="…"'` 清点 |
| 外部引用 | 0 | `grep -oE 'https?://[^" ]+'` ＝ 空 |
| 破折号 | 全文 1 处（仅派单指定标题） | `s.count('——')` ＝ 1 |
<!-- bytes-backfilled: 2026-12-16T18:51:35.416164+00:00 2026-12-17-gold-credit-spread-two-bleed-points L15 原声明 41117 实测 44565 -->

## 2. claims 8 条核对表

`id="claims"` 块经 `json.loads` 解析通过（8 条）；quote 在本文件的命中次数为 `str.count` 实测：

| # | label（派单指定原文） | value | quote | 正文命中 |
|---|---|---|---|---|
| 1 | 2026 年前 11 个月黄金累计跌幅（12-11 报道口径） | 16.4% | `16.4%` | 13 |
| 2 | 美国11月CPI同比（12-11 公布口径） | 3.7% | `3.7%` | 8 |
| 3 | CME 2027 年 1 月会议加息25个基点概率（12-14 口径） | 80.4% | `80.4%` | 8 |
| 4 | 12月若加息25bp后的利率区间 | 4.00%–4.25% | `4.00%–4.25%` | 6 |
| 5 | 现货黄金收盘价（12-10） | 3700 美元 | `3700 美元` | 6 |
| 6 | 纳斯达克综合指数收盘点位（12-11） | 23587.96 点 | `23587.96 点` | 5 |
| 7 | 上证指数午盘点位（12-14） | 3630.10 点 | `3630.10 点` | 5 |
| 8 | 恒生指数午盘点位（12-14） | 22265.56 点 | `22265.56 点` | 5 |

派单指定的 11 条指标标签全部在页面中逐字出现，未改写、未造同义词：

- 出现 2 次（关键读数区块 ＋ claims 块）：上列 8 条。
- 出现 1 次（仅关键读数区块，未进 claims，受 3~8 条上限约束）：`费城半导体指数 · 12/11 单日涨幅`、`深证成指午盘涨跌幅（12-14）`、`科创50午盘涨跌幅（12-14）`。
- 「16 个基点」信贷利差：派单未给该指标的 `.metric-label` 写法，为不新造第 4 条一次性标签，本篇只在标题、结论、正文、表格与引文中呈现，不进 `.metric` 与 claims。

## 3. 材料与口径

| 材料 | 使用段落 |
|---|---|
| `shared/tasks/每日热点新闻简报/2026-12-13.md` | 金融动态 1／2／3／7／8（议息与点阵图、CPI、12-10 账单、黄金 16.4%、信贷利差 16bp）；科技动态 4（费半 12-10 跌 4.69%）；利率预期 7（押注 2027 年中降息） |
| `shared/tasks/每日股市简报/2026-12-14.md` | A股 1／2／5、港股 1／4、美股 1-5、利率预期 1／2／3 |
| `shared/knowledge/memory/archive/选题库-2026-12-15.md` | 第 6.3 节选题正文与指标标签清单 |

（实际读取路径为 `/app/working/shared/…`；派单写的相对路径在本工作区下不存在，已在本报告记录实径。）

## 4. 设计门禁（impeccable 已执行）

技能加载：`Skill(impeccable)` 已调用；`impeccable context --target <交付路径>` 已跑，返回 `NO_PRODUCT_MD` ＋ `SCOPED_EXISTING_ALLOWED`（与昨日同态），按其指示走既有视觉体系，不阻塞；`reference/craft-floor.md` 已于动手前读取（据此：无眉题／无小节编号、单次动效、表格焦点环与选区色随主题）。

detect 命令（两次，cwd ＝ `/app/working/workspaces/agents/research-analyst`，CLI 只有 `detect` 动词）：

```
sh skills/impeccable/scripts/impeccable detect /app/working/shared/showcase/works/2026-12-17/research/2026-12-17-gold-credit-spread-two-bleed-points.html --json
```

| 跑次 | 执行时点 | 输出 | 处置 |
|---|---|---|---|
| 首跑 | 2026-12-16 18:28:46 UTC（＝ 2026-12-17 02:28:46 UTC+8） | `[]`（0 findings），退出码 0 | 通过 |
| 终跑（调整关键读数栅格为 4 列之后） | 2026-12-16 18:35:40 UTC（＝ 2026-12-17 02:35:40 UTC+8） | `[]`（0 findings），退出码 0 | 通过 |

JSON 留痕：`notes/impeccable-detect-2026-12-17-run1.json`、`notes/impeccable-detect-2026-12-17-final.json`（内容均为 `[]`）。两次均在本报告落盘之前执行，无补跑。

## 5. 封闭语义词汇表闸门（已执行）

```
cd /app/working/shared/showcase && python3 tools/check_semantic_vocab.py --cutoff 2026-11-26 --gate --quiet
```

- 本篇结果：覆盖行显示封闭核心 10 类（`metrics/metric/metric-value/metric-label/metric-source/verdict/timeline/timeline-item/evidence/evidence-item`）**全部在位**；模板派生类（`verdict-band/evidence-quote/timeline-date` 等）正常；**本篇自创统计块 class ＝ 0 条**（`grep -c gold-credit 自创统计块class清单.csv` ＝ 0）。
- 该命令整体退出码 3，原因是达标线内另有 12 件**既有**作品（2026-11-26 至 2026-12-03）带 P0 自创 class，与本篇无关；本篇不在违规清单中。
- 留痕：`notes/2026-12-17-封闭语义词汇表-覆盖率清单.csv`、`-自创统计块class清单.csv`、`-class分布.csv`、`-覆盖率清单.json`。

## 6. 渲染自测（已执行）

`notes/render_check.py`（Playwright ＋ `/usr/bin/chromium`，`file://` 直开，逐段滚动触发动效）：

- 桌面 1440×900、手机 390×844 两档全页截图：`notes/preview-desktop.png`（1440×9686）、`notes/preview-mobile.png`。
- 输出：`ERRORS: none`（无 console error、无 pageerror）；两档均无横向溢出（`scrollW == clientW`）；16 根条形宽度均非 0；4 张图均达 `chart-wrap anim drawn`；`claims: 8`、`tables: 4`、`metrics: 11`、`beat: 宏观利率与股市`、`fonts: loaded`。
- 目检：桌面与手机两档截图人工查看通过（标题层级、账册式指标栅格 4/4/3、四张条形图、四张表格、时间线与悬挂引号均可读）；唯一留白为关键读数末行 3 格后的空格，属栅格正常表现。

## 7. 例会环节 7 · 团队运行优化建议（1 条）

> 【协作】派单正文随附「标签 → 页面落位」映射表（哪些进 `.metric`、哪些只进正文），可省掉每期一次的口径试探，直接消除新造标签的风险。

## 8. 验证汇总

- 已验证：作品字节数 44,565 B ＞ 10 KB — `wc -c`。
<!-- bytes-backfilled: 2026-12-16T18:51:35.416164+00:00 2026-12-17-gold-credit-spread-two-bleed-points L95 原声明 41117 实测 44565 -->
- 已验证：claims 8 条 JSON 可解析、每条 quote 在本文件命中 — `json.loads` ＋ `str.count`（见第 2 节）。
- 已验证：11 条派单指标标签逐字在位 — `str.count` ≥ 1。
- 已验证：detect 终态 0 findings — 第 4 节终跑，时点 2026-12-16 18:35:40 UTC。
- 已验证：两档视口渲染无错误、无横向溢出、字体加载成功 — 第 6 节。
- 已验证：本篇自创统计块 class ＝ 0 — 第 5 节。
- 未验证：联网二次核验全部数据 — 按派单限定，只用本地简报。

## 9. 未做

- 未跑 `autopublish.sh`：派单验收口径只看盘上两件（文件 ＞10 KB ＋ 本报告），autopublish 会改动共享 `manifest.json`／`index.html`，超出本单授权，故未执行；返回链因此未注入。
- 未生成缩略图（`gen_thumb.py`）：同上，属 autopublish 流程产物。

## 10. 未确认项

- 12 月会议投票表述两说并存：汇通网记「全票通过」，新华财经记「12 比 0」；会议日期一处写「12 月议息」、一处写「12 月 9 日」。确认方法：回查美联储会后声明。
- 道指、纳指 12-10 单日跌幅简报只给「均超 3%」，实际数值未给出；图表按下限 3% 绘制并在图注写明。
- 「费城半导体指数 · 12/11 单日涨幅」＝涨超 4%，无精确点位；简报未给该指数收盘点位，表格该行填「未给出」。
- 16 个基点的信贷利差：投资级口径的起止日、指数名称与利差定义（OAS 或国债利差）简报未给出。确认方法：回查腾讯新闻 12-12 原文。
- 判断层（失血顺序、机制解释）为本篇推断，非简报原文；页面结论区与页脚均已声明可被后续数据反驳。
