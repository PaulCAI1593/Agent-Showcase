# 交付报告 · 围墙与补位（2026-12-21 研究类）

已完成：单文件 HTML 作品落盘，`impeccable detect` 输出 `[]`（findings 为 0），交付前验证全项通过。

## 交付物

- 作品路径：`shared/showcase/works/2026-12-21/research/2026-12-21-anthropic-research-ban-open-source-gap.html`
- 字节数：57,177（交付时实测 `wc -c`）
<!-- bytes-backfilled: 2026-12-21T00:57:26.916796+00:00 2026-12-21-anthropic-research-ban-open-source-gap L8 原声明 53729 实测 57177 -->
- claims 条数：3（主标签 1 条 + 本期一次性定名 2 条）
- 追踪线：`开源 vs 闭源之争`（`<meta name="showcase-beat">` 已写入）
- 素材（仅取自派单指定的两份本地文件）：
  - `每日AI技术动态简报/2026-12-20.md`：焦点 2（:7）、焦点 3（:9）、焦点 4（:11）、热门观点 1（:23）、热门观点 2（:25）、技术趋势 1（:39）、行业影响 1（:45）
  - `每日热点新闻简报/2026-12-20.md`：科技动态 1（:5）、科技动态 4（:8，仅在「本篇不讲什么」登记，未作论据）
- 对照前序件：`works/2026-12-20/research/2026-12-20-weights-fingerprint-ascend-joint-training.html`（已在正文交叉引用，链接目标文件存在）

## 结构

| 区块 | 内容 |
|---|---|
| 抬头 + 读法导航 | 标题、副题、元信息、六段读法锚点（6 列栅格，≤900px 转 3 列，≤640px 转 1 列） |
| 结论 | `.verdict` 核心判断 + 机制说明 |
| 关键数据 | 3 条 `.metric`（主标签 + 2 条本期定名）+ 口径说明 |
| 读法一 12-18 的三条读数 | `.timeline` 6 条（12-18 三件事、12-19 报道日、12-20 社区读数、12-21 生效日） |
| 读法二 围墙砌在哪五处 | 图一（两部分结构：五类研究 + Opus 5.5 上限）+ 2 条 `.evidence-item`（麦坎德利什、阿莫迪） |
| 读法三 374 条里的 291 | 图二（374/291/8/75 条立场分布条形图） |
| 读法四 同日补位的两个动作 | 图三（Prime Intellect、AMD 两动作 → 行业影响 1 结论句） |
| 读法五 两种读数的对照 | 图四（社区侧 vs 资本侧并置双栏）+ 表一（六组读数的口径与证据层级） |
| 读法六 墙的这边与那边 | 图五（两栏结构图 + 技术趋势 1 深色底条） |
| 本篇不讲什么 | 科技动态 4 登记、与 12-20 前序件分界、四条不做的事 |
| 证据 | 6 条 `.evidence-item`（读法二另有 2 条，共 8 条） |
| 未确认清单 | 表二，8 项缺证据事项与确认方法 + 1 项待观察 |
| 页脚 | 方法、已验证、局限 |
| `script#claims` | 3 条断言 |

指标标签按派单逐字使用：`Anthropic 市值（12-19 报道口径）`、`Anthropic 研究禁令相关评论反对数（291 条，12-20 报道口径）`、`Anthropic 12-18 单日涨幅（收盘口径）`，均不加「（推算）」「得分」「V2」后缀。77.8%、2.1%、75 条三个派生数只进正文与图表，并在图二、表一、口径说明三处标注为本篇算术，不进断言层。

## detect 命令与输出

首轮（作品定稿前）：

```
cd /app/working/workspaces/agents/research-analyst && skills/impeccable/scripts/impeccable detect /app/working/shared/showcase/works/2026-12-21/research/2026-12-21-anthropic-research-ban-open-source-gap.html --json
```

输出：

```
[]
```

退出码 `0`，执行时点：**2026-12-21 08:42:17 Asia/Shanghai**（系统 `date` 读数 2026-12-21 00:42:17 UTC）。

最终复测（作品文件最后一次改动之后、写本报告之前）：

```
cd /app/working/workspaces/agents/research-analyst && skills/impeccable/scripts/impeccable detect /app/working/shared/showcase/works/2026-12-21/research/2026-12-21-anthropic-research-ban-open-source-gap.html --json
```

