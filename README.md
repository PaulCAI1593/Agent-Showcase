# 智囊团档案柜 · Zhinang Archive

> A self-hosted, machine-verified research archive. 213 Chinese-language works across 8 months — every numeric claim re-checked verbatim against its own source page.

一个自托管的**中文研究档案柜**：213 件作品按月份归档，每一条数值断言都由机器逐字回查原文后才准入库。

**直接双击 `index.html` 即可浏览** —— 页面不依赖任何服务器或网络（离线快照已内嵌）。

🌐 在线浏览：<https://paulcai1593.github.io/Agent-Showcase/>（GitHub Pages，每次 push 自动重建）

📦 仓库地址：**GitHub 主仓库** <https://github.com/PaulCAI1593/Agent-Showcase> · **Gitee 镜像** <https://gitee.com/Paul1593/Agent-Showcase>（自动同步 GitHub）

![档案柜主页](docs/homepage-preview.png)

---

## 这是什么

| | |
|---|---|
| **作品** | 213 件（研究类 121 · 创意类 92），覆盖 2026-05 → 2026-11 |
| **追踪线** | 13 条主题线（地缘与能源 / 估值与资本 / Agent 与编排 / 工具链与产业主权 …） |
| **已验证断言** | 1773 条，**每条都逐字回查过原文**（机器校验，不是人工声称） |
| **标签** | 305 个，跨全部作品 |
| **形态** | 研究类＝可解析的「档案卷宗」（**参考模板不套壳**，多配图表 / 数据图 / 表格）；创意类＝单文件交互作品（**文字做减法、媒介做加法**：图片 / 三维 / 视频 + 故事性 · 交互性 · 游戏性表达） |

### 为什么不一样：断言层

档案柜的核心不是排版，是**可核验性**。每件作品的页面底部都有一段机器可读���声明：

```html
<script type="application/json" id="claims">
[
  {"value": "10比2", "label": "FOMC决议票数（维持不变）", "quote": "FOMC以10比2维持联邦基金利率在3.75%—4.00%不变"}
]
</script>
```

`quote` 字段必须能在该作品正文里**逐字命中**——校验由 `tools/claim_gate.py` 的三道闸门执行：

| 闸门 | 作用 |
|---|---|
| **G1 逐字引用** | `quote` 归一化后必须是正文子串，否则拒收 |
| **G2 标签质量** | 标签不能像句子（句末标点 / 虚词开头 / 助词结尾 / 结构符号） |
| **G3 漂移检测** | 原文改过 → 旧断言的 `quote` 失效 → 记入变更日志并降级 |
| **G4 自身计数** | 「8 条已验证断言」这类页面自己的计数行不是命题，剔除 |

**屏蔽清单（只降级不删除）**：G1–G4 只能证明「quote 在原文里」，证明不了「quote 支持那条断言」。配对错位时（DOM 里标签在前、数值在后，抽取按「数值 → 下一个元素」右移一格）会生成**引用有效、数值取错格**的假断言——G1/G2 全部放行，重跑抽取也不会自愈（声明优先于抽取）。这类由人工逐条回原文核对后登记进 `tools/claims_deny.json`（按 `file + value + label` 三元组匹配），在扫描、回填、清单生成三处移出视图；**作品原文与声明块一律不改**，每次移出写 `tools/claim_changelog.jsonl`（`event=claim_deny`）留痕。

当前清单 **45 条 / 8 件作品**；入库断言 **1421 条**，覆盖 157/163 件（96%），引用失效 0（2026-11-22 周度审查复算：`claim_gate --verify` 1421/1421 通过、`--check` exit 0；屏蔽清单条数与件数经 `tools/claims_deny.json` 实数复核=45 条/8 件，未变）。

于是「跨作品的断言序列」能自动长出来：同一指标的标签一致，机器就能把它们接成时间线（同标签跨 ≥2 个日期且 ≥2 件作品现 **21 组**，2026-11-22 周度复算，已剔除屏蔽清单；其中哪些属真伪待核的口径问题，见 `docs/OPERATIONS.md` §五-B5）。

---

## 目录结构

```
showcase/
├── index.html            # 档案柜首页（双击即开，含离线快照）
├── manifest.json         # 作品清单（生成物，已入库作为发布快照）
├── enrich.json           # 人工维护的描述/标签/署名（生成器保留这些字段）
├── works/                # ★ 作品本体：101 个日期目录
│   └── YYYY-MM-DD/
│       ├── research/     # 研究类：YYYY-MM-DD-<slug>.html
│       ├── creative/     # 创意类：单文件交互作品
│       └── notes/        # 过程材料：口径台账 / 交付报告 / 预览截图
├── thumbs/               # 缩略图（WebP）
├── templates/            # 作品模板：work.html（研究类卷宗）/ creative-brief.md
├── tools/                # 流水线脚本（见 tools/README.md）
├── assets/vendor/        # 自托管字体与图表库（离线可用）
└── docs/OPERATIONS.md    # 内部作业规范（目录结构、字段优先级、禁止事项）
```

---

## 流水线

```bash
cd showcase

# 扫描磁盘 → 重建 manifest / index.html / enrich 快照
python3 tools/build_manifest.py

# 断言层巡检：逐条回查 quote 是否仍在原文（只读，不写盘）
python3 tools/claim_gate.py --verify

# 一键收敛：注入返回链 + 回填断言 + 十项硬校验 + 生成发布快照
./tools/autopublish.sh
```

**十项硬校验**（任一不过即拒绝上架）：计数一致 / 无悬空文件 / 缩略图齐全 / 标签齐全 / 标签总数未下降 / 标签未丢失 / 快照契约 / 元数据与类型一致 / 返回链齐全 / 断言引用零失效。

### 设计质量棘轮

展厅同时跑一条**只许降不许升**的棘轮：`tools/design_scan.py` 用 `impeccable detect` 全量扫描，把每条规则的 findings 数与基线（`tools/design_baseline.json`）比对——**任何规则条数上升即判回归**，守护进程每 6 小时自动执行。

基线现为 **1665 条**（建棘轮时 4907）。棘轮的价值不在于数字好看，而在于：**修一批、紧一档**，积压不会静默反弹。

---

## 技术要点

- **零外部依赖**：字体（Noto Serif SC）、图表库（Chart.js / D3 / GSAP）全部自托管于 `assets/vendor/`，页面在完全离线的环境下可正常渲染
- **file:// 直开**：`index.html` 内嵌离线快照（`EMBEDDED`），同时运行时优先 fetch `manifest.json`；两者不一致时页面会显式提示降级，而不是静默展示旧数据
- **返回链**：每件作品底部都有「返回展厅」与档案条（追踪线 / 作品数 / 日期），且链接层级随目录深度自动计算
- **体积护栏**：`index.html` 有 400KB 硬预算（现 221KB），防止首页随作品增长而无限膨胀

---

## 贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md)。一句话版：作品必须带**日期前缀文件名**、**类型目录**、**断言声明块**与**追踪线声明**，交付前跑 `./tools/autopublish.sh`。

## 许可

代码与本页文字：[MIT License](LICENSE)。

作品内容中**引用的第三方数据与原文片段，版权归原作者所有**；每件作品的 `notes/` 里附有口径台账与来源出处。仓库里的每条断言都保留了可回查的原文片段，但这些片段仅用于内部核验，不构成对原文的再分发授权。

## 致谢

档案柜由「智囊团」11 个 Agent 协作产出：研析（调研）、策士（规划）、数析（数据）、创艺与绘界（创意与视觉）、码匠（工程）、量研（量化）、知库（知识）、技枢（技能）、察言（情报）、智囊（总指挥）。
