# 《91.9% 的十二月 —— 非农前夜的最后定价与 12-04 早盘读数》交付报告（#508）

生成 2026-12-05 16:12（Asia/Shanghai）｜量研（换手重派）。原单 `task-35ce8e330459` 因模型流超时零产出，本单从零开写，素材已在盘，未重写他人研究。

## 一、交付路径与实测字节数

- 作品：`shared/showcase/works/2026-12-05/research/2026-12-05-fomc-december-pricing-pre-nonfarm.html`
- 字节数 **54,340**（`stat -c%s`）；行数 979；远程依赖 0 处（字体走展厅自带 `assets/vendor/fonts/`）
<!-- bytes-backfilled: 2026-12-07T18:30:21.424867+00:00 2026-12-05-fomc-december-pricing-pre-nonfarm L8 原声明 49445 实测 54340 -->
- 交付报告：`shared/showcase/works/2026-12-05/notes/2026-12-05-fomc-december-pricing-pre-nonfarm-交付报告.md`
- 报告字节数 **13,175**（`stat -c%s`，本报告自身）
- 作品目录内 **无 `.bak`**；分片与备份全部留在 `works/2026-12-05/notes/`（`parts/`、`build-fomc-december-pricing.py`、detect 留痕 JSON、audit 输出、标签一致性报告）

## 二、落盘节奏（实测 mtime）

- `notes/parts/p1-head.html` 骨架：**16:03**（开场后约 1.5 分钟），14,287B，含完整 head/CSS 与抬头
- `notes/parts/p2-body.html`：**16:06**，14,799B（核心判断＋12 指标＋图 1＋表 1）
- `notes/parts/p3-body.html`：**16:08**，20,149B（非农落地＋图 2＋表 2＋跨市场对照＋证据 8 条＋未确认清单＋footer＋claims）
- 交付路径上的 **>10KB 完整单文件**：**16:08**（开场后约 6 分钟），非分片

## 三、结构实测（本轮对终稿 grep）

- `<section>` 7、`<h2>` 7、`<h3>` 8、`<h1>` 1（行 285）
- 指标块 `.metric` **12**；证据条 `.evidence-item` **8**；表格 2（`<table>` 2 / `.table-wrap` 2）；SVG 图 2（行 426 起）
- 脚本 2 个：`#claims`（application/json，行 908）与 1 段自写滚动渐显 JS
- 自写 JS 的动效 1 组：`.reveal` / `.is-in`，`prefers-reduced-motion: reduce` 下全部关闭；并带 1.5 秒兜底强制显形

## 四、claims 8 条逐条核对

声明块 909–951（`<script id="claims">` 起，`</script>` 收）。`quote`＝value＋空格＋label。用 `claim_gate.py` 的同一套归一化（去标签、压空白、去中英文标点）对去脚本的正文做子串匹配，**8 条全部逐字命中**。

| # | label | value | 正文值行／标签行 | quote 命中 |
|---|---|---|---|---|
| 1 | CME 12月会议加息25个基点概率（12-04 盘前口径） | 91.9% | 340／341 | ✓ |
| 2 | CME 12月会议加息50个基点概率（12-04 盘前口径） | 8.1% | 345／346 | ✓ |
| 3 | CME 12月会议加息25个基点概率（12-04 非农后口径） | 94.9% | 350／351 | ✓ |
| 4 | 美国11月非农新增就业（12-04 公布口径） | -0.6万人 | 360／361 | ✓ |
| 5 | 隔夜指数掉期隐含累计加息幅度（至 2027 年 7 月，非农后口径） | 80个基点 | 373／374 | ✓ |
| 6 | 10年期美债收益率（12-04 盘中口径） | 5.042% | 378／379 | ✓ |
| 7 | 纳斯达克综合指数收盘点位（12-04） | 24186.78点 | 393／394 | ✓ |
| 8 | 美元指数盘中点位（12-04 21:30 口径） | 104.822 | 388／389 | ✓ |

