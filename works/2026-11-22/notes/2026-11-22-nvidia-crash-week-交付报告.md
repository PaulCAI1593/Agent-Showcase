# 交付报告 · 2026-11-22-nvidia-crash-week

已完成：研究类 #466 单文件作品已交付到指定路径，7 条断言全部过闸，impeccable detect 清零。

**改动**

- `shared/showcase/works/2026-11-22/research/2026-11-22-nvidia-crash-week.html` — 新建，70,422 字节，单文件。
- `shared/showcase/works/2026-11-22/notes/` — 预览图与本报告落此目录，未与作品混放。

**验证**

- 已验证：断言闸门 — 命令 `python3 claim_gate.py`（`declared_claims` + `filter_declared`）→ 声明 7 条、过闸 7 条，quote 全部逐字命中正文。
- 已验证：设计门禁 — 命令 `impeccable detect <交付路径>` → 退出码 0，0 项反模式、0 项 advisory（首版 14 项失败 + 4 项 advisory，已逐项修复）。
- 已验证：渲染 — 命令 `/app/venv/bin/python3 /tmp/_shot3.py`（Chromium 1280×900 与 390×844）→ 横向溢出 0（scrollWidth = clientWidth）、控制台错误 0、资源 4xx/失败 0。
- 已验证：四条指定 `.metric-label` 逐字存在 — `英伟达单周跌幅（11-20 收盘口径）`、`英伟达单周市值蒸发（11-20 收盘口径）`、`费城半导体指数 · 11/20 单日跌幅`、`纳斯达克综合指数收盘点位（11-20）`，检索均为 True。
- 已验证：`<meta name="showcase-beat" content="估值与资本">` 存在。
- 未验证：VIX 收盘值唯一性 — 跨源分歧项，正文并列 35.89 / 38.40，确认方法为 CBOE 官方序列，本轮未回源。
- 未验证：展厅收录状态 — manifest / index / enrich 由 `./tools/autopublish.sh` 自动收敛，本轮未手工改动，也未运行该脚本。

**impeccable 执行记录（AGENTS.md 规则 14）**

- 命令：`impeccable context` → 返回 NO_PRODUCT_MD 提示与工作区 DESIGN.md，按 scoped 流程继续。
- 命令：`impeccable detect <交付路径>`（首版）→ 14 项失败：side-tab ×2、low-contrast 1.4:1、cramped-padding ×7、tiny-text 11.5px、cream-palette；advisory 4 项：low-contrast ×3、em-dash ×24。
- 修复：纸底改冷调 `#e7eae8`；单侧粗边框改顶部 3px 标线并去圆角；表格与 duo-track 加内缩；最小字号提到 13px；正文破折号 24 → 19（保留素材逐字引用与链条名）。
- 命令：`impeccable detect <交付路径>`（修复后，两轮）→ 退出码 0，无输出，0 项反模式。
- 对照：`impeccable detect /tmp/_imp_test.html`（故意注入 4 项反模式）→ 正常报出 4 项，确认检测器有效，非静默通过。

**素材与口径**

- 只读三份素材，未联网检索，未改动素材。
- 单周市值蒸发为推算值（3.03 万亿 ÷ (1−23%) − 3.03 万亿 ≈ 0.90 万亿），来源行写明算法与上界 0.96 万亿，不进断言层。
- 单日与周度不相加；收盘与盘后分列；周中快照以补料 4 全周值替代。
- 未确认项已在正文与页脚标注：VIX 收盘值、费半收盘点位、10 年期美债 4.912% 取数时点、A 股与恒指 11-20 收盘点位、四项拐点信号读数。

**待确认**

- 展厅侧是否已由 autopublish 收录本篇 — 检查方法：运行 `./tools/autopublish.sh` 后查 `manifest.json` 是否含本文件路径。
- VIX 11-20 收盘裁定值 — 检查方法：直查 CBOE 官方 VIX 序列。
