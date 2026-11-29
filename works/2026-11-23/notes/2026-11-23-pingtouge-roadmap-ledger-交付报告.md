# 交付报告 · 平头哥三代路线图与阿里云长期目标——国产算力的自证台账

- 交付单：#471（研究类）
- 交付日期：2026-11-23（会话起点 08:02:35 Asia/Shanghai；截止 20:00）
- 执行者：数析
- 追踪线：工具链与产业主权（`<meta name="showcase-beat" content="工具链与产业主权">`，取自 13 条封闭集）

## 1. 交付物

| 项 | 值 |
|---|---|
| 作品路径 | `shared/showcase/works/2026-11-23/research/2026-11-23-pingtouge-roadmap-ledger.html` |
| 文件字节数 | **46,309 字节**（UTF-8；>10KB 要求满足，单文件成品，未用分片） |
| 断言条数 | **8 条**（`<script type="application/json" id="claims">`） |
| 结构区块 | **8 个 `<section>`**：核心判断 / 关键读数 / 三代路线图 / 参数对照 / 台账：参数与经营读数 / 自证台账 / 证据 / 口径与未确认 |
| 追踪线声明 | `<meta name="showcase-beat" content="工具链与产业主权">`（页内 1 处） |
| 本报告路径 | `shared/showcase/works/2026-11-23/notes/2026-11-23-pingtouge-roadmap-ledger-交付报告.md` |
| 过程材料 | `notes/2026-11-23-pingtouge-roadmap-ledger-qa-桌面整页.png`、`…-qa-移动整页.png`、`…-qa-探针脚本.py`、`…-qa-实测数据.json` |

## 2. 落盘节奏（操作纪律第 1 条）

| 时刻（CST） | 动作 |
|---|---|
| 08:02:35 | 会话起点（`get_current_time`） |
| 08:10:07 | **骨架落盘**：head（含完整 CSS 与字体声明）＋ 抬头 ＋ 核心判断一个 section ＋ 空 claims 块，文件写入 `works/2026-11-23/research/`（该目录 mtime＝首个文件写入时刻） |
| 08:11 之后 | 每完成一节立即落盘一次：关键读数＋三代路线图 → 参数对照＋图一图二 → 台账＋图三＋自证台账 → 证据＋口径与未确认＋claims 块 |
| 08:17 | 字号修正（detect 首轮 12 条 tiny-text） |
| 08:19:02 | polish 收口（动效改造、删死代码、表格容器键盘可达）＋ claims 块写入 8 条 |
| 08:20–08:34 | 三视口渲染 QA、全馆 `audit_pages`、impeccable 复检、本报告落盘 |
| 08:34–08:40 | AGENTS.md 规则 10ter：查 modern-web-guidance 后改两处（动效 opt-in、表格表头语义），复检 0 findings |

**未达 5 分钟线，如实记录**：骨架落盘在会话起点后 **7 分 32 秒**，超出派单「开场 5 分钟内」约 2 分半。原因是开场先做三件事：逐字核对 5 处素材出处与行号（其中派单标注的 11-13／11-14 两行不含该读数，见 §4.3）、在近 7 天作品与 manifest 中确认既有标签原文、按 AGENTS.md 规则 14 加载 impeccable 并跑 `context`。此后各节均为「写完一节即落盘一次」。

## 3. 数据源与逐条口径（每个数字的来源文件:行号＋读数时点＋口径）

数据只来自下列本地简报条目，未联网、未检索、未推算：

- **S-A** 每日热点新闻简报 `2026-11-22.md` **第 8 行**（事件 11-19 财报分析师电话会；素材发布 11-21；来源：东方财富网转载新京报贝壳财经）
- **S-B** 每日AI技术动态简报 `2026-11-20.md` **第 6 行**（11-20；来源：快科技 / 凤凰网科技）
- **S-C** 每日AI技术动态简报 `2026-11-20.md` **第 30 行**（11-20；来源：快科技 / 搜狐科技）
- **S-D** 每日AI技术动态简报 `2026-11-12.md` **第 8 行**（11-12；来源：小熊财经 / 网易财闻）

