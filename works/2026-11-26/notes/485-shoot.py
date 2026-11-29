import asyncio, os
from playwright.async_api import async_playwright

PAGE = "file:///app/working/shared/showcase/works/2026-11-26/creative/2026-11-26-ai-compute-supply-ledger.html"
OUT = "/app/working/shared/showcase/works/2026-11-26/notes/preview"
os.makedirs(OUT, exist_ok=True)

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/chromium",
            args=["--allow-file-access-from-files","--no-sandbox","--disable-dev-shm-usage","--font-render-hinting=none"])
        pg = await b.new_page(viewport={"width":1440,"height":960})
        errs=[]
        pg.on("console", lambda m: errs.append(m.type+": "+m.text) if m.type=="error" else None)
        pg.on("pageerror", lambda e: errs.append("pageerror: "+str(e)))
        await pg.goto(PAGE, wait_until="load")
        await pg.wait_for_timeout(1500)
        await pg.screenshot(path=OUT+"/485-desktop-top.png")

        vinfo = await pg.evaluate("""()=>{const v=document.querySelector('#reel-video');
          if(!v) return 'no video';
          return {src:(v.currentSrc||'').slice(0,40), ready:v.readyState, dur:v.duration,
                  w:v.videoWidth, h:v.videoHeight, paused:v.paused, t:v.currentTime};}""")
        print("VIDEO:", vinfo)

        # 总闸
        await pg.click("#switch-btn")
        await pg.wait_for_timeout(1400)
        await pg.screenshot(path=OUT+"/485-desktop-live.png")

        # 时间轴
        await pg.locator("#ch-permit").scroll_into_view_if_needed()
        await pg.wait_for_timeout(1400)
        await pg.evaluate("()=>{const t=document.querySelector('#tl-range');t.value='36';t.dispatchEvent(new Event('input'));}")
        await pg.wait_for_timeout(500)
        await pg.locator("#ch-permit").screenshot(path=OUT+"/485-block-permit.png")

        # 芯片
        await pg.locator("#ch-chip").scroll_into_view_if_needed()
        await pg.wait_for_timeout(1400)
        await pg.click('.tab[data-vendor="decart"]')
        await pg.wait_for_timeout(400)
        await pg.locator("#ch-chip").screenshot(path=OUT+"/485-block-chip.png")

        # 机器
        await pg.locator("#ch-machine").scroll_into_view_if_needed()
        await pg.wait_for_timeout(1400)
        await pg.evaluate("()=>{const t=document.querySelector('#vram-range');t.value='600';t.dispatchEvent(new Event('input'));}")
        await pg.wait_for_timeout(400)
        await pg.locator("#ch-machine").screenshot(path=OUT+"/485-block-machine.png")
        await pg.click('.mode button[data-mode="api"]')
        await pg.wait_for_timeout(400)
        await pg.locator("#ch-machine").screenshot(path=OUT+"/485-block-machine-api.png")

        # 三维
        await pg.locator("#ch-power").scroll_into_view_if_needed()
        await pg.wait_for_timeout(1600)
        await pg.locator("#ch-power").screenshot(path=OUT+"/485-block-power.png")

        # 地图
        await pg.locator("#ch-map").scroll_into_view_if_needed()
        await pg.wait_for_timeout(1400)
        await pg.click('.mapnode[data-node="fab"]')
        await pg.wait_for_timeout(400)
        await pg.locator("#ch-map").screenshot(path=OUT+"/485-block-map.png")

        # 结尾
        await pg.locator("#ch-close").scroll_into_view_if_needed()
        await pg.wait_for_timeout(1400)
        await pg.locator("#ch-close").screenshot(path=OUT+"/485-block-close.png")

        print("desktop overflow:", await pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth"))
        await pg.close()

        pm = await b.new_page(viewport={"width":375,"height":812}, is_mobile=True, has_touch=True)
        await pm.goto(PAGE, wait_until="load")
        await pm.wait_for_timeout(1200)
        await pm.screenshot(path=OUT+"/485-mobile-top.png")
        ow = await pm.evaluate("document.documentElement.scrollWidth")
        cw = await pm.evaluate("document.documentElement.clientWidth")
        print("mobile scrollWidth", ow, "clientWidth", cw)
        # 找出溢出元素
        bad = await pm.evaluate("""()=>{const w=document.documentElement.clientWidth;const out=[];
          document.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();
            if(r.right>w+0.5||r.left<-0.5){out.push(e.tagName+'.'+(e.className&&e.className.baseVal===undefined?e.className:'')+' L'+Math.round(r.left)+' R'+Math.round(r.right));}});
          return out.slice(0,14);}""")
        print("overflow els:", bad)
        await pm.locator("#ch-permit").scroll_into_view_if_needed()
        await pm.wait_for_timeout(1200)
        await pm.screenshot(path=OUT+"/485-mobile-permit.png")
        await pm.close()
        await b.close()
        print("console errors:", errs[:8])

asyncio.run(main())
