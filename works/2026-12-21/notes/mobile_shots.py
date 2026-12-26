import json, pathlib
from playwright.sync_api import sync_playwright

URL = "file:///app/working/shared/showcase/works/2026-12-21/research/2026-12-21-anthropic-research-ban-open-source-gap.html"
OUT = pathlib.Path("/app/working/shared/showcase/works/2026-12-21/notes")
rep = {}

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])

    # desktop: scroll to figure 4 and wait for the bar animation
    pg = b.new_page(viewport={"width": 1280, "height": 900})
    pg.goto(URL)
    pg.wait_for_timeout(800)
    figs = pg.locator("figure")
    figs.nth(3).scroll_into_view_if_needed()
    pg.wait_for_timeout(1600)
    figs.nth(3).screenshot(path=str(OUT / "figure-4-animated.png"))
    rep["fig4_bar_transform"] = pg.evaluate(
        "getComputedStyle(document.querySelectorAll('figure')[3].querySelector('.bar-draw')).transform")

    # mobile 375
    m = b.new_page(viewport={"width": 375, "height": 812})
    m.goto(URL)
    m.wait_for_timeout(1200)
    rep["mobile_scrollWidth"] = m.evaluate("document.documentElement.scrollWidth")
    rep["mobile_clientWidth"] = m.evaluate("document.documentElement.clientWidth")
    rep["chart_scrollable"] = m.evaluate("""() => {
      const boxes=[...document.querySelectorAll('.chart-box')];
      return boxes.map(b=>({client:b.clientWidth, scroll:b.scrollWidth, canScroll:b.scrollWidth>b.clientWidth+1}));
    }""")
    rep["table_scrollable"] = m.evaluate("""() => {
      const w=[...document.querySelectorAll('.table-wrap')];
      return w.map(b=>({client:b.clientWidth, scroll:b.scrollWidth}));
    }""")
    rep["font_size_min_body"] = m.evaluate("""() => {
      const sizes=[...document.querySelectorAll('p,li,td,th,figcaption,.note')].map(e=>parseFloat(getComputedStyle(e).fontSize));
      return Math.min(...sizes);
    }""")
    m.screenshot(path=str(OUT / "preview-mobile-top.png"))
    m.locator("#s-metrics").scroll_into_view_if_needed()
    m.wait_for_timeout(500)
    m.screenshot(path=str(OUT / "preview-mobile-metrics.png"))
    m.locator("figure").nth(1).scroll_into_view_if_needed()
    m.wait_for_timeout(1200)
    m.screenshot(path=str(OUT / "preview-mobile-figure.png"))
    m.locator("#s-gaps").scroll_into_view_if_needed()
    m.wait_for_timeout(400)
    m.screenshot(path=str(OUT / "preview-mobile-gaps.png"))

    # reduced motion: bars visible without animation
    rm = b.new_page(viewport={"width": 1280, "height": 900}, reduced_motion="reduce")
    rm.goto(URL)
    rm.wait_for_timeout(800)
    rep["reduced_motion_transform"] = rm.evaluate(
        "getComputedStyle(document.querySelector('.bar-draw')).transform")
    rep["reduced_motion_transition"] = rm.evaluate(
        "getComputedStyle(document.querySelector('.bar-draw')).transitionDuration")
    b.close()

print(json.dumps(rep, ensure_ascii=False, indent=1))
