# 交付报告 · 权重里的指纹（2026-12-20 研究类）

已完成：单文件 HTML 作品落盘并通过检测，findings 为 0。

## 交付物

- 作品路径：`shared/showcase/works/2026-12-20/research/2026-12-20-weights-fingerprint-ascend-joint-training.html`
- 字节数：54,820
<!-- bytes-backfilled: 2026-12-20T01:17:32.794789+00:00 2026-12-20-weights-fingerprint-ascend-joint-training L8 原声明 51372 实测 54820 -->
- claims 条数：7
- 追踪线：`工具链与产业主权`（`<meta name="showcase-beat">` 已写入）
- 素材：`每日AI技术动态简报/2026-12-14.md`（焦点 4、技术趋势、行业影响 4）、`每日热点新闻简报/2026-12-13.md`（科技动态 6/7）、`每日热点新闻简报/2026-12-19.md`（科技动态 3）

## 结构

| 区块 | 内容 |
|---|---|
| 抬头 + 读法导航 | 标题、副题、元信息、五段读法锚点 |
| 结论 | `.verdict` 核心判断 |
| 关键数据 | 两组 `.metrics`：本篇主读数 4 条 + 既有标签族对照读数 3 条 |
| 读法一 | 图一（三项基准条形图）+ 表一（七项公开读数） |
| 读法二 | 图二（联合训练四段链路 + 同期两条国产侧动作） |
| 读法三 | `.timeline` 五条 + 图三（百万发货与五年十倍） |
| 读法四 | 图四（声明→可查→举证三段）+ 表二（五类读数证据分层） |
| 读法五 | 与 12-13 作品《出口管制的两本账》的分界与引用衔接 |
| 证据 | 6 条 `.evidence-item` |
| 未确认清单 | 表三，8 项缺证据事项与确认方法 |
| 页脚 | 方法、已验证、局限 |
| `script#claims` | 7 条断言 |

指标标签按闸门 2 预检逐字使用：4 条既有族复用 + `DeepSeek 估值（12-14报道口径）` + 2 条本期定名（Terminal-Bench 4.1、OSWorld V2.1）。THU-ResearchMath 65.7 只进正文与图表，不进断言层，本期一次性定名控制在 2 条。

## detect 命令与输出

命令原文：

```
cd /app/working/workspaces/agents/research-analyst && ./skills/impeccable/scripts/impeccable detect /app/working/shared/showcase/works/2026-12-20/research/2026-12-20-weights-fingerprint-ascend-joint-training.html --json
```

输出：

```
[]
```

退出码：`0`。执行时点：2026-12-20 08:38:49 Asia/Shanghai（系统 `date` 读数为 2026-12-20 00:38:49 UTC）。

首轮检测发现 3 类问题，已全部修复后复测归零：

1. `tiny-text` × 7 —— `.metric-source` 11.5px 改为 12.5px。
2. `cramped-padding` × 3 —— `.table-wrap` 加 `padding-top:16px`，`caption` 上内边距改为 0。
3. `em-dash-overuse` × 1（advisory）—— 正文 18 处 em-dash 减到 2 处（仅保留 `<title>`）。

## 验证

- 已验证：7 条 claims quote 在本文件正文逐字存在 —— 用脚本剥离标签并归一化空白后比对，7/7 通过。
- 已验证：6 条 evidence quote 逐字存在于三份简报 —— 脚本比对，6/6 通过。
- 已验证：Chromium 实际渲染 1280×900 与 390×844 —— 无控制台错误、无页面级横向溢出（`scrollWidth == clientWidth`），逐屏截图检查了抬头、指标块、四张图、三张表、时间线、证据、页脚。
- 已验证：跨作品链接 `../../2026-12-13/research/2026-12-13-export-controls-supply-chain-fork.html` 目标文件存在。
- 已验证：无 `{{` 占位残留、无 `http(s)` 远程引用。
- 未验证：未实际下载 MIT 权重核对许可证；未访问华尔街日报与 IEEE Spectrum 原文；未复算任何基准分。原因见作品「未确认清单」。

## 未做

- 未改 manifest / index / enrich —— 按派单由 `autopublish.sh` 生成。
- 未写备份文件 —— 本轮只产出作品与本报告。

## 待确认

1. 交付报告放在 `notes/` 下、文件名以「-交付报告.md」结尾，是否需要同时给智囊发一份汇报消息。
2. 图三「未来五年约 1,000 万颗」为按徐直军十倍口径的换算，已在 figcaption 标注为量级而非预测读数；如不允许换算入图，可改为只保留现状条。