| 页面读数 | 值 | 来源 | 读数时点 | 口径 | 落地位置 |
|---|---|---|---|---|---|
| 累计出货量（标签读数） | 56 万颗 | S-D | 截至 2026 年 4 月累计 | 真武系列 AI 芯片累计出货片数 | 关键读数①、自证台账 |
| 相对前代算力倍数 | 3 倍 | S-B | 2026-11-20 报道 | 相对前代真武 M890 | 关键读数②、图一 |
| 超节点单集群最大扩展 | 50 万卡 | S-B | 2026-11-20 报道 | 「最高可扩展至」上限，非已建成规模 | 关键读数③、图二 |
| 云外部收入目标 | 1000 亿美元 | S-A | 2026-11-19 电话会 | 2031 财年目标；同场「利润率超 20% 的目标不变」 | 关键读数④、自证台账 |
| V900 量产时点 | 2027 年一季度 | S-B（「明年一季度」）＋S-A（「2027 年 V900」） | 2026-11-20 报道 / 2026-11-19 电话会 | 定档量产＝计划，非已交付 | 台账·芯片参数 |
| V900 单卡显存 | 216GB | S-B | 2026-11-20 报道 | 单卡显存容量，素材未说明冗余口径 | 台账·芯片参数、参数对照表 |
| 片间互联带宽 | 1200GB/s | S-B | 2026-11-20 报道 | 片间互联带宽 | 参数对照表 |
| 精度格式 | 原生支持 FP8、FP4 | S-B | 2026-11-20 报道 | 原生支持 | 参数对照表 |
| 片间互联方案 | 自研 ICN Switch，千卡全带宽互联 | S-B | 2026-11-20 报道 | 自研方案 | 参数对照表、图二 |
| 企业客户数 | 超 650 家 | S-D | 2026-11-12 报道 | 企业客户数（素材原文「超 650 家」） | 台账·经营与资本、自证台账 |
| 估值区间 | 300 亿至 750 亿美元 | S-D | 2026-11-12 报道 | 美银初估区间，非定价 | 台账·经营与资本、图三 |
| 覆盖行业 | 20 多个行业 | S-D | 2026-11-12 报道 | 智驾、金融、大模型、具身智能等 | 自证台账 |
| 国产 AI 加速卡出货位置 | 仅次于华为昇腾 | S-D | 2026-11-12 报道 | IDC 口径，只给排序无份额 | 自证台账 |
| 当日市场反应 | 阿里港股跌 7% | S-D | 2026-11-12 | 同条报道 | 自证台账、图三说明 |
| 在售节点 | 乌兰察布、中卫等节点对外供算力 | S-C | 2026-11-20 报道 | 搭载 M890 的阿里云 AI 超节点 | 自证台账、参数对照表 |
| 训练侧自用 | 阿里 CEO 表示正使用自研芯片训练下一款新模型 | S-C | 2026-11-20 报道 | CEO 表态 | 自证台账 |
| 可支撑规模 | 可支撑万亿级大模型稳定运行 | S-C | 2026-11-20 报道 | 素材表述，未给参数量 | 参数对照表、自证台账 |
| 模型与推理服务 | 千问已在平头哥国产芯片上训练下一代模型，百炼已基于国产芯片提供推理服务 | S-A | 2026-11-19 电话会 | 电话会口径 | 自证台账、证据① |
| 代际计划 | 2027 年 V900、2028 年 J900 生产供应链全面推进并进入大规模量产 | S-A | 2026-11-19 电话会 | 计划口径，非已发生读数 | 路线图⑥⑦ |
| M890 状态 | 已全面上线 / 已规模化商用 | S-A / S-C | 2026-11-19 / 2026-11-20 | 已发生 | 路线图③⑤、参数对照表 |

