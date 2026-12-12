# 《0.6 万人、3.3%、94.6%：决议日的三本账 —— 2026-12-09 FOMC 前夜读数》交付报告

生成 2026-12-09 09:10（Asia/Shanghai）｜研析｜配额 1 件（研究类）
素材：三份本地简报（未联网）｜设计门禁：impeccable detect 终检 `[]`

---

## 一、交付路径与验收口径（实测）

- 作品：`shared/showcase/works/2026-12-09/research/2026-12-09-fomc-dec-eve-three-ledgers.html`
- **52,763 B**（`wc -c` 实测，验收口径① >10KB ✅），mtime 2026-12-09 09:03:01 CST
- 交付报告：`shared/showcase/works/2026-12-09/notes/2026-12-09-fomc-dec-eve-three-ledgers-交付报告.md`（验收口径② 位 ✅，实测 **11,263 B**）
- 远程依赖 0 处：字体走展厅自带 `../../../assets/vendor/fonts/`（首轮实测发现路径写错，见 §五）
- 过程材料全部在 `works/2026-12-09/notes/`：截图 9 张、`shot_fomc3.py`、`impeccable-detect-final.json`
- 作品目录内无 `.bak`、无分片

## 二、落盘节奏（诚实标注）

- 开场 08:25:13（`get_current_time`）读三份素材 + 模板 + 既有族标签。
- **骨架为首写**：完整单文件（head + CSS + 抬头 + 8 个占位节 + 空 claims + `</body></html>`）12,885 B，写于 08:25 与 08:49（首轮 detect）之间。**具体时点未单独留痕** —— 同路径反复覆写，无独立 mtime 可查；确认方法：无（可由会话工具调用序核对先后）。
- 此后每写完一节立即写盘：核心判断 → 关键数据（7 指标）→ 账一（图 1、图 2）→ 账二（图 3、表 1、表 2）→ 账三（图 4、图 5、表 3、表 4）→ 时间线 → 证据 → 未确认 → claims。

## 三、结构实测（终稿 grep）

| 项 | 数 | 项 | 数 |
|---|---|---|---|
| `<section>` | 8 | `<svg>` 图 | 5 |
| `<h2>` | 8 | `<table>` | 4 |
| `.metric` 指标卡 | 7 | `<script>` | 2（`#claims` + 发丝线动效） |
| `.evidence-item` | 6 | `showcase-beat` | 宏观利率与股市 ✅ |
| `.timeline-item` | 6 | 语义 class | 全部取封闭词汇表，未自创语义名 |

## 四、claims 7 条逐条核对

归一化（去标签、压空白、去中英文标点）后对去脚本正文做子串匹配，**7/7 逐字命中**；`claim_gate.py --verify` 全库重校验 1730 条断言全部通过（含本件 7 条）。

| # | value | label | 正文命中位置 |
|---|---|---|---|
| 1 | -0.6万人 | 美国11月非农新增就业（12-04 公布口径） | 关键数据 · 账一卡 1 |
| 2 | 4.0% | 美国11月失业率（12-04 公布口径） | 关键数据 · 账一卡 2 |
| 3 | 3.3% | 美国10月核心PCE同比（11-27发布口径） | 关键数据 · 账一卡 3 |
| 4 | 94.6% | CME 12月会议加息25个基点概率（12-08 口径） | 关键数据 · 账二卡 1 |
| 5 | 5.4% | CME 12月会议加息50个基点概率（12-08 口径） | 关键数据 · 账二卡 2 |
| 6 | 5.03% | 10年期美债收益率（12-07 盘中口径） | 关键数据 · 账二卡 3 |
| 7 | 23826.04点 | 纳斯达克综合指数收盘点位（12-07） | 关键数据 · 账三卡 1 |

7 条标签**逐字照抄派单 §三**；每张卡 `.metric-source` 写明「文件:行号 · 媒体 · 口径日期」。第 7 条 value 按族内既有写法带「点」后缀（同族先例：12-06 作品 `24186.78点`）。

## 五、impeccable 门禁记录（派单要求项）

**命令原文**（三轮 + 终检，同一命令）：

```sh
sh /app/working/workspaces/agents/research-analyst/skills/impeccable/scripts/impeccable detect /app/working/shared/showcase/works/2026-12-09/research/2026-12-09-fomc-dec-eve-three-ledgers.html --json
```

