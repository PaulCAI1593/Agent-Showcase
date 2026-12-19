# -*- coding: utf-8 -*-
"""渲染自测：在真实浏览器里打开作品页，检查控制台错误、横向溢出与关键元素盒子。"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

BASE = "/app/working/shared/showcase/works/2026-12-18"
OUT_HTML = f"{BASE}/research/2026-12-18-domestic-compute-price-ledger.html"
NOTES = f"{BASE}/notes"
VIEWS = [("desktop", 1440, 900), ("tablet", 834, 1112), ("mobile", 375, 812)]

async def main():
    report = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path="/usr/bin/chromium", args=["--allow-file-access-from-files", "--font-render-hinting=none", "--no-sandbox", "--disable-dev-shm-usage"])
        for name, w, h in VIEWS:
            ctx = await browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=2,
                                            locale="zh-CN")
            page = await ctx.new_page()
            errs, cons = [], []
            page.on("pageerror", lambda e: errs.append(str(e)))
            page.on("console", lambda msg: cons.append(f"{msg.type}: {msg.text}") if msg.type in ("error","warning") else None)
            await page.goto("file://" + OUT_HTML, wait_until="load")
            await page.wait_for_timeout(1200)
            await page.evaluate("document.querySelectorAll('section').forEach(s=>s.classList.add('drawn'))")
            await page.wait_for_timeout(700)
            info = await page.evaluate("""() => {
              const de = document.documentElement;
              const over = [];
              document.querySelectorAll('*').forEach(el => {
                const r = el.getBoundingClientRect();
                if (r.width > 0 && r.right > de.clientWidth + 1) {
                  const inScroller = el.closest('.tbl-wrap');
                  if (!inScroller) over.push(el.tagName + '.' + (el.className||'') + ' right=' + Math.round(r.right));
                }
              });
              const fontOk = getComputedStyle(document.querySelector('h1')).fontFamily;
              const serif = document.fonts.check('16px "Noto Serif SC"');
              const news = document.fonts.check('16px "Newsreader"');
              return {
                scrollW: de.scrollWidth, clientW: de.clientWidth,
                hOverflow: de.scrollWidth > de.clientWidth + 1,
                overflowers: over.slice(0,12),
                docH: de.scrollHeight,
                serifLoaded: serif, newsreaderLoaded: news,
                h1Font: fontOk,
                claims: JSON.parse(document.getElementById('claims').textContent).length,
                sections: document.querySelectorAll('section').length,
                metrics: document.querySelectorAll('.metrics>.metric').length,
                barRows: document.querySelectorAll('.bar').length,
                tblRows: document.querySelectorAll('table.tbl tbody tr').length,
              };
            }""")
            info["pageErrors"] = errs
            info["console"] = cons[:10]
            await page.screenshot(path=f"{NOTES}/preview-{name}.png", full_page=True)
            # top viewport shot
            await page.screenshot(path=f"{NOTES}/shot-{name}-top.png")
            report[name] = info
            await ctx.close()
        await browser.close()
    print(json.dumps(report, ensure_ascii=False, indent=2))
    with open(f"{NOTES}/render-check.json","w",encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

asyncio.run(main())
