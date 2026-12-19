#!/usr/bin/env python3
"""平板视口下的图表容器截图：确认横向滚动容器与 1:1 比例。"""
import asyncio
from playwright.async_api import async_playwright

PAGE = "file:///app/working/shared/showcase/works/2026-12-13/research/2026-12-13-export-controls-supply-chain-fork.html"
OUT = "/app/working/shared/showcase/works/2026-12-13/notes"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium",
                                    args=["--no-sandbox","--disable-dev-shm-usage"])
        for w, tag in [(768, "t"), (375, "m")]:
            ctx = await b.new_context(viewport={"width":w,"height":900})
            pg = await ctx.new_page()
            await pg.goto(PAGE, wait_until="load")
            await pg.wait_for_timeout(800)
            await pg.evaluate("document.querySelectorAll('section').forEach(s=>s.classList.add('drawn'))")
            await pg.wait_for_timeout(300)
            await pg.locator("figure.figure").nth(1).screenshot(path=f"{OUT}/{tag}-fig2.png")
            info = await pg.evaluate("""() => {
              const sc = document.querySelectorAll('.chart-scroll')[1];
              const svg = sc.querySelector('svg.chart');
              const txt = svg.querySelector('text.tick');
              return {scrollW: sc.scrollWidth, clientW: sc.clientWidth,
                      svgW: svg.getBoundingClientRect().width,
                      scrollable: sc.scrollWidth > sc.clientWidth,
                      tickRendered: txt.getBoundingClientRect().height.toFixed(1)};
            }""")
            print(tag, w, info)
            await ctx.close()
        await b.close()

asyncio.run(main())
