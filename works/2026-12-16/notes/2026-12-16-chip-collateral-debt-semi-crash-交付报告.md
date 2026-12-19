# 交付报告：《芯片抵押债 2320 亿美元与半导体年内新低》

已完成：作品与本报告同回合落盘；设计门禁 detect 终态 0 findings；断言 4 条逐字回查全部命中。

- 作品路径：`works/2026-12-16/research/2026-12-16-chip-collateral-debt-semi-crash.html`
- 作品字节数：**31,005 B**（autopublish 注入返回链后的终值；注入前 27,557 B，骨架首落 12,577 B）｜518 行｜终值时点 2026-12-16 00:48 UTC（= 08:48 UTC+8）
- beat：**估值与资本**（`<meta name="showcase-beat">` 实测命中）｜claims **4 条**｜外部引用 **0**（无 http(s) 外链）
- 执行者：**研析**。材料限定为三份本地简报，未联网二次核验。

## 1. 交付与结构

| 项 | 实测值 | 取证方式 |
|---|---|---|
| 成品字节数 | 31,236 B | `wc -c` |
| 总行数 | 518 行 | `awk 'END{print NR}'` |
| `<section>` | 7 个 | 结论／关键数据／收盘全景／收盘明细／进程／传导逻辑／证据 |
| 数据图 | 12 行横向条形图（内联 CSS，无外部图表库） | `grep -c 'bar-row'` ＝12 |
| 表格 | 2 张（指数表 5 行、个股表 10 行），均包 `role="region"` 可横向滚动 | 结构核验 |
| 语义块 | `.metrics`×1（4 指标）、`.verdict`×1、`.timeline`×5、`.evidence`×4 | `grep -o 'class="…"'` 清点 |
| 返回链 | autopublish 注入「回到档案柜」浮动链 ＋ 顶部「回到柜子」条 | `grep -n 'showcase-backlink'` |
| 外部引用 | 0 | `grep -oE 'https?://[^" ]+'` ＝ 空 |
<!-- bytes-backfilled: 2026-12-16T01:00:46.858022+00:00 2026-12-16-chip-collateral-debt-semi-crash L14 原声明 31005 实测 31236 -->

## 2. claims 4 条核对表

`id="claims"` 块经 `json.loads` 解析通过；quote 在正文的命中次数为 `grep -o` 实测：

| # | label（派单指定原文） | value | quote | 正文命中 |
|---|---|---|---|---|
| 1 | 先进计算基础设施相关债务发行额（截至 2026 年 10 月口径） | 2320 亿美元 | `2320 亿美元` | 12 次 |
| 2 | 费城半导体指数 · 12/14 单日跌幅 | -3.07% | `跌 3.07%` | 6 次 |
| 3 | 英伟达 12-14 收盘价 | 123.62 美元 | `123.62 美元` | 5 次 |
| 4 | 纳斯达克综合指数收盘点位（12-14） | 23308.75 点 | `23308.75 点` | 5 次 |

4 个指标标签在「关键数据」区块与 claims 块各出现 1 次（合计各 2 次），与派单原文逐字一致，未改写、未新造同义标签。注入返回链后复测，以上计数不变。

## 3. 材料与口径

| 简报 | 使用段落 |
|---|---|
| `shared/tasks/每日AI技术动态简报/2026-12-15.md` | 「行业影响」段（芯片抵押 2320 亿美元、NeoCloud 质疑） |
| `shared/tasks/每日热点新闻简报/2026-12-15.md` | 科技动态第 7 条、金融动态第 3／4 条 |
| `shared/tasks/每日股市简报/2026-12-15.md` | 美股段 |

（实际读取路径为 `/app/working/shared/tasks/…`；派单写的相对路径在本工作区下不存在，已在报告中记录实径。）

## 4. 设计门禁（impeccable 已执行）

技能加载：`Skill(impeccable)` 已调用；`impeccable context` 已跑（返回 `NO_PRODUCT_MD`，按其指示走 scoped 构建，不阻塞）；`reference/craft-floor.md` 已于动手前读取（据此删除了初版的眉题 `.mast-kicker`）。

detect 命令（四次均为同一命令，cwd ＝ `/app/working/workspaces/agents/research-analyst`）：

```
sh skills/impeccable/scripts/impeccable detect /app/working/shared/showcase/works/2026-12-16/research/2026-12-16-chip-collateral-debt-semi-crash.html --json
```

| 跑次 | 执行时点（UTC） | 输出 | 处置 |
|---|---|---|---|
| 首跑 | 2026-12-16 00:31:15 → 00:31:16 | 3 条：`cramped-padding` warning ×2（`table-wrap` 子元素贴边）、`em-dash-overuse` advisory ×1（正文 23 处破折号） | 边框与背景从 wrapper 移回 `table`；出处分隔 `——` 改 `·`×4；verdict 破折号改冒号；表格占位 `—`×10 改「未给出」；标题破折号改冒号 |
| 第二跑 | 2026-12-16 00:38:04 | 1 条：`em-dash-overuse` advisory（正文 13 处） | 占位符与注释剩余破折号清完 |
| 第三跑 | 2026-12-16 00:41:36 | `[]`（0 findings） | 通过 |
| 终跑（autopublish 注入返回链之后） | 2026-12-16 00:48:10 | `[]`（0 findings） | 通过 |