## 四之二、视觉核验（真实渲染截图）

用 playwright 驱动 `/usr/bin/chromium` 真实加载交付路径并截图复核，留痕 `works/2026-12-05/notes/shot-fomc-{top,mid,low,f1,f2,ev}.png`（脚本 `notes/shot_fomc.py`）。控制台错误 **0**，`pageerror` **0**，页面高 10,676px。

据此修了三处渲染缺陷：

1. 图 1 的折线被 `.g-grid` 类的 CSS `stroke` 覆盖成浅灰（CSS 规则压过 SVG 表现属性）—— 去掉该 class，改用表现属性后恢复冷绿。
2. 图 2 的两个数值标签错位（25 个基点行挂了「−7.4」，50 个基点行挂了「87.5% → 94.9%」）—— 重排标签与条形的对应关系。
3. 图 1 图例仍列着「加息 50 个基点概率」这条已不绘制的线 —— 改为「标注在读数下方」，并把读数下方的 50 个基点数改用琥珀色（与语义账一致）。

## 五、标签 12 条＝既有族 9 条 ＋ 本期新建 3 条

动手前先跑：`cd /app/working/shared/showcase && python3 tools/claim_label_consistency.py --list-labels > /tmp/lbl.txt`（exit=0，1584 行基线）。

**既有族复用 9 条**（沿用既有标签原文的主干与限定语形式，只换快照日期）：

1. `CME 12月会议加息25个基点概率（12-04 盘前口径）` ← 既有 `…（11-11盘前口径）`／`…（12-02口径）`
2. `CME 12月会议加息50个基点概率（12-04 盘前口径）` ← 既有 `…（12-02口径）`
3. `CME 12月会议加息25个基点概率（12-04 非农后口径）` ← 既有 `…（决议后口径）`／`LSEG 12月会议加息25个基点概率（非农后口径）`
4. `CME 12月会议加息50个基点概率（12-04 非农后口径）` ← 既有 `…（12-02口径）`
5. `美国11月非农新增就业（12-04 公布口径）` ← 既有 `美国10月非农新增就业`，只换月份与发布时点
6. `10年期美债收益率（12-04 盘中口径）` ← 既有 `…（11-20 盘中口径）`
7. `2年期美债收益率（12-04 盘中口径）` ← 既有 `2年期美债收益率（11-10收盘口径）` 系
8. `纳斯达克综合指数收盘点位（12-04）` ← 既有 `…（12-02）`
9. `上证指数午盘点位（12-04）` ← 既有 `…（12-03）`

**本期新建 3 条**（grep `/tmp/lbl.txt` 与全库 works 目录均零命中，标签自带解释）：

10. `美国11月失业率（12-04 公布口径）` — 理由：`/tmp/lbl.txt` 全文零命中「失业率」，既有族只到就业人数
11. `美元指数盘中点位（12-04 21:30 口径）` — 理由：既有族只有 `美元指数`／`美元指数收盘点位（11-11）`／`（11-13）`，缺「非农公布后盘中」口径
12. `隔夜指数掉期隐含累计加息幅度（至 2027 年 7 月，非农后口径）` — 理由：`/tmp/lbl.txt` 零命中「掉期」「OIS」「隐含累计加息」，全库无同类标签

**校验器实测**：跑 `python3 tools/claim_label_consistency.py --format md --out-dir works/2026-12-05/notes --suffix fomc-2026-12-05 --stamp 2026-12-05`（200 件作品／682 条标签-值）。第 1—4、6—9 条被归入**档③ 合法差异·序列形态**（与既有同主干标签同组，无分叉、无别名）；第 5 条因月份不参与日期剥离，未并入同一组，但主干 `美国非农新增就业` 既有；第 10—12 条为单次出现的新标签，校验器不报冲突。报告留痕：`works/2026-12-05/notes/label-consistency-双向扩展报告-fomc-2026-12-05.md`。

## 六、impeccable 门禁记录