**图一、图二、图三不含任何换算外推**：图一以 M890 为基准 1、V900 为 3（两个读数的直接可视化）；图二横轴为对数刻度，两个读数各自落位，间距由刻度读出，页面明写「本篇不另行换算倍数」；图三为区间条，端点即 300 与 750。

## 4. 断言与标签

### 4.1 claims（8 条，全部过闸）

核对命令（可复跑）：

```bash
cd /app/working/shared/showcase && /app/venv/bin/python - <<'PY'
import importlib.util, json, re
spec=importlib.util.spec_from_file_location("claim_gate","tools/claim_gate.py")
cg=importlib.util.module_from_spec(spec); spec.loader.exec_module(cg)
p="works/2026-11-23/research/2026-11-23-pingtouge-roadmap-ledger.html"
html=open(p,encoding="utf-8").read()
body=cg.strip_code(html); nbody=cg.normalize(re.sub(r'<[^>]+>',' ',body))
decl=cg.declared_claims(html)
print("declared:",len(decl))
for c in decl:
    hit=cg.verify_quote(c["quote"],nbody); sus=cg.is_suspect_label(c["label"]); meta=bool(cg.META_LABEL.match(c["label"].strip()))
    print(("PASS" if (hit and not sus and not meta) else "FAIL"),
          "| value=%r"%c["value"], "| label=%r"%c["label"], "| quote_hit=%s"%hit, "| suspect=%s"%sus, "| meta=%s"%meta)
g=cg.gate_work(html)
print("gate_work: L0=%d L1=%d l2=%r"%(len(g["l0"]),len(g["l1"]),g["l2_reason"]))
kept=cg.filter_declared(html,decl)
print("filter_declared kept:",len(kept))
PY
```

输出（原文）：

```
declared: 8
PASS | value='56 万颗' | label='平头哥自研AI芯片累计出货量（11-13报道口径）' | quote_hit=True | suspect=[] | meta=False
PASS | value='3 倍' | label='平头哥真武 V900 算力相对前代倍数（3 倍口径）' | quote_hit=True | suspect=[] | meta=False
PASS | value='50 万卡' | label='阿里云 AI 超节点单集群最大扩展卡数（50 万卡口径）' | quote_hit=True | suspect=[] | meta=False
PASS | value='1000 亿美元' | label='阿里 2031 财年云外部收入目标（1000 亿美元口径）' | quote_hit=True | suspect=[] | meta=False
PASS | value='2027 年一季度' | label='平头哥真武 V900 量产时点（2027 一季度口径）' | quote_hit=True | suspect=[] | meta=False
PASS | value='216GB' | label='平头哥真武 V900 单卡显存容量（216GB 口径）' | quote_hit=True | suspect=[] | meta=False
PASS | value='超 650 家' | label='平头哥自研芯片企业客户数（650 家口径）' | quote_hit=True | suspect=[] | meta=False
PASS | value='300 亿至 750 亿美元' | label='平头哥分拆独立上市估值区间（美银初估口径）' | quote_hit=True | suspect=[] | meta=False
gate_work: L0=6 L1=2 l2=''
filter_declared kept: 8
```

逐条 label / value / quote：

