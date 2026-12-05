# 475 设计棘轮修复 · 交付报告（补记回填）

- 作品：`works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html`
- 修复派单时点：2026-11-26 凌晨（骨架自记「2026-11-26 02:2x」）
- 本报告回填时点：**2026-11-29 14:31 Asia/Shanghai**
- 状态：**部分完成** — 第 1、3、4 节的实测数据已回填；第 2 节的原始执行留痕、第 6 节的截图对比**未确认 / 未验证**。

> **补跑声明（硬要求，照实写）**
> 2026-11-26 修复当时，本报告第 2 节写的是「待回填：detect 命令、findings 数」，**没有留下任何原始输出文件**（`works/2026-11-24/notes/` 下不存在 `impeccable-detect*.txt` / `*.json`）。
> 因此：**交付时未跑，或跑了未留痕，两者无法区分；本报告第 2 节的 detect 全部是 2026-11-29 的补跑，不是修复当时的记录。** 严禁把补跑当成当初就跑过。

## 0. 任务边界

- 只修本件；`2026-11-24-open-weight-to-open-system.html` 不碰。
- 只改样式；`<script type="application/json" id="claims">` 的 value/label/quote 不动，数值不改，数据块不删。
- 不使用 `--update-baseline`。

## 1. 改前备份

| 项 | 实测 |
|---|---|
| 备份路径 | `works/2026-11-24/notes/2026-11-24-december-rate-path-ledger.html.bak-475-tinytext-20261126-0218` |
| 字节数 | **42,299 B** |
| mtime | 2026-11-25 03:17:30 UTC（= 2026-11-25 11:17:30 Asia/Shanghai） |
| 当前交付版 | 42,274 B（**−25 B**） |

- 未确认：备份文件名时间戳 `20261126-0218` 与文件 mtime `2026-11-25 03:17:30 UTC` 不一致。确认方法：查当时的复制命令与系统时区设置。
- 未确认：备份与「改前原件」是否逐字节一致 — 当时没有留 sha256。确认方法：调出改前原件或当时的校验记录。
- 已验证（可确认的部分）：备份与当前交付版的 `diff -u` 共 24 行减 / 24 行加，改动全部落在样式区、注入的 showcase bar 文案与正文标点，**claims 块逐字节相同**（两版 sha256 前 16 位均为 `0cde35a88bba42dc`），结构计数一致（`<section>` 4、`<h2>` 5、`<svg>` 3）。

## 2. impeccable 实际命令与结论

### 2.1 交付当时的留痕：**未确认**

- 骨架原文第 2 节：「（待回填：detect 命令、findings 数、CLI 无 audit/polish 子命令的实证）」。
- 结论：**该次没有可核对的命令与输出**。本节以下全部是 2026-11-29 补跑。

### 2.2 补跑 A · 改前状态对照（2026-11-29 14:31:20 Asia/Shanghai）

- 做法：把备份复制成非 `.bak` 命名的临时文件（`.bak` 命名会让 tiny-text 规则不触发，用备份直接扫会漏掉 17 条），扫完立即删除临时文件。
- 命令原文：

```
cd /app/working/shared/showcase && python3 tools/design_scan.py --scope file:works/2026-11-24/notes/_475-prefix-ctrl.html
```

- 输出原文（rc 0）：

```
扫描 1 件作品 · findings 18 条 · 涉及 1 件
严重度分布: {'warning': 17, 'advisory': 1}
规则 Top:
      17  tiny-text
       1  em-dash-overuse

（非全量扫描：只报告，不比棘轮）
```

- 临时文件 `works/2026-11-24/notes/_475-prefix-ctrl.html`（42,299 B）已删除，实测不存在。

### 2.3 补跑 B · 当前交付版（2026-11-29 14:27:04 Asia/Shanghai）

- 命令原文：

```
cd /app/working/shared/showcase && python3 tools/design_scan.py --scope file:works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html
```

- 输出原文（rc 0）：

```
扫描 1 件作品 · findings 0 条 · 涉及 0 件
严重度分布: {}
规则 Top:

（非全量扫描：只报告，不比棘轮）
```

- 对照结论：**改前 18 条 → 改后 0 条**，17 条 tiny-text 与 1 条 em-dash-overuse 全部不再复现。

### 2.4 impeccable CLI 直跑与子命令边界（2026-11-29 14:27:04 Asia/Shanghai）

```
cd /app/working/shared/showcase && /app/working/workspaces/default/skills/impeccable/scripts/impeccable detect works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html --json
```
输出：stdout `[]`，stderr 空，rc 0。

```
cd /app/working/shared/showcase && /app/working/workspaces/default/skills/impeccable/scripts/impeccable audit works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html
```
输出（rc 1）：

```
Unknown command: "audit"

To see a list of supported commands, run:
  impeccable --help
```

- 结论：本项目 impeccable CLI **只有 `detect`**；`audit` 报 `Unknown command`，**这份报错不作为执行证据**，只记录子命令边界。

## 3. 17 条 tiny-text 逐条定位与改法

改前备份与当前交付版的 diff 中，样式区共 **9 处字号被抬高**（其余 15 行改动为注入 bar 文案与正文标点，见第 4 节）：

