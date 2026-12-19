#!/usr/bin/env python3
"""渲染自测：桌面/手机全页截图 + 控制台错误 + 横向溢出 + 图表/claims 可见性"""
import asyncio, json, sys
from playwright.async_api import async_playwright

F = "file:///app/working/shared/showcase/works/2026-12-17/research/2026-12-17-gold-credit-spread-two-bleed-points.html"
OUT = "/app/working/shared/showcase/works/2026-12-17/notes/"

async def main():
    errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium",
                                    args=["--no-sandbox", "--disable-dev-shm-usage"])
        for name, w, h in [("preview-desktop.png", 1440, 900),
                           ("preview-mobile.png", 390, 844)]:
            pg = await b.new_page(viewport={"width": w, "height": h})
            pg.on("console", lambda m: errs.append(f"{m.type}: {m.text}") if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append(f"pageerror: {e}"))
            await pg.goto(F, wait_until="networkidle")
            await pg.wait_for_timeout(800)
            await pg.evaluate("""async () => {
                document.documentElement.style.scrollBehavior = 'auto';
                for (let y = 0; y < document.body.scrollHeight; y += 400) {
                    window.scrollTo(0, y); await new Promise(r => setTimeout(r, 100));
                }
                const c = document.querySelector('.chart-wrap');
                if (c) c.scrollIntoView({block: 'center'});
                await new Promise(r => setTimeout(r, 1200));
                window.scrollTo(0, 0);
            }""")
            await pg.wait_for_timeout(1000)
            await pg.screenshot(path=OUT + name, full_page=True)
            ov = await pg.evaluate("""() => ({
                scrollW: document.documentElement.scrollWidth,
                clientW: document.documentElement.clientWidth,
                bars: [...document.querySelectorAll('.bar-fill')].map(e =>
                    Math.round(e.getBoundingClientRect().width)),
                charts: [...document.querySelectorAll('.chart-wrap')].map(e => e.className),
                claims: JSON.parse(document.getElementById('claims').textContent).length,
                tables: document.querySelectorAll('table').length,
                metrics: document.querySelectorAll('.metric').length,
                beat: document.querySelector('meta[name=showcase-beat]').content,
                fonts: document.fonts ? document.fonts.status : 'n/a'
            })""")
            print(name, json.dumps(ov, ensure_ascii=False))
            if ov["scrollW"] > ov["clientW"] + 1:
                errs.append(f"{name}: horizontal overflow {ov['scrollW']}>{ov['clientW']}")
            if any(v == 0 for v in ov["bars"]):
                errs.append(f"{name}: some bars have width 0")
            if not all("drawn" in c for c in ov["charts"]):
                errs.append(f"{name}: chart animation not triggered: {ov['charts']}")
            if ov["fonts"] != "loaded":
                errs.append(f"{name}: fonts {ov['fonts']}")
            await pg.close()
        await b.close()
    print("ERRORS:", errs if errs else "none")
    sys.exit(1 if errs else 0)

asyncio.run(main())
