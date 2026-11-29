import asyncio
from playwright.async_api import async_playwright
PAGE="file:///app/working/shared/showcase/works/2026-11-26/creative/2026-11-26-ai-compute-supply-ledger.html"
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/chromium",args=["--allow-file-access-from-files","--no-sandbox"])
        pg=await b.new_page(viewport={"width":1440,"height":1000})
        await pg.goto(PAGE,wait_until="load"); await pg.wait_for_timeout(800)
        await pg.locator("#ch-permit").scroll_into_view_if_needed()
        await pg.wait_for_timeout(1500)
        for sel in [".readout",".readout__block.is-on",".readout__metrics",".quota",".ruler"]:
            info=await pg.evaluate("""(s)=>{const e=document.querySelector(s);if(!e)return null;const c=getComputedStyle(e);const r=e.getBoundingClientRect();return {op:c.opacity,disp:c.display,vis:c.visibility,h:r.height,w:r.width,top:Math.round(r.top),cls:e.className};}""", sel)
            print(sel, info)
        # 哪个 rv 还没有 is-in
        noin=await pg.evaluate("()=>Array.from(document.querySelectorAll('.rv')).filter(e=>!e.classList.contains('is-in')).map(e=>e.className+'@'+Math.round(e.getBoundingClientRect().top))")
        print("no is-in:", noin)
        print("scrollY", await pg.evaluate("window.scrollY"))
        await b.close()
asyncio.run(main())
