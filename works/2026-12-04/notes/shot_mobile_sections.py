import asyncio
import os
from playwright.async_api import async_playwright

URL = "file:///app/working/shared/showcase/works/2026-12-04/research/2026-12-04-pqc-migration-eight-giants.html"
OUT = "/app/working/shared/showcase/works/2026-12-04/notes"


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(
            executable_path="/usr/bin/chromium",
            args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 390, "height": 844},
                              device_scale_factor=2)
        await pg.goto(URL, wait_until="load")
        await pg.wait_for_timeout(1200)
        for sel, name in [("#sheet-close", "m-table-close"),
                          ("#chart-midday", "m-chart"),
                          ("#metrics-pqc", "m-metrics"),
                          ("#voices", "m-voices")]:
            el = pg.locator(sel)
            await el.scroll_into_view_if_needed()
            await pg.wait_for_timeout(1400)
            await el.screenshot(path=os.path.join(OUT, "preview-%s.png" % name))
            print("saved", name)
        await b.close()


asyncio.run(main())