- **CLI 只有 detect**：`--help` 列出 detect／ignores／help／install／link／update／check／telemetry，**无 audit、无 polish**。派单给的 `python3 …/impeccable detect` 会失败（脚本首行是 `#!/bin/sh`），本轮改用 shell 解释器执行同一条命令。
- **命令原文**（16:07 一次、16:08:56 一次）：

```sh
sh /app/working/workspaces/default/skills/impeccable/scripts/impeccable detect /app/working/shared/showcase/works/2026-12-05/research/2026-12-05-fomc-december-pricing-pre-nonfarm.html --json
```

- **执行时点**：2026-12-05 **16:07**（首轮）、**16:08:56**（改稿后复跑）、**16:15**（终检），均为 Asia/Shanghai。
- **输出**：首轮 2 条 `warning` —— `hero-eyebrow-chip`（抬头 eyebrow 小标签）与 `cramped-padding`（表格容器子元素贴边）；已改（删 eyebrow、表格容器改为上下发丝线、来源注移出容器），16:08:56 复跑输出 `[]`（exit=0，3B）；16:15 终检仍输出 `[]`。
- **留痕**：`works/2026-12-05/notes/impeccable-detect-report-20261205-1606.json` 与 `…-1618.json`，均为 3B 的 `[]`。
- **未跑** audit、polish：CLI 无此二动词。

## 七、三条验收命令原文输出

**（1）design_scan 单件**

```sh
cd /app/working/shared/showcase
python3 tools/design_scan.py --scope file:works/2026-12-05/research/2026-12-05-fomc-december-pricing-pre-nonfarm.html
```

```
扫描 1 件作品 · findings 0 条 · 涉及 0 件
严重度分布: {}
规则 Top:

（非全量扫描：只报告，不比棘轮）
```

**（2）claim_gate --verify**

```sh
cd /app/working/shared/showcase
python3 tools/claim_gate.py --verify
```

```
重校验 1698 条断言
✓ 全部通过
```

**（3）audit_pages 单件**

```sh
cd /app/working/shared/showcase
/app/venv/bin/python tools/audit_pages.py works/2026-12-05/research/2026-12-05-fomc-december-pricing-pre-nonfarm.html
```

```
  ⚠ 件数与 manifest.json 不一致：成品页 200 vs manifest 199（先跑 build_manifest.py 重建）
巡检 1 件作品（真实加载 + 抓运行时错误）
跳过在途件 0 件（体量 < 10240 B，在途骨架不计入巡检）

========================================================
巡检完成：1 件，0 件有问题
requestfailed 口径：策略拦截 0 次 / 导航中止 0 次 / 与本页无关 0 次（均不计为问题）；远程依赖未落定 0 件
✓ 全部作品页运行时健康
```

> 口径说明：系统 `python3` 无 playwright 模块（`ModuleNotFoundError: No module named 'playwright'`），本件用 `/app/venv/bin/python` 执行同一条命令。首行的 manifest 件数不一致是**本单之外的存量状态**（本次未跑 build_manifest，按派单禁止项）。
> 输出留痕：`works/2026-12-05/notes/audit_pages_fomc_output.txt`。

**（4）ls -l**

```sh
cd /app/working/shared/showcase
ls -l works/2026-12-05/research/2026-12-05-fomc-december-pricing-pre-nonfarm.html \
      works/2026-12-05/notes/2026-12-05-fomc-december-pricing-pre-nonfarm-交付报告.md
```

```
-rwx------+ 1 root root 13175 Dec  5 08:16 /app/working/shared/showcase/works/2026-12-05/notes/2026-12-05-fomc-december-pricing-pre-nonfarm-交付报告.md
-rwx------+ 1 root root 49445 Dec  5 08:14 /app/working/shared/showcase/works/2026-12-05/research/2026-12-05-fomc-december-pricing-pre-nonfarm.html
```

## 八、素材来源（本地，未联网）

