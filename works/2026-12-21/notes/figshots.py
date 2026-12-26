import json, pathlib
from playwright.sync_api import sync_playwright

URL = "file:///app/working/shared/showcase/works/2026-12-21/research/2026-12-21-anthropic-research-ban-open-source-gap.html"
OUT = pathlib.Path("/app/working/shared/showcase/works/2026-12-21/notes")

CONTRAST_JS = """
() => {
  function lum(c){
    const m = c.match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)(?:,\\s*([\\d.]+))?\\)/);
    if(!m) return null;
    if(m[4]!==undefined && parseFloat(m[4])===0) return null;
    const f = v => { v/=255; return v<=0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055,2.4); };
    return 0.2126*f(+m[1])+0.7152*f(+m[2])+0.0722*f(+m[3]);
  }
  const rgb = c => c.match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)/);
  const out = [];
  function push(sel, fgC, bgC, text){
    const fg = lum(fgC), bg = lum(bgC);
    if(fg===null||bg===null) return;
    const r = (Math.max(fg,bg)+0.05)/(Math.min(fg,bg)+0.05);
    out.push({sel, text:(text||'').trim().slice(0,20), fg:fgC, bg:bgC, ratio:+r.toFixed(2)});
  }
  function bgOf(el){
    let e = el;
    while(e){
      const c = getComputedStyle(e).backgroundColor;
      if(lum(c)!==null) return c;
      e = e.parentElement;
    }
    return 'rgb(255,255,255)';
  }
  const sels = ['p','.lede','.note','.metric-label','.metric-source','.metric-value','.timeline-detail',
                '.timeline-date','.evidence-quote','.evidence-source','figcaption','.colophon p',
                'td','th','thead th','caption','.mast-meta dd','.mast-meta dt','.toc a','.toc a span',
                'h1','.h1-sub','.standfirst','.verdict','.verdict-note','.verdict-band h2'];
  for(const s of sels){
    for(const el of [...document.querySelectorAll(s)].slice(0,8)){
      if(!el.textContent.trim()) continue;
      const cs = getComputedStyle(el);
      push(s, cs.color, bgOf(el), el.textContent);
    }
  }
  // svg text: background = rect that geometrically contains it, else chart-box
  for(const t of document.querySelectorAll('svg text')){
    const fill = getComputedStyle(t).fill;
    let bg = null;
    try{
      const tb = t.getBBox();
      const cx = tb.x + tb.width/2, cy = tb.y + tb.height/2;
      for(const r of t.ownerSVGElement.querySelectorAll('rect')){
        const rb = r.getBBox();
        if(cx>=rb.x && cx<=rb.x+rb.width && cy>=rb.y && cy<=rb.y+rb.height){
          const fc = getComputedStyle(r).fill;
          if(fc && fc!=='none'){ bg = fc; break; }
        }
      }
    }catch(e){}
    if(!bg){
      const box = t.closest('.chart-box');
      bg = box ? getComputedStyle(box).backgroundColor : 'rgb(255,255,255)';
    }
    push('svg text', fill, bg, t.textContent);
  }
  const fails = out.filter(o => o.ratio < 4.5);
  return {total: out.length, fails: fails};
}
"""

report = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1280, "height": 900})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(URL)
    pg.wait_for_timeout(1500)
    report["contrast"] = pg.evaluate(CONTRAST_JS)
    report["console_errors"] = errs
    # element shots for each figure
    figs = pg.locator("figure")
    n = figs.count()
    report["figure_count"] = n
    for i in range(n):
        figs.nth(i).screenshot(path=str(OUT / f"figure-{i+1}.png"))
    # sections count / heading list
    report["headings"] = pg.evaluate("[...document.querySelectorAll('h2')].map(h=>h.textContent.trim())")
    b.close()

print(json.dumps(report, ensure_ascii=False, indent=1))
