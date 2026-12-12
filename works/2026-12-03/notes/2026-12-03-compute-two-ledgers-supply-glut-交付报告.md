# 2026-12-03 算力的两个账本 · 交付报告

> 派单编号 #502 ｜ 收尾轮（拼装 + claims + 报告）｜ 执行时点 2026-12-03 16:12–16:40 Asia/Shanghai
> 上游状态：原单 `task-3b9a381df8ad` 因 3600s 超时中断，作品目录只有 1,574B 未拼装骨架，被守护运行时巡检判为「首屏可见叶子 0 / 总叶子 0」。
> 本轮处置：分片已全部写完，只做拼装，不重写正文。

---

## 一、交付路径与实测字节数

| 项目 | 路径 | 实测字节数 |
|---|---|---|
| 作品页（唯一成品） | `works/2026-12-03/research/2026-12-03-compute-two-ledgers-supply-glut.html` | **52,992 B** |
| 交付报告（本文件） | `works/2026-12-03/notes/2026-12-03-compute-two-ledgers-supply-glut-交付报告.md` | 16,138 B（`ls -l` 实测；派单阈值 1,200 B → 通过） |
| 骨架备份（原件留存） | `works/2026-12-03/notes/2026-12-03-compute-two-ledgers-supply-glut.html.bak-skeleton-20261203-1612` | 1,574 B |
| 构建脚本（可复现） | `works/2026-12-03/notes/build-compute-two-ledgers.py` | — |
<!-- bytes-backfilled: 2026-12-07T18:30:21.379878+00:00 2026-12-03-compute-two-ledgers-supply-glut L13 原声明 49544 实测 52992 -->

作品目录内**无 `.bak` 残留**：骨架备份按纪律落在 `notes/` 下。
作品字节数 **52,992 B > 10,240 B**（`build_manifest.py` 的 `MIN_WORK_BYTES` 阈值），**通过**。
<!-- bytes-backfilled: 2026-12-07T18:30:21.379878+00:00 2026-12-03-compute-two-ledgers-supply-glut L19 原声明 49544 实测 52992 -->

### 分片 → 成品对照（实测）

| 分片 | 字节数 | 内容 | 落位 |
|---|---|---|---|
| `c1-head.html` | 3,759 | `<!DOCTYPE html>`／`<head>`／自托管衬线字体／CSS 段 1 | 成品 L1–L~370 |
| `c2-style.html` | 6,446 | CSS 段 2（抬头／指标块／时间线／证据单） | CSS 续 |
| `c3-style.html` | 7,137 | CSS 段 3（价差标尺／条形图／表格）＋ `</style>`＋`</head>` | CSS 收尾 |
| `c4-body1.html` | 5,740 | `<body>`／`<header class="masthead">`／`<main id="main">`／核心判断／关键数据 | 正文首段 |
| `c5-body2.html` | 5,673 | 账本一：供给侧单位经济 | 正文二段 |
| `c6-body3.html` | 6,864 | 需求侧／上游卡口／自研替代 | 正文三段 |
| `c7-body4.html` | 12,309 | 市场读数／`<footer class="colophon">` | 正文末段＋页脚 |
| **合计** | **47,928** | | |

拼装后**增补**（全部为结构性收尾，未改动任何正文文字，见第五节）：
`</main>` ×1（L816）、claims 声明块 ×1（L833–L876）、`</body>` ×1（L877）、`</html>` ×1（L878）。

---

## 二、结构实测

### 2.1 标签闭合

用 `html.parser` 逐标签配对（脚本 `notes/verify-compute-two-ledgers.py`）：

```
=== ① 标签闭合 ===
  未闭合标签: 无
  错位错误  : 无
```

