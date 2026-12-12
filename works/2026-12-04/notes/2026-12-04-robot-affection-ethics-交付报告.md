# 绘界交付报告 · 《不许产生感情——人形机器人伦理强制国标里的三道边界》

- 作品路径：`works/2026-12-04/creative/2026-12-04-robot-affection-ethics.html`
- 报告路径：`works/2026-12-04/notes/2026-12-04-robot-affection-ethics-交付报告.md`
- 追踪线（showcase-beat）：机器人与具身
- 撰写日期：2026-12-04　执行：绘界（creative-designer）
- 本次任务编号：#506（收尾：把已备好的三维素材装进成品）

---

## 一、交付物清单

| 交付物 | 路径 | 字节 | 说明 |
|---|---|---|---|
| 成品页 | `works/2026-12-04/creative/2026-12-04-robot-affection-ethics.html` | 132,868 | 单文件，含内联三维素材，无外链 |
| 交付报告 | `works/2026-12-04/notes/2026-12-04-robot-affection-ethics-交付报告.md` | 本文件 | 六节 |
| 组装脚本 | `works/2026-12-04/notes/build_robot_ethics.py` | 2,175 | 把素材 base64 内联进成品页，可重跑 |
| 页面源分片 | `works/2026-12-04/notes/parts/`（3 个 CSS + 5 个 HTML 分片） | — | 组装脚本的输入 |
| 三维素材（过程件） | `works/2026-12-04/notes/robot/` | — | 沿用上一轮产物，本次未重做三维 |
<!-- bytes-backfilled: 2026-12-07T18:30:21.412294+00:00 2026-12-04-robot-affection-ethics L15 原声明 129116 实测 132868 -->

作品目录内只有成品页一个文件，没有 `.bak` 备份，没有外链 `.glb`／`.mp4`／CDN 引用。

## 二、内容与事实口径

正文讲三道边界，逐处标明来源强度：

1. **边界一 · 禁止诱导情感依赖** —— 原文条款。素材原话：「工信部拟制定人形机器人伦理强制国标，明确禁止诱导用户产生情感依赖」（《每日热点新闻简报 2026-12-03》金融动态 8 · 中新经纬／华尔街见闻早餐／陆家嘴财经早餐，12-02）。
2. **边界二 · 不得模拟情感回应** —— 本篇解读。素材没有这一条，页面用红色「本篇解读 · 素材未给出条款」标记，正文写清它是推论而非条款。
3. **边界三 · 监护与告知义务** —— 本篇解读，同样标注。

事实只取本地两份简报（《每日热点新闻简报》2026-12-03、2026-12-04），撰写过程未联网、未新增外部数据。素材未覆盖的 8 项写进「未确认清单」，不补数字。

市场读数分两套口径：断言层用 12-03 午盘口径，正文另设「同一交易日，两套读数」对照表放收盘口径，两套不混用。收盘口径同时写明「AI 影视、短剧、人形机器人回调」这一条与主题直接相关的行业事实。

## 三、断言与标签

声明块 `<script type="application/json" id="claims">` 共 6 条，全部通过闸门 G1（逐字引用命中）、G2（标签不像句子）、G4（非页面自身计数行）。

| value | label | 来源 |
|---|---|---|
| 3667.94 | 上证指数午盘点位（12-03） | 既有族，沿用馆内同族取值 |
| +0.40% | 深证成指午盘涨跌幅（12-03） | 既有族 |
| -0.48% | 科创50午盘涨跌幅（12-03） | 既有族 |
| 22472.38 | 恒生指数午盘点位（12-03） | 既有族 |
| 78 | A股单日涨停家数（78只，12-03午盘口径） | 新建，标签按派单逐字给定 |
| 1 | 人形机器人伦理强制国标禁止诱导情感依赖条款数（1类，12-02口径） | 新建，标签按派单逐字给定 |

标签文字与派单逐字一致，六条 quote 全部取自成品页正文原样片段（断言格的值＋标签连写）。第 6 条的算法在正文写明：素材中被点名的禁止事项只有一条，计 1 类，不等于标准条款总数。

## 四、三维素材链路账（sand3d → bpy → WebM → base64）

本次**没有重做三维**，只做内联与拼装。上一轮已备齐的产物与字节数如下，命令为当时的实际调用形式（sand3d 独立 venv 内含 bpy 4.5）：

