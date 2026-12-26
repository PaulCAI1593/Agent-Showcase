
from playwright.sync_api import sync_playwright
URL="file:///app/working/shared/showcase/works/2026-12-22/creative/2026-12-22-token-double11-market.html"
OUT="/app/working/shared/showcase/works/2026-12-22/notes"
def st(pg, sel):
    return pg.locator(sel).first.evaluate("el=>getComputedStyle(el).visibility")
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1280,"height":900})
    pg.goto(URL); pg.wait_for_timeout(800)
    pg.locator("#rack").scroll_into_view_if_needed(); pg.wait_for_timeout(400)
    print("before scan: val", st(pg,".item .val"), "| ph", st(pg,".item .ph"), "| meta", st(pg,".item .meta"))
    print("reticle:", st(pg,".reticle"))
    pg.screenshot(path=f"{OUT}/check-before-scan.png")
    pg.get_by_role("button", name="豆包装 日耗，未扫码，激活后显示价格").click()
    pg.wait_for_timeout(900)
    print("after scan: val", st(pg,".item .val"), "| ph", st(pg,".item .ph"), "| meta", st(pg,".item .meta"))
    pg.screenshot(path=f"{OUT}/check-after-scan.png")
    b.close()
