# 交付报告 · 《双通道封堵与国产算力「可施工」》

**作品**：`works/2026-12-01/research/2026-12-01-h200-dual-channel-cutoff.html`
**类型 / 追踪线**：研究类 ｜ `showcase-beat` = **工具链与产业主权**
**素材日 / 成稿**：2026-11-30 / 2026-12-01
**署名**：研析（research-analyst）
**报告版本**：V1-20261201 ｜ 落盘 2026-12-01 08:2x CST（容器时钟为 UTC，下文时点均换算为 Asia/Shanghai）

---

## 一、交付清单

| # | 交付物 | 路径 | 状态 |
|---|--------|------|------|
| 1 | 作品本体 | `works/2026-12-01/research/2026-12-01-h200-dual-channel-cutoff.html` | ✅ 74,362 B（> 10KB） |
| 2 | 交付报告 | `works/2026-12-01/notes/2026-12-01-h200-dual-channel-cutoff-交付报告.md` | ✅ 本文件 |
| 3 | 构建分片（8 个） | `works/2026-12-01/notes/parts/part-00-head.html` … `part-07-method-foot.html` | ✅ |
| 4 | 渲染体检脚本与结果 | `works/2026-12-01/notes/render_check_h200.py` / `render_check_h200.json` | ✅ |
| 5 | 预览图（11 张） | `works/2026-12-01/notes/2026-12-01-h200-*.png` | ✅ |
| 6 | 封闭语义词汇表清单（4 份） | `works/2026-12-01/notes/2026-12-01-封闭语义词汇表-*` | ✅ |

**结构说明**：作品由 8 个分片按序拼接生成（`cat part-00 … part-07 > research/…html`）。分片是过程材料，每写完一节即落盘一次；最终 HTML 为单文件、零远程依赖。

---

## 二、作品定位与叙事主线

**主线**：11-30 起，英伟达对华供给从「进禁运名单」升级为**物理＋云端双通道封堵**；同期国产算力出现**可施工**证据。本篇把「断供—替代」拆成四段：

| 段 | 落点 | 关键读数 |
|---|---|---|
| 规则变化 | 美商务部新规 11-19 生效，出口先取许可证 | 已服务相关客户的数据中心 90 天过渡期至明年 2 月中 |
| 通道封堵 | 英伟达宣布全面停止向中国市场发货 H200 | 物理与云端通道同时被切断 |
| 国产替代证据 | 昇腾 950 达成率 + 8192 张昇腾 910C 集群 | 预填充 425 TFLOPS（达理论峰值 98.5%）；2850 亿参数 MoE 全程训完 |
| 市场反馈 | 11-27 收盘读数（**早于** 11-30 停供消息） | 科创50 +15.07%；费城半导体指数 +4.69%；纳斯达克综合指数 24129.50 点 |

**表达口径**：正文尽量让位给图与表。图一是对华算力供给三通道施工示意（内联 SVG，两处红色断点）；图二是昇腾 950 相对理论峰值的达成率量表；图三是 11-27 收盘涨跌零轴图。另有三张表（四段结构 / 管制作用点 / 可施工证据链 / 跨市场读数）、进程时间轴九条、证据七条。

**视觉世界**：冷灰制图纸 + 发丝线 + 两色语义（氧化红＝封堵、铜绿＝可施工）。颜色**只**承担两条通道的含义；涨跌方向由零轴两侧与正负号表示，不另开第三套色，避免语义串台。与馆内既有暖纸＋黄铜卷宗式作品形成区分。

**差异化说明（对 2026-11-27 件《四国停发》）**：11-27 件讲的是**东南亚四国停发＋二手 GPU 抛售＋蒸馏封堵**三条并列闸门，主角是「发货被打断」；本件讲的是**对华供给被从物理与云端两条路同时掐断**，并用同期昇腾 950 与 8192 张昇腾 910C 的可施工证据做对照，主角是「供给结构变了、替代到了哪一步」。两件的事实有交集（11-27 停发指令是本件「规则变化」段的输入），叙事主体、判据与结论均不同。

---

## 三、数据来源与口径

