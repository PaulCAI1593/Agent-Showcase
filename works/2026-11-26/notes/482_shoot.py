#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""#482 渲染核验截图（过程材料，落 notes/，不参与缩略图规范）"""
import os
from playwright.sync_api import sync_playwright

ROOT = "/app/working/shared/showcase"
REL = "works/2026-11-26/research/2026-11-26-nvidia-giveback-volatility.html"
OUT = os.path.join(ROOT, "works/2026-11-26/notes")
URL = "file://" + os.path.join(ROOT, REL)


def block(pg, sel, name):
    el = pg.query_selector(sel)
    if not el:
        print("  ! missing", sel)
        return
    el.scroll_into_view_if_needed()
    pg.wait_for_timeout(350)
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
    pg.screenshot(path=os.path.join(OUT, "482-desktop-full.png"), full_page=True)
    print("  ok 482-desktop-full.png")

    # desktop top
    pg.screenshot(path=os.path.join(OUT, "482-desktop-top.png"))
    print("  ok 482-desktop-top.png")

    # section blocks
    block(pg, "#data", "482-block-data.png")
    block(pg, "#sway", "482-block-sway.png")
    block(pg, "#rates", "482-block-rates.png")
    block(pg, "#china", "482-block-china.png")
    block(pg, "#countdown", "482-block-countdown.png")

    # console errors
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.reload(wait_until="load")
    pg.wait_for_timeout(800)
    print("  pageerrors:", errs)
    pg.close()

    # mobile 375
    m = b.new_page(viewport={"width": 375, "height": 812}, device_scale_factor=2)
    m.goto(URL, wait_until="load")
    m.wait_for_timeout(1000)
    m.screenshot(path=os.path.join(OUT, "482-mobile-full.png"), full_page=True)
    print("  ok 482-mobile-full.png")
    m.screenshot(path=os.path.join(OUT, "482-mobile-top.png"))
    print("  ok 482-mobile-top.png")

    # horizontal overflow check on mobile
    ow = m.evaluate("document.documentElement.scrollWidth")
    cw = m.evaluate("document.documentElement.clientWidth")
    print("  mobile scrollWidth=%s clientWidth=%s overflow=%s" % (ow, cw, ow > cw))
    m.close()
    b.close()
print("done")
