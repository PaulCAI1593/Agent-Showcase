#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_deliverables.py —— 包装层超时的核销出口（只读清点）

用途
----
包装层报 `Task timed out after 3600s` / `Max iterations` / 模型流超时时，
产物往往已在盘。本脚本按**验收口径固定**清点某一天的交付实况，
给心跳与例会**一行核销**，不再人工去数文件。

验收口径（2026-11-26 技枢包十六固化，与派单模板两处同文）
----------------------------------------------------------
只看两件事，task 状态字段一律不作成功依据：
  1. 交付路径文件是否**长大过 10KB**
  2. **交付报告是否在位**（该日 `notes/` 下含作品 slug 且含「交付报告」的 .md）

只读保证
--------
本脚本只做 `os.scandir` / `os.stat`，不打开任何文件写入，不创建、
不改名、不删除任何文件。不改 manifest / index.html / enrich.json。
已验证：跑前后 `find works/ -printf "%p %s %T@"` 指纹完全一致。

时效注意
--------
例会与 `autopublish.sh` 收敛运行期间，作品文件会被搬移或重写，
核销结果会随收敛变化。建议在收敛静默窗口（180 秒无写入）后跑；
一次核销只作当次读数，不作历史凭据。

用法
----
  python3 tools/verify_deliverables.py                    # 默认今天
  python3 tools/verify_deliverables.py --date 2026-11-25  # 指定一天
  python3 tools/verify_deliverables.py --days 5           # 最近 5 天
  python3 tools/verify_deliverables.py --date 2026-11-25 --json

退出码
------
  0 = 该日齐（作品全部 >10KB 且报告全部在位），或该日无交付目录
  1 = 有缺留痕（作品缺报告 / 作品未长大 / 报告无对应作品）
  2 = 参数错误，或显式 --date 指向的目录不存在
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone

TZ = timezone(timedelta(hours=8))
DEFAULT_ROOT = "/app/working/shared/showcase/works"
MIN_BYTES = 10 * 1024  # 验收口径：长大过 10KB
REPORT_KEYWORD = "交付报告"


def work_files(day_dir: str):
    """作品 = {research,creative}/ 下的 .html（排除分片与备份）。"""
    out = []
    for sub in ("research", "creative"):
        d = os.path.join(day_dir, sub)
        if not os.path.isdir(d):
            continue
        with os.scandir(d) as it:
            for e in sorted(it, key=lambda x: x.name):
                if not e.is_file() or not e.name.endswith(".html"):
                    continue
                if ".part" in e.name or ".bak" in e.name or e.name.startswith("."):
                    continue
                st = e.stat()
                out.append({
                    "type": sub,
                    "name": e.name,
                    "slug": e.name[:-5],
                    "path": e.path,
                    "bytes": st.st_size,
                    "mtime": datetime.fromtimestamp(st.st_mtime, TZ),
                })
    return out


def report_files(day_dir: str):
    """报告 = notes/ 下的 .md，名字含「交付报告」。"""
    d = os.path.join(day_dir, "notes")
    out = []
    if not os.path.isdir(d):
        return out
    with os.scandir(d) as it:
        for e in sorted(it, key=lambda x: x.name):
            if not e.is_file() or not e.name.endswith(".md"):
                continue
            if REPORT_KEYWORD not in e.name:
                continue
            st = e.stat()
            out.append({
                "name": e.name,
                "path": e.path,
                "bytes": st.st_size,
                "mtime": datetime.fromtimestamp(st.st_mtime, TZ),
            })
    return out