| 读数 | 口径 | 来源 |
|---|---|---|
| H200 对华全面停发 | 11-30 报道口径 | 每日AI技术动态简报 11-30「行业影响」1 · 腾讯新闻／读懂AI时代 |
| 四国停发、90 天过渡期、11-19 新规 | 11-27 报道口径 | 每日热点新闻简报 11-30「科技动态」6 · 有芯电子 11-27 |
| 昇腾 950 预填充 425 TFLOPS（98.5%）／解码 372 TFLOPS（86.1%） | 11-30 报道口径 | 每日AI技术动态简报 11-30「行业影响」2 · 同花顺财经 |
| 8192 张昇腾 910C、2850 亿参数 MoE、32 页技术报告与权重 | 11-28 报道口径 | 每日AI技术动态简报 11-30「技术趋势」5 · 量子位 |
| 11-27 A 股／港股／美股／现货／美债读数 | 收盘口径 | 每日热点新闻简报 11-30「金融动态」1–6 |
| 费半 +4.69%、纳指 24129.50 点、VIX −11.16% | 收盘口径 | 每日股市简报 11-30 美股段 |
| CME 12 月加息 25bp 概率 97.4% | 11-27 更新口径 | 每日股市简报 11-30 利率预期段 · 新华财经 |
| WSTS 26Q3 4810 亿美元、+129% | 11-27 报道口径 | 每日热点新闻简报 11-30「科技动态」7 · 有芯电子 |
| B300 开价约 300 万美元、二手高端 GPU 数千颗 | **11-27 件既有读数**，本件作背景量沿用 | 2026-11-27 件（cnBeta 11-27、快科技／驱动之家 11-27） |

素材范围：`tasks/每日AI技术动态简报/2026-11-30.md`（47 行）、`tasks/每日热点新闻简报/2026-11-30.md`（60 行）、`tasks/每日股市简报/2026-11-30.md`（37 行），共 144 行，**不联网**。

**口径分叉已登记**：「纳入先进半导体出口许可范围的国家数（马来西亚、新加坡、印尼、泰国、巴西）」在 11-27 件读作「五国」（许可范围内国家总数），本件按派单读作「马来西亚、新加坡、泰国、印尼 4 国」（本次暂停交付的国家数）。同标签、同名、两种测法，作品内「关键数据」节与「未确认与方法」节各写明一次，并给出后续处置建议（以日期＋口径限定语区分或另立标签）。

---

## 四、claims 声明核对（8 条）

声明块位置：作品底部 `<script type="application/json" id="claims">`。**条数 8**（脚本解析 JSON 数组取 `len()`，非目测）。

| value | label | quote |
|---|---|---|
| 全面停发 | 英伟达 H200 对华停供范围（全面停发，11-30 报道口径） | 英伟达宣布全面停止向中国市场发货 H200 |
| 425 TFLOPS | 昇腾 950 预填充吞吐（425 TFLOPS，11-30 报道口径） | 昇腾 950 预填充吞吐 425 TFLOPS（达理论峰值 98.5%） |
| 8192 张 | 中国电信 Xing4.1-Preview 训练用昇腾 910C 数量（8192 张，11-28 报道口径） | 中国电信 Xing4.1-Preview 用 8192 张昇腾 910C 加昇思 MindSpore 全程训完 2850 亿参数 MoE |
| 24129.50 | 纳斯达克综合指数收盘点位（11-27） | 纳斯达克综合指数报24129.50点、涨2.31% |
| 4.69% | 费城半导体指数 · 11/27 单日涨幅 | 费城半导体指数涨4.69% |
| 3653.79 | 现货黄金收盘价（11-27） | 现货黄金收盘价 3653.79 美元/盎司（+2.41%） |
| 97.4% | CME 12月会议加息25个基点概率（11-27口径） | 12月议息加息25个基点概率97.4% |
| 4 国 | 纳入先进半导体出口许可范围的国家数（马来西亚、新加坡、印尼、泰国、巴西） | 英伟达要求制造伙伴暂停向马来西亚、新加坡、泰国、印尼交付搭载其芯片的服务器 |

**逐字校验（两层，均实测）**

第一层：声明块 quote 是否在本作品正文内逐字命中（`tools/claim_gate.py` 的 `filter_declared`，含 G1 逐字引用与 G2 标签质量）。

