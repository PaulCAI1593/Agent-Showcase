#!/usr/bin/env python3
"""窄屏元素级截图：元信息区、堆叠表格、图表容器。"""
import asyncio
from playwright.async_api import async_playwright

PAGE = "file:///app/working/shared/showcase/works/2026-12-13/research/2026-12-13-export-controls-supply-chain-fork.html"
OUT = "/app/working/shared/showcase/works/2026-12-13/notes"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium",
                                    args=["--no-sandbox","--disable-dev-shm-usage"])
        ctx = await b.new_context(viewport={"width":375,"height":812}, device_scale_factor=2)
        pg = await ctx.new_page()
        await pg.goto(PAGE, wait_until="load")
        await pg.wait_for_timeout(900)
        await pg.evaluate("document.querySelectorAll('section').forEach(s=>s.classList.add('drawn'))")
        await pg.wait_for_timeout(300)
        await pg.locator("aside.mast-meta").screenshot(path=f"{OUT}/m-meta.png")
        # 表一 的第一个表格容器（含堆叠布局）
        await pg.locator(".table-wrap").first.screenshot(path=f"{OUT}/m-table.png")
        # 图 2 容器（窄屏横向滚动）
        await pg.locator("figure.figure").nth(1).screenshot(path=f"{OUT}/m-fig2.png")
        # 检查堆叠布局是否生效
        info = await pg.evaluate("""() => {
          const tw = document.querySelector('.table-wrap');
          const thead = tw.querySelector('thead');
          const td = tw.querySelector('tbody td');
          const lbl = tw.querySelector('.cell-label');
          return {
            wrapW: tw.clientWidth,
            theadDisplay: getComputedStyle(thead).display,
            tdDisplay: getComputedStyle(td).display,
            cellLabelDisplay: lbl ? getComputedStyle(lbl).display : 'none',
            tableMinWidth: getComputedStyle(tw.querySelector('table')).minWidth
          };
        }""")
        print(info)
        await ctx.close()
        await b.close()

asyncio.run(main())
