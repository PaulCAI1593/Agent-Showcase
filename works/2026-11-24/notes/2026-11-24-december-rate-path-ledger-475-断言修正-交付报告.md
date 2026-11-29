# 475 断言修正交付报告 ·《12 月 9 日之前》

- 作品：`works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html`
- 修正时间：2026-11-24 11:1x (Asia/Shanghai)
- 修正范围：只改 1 条声明断言的 `quote` 字段，正文与其它内容未动。

## 改动

- 备份：`works/2026-11-24/notes/2026-11-24-december-rate-path-ledger.html.bak-475-20261124-1110`（38,520 B，改前 sha256 前 16 位 `f1b9eb5dad98cdef`）。
- 第 706 行，`works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html:706`：

```
-    "quote": "-10.73%"
+    "quote": "费城半导体指数跌 10.73%"
```

- `value` 保持 `-10.73%` 不变。本条 quote 为「正文原样片段」，value 保留负号语义。
- `diff` 全文只有这一行：作品字节数 38,520 B → 38,544 B（+24 B）。

## 依据

- 正文原句（第 463 行）：`…纳斯达克综合指数收 22617.73 点，跌 1261.47 点，跌幅 5.28%；费城半导体指数跌 10.73%；英伟达跌 14.01%…`
- 负号由「跌」字承载，正文没有带负号的 `-10.73%`。原 quote 取数值写法，未逐字命中，被 G1 拒绝。
- 新 quote `费城半导体指数跌 10.73%` 是该句的逐字连续片段。

## 验证

- 已验证：`python3 tools/claim_gate.py --verify` — 重校验 1474 条断言，`✓ 全部通过`（rc 0）。
- 已验证：逐条走 `claim_gate` 判定函数（`declared_claims` + `filter_declared`）— 6 条声明的 G1/G2/G4 全部通过，`filter_declared` 保留 6/6。
- 已验证：另 5 条 quote 都是正文原样片段（不在 claims 块内出现）。
  - `91.4%` → 正文 407/438/470/484/512/524/550/571/590/607/673 行
  - `93.2%` → 正文 417/438/483/484/517/550/578/590/608/673 行
  - `22617.73 点` → 正文 463 行
  - `3.75%—4.00%` → 正文 436/491/509 行
  - `6845 点` → 正文 533/673 行
- 已验证：`python3 tools/design_scan.py --scope file:works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html` — findings 18 条（tiny-text 17 warning + em-dash-overuse 1 advisory）。改动前同内容同结果，改动零新增（对照件：改前内容复制为新文件名扫描，同样 18 条）。
- 已验证：`/app/venv/bin/python tools/audit_pages.py works/2026-11-24/research/2026-11-24-december-rate-path-ledger.html` — 巡检 1 件，0 件有问题，`✓ 全部作品页运行时健康`。

## 差异说明（与总指挥所述不一致，需总指挥确认）

- 总指挥报「单件 design_scan findings 0」。当前实测为 18 条，且改前内容也是 18 条。
- 两条 tiny-text 之外的 em-dash 条目在改前同样存在（snippet「28 em-dashes in body text」）。
- 排查结论：findings 与本次改动无关；差异来源是扫描对象或扫描时点，不是作品内容。
  - 证据 A：改前内容复制为 `works/2026-11-24/notes/_ctrlA.html` 后扫描 → 18 条；改后内容复制为 `_ctrlB.html` → 18 条；两份内容仅第 706 行不同。
  - 证据 B：备份文件以 `.bak` 命名扫描 → 只剩 1 条（tiny-text 规则对 `.bak` 命名不触发）。用备份文件做对照会漏掉 17 条 tiny-text。
  - 证据 C：同一引擎 0.1.17 扫描同日另两件作品（china-ai-equity-rewriting-ledger、ai-service-restriction-frontier）→ 0 条。引擎与扫描命令本身正常。
- 未确认：总指挥 11:0x 那次扫描用的路径与参数。确认方法：把那次的完整命令与输出贴回，逐字比对。

## 未做

- 未改作品其它内容 — 派单限定只改这一处。
- 未修 17 条 tiny-text（正文正文级字号 11.5px）与 1 条 em-dash 提示 — 超出本次派单范围。
- 未跑 `autopublish` / `build_manifest` — 全馆收敛由心跳统一做。
- 未 `git push`。
- 未改 `enrich.json` / `manifest.json` — 两者的全馆收敛留给心跳。

## 待确认

- 未确认：是否授权把正文正文级字号由 11.5px 提到 ≥12px（消除 17 条 tiny-text）。确认方法：总指挥给一行指令。
- 未确认：本次 `design_scan` 与总指挥那次「findings 0」的差异是否需要追查。确认方法：总指挥贴回那次命令与输出。
- 未确认：`audit_pages.py` 提示「成品页 173 vs manifest 172」，是否为心跳待收敛项。确认方法：心跳跑完 `build_manifest` 后复查。
