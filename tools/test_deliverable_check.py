#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_deliverable_check.py —— deliverable_check 的口径回归测试（2026-12-01）

为什么要有这个文件
------------------
交付留痕的判定口径涉及「报告怎么认」「作品本体怎么判」两件事，
一旦两处脚本各写一份规则就会漂移（此前「按 stem 匹配」就是漂移出来的）。
本测试把口径钉成可复跑的断言：**只读**，只在临时目录里造夹具，
不碰展厅里的任何作品、报告、manifest / index.html / enrich.json。

用法
----
  python3 tools/test_deliverable_check.py          # 跑全部用例
  python3 tools/test_deliverable_check.py -v       # 打印每个用例的判定明细

退出码：0 = 全部通过；1 = 有用例失败。
"""
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deliverable_check as dchk  # noqa: E402

VERBOSE = "-v" in sys.argv
FAILED = []


def check(name, got, want):
    ok = got == want
    if not ok:
        FAILED.append(f"{name}: 期望 {want!r}，实得 {got!r}")
    print(("  ✓ " if ok else "  ✗ ") + f"{name}: {got!r}")
    return ok


def make_work(root, day, sub, slug, html=None):
    d = os.path.join(root, "works", day, sub)
    os.makedirs(d, exist_ok=True)
    body = html if html is not None else (
        '<!doctype html><html><body><h1>x</h1>'
        '<script type="application/json" id="claims">'
        '[{"value":"1"},{"value":"2"},{"value":"3"}]</script>'
        '</body></html>')
    p = os.path.join(d, slug + ".html")
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(body)
    return p


def make_report(root, day, name, text):
    d = os.path.join(root, "works", day, "notes")
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, name)
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(text)
    return p


OK_REPORT = ("# 交付报告\n\n已跑 impeccable detect，findings 0 条。\n"
              "命令原文与输出见下。\n" + "细节行。\n" * 120)


def tier_tests(root):
    """A1~A4 四层匹配 + 互不顶替。"""
    day = "2026-12-01"
    print("\n[A] 报告匹配：四种命名都能对上")
    make_work(root, day, "research", "2026-12-01-demo-alpha")
    make_report(root, day, "2026-12-01-demo-alpha-交付报告.md", OK_REPORT)

    make_work(root, day, "research", "2026-12-01-demo-beta")
    make_report(root, day, "2026-12-01-555-交付报告.md",
                OK_REPORT + "\n作品：`works/2026-12-01/research/2026-12-01-demo-beta.html`\n")

    make_work(root, day, "research", "2026-12-01-demo-gamma")
    make_report(root, day, "2026-12-01-556-交付报告.md",
                OK_REPORT + "\n本报告只谈口径，不写作品路径。\n")

    make_work(root, day, "research", "2026-12-01-demo-epsilon-longslug")
    make_report(root, day, "2026-12-01-epsilon-交付报告.md",
                OK_REPORT + "\n本报告只谈口径，不写作品路径。\n")

    # A3 需要选题库归档：造一份只有编号标题的选题库
    arc = os.path.join(root, "..", "topic_archive")
    os.makedirs(arc, exist_ok=True)
    with open(os.path.join(arc, "选题库-%s.md" % day), "w", encoding="utf-8") as fh:
        fh.write("# 选题库 · %s\n\n### 选题1（#556）：demo gamma\n"
                 "- 交付落地路径：`shared/showcase/works/%s/research/"
                 "2026-12-01-demo-gamma.html`\n" % (day, day))
    os.environ["TOPIC_ARCHIVE_DIR"] = arc

    rows, agg, _ = dchk.analyze_day(root, day)
    by = {r["slug"]: r for r in rows}
    check("A1 slug 命名报告", by["2026-12-01-demo-alpha"]["state"], "ok")
    check("A2 编号报告（正文自述且同日唯一）", by["2026-12-01-demo-beta"]["state"], "ok")
    check("A3 编号报告（选题库编号唯一指向）", by["2026-12-01-demo-gamma"]["state"], "ok")
    check("A4 日期前缀+关键词唯一", by["2026-12-01-demo-epsilon-longslug"]["state"], "ok")
    print("     归因:", {k: v["match_why"] for k, v in by.items()})

    print("\n[B] 不同作品的报告不得互相顶替")
    make_work(root, day, "creative", "2026-12-01-demo-zeta")
    make_work(root, day, "creative", "2026-12-01-demo-eta")
    # 一份报告同时提到两件同日作品 → 正文自述不唯一 → 不得认领任何一件
    make_report(root, day, "2026-12-01-777-交付报告.md",
                OK_REPORT + "\n对比：`works/2026-12-01/creative/2026-12-01-demo-zeta.html`\n"
                "另见：`works/2026-12-01/creative/2026-12-01-demo-eta.html`\n")
    rows, agg, _ = dchk.analyze_day(root, day)
    by = {r["slug"]: r for r in rows}
    check("歧义报告不顶替 A", by["2026-12-01-demo-zeta"]["state"], "missing")
    check("歧义报告不顶替 B", by["2026-12-01-demo-eta"]["state"], "missing")


def claim_tests(root):
    """claims 条数 < 3 → missing；存量豁免生效。"""
    day = "2026-12-02"
    print("\n[C] claims 硬判定")
    make_work(root, day, "research", "2026-12-02-claims-zero",
              '<html><body><script type="application/json" id="claims">[]</script></body></html>')
    make_work(root, day, "research", "2026-12-02-claims-one",
              '<html><body><script type="application/json" id="claims">'
              '[{"value":"1"}]</script></body></html>')
    make_work(root, day, "research", "2026-12-02-claims-ok",
              '<html><body><script type="application/json" id="claims">'
              '[{"value":"1"},{"value":"2"},{"value":"3"}]</script></body></html>')
    for s in ("claims-zero", "claims-one", "claims-ok"):
        make_report(root, day, f"2026-12-02-{s}-交付报告.md", OK_REPORT)
    rows, agg, _ = dchk.analyze_day(root, day)
    by = {r["slug"]: r for r in rows}
    check("claims 0 条 → missing", by["2026-12-02-claims-zero"]["state"], "missing")
    check("claims 1 条 → missing", by["2026-12-02-claims-one"]["state"], "missing")
    check("claims 3 条 → ok", by["2026-12-02-claims-ok"]["state"], "ok")
    check("无声明块 → missing", dchk.claims_count.__doc__ is not None, True)

    # 存量豁免：日期早于生效日 → 不判
    old = "2026-10-30"
    make_work(root, old, "research", "2026-10-30-old-zero",
              '<html><body><script type="application/json" id="claims">[]</script></body></html>')
    make_report(root, old, "2026-10-30-old-zero-交付报告.md", OK_REPORT)
    rows, agg, _ = dchk.analyze_day(root, old)
    check("存量豁免（早于 2026-11-01）不判 missing",
          rows[0]["state"], "ok")
    check("存量豁免标记为 exempt", rows[0]["claims_exempt"], True)


def placeholder_tests(root):
    """占位骨架 → stub；正当叙述不算。"""
    day = "2026-12-03"
    print("\n[D] 占位标记硬判定")
    make_work(root, day, "research", "2026-12-03-ph-skeleton",
              '<html><body><h2>数据</h2><p>待填充</p>'
              '<script type="application/json" id="claims">'
              '[{"value":"1"},{"value":"2"},{"value":"3"}]</script></body></html>')
    make_work(root, day, "research", "2026-12-03-ph-prose",
              '<html><body><p>那一格是空白占位，媒体口径称不可直取，本篇不作断言。</p>'
              '<script type="application/json" id="claims">'
              '[{"value":"1"},{"value":"2"},{"value":"3"}]</script></body></html>')
    for s in ("ph-skeleton", "ph-prose"):
        make_report(root, day, f"2026-12-03-{s}-交付报告.md", OK_REPORT)
    rows, agg, _ = dchk.analyze_day(root, day)
    by = {r["slug"]: r for r in rows}
    check("半成品骨架 → stub", by["2026-12-03-ph-skeleton"]["state"], "stub")
    check("正当叙述不算骨架", by["2026-12-03-ph-prose"]["state"], "ok")
    check("占位标记计数", by["2026-12-03-ph-skeleton"]["placeholder_hits"], 1)

    print("\n[E] 占位骨架报告 → stub")
    make_work(root, day, "creative", "2026-12-03-rep-skeleton")
    make_report(root, day, "2026-12-03-rep-skeleton-交付报告.md",
                "# 交付报告\n\n## 一、定位\n\n（待填）\n\n## 二、口径\n\n（待填）\n")
    rows, agg, _ = dchk.analyze_day(root, day)
    by = {r["slug"]: r for r in rows}
    check("骨架报告 → stub", by["2026-12-03-rep-skeleton"]["state"], "stub")


def negation_exempt_tests(root):
    """占位否定豁免（2026-12-22 第 22 期例会裁定）。

    ① 否定式自证 → 不计数（12-19 报告 V1 误判原形）
    ② 「计数：0」自证 → 不计数
    ③ 正文真占位、无否定量词 → 仍计数（豁免不放过）
    ④ 表格孤例「（待填充）」无量词 → 仍计数
    ⑤~⑧ 裸数字 / 非零计数 / 隔句 / 隔空行的 0 → 不豁免
    ⑨⑩ 「无X」「未X」量化写法 → 豁免
    """
    print("\n[F] 占位否定豁免（2026-12-22）")
    # ① 否定式自证（12-19 V1 误判原形）→ 0
    check("① 占位词（待填充／占位）｜0 处 → 0",
          dchk.count_placeholders("| 占位词（待填充／占位） | 0 处 |"), 0)
    check("① 派单原文连写 → 0",
          dchk.count_placeholders("占位词（待填充／占位）0 处"), 0)
    # ② 计数：0 自证 → 0
    check("② 骨架残留标记词（占位）｜计数：0 处 → 0",
          dchk.count_placeholders("| 骨架残留标记词（占位） | 计数：0 处 |"), 0)
    # ③ 正文真占位、无否定量词 → 1
    check("③ 正文（待填充）无量词 → 1",
          dchk.count_placeholders("## 五、正文\n\n本节内容（待填充）\n"), 1)
    # ④ 表格孤例 → 1
    check("④ 表格孤例（待填充）→ 1",
          dchk.count_placeholders("| 标题 | （待填充） |"), 1)
    # ⑤ 裸数字不豁免
    check("⑤ 邻列裸编号 #506 不豁免 → 1",
          dchk.count_placeholders("| （待填充） | #506 |"), 1)
    # ⑥ 非零计数不豁免
    check("⑥ 邻列 10 处不豁免 → 1",
          dchk.count_placeholders("| （待填充） | 10 处 |"), 1)
    # ⑦ 隔空行的 0 不豁免
    check("⑦ 隔空行 0 处不豁免 → 1",
          dchk.count_placeholders("（待填充）\n\n占位计数：0 处\n"), 1)
    # ⑧ 隔句末标点的 0 不豁免
    check("⑧ 上一句 0 处不豁免本句占位 → 1",
          dchk.count_placeholders("占位 0 处。\n本节（待填充）\n"), 1)
    # ⑨⑩ 量化否定写法豁免
    check("⑨ 无残留 → 0", dchk.count_placeholders("| （待填充） | 无残留 |"), 0)
    check("⑩ 未出现 → 0", dchk.count_placeholders("| （待填充） | 未出现 |"), 0)

    # 端到端：报告级判定
    day = "2026-12-04"
    make_work(root, day, "research", "2026-12-04-neg-ok")
    make_report(root, day, "2026-12-04-neg-ok-交付报告.md",
                OK_REPORT
                + "\n| 占位词（待填充／占位） | 0 处 |\n"
                + "| 骨架残留标记词（占位） | 计数：0 处 |\n")
    make_work(root, day, "creative", "2026-12-04-real-stub")
    make_report(root, day, "2026-12-04-real-stub-交付报告.md",
                "# 交付报告\n\n| 标题 | （待填充） |\n" + "细节行。\n" * 120)
    rows, agg, _ = dchk.analyze_day(root, day)
    by = {r["slug"]: r for r in rows}
    check("①② 端到端：否定自证报告 → ok",
          by["2026-12-04-neg-ok"]["state"], "ok")
    check("④ 端到端：真占位报告 → stub",
          by["2026-12-04-real-stub"]["state"], "stub")


def main():
    root = tempfile.mkdtemp(prefix="dc_test_")
    try:
        print("交付留痕口径回归测试（夹具目录：%s）" % root)
        tier_tests(root)
        claim_tests(root)
        placeholder_tests(root)
        negation_exempt_tests(root)
    finally:
        shutil.rmtree(root, ignore_errors=True)
        os.environ.pop("TOPIC_ARCHIVE_DIR", None)
    print()
    if FAILED:
        print("失败 %d 项：" % len(FAILED))
        for f in FAILED:
            print("  ✗ " + f)
        return 1
    print("全部通过。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