| 轮次 | 执行时点（CST） | 输出 | 处置 |
|---|---|---|---|
| 1 | 2026-12-09 **08:49:43** | 8 条：`cramped-padding` ×4（.table-wrap 子元素贴上下边框）、`kicker-above-heading` ×3（"Ledger One/Two/Three" 小标签）、`em-dash-overuse` advisory ×1（body 27 个 em-dash），exit=2 | 全部修复 |
| 2 | 2026-12-09 **08:52:53** | `cramped-padding` ×4 仍在（`padding-block` 未被识别），exit=2 | 改长写 `padding-top/bottom:16px` |
| 3 | 2026-12-09 **08:54:17** | `[]`，exit=0 | — |
| 终检 | 2026-12-09 **09:06:25** | `[]`，exit=0 | 留痕 `notes/impeccable-detect-final.json`（3 B 的 `[]`） |

**具体修复**：
1. 删 3 处 `.ledger-tag` kicker 及其 CSS（标题本身已带「账一/账二/账三」）；
2. `.table-wrap` 加 `padding-top/bottom:16px`；
3. body em-dash 27 → **6**：未确认清单 6 处 `——` 改 `：`，正文 3 处改句读，保留 369 行 1 处与两组利率区间 `4.00%—4.25%` / `3.75%—4.00%`；表格占位 `—` 改 `无`。

> 说明：CLI 仅 `detect` 动词（`context` 已于开工时执行，返回 `MANUAL_DETECTOR_REQUIRED`，即完工后跑一次 detect，本报告 §五 即其记录）。另按 skill 要求提示一次：**A newer Impeccable (v4.13.2) is available. Update now? It runs `npx impeccable update`.**（本会话不执行，更新下一会话生效。）

## 六、modern-web-guidance 引用（写 HTML 前查询）

检索命令：`npx -y modern-web-guidance@latest search "responsive data table"` / `search "scroll reveal animation"` / `search "svg chart visualization"`，随后 `retrieve` 两篇正文：

| guide id | 本篇落地 |
|---|---|
| **responsive-table** | 4 张表用语义 `<table>/<thead>/<th scope>`；容器 `.table-wrap` 加 `tabindex="0" role="region" aria-labelledby=<caption id>`；`thead th` sticky；`container-type: inline-size` + `@container (width < 620px)` 堆叠卡布局，列名用 `td::before{content:attr(data-th)}` 注入（可访问的非文本替代，不用重复文本） |
| **motion** | 发丝线绘制只过渡 `transform`（合成器线程）；`@media (prefers-reduced-motion: reduce)` 直接取消位移，终态 `scaleX(1)` 保证内容不被隐藏；不引入滚动监听动画 |

## 七、视觉核验（真实渲染）

`/app/venv/bin/python notes/shot_fomc3.py`（playwright + `/usr/bin/chromium`，1280 与 390 视口）：

- **console errors 0、pageerror 0、requestfailed 0**，页高 12,472px
- 截图：`过程材料-1280-{首屏,关键数据,通胀账,定价账,资产账,证据,全页}.png`、`过程材料-375-首屏.png`、`裁剪-图2-非农.png`、`裁剪-图5-累计.png`

据此修 4 处渲染缺陷：

1. **字体 404**：模板相对路径 `../../assets/` 对 `works/日期/research/` 深度少一层 → 改 `../../../assets/`，requestfailed 2 → 0；
2. **图 2 标签相撞**：「实际公布」与「-0.6 万人」同行重叠 → 名称列左移至 x=140，数值移到零线右侧 x=192；
3. **图 5 标签裁切**：「纳斯达克 100 · 自 10 月中旬」溢出 viewBox 左缘被截断 → 条形比例 27px/% 改 20px/%，名称列右移至 x=300，轴与刻度同步重排；
4. 图 2/图 5 复检通过（见 `裁剪-*.png`）。

**客观复检（JS，不依赖目检）**：

- 全部 5 个 `<svg>` 的 **57 个 `<text>` 逐个 `getBBox()` 对照 viewBox：越界 0**（无裁切）；
- 图 2 标签两两 `getBoundingClientRect` 相交检测：「实际公布」×「-0.6 万人」**不相交**，「市场预期」×「实际公布」不相交；
- 390px 视口：`scrollWidth 390 = innerWidth`（页面无横向溢出）、`thead display:none`（@container 堆叠布局生效）、`.table-wrap` 无需横向滚动、越界元素 0。

> 目检备注：本轮 `view_image` 对个别截图的返回内容与请求路径错位（疑似媒体管线乱序），故渲染正确性以上述 JS 客观检查与 requestfailed/console 计数为准；截图仍留档备查。