| # | value | label | quote（逐字命中） |
|---|---|---|---|
| 1 | 56 万颗 | 平头哥自研AI芯片累计出货量（11-13报道口径） | 56 万颗 平头哥自研AI芯片累计出货量（11-13报道口径） |
| 2 | 3 倍 | 平头哥真武 V900 算力相对前代倍数（3 倍口径） | 3 倍 平头哥真武 V900 算力相对前代倍数（3 倍口径） |
| 3 | 50 万卡 | 阿里云 AI 超节点单集群最大扩展卡数（50 万卡口径） | 50 万卡 阿里云 AI 超节点单集群最大扩展卡数（50 万卡口径） |
| 4 | 1000 亿美元 | 阿里 2031 财年云外部收入目标（1000 亿美元口径） | 1000 亿美元 阿里 2031 财年云外部收入目标（1000 亿美元口径） |
| 5 | 2027 年一季度 | 平头哥真武 V900 量产时点（2027 一季度口径） | 2027 年一季度 平头哥真武 V900 量产时点（2027 一季度口径） |
| 6 | 216GB | 平头哥真武 V900 单卡显存容量（216GB 口径） | 216GB 平头哥真武 V900 单卡显存容量（216GB 口径） |
| 7 | 超 650 家 | 平头哥自研芯片企业客户数（650 家口径） | 超 650 家 平头哥自研芯片企业客户数（650 家口径） |
| 8 | 300 亿至 750 亿美元 | 平头哥分拆独立上市估值区间（美银初估口径） | 300 亿至 750 亿美元 平头哥分拆独立上市估值区间（美银初估口径） |

> 说明：`gate_work` 的 L0=6 / L1=2 是**自动抽取**候选（表格与 SVG 文本里的相邻数字被配成别的标签，例如「216GB 未确认」）。展厅取的是**声明块**（`build_manifest.py` 第 960–977 行：declared 优先、同样过闸），声明块 8 条全部保留；自动抽取的误配对不进入任何视图。

### 4.2 标签对账

**逐字复用既有标签（1 条，一字未改，含原日期口径）**

1. `平头哥自研AI芯片累计出货量（11-13报道口径）`

复用证据（原文输出）：

```
--- ①既有标签原文（近7天上展作品 .metric-label / claims）---
      3 平头哥自研AI芯片累计出货量（11-13报道口径）
--- ②既有标签在 manifest 中的出现次数---
3
```

（出处：`works/2026-11-21/research/2026-11-21-h200-shutoff-supply-ledger.html`，该作品 11-21 已上展；标签同时出现在 `.metric-label` 与 claims 的 label/quote 三处。）

**新建（无既有标签交集）（7 条）**

1. `平头哥真武 V900 量产时点（2027 一季度口径）`
2. `平头哥真武 V900 单卡显存容量（216GB 口径）`
3. `平头哥真武 V900 算力相对前代倍数（3 倍口径）`
4. `阿里云 AI 超节点单集群最大扩展卡数（50 万卡口径）`
5. `平头哥自研芯片企业客户数（650 家口径）`
6. `平头哥分拆独立上市估值区间（美银初估口径）`
7. `阿里 2031 财年云外部收入目标（1000 亿美元口径）`

命名依据：主体（谁/哪个产品）＋ 口径（含时间、机构或性质）＋ 单位，与派单给定写法逐字一致；检索近 7 天作品与 manifest，除第 4.2 节那条复用标签外，`manifest.json` 中不存在同义标签（V900、V900 量产时点、显存、单集群扩展卡数、企业客户数、估值区间、2031 财年云外部收入目标均为首次出现），故按新建处理。

### 4.3 复用标签的出处核验（派单所引行号与本地文件不一致，如实记录）

派单为该标签标注的出处是「2026-11-13 第 11 行 与 2026-11-14 第 11 行」。实跑核验（原文输出）：

```
--- ③派单所引两行是否含该读数---
7. Fractile 完成约 7 亿美元融资、估值升至 65 亿美元：Lightspeed 与 Redpoint 领投，目标把推理…
---
7. 微软 365 全局中断复盘：11 月 12 至 13 日 Outlook、Teams、SharePoint 与 Copilot 受波及，核心为 E…
--- ④两行中检索该读数---
/app/working/shared/tasks/每日AI技术动态简报/2026-11-13.md:0
/app/working/shared/tasks/每日AI技术动态简报/2026-11-14.md:0
```