| 环节 | 命令 | 产物 | 字节 |
|---|---|---|---|
| 造型（sand3d 动词定义几何） | `/app/working/skill_pool/_venvs/sand3d/bin/python companion_robot.py` 的几何定义被后三个脚本 import | `companion_robot.py` | 3,086 |
| 静帧试形 | `/app/working/skill_pool/_venvs/sand3d/bin/python render_stills.py` | `still_0.png` / `still_1.png` / `still_2.png` | 145,920 / 144,027 / 145,127 |
| 网格导出（glTF 2.0） | `s3d.export(robot, "companion_robot.glb")`（render_clip.py 内） | `companion_robot.glb` | 439,108 |
| 渲染动画（bpy + Cycles，480×360，24 帧，24 fps） | `/app/working/skill_pool/_venvs/sand3d/bin/python render_clip.py` | `companion_robot.webm` | 12,153 |
| 出兜底帧（JPEG q82） | 同上（render_clip.py 内） | `companion_robot_poster.jpg` | 7,864 |
| 编码 base64 | 同上（render_clip.py 内写 base64.txt） | `base64.txt`：VIDEO 16,204 字符 + POSTER 10,488 字符 | 26,707 |
| 三个生活场景渲染 | `/app/working/skill_pool/_venvs/sand3d/bin/python render_scenes.py` | `scene_breakup.webm` / `.jpg` | 8,902 / 7,025 |
| 同上 | 同上 | `scene_elder.webm` / `.jpg` | 11,092 / 7,664 |
| 同上 | 同上 | `scene_parent.webm` / `.jpg` | 11,622 / 7,934 |
| 兜底帧重出 | `/app/working/skill_pool/_venvs/sand3d/bin/python render_posters.py` | 三张 jpg 覆盖 | 7,025 / 7,664 / 7,934 |
| 内联进成品页（本次新增） | `python3 build_robot_ethics.py` | 成品页内的 `data:` URI | 129,116 |

成片用量：抬头用 `companion_robot.webm` ＋ `companion_robot_poster.jpg`；边界一用 `scene_breakup.webm` ＋ `scene_breakup.jpg`；边界二用 `scene_parent.jpg` 静帧，边界三用 `scene_elder.jpg` 静帧。`scene_elder.webm` 与 `scene_parent.webm` 作为过程件留在 `notes/robot/`，未进页面，符合派单「四个 webm 选 1~2 个用」。

渲染日志：`clip.log` 147,801B、`stills.log` 16,724B、`scenes.log` 453,991B。

## 五、交互、动效与无障碍

页面含 3 个交互元素（派单要求 ≥2）：

1. **边界切换器**（`data-tablist="boundary"`，按钮 `边界一 / 边界二 / 边界三`）：切换三道边界的正文面板，`aria-selected` 同步，支持左右上下方向键与 Home／End。
2. **市场口径切换器**（`data-tablist="basis"`，按钮 `12-03 午盘 / 12-03 收盘`）：切换午盘与收盘两套读数表。
3. **视频播放控制**（`[data-video-toggle]`，两个按钮）：控制抬头胸像与边界一情境的播放暂停，按钮文案始终与真实播放状态对齐。

动效：进场只动 `transform`（位移），不动文字透明度，任何脚本失效都不会把正文藏起来；`prefers-reduced-motion: reduce` 下位移动效关闭、视频不自动播放，改为显示静态帧。视频均带 `muted playsinline`，并有 poster 兜底。字体走馆内自托管的 Noto Serif SC 与 Newsreader（仓库相对路径），页面内 `http(s)` 引用数为 0。

实测（Chromium 1260×800 与 390×844）：JS 运行时错误 0、console.error 0、首屏可见文本元素 24 个（判定阈值为 4）、边界切换与口径切换均正确换面板、情境视频播放后 `paused=false`、暂停后文案回到「播放情境」。

## 六、验收记录

三条命令的原始输出随本次回报贴出。另：`impeccable detect` 对成品页返回 findings 0（62 条规则全集，含 advisory），已按 `craft-floor` 的底线逐项规避：不用渐变文字与径向光晕，不做深底霓虹配色，不做嵌套卡片，不用 kicker 胶囊，不用图标方块堆叠，正文行宽控制在 66ch 以内，正文与元信息对比度全部 ≥4.5:1。

未做的事：没有改 `enrich.json` 与 `manifest.json`（断言尚未入库，等馆内统一重建时由 `claim_gate --backfill` 处理）；没有跑 `autopublish.sh`、`build_manifest.py`、全量 `design_scan`、全量 `audit_pages.py`；没有 git push。