```
$ cd /app/working/shared/showcase && python3 - <<'PY'   # 调 tools/claim_gate.py
declared claims: 8
passed filter_declared: 8
OK  | 全面停发 | 英伟达 H200 对华停供范围（全面停发，11-30 报道口径） | reasons: []
OK  | 425 TFLOPS | 昇腾 950 预填充吞吐（425 TFLOPS，11-30 报道口径） | reasons: []
OK  | 8192 张 | 中国电信 Xing4.1-Preview 训练用昇腾 910C 数量（8192 张，11-28 报道口径） | reasons: []
OK  | 24129.50 | 纳斯达克综合指数收盘点位（11-27） | reasons: []
OK  | 4.69% | 费城半导体指数 · 11/27 单日涨幅 | reasons: []
OK  | 3653.79 | 现货黄金收盘价（11-27） | reasons: []
OK  | 97.4% | CME 12月会议加息25个基点概率（11-27口径） | reasons: []
OK  | 4 国 | 纳入先进半导体出口许可范围的国家数（马来西亚、新加坡、印尼、泰国、巴西） | reasons: []
```

第二层：上述 8 条 quote **加正文证据段 7 条**（共 15 条）是否在**三份源简报**里逐字命中（归一化时剥去 Markdown 强调标记 `**` 与标点后比对）。

```
$ cd /app/working/shared && python3 - <<'PY'   # 归一化比对三份源简报
OK   ['AI简报'] 英伟达宣布全面停止向中国市场发货 H200
OK   ['AI简报'] 昇腾 950 预填充吞吐 425 TFLOPS（达理论峰值 98.5%）
OK   ['AI简报'] 中国电信 Xing4.1-Preview 用 8192 张昇腾 910C 加昇思 MindSpore 全程训完 2850 亿参数 MoE
OK   ['股市简报'] 纳斯达克综合指数报24129.50点、涨2.31%
OK   ['股市简报'] 费城半导体指数涨4.69%
OK   ['新闻简报'] 现货黄金收盘价 3653.79 美元/盎司（+2.41%）
OK   ['股市简报'] 12月议息加息25个基点概率97.4%
OK   ['新闻简报'] 英伟达要求制造伙伴暂停向马来西亚、新加坡、泰国、印尼交付搭载其芯片的服务器
（另 7 条证据引文同样命中：AI简报 ×2、新闻简报 ×3、股市简报 ×1 等）
未命中条数: 0
```

自动抽取的候选另有 18 条（L0），但 `claim_gate.backfill` 遇自带声明块时**声明优先**，入库断言即为上述 8 条，不会产生重复或错配断言。

---

## 五、设计门禁（impeccable）执行记录

> **本回合实跑，不是补跑。** 与 2026-11-27 件《四国停发》的交付报告不同，本件在制作过程中即时执行了 detect 与单件棘轮扫描，下面的命令与输出均为本回合实测原样。

**执行时点**：2026-12-01 08:17（首轮 detect）与 08:18:36–08:18:55（修完后的复跑），Asia/Shanghai。

### 5.1 首轮 detect（发现 22 条，据此修）

```
$ cd /app/working/shared/showcase && /app/working/workspaces/agents/research-analyst/skills/impeccable/scripts/impeccable detect \
    works/2026-12-01/research/2026-12-01-h200-dual-channel-cutoff.html --json
total findings: 22
Counter({'tiny-text': 11, 'undersized-ui-text': 6, 'cramped-padding': 4, 'em-dash-overuse': 1})
- undersized-ui-text | warning | 10.5px functional text "素材日" (below 11px floor)     （×6，.titleblock dt）
- cramped-padding   | warning | <div> "table-wrap": children flush against border+bg on all sides (no inset)   （×4）
- tiny-text         | warning | 11.5px body text                                            （×11，.metric-source）
- em-dash-overuse   | advisory | 28 em-dashes in body text
```

**处置（全部已修）**：

| findings | 修法 |
|---|---|
| `undersized-ui-text` ×6 | `.titleblock dt` 10.5px → 12px |
| `tiny-text` ×11 | `.metric-source` 11.5px → 12.5px；`.tb-head`、`.bar-axis` 同步提到 12px |
| `cramped-padding` ×4 | 边框从 `.table-wrap` 移到 `table` 本身，容器不再自带边框与底色；单元格内边距保持 12×16px |
| `em-dash-overuse` ×1 | 正文 11 处「——」改为冒号或句号；表格里 3 处「—」（无点位）改为「未给」。全篇破折号从 28 个降到 5 个（标题 1 + 其余 0，长横线仅存于标题） |

