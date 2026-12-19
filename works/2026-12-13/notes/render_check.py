#!/usr/bin/env python3
"""渲染检查：多视口截图 + 对比度 + 横向溢出 + 图表可见性。"""
import asyncio, json, sys
from playwright.async_api import async_playwright

PAGE = "file:///app/working/shared/showcase/works/2026-12-13/research/2026-12-13-export-controls-supply-chain-fork.html"
OUT = "/app/working/shared/showcase/works/2026-12-13/notes"

VIEWPORTS = [("desktop", 1440, 1000), ("tablet", 768, 1000), ("mobile", 375, 812)]

CONTRAST_JS = """
() => {
  function lum(rgb){
    const m = rgb.match(/rgba?\\(([^)]+)\\)/); if(!m) return null;
    const p = m[1].split(',').map(s=>parseFloat(s.trim()));
    if(p.length>3 && p[3]===0) return null;
    const f = v => { v/=255; return v<=0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055,2.4); };
    return 0.2126*f(p[0]) + 0.7152*f(p[1]) + 0.0722*f(p[2]);
  }
  function bg(el){
    let n = el;
    while(n && n !== document.documentElement){
      const c = lum(getComputedStyle(n).backgroundColor);
      if(c !== null) return c;
      n = n.parentElement;
    }
    return lum(getComputedStyle(document.body).backgroundColor) ?? 1;
  }
  const out = [];
  const seen = new Set();
  document.querySelectorAll('p,span,td,th,div,li,cite,figcaption,text,h1,h2,h3,caption').forEach(el=>{
    const t = (el.textContent||'').trim();
    if(!t || t.length>90) return;
    if(el.children.length && !['SPAN','CITE','TEXT','LI','CAPTION'].includes(el.tagName)) return;
    const cs = getComputedStyle(el);
    if(cs.visibility==='hidden'||cs.display==='none') return;
    const fg = lum(cs.color); const b = bg(el);
    if(fg===null||b===null) return;
    const ratio = (Math.max(fg,b)+0.05)/(Math.min(fg,b)+0.05);
    const size = parseFloat(cs.fontSize);
    const bold = parseInt(cs.fontWeight,10)>=700;
    const large = size>=24 || (size>=18.66 && bold);
    const need = large ? 3.0 : 4.5;
    const key = cs.color+'|'+Math.round(ratio*100)+'|'+el.tagName;
    if(ratio < need && !seen.has(key)){
      seen.add(key);
      out.push({tag:el.tagName, cls:el.className&&el.className.baseVal!==undefined?el.className.baseVal:el.className,
                color:cs.color, size:size, weight:cs.fontWeight, ratio:Math.round(ratio*100)/100, need,
                text:t.slice(0,60)});
    }
  });
  return out;
}
"""

OVERFLOW_JS = """
() => {
  const docW = document.documentElement.clientWidth;
  const bad = [];
  document.querySelectorAll('body *').forEach(el=>{
    const r = el.getBoundingClientRect();
    if(r.width===0||r.height===0) return;
    if(r.right > docW + 1.5){
      const cs = getComputedStyle(el);
      // 允许内部可横向滚动的容器
      let p = el.parentElement, scrollable=false;
      while(p){ const o=getComputedStyle(p).overflowX; if(o==='auto'||o==='scroll'){scrollable=true;break;} p=p.parentElement; }
      if(scrollable) return;
      bad.push({tag:el.tagName, cls:(el.className&&el.className.baseVal!==undefined?el.className.baseVal:el.className)||'',
                right:Math.round(r.right), docW});
    }
  });
  return {docW, scrollW: document.documentElement.scrollWidth, bad: bad.slice(0,14)};
}
"""

async def main():
    results = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium",
                                    args=["--no-sandbox","--disable-dev-shm-usage"])
        for name, w, h in VIEWPORTS:
            ctx = await b.new_context(viewport={"width":w,"height":h}, device_scale_factor=2 if w<500 else 1)
            pg = await ctx.new_page()
            await pg.goto(PAGE, wait_until="load")
            await pg.wait_for_timeout(1200)
            await pg.evaluate("document.querySelectorAll('section').forEach(s=>s.classList.add('drawn'))")
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"{OUT}/preview-{name}.png", full_page=True)
            contrast = await pg.evaluate(CONTRAST_JS)
            overflow = await pg.evaluate(OVERFLOW_JS)
            results[name] = {"contrast": contrast, "overflow": overflow}
            # 图表与语义块计数
            counts = await pg.evaluate("""() => ({
              metrics: document.querySelectorAll('.metrics>.metric').length,
              metricValue: document.querySelectorAll('.metric-value').length,
              metricLabel: document.querySelectorAll('.metric-label').length,
              metricSource: document.querySelectorAll('.metric-source').length,
              verdict: document.querySelectorAll('.verdict').length,
              timelineItems: document.querySelectorAll('.timeline>.timeline-item').length,
              evidenceItems: document.querySelectorAll('.evidence>.evidence-item').length,
              figures: document.querySelectorAll('figure.figure').length,
              tables: document.querySelectorAll('table').length,
              claims: (()=>{try{return JSON.parse(document.getElementById('claims').textContent).length}catch(e){return 'PARSE_ERROR:'+e.message}})(),
              beat: (document.querySelector('meta[name=showcase-beat')||{}).content,
              h1: document.querySelector('h1').textContent.trim().slice(0,60),
              svgCount: document.querySelectorAll('svg.chart').length
            })""")
            results[name]["counts"] = counts
            await ctx.close()
        await b.close()
    print(json.dumps(results, ensure_ascii=False, indent=1))

asyncio.run(main())
