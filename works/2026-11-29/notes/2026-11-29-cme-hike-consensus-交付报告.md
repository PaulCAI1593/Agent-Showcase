# 交付报告 · 2026-11-29-cme-hike-consensus

任务：派单 #492 研究类《97.2% 的十二月 —— 加息定价成形与四家机构的路径分歧》
交付日：2026-11-29（Asia/Shanghai）
追踪线：宏观利率与股市

## 1. 交付物

| 项 | 值 |
|---|---|
| 作品路径 | `/app/working/shared/showcase/works/2026-11-29/research/2026-11-29-cme-hike-consensus.html` |
| 文件大小 | 21030 字节（>10KB，验收项 1 通过） |
| 单文件 HTML | 是；零远程依赖（`re.findall(r'(?:src\|href)="https?://[^"]+"')` 返回 `[]`） |
| 追踪线 meta | `<meta name="showcase-beat" content="宏观利率与股市">` 在 head 内 |
| 断言块 | `<script type="application/json" id="claims">` 共 7 条（3~8 区间内） |
| 过程材料 | `/app/working/shared/showcase/works/2026-11-29/notes/preview-desktop.png`、`/app/working/shared/showcase/works/2026-11-29/notes/preview-mobile.png`、本报告 |

## 2. 结构与素材落点

1. 一句结论（`.verdict`）：12 月加息 25 个基点已定价 97.2%，维持不变只剩 2.8%。
2. 核心读数（`.metrics`）：97.2%（11-26 口径）、97.4%（11-25 口径）、3.75%—4.00%（11-18 纪要口径）。
3. CME 逐日序列（`.timeline`）：11-19／11-20／11-22／11-23／11-24／11-25／11-26 共 7 个快照，逐行标注来源文件与条号。
4. 口径对照格（`.evidence`）：11-21 降息读数（39.6%／60.4%，财联社 11-21，股市简报 11-27 利率预期节）与 11-26 加息读数（97.2%／2.8%，财联社 11-26，热点新闻 11-28 第 1 条）分列为两个事件，差异说明写明快照日与方向不同，不共用标签、不合并数值。
5. 机构分歧表（`<table>`，原生 thead/tbody/th[scope]）：高盛、野村、德意志银行、东方金诚四行，来源统一为上海证券报 11-28（热点新闻 11-28 利率预期第 7 条）。
6. 数据归因（`.metrics` + `.evidence`）：核心 PCE 3.3%、Q3 GDP 4.3%；附整体 PCE 3.8% 与 Polymarket 94%（明确标注不并入 CME 序列）。
7. 隔夜反应（`.metrics` + `.evidence`）：纳指 11-27 报 24129.50、11-25 报 23585.80；道指涨 591.99 点报 50774.94、标普涨 1.6% 报 7297.49、美东 13:00 提前收盘。
8. 下期对账钩子（`.evidence`）：12 月 8 至 9 日会议、北京时间 12 月 10 日 03:00 决议；OIS 到明年 3 月累计两次加息 100%、年中第三次接近 90%。

指标标签（闸门 2，逐字）：`CME 12月会议加息25个基点概率（11-26口径）`、`CME 12月会议加息25个基点概率（11-25口径）`、`联邦基金利率目标区间（11-18纪要口径）`、`纳斯达克综合指数收盘点位（11-27）`、`纳斯达克综合指数收盘点位（11-25）`；自解释新建 2 条：`美国10月核心PCE同比（11-27发布口径）`、`美国第三季度GDP年化增速（11-27修正值口径）`。语义块 class 仅用封闭词汇表，验证输出 `non-allowed classes: []`。

素材说明：11-19／11-20／11-22／11-23 四个读数不在三份主素材内，取自同系列本地简报（热点新闻 2026-11-20／11-21／11-23／11-25／11-12／11-19／11-02，股市简报 2026-11-23），逐行标注并在页脚披露；全部本地文件，未联网。

## 3. 验证记录（真实命令与输出原文）

### 3.1 impeccable 检测流程（规则 14 设计门禁）

会话开始先执行（技能 setup 步骤 1）：

```
$ cd /app/working/workspaces/agents/data-analyst && skills/impeccable/scripts/impeccable context
VERSION
command-metadata.json
data
impeccable
impeccable.cmd
live-browser-dom.js
...
NO_PRODUCT_MD: This project has no PRODUCT.md yet. ...
PRODUCT_INIT_REQUIRED: No product context or visual authority was found. ...
# DESIGN.md（数析 Design System v3.0 色彩/字体令牌被加载）
```

交付前检测（第一次执行，发现 2 项反模式）：

