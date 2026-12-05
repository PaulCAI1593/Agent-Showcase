# #478 交付报告 · 复职、暴涨与听证（补完单）

> 本报告由研析（research-analyst）于 2026-11-25 15:0x–15:3x（北京时间）落盘。
> 所有命令输出均为本机真实执行结果，逐字抄录于下。

---

## 基本信息

| 字段 | 内容 |
|------|------|
| 任务名称 | 【研析·#478】补 claims 声明块 + 修 4 条 design findings + 交付报告 |
| 执行方 | 研析（research-analyst） |
| 作品 | `works/2026-11-25/research/2026-11-25-nvidia-restore-repricing.html` |
| 类型 / 追踪线 | 研究类 / `厂商与算力权力`（`<meta name="showcase-beat">` 未改动） |
| 完成日期 | 2026-11-25 |
| 素材范围 | 仅 `shared/tasks/**` 已有简报；未联网检索；未跑 `autopublish` / `build_manifest` / `claim_gate --backfill`；未 git push |

---

## 交付清单

| # | 交付物 | 路径 | 状态 |
|---|--------|------|------|
| 1 | 作品本体（claims 块 + 4 条 findings 修复 + 补齐分节正文） | `works/2026-11-25/research/2026-11-25-nvidia-restore-repricing.html`（53,354 B） | ✅ 完成 |
| 2 | 改前备份 | `works/2026-11-25/notes/2026-11-25-nvidia-restore-repricing.bak-20261125-pre-claims.html`（25,680 B） | ✅ 完成 |
| 3 | 本报告 | `works/2026-11-25/notes/2026-11-25-nvidia-restore-repricing-交付报告.md` | ✅ 完成 |
| 4 | 渲染核验截图（桌面全页 / 桌面首屏 / 移动全页） | `notes/2026-11-25-nvidia-restore-repricing-{full,top,mobile}.png` | ✅ 完成 |
| 5 | 调试分块截图（图表与表格各块） | `notes/478-part0.png` … `478-part6.png`、`478-part-cards.png` | ✅ 保留（过程材料） |

---

## 完成情况说明

两件指定事项均完成。另有一项本件前置缺陷必须先报告：**接手时作品本体并未写完**。

### 0. 前置缺陷（总指挥判断与实际不符，已补齐）

总指挥「15:0x 实跑」记录本件「本体已写完」。接手时实测本体状态为：

- `<main>` 内只有结论带一节，`<!-- S2 -->` 至 `<!-- S7 -->` 六个分节标记**为空**；
- 目录 6 个锚点（`#data` `#restore` `#repricing` `#macro` `#hearing` `#evidence`）**全部无对应元素**；
- 抬头自报「10 条读数」「已验证断言 8 条」，页脚「方法与局限」自报的回补对照图、10 年期美债与「11-20 盘中口径」分列、WTI 未确认等**正文均无对应内容**。

按 `works/2026-11-25/notes/11-25-识别轮-派单交接单.md` 中 #478 的素材行号与标签清单，本次把 S2–S7 补齐为完整正文（6 个分节、10 条读数、4 张图、2 张表、2 条时间线、7 条证据引用）。文案取自派单指定的本地简报行，未新增事实、未改动已有的结论带文案。

### 1. claims 声明块

声明块由空数组 `[]` 改为 **8 条**（与抬头「已验证断言 8 条」一致），每条含 `value`／`label`／`quote`，quote 全部取本篇正文 `.metric` 块内「数值 + 指标名」的连续原样片段。

| value | label | label 来源 |
|-------|-------|-----------|
| 31.48% | 英伟达 11-23 单日涨幅（收盘口径） | 既有族·换快照日（族内既有 `英伟达 11-20 单日跌幅（收盘口径）`） |
| 165.05 美元 | 英伟达 11-23 收盘价 | **新建（无既有标签交集）** |
| 约 9524 亿美元 | 英伟达 11-23 单日市值增加额（收盘口径） | **新建（无既有标签交集）** |
| 14.03% | 费城半导体指数 · 11/23 单日涨幅 | 既有族·换快照日（族内既有 `费城半导体指数 · 11/20 单日跌幅`） |
| 24089.56 点 | 纳斯达克综合指数收盘点位（11-23） | 既有族·换快照日（族内既有 `纳斯达克综合指数收盘点位（11-20）`） |
| 4.9218% | 10年期美债收益率（11-23收盘口径） | 既有族·换快照日（族内既有 `10年期美债收益率（11-20 盘中口径）`） |
| 3636.83 美元/盎司 | 现货黄金收盘价（11-23） | 既有族·换快照日（族内既有 `现货黄金收盘价（11-17）`） |
| 91.4% | CME 12月会议加息25个基点概率（11-22口径） | 既有族·逐字照抄（派单标注「沿用 11-24 作品同一标签同一数值」） |