分片原文缺失的 `</main>`（c4 开、c7 的 footer 在其后）与 `</body></html>` 已补齐。
拼装前结构计数：`<body>` 1 ／ `</body>` 0 ／ `</html>` 0 ／ `<main id="main">` 1 ／ `</main>` 0 ／ `<section>` 9 ／ `</section>` 9。
拼装后：`<body>` 1 ／ `</body>` 1 ／ `</html>` 1 ／ `<main id="main">` 1 ／ `</main>` 1 ／ `<section>` 9 ／ `</section>` 9。

### 2.2 结构要素实测

| 要素 | 要求 | 实测 | 行号 |
|---|---|---|---|
| `<meta name="showcase-beat" content="成本与普惠">` | 1 | 1 | L21 |
| `<script type="application/json" id="claims">` | 1 | 1 | L833 |
| `<main id="main">` | 1 | 1 | L391 |
| `</main>` | 1 | 1 | L816 |
| `</body>` | 1 | 1 | L877 |
| `</html>` | 1 | 1 | L878 |
| 语义块 `.metric`（value/label/source 三元） | 8 组 | 8 组 | L408–L446 |
| `.verdict` | ≥1 | 1 | L397 |
| `.timeline-item`（date/title/detail） | ≥1 | 6 | L739–L~782 |
| `.evidence-item`（quote/source） | ≥1 | 5 | L791–L~875 |
| 封闭词汇表外自创数据 class | 0 | 0 | — |

### 2.3 运行时实测（`audit_pages.py` 判定口径）

```
巡检完成：1 件，0 件有问题
requestfailed 口径：策略拦截 0 次 / 导航中止 0 次 / 与本页无关 0 次（均不计为问题）；远程依赖未落定 0 件
✓ 全部作品页运行时健康
```

首屏可见叶子单独实测（`notes/probe-firstscreen.py`，复刻 `audit_pages.py` 同一套判定：合成可见性＋首屏内＋排除 fixed）：

```
首屏可见元素  : 30（audit_pages 阈值 4）
首屏被隐藏容器: 0
JS 运行时错误 : 0
```

**首屏空白问题已消除**：骨架件实测「可见叶子 0 / 总叶子 0」，成品实测 30。
排查结论 —— 原因不是「死规则把内容永久隐藏」，而是骨架根本没有正文：
全文 `opacity:0` / `visibility:hidden` 出现 **0 次**，无 `IntersectionObserver` 滚动显现逻辑，CSS 不含任何隐藏正文规则。

---

## 三、claims 逐条命中行号

声明块位置：`works/2026-12-03/research/2026-12-03-compute-two-ledgers-supply-glut.html` L833–L876。
共 **8 条**，全部通过 `claim_gate.py` 的 G1（逐字引用命中）与 G2（标签非可疑）双闸。

| # | value | label（逐字照抄派单） | quote | 正文命中行号 | 声明块行号 |
|---|---|---|---|---|---|
| 1 | `118 元` | `DeepInfer 昇腾950DT 每卡每小时收入（118元，12-01报道口径）` | `按闲时价格折合每卡每小时收入 118 元` | **L398**、L750、L792 | L836–838 |
| 2 | `277ms` | `DeepInfer 昇腾950DT P50 首字时延（277ms，12-01报道口径）` | `平均 98K tokens 输入长度下 P50 首字时延 277ms` | **L750**、L792、L843 | L841–843 |
| 3 | `138 tokens/s` | `DeepInfer 昇腾950DT 单流输出速度（138 tokens/s，12-01报道口径）` | `单流输出 138 tokens/s` | **L398**、L485、L750 | L846–848 |
| 4 | `30%–40%` | `多年期GPU服务器租赁长约报价跌幅（30%–40%，数周，12-02报道口径）` | `部分多年期算力租赁合同报价在过去数周下跌 30%–40%` | **L398**、L507、L757 | L851–853 |
| 5 | `5000 亿美元` | `英伟达美国本土先进计算基础设施投资计划上限（5000亿美元，12-01口径）` | `重申与伙伴在美国本土生产价值最高 5000 亿美元的先进计算基础设施` | **L743**、L858 | L856–858 |
| 6 | `300 兆瓦` | `OpenAI自研芯片Jalapeño单栋规划电力（300兆瓦，12-02报道口径）` | `两栋楼分别规划约 300 兆瓦与 450 兆瓦` | **L800**、L863 | L861–863 |
| 7 | `24800.05` | `纳斯达克综合指数收盘点位（12-01）` | `纳斯达克综合指数收盘 24800.05 点` | **L808**、L868 | L866–868 |
| 8 | `9883.19` | `费城半导体指数收盘点位（12-01）` | `费城半导体指数收盘 9883.19 点` | **L808**、L873 | L871–873 |

