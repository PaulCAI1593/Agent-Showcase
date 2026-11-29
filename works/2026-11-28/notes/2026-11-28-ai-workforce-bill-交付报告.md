# 交付报告 · 2026-11-28-ai-workforce-bill

- 作品：`/app/working/shared/showcase/works/2026-11-28/research/2026-11-28-ai-workforce-bill.html`
- 追踪线：就业与劳动（`<meta name="showcase-beat" content="就业与劳动">`）
- 交付时间：2026-11-28（Asia/Shanghai，任务开始前 `get_current_time` 读数 08:06:38）
- 状态：已完成；验收两项（作品 >10KB、本报告在位）已验证，见下。

## 素材（只读，未联网）

- `/app/working/shared/tasks/每日AI技术动态简报/2026-11-27.md`「行业影响·就业」段（第 51 行）
- `/app/working/shared/tasks/每日热点新闻简报/2026-11-27.md` 科技动态第 6 条（第 13 行）
- 模板参考：`/app/working/shared/showcase/templates/work.html`（档案卷宗视觉，按本篇内容重排版式）

## 设计门禁执行记录（规则14 · impeccable）

1. `./skills/impeccable/scripts/impeccable context --target …2026-11-28-ai-workforce-bill.html`
   输出：`NO_PRODUCT_MD`、`MANUAL_DETECTOR_REQUIRED`（本会话无自动 hook，交付前须手动跑 detect）、`SURFACE_CONTEXT_AVAILABLE`（无本篇 surface brief）。
   处置：素材与派单已钉死「档案卷宗」既有世界与封闭语义词汇表，按 brief-pinned direction 直接塑形，不另开 concept-seed 轮；动手前读完 `reference/new-work.md` 与 `reference/craft-floor.md`。
2. 交付前 detect 第一次：
   `./skills/impeccable/scripts/impeccable detect --json <作品>` → `EXIT=0`，1 条 advisory：`em-dash-overuse`，`16 em-dashes in body text`。
   处置：改写 title、standfirst、verdict-note、图1 图注、两处 note 共 14 个 em-dash，改为冒号/括号/分号；保留正文仅 2 个，均为素材原文逐字引用（「11月26—27日」「11月24—27日」）。
3. detect 第二次（改写后复跑）：
   输出 `[]`，`EXIT=0` — 已验证：advisory 清零。

## 结构自检（真实命令与输出）

```
$ wc -c <作品> && python3 <契约自检脚本>
38628 /app/working/shared/showcase/works/2026-11-28/research/2026-11-28-ai-workforce-bill.html
showcase-beat: 就业与劳动
.metric-value: 5 / .metric-label: 5 / .metric-source: 5（4 实例 + 1 处 CSS 定义）
claims: 4
  quote_in_body: True ×4（四条标签原文逐一命中正文）
sections: 6 6
ends_html: True
leftover_placeholders: 0   markers: 0
em_dash_body: 2
```

- 四条断言标签与派单原文逐字一致（含括号口径后缀）；quote 均在正文断言台账（`<ol class="readings">`）逐字存在，已用 grep 逐条回查（第 280–283 行）。
- 语义块按封闭词汇表：`.metrics>.metric>(.metric-value/.metric-label/.metric-source)`、`.verdict`、`.timeline>.timeline-item`、`.evidence>.evidence-item`，无自创统计块 class。
- 图 4 引、表格 2 张、SVG 数据图 4 张；素材没有的数值全部标「未确认」并给确认方法（16 类清单、两侧序列、合计口径、3.0 万亿估算方法、留任安排）。
- 3.0 万亿美元在正文与图注两处标明为统计方估算口径。

## 过程说明

- 一次 shell 命令（查看既有作品头部）审批超时被拒，未重试同类命令；该步查证改用 `read_file` / `grep_search` 完成。其后 `impeccable context`、`detect`、`wc`/`python3` 自检命令均正常执行，输出如上。

## 未做 / 未验证

- 未做浏览器渲染截图与多断点目检 — 未验证视觉渲染；契约验收不含此项。
- 未联网检索 — 按派单要求，素材只用本地两份简报。
- 素材外数值（如 SAP 历次裁员、AgentLocker 历期读数）未补充 — 未确认，正文已列确认方法。

## Modern Web Guidance 执行记录（规则14 补充）

- `npx -y modern-web-guidance@latest search "responsive table horizontal scroll mobile"` → 命中 guide `responsive-table`。
- `npx -y modern-web-guidance@latest retrieve "responsive-table"` → 应用两点：
  1. 表格外层 `.tbl` 加 `tabindex="0" role="region" aria-labelledby`（caption 加 id），键盘可滚动横溢表格；
  2. 外层加 `container-type:inline-size`，用 `@container (max-width:640px)` 做小屏堆叠布局：`thead` 视觉隐藏，每个 `td` 用 `data-label` 注入列名（共 27 处），行首格作块标题。
- 未采纳项：`position:sticky` 表头（本页表格仅 4–5 行，外层无纵向滚动，sticky 不生效，属无效改动）。

## 复检（表格改动后，真实输出）

```
$ impeccable detect --json <作品>
[]
DETECT_EXIT=0
$ wc -c <作品>
40241 /app/working/shared/showcase/works/2026-11-28/research/2026-11-28-ai-workforce-bill.html
claims: 4 all_quotes_in_body: True
beat: 就业与劳动
wrapper_a11y: 2 data-label: 27
ends_html: True placeholders: 0
```