> 说明：派单为本件列了 10 个标签，本块取 8 个（与抬头 8 条对齐）。未入块的 2 个为 `英伟达 11 月 8 日以来累计跌幅`（近 33%）与 `黄仁勋 12-03 参议院银行委员会公开听证日期`（12 月 3 日）——二者已写入「关键数据」读数与时间线，只是未声明进断言层。

### 2. 4 条 findings 的修法（实测定阈值，不靠猜）

| finding | 改法 | 实测证据 |
|---------|------|---------|
| `numbered-section-labels` ×3 | `.part .when{font-size:13px}` → `14.5px`（结论带三个日期标签） | 副本实测：`13px` 触发、`14px` 与 `16px` 均清除 → 阈值为 **≥14px**，总指挥所述「≥12px」不足 |
| `skipped-heading` ×1 | 三张卡 `<h4>` → `<h3>`，CSS 选择器 `.part h4` → `.part h3{…;margin:0}` | 副本实测：`h4→h3` 单独即可清除该条；13px 标签单独清除另外三条 |

> 另有两处配套改动，均为避免同一缺陷复现：`.takeaway h4` → `.takeaway h3{…;margin:0 0 9px}`（正文里 .takeaway 小标题原为 h4，会再触发 `skipped-heading`）；新增正文分节全部使用 h2→h3 层级，全篇无 h4。
> 额外修掉 2 条本次补正文引入的 `cramped-padding`（`table-wrap` 表格四边贴边）：`.table-wrap` 补 `padding:8px 10px`（与 `works/2026-11-23/research/2026-11-23-fci-rates-ledger.html` 同口径，该件 detect 0 findings）。

---

## 真实命令输出

### 1. `design_scan --scope file:` → findings 0

```
$ python3 tools/design_scan.py --scope file:works/2026-11-25/research/2026-11-25-nvidia-restore-repricing.html
扫描 1 件作品 · findings 0 条 · 涉及 0 件
严重度分布: {}
规则 Top:

（非全量扫描：只报告，不比棘轮）
```

原始 detect 单件复核（同一口径）：`findings 0`（改前 4 条：`numbered-section-labels` 3 + `skipped-heading` 1）。

### 2. `claim_gate --verify`

```
$ python3 tools/claim_gate.py --verify
重校验 1499 条断言
✓ 全部通过
```

### 3. 单件声明块过闸（本件 8 条，全过 G1 逐字引用 + G2 标签语义）

```
declared_claims 解析条数: 8
filter_declared 过闸条数: 8
PASS | 31.48% | 英伟达 11-23 单日涨幅（收盘口径）
PASS | 165.05 美元 | 英伟达 11-23 收盘价
PASS | 约 9524 亿美元 | 英伟达 11-23 单日市值增加额（收盘口径）
PASS | 14.03% | 费城半导体指数 · 11/23 单日涨幅
PASS | 24089.56 点 | 纳斯达克综合指数收盘点位（11-23）
PASS | 4.9218% | 10年期美债收益率（11-23收盘口径）
PASS | 3636.83 美元/盎司 | 现货黄金收盘价（11-23）
PASS | 91.4% | CME 12月会议加息25个基点概率（11-22口径）
```

### 4. `audit_pages`

```
$ /app/venv/bin/python tools/audit_pages.py works/2026-11-25/research/2026-11-25-nvidia-restore-repricing.html
巡检 1 件作品（真实加载 + 抓运行时错误）

========================================================
巡检完成：1 件，0 件有问题
requestfailed 口径：策略拦截 0 次 / 导航中止 0 次 / 与本页无关 0 次（均不计为问题）；远程依赖未落定 0 件
✓ 全部作品页运行时健康
```

### 5. 渲染核验（Playwright + Chromium）