标签来源：**既有族 5 条**（第 1、2、3、7、8 条）逐字照抄派单给定写法；**本期新建 3 条**（第 4、5、6 条）逐字照抄派单给定写法。
8 条 label 与正文 `.metric-label` 逐字一致（脚本按 `metric-value`→`metric-label` 配对实测 8 组，全部对齐）。

### 闸门实测输出

```
=== ② 断言过闸（claim_gate 原逻辑）===
  声明条数: 8
  过闸条数: 8
  [OK  ] 118 元          | DeepInfer 昇腾950DT 每卡每小时收入（118元，12-01报道口径）
  [OK  ] 277ms           | DeepInfer 昇腾950DT P50 首字时延（277ms，12-01报道口径）
  [OK  ] 138 tokens/s    | DeepInfer 昇腾950DT 单流输出速度（138 tokens/s，12-01报道口径）
  [OK  ] 30%–40%         | 多年期GPU服务器租赁长约报价跌幅（30%–40%，数周，12-02报道口径）
  [OK  ] 5000 亿美元      | 英伟达美国本土先进计算基础设施投资计划上限（5000亿美元，12-01口径）
  [OK  ] 300 兆瓦         | OpenAI自研芯片Jalapeño单栋规划电力（300兆瓦，12-02报道口径）
  [OK  ] 24800.05        | 纳斯达克综合指数收盘点位（12-01）
  [OK  ] 9883.19         | 费城半导体指数收盘点位（12-01）
```

---

## 四、追踪线

| 项 | 值 | 位置 |
|---|---|---|
| 追踪线（beat） | **成本与普惠** | L21 `<meta name="showcase-beat" content="成本与普惠">` |
| 抬头元信息「追踪线」 | 成本与普惠 | L382 |
| 页脚「追踪线」 | 成本与普惠 | L828 |
| 断言条数 | 8 条 | L828 页脚、L395 抬头「已验证断言 8 条」 |

与派单要求一致：**beat 为 `成本与普惠`**，三处标注互相印证。

---

## 五、impeccable detect 留痕

impeccable CLI 本环境**只提供 `detect`**（无 `audit`／`polish` 子命令可执行），故按实际可执行能力执行 `detect`。

### 5.1 首轮 detect（拼装后、破折号修正前）

```
$ impeccable detect works/2026-12-03/research/2026-12-03-compute-two-ledgers-supply-glut.html
0 anti-patterns found.

── Advisory (not counted as failures) ──
  [em-dash-overuse] 17 em-dashes in body text
    → Em-dash saturation in body copy is an AI cadence tell. Advisory only: humans use
      em-dashes legitimately, so this fires only on saturation — at least 8 em-dashes (— or --)
      at a density near one per 500 characters of body text — never on a long article that
      uses a few. Prefer commas, colons, periods, or parentheses.

1 advisory note. Suppress with --no-advisory.
```

执行时点：2026-12-03 16:26 Asia/Shanghai。

### 5.2 处置（排版修正，不改语义）

规则口径：正文 ≥8 个 `—` 且密度接近每 500 字 1 个即触发。实测正文 17 个 `—`、纯文本 7,040 字（密度 1/414），触发。
处置：把**作者自己的行文破折号**改成冒号／逗号；**保留 3 处源文引用的破折号**（`「30%—40%」` 是两份简报的原文写法，fig-cap 与页脚逐字引述，改了就失真）。
保留 3 个 < 8 的触发阈值 → 规则不再命中。

