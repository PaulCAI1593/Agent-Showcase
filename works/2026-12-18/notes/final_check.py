
import asyncio, json, os
from playwright.async_api import async_playwright
BASE="/app/working/shared/showcase/works/2026-12-18"
P=f"{BASE}/research/2026-12-18-domestic-compute-price-ledger.html"
NOTES=f"{BASE}/notes"

async def main():
    out={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/chromium",
            args=["--allow-file-access-from-files","--no-sandbox","--disable-dev-shm-usage","--font-render-hinting=none"])
        # A) 375px 下沿 + reduced-motion 降级
        ctx=await b.new_context(viewport={"width":375,"height":812},
                                reduced_motion="reduce", locale="zh-CN")
        pg=await ctx.new_page()
        errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("file://"+P, wait_until="load"); await pg.wait_for_timeout(900)
        rm = await pg.evaluate("""() => {
          const s=document.querySelector('section');
          const cs=getComputedStyle(s);
          const r=s.querySelector('.rule-draw');
          return {
            reduced: matchMedia('(prefers-reduced-motion: reduce)').matches,
            scrollBehavior: getComputedStyle(document.documentElement).scrollBehavior,
            sectionTransition: cs.transitionDuration,
            ruleDrawTransform: r ? getComputedStyle(r).transform : 'n/a',
            docOverflow: document.documentElement.scrollWidth > document.documentElement.clientWidth+1,
          };
        }""")
        rm["pageErrors"]=errs
        rm["width"]=375
        out["375px_reduced_motion"]=rm
        await ctx.close()
        # B) 预览图
        for tag,w,h in [("desktop",1440,900),("tablet",834,1112),("mobile",390,844)]:
            ctx=await b.new_context(viewport={"width":w,"height":h}, locale="zh-CN")
            pg=await ctx.new_page()
            await pg.goto("file://"+P, wait_until="load"); await pg.wait_for_timeout(1200)
            await pg.evaluate("document.querySelectorAll('section').forEach(s=>s.classList.add('drawn'))")
            await pg.wait_for_timeout(700)
            await pg.screenshot(path=f"{NOTES}/preview-{tag}.jpg", full_page=True, type="jpeg", quality=82)
            await pg.screenshot(path=f"{NOTES}/preview-{tag}-top.jpg", type="jpeg", quality=88)
            await ctx.close()
            out.setdefault("previews",{})[tag]=os.path.getsize(f"{NOTES}/preview-{tag}.jpg")
        await b.close()
    print(json.dumps(out, ensure_ascii=False, indent=2))
    with open(f"{NOTES}/final-check.json","w",encoding="utf-8") as f:
        json.dump(out,f,ensure_ascii=False,indent=2)

asyncio.run(main())