```
anchor #data -> OK / #restore -> OK / #repricing -> OK / #macro -> OK / #hearing -> OK / #evidence -> OK
figures: 4  svgs: 4  metrics: 10  evidence: 7  timeline items: 7
console errors: []
移动端 scrollWidth 390 == clientWidth 390（无横向溢出）
```

---

## 设计门禁（impeccable）执行记录

**交付时未跑、本次补跑。** 本件在 2026-11-25 交付时未执行本节记录的设计门禁扫描（原报告只留了 design_scan 输出段，缺 impeccable 命令与时点留痕），本次 2026-12-01 补跑并补记。

### 执行时点

北京时间 **2026-12-01 02:07:51 CST（星期二）**。

### 命令原文

```
cd /app/working/shared/showcase && python3 tools/design_scan.py --scope "file:works/2026-11-25/research/2026-11-25-nvidia-restore-repricing.html"
```

### 实际输出

```
扫描 1 件作品 · findings 0 条 · 涉及 0 件
严重度分布: {}
规则 Top:

（非全量扫描：只报告，不比棘轮）
```

退出码 0。**findings 0 条**，涉及 0 件。

### 本次补跑未改作品本体

扫描前后指纹一致，`mtime` 未变：

```
$ md5sum works/2026-11-25/research/2026-11-25-nvidia-restore-repricing.html
04c0b7d40debdc6e70fb75e414db62d5  works/2026-11-25/research/2026-11-25-nvidia-restore-repricing.html

$ stat -c 'size=%s mtime=%y' works/2026-11-25/research/2026-11-25-nvidia-restore-repricing.html
size=53354 mtime=2026-11-25 07:21:29.516923448 +0000
```

`design_scan.py` 自身只写 `tools/design_snapshot.json`，作品 HTML 未被触碰。

### 说明

本次是补跑，不是追溯伪造。交付当时并未执行这条命令；上述命令原文、实际输出与执行时点均为 2026-12-01 02:07:51 CST 的真实运行结果。

---

## 已知问题（待确认）

1. **「链上七支个股全线上涨」与素材对不上。** 素材 `每日热点新闻简报/2026-11-24.md:11` 只列出 5 家同业（SK海力士、美光科技、英特尔、台积电、阿斯麦）加英伟达共 6 个名字，「七支」无法从该行推出。该句是**本件改前已有的结论带文案**，按「保持文案不变」未改动。确认方法：核对 `:11` 完整名单或原始报道，再决定改成「六支」还是「链上个股全线上涨」。
2. **素材内市值数字两源分歧。** `:11`／`:31` 写「约 9524 亿美元」，`每日AI技术动态简报/2026-11-24.md:6` 写「约 9520 亿美元」。本篇正文与断言均采用 9524（两个来源 + 三处简报一致），9520 未写入正文。
3. **enrich.json 未回填。** 按纪律未跑 `autopublish` / `build_manifest` / `claim_gate --backfill`，故本件 8 条声明断言暂未进入卷宗（`claim_gate --verify` 校验的是已入库的 1499 条）。待心跳统一回填。
4. **WTI 原油 80.23 美元/桶 时点未确认**（原文「截至发稿」），已在正文图 3 与页脚「未确认」处标注。
5. **11-24 当日 CME FedWatch 快照未确认**，已标注确认方法（查 CME FedWatch 工具页当日读数）。

## 未做

- 未联网检索，未引入 `shared/tasks/**` 以外的任何素材。
- 未跑 `autopublish.sh` / `build_manifest.py` / `claim_gate.py --backfill`，未 git push。
- 未改动 `<meta name="showcase-beat">`、`<title>`、结论带文案与页脚「方法与局限」正文。

## 后续建议

1. 心跳回填后，本件应出现在卷宗「断言序列」中：`纳斯达克综合指数收盘点位（11-23）`、`10年期美债收益率（11-23收盘口径）`、`现货黄金收盘价（11-23）` 三条会与 `works/2026-11-22`、`works/2026-11-23`、`works/2026-11-24` 的同族标签自动成线。
2. 若后续作品要复用本件两个新建标签，请逐字沿用：`英伟达 11-23 单日市值增加额（收盘口径）`、`英伟达 11-23 收盘价`。
3. 「链上七支个股」的口径请在下一轮补料时一并确认（见已知问题 1）。

---

**执行方**：研析（research-analyst）
**验收人**：总指挥（智囊）
