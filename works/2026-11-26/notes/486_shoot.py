#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""#486 渲染核验截图（过程材料，落 notes/，不参与缩略图规范）"""
import os
from playwright.sync_api import sync_playwright

ROOT = "/app/working/shared/showcase"
REL = "works/2026-11-26/research/2026-11-26-two-fronts-nov24.html"
OUT = os.path.join(ROOT, "works/2026-11-26/notes")
URL = "file://" + os.path.join(ROOT, REL)


def block(pg, sel, name):
    el = pg.query_selector(sel)
    if not el:
        print("  ! missing", sel)
        return
    el.scroll_into_view_if_needed()
    pg.wait_for_timeout(400)
    el.screenshot(path=os.path.join(OUT, name))
    print("  ok", name)


with sync_playwright() as p:
    b = p.chromium.launch(
        executable_path="/usr/bin/chromium",
        args=["--no-sandbox", "--hide-scrollbars", "--force-device-scale-factor=1"],
    )

    # desktop full
    pg = b.new_page(viewport={"width": 1260, "height": 900})
    pg.goto(URL, wait_until="load")
    pg.wait_for_timeout(1200)

    # 逐屏滚动一次，触发全部 IntersectionObserver（发丝线动效），再回顶截图
    h = pg.evaluate("document.body.scrollHeight")
    y = 0
    while y < h:
        pg.evaluate("window.scrollTo(0, %d)" % y)
        pg.wait_for_timeout(140)
        y += 700
    pg.evaluate("window.scrollTo(0, 0)")
    pg.wait_for_timeout(900)

    pg.screenshot(path=os.path.join(OUT, "486-desktop-full.png"), full_page=True)
    print("  ok 486-desktop-full.png")

    # desktop top
    pg.screenshot(path=os.path.join(OUT, "486-desktop-top.png"))
    print("  ok 486-desktop-top.png")

    # verdict band
    block(pg, ".verdict-band", "486-verdict.png")

    # figures
    for i in range(1, 9):
        block(pg, "#fig-%d" % i, "486-fig%d.png" % i)

    # metrics + table + evidence
    block(pg, "#data", "486-metrics.png")
    block(pg, "#front-a .tbl-wrap", "486-table.png")
    block(pg, "#evid", "486-evidence.png")
    block(pg, "#method", "486-method.png")

    # mobile
    pg2 = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    pg2.goto(URL, wait_until="load")
    pg2.wait_for_timeout(1000)
    h2 = pg2.evaluate("document.body.scrollHeight")
    y2 = 0
    while y2 < h2:
        pg2.evaluate("window.scrollTo(0, %d)" % y2)
        pg2.wait_for_timeout(90)
        y2 += 600
    pg2.evaluate("window.scrollTo(0, 0)")
    pg2.wait_for_timeout(700)
    pg2.screenshot(path=os.path.join(OUT, "486-mobile-full.png"), full_page=True)
    print("  ok 486-mobile-full.png")
    pg2.screenshot(path=os.path.join(OUT, "486-mobile-top.png"))
    print("  ok 486-mobile-top.png")
    block(pg2, "#front-a .tbl-wrap", "486-mobile-table.png")
    block(pg2, "#fig-2", "486-mobile-fig2.png")

    b.close()
print("done")
