# -*- coding: utf-8 -*-
"""分段截图：逐节抓取，用于人工核对版式。"""
import asyncio, os
from playwright.async_api import async_playwright

BASE = "/app/working/shared/showcase/works/2026-12-18"
OUT_HTML = f"{BASE}/research/2026-12-18-domestic-compute-price-ledger.html"
NOTES = f"{BASE}/notes"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium",
            args=["--allow-file-access-from-files","--no-sandbox","--disable-dev-shm-usage","--font-render-hinting=none"])
        for tag, w, h in [("d", 1440, 1000), ("m", 390, 844)]:
            ctx = await b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1, locale="zh-CN")
            pg = await ctx.new_page()
            await pg.goto("file://" + OUT_HTML, wait_until="load")
            await pg.wait_for_timeout(1200)
            await pg.evaluate("document.querySelectorAll('section').forEach(s=>s.classList.add('drawn'))")
            await pg.wait_for_timeout(600)
            secs = await pg.query_selector_all("header.masthead, section, footer.colophon")
            for i, s in enumerate(secs):
                await s.scroll_into_view_if_needed()
                await pg.wait_for_timeout(180)
                await s.screenshot(path=f"{NOTES}/sec-{tag}-{i:02d}.png")
            await ctx.close()
        await b.close()
    print("sliced", len(os.listdir(NOTES)), "files in notes")

asyncio.run(main())
