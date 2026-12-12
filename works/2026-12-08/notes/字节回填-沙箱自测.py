#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""字节回填-沙箱自测.py —— 在临时目录里验回填契约，不碰展厅真实文件。

验 6 条：
  1. 回填后声明值 == 实测值（bytes_mismatch 归零）
  2. 第二次跑**零改动**（幂等：文件 mtime/内容不变、不新增备份）
  3. 标记行存在，且含原声明值与实测值（不抹痕迹）
  4. 改写前后各落一份 .bak，且落在 works/<日>/notes/（作品目录零备份）
  5. 判定口径不变：ok/missing/stub/noimp/claims_bad/placeholder_bad 计数前后一致
  6. 声明行的表格结构不被标记行截断

用法：python3 works/2026-12-08/notes/字节回填-沙箱自测.py
"""
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))), "tools"))
import deliverable_check as dchk  # noqa: E402

FAILED = []


def check(name, got, want):
    ok = got == want
    if not ok:
        FAILED.append(f"{name}: 期望 {want!r}，实得 {got!r}")
    print(("  ✓ " if ok else "  ✗ ") + f"{name}: {got!r}")
    return ok


HTML = ('<!doctype html><html><head><title>x</title></head><body><h1>x</h1>'
        '<script type="application/json" id="claims">'
        '[{"value":"1"},{"value":"2"},{"value":"3"}]</script>'
        + '<!-- 填充：让作品体量落在真实区间（>10240B，≥ BYTES_MIN=1000） -->\n'
        + ('<p>正文段落。</p>\n' * 400)
        + '</body></html>')


def build(root, day, slug, declared_line):
    d = os.path.join(root, "works", day, "research")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, slug + ".html"), "w", encoding="utf-8") as fh:
        fh.write(HTML)
    nd = os.path.join(root, "works", day, "notes")
    os.makedirs(nd, exist_ok=True)
    rep = os.path.join(nd, slug + "-交付报告.md")
    with open(rep, "w", encoding="utf-8") as fh:
        fh.write("# 交付报告\n\nimpeccable 检查已过。\n\n"
                 "## 验收\n\n" + declared_line + "\n\n| 备注 | 说明 |\n|---|---|\n"
                 "| 其他 | 无 |\n")
    return os.path.join(d, slug + ".html"), rep


def snapshot(root):
    out = {}
    for dp, _dn, fns in os.walk(root):
        for fn in fns:
            p = os.path.join(dp, fn)
            out[os.path.relpath(p, root)] = (os.path.getsize(p),
                                             os.stat(p).st_mtime_ns)
    return out


CASES = [
    ("2026-12-02", "2026-12-02-anthropic-safety-first-cost",
     "| 1 | 作品本体 | `works/2026-12-02/research/2026-12-02-anthropic-safety-first-cost.html` | ✅ 66,385 B（> 10KB） |"),
    ("2026-12-03", "2026-12-03-compute-two-ledgers-supply-glut",
     "作品字节数 **49,544 B > 10,240 B**（`build_manifest.py` 的 `MIN_WORK_BYTES` 阈值），**通过**。"),
    ("2026-12-04", "2026-12-04-robot-affection-ethics",
     "| 成品页 | `works/2026-12-04/creative/2026-12-04-robot-affection-ethics.html` | 129,116 | 单文件 |"),
    ("2026-12-05", "2026-12-05-fomc-december-pricing-pre-nonfarm",
     "- 字节数 **49,445**（`stat -c%s`）；行数 979；远程依赖 0 处"),
    ("2026-12-06", "2026-12-06-nvidia-10q-delay-material-weakness",
     "| 作品字节数 | **62577 B**（门槛 > 10240 B） |"),
]


def main():
    root = tempfile.mkdtemp(prefix="bytes-backfill-test-")
    try:
        print("[A] 逐例回填（5 种书写风格）")
        for day, slug, line in CASES:
            html, rep = build(root, day, slug, line)
            actual = os.path.getsize(html)
            r0, t0, _ = dchk.scan(root, recent_days=7)
            old = [x for x in r0 if x["slug"] == slug][0]
            dchk.backfill_bytes(root, recent_days=7)
            r1, t1, _ = dchk.scan(root, recent_days=7)
            row = [x for x in r1 if x["slug"] == slug][0]
            check(f"{slug[:34]:34s} 声明==实测",
                  row["declared_bytes"], row["actual_bytes"])
            check(f"{slug[:34]:34s} mismatch 归零", row["bytes_mismatch"], False)
            txt = open(rep, encoding="utf-8").read()
            check(f"{slug[:34]:34s} 标记行在",
                  "bytes-backfilled" in txt, True)
            check(f"{slug[:34]:34s} 标记含原值",
                  str(old["declared_bytes"]) in txt, True)
            check(f"{slug[:34]:34s} 标记含实测值",
                  str(row["actual_bytes"]) in txt, True)
            # 判定口径不变
            check(f"{slug[:34]:34s} 判定计数不变",
                  (t0["ok"], t0["missing"], t0["stub"], t0["noimp"],
                   t0["claims_bad"], t0["placeholder_bad"]),
                  (t1["ok"], t1["missing"], t1["stub"], t1["noimp"],
                   t1["claims_bad"], t1["placeholder_bad"]))
            # 备份落在 notes/，作品目录零备份
            nd = os.path.join(root, "works", day, "notes")
            baks = [f for f in os.listdir(nd) if ".bak." in f]
            check(f"{slug[:34]:34s} 前后各一份 .bak", len(baks), 2)
            wd = os.path.join(root, "works", day, "research")
            check(f"{slug[:34]:34s} 作品目录零备份",
                  [f for f in os.listdir(wd) if ".bak" in f], [])
            # 表格结构不被截断：声明行后面仍接表格行
            lines = txt.split("\n")
            li = [i for i, l in enumerate(lines) if ".html" in l or "字节数" in l]
            check(f"{slug[:34]:34s} 声明行仍含新值",
                  any(str(row["actual_bytes"]) in l.replace(",", "")
                      or f"{row['actual_bytes']:,}" in l for l in lines), True)

        print("[B] 幂等：第二次跑零改动")
        snap1 = snapshot(root)
        rep2 = dchk.backfill_bytes(root, recent_days=7)
        snap2 = snapshot(root)
        check("第二次回填改动数", rep2["summary"]["changed"], 0)
        check("第二次回填不新增备份", snap1 == snap2, True)

        print("[C] 表结构：标记插在整表之后，表格不被截断")
        day, slug, line = CASES[4]
        txt = open(os.path.join(root, "works", day, "notes",
                                slug + "-交付报告.md"), encoding="utf-8").read()
        lines = txt.split("\n")
        decl = [i for i, l in enumerate(lines) if "作品字节数" in l][0]
        mark = [i for i, l in enumerate(lines) if "bytes-backfilled" in l][0]
        check("标记在声明行之后", mark > decl, True)
        check("声明行与标记之间无表格行断裂",
              all(not lines[i].lstrip().startswith("|")
                  for i in range(decl + 1, mark)), True)

        print("[D] 三类改写对象的区分（复述改 / 历史不改 / 原始输出不改）")
        root2 = tempfile.mkdtemp(prefix="bytes-backfill-test2-")
        try:
            day, slug = "2026-12-09", "2026-12-09-case"
            d = os.path.join(root2, "works", day, "research")
            os.makedirs(d)
            with open(os.path.join(d, slug + ".html"), "w", encoding="utf-8") as fh:
                fh.write(HTML)
            nd = os.path.join(root2, "works", day, "notes")
            os.makedirs(nd)
            rep = os.path.join(nd, slug + "-交付报告.md")
            body = (
                "# 交付报告\n\nimpeccable 检查已过。\n\n"
                "| 作品字节数 | **49,445 B**（门槛 > 10240 B） |\n"
                "\n"
                "| 清单 | 字节数 |\n|---|---|\n"
                "| 作品 `%s.html` | **49,445 B** |\n"          # ← 同值复述：应改
                "\n"
                "```\n"
                "-rw-r--r-- 1 root root 49445 Dec  5 08:14 works/%s/%s.html\n"
                "```\n"                                          # ← 原始输出：不应改
                "\n"
                "- 接手时作品文件 `%s.html` = 80,010 B / 65 行\n"  # ← 历史值：不应改
                "\n"
                "impeccable 收尾。\n")
            with open(rep, "w", encoding="utf-8") as fh:
                fh.write(body % (slug, day, slug, slug))
            actual = os.path.getsize(os.path.join(d, slug + ".html"))
            r = dchk.backfill_bytes(root2, recent_days=7)
            check("回填命中 1 件", r["summary"]["changed"], 1)
            new = open(rep, encoding="utf-8").read()
            check("主声明已改", ("%s B" % f"{actual:,}") in new
                  or ("%s B" % actual) in new, True)
            check("同值复述已改（清单表）",
                  ("| 作品 `%s.html` | **%s B** |" % (slug, actual)) in new
                  or ("| 作品 `%s.html` | **%s B** |" % (slug, f"{actual:,}")) in new,
                  True)
            check("围栏 ls -l 原始输出未动", "49445 Dec  5 08:14" in new, True)
            check("历史值 80,010 未动", "80,010 B" in new, True)
            check("标记行数 = 2", new.count("bytes-backfilled"), 2)
            rr = dchk.backfill_bytes(root2, recent_days=7)
            check("幂等：第二次零改动", rr["summary"]["changed"], 0)
        finally:
            shutil.rmtree(root2, ignore_errors=True)
    finally:
        shutil.rmtree(root, ignore_errors=True)
    print()
    if FAILED:
        print("失败 %d 项：" % len(FAILED))
        for f in FAILED:
            print("  ! " + f)
        return 1
    print("全部通过。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