结论：**标签按派单要求逐字复用**（不改写、不追加日期）；**读数的本地可核出处是 S-D（2026-11-12 第 8 行）**，原文为「真武系列 AI 芯片截至 2026 年 4 月累计出货 56 万片」。两处不一致已在作品正文「口径与未确认」一节写明，并把该条目列入未确认清单（附确认方法：查腾讯新闻·前沿快讯 11-13 原文，或从 manifest 回溯引用该标签的 11-21 作品的出处写法）。素材单位为「片」，既有标签读数写作「56 万颗」，正文与表格保留素材原文「56 万片」，并在口径表中说明二者指同一读数。

## 5. 未确认项清单（页面与本报告一致）

| 未确认项 | 状态与原因 | 确认方法 |
|---|---|---|
| 既有标签「11-13报道口径」的出处 | 派单所引两行不含该读数；本地可核出处为 2026-11-12 第 8 行 | 查腾讯新闻·前沿快讯 11-13 原文，或从 manifest 回溯 11-21 作品写法 |
| V900 绝对算力数值 | 素材只给相对倍数（前代 M890 的 3 倍） | 查量产前官方规格页、发布会材料或同源技术媒体后续条目 |
| M890 的显存、互联带宽、精度支持与集群上限 | 素材未披露前代参数 | 查 2026-11-19 财报电话会实录与分析师问答，或同源 M890 规格条目 |
| J900 的参数、量产时点与首批客户 | 素材只有「2028 年 J900 生产供应链全面推进并进入大规模量产」 | 查 2027 财年电话会与供应链侧报道 |
| 出货量的时间序列 | 素材只有截至 2026 年 4 月一个点，无环比 | 查 IDC 中国加速卡季度追踪或厂商季度口径出货披露 |
| 「国产 AI 加速卡出货量仅次于华为昇腾」的具体份额 | 素材只给排序，无份额数字 | 查 IDC 2026 年第三季度中国加速卡市场追踪报告 |
| V900 量产规模、良率与首单客户 | 素材未载 | 查量产公告、供应链报道或后续财报电话会问答 |
| 2031 财年目标的达成路径拆分 | 素材只给目标值与利润率目标，无路径指标 | 查阿里 FY2031 战略沟通材料与后续季度财报电话会 |

页面声明：本篇不含任何由上述未确认项推导出的数值。

## 6. impeccable 执行记录（AGENTS.md 规则 14）

**调用记录**

1. `skills/impeccable/scripts/impeccable context --target <作品路径>`（cwd=`/app/working/shared/showcase`）→ `RESOLVED_CONTEXT: projectRoot=…/showcase`、`EXISTING_VISUAL_SYSTEM`（模板与 104 件既有作品为视觉权威）、`MANUAL_DETECTOR_REQUIRED`（本会话无自动 hook，收尾须手动跑 detect）、`NO_PRODUCT_MD`（无 PRODUCT.md，按 SCOPED_EXISTING_ALLOWED 以既有实现为准，不阻塞）。
2. 读 `skills/impeccable/reference/craft-floor.md`（UI 编辑前）、`reference/audit.md`、`reference/polish.md`。
3. `skills/impeccable/scripts/impeccable detect --json <作品路径>`：首轮 **12 条 findings（全部 tiny-text）** → 修正 → 复检 **0 条**。
4. `python3 tools/design_scan.py --scope file:works/2026-11-23/research/2026-11-23-pingtouge-roadmap-ledger.html` → **0 条**（原文见 §8）。

**首轮 detect 的 12 条与修法**

- 1 条 `8.32px body text`：`h1 .h1-sub` 写 `font-size:0.52em`，机械检测按 16px 基准折算成 8.32px。改为绝对值 `font-size:20px`（窄屏 17px）。
- 11 条 `11.5px body text`：`.metric-source`（含紧凑台账变体）与 `.svg-s` 为 11.5px。统一提到 **12.5px**；同时把 `.mark-unknown` 11px→12px、`.mast-meta dt` 11px→12px、`.ledger th`/`.ledger .src` 12px→12.5px、`.legend` 12.5px→13px（`.legend` 随后随死代码删除）。

