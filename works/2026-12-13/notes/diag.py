#!/usr/bin/env python3
"""定位 detect 报出的两处：小于 12px 的正文、dl 的贴边子元素。"""
import asyncio
from playwright.async_api import async_playwright

PAGE = "file:///app/working/shared/showcase/works/2026-12-13/research/2026-12-13-export-controls-supply-chain-fork.html"

JS = """
() => {
  const out = {tiny: [], dl: null};
  document.querySelectorAll('*').forEach(el=>{
    const cs = getComputedStyle(el);
    const fs = parseFloat(cs.fontSize);
    if(!isFinite(fs) || fs >= 12) return;
    if(!el.textContent.trim()) return;
    const hasChildText = Array.from(el.children).some(c=>c.textContent.trim());
    if(hasChildText) return;
    out.tiny.push({tag: el.tagName, cls: (el.className&&el.className.baseVal!==undefined?el.className.baseVal:el.className)||'',
                   fs: fs, sample: el.textContent.trim().slice(0,28)});
  });
  const dl = document.querySelector('.mast-meta dl');
  if(dl){
    const dr = dl.getBoundingClientRect();
    const kids = [];
    Array.from(dl.querySelectorAll('dt,dd')).forEach(k=>{
      const kr = k.getBoundingClientRect();
      const cs = getComputedStyle(k);
      kids.push({tag:k.tagName, top:+(kr.top-dr.top).toFixed(1), bottom:+(kr.bottom-dr.top).toFixed(1),
                 h:+kr.height.toFixed(1), padB:cs.paddingBottom, padT:cs.paddingTop,
                 borderB:cs.borderBottomWidth, alignSelf:cs.alignSelf});
    });
    out.dl = {dlH:+dr.height.toFixed(1), dlBorderBottom:getComputedStyle(dl).borderBottomWidth, kids};
  }
  return out;
}
"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium",
                                    args=["--no-sandbox","--disable-dev-shm-usage"])
        for w in (1440, 1280, 768, 375):
            ctx = await b.new_context(viewport={"width":w,"height":900})
            pg = await ctx.new_page()
            await pg.goto(PAGE, wait_until="load")
            await pg.wait_for_timeout(600)
            r = await pg.evaluate(JS)
            print(f"--- viewport {w} ---")
            seen = set()
            for t in r['tiny']:
                k = (t['tag'], t['cls'], t['fs'])
                if k in seen: continue
                seen.add(k)
                print("  tiny:", t)
            print("  dl:", r['dl'])
            await ctx.close()
        await b.close()

asyncio.run(main())
