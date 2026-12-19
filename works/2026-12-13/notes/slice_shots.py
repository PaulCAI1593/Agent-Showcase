#!/usr/bin/env python3
"""把整页截图切成可审阅的区块图。"""
import asyncio
from playwright.async_api import async_playwright

PAGE = "file:///app/working/shared/showcase/works/2026-12-13/research/2026-12-13-export-controls-supply-chain-fork.html"
OUT = "/app/working/shared/showcase/works/2026-12-13/notes"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium",
                                    args=["--no-sandbox","--disable-dev-shm-usage"])
        ctx = await b.new_context(viewport={"width":1440,"height":1000}, device_scale_factor=1)
        pg = await ctx.new_page()
        await pg.goto(PAGE, wait_until="load")
        await pg.wait_for_timeout(900)
        await pg.evaluate("document.querySelectorAll('section').forEach(s=>s.classList.add('drawn'))")
        await pg.wait_for_timeout(400)
        # 分段截图：按 section 边界切
        n = await pg.evaluate("document.querySelectorAll('section').length")
        for i in range(n):
            el = pg.locator("section").nth(i)
            await el.screenshot(path=f"{OUT}/sec-{i:02d}.png")
        await pg.locator("header.masthead").screenshot(path=f"{OUT}/sec-00-masthead.png")
        await pg.locator("footer.colophon").screenshot(path=f"{OUT}/sec-99-colophon.png")
        print("sections:", n)
        await ctx.close()
        await b.close()

asyncio.run(main())