**polish 记录（按 reference/polish.md 的 triage 顺序）**

1. 功能性/体系漂移：`.rule-draw` 动效类此前无任何对应元素（死代码，页面实际没有动效）→ 改为 `section::before` 发丝线自左绘出，`section + section{border-top}` 去掉，`.verdict-band::before` 置为透明；`prefers-reduced-motion` 分支同步改写。
2. 死代码：删除未被使用的 `.legend`/`.legend i.*` 共 5 条规则。
3. 可达性：4 处 `.ledger-wrap` 加 `tabindex="0" role="region" aria-label="表格，可横向滚动"` 与 `:focus-visible` 轮廓，窄屏下表格可横向滚动且键盘可达。
4. 浏览器表面：保留 `::selection`（brass-wash 底）、`:focus-visible`、滚动条主题化（webkit + `scrollbar-color`/`scrollbar-width`）。
5. 事实与措辞：不改任何读数与口径；「计划」「目标」「定档」「初估」「最高可扩展至」等限定词全部保留，未把计划写成就发生；删掉一处无法核证的「第一次」（核心判断里的「第一次在同一份财报电话会口径下并排出现」→「在同一份财报电话会口径下并排出现」）；证据节 lede 由「四条原文逐字引用」修正为「五条原文逐字引用」（实际 5 条）；素材份数由「四份简报文件的五个条目」修正为「三份简报文件的四个条目」。
6. 收尾：detect 复检 0 条 + design_scan 0 条 + 三视口实测无溢出/无低对比/无小字号/无 JS 错误。

**modern-web-guidance 复核（AGENTS.md 规则 10ter）**

```
$ npx -y modern-web-guidance@latest search 'scrollbar focus ring reveal animation'
$ npx -y modern-web-guidance@latest search 'scrollbars responsive table overflow'
$ npx -y modern-web-guidance@latest search 'table horizontal scroll keyboard'
$ npx -y modern-web-guidance@latest retrieve motion
$ npx -y modern-web-guidance@latest retrieve responsive-table
```

| guide | 改了什么 |
|---|---|
| `motion` | 动效改为**静态默认可见**、只在 `@media (prefers-reduced-motion: no-preference)` 下 opt-in（原写法是默认隐藏＋`reduce` 下 `transform:none` 兜底）。效果：关掉动效、或脚本未跑时，区块发丝线仍然完整可见；只动 `transform`，留在合成线程 |
| `responsive-table` | 表头 `<th>` 全部加 `scope="col"`；滚动容器由自写 `aria-label="表格，可横向滚动"` 改为 `role="region"` + `aria-labelledby` 指向该表 `<caption>`（读到表名而非通用描述）；给原先没有 caption 的两张表补 `<caption>` |
| `customize-scrollbar-color-and-thickness` | 检索到但**未改动**：滚动条主题化此前已按 craft-floor「浏览器表面」实现（webkit 双段 + `scrollbar-color`/`scrollbar-width`），与该 guide 口径一致 |
| `css-layout` / `form-factor-adaptation` / `single-line-overflow` / `natural-interactions` | 检索到但**未改动**：本篇为静态卷宗，无交互控件、无单行截断需求；窄屏表格维持「横向滚动＋键盘可达区域」而不改成堆叠卡片，属有意选择（见 `responsive-table` 的两条路线） |

**audit 五维自评（证据见 §7、§8）**

