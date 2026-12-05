# 《八巨头集体换锁：后量子密码迁移从建议变成强制》交付报告（#505）

生成 2026-12-04 16:50（Asia/Shanghai）｜研析。骨架 16:19 落盘，本版为实测回填稿。只读作品本体，未改动任何字符；未跑 autopublish／build_manifest／全量 design_scan／全量 audit_pages；未改 enrich.json／manifest.json；未联网。

## 一、交付路径与实测字节数

- 路径 `shared/showcase/works/2026-12-04/research/2026-12-04-pqc-migration-eight-giants.html`（校验写法 `works/2026-12-04/research/2026-12-04-pqc-migration-eight-giants.html`）
- 字节数 **48,503**（`stat -c%s`），最后修改 `2026-12-04 00:54:04 +0000`；远程依赖 0 处

## 二、结构实测（本轮对终稿 grep）

- 章节 `<section>` 12、`<h2>` 12（section 385–736，h2 387–738）
- 表格 3（558/641/716）；带数值图表 1（`#chart-midday` 500，CSS 条形图 8 柱 506–541）
- 指标块 `.metric` 10（值行 433–487）；证据条 6（738 起）
- 交互 13 处（滚动绘出 8、链接 2＝357/360、键盘滚动区 3＝557/640/715）；自写 JS 0（唯一 `<script>` 是站点注入的 `#showcase-backlink-js` 361）
- 动效 1 组（`animation-timeline:view()` 314–325，`prefers-reduced-motion` 内 316）；另有图形块 4 类：`#flow` 397、`#timeline` 664、`#voices` 589、`#why-now` 619

## 三、claims 8 条逐条核对

声明块 788–831。`quote`＝value＋空格＋label；正文里 value 与 label 分处相邻两行，quote 在正文不连续出现，逐字连续命中只在声明块内。

| # | label | value | quote | 正文值／标签行 | 声明块行 |
|---|---|---|---|---|---|
| 1 | 参与后量子密码迁移联合声明科技企业数（12-03） | 8家 | `8 家 参与后量子密码迁移联合声明科技企业数（12-03）` | 433／434 | 793 |
| 2 | PQC迁移指引发布机构数（12-03） | 3家 | `3 家 PQC迁移指引发布机构数（12-03）` | 438／439 | 798 |
| 3 | Anthropic公开后量子密码相关论文篇数（11-30） | 4篇 | `4 篇 Anthropic公开后量子密码相关论文篇数（11-30）` | 443／444 | 803 |
| 4 | 上证指数午盘点位（12-03） | 3667.94 | `3667.94 点 上证指数午盘点位（12-03）` | 457／458 | 808 |
| 5 | 深证成指午盘涨跌幅（12-03） | +0.40% | `+0.40% 深证成指午盘涨跌幅（12-03）` | 462／463 | 813 |
| 6 | 科创50午盘涨跌幅（12-03） | -0.48% | `-0.48% 科创50午盘涨跌幅（12-03）` | 467／468 | 818 |
| 7 | 恒生指数午盘点位（12-03） | 22472.38 | `22472.38 点 恒生指数午盘点位（12-03）` | 472／473 | 823 |
| 8 | 10年期美债收益率（12-02收盘口径） | 5.075% | `5.075% 10年期美债收益率（12-02收盘口径）` | 487／488；另见表格 569、证据引文 758 | 828 |

## 四、追踪线属 13 条封闭集

- 作品声明 `<meta name="showcase-beat" content="安全与治理">`（行 7）。
- 权威集 `shared/showcase/tools/build_manifest.py:40-62` 的 `BEAT_FAMILIES` 共 13 条，`安全与治理` 在其中（行 53–54）。
- 结论：**`安全与治理` 属 13 条封闭集，作品未新建追踪线。** 派单一致：`shared/knowledge/memory/archive/选题库-2026-12-04.md:27`。