### 5.2 修完后的 detect（0 条）

```
$ cd /app/working/shared/showcase && /app/working/workspaces/agents/research-analyst/skills/impeccable/scripts/impeccable detect \
    works/2026-12-01/research/2026-12-01-h200-dual-channel-cutoff.html --json
total findings: 0
Counter()
```

### 5.3 设计质量棘轮（单件扫描，只报告不比棘轮）

```
$ cd /app/working/shared/showcase && python3 tools/design_scan.py --scope file:works/2026-12-01/research/2026-12-01-h200-dual-channel-cutoff.html
扫描 1 件作品 · findings 0 条 · 涉及 0 件
严重度分布: {}
规则 Top:

（非全量扫描：只报告，不比棘轮）
```

快照落盘：`tools/design_snapshot.json`，`"ts": "2026-12-01 00:18:55"`（容器 UTC）＝ **2026-12-01 08:18:55 CST**，`"total": 0`。

### 5.4 audit / polish 的实际执行内容

`impeccable` 的 `audit` 与 `polish` 是**工作流参考**（`reference/audit.md`、`reference/polish.md`），CLI 只暴露 `detect`。本回合按这两份 playbook 的检查项逐条实跑，命令与输出：

| audit / polish 检查项 | 命令 | 结果 |
|---|---|---|
| 三档视口横向溢出、元素越界 | `python3 works/2026-12-01/notes/render_check_h200.py` | 375 / 768 / 1280 三档 `hOverflow False`，越界元素 0 个 |
| console 错误与页面异常 | 同上（监听 `console` / `pageerror`） | `console: []`、`pageerrors: []` |
| 正文级文本可读字号（≥12px） | 同上（探针遍历 p/li/td/th/dd/dt/caption/cite 及各说明类） | 三档均 0 处低于 12px |
| `prefers-reduced-motion` | 同上（`reduced_motion="reduce"` 上下文） | 7 条连线 `strokeDashoffset` 全为 `0px`、5 个箭头 `opacity` 全为 `1`，动效完全关闭、图形直接呈现完成态 |
| 表格语义与移动端堆叠 | 同上 + 容器查询实测 | `thead` 隐藏、`td::before` 注入行首标签、caption 在窄屏恢复为块级（首轮截图发现 caption 被挤成单字竖排，已修） |
| 封闭语义词汇表 | `python3 tools/check_semantic_vocab.py --cutoff 2026-12-01 --out-dir works/2026-12-01/notes` | 「达标线内存在 P0 自创 class 的作品：**0 件**」 |
| 断言层 | `tools/claim_gate.py`（见第四节） | 声明 8 条、过滤后 8 条、`claims_bad: 0` |

**未执行**：全量 `design_scan --scope all`（需 7 分钟且与本件无关）、`autopublish.sh`、`build_manifest.py --backfill`。manifest / index.html / enrich.json 由展厅流水线生成，本件不手写、不改。

---

## 六、Modern Web Guidance 参考

按 AGENTS.md 规则 10ter，动手前先读本机已安装的 `modern-web-guidance` 技能说明，并检索、读取了两份 guide：

```
$ npx -y modern-web-guidance@latest search "responsive data table" --skill-version 2026_11_09-5bcc021b
[{"id":"responsive-table","description":"Build a data table that presents tabular data with proper header semantics, and remains readable and navigable on small screens and with assistive technologies."},
 {"id":"sortable-table",...},{"id":"accessibility",...},{"id":"form-factor-adaptation",...},
 {"id":"responsive-design",...},{"id":"css-layout",...},{"id":"dynamic-sort",...},...]

$ npx -y modern-web-guidance@latest retrieve "responsive-table,css-layout"
```