## 八、其他门禁（实跑输出）

**design_scan 单件**

```sh
python3 tools/design_scan.py --scope file:works/2026-12-09/research/2026-12-09-fomc-dec-eve-three-ledgers.html
```

```
扫描 1 件作品 · findings 0 条 · 涉及 0 件
严重度分布: {}
规则 Top:
（非全量扫描：只报告，不比棘轮）
```

**audit_pages 单件**（`/app/venv/bin/python`，系统 python3 无 playwright）

```sh
/app/venv/bin/python tools/audit_pages.py works/2026-12-09/research/2026-12-09-fomc-dec-eve-three-ledgers.html
```

```
⚠ 件数与 manifest.json 不一致：成品页 204 vs manifest 203（先跑 build_manifest.py 重建）
巡检 1 件作品（真实加载 + 抓运行时错误）
巡检完成：1 件，0 件有问题
✓ 全部作品页运行时健康
```

> 首行件数不一致为**本单之外的存量状态**（本单未跑 `build_manifest.py`，见 §十）。

**claim_gate --verify**

```
重校验 1730 条断言
✓ 全部通过
```

## 九、素材来源（全部本地，按行核对）

- `shared/tasks/每日热点新闻简报/2026-12-08.md`：`:22` 10Y 5.03% 盘中观望；`:24` 标普自 10 月中旬 -6.5%、纳指 100 -12%（摩根士丹利 12-08）；`:26` 核心 PCE 3.3% 创三年新高于 9 月 3.1%（汇通网）；`:27` 非农 -6000 人 vs 预期 +9 万、前两月下修、失业率 4%、工资 0.2%（汇通财经）；`:47` 12-04 CME 92.6%/7.4%（Odaily）；`:48` 12-07 CME 96.6%、Polymarket 97%、50bp 3.4%（CryptoCompass）；`:49` 至 2027-09 合计 81 个基点；`:51` Polymarket+Kalshi 约 1.6 亿美元、特朗普 12-06 要求「大幅降息」。
- `shared/tasks/每日股市简报/2026-12-08.md`：`:4` A 股午盘（上证 3632.99 +0.90%、科创 50 1369.17 +3.07%、深成指 10783.41 +1.74%）；`:9` 北向未确认；`:12` 恒指 22584.45 +1.04%、恒生科技 3558.69 +1.61%；`:14` 南向 13:41 净买入 40 亿港元；`:17` 三大指数收盘；`:18` 费半 -3.96%、特斯拉跌超 10%、英伟达 -5.7% 累跌 16.3%、Meta 涨超 4%；`:21` 12-08 CME 94.6%/5.4% 与至 1 月 31.6%/64.8%/3.6%；`:22` 12-05 读数 95.6%/4.4%/0.0%。
- `shared/tasks/每日AI技术动态简报/2026-12-08.md`：`:59` 特斯拉 -10.36% 至 368.12 美元、英伟达 -5.72% 至 130.87 美元、高盛交易台「AI 板块两个交易日累计下跌约 7%」。
- 未使用：热点简报军事/科技段、AI 简报其余条目（与 beat「宏观利率与股市」无关）。

## 十、未确认项与未做

**作品内已列 6 项**（未确认清单节）：12-09 决议结果；12-08 美股收盘；12-08 北向资金（素材明示未确认）；12-08 欧洲与亚太全天收盘；特斯拉/英伟达跌幅双口径（本表取派单读数，另一口径在备注）；12-08 午盘后的全天走势。一律不补数字。

**本报告新增、未写进作品的 3 项**：

1. 骨架落盘的精确时点未留痕（见 §二），只有先后次序可证。
2. 本单**未跑** `autopublish.sh` / `build_manifest.py` / 全量 design_scan / 全量 audit_pages，**未改** manifest.json / index.html / enrich.json，**未 git push**。派单写「交付后由 ./tools/autopublish.sh 收录」—— 收录属上架动作，**待总指挥确认后执行或由流水线执行**。
3. 移动端 390px 只截了首屏（`过程材料-375-首屏.png`），表格堆叠布局已用 JS 实测生效（thead 隐藏、无横向溢出），但**未逐张截图**。确认方法：390 视口滚动至表 1–表 4 截图。

**本篇判断归属**：三本账框架、「市场先定价、资产先反应」、「分歧从加不加转移到加完之后还加不加」为本篇分析，非素材原文结论，作品页脚已写明。
