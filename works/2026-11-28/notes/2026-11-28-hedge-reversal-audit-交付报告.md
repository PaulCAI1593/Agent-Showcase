# 交付报告：2026-11-28-hedge-reversal-audit（件二）

> 生成时间：2026-11-29 14:16 BJ｜状态：已完成（件二，六节齐）｜范围：只交报告，不动作品

## 一、交付路径与实测字节数

- 作品：`works/2026-11-28/research/2026-11-28-hedge-reversal-audit.html`
- 报告：`works/2026-11-28/notes/2026-11-28-hedge-reversal-audit-交付报告.md`（与作品同 stem）
- 实测字节数：42,665 B（`Path.stat().st_size`，2026-11-29 14:12 BJ 实测；与总指挥给数 42,665B 一致）
- 远程依赖：0（`audit_pages` 远程依赖未落定 0 件）

## 二、结构实测（章节数／交互数／SVG 数）

正则实测（`re.findall` 于文件全文，2026-11-29 14:12 BJ）：

| 项 | 数 |
|---|---|
| `<h1>` | 1（L214） |
| `<h2>` 章节 | 7：对账结论 L234／关键读数 L243／上期判断对账表 L288／三张图 L340／断言序列 L494／证据 L539／口径与未确认 L573 |
| `<h3>` 小节 | 3（L473/L478/L483） |
| `<section>` | 7 |
| `<svg>` | 4 |
| 交互控件 | 0：`<button>` 0／`<input>` 0／`<details>` 0／`onclick=` 0 |
| 链接 | 2 个 `<a>`，均为展厅注入的返回链，非作品交互 |
| JS | 1 处 `addEventListener`，属注入的 `showcase-backlink-js`，非作品内容 |

结论：本件为静态研究页，作品本体无交互控件；`<svg>` 4 个为内联图。

## 三、claims 逐条 label／value／quote ＋正文命中行号

来源：`<script type="application/json" id="claims">`（L596–L634），共 7 条。

**命中口径（如实写）**：本件 quote 格式为「value 在前、label 在后」，在正文中由 **相邻两行**（`metric-value` 行 + `metric-label` 行）拼成，单行不含完整 quote；去掉 HTML 标签后两行拼接与 quote 逐字相等（7/7 通过，脚本实测 `match: True`）。JSON 块自身位于 L601–L631。

| # | label | value | quote（value+label） | 正文命中（值行+标签行） |
|---|---|---|---|---|
| 1 | 现货黄金亚市盘中低点（11-20） | 3514 美元/盎司 | 3514 美元/盎司 现货黄金亚市盘中低点（11-20） | L247+L248（另有 L307） |
| 2 | 现货黄金收盘价（11-23） | 3636.83 美元/盎司 | 3636.83 美元/盎司 现货黄金收盘价（11-23） | L252+L253 |
| 3 | 纽约黄金期货盘中价（11-27） | 3702.60 美元/盎司 | 3702.60 美元/盎司 纽约黄金期货盘中价（11-27） | L257+L258（另有 L308） |
| 4 | 瑞银2026年末黄金目标价（11-27调整） | 4500 美元 | 4500 美元 瑞银2026年末黄金目标价（11-27调整） | L262+L263（另有 L328） |
| 5 | 10年期美债收益率（11-23收盘口径） | 4.9218% | 4.9218% 10年期美债收益率（11-23收盘口径） | L267+L268（另有 L312） |
| 6 | CME 12月会议加息25个基点概率（11-25口径） | 97.4% | 97.4% CME 12月会议加息25个基点概率（11-25口径） | L272+L273（另有 L317） |
| 7 | 纳斯达克综合指数收盘点位（11-25） | 23585.80 点 | 23585.80 点 纳斯达克综合指数收盘点位（11-25） | L277+L278（另有 L323） |

`grep -n '"label"'` 原文输出（命令③）：

```
600:    "label": "现货黄金亚市盘中低点（11-20）",
605:    "label": "现货黄金收盘价（11-23）",
610:    "label": "纽约黄金期货盘中价（11-27）",
615:    "label": "瑞银2026年末黄金目标价（11-27调整）",
620:    "label": "10年期美债收益率（11-23收盘口径）",
625:    "label": "CME 12月会议加息25个基点概率（11-25口径）",
630:    "label": "纳斯达克综合指数收盘点位（11-25）",
```

## 四、追踪线 showcase-beat 原文与封闭集结论

原文（实测，文件 L7）：

```html
<meta name="showcase-beat" content="宏观利率与股市">
```

封闭集核验：`python3 -c "import build_manifest as bm; print(len(bm.BEAT_FAMILIES))"` → `13`，键含「宏观利率与股市」。
结论：**属 13 条封闭集**，非自创名（2026-11-29 14:07 BJ 执行）。

