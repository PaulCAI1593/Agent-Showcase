
from playwright.sync_api import sync_playwright
OUT="/app/working/shared/showcase/works/2026-12-22/notes"
URL="file:///app/working/shared/showcase/works/2026-12-22/creative/2026-12-22-token-double11-market.html"
NAMES=["豆包装 日耗，未扫码，激活后显示价格","字节 大模型年账，未扫码，激活后显示价格","天猫 词元成交额，未扫码，激活后显示价格","京东 词元搜索量，未扫码，激活后显示价格"]

def scan_all(pg):
    for n in NAMES:
        pg.get_by_role("button", name=n).click()

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1280,"height":900})
    pg.goto(URL); pg.wait_for_timeout(1500)
    pg.screenshot(path=f"{OUT}/preview-desktop-01-top.png")
    pg.screenshot(path=f"{OUT}/preview-desktop-full.png", full_page=True)
    scan_all(pg)
    pg.wait_for_timeout(900)
    pg.get_by_label("结账，打印收银小票").click()
    pg.wait_for_timeout(2600)
    pg.screenshot(path=f"{OUT}/preview-desktop-02-receipt.png", full_page=True)

    mob=b.new_page(viewport={"width":375,"height":812})
    mob.goto(URL); mob.wait_for_timeout(1200)
    mob.screenshot(path=f"{OUT}/preview-mobile-01-top.png")
    mob.screenshot(path=f"{OUT}/preview-mobile-full.png", full_page=True)
    sw=mob.evaluate("document.documentElement.scrollWidth")
    cw=mob.evaluate("document.documentElement.clientWidth")
    print("mobile scrollWidth",sw,"clientWidth",cw,"hscroll:",sw>cw)
    scan_all(mob)
    mob.get_by_label("结账，打印收银小票").click()
    mob.wait_for_timeout(2600)
    mob.screenshot(path=f"{OUT}/preview-mobile-02-receipt.png", full_page=True)
    print("mobile receipt visible:", mob.get_by_text("词元大卖场").is_visible())

    quiet=b.new_page(viewport={"width":1280,"height":900}, reduced_motion="reduce")
    quiet.goto(URL); quiet.wait_for_timeout(800)
    scan_all(quiet)
    quiet.get_by_label("结账，打印收银小票").click()
    quiet.wait_for_timeout(600)
    print("reduced-motion receipt visible:", quiet.get_by_text("词元大卖场").is_visible())
    quiet.screenshot(path=f"{OUT}/preview-reduced-motion.png", full_page=True)
    b.close()
print("done")