def check_day(root: str, day: str, required: bool = False) -> dict:
    day_dir = os.path.join(root, day)
    if not os.path.isdir(day_dir):
        # 显式指定日期却无目录 = 错误；--days 扫描时的空日 = 正常「无交付」
        if required:
            return {"date": day, "error": f"目录不存在: {day_dir}", "code": 2}
        return {"date": day, "exists": False, "works": 0, "grown_over_10kb": 0,
                "reports_present": 0, "missing_report": [], "not_grown": [],
                "orphan_reports": [], "clean": True, "detail": []}

    works = work_files(day_dir)
    reports = report_files(day_dir)

    # 匹配与分级一律走 tools/deliverable_check.py（唯一口径，2026-11-29 起；
    # 2026-12-01 扩为四层匹配：slug 名 / 编号名 / 正文自述 / 日期+关键词）。
    # 原实现只按 `slug in 报告名` 匹配，作者写成 `<编号>-交付报告.md` 时会被
    # 误报「缺留痕」+ 报告沦为 orphan（14:05 心跳已记为假阳性缺陷）。
    try:
        import deliverable_check as dchk
    except Exception as _e:                      # 缺模块时退回旧口径，不阻断核销
        dchk = None

    rows = []
    missing_report = []
    not_grown = []
    work_of_report = {}
    for w in works:
        if dchk:
            hits = dchk.match_work_reports(root, day, w["slug"])
            grade, gsize = dchk.classify([h["path"] for h in hits])
        else:
            hits = [{"name": r["name"], "path": r["path"], "bytes": r["bytes"]}
                    for r in reports if w["slug"] in r["name"]]
            grade = "ok" if hits else "missing"
            why = ["旧口径：文件名含 slug"]
        for h in hits:
            work_of_report.setdefault(h["path"], []).append(w["slug"])
        ok_size = w["bytes"] > MIN_BYTES
        ok_report = grade == "ok"          # 骨架/无记录不再算合格（旧口径只判存在）
        rows.append({
            "type": w["type"], "slug": w["slug"], "bytes": w["bytes"],
            "grown_over_10kb": ok_size, "report_present": ok_report,
            "report_grade": grade,
            "match_why": sorted({h.get("why", "") for h in hits}),
            "reports": [h["name"] for h in hits],
        })
        if grade != "ok":
            missing_report.append(f'{w["slug"]}[{grade}]')
        if not ok_size:
            not_grown.append(f'{w["slug"]} ({w["bytes"]}B)')

    # 「报告无作品」判定走**全库**口径：一份报告若在别的日期目录下、但确实对应
    # 某件作品，就不算孤儿（错日副本是真实存在过的写法，旧口径会误报）。
    if dchk:
        try:
            global_map = dchk.match_all_reports(root)
        except Exception:
            global_map = {}
        orphan_reports = [r["name"] for r in reports
                          if not global_map.get(r["path"])]
    else:
        orphan_reports = [r["name"] for r in reports
                          if r["path"] not in work_of_report]

    n = len(works)
    n_grown = sum(1 for r in rows if r["grown_over_10kb"])
    n_report = sum(1 for r in rows if r["report_present"])
    clean = (n > 0 and n_grown == n and n_report == n and not orphan_reports)

    return {
        "date": day,
        "works": n,
        "grown_over_10kb": n_grown,
        "reports_present": n_report,
        "missing_report": missing_report,
        "not_grown": not_grown,
        "orphan_reports": orphan_reports,
        "clean": clean,
        "detail": rows,
    }


def one_line(r: dict) -> str:
    if "error" in r:
        return f'核销 {r["date"]} · 失败：{r["error"]}'
    if r.get("exists") is False:
        return f'核销 {r["date"]} · 无交付目录（该日无作品）'
    verdict = "✅齐" if r["clean"] else "⚠缺留痕"
    parts = [
        f'核销 {r["date"]}',
        f'作品 {r["works"]}',
        f'>10KB {r["grown_over_10kb"]}/{r["works"]}',
        f'报告在位 {r["reports_present"]}/{r["works"]}',
        f'缺报告 {len(r["missing_report"])}',
        f'未长大 {len(r["not_grown"])}',
        f'报告无作品 {len(r["orphan_reports"])}',
        verdict,
    ]
    return " · ".join(parts)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="只读清点某日交付实况（作品 >10KB 数 / 报告在位数 / 缺留痕清单）")
    ap.add_argument("--date", help="YYYY-MM-DD，默认今天（Asia/Shanghai）")
    ap.add_argument("--days", type=int, default=1, help="查最近 N 天（含今天），默认 1")
    ap.add_argument("--root", default=DEFAULT_ROOT, help=f"作品根目录，默认 {DEFAULT_ROOT}")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    args = ap.parse_args(argv)

    if args.date:
        try:
            base = datetime.strptime(args.date, "%Y-%m-%d")
        except ValueError:
            print(f"错误：--date 需为 YYYY-MM-DD，收到 {args.date!r}", file=sys.stderr)
            return 2
        days = [base.date()]
    else:
        today = datetime.now(TZ).date()
        days = [today - timedelta(days=i) for i in range(args.days - 1, -1, -1)]

    if not os.path.isdir(args.root):
        print(f"错误：作品根目录不存在 {args.root}", file=sys.stderr)
        return 2

    required = bool(args.date)  # 显式 --date：目录缺失算错误；--days 扫描不算
    results = [check_day(args.root, d.isoformat(), required=required) for d in days]

    if any("error" in r for r in results):
        for r in results:
            if "error" in r:
                print(f'错误：{r["error"]}', file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0 if all(r.get("clean") for r in results) else 1

    for r in results:
        print(one_line(r))
        if "error" in r:
            continue
        if r["missing_report"]:
            print("  缺留痕（作品在盘、报告未落）：")
            for s in r["missing_report"]:
                print(f"    - {s}")
        if r["not_grown"]:
            print("  未长大过 10KB：")
            for s in r["not_grown"]:
                print(f"    - {s}")
        if r["orphan_reports"]:
            print("  报告在位但无对应作品：")
            for s in r["orphan_reports"]:
                print(f"    - {s}")
        if r["clean"]:
            print("  逐件明细：")
            for d in r["detail"]:
                print(f'    - [{d["type"]}] {d["slug"]} {d["bytes"]:,}B '
                      f'reports={len(d["reports"])}')

    return 0 if all(r.get("clean") for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