| # | 维度 | 分 | 关键发现 |
|---|---|---|---|
| 1 | Accessibility | 4 | 三视口实测对比度不达标 0 处（`<12px` 文字 0 处）；标题层级 H1→H2→H3 无跳级；表格有 `<caption>`、SVG 有 `role="img"`＋`<title>`；滚动表格容器键盘可达；静态文章无交互控件，故无触控目标问题 |
| 2 | Performance | 4 | 无图片、无外部请求；唯一动效只动 `transform`；`will-change` 仅挂在 `section::before`；字体自托管 + `font-display:swap` |
| 3 | Theming | 4 | 颜色全部走 `:root` token（含新增 `--brass-bar`、`--rust` 两个图表色）；**无深色模式**（纸面卷宗单主题，登记为有意例外） |
| 4 | Responsive | 4 | 1440 / 1024 / 500 三档 `scrollWidth == clientWidth`（溢出 0px）；断点 980 / 720；200% 文本缩放与真机触控未测 |
| 5 | Implementation Integrity | 4 | `impeccable detect` 复检 0 findings；封闭语义词汇表 8 个 `.metric` 各含 `.metric-value`/`.metric-label`/`.metric-source`，`.verdict`、`.timeline>.timeline-item`、`.evidence>.evidence-item` 全部就位；无自创契约 class（局部 class 仅 `.ledger`/`.figure`/`.mark-unknown` 等非契约名）；4 张表均有 `<caption>` 且滚动容器名指向 caption |
| | **合计** | **20/20** | Excellent（minor polish） |

## 7. 渲染 QA 实测（3 视口）

工具：Chromium headless（`/usr/bin/chromium`）＋注入探针脚本读计算样式；命令与数据见 `notes/…-qa-探针脚本.py` 与 `notes/…-qa-实测数据.json`。

| 视口 | 页面横向溢出 | 低对比文字 | <12px 文字 | JS 错误 | 标题序列 |
|---|---|---|---|---|---|
| 1440×900 | 0px | 0 | 0 | 0 | H1,H2,H2,H2,H2,H2,H3,H3,H2,H2,H2,H3,H3 |
| 1024×800 | 0px | 0 | 0 | 0 | 同上 |
| 500×3600（最窄可测） | 0px | 0 | 0 | 0 | 同上 |

结构实测（DOM 计数）：`section` 8、`table` 4、`figure.figure` 3、`svg` 3、`.metrics .metric` 8（`.metric-value`/`.metric-label`/`.metric-source` 各 8）、`.timeline .timeline-item` 8、`.evidence .evidence-item` 5、`.verdict` 1、claims 块 8 条、可见文本去空白 **7,060 字**、`addEventListener` 0 处（仅 1 个 `IntersectionObserver` 驱动唯一动效）。

**已验证的字体结论**：Noto Serif SC 在 file:// 环境下解析成功（`document.fonts.check('16px "Noto Serif SC"')`＝true）；Newsreader（拉丁数字）在本环境下 `document.fonts` 状态为 `error`，**同一环境下 11-21 已上展作品实测结果完全相同**（同一段 @font-face 声明），判定为 file:// 环境的加载限制，非本篇缺陷；展厅以 http 提供，字体路径 `../../../assets/vendor/fonts/newsreader-latin-300-600.woff2` 实际存在（132,000 字节，wOF2 头正常）。

**未验证**：200% 文本缩放、真实触屏设备、深色模式（本篇为单主题纸面卷宗）。

## 8. design_scan 与 audit_pages 原文输出

### 8.1 `design_scan --scope file:`（原文）

```
$ cd /app/working/shared/showcase && python3 tools/design_scan.py --scope file:works/2026-11-23/research/2026-11-23-pingtouge-roadmap-ledger.html
扫描 1 件作品 · findings 0 条 · 涉及 0 件
严重度分布: {}
规则 Top:

（非全量扫描：只报告，不比棘轮）
```

（首轮同样命令的输出为：`扫描 1 件作品 · findings 12 条 · 涉及 1 件`，规则 Top `12 tiny-text`；修正后复检为 0 条。）

### 8.2 `audit_pages`（原文输出）

命令：`cd /app/working/shared/showcase && /app/venv/bin/python tools/audit_pages.py`（全馆逐页真跑；该脚本需要 Playwright，本机解释器为 `/app/venv/bin/python`）。

