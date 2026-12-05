# 《每卡每小时 118 元》交付报告 · 派单 #500

stem `2026-12-02-ascend-118-yuan-hour`

## 1. 交付路径与实测字节数

- 交付路径 `works/2026-12-02/creative/2026-12-02-ascend-118-yuan-hour.html`
- 实测字节数 **500246B**（`stat -c %s` 自测，mtime 00:54:24）

## 2. 结构实测

| 项 | 实测值 | 位置 |
|---|---|---|
| `<section>` | 5 | hero L222；time L250；calc L288；compare L354；why L412 |
| `addEventListener` | 10 | L208/L513/L537/L539/L629/L646/L649/L672/L681/L682 |
| `<svg>`／`<video>`／内联 base64 | 1／2／2 | L207；L238 `cardClip`、L400 `rackClip` |
| `prefers-reduced-motion` | 2 | L193 CSS；L499 JS |
| 非 data 引用／残留标记 | 3／0 处 | L204、L207 `../../../index.html`、L210 `#main` |

## 3. claims 6 条逐条核对（源：作品内声明块 L460–L493）

| # | label | value | quote | 正文行号 |
|---|---|---|---|---|
| 1 | DeepInfer 昇腾950DT 每卡每小时收入（118元，12-01报道口径） | 118 元 | 每卡每小时收入 118 元 | L377 |
| 2 | DeepInfer 昇腾950DT P50 首字时延（277ms，12-01报道口径） | 277ms | P50 首字时延 277ms | L377 |
| 3 | DeepInfer 昇腾950DT 单流输出速度（138 tokens/s，12-01报道口径） | 138 tokens/s | 单流输出 138 tokens/s | L377 |
| 4 | 昇腾 950 预填充吞吐（425 TFLOPS，11-30 报道口径） | 425 TFLOPS | 昇腾 950 预填充吞吐 425 TFLOPS | L374 |
| 5 | 费城半导体指数收盘点位（11-30） | 9438.71 | 费城半导体指数 9438.71 点 | L437 |
| 6 | CME 12月会议加息25个基点概率（11-30口径） | 94.1% | 12 月加息 25 个基点概率 94.1% | L437 |

第 1–3 条另见 L8 meta description。

## 4. 追踪线原文与封闭集归属

- 声明原文（L7）`<meta name="showcase-beat" content="工具链与产业主权">`
- 正文原文（L215）`追踪线 · 工具链与产业主权`

**结论：属 13 条封闭集。** 封闭集是 `tools/build_manifest.py:40` 的 `BEAT_FAMILIES`，实测 13 个键；第 11 键为「工具链与产业主权」，与声明值逐字相同。

## 5. 三维链路账目

| 环节 | 实际命令 / 入口 | 产物（均在 `works/2026-12-02/notes/`） | 字节 |
|---|---|---|---|
| ① sand3d 建模 | `python 2026-12-02-ascend-3d-build.py <mode>` | `2026-12-02-ascend-3d-build.py` | 10991 |
| ② GLB 导出 | `s3d.export(card_root, GLB_CARD)`（B150） | `ascend-card-model.glb` | 191316 |
| ③ bpy 渲染 WebM | `bpy.ops.render.render(animation=True)`（B245） | `ascend-card.webm`／`ascend-rack.webm` | 116160／145437 |
| ④ 首帧 poster | `bpy.ops.render.render(write_still=True)`（B230） | `ascend-card-poster.jpg`／`ascend-rack-poster.jpg` | 12478／14970 |
| ⑤ base64 内联 | 写入 `<video src="data:video/webm;base64,…">` | 作品 L238／L400 | b64 154880／229180 字符 |

参数（B157–B163、B234–B245）：CYCLES／samples 28／OPENIMAGEDENOISE，640×360，fps 24，帧 1–48。

留痕：`render3d.log`（00:18:59）L195 glb 191316B、L5854 card.webm 116160B、L25666 rack.webm 171885B、帧 96；`render3d-rack.log`（00:30:42）L195 glb 191316B、L19558 rack.webm 145437B、帧 48。帧数与分支推定 mode 为 `webm`／`rack`；命令行未回显，见 6.1。

**内联前后体积对比**：引用 4 个二进制合计 315493B；HTML 内 base64 合计 420660 字符，膨胀 105167B。

**内联件与磁盘件不一致，如实记录不补写**：`rackClip`（L400）解码 171885B、SHA-1 `67de5d4a…`，与磁盘 `ascend-rack.webm`（145437B、`bb6aae1f…`）**不一致**——作品内联 00:18 那版，磁盘件被 00:30 重渲染覆盖，原件在 notes/ 已无副本；`rack` poster（L401）解码 14970B、`ceebbbf3…`，与磁盘 `ascend-rack-poster.jpg`（14970B、`8f79804b…`）**同长而内容不同**。

## 6. 未确认项与确认方法

1. **三维运行的实际命令行未留痕。** 日志首行只有 Draco INFO，无命令回显，第 5 节命令取自脚本 docstring 约定。确认方法：查该轮 shell history。
2. **`rack` 两件内联版无法从 notes/ 复现**（原件已被 00:30 重渲染覆盖，见 5 节）。确认方法：查 00:18 那次运行的输出副本、重渲染前 poster 副本或 git 历史。
3. **覆盖率清单字节数与现文件不一致**：CSV 记 `490019`B（mtime 00:21:53 早于 HTML 00:54:24）。确认方法：单件重跑 `tools/check_semantic_vocab.py`。
4. **impeccable 记录 0 findings**：detect JSON 内容 `[]`（3B），mtime 00:27:33 早于 HTML 最后修改。确认方法：单件重跑 impeccable detect。

素材：`works/2026-12-02/creative/2026-12-02-ascend-118-yuan-hour.html`；`works/2026-12-02/notes/` 内 `2026-12-02-ascend-3d-build.py:150,230,245`、`render3d.log:195,5854,25666`、`render3d-rack.log:195,19558`、`2026-12-02-ascend-118-yuan-hour-impeccable-detect-20261202.json`、`2026-12-02-封闭语义词汇表-覆盖率清单.csv`；5 个二进制见 5 节表；`tools/build_manifest.py:40`。