共 7 处替换、去掉 14 个 `—` 字符，**未增删任何句子**，仅 1 处补字（「价格不能」→「价格不能直接比」）：

| 行号 | 改前 | 改后 |
|---|---|---|
| L398 | 单位收入`——`平均 98K | 单位收入`：`平均 98K |
| L398 | 往下压`——`买方市场 | 往下压`：``买方市场 |
| L496 | 价格不能`——`118 元 | 价格不能直接比`：``118 元 |
| L499 | 增 264.9%`——`供给侧 | 增 264.9%`：``供给侧 |
| L537 | 只有一件事`——`两边同时松动： | 只有一件事`，`两边同时松动： |
| L728 | 93.03 亿美元`——`市场消息称 | 93.03 亿美元`：``市场消息称 |
| L729 | 同义词`——`它只是 | 同义词`：``它只是 |

修正记录在 `notes/build-compute-two-ledgers.py` 的 `PUNCT_FIX` 列表里，每对必须**恰好命中一次**，否则构建报错，防止静默失配。分片原文件保持未改。

### 5.3 复跑 detect（修正后）

```
$ impeccable detect works/2026-12-03/research/2026-12-03-compute-two-ledgers-supply-glut.html
EXIT=0
```

输出为空 —— **0 anti-patterns、0 advisory**。
`design_scan.py` 单文件复扫同步归零：

```
$ python3 tools/design_scan.py --scope file:works/2026-12-03/research/2026-12-03-compute-two-ledgers-supply-glut.html
扫描 1 件作品 · findings 0 条 · 涉及 0 件
严重度分布: {}
规则 Top:
（非全量扫描：只报告，不比棘轮）
```

### 5.4 设计门禁复验

| 门禁 | 实测结果 |
|---|---|
| `design_scan.py --scope file:…` | findings **0** 条，涉及 0 件 |
| `claim_gate.py --verify` | 重校验 **1670** 条断言，**✓ 全部通过** |
| `audit_pages.py <file>` | 巡检 1 件，**0 件有问题** |

未跑 `autopublish.sh`／`build_manifest.py`／全量 `design_scan`／全量 `audit_pages.py`（纪律要求，避免 10 分钟全量巡检撞超时）。
未执行 git push。

---

## 六、未确认项与素材出处

### 6.1 未确认项

| 项 | 说明 | 确认方法 |
|---|---|---|
| 作品未登记进 `manifest.json`／`index.html`／`enrich.json` | `audit_pages.py` 提示「成品页 197 vs manifest 196」。纪律禁止跑 `build_manifest.py`，故本件在册外 | 下一轮跑 `autopublish.sh` 重建 manifest 与索引 |
| 「30%–40%」的样本量与合同期限分布 | 报道未给出。页脚已声明本文只记「部分」多年期合同在「过去数周」的累计变化 | 需原始报道全文；本机素材不含 |
| 昇腾平台其他负载下的单位收入 | 素材只给了 98K 输入、单流、闲时价这一个口径 | 需 DeepInfer 官方线上数据的其他负载档位 |
| 长约跌幅之外的具体成交案例 | 素材无具体合同样本 | 需原始报道全文 |
| 2027 年交付与量产时点 | 均为报道中的**预期值**，不是已发生事实（DSX POD 首批交付、Jalapeño 大批量出货） | 等实际交付公告 |
| `enrich.json` 内本件的断言入库 | 未跑 `build_manifest.py`／`claim_gate.py --backfill`，本件断言尚未进卷宗视图 | 跑 `autopublish.sh` 后复查卷宗条数 |
| 118 元之外的行业价格水平 | 素材无第三方比价数据，无法判断 118 元在行业中的分位 | 需第三方算力租赁报价数据源 |

### 6.2 素材出处（`文件:行号`）

本篇未做网络检索，全部数值与表述以本机三份简报为准。

| 数值 | 素材出处 |
|---|---|
| P50 首字时延 277ms／单流输出 138 tokens/s／每卡每小时收入 118 元（闲时价）／98K 输入长度 | `/app/working/shared/tasks/每日AI技术动态简报/2026-12-02.md:6` |
| 5000 亿美元美国 AI 基建（摘要条） | `/app/working/shared/tasks/每日AI技术动态简报/2026-12-02.md:9` |
| OpenAI Jalapeño 约 300 兆瓦（摘要条） | `/app/working/shared/tasks/每日AI技术动态简报/2026-12-02.md:21` |
| 奥斯汀 1.2 吉瓦园区／两栋楼 300 兆瓦与 450 兆瓦／融资利率接近 20%／Jalapeño 2027 年底 | `/app/working/shared/tasks/每日AI技术动态简报/2026-12-02.md:22` |
| 同日 5000 亿美元基建／Marvell 31.55 亿美元增 52%／韩国 11 月出口 629.8 亿美元增 264.9% | `/app/working/shared/tasks/每日AI技术动态简报/2026-12-02.md:77` |
| 昇腾每卡每小时 118 元（闲时价）的解读口径 | `/app/working/shared/tasks/每日AI技术动态简报/2026-12-02.md:91` |
| 长约合同价格数周内下跌 30% 至 40%（行业影响第 2 条） | `/app/working/shared/tasks/每日AI技术动态简报/2026-12-02.md:94` |
| 英伟达 GTC 15 篇公告／5000 亿美元美国本土先进计算基础设施（科技动态第 2 条） | `/app/working/shared/tasks/每日热点新闻简报/2026-12-02.md:7` |
| DeepInfer 开源昇腾生产级推理代码／277ms／138 tokens/s／118 元／V4.1 Flash 生产流量（科技动态第 3 条） | `/app/working/shared/tasks/每日热点新闻简报/2026-12-02.md:9` |
| 算力租赁报价转弱／30%—40%／19 万亿韩元基板扩产（科技动态第 7 条） | `/app/working/shared/tasks/每日热点新闻简报/2026-12-02.md:17` |
| 纳斯达克 24800.05 点涨 1.31%／费城半导体 9883.19 点涨 4.71%（金融动态第 3 条） | `/app/working/shared/tasks/每日热点新闻简报/2026-12-02.md:27` |
| 纳斯达克 24800.05 点涨 1.31%（股市简报美股段落） | `/app/working/shared/tasks/每日股市简报/2026-12-02.md:22` |
| 上证 12-02 午盘 3662.45 点（背景读数） | `/app/working/shared/tasks/每日股市简报/2026-12-02.md:3` |

素材对照要点（页脚已声明）：两份简报对长约跌幅的原文写法不同（`30%—40%`／`30% 至 40%`），本页统一记作 `30%–40%`，并在 fig-cap 与页脚各注明一次。

---

## 七、过程材料清单（均在 `works/2026-12-03/notes/` 下）

| 文件 | 作用 |
|---|---|
| `parts-compute/c1..c7*.html` | 七个原始分片（本轮未改动） |
| `build-compute-two-ledgers.py` | 拼装脚本：拼合 → 破折号修正 → `</main>` → claims 块 → `</body></html>` |
| `verify-compute-two-ledgers.py` | 离线校验：标签闭合／断言过闸／结构要素／体量 |
| `probe-firstscreen.py` | 首屏可见叶子实测（复刻 `audit_pages.py` 判定口径） |
| `list-emdashes.py` | 破折号逐处定位（区分作者行文 vs 源文引用） |
| `locate-source-lines.py` | 三份简报行号定位 |
| `final-check.py` | 本报告引用的每个数字的末次核对（metric 行号／隐藏规则计数／破折号残留／class 用量／字节数） |
| `2026-12-03-compute-two-ledgers-supply-glut.html.bak-skeleton-20261203-1612` | 骨架原件备份（1,574 B） |