```
  ⚠ 件数与 manifest.json 不一致：成品页 168 vs manifest 165（先跑 build_manifest.py 重建）
巡检 168 件作品（真实加载 + 抓运行时错误）

  … 已查 20/168
  … 已查 40/168
  … 已查 60/168
  … 已查 80/168
  … 已查 100/168
  … 已查 120/168
  … 已查 140/168
  … 已查 160/168
  ✗ works/2026-11-23/research/2026-11-23-fci-rates-ledger.html
      console.error ×2: Failed to load resource: net::ERR_FILE_NOT_FOUND
      资源加载失败 ×2: file:///app/working/shared/showcase/works/assets/vendor/fonts/noto-serif-sc.css（ERR_FILE_NOT_FOUND）

========================================================
巡检完成：168 件，1 件有问题
requestfailed 口径：策略拦截 0 次 / 导航中止 0 次 / 与本页无关 0 次（均不计为问题）；远程依赖未落定 0 件

问题分布：
    1 × console.error ×2
    1 × 资源加载失败 ×2

有问题作品：
  works/2026-11-23/research/2026-11-23-fci-rates-ledger.html
```

**本篇不在问题清单内**：巡检覆盖 168 件成品页（含本篇 `works/2026-11-23/research/2026-11-23-pingtouge-roadmap-ledger.html`），本篇 0 运行时错误、0 资源加载失败、0 控制台报错。

**两处需要台知悉的观察（均不属本单范围，本会话未改动）**：

1. 唯一有问题的作品是 `2026-11-23-fci-rates-ledger.html`（#468 另一单），失败原因为字体路径少一级（`../../assets/…`，实际应为 `../../../assets/…`），导致 `noto-serif-sc.css` 404。该文件不在本单范围，且可能仍在被作者修改，本会话未做任何写入。
2. 巡检脚本报「成品页 168 vs manifest 165」：差额来自今日新增作品（本篇、fci-rates-ledger 等）尚未进 manifest。本单按纪律未跑 `build_manifest.py`，全馆收敛由心跳统一执行。

## 10. 边界与未做

- 未联网、未检索：全部读数来自上表四份本地简报的五个条目。
- 未跑 `autopublish.sh` / `build_manifest.py`，未做 git push：全馆收敛由心跳统一执行。本会话只写入两个文件（作品 HTML、本报告）＋ notes/ 下 4 个 QA 过程材料。
- 未改动任何既有作品（`works/2026-11-21/…` 等只读参考，仅 grep 标签）。
- 未生成预览缩略图：按馆内规矩由 `tools/gen_thumb.py` 统一持有。
- 未做深色模式与 200% 缩放验证（见 §7）。

## 11. 资料来源

- 每日AI技术动态简报 2026-11-12（第 8 行）— 小熊财经 / 网易财闻（11-12）逐字引用
- 每日AI技术动态简报 2026-11-20（第 6 行）— 快科技 / 凤凰网科技（11-20）逐字引用
- 每日AI技术动态简报 2026-11-20（第 30 行）— 快科技 / 搜狐科技（11-20）逐字引用
- 每日热点新闻简报 2026-11-22（第 8 行）— 东方财富网转载新京报贝壳财经（素材发布 11-21）逐字引用
- 来源分级：A（财报电话会口径，经媒体转述）/ B（科技媒体规格与量产报道）/ B−（投行初估区间，须标明为初估）。全部为二手转引，无一手材料。

## 12. 待确认

- `works/2026-11-23/research/2026-11-23-fci-rates-ledger.html`（#468 另一单）的字体路径 404：需该单作者或心跳修 `../../assets` → `../../../assets`（详见 §8.2）。本单未改动。
- 既有标签「平头哥自研AI芯片累计出货量（11-13报道口径）」的原始出处（见 §4.3），需台知悉：标签已按派单逐字复用，读数出处按本地文件改标为 2026-11-12 第 8 行。
- 本篇所有「计划」「目标」「定档」读数均为素材原文口径，不构成本篇判断；后续季度是否兑现不在本篇范围。