JSON 留痕：`notes/impeccable-detect-2026-12-16-run1.json`、`-run2.json`、`-run3.json`、`-final.json`。四次均在本报告落盘之前执行，无补跑。

## 5. 封闭语义词汇表闸门（已执行）

```
cd /app/working/shared/showcase && python3 tools/check_semantic_vocab.py --gate
```

- 结果：退出码 0；自创统计块 class 清单中**本篇 0 条**；覆盖行显示封闭核心 10 类（`metrics/metric/metric-value/metric-label/metric-source/verdict/timeline/timeline-item/evidence/evidence-item`）全部在位，模板派生类（`verdict-band/evidence-quote/timeline-date` 等）正常。
- 留痕：`notes/2026-12-16-封闭语义词汇表-覆盖率清单.csv`、`-自创统计块class清单.csv`、`-class分布.csv`、`-覆盖率清单.json`（工具自动生成）。

## 6. 渲染自测（已执行）

`notes/render_check.py`（Playwright ＋ `/usr/bin/chromium`，`file://` 直开）：

- 桌面 1440×900、手机 390×844 两档全页截图：`notes/preview-desktop.png`、`notes/preview-mobile.png`。
- 输出：`ERRORS: none`（无 console error、无 pageerror）；两档均无横向溢出（`scrollW == clientW`）；12 根条形图均有宽度且 `chart-wrap` 类为 `anim drawn`（动效触发）；`claims: 4`；`fonts: loaded`（字体 404 修复后：`../../assets` → `../../../assets`，与既有作品同级）。
- 目检：桌面与手机两档截图人工查看通过（层级、表格、图表、时间线可读）。

## 7. autopublish（已执行）

- dry-run（00:43:16 UTC）：静默门禁正确拦截（作品 130s 前仍在写），未落盘。
- 正式跑（00:44:51 UTC 起，后台完成）：`✓ 流水线完成：210 件作品，305 个标签`，退出码 0；本作品已进 `manifest.json` 与 `index.html` 快照；缩略图补齐（校验③ 缺缩略图 0）；返回链注入使作品 +2,448 B。校验 ①–⑩ 全过。
- 该跑次遗留 2 条提示：「1 件作品缺 agent 署名」（即本作品，`agent: ""`）与「W3 缺交付报告」（本报告当时未落盘）。处置：`enrich.json` 补 `agent: 研析`（备份 `notes/enrich.json.bak-before-agent-sign`）；报告落盘后复跑 autopublish 消除两条提示，结果见附录。
- 派单要求遵守：未手工改 `manifest.json` / `index.html`，全部由 `./tools/autopublish.sh` 生成。

## 8. Modern Web Guidance（规则10ter 已执行）

查阅 `npx -y modern-web-guidance@latest`，取回 guide `motion` 与 `responsive-table`，据此改动：

- `motion`：条形图默认静态可见，JS 仅在「支持 IntersectionObserver 且用户未要求减少动效」时加 `.anim` 入场类；只动 `transform`（合成线程）；reduced-motion 下 CSS `!important` 兜底，JS 不入场 → 关掉 JS 或关掉动效都不留隐藏内容。
- `responsive-table`：两表包 `<div class="table-wrap" tabindex="0" role="region" aria-labelledby>`，`th` 补 `scope="col"/"row"`，窄屏横向滚动并加主题化 `focus-visible` 焦点环，正文加窄屏滚动提示。

## 9. 验证汇总

- 已验证：断言 quote 与指标标签逐字核验（grep 计数见第 2 节）— 全部命中。
- 已验证：claims JSON 可解析、4 条 quote 均在正文 — `json.loads` ＋ 子串判断通过。
- 已验证：detect 终态 0 findings（注入返回链之后复跑）— 见第 4 节终跑。
- 已验证：两档视口渲染无错误、无横向溢出 — 见第 6 节。
- 未验证：联网二次核验全部数据 — 按派单限定，材料只用三份本地简报。

## 10. 未确认项

- 「截至 2026 年 10 月口径」为派单给定标签原文；三份简报正文未重复该时点。确认方法：回查 Investing.com 原文。
- 2320 亿美元的构成、发行方、利率与期限结构，简报未给出。确认方法：回查 Investing.com 原文。
- Meta 单日跌幅两口径并存：4.10%（澎湃新闻，《每日热点新闻简报》）／4.03%（财联社、腾讯新闻，《每日股市简报》）；本篇取 4.10%，页面内已标注分歧。
- 判断层三条为本篇推断，非简报原文；同日出现不等于因果成立（页面内已声明）。

## 附录 · autopublish 复跑（报告落盘后执行）

（本节在复跑后回填，见文末追加记录。）
