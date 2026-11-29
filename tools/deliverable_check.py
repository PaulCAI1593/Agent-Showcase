#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""deliverable_check.py —— 交付留痕判定的**唯一口径**（单一事实源）

为什么单独成模块（2026-11-29 总指挥优化工作流时新增）
----------------------------------------------------
11-26 例会实测：11-23~11-29 的 25 件作品里 **13 件（52%）留痕不合格**
（7 件无报告 / 4 件仅骨架 / 2 件报告里没有 impeccable 记录），而十项硬校验
全绿——因为它**根本不查交付报告**。同时 `verify_deliverables.py` 只按
「作品 slug」匹配报告，作者常写成 `<编号>-交付报告.md`，于是报出一批
**假阳性**（14:05 心跳已记录此缺陷）。

两处若各写一份匹配规则，一定会漂移。故统一到这里，
`autopublish.py`（阶段 7 W3）与 `verify_deliverables.py` 都调本模块。

判定口径（固定，勿在别处复制）
------------------------------
报告 = 该日 `notes/` 下扩展名 .md、文件名含「交付报告」的文件。
匹配 = 满足任一：
  ① 文件名含作品 slug（去 .html）
  ② 文件名含作品编号（从同目录/选题库登记或文件名数字段取得），且该编号可唯一定位到本作品
分级：
  missing  无匹配报告
  stub     匹配到，但 < STUB_BYTES（默认 1200B）——多为「待填」骨架
  noimp    匹配到且非骨架，但全文不含 "impeccable"
  ok       合格
只读保证：本模块只做 scandir / stat / 文本读取，绝不写、改名、删除任何文件。
"""

import os
import re
import glob

STUB_BYTES = 1200
REPORT_KEYWORD = "交付报告"


def _read(path, limit=200000):
    try:
        with open(path, encoding="utf-8", errors="ignore") as fh:
            return fh.read(limit)
    except OSError:
        return ""


def work_slug(name: str) -> str:
    """作品文件名 -> slug（去 .html / 去已知的 .bak/.part 噪声）。"""
    s = name
    if s.endswith(".html"):
        s = s[:-5]
    return s


def codes_for_day(root: str, day: str):
    """从选题库归档里取该日的「编号 -> 交付路径」映射（可选，缺文件不报错）。

    只读。用于让 `<编号>-交付报告.md` 这类命名也能对上作品。
    """
    out = {}
    pat = os.path.join(root, "..", "..", "knowledge", "memory", "archive",
                       "选题库-" + day + ".md")
    pat = os.path.normpath(pat)
    if not os.path.exists(pat):
        return out
    txt = _read(pat, 400000)
    for m in re.finditer(r"(?:#\s*)?(#?\d{3})[^\n]{0,80}?\n(?:[^\n]*\n){0,40}?"
                         r"works/(\d{4}-\d{2}-\d{2})/(?:research|creative)/([\w.\-]+?)\.html",
                         txt):
        code = m.group(1).lstrip("#")
        fname = m.group(3)
        out.setdefault(code, set()).add(fname)
    return out


def match_reports(notes_dir: str, slug: str, code_map=None, code=None):
    """返回与该作品匹配的报告路径列表。"""
    if not os.path.isdir(notes_dir):
        return []
    hits = []
    for name in os.listdir(notes_dir):
        if not name.endswith(".md") or REPORT_KEYWORD not in name:
            continue
        p = os.path.join(notes_dir, name)
        if slug and slug in name:
            hits.append(p)
            continue
        if code and code_map:
            slugs = code_map.get(code) or set()
            if slug in slugs and (re.search(r"(?<!\d)" + re.escape(code) + r"(?!\d)", name)):
                hits.append(p)
    return sorted(set(hits))


def classify(paths):
    """按最「合格」的那份定级：任一报告 ok 即 ok。"""
    if not paths:
        return "missing", 0
    best = "missing"
    mx = 0
    for p in paths:
        try:
            sz = os.path.getsize(p)
        except OSError:
            continue
        mx = max(mx, sz)
        if sz >= STUB_BYTES and "impeccable" in _read(p).lower():
            best = "ok"
            break
        if sz < STUB_BYTES:
            if best in ("missing",):
                best = "stub"
        elif "impeccable" not in _read(p).lower():
            if best != "ok":
                best = "noimp"
        else:
            best = "ok"
    return best, mx


def check_day(root: str, day: str, only_recent=True):
    """扫某日作品，返回 (逐件结果列表, 汇总 dict)。只读。"""
    res = []
    code_map = codes_for_day(root, day)
    slug2code = {}
    for c, ss in code_map.items():
        for s in ss:
            slug2code.setdefault(s, c)
    notes_dir = os.path.join(root, "works", day, "notes")
    for sub in ("research", "creative"):
        d = os.path.join(root, "works", day, sub)
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            if not name.endswith(".html") or ".bak" in name or ".part" in name:
                continue
            slug = work_slug(name)
            code = slug2code.get(slug)
            hits = match_reports(notes_dir, slug, code_map, code)
            state, size = classify(hits)
            res.append({"day": day, "kind": sub, "file": f"works/{day}/{sub}/{name}",
                        "slug": slug, "code": code, "state": state,
                        "report_size": size,
                        "reports": [os.path.basename(h) for h in hits]})
    agg = {k: sum(1 for r in res if r["state"] == k)
           for k in ("ok", "missing", "stub", "noimp")}
    agg["total"] = len(res)
    return res, agg


def scan(root: str, days=None, recent_days=7):
    """扫多日；days=None 时取最近 recent_days 个有作品的日期。"""
    if days is None:
        all_days = sorted(os.path.basename(p) for p in glob.glob(os.path.join(root, "works", "20*"))
                          if os.path.isdir(p))
        days = all_days[-recent_days:]
    rows, tot = [], {k: 0 for k in ("ok", "missing", "stub", "noimp", "total")}
    for day in days:
        r, a = check_day(root, day)
        rows += r
        for k in tot:
            tot[k] += a.get(k, 0)
    return rows, tot, list(days)


if __name__ == "__main__":
    import json
    import sys
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    rows, tot, days = scan(root, recent_days=n)
    print("扫描日期:", ", ".join(days))
    for r in rows:
        if r["state"] != "ok":
            print("  %-8s %7dB  %s  ← %s" % (r["state"], r["report_size"],
                  r["file"].split("works/")[-1], ",".join(r["reports"]) or "(无)"))
    print("汇总:", json.dumps(tot, ensure_ascii=False))
    bad = tot["missing"] + tot["stub"] + tot["noimp"]
    print("不合格 %d / %d 件（%.0f%%）" % (bad, tot["total"],
          (bad / tot["total"] * 100) if tot["total"] else 0))