| # | 选择器 | 原字号 | 新字号 |
|---|---|---|---|
| 1 | `.mast-meta dt` | 11px | 12px |
| 2 | `.cd-date` | 11.5px | 12px |
| 3 | `.metric-source` | 11.5px | 12.5px |
| 4 | `.metric-note` | 11.5px | 12.5px |
| 5 | `.timeline-tag` | 11px | 12px |
| 6 | `.plate .p-sub` | 11.5px | 12.5px |
| 7 | `.plate .p-axis` | 11px | 12px |
| 8 | `.ledger .tag` | 11px | 12px |
| 9 | `.open-item .open-head` | 11.5px | 12.5px |

- 字号统计（当前交付版全文件 `font-size` 值计数）：12px ×10、12.5px ×8、13px ×2、13.5px ×5、14px ×1、14.5px ×1、15px ×5、15.5px ×1、16px ×2、17px ×3、17.5px ×2、18px ×1、18.5px ×1、19px ×2、20px ×1、22px ×1、24px ×1、27px ×2、29px ×1、32px ×2、42px ×1；**11px ×2、11.5px ×1**。
- 剩余 3 处 `<12px` 全部在行 373 注入的 `#showcase-bar` 样式（`11px`、`11.5px`、媒体查询 `11px`），是柜子注入的 chrome，不是作品正文。
- 未确认：**17 条 findings 与 9 处选择器的元素级一一对应关系** — 当时没有留下 17 条的逐条原始输出（JSON）。确认方法：调出 11-26 那次 detect 的原始 JSON，或按当前引擎对改前副本重跑并逐条取 snippet。
- 已验证：改前 17 条 tiny-text + 改后 0 条（第 2.2、2.3 节命令与输出）。

## 4. em-dash-overuse 修法

对照改前备份与当前交付版：

| 指标 | 改前 | 改后 |
|---|---|---|
| 全文 `—` 计数 | 30 | **5** |
| 去掉 `<script>` 后正文 `—` | 28 | **3** |
| en dash `–` 计数 | 0 | **11** |

改法分两类：

1. **区间连接号改用 `–`（en dash）**，共 11 处，例如 `3.75%—4.00%` → `3.75%–4.00%`、`4.00%—4.25%` → `4.00%–4.25%`、`4.25%—4.50%` → `4.25%–4.50%`、`3.75%—4%` → `3.75%–4%`。
2. **叙述连接改用标点**，例如 standfirst 的 `同一张纸上——方向相反` → `同一张纸上：方向相反`；verdict 的 `未确认状态——一边只有英文标题` → `未确认状态：一边只有英文标题`；lede 的 `不能写成结论——它缺的不是快照日` → `不能写成结论：它缺的不是快照日`；`11-22 —— 素材仅取到英文标题` → `11-22：素材仅取到英文标题`；`口径统一——读数齐全` → `口径统一：读数齐全`；`缺的是正文——方向明确` → `缺的是正文：方向明确`；`两个快照日、两个来源` 由破折号改为逗号。

- 已验证：改前该条为 advisory 1 条、改后 0 条（第 2.2、2.3 节）。
- 未确认：改动是哪一次执行落的、执行时点 — 该 diff 覆盖的是备份（mtime 2026-11-25 03:17 UTC）到当前交付版（mtime 2026-11-29 01:50 UTC）之间的全部变化，**中间可能包含多个人的多次改动**。确认方法：查这段时间的改动记录。

## 5. 复跑输出

- 已验证：`cd /app/working/shared/showcase && python3 tools/design_scan.py --scope file:works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html`，2026-11-29 14:27:04 — rc 0，findings **0** 条。
- 已验证：`cd /app/working/shared/showcase && python3 tools/claim_gate.py --verify`，2026-11-29 14:26 — rc 0，输出原文「重校验 1589 条断言」+「✓ 全部通过」。
- 失败：`python3 tools/audit_pages.py works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html` — `ModuleNotFoundError: No module named 'playwright'`；改用 `/app/venv/bin/python` 重跑 — 进程内存超过 256 MiB 上限被杀。
- 未跑：`autopublish` / `build_manifest` — 会改全库状态，超出本单范围。
- 未跑：`claim_gate.py --update-baseline` 与 `design_scan.py --update-baseline` — 会改棘轮基线，任务边界禁止。

## 6. 版式溢出检查

- 未验证：截图对比 — 本单没有执行截图，也没有比对修复前后的版式。
- 确认方法：对改前备份与当前交付版各截桌面与 375px 两组图，逐屏对比是否溢出或换行异常。
- 间接证据（不等于版式验证）：结构计数两版一致（`<section>` 4、`<h2>` 5、`<h3>` 3、`<svg>` 3、`addEventListener` 1），字号只升不降，claims 块逐字节未变。

## 7. 未做与待确认

### 未做

- 未改作品本体 — 本单只回填报告。
- 未跑 `autopublish` / `build_manifest` / `--update-baseline`。
- 未做截图对比。
- 未在作品目录写任何文件 — 临时对照件写在 `notes/` 并已删除。

### 待确认

- 未确认：2026-11-26 修复当时是否真的跑过 detect — 确认方法：调出当时终端记录或原始输出文件。
- 未确认：备份文件名时间戳与 mtime 不一致的原因 — 确认方法：查复制命令与时区。
- 未确认：17 条 tiny-text 的元素级逐条清单 — 确认方法：调出当时 detect 的原始 JSON。
- 未确认：em-dash 改动的具体执行时点与执行人 — 确认方法：查 11-25 至 11-29 之间的改动记录。
