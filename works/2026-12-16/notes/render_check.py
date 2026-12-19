#!/usr/bin/env python3
"""渲染自测：桌面/手机全页截图 + 控制台错误 + 横向溢出 + claims 可见性"""
import asyncio, json, re, sys
from playwright.async_api import async_playwright

F = "file:///app/working/shared/showcase/works/2026-12-16/research/2026-12-16-chip-collateral-debt-semi-crash.html"
OUT = "/app/working/shared/showcase/works/2026-12-16/notes/"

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
            # 关闭平滑滚动，逐段滚全页触发动效
            await pg.evaluate("""async () => {
                document.documentElement.style.scrollBehavior = 'auto';
                for (let y = 0; y < document.body.scrollHeight; y += 400) {
                    window.scrollTo(0, y); await new Promise(r => setTimeout(r, 120));
                }
                const c = document.querySelector('.chart-wrap');
                if (c) c.scrollIntoView({block: 'center'});
                await new Promise(r => setTimeout(r, 1200));
                window.scrollTo(0, 0);
            }""")
            await pg.wait_for_timeout(1200)
            await pg.screenshot(path=OUT + name, full_page=True)
            ov = await pg.evaluate("""() => ({
                scrollW: document.documentElement.scrollWidth,
                clientW: document.documentElement.clientWidth,
                bars: [...document.querySelectorAll('.bar-fill')].map(e =>
                    Math.round(e.getBoundingClientRect().width)),
                chartClass: document.querySelector('.chart-wrap').className,
                claims: JSON.parse(document.getElementById('claims').textContent).length,
                fonts: document.fonts ? document.fonts.status : 'n/a'
            })""")
            print(name, json.dumps(ov, ensure_ascii=False))
            if ov["scrollW"] > ov["clientW"] + 1:
                errs.append(f"{name}: horizontal overflow {ov['scrollW']}>{ov['clientW']}")
            if any(v == 0 for v in ov["bars"]):
                errs.append(f"{name}: some bars have width 0")
            await pg.close()
        await b.close()
    print("ERRORS:", errs if errs else "none")
    sys.exit(1 if errs else 0)

asyncio.run(main())