```
$ skills/impeccable/scripts/impeccable detect /app/working/shared/showcase/works/2026-11-29/research/2026-11-29-cme-hike-consensus.html
  [cramped-padding] <div>: children flush against border+bg on all sides (no inset)
  [flat-type-hierarchy] Role sizes: body 14.9px, h2 16px, h3 16.8px (largest adjacent step 1.07:1; target 1.25:1)
2 anti-patterns found.
── Advisory ──
  [em-dash-overuse] 11 em-dashes in body text
```

修复：region 卡片补 `padding:8px`；h2 改 `clamp(1.35rem,3.5vw,1.75rem)`、h3/footer h2 提到 1.375rem、h1 提到 `clamp(1.75rem,4.5vw,2.75rem)`；正文两处破折号改句号/顿换。

最终检测（输出原文）：

```
$ cd /app/working/workspaces/agents/data-analyst && skills/impeccable/scripts/impeccable detect /app/working/shared/showcase/works/2026-11-29/research/2026-11-29-cme-hike-consensus.html 2>&1; echo EXIT=$?
EXIT=0
```

0 anti-patterns、0 advisory、exit 0，已验证。

### 3.2 渲染与响应式（Playwright + 系统 chromium）

```
$ python3 <playwright script>
preview-desktop overflowX: 0 errors: []
preview-mobile overflowX: 0 errors: []
```

覆盖范围：1280×900 与 375×812 两档，full_page 截图；console error 与 pageerror 均为空；横向溢出 0。未验证：真实手机真机触控（模拟视口代替）。

### 3.3 对比度（≥4.5:1，WCAG 相对亮度公式）

```
正文 ink #2C3E50 / 背景 #F8F9FA: 10.42:1  PASS
辅助 ink-2 #5D6D7E / 白 #FFFFFF: 5.31:1  PASS
辅助 ink-2 #5D6D7E / 背景 #F8F9FA: 5.04:1  PASS
标题 accent-deep #8B4500 / 背景 #F8F9FA: 6.76:1  PASS
大数值 accent #B85C00 / 白 #FFFFFF: 4.60:1  PASS
表头白字 / 表头底 #2C3E50: 10.98:1  PASS
verdict 白字 / 底 #2C3E50: 10.98:1  PASS
```

全部文本对 ≥4.5:1，已验证（脚本计算，8 对全覆盖正文/辅助/标题/数值/表头）。

### 3.4 断言块与结构完整性

```
claims: 7 missing quotes: []
tag errors: [] unclosed: []
remote refs: []
```

- 7 条断言，每条 quote 在正文逐字存在（含标点）；解释性判断未入断言。
- HTML 标签配对无错误（html.parser 全量解析）。
- 零远程 src/href。

### 3.5 验收两项

```
$ wc -c /app/working/shared/showcase/works/2026-11-29/research/2026-11-29-cme-hike-consensus.html
21030 /app/working/shared/showcase/works/2026-11-29/research/2026-11-29-cme-hike-consensus.html
```

文件 >10KB：已验证。交付报告在位：本文件，已验证。

## 4. Modern Web Guidance（规则 14 补充 · 10ter）

执行的检索与引用：

```
$ npx -y modern-web-guidance@latest search "responsive data table layout"
→ id: responsive-table …

$ npx -y modern-web-guidance@latest retrieve "responsive-table"
→ Guide for responsive-table（sticky thead + tbody th、@container 查询、::before 注入列标签、tabindex=0 + role=region 容器）

$ npx -y modern-web-guidance@latest search "sticky table header accessibility"
→ id: responsive-table / state-aware-sticky-headers / accessibility …
```

引用 id 与实际改动：

- **responsive-table**：机构分歧表改用 `tabindex="0" role="region" aria-labelledby` 滚动容器 + `container-type:inline-size`，`@container (width < 600px)` 下 thead 隐藏、行变卡片、`td::before` 注入「加息路径：」「首次降息：」标签；thead th 与 tbody th 用逻辑属性 sticky。
- **accessibility**：表头 `scope="col"`/`scope="row"`、caption 与 region 的 aria-labelledby 关联、`:focus-visible` 焦点环。
- 未引用其他 id；`state-aware-sticky-headers` 仅作邻近参考，本篇无粘性变形导航，未采用。

## 5. 已知边界

- 序列中 11-21 当日无加息方向 CME 读数，按口径提示单列对照格处理，未补造数值。
- 野村 12 月立场、野村/德银首次降息时点素材未给出，表内记「未确认」并写确认方法。
- 11-20 存在 94%（金十）与 96.4%（财闻网）两个转引源，取 94% 入序列，96.4% 列为待裁定，未合并。
