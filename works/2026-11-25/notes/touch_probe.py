from playwright.sync_api import sync_playwright
PAGE = "/app/working/shared/showcase/works/2026-11-25/creative/2026-11-25-cobalt-swift-cutoff.html"
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    for label, kw in [("touch", {"has_touch": True, "is_mobile": True}), ("mouse", {})]:
        ctx = br.new_context(viewport={"width":375,"height":812}, **kw)
        pg = ctx.new_page()
        pg.goto("file://"+PAGE, wait_until="load"); pg.wait_for_timeout(2400)
        pg.locator("#tl-range").scroll_into_view_if_needed(); pg.wait_for_timeout(400)
        b = pg.locator("#tl-range").bounding_box()
        y = b["y"] + b["height"]/2
        results = []
        for frac in (0.0, 0.26, 0.51, 0.76, 1.0):
            x = b["x"] + max(2, min(b["width"]-2, b["width"]*frac))
            if label == "touch":
                pg.touchscreen.tap(x, y)
            else:
                pg.mouse.click(x, y)
            pg.wait_for_timeout(350)
            results.append(pg.eval_on_selector("#tl-range", "e=>e.value"))
        cap = pg.eval_on_selector("#tl-caption .cap:not([hidden]) .cap-place", "e=>e.textContent.trim()")
        print(label, "taps ->", results, "| caption:", cap)
        ctx.close()
    br.close()