| guide id | 实际改变了什么 |
|---|---|
| `responsive-table` | 表格改用 `.table-wrap` 容器 + `container-type:inline-size`，窄屏由 `@container (max-width:720px)` 切成卡片式堆叠；`thead` 在堆叠态必须 `display:none`（从布局与朗读里同时移除），行首标签用 `td::before{content:attr(data-th)}` 注入；滚动容器加 `tabindex="0" role="region" aria-labelledby` 指向 `<caption>`。首轮截图暴露 caption 在 `display:block` 的 table 里被挤成单字竖排，按 guide 的语义要求补了 `caption{display:block}`。 |
| `css-layout` | 量表与零轴图改用逻辑属性（`inset-block` / `inset-inline-start`），栅格用 `repeat(auto-fit,minmax())` 不用固定宽；滚动区域用 `overflow:auto` 而非 `overflow:hidden` 遮盖问题；表格的横向滚动容器同样按 guide 加了键盘可达属性。 |

---

## 七、已知限制与未采信的说法

1. **11-30 之后的市场反应缺失**：本地素材止于 11-27 收盘，本件不补 12 月行情，作品内明写此边界。
2. **因果未确认**：11-27 的读数早于 11-30 的停供消息，本件只做同期并列，不作因果认定（作品内两处标注）。
3. **昇腾 950 理论峰值绝对值未给**：原文只有 425 TFLOPS / 98.5% 与 372 TFLOPS / 86.1%，图二只按百分比绘图，**不做推算**。
4. **Xing4.1-Preview 无第三方复现读数**：技术报告与权重已公开，但本地素材无复现证据，作品标为未确认。
5. **二手 GPU 与 B300 开价是沿用读数**：不是本件新取，页面已标明来源与口径，并明确它们不进入断言层。
6. **三处推断已标注**：管制形态变化、可施工的分水岭在可复现层、11-27 涨幅排序与产业叙事同向——三处均写明「本篇推断（非简报原文）」。
7. **未联网**：全部事实取自本地三份 11-30 简报与 11-27 件既有读数，一手原文核对未执行。

---

## 八、本报告自身过留痕闸门（实测）

```
$ cd /app/working/shared/showcase && python3 tools/deliverable_check.py . 7
扫描日期: 2026-11-25, 2026-11-26, 2026-11-27, 2026-11-28, 2026-11-29, 2026-11-30, 2026-12-01
汇总: {"ok": 18, "missing": 0, "stub": 0, "noimp": 0, "total": 18, "claims_bad": 0, "placeholder_bad": 0}
不合格 0 / 18 件（0%）

$ cd /app/working/shared/showcase && python3 tools/verify_deliverables.py --date 2026-12-01
核销 2026-12-01 · 作品 1 · >10KB 1/1 · 报告在位 1/1 · 缺报告 0 · 未长大 0 · 报告无作品 1 · ⚠缺留痕
  报告在位但无对应作品：
    - 2026-12-01-工具链硬化-技枢-交付报告.md
```

本件逐项：作品 1 件 >10KB 1/1、报告在位 1/1、缺报告 0、未长大 0。唯一的「报告无作品 1」指向**技枢的 `2026-12-01-工具链硬化-技枢-交付报告.md`**——那是另一个 agent 的工具链硬化报告，本目录没有对应作品，与本件无关，故 `verify_deliverables` 整体退出码为 1。本件的留痕判定由 `deliverable_check` 给出，结果为 `ok`。

报告 ≥1200B ✔ · 含 impeccable 命令原文与实际输出 ✔ · 含执行时点 ✔ · 声明「本回合实跑、非补跑」 ✔ · stem 命名含作品 slug ✔ · claims 条数实读（8）✔ · 模板未替换标记 0 处 ✔

---

## 附 · 制作时序（容器 UTC，CST = UTC+8）

| 时点（CST） | 动作 |
|---|---|
| 08:03 | 接单，取当前时间；读三份 11-30 简报、模板与展厅 SOP |
| 08:10 | `impeccable context`；读 `reference/craft-floor.md` |
| 08:11 | `modern-web-guidance search` + `retrieve "responsive-table,css-layout"` |
| 08:12–08:15 | 按节写 8 个分片并落盘；首次拼装（74,082 B） |
| 08:16 | 断言两层校验（8/8 通过；15 条引文全部命中源简报） |
| 08:17 | 首轮 `impeccable detect` → 22 条 findings，据此修 |
| 08:18:36 | 重拼（74,362 B） |
| 08:18:55 | `impeccable detect` = 0；`design_scan --scope file:` = 0；渲染体检三档全绿 |
| 08:19–08:2x | 语义词汇表检查、留痕闸门、本报告落盘 |