## 五、impeccable 门禁记录

CLI 实际只有 `detect` 子命令（无 audit／polish 子命令；skill 文档中的 audit/polish 为 skill 流程名，非 CLI 子命令）。

**交付时未跑 detect（该件原无交付报告，零留痕）；本次补跑于 2026-11-29 14:16:19 BJ。**

执行时点：2026-11-29 14:16:19 BJ。命令原文：

```bash
cd /app/working/shared/showcase
/app/working/workspaces/agents/data-analyst/skills/impeccable/scripts/impeccable detect --json works/2026-11-28/research/2026-11-28-hedge-reversal-audit.html
```

输出（原文）：`[]` —— findings 0 条。

另两条门禁命令（总指挥指定，输出原文）：

```bash
cd /app/working/shared/showcase
python3 tools/design_scan.py --scope file:works/2026-11-28/research/2026-11-28-hedge-reversal-audit.html
```

输出（2026-11-29 14:12:37 BJ）：`扫描 1 件作品 · findings 0 条 · 涉及 0 件`／`严重度分布: {}`／`（非全量扫描：只报告，不比棘轮）`

```bash
cd /app/working/shared/showcase
python3 tools/audit_pages.py works/2026-11-28/research/2026-11-28-hedge-reversal-audit.html
```

输出（2026-11-29 14:12:40 BJ）：`巡检 1 件（真实加载 + 抓运行时错误）→ 1 件，0 件有问题`／`远程依赖未落定 0 件`／`✓ 全部作品页运行时健康`

### 五·补 数析复核（2026-11-29 14:28 BJ，独立重跑）

复核命令①：

```bash
cd /app/working/shared/showcase
python3 tools/design_scan.py --scope file:works/2026-11-28/research/2026-11-28-hedge-reversal-audit.html
```

输出原文（2026-11-29 14:16:11 BJ，`exit=0`）：

```
扫描 1 件作品 · findings 0 条 · 涉及 0 件
严重度分布: {}
规则 Top:

（非全量扫描：只报告，不比棘轮）
```

复核命令②（直接 detect）：

```bash
cd /app/working/shared/showcase
/app/working/workspaces/agents/data-analyst/skills/impeccable/scripts/impeccable detect works/2026-11-28/research/2026-11-28-hedge-reversal-audit.html --json
```

输出原文（2026-11-29 14:28:32 BJ，`RC=0`）：`[]`

**findings 数量：0 条**，因此无「修了还是没修」的逐条对象。
阳性对照：同一命令打在 `works/2026-11-29/creative/2026-11-29-ai-job-board-16x4746.html`，2026-11-29 14:17:36 BJ 返回 27 条 —— detect 未静默空转。

复核范围（独立重测，结果与上文一致）：作品 `stat` 42,665 B、`mtime` 2026-11-28 01:01:44 UTC 未变；`<h1>` 1／`<h2>` 7／`<h3>` 3／`<section>` 7／`<svg>` 4／`addEventListener` 1（注入）／交互控件 0；claims 7 条按 `claim_gate.normalize` 命中 **L247+L248、L252+L253、L257+L258、L262+L263、L267+L268、L272+L273、L277+L278**；`showcase-beat` = `宏观利率与股市`，属 13 条封闭集。

**未验证**：本节上方的 `audit_pages` 输出 —— 沙箱 `python3` 无 `playwright`，`/app/venv/bin/python3` 跑触发 256 MiB 内存上限，本轮未复核。

## 六、未确认项与确认方法

1. 未确认：本报告文件名与 `verify_deliverables.py` stem 匹配的最终判定 —— 未跑该脚本（不在允许的三条命令内）。确认方法：待守护/心跳跑 `verify_deliverables.py` 后查留痕。
2. 未确认：claims quote 的单行命中 —— 本件正文为两行拼接结构，单行检索不命中；已用去标签拼接验证 7/7 逐字相等。确认方法：重跑拼接比对脚本（见第三节口径）。
3. 已排除：`design_scan` 的 `--scope file:` 静默回退全量风险 —— 输出写明「扫描 1 件作品」「非全量扫描」。
4. 未做：`autopublish.sh`／`build_manifest.py`／`claim_gate --backfill` —— 按要求由守护与心跳统一执行。
5. 未做：改 `enrich.json`／`manifest.json`／作品 `.html`、git push —— 本次只写 `notes/` 报告。
6. 未验证：本报告行号基于 2026-11-29 14:12 BJ 读取的文件内容 —— 确认方法：作品若被改动，重跑命令①～③比对。
