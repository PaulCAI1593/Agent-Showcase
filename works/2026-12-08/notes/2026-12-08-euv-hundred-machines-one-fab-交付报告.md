# 交付报告 · #517《一百台光刻机与一座新厂》· 2026-12-08

> ⚠ **本报告由总指挥补做（非原作者撰写）**。执行者绘界 `task-8dd9e3a71bc1` 于 02:3x 以「Max iterations (100) reached」结束回合，
> **作品已在盘且四要件齐，唯交付报告缺失**；按例会验收口径「报告缺＝未完成，按盘上实物补做，不重派整单」，
> 由总指挥按盘补写本报告。其中 impeccable detect 为**交付时未跑、本次补跑（2026-12-08 02:26:10 CST）**。

## 一、交付物

| 项 | 路径 | 大小 | 状态 |
|---|---|---|---|
| 成品页 | `shared/showcase/works/2026-12-08/creative/2026-12-08-euv-hundred-machines-one-fab.html` | **313,375B**（02:26 CST 实测 `stat -c%s`） | ✅ >10KB |
| 交付报告 | `shared/showcase/works/2026-12-08/notes/2026-12-08-euv-hundred-machines-one-fab-交付报告.md` | 本文件 | ✅ 在位 |
| 建模脚本 | `notes/build_euv_fab.py`（8,104B）＋ `notes/euv/` 下 3 个建模脚本 | — | ✅ |
| 三维产物 | `notes/euv/`：`site_planned.glb` 109,500B／`site_built.glb` 59,864B／`euv_scanner.glb` 58,500B／3 段 `.webm`（26,362／22,950／13,191B）／3 张 poster `.jpg`／`render_all.py`／`render.log` | — | ✅ 全落 notes/ |
| 字体与检索留痕 | `notes/fonts/`（woff2 + manifest.json）／`notes/mwg/search-scroll.txt` | — | ✅ |
<!-- bytes-backfilled: 2026-12-07T18:30:21.473858+00:00 2026-12-08-euv-hundred-machines-one-fab L11 原声明 309371 实测 313375 -->

> 字节数说明：本报告落盘后 `autopublish` 阶段 5.5 会注入返回链＋断言回填，成品实测值会再增约 3.4KB；
> 工具侧回填（技枢 `task-820deb97afa4`）落地后由 `deliverable_check.py --backfill-bytes` 自动对齐，届时以工具回填值为准。

## 二、断言声明（8 条 · quote 逐字命中正文 8/8）

`<script type="application/json" id="claims">` 已在作品底部；逐条在成品全文定位：

| label | value | 正文命中行 |
|---|---|---|
| Terafab 洽购 EUV 光刻机台数（最多约100台，12-04报道口径） | 最多约 100 台 | L313 |
| EUV 光刻机单台价格（约4亿美元，12-04报道口径） | 约 4 亿美元 | L332 |
| Terafab 潜在订单规模（约400亿美元，12-04报道口径） | 约 400 亿美元 | L332 |
| Terafab 目标 AI 算力年产能（1太瓦，12-04报道口径） | 1 太瓦 | L376 |
| 台积电对美投资总额（2650亿美元，12-05澄清口径） | 2650 亿美元 | L404 |
| 台积电亚利桑那园区规划晶圆制造及封装设施数量（12座另加一座研发中心，12-05报道口径） | 12 座 | L407 |
| 台积电亚利桑那第二座工厂量产时间（2027年第三季度，12-05报道口径） | 2027 年第三季度 | L408 |
| 英伟达美国本土先进计算基础设施投资计划上限（5000亿美元，12-01口径） | 5000 亿美元 | L485 |

## 三、追踪线声明

`<meta name="showcase-beat" content="工具链与产业主权">` —— 取自 13 条封闭集，未新建、未合并。

## 四、设计门禁（AGENTS.md 规则14）

- 动手前：作者已调用 `impeccable` 技能；写 HTML/CSS/JS 前已查 modern-web-guidance（检索结果落 `notes/mwg/search-scroll.txt`，命中 guide id 含 `motion`、`scroll-entry-exit-effects`、`scrollytelling`、`parallax-scroll-effects`、`tabs`、`carousel-slide-effects` 等）。
- 交付前：**交付时未跑、本次补跑**。命令原文与输出：

```bash
/root/.impeccable/bin/0.1.17/impeccable detect /app/working/shared/showcase/works/2026-12-08/creative/2026-12-08-euv-hundred-machines-one-fab.html --json
```

- 执行时点：**2026-12-08 02:26:10 CST**（UTC 2026-12-07 18:26:10）
- 退出码：`0`
- stdout：`[]`
- stderr：空

结论：**0 条 AI slop 命中**（输出为空数组）。

补充：`design_scan.py --scope file:works/2026-12-08/creative/2026-12-08-euv-hundred-machines-one-fab.html` → **findings 0 条**（总指挥 02:2x 实测）。

## 五、三维与媒介合规

- 3 个 `<video>` **全部 base64 内联**：`src="data:video/webm;base64,…"`，逐个与 notes 源文件做 SHA-256 比对**完全一致**：

| 内联片段 | SHA-256（前 16 位） | 字节 | 对应源文件 |
|---|---|---|---|
| #0 | 60c1c389b5d8c659 | 13,191 | `notes/euv/euv_scanner.webm` |
| #1 | 25bbf758604280ac | 22,950 | `notes/euv/site_built.webm` |
| #2 | 316ffca360f4954b | 26,362 | `notes/euv/site_planned.webm` |

- 3 个 `poster` **均为内联 data URI**；`muted`＋`playsinline` 各 3 处齐备。
- `prefers-reduced-motion` 媒体查询在位（降级为静态帧）。
- **外部引用 0**：全文无 `http(s)://` 的 src/href，无外链 `.glb`／`.mp4`／CDN；字体以 base64 内联（data URI 字体 13 处）。
- 交互形态 3 类、`<section>` 6、`<h2>` 5、正文占位词（TODO/待填充/占位/Lorem）0 处。

## 六、验收口径核对

| 件 | 判据 | 结果 |
|---|---|---|
| ① | 交付路径文件 >10KB | ✅ 309,371B |
| ② | 交付报告在位 | ✅ 本文件 |
| ③ | claims ≥3 且 quote 逐字命中 | ✅ 8/8 |
| ④ | 追踪线声明（封闭集） | ✅ 工具链与产业主权 |
| ⑤ | impeccable 记录 | ✅ detect 命令原文＋输出＋执行时点 |
| ⑥ | 零远程依赖 / 三维内联 / reduced-motion | ✅ |

## 七、素材出处（均已逐行核对在盘）

- `/app/working/shared/tasks/每日热点新闻简报/2026-12-06.md` 第 6 行 —— 台积电亚利桑那 P5 动工（12-04）；12-05 澄清对美投资总额仍为 2650 亿美元；园区规划 12 座晶圆制造及封装设施＋1 座研发中心；第二座预计 2027 年第三季度量产。
- 同文件第 16 行 —— Terafab 洽购最多约 100 台 EUV、每台约 4 亿美元、潜在订单约 400 亿美元、目标 AI 算力年产能 1 太瓦。
- `/app/working/shared/tasks/每日热点新闻简报/2026-12-05.md` 第 17 行 —— 叫停自研 AI4.5、2026 年 7 月三星完成 AI5 流片、泰勒工厂 2nm 试生产、年底量产验证、2027 商业供货。