## 五、impeccable 门禁记录

- **CLI 只有 detect**：`--help` 列出 detect／ignores／help／install／link／update／check／telemetry，**无 `audit`、无 `polish`**。CLI 首行 `#!/bin/sh`，派单给的 `python3 .../impeccable detect <路径> --json` 会失败（`SyntaxError` on line 20），本轮改用 shell 解释器执行同一条命令。
- **命令原文**（16:12、16:18 各一次，结果一致）：

```sh
sh /app/working/workspaces/default/skills/impeccable/scripts/impeccable detect /app/working/shared/showcase/works/2026-12-04/research/2026-12-04-pqc-migration-eight-giants.html --json
```

- **输出** `[]`（3B，exit=0），**findings 0**，留痕 `notes/impeccable-detect-report-20261204-1612.json`。**执行时点** 2026-12-04 16:12 与 16:18（Asia/Shanghai）。
- **四次历史记录**：pass1（4,303B，mtime 00:15）＝**第 1 次 detect**，对象为 00:54 终稿之前的版本，输出 10 条 `tiny-text`／warning／snippet「11.5px body text」；pass2（00:15）、pass3（00:17）、pass4（00:24）各 3B＝第 2／3／4 次 detect，内容均为 `[]`；终稿重跑仍为 `[]`。**未跑** audit、polish，CLI 无此二动词。

## 六、未确认项与素材来源

**6.1 作品「未确认清单」（正文 713–735 共 8 项）**：①声明签署日 ②三方指引发布日与文号 ③4 篇论文标题与作者 ④12-03 概念涨停家数 ⑤12-03 北向资金盘中成交与净流入 ⑥12-02 日经225／韩国综指 ⑦费城半导体收盘点位 ⑧12-04 CME 加息概率读数。

**6.2 本轮实测新发现（未写入作品）**

9. 新建 3 条标签括号后缀与派单字面不同：派单 `（8家，12-03口径）`／`（4篇，11-30口径）`／`（白宫ONCD、NSA、CISA，3家，12-03口径）`，作品 `（12-03）`／`（11-30）`／`（12-03）`；作品内部统一为「日期后缀」式，与既有族 `上证指数午盘点位（12-03）` 一致。确认方法：跑 `claim_label_consistency.py` 与 `check_semantic_vocab.py`，或由总指挥裁定。
10. 语义词汇表本作品行记 `bytes=34238`，终稿 48,503B（扫描 00:14，终稿 00:54）。确认方法：对终稿重跑扫描。
11. 缺 audit／polish 记录，CLI 无此二动词。确认方法：码匠扩展 CLI 或改用其他门禁工具。
12. `notes/impeccable-detect-report-20261204-1630.json` 与同名 `.err` 是命名错的同内容副本，同为 `[]`。确认方法：确认后人工删除；本轮未删除（shell 删除被拦截）。

**6.3 素材来源（本地，未联网）**

- `shared/tasks/每日AI技术动态简报/2026-12-03.md:13-14` 八家联署、三方指引、4 篇格密码论文；同文件 `:39` Prince、`:45` Valsorda（原文注明「这是他的推断，不是 NSA 声明」）、`:48` Donenfeld、`:90` 迁移变强制与 A 股涨停、`:110` CISA 证实 ARTEX 等框架。
- `shared/tasks/每日股市简报/2026-12-03.md:5` A 股 12-03 午盘（全部指数值见第三节）；`:16` 港股 12-03 午盘；`:25` 美股 12-02 收盘；`:27` 12-02 利率与商品结算价。
- `shared/tasks/每日热点新闻简报/2026-12-03.md:31` 新华财经口径 10 年美债 5.068%（与股市简报双口径，作品取 5.075%）。
- `shared/knowledge/memory/archive/选题库-2026-12-04.md:24-40` #505 派单；`shared/showcase/tools/build_manifest.py:40-62` 13 条权威集。
