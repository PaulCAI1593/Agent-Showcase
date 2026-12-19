#!/usr/bin/env python3
"""prefers-reduced-motion 降级检查：发丝线必须静态可见、动画不参与。"""
import asyncio
from playwright.async_api import async_playwright

PAGE = "file:///app/working/shared/showcase/works/2026-12-13/research/2026-12-13-export-controls-supply-chain-fork.html"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium",
                                    args=["--no-sandbox","--disable-dev-shm-usage"])
        for mode in ["reduce", "no-preference"]:
            ctx = await b.new_context(viewport={"width":1440,"height":900},
                                      reduced_motion=mode)
            pg = await ctx.new_page()
            await pg.goto(PAGE, wait_until="load")
            await pg.wait_for_timeout(800)
            info = await pg.evaluate("""() => {
              const h2 = document.querySelector('h2');
              const cs = getComputedStyle(h2, '::after');
              const firstSection = document.querySelector('section');
              return {
                htmlClass: document.documentElement.className,
                afterTransform: cs.transform,
                afterTransition: cs.transitionProperty,
                afterWidth: cs.width,
                sectionDrawn: firstSection.classList.contains('drawn'),
                scrollBehavior: getComputedStyle(document.documentElement).scrollBehavior
              };
            }""")
            print(mode, '->', info)
            await ctx.close()
        await b.close()

asyncio.run(main())