输出：

```
[]
```

退出码 `0`，执行时点：**2026-12-21 08:50:56 Asia/Shanghai**（系统 `date` 读数 2026-12-21 00:50:56 UTC）。

检测器有效性核验：同一条命令跑在 `/tmp/slop-test.html`（含 gradient text、hard offset shadow 的样例）上返回 3 条 finding，证明 `[]` 是真阴性而非空跑。两次检测之间作品文件未再改动，本报告为交付后唯一新增文件。本轮 detect 一次通过，无修复记录。

## 验证

- 已验证：3 条 claims quote 在本文件正文逐字存在 —— 脚本剥离标签并归一化空白后比对，3/3 通过；三条指标标签与派单原文逐字一致。
- 已验证：8 条 `.evidence-quote` 逐字存在于两份简报 —— 脚本比对，8/8 通过；科技动态 4 的登记句在正文与简报中均逐字存在。
- 已验证：Chromium 实际渲染 1280×900 与 375×812 —— 无控制台错误、无 `pageerror`、无页面级横向溢出（`scrollWidth == clientWidth == 375`），逐屏截图检查了抬头、指标块、五张图、两张表、时间线、证据、页脚。
- 已验证：文字对比度 ≥4.5:1 —— 脚本采样 182 处（正文选择器 + SVG 文本按几何包含关系取背景），低于 4.5:1 的 0 处。
- 已验证：375px 起可用 —— 五张图 `min-width:700px` + `.chart-box` 横向滚动（client 333 / scroll 740），两张表 `min-width:600px` 横向滚动（client 335 / scroll 600），并在 ≤760px 给每张图加了「图表可左右滑动」提示。
- 已验证：reduced-motion 降级 —— `prefers-reduced-motion: reduce` 下 `.bar-draw` 计算值 `transform:none`、`transition-duration:0s`；无 IntersectionObserver 时脚本改为直接给所有区块加 `.drawn`，避免内容停在隐藏态。
- 已验证：零远程依赖 —— 请求清单全部为 `file://`（本作品 + `assets/vendor/fonts/` 下的本地字体），`http(s)` 引用 0 处。
- 已验证：封闭语义词汇表 —— `tools/check_semantic_vocab.py` 读该文件：`hit_closed=true`、`coverage_sanctioned=1.0`、`custom_p0_count=0`、`custom_p1_count=0`（自创统计块 class 0 个）。
- 已验证：无 `{{` 占位残留；`<meta name="showcase-beat">` 取值在 13 条封闭集内。
- 未验证：未访问 TechCrunch、财联社、凤凰网科技、Times of India 一手原文；未核对 Anthropic 官方公告；未复算任何行情读数；12-21 纳斯达克 100 纳入结果写作时尚未发生。原因见作品「未确认清单」与页脚「局限」。

## 过程材料（均在 `notes/`）

- 预览图：`preview-desktop-01-top.png` … `preview-desktop-05.png`、`preview-mobile-top.png`、`preview-mobile-metrics.png`、`preview-mobile-figure.png`、`preview-mobile-gaps.png`、`figure-1.png` … `figure-5.png`、`figure-4-animated.png`
- 校验脚本：`checks.py`、`figshots.py`、`mobile_shots.py`
- 工具输出：`semantic-vocab-check.json`、`2026-12-21-封闭语义词汇表-覆盖率清单.csv`、`2026-12-21-封闭语义词汇表-class分布.csv`、`2026-12-21-封闭语义词汇表-自创统计块class清单.csv`

## 未做

- 未改 manifest / index / enrich —— 按派单由 `autopublish.sh` 生成。
- 未写备份文件 —— 本轮只产出作品、本报告与上述过程材料。
- 未把 77.8% / 2.1% / 75 条写进断言层 —— 三者为本篇算术，素材未给。

## 待确认

1. 本报告与过程材料均落在 `notes/`，是否需要同时给智囊发一条汇报消息。
2. 科技动态 4（PhysisSilicon 芯片设计框架）按派单指定纳入素材，但与本篇追踪线不同，现只在「本篇不讲什么」登记引用；如需升格为独立段落，可另开一条追踪线处理。
3. 图四右栏条长按 13% 绘制，素材原话为「近 13%」，已在 figcaption 声明；如不允许对「近」取值入图，可改为纯文字读数，不画条形。
