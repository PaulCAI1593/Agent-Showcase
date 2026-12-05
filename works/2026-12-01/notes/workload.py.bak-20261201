#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""workload.py —— 派单配额的决策依据（2026-11-29 总指挥优化工作流新增）

为什么要有这个脚本
------------------
原规则是「识别轮每天派 3 单」＋「例会每次派 1-2 研究 + 1-2 创意」，
11-29 实测近 14 天：**日均派单 3.7 件，但日均真正合格（作品>10KB 且留痕齐）只有
2.1 件**，缺口 1.6 件/天全部变成「上了展却没留痕」的事后欠账——配额超出真实
产能约 43%。再多派不会多出作品，只会多出欠账与超时。

判据（全部只读，来自盘上实物，不看 task 状态字段）
------------------------------------------------
* `capacity` ＝ 近 7 日日均**合格**件数（floor）
* `debt`      ＝ 近 3 日中留痕不合格件数（missing + stub + noimp）
* `quota`     ＝ 硬上限 2 － 欠账惩罚 － 产能下调，下限 0

规则
----
1. 硬上限 **2 件/天**（1 研究 + 1 创意），不再放开到 3；
2. `debt >= 3` → 当日配额 **1**（先清欠）；`debt >= 6` → 当日配额 **0**（停派新作品，全力补留痕）；
3. `capacity < 2` → 配额再减 1；
4. 零命中（闸门2 无既有标签交集）选题**不占配额也不派**，一律留池；
5. 例会不再默认派作品单，只在 quota>0 且池内有既有标签命中项时补派。

用法：`python3 tools/workload.py [repo_root] [--json]`
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deliverable_check as dchk          # noqa: E402

HARD_CAP = 2
DEBT_MILD = 3
DEBT_STOP = 6


def main():
    root = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else \
        os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    as_json = "--json" in sys.argv
    rows, tot7, days7 = dchk.scan(root, recent_days=7)
    n_days = max(len(days7), 1)
    capacity = tot7["ok"] / n_days
    recent3 = [d for d in days7[-3:]]
    debt = sum(1 for r in rows if r["day"] in recent3 and r["state"] != "ok")
    works3 = sum(1 for r in rows if r["day"] in recent3)
    quota = HARD_CAP
    if debt >= DEBT_STOP:
        quota = 0
    elif debt >= DEBT_MILD:
        quota = 1
    if capacity < HARD_CAP:
        quota = max(0, quota - 1)
    out = {
        "capacity_per_day": round(capacity, 2),
        "works_7d": tot7["total"],
        "ok_7d": tot7["ok"],
        "bad_7d": tot7["total"] - tot7["ok"],
        "debt_recent3": debt,
        "works_recent3": works3,
        "hard_cap": HARD_CAP,
        "quota_today": quota,
        "reason": "",
    }
    if quota == 0:
        out["reason"] = f"近3日欠账 {debt} 件 ≥ {DEBT_STOP}，停派新作品，先补留痕"
    elif quota == 1 and debt >= DEBT_MILD:
        out["reason"] = f"近3日欠账 {debt} 件，先清欠，今日最多 1 件"
    elif quota == 1:
        out["reason"] = f"日均合格仅 {capacity:.1f} 件 < 上限 {HARD_CAP}，今日降为 1 件"
    else:
        out["reason"] = f"日均合格 {capacity:.1f} 件 ≥ {HARD_CAP} 且无欠账，可派满 {HARD_CAP} 件"
    if as_json:
        print(json.dumps(out, ensure_ascii=False))
        return 0
    print("近 7 日：%d 件作品，合格 %d，不合格 %d；日均合格 %.2f 件"
          % (tot7["total"], tot7["ok"], tot7["total"] - tot7["ok"], capacity))
    print("近 3 日：%d 件作品，其中留痕不合格 %d 件" % (works3, debt))
    print("硬上限 %d 件/天 → **今日配额 %d 件** ｜ %s" % (HARD_CAP, quota, out["reason"]))
    print("（零命中选题不占配额、一律留池；例会不默认派作品单）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
