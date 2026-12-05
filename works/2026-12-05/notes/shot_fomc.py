from playwright.sync_api import sync_playwright
BASE = "/app/working/shared/showcase"
URL = "file://" + BASE + "/works/2026-12-05/research/2026-12-05-fomc-december-pricing-pre-nonfarm.html"
OUT = BASE + "/works/2026-12-05/notes/"
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    errs = []
    pg = br.new_page(viewport={"width":390,"height":844}, device_scale_factor=2)
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(URL, wait_until="load", timeout=60000)
    pg.wait_for_timeout(1500)
    pg.evaluate("document.querySelector('.t-readings').scrollIntoView({block:'start'})")
    pg.wait_for_timeout(700)
    pg.screenshot(path=OUT+"shot-fomc-mobile-t1.png")
    pg.evaluate("document.querySelector('.t-repricing').scrollIntoView({block:'start'})")
    pg.wait_for_timeout(700)
    pg.screenshot(path=OUT+"shot-fomc-mobile-t2.png")
    pg2 = br.new_page(viewport={"width":1280,"height":900})
    pg2.goto(URL, wait_until="load", timeout=60000)
    pg2.wait_for_timeout(1500)
    pg2.evaluate("window.scrollTo(0, 2400)")
    pg2.wait_for_timeout(600)
    pg2.screenshot(path=OUT+"shot-fomc-f1.png")
    print("errors:", errs)
    br.close()
