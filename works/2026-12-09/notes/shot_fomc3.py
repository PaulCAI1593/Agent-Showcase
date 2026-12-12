import asyncio, sys
from playwright.async_api import async_playwright

URL = "file:///app/working/shared/showcase/works/2026-12-09/research/2026-12-09-fomc-dec-eve-three-ledgers.html"
OUT = "/app/working/shared/showcase/works/2026-12-09/notes/"

async def main():
    errs, pageerr, failed = [], [], []
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/chromium",
                                     args=["--no-sandbox", "--disable-dev-shm-usage"])
        pg = await b.new_page(viewport={"width": 1280, "height": 900})
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: pageerr.append(str(e)))
        pg.on("requestfailed", lambda r: failed.append(r.url))
        await pg.goto(URL, wait_until="networkidle")
        await pg.wait_for_timeout(1200)
        h = await pg.evaluate("document.documentElement.scrollHeight")
        await pg.screenshot(path=OUT + "过程材料-1280-首屏.png")
        # 逐屏截图
        for name, sel in [("关键数据", "section:nth-of-type(2)"),
                          ("通胀账", "section:nth-of-type(3)"),
                          ("定价账", "section:nth-of-type(4)"),
                          ("资产账", "section:nth-of-type(5)"),
                          ("证据", "section:nth-of-type(7)")]:
            el = await pg.query_selector(sel)
            if el:
                await el.screenshot(path=OUT + f"过程材料-1280-{name}.png")
        await pg.screenshot(path=OUT + "过程材料-1280-全页.png", full_page=True)
        # 移动端
        pg2 = await b.new_page(viewport={"width": 390, "height": 844})
        await pg2.goto(URL, wait_until="networkidle")
        await pg2.wait_for_timeout(800)
        await pg2.screenshot(path=OUT + "过程材料-375-首屏.png", full_page=False)
        await b.close()
    print("page_height:", h)
    print("console_errors:", len(errs), errs[:5])
    print("pageerrors:", len(pageerr), pageerr[:5])
    print("requestfailed:", len(failed), failed[:5])

asyncio.run(main())