- `shared/tasks/每日热点新闻简报/2026-12-04.md`：`:5` 费半 +3.90%；`:21` A 股 12-03；`:25` 美股 12-03；`:27` 10Y 5.095%／2Y 4.879%／美元指数 105.04；`:29` 黄金 3733.35；`:57` 联邦基金利率区间与 FOMC 日程；`:59` CME 12-04 06:03 读数 91.9%／8.1%；`:61` 12-03 15:00 读数 96.1%／3.9%；`:63` Polymarket 12-02 95%；`:65` 路透社民调 93 位与 52 位。
- `shared/tasks/每日热点新闻简报/2026-12-05.md`：`:5` 英伟达推迟 10-Q 与内控缺陷、收跌 7.81%；`:7` 费半 -6.4%；`:21` 美股 12-04 收盘；`:23` A 股 12-04 收盘；`:25` 港股 12-04 收盘；`:27` 11 月非农 -0.6 万人、失业率 4.0%、时薪；`:29` 10Y 5.042%／2Y 4.819%／美元 104.822／黄金；`:55` 非农前后 94.9%／5.1% 与 87.5%／12.5%；`:57` 12-04 23:00 读数 94.6%／5.4%；`:59` Polymarket 12-04 14:18 报价 94 美分；`:63` OIS 88→80 个基点。
- `shared/tasks/每日股市简报/2026-12-04.md`：`:5` A 股 12-04 午盘（上证 3641.17）；`:23` 美股 12-03 收盘；`:26` 黄金 3733.6（与热点简报 3733.35 有差异，已在作品第四节列为口径分歧）；`:30` CME 12-04 06:00 读数；`:31` 12-01 读数 94.1%／5.9%。
- `shared/tasks/每日AI技术动态简报/2026-12-04.md`：已读全文（阿里 Qwen4-35B-A3B、MiniMax M4 等 8 条），**与本篇 beat（宏观利率与股市）无关，未进正文**。

## 九、未确认项

作品第六节列了 9 项（12-04 收盘债汇读数、12-04 黄金收盘价、87.5% 读数的钟点、非农前值是否已修正、失业率前值、12-04 北向资金、11 月时薪前值、12-10 通胀读数、欧洲与亚太收盘），一律不补数字。

本轮新增、写入本报告但未写进作品的 4 项：

10. 作品的三个分析判断（「91.9% 是快照」「剪掉的是 50bp 尾巴与 2027 路径」「12-04 股市不在交易非农」）是本篇分析，不是素材原文结论，已在作品页脚写明归属。
11. 作品自述「资产反应 8 项、断言 8 条、指标 12 条」的口径，与校验器实际统计（682 条标签-值、档③ 29 组）不是同一口径，不冲突。
12. `notes/parts/` 下的三片分片不是作品页，audit_pages 按口径不扫（作品登记侧同样只认 `works/<日期>/{research,creative}/*.html`）。
13. 本单**未联网**、**未跑** autopublish.sh／build_manifest.py／全量 design_scan／全量 audit_pages，**未改** enrich.json／manifest.json／index.json，**未 git push**。
14. 图 1 纵轴只截取 80%—100% 区间，放大了读数之间的视觉距离；完整概率值与区间在图注和表 1 中给出。50 个基点概率与 25 个基点概率互补（图下标注），不存在独立的第二条线。
15. 移动端（390px 宽）版式未单独截图复核；CSS 已写窄屏断点，但**未实测**。确认方法：用 playwright 以 390×844 视口加载并截图。

## 十、字节数（`ls -l` 实测）

- 作品：`works/2026-12-05/research/2026-12-05-fomc-december-pricing-pre-nonfarm.html` — **54,340 B**
<!-- bytes-backfilled: 2026-12-07T18:30:21.424867+00:00 2026-12-05-fomc-december-pricing-pre-nonfarm L175 原声明 49445 实测 54340 -->
- 报告：`works/2026-12-05/notes/2026-12-05-fomc-december-pricing-pre-nonfarm-交付报告.md` — 见下方 ls 输出
