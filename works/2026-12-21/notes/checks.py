import json, pathlib
from playwright.sync_api import sync_playwright

URL = "file:///app/working/shared/showcase/works/2026-12-21/research/2026-12-21-anthropic-research-ban-open-source-gap.html"
OUT = pathlib.Path("/app/working/shared/showcase/works/2026-12-21/notes")
OUT.mkdir(parents=True, exist_ok=True)

CONTRAST_JS = """
() => {
  function lum(c){
    const m = c.match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)(?:,\\s*([\\d.]+))?\\)/);
    if(!m) return null;
    if(m[4]!==undefined && parseFloat(m[4])===0) return null;
    const f = v => { v/=255; return v<=0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055,2.4); };
    return 0.2126*f(+m[1])+0.7152*f(+m[2])+0.0722*f(+m[3]);
  }
  function bgOf(el){
    let e = el;
    while(e){
      const c = getComputedStyle(e).backgroundColor;
      const l = lum(c);
      if(l!==null) return {l:l, c:c};
      e = e.parentElement;
    }
    return {l:1, c:'rgb(255,255,255)'};
  }
  const sels = ['p','.lede','.note','.metric-label','.metric-source','.metric-value','.timeline-detail',
                '.timeline-date','.evidence-quote','.evidence-source','figcaption','.colophon p',
                'td','th','thead th','caption','.mast-meta dd','.mast-meta dt','.toc a','.toc a span','h1','.h1-sub','.standfirst'];
  const out = [];
  for(const s of sels){
    const els = [...document.querySelectorAll(s)].slice(0,6);
    for(const el of els){
      const cs = getComputedStyle(el);
      if(!el.textContent.trim()) continue;
      const fg = lum(cs.color), bg = bgOf(el);
      if(fg===null || bg.l===null) continue;
      const r = (Math.max(fg,bg.l)+0.05)/(Math.min(fg,bg.l)+0.05);
      out.push({sel:s, text:el.textContent.trim().slice(0,18), color:cs.color, bg:bg.c, ratio:+r.toFixed(2)});
    }
  }
  // svg text fills
  for(const t of [...document.querySelectorAll('svg text')].slice(0,40)){
    const fill = getComputedStyle(t).fill;
    const l = lum(fill);
    const chartBg = lum(getComputedStyle(t.closest('.chart-box')).backgroundColor) ?? 1;
    if(l===null) continue;
    const r = (Math.max(l,chartBg)+0.05)/(Math.min(l,chartBg)+0.05);
    out.push({sel:'svg text', text:(t.textContent||'').trim().slice(0,18), color:fill, bg:getComputedStyle(t.closest('.chart-box')).backgroundColor, ratio:+r.toFixed(2)});
  }
  const fails = out.filter(o => o.ratio < 4.5);
  return {total: out.length, fails: fails};
}
"""

report = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])

    # desktop
    pg = b.new_page(viewport={"width": 1280, "height": 900})
    errs, reqs = [], []
    pg.on("console", lambda m: errs.append(m.type + ":" + m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errs.append("pageerror:" + str(e)))
    pg.on("request", lambda r: reqs.append(r.url))
    pg.goto(URL)
    pg.wait_for_timeout(1500)
    pg.screenshot(path=str(OUT / "preview-desktop-01-top.png"))
    h = pg.evaluate("document.body.scrollHeight")
    for i, frac in enumerate([0.18, 0.38, 0.58, 0.78, 0.95], start=2):
        pg.evaluate(f"window.scrollTo(0, {h}*{frac})")
        pg.wait_for_timeout(700)
        pg.screenshot(path=str(OUT / f"preview-desktop-{i:02d}.png"))
    report["desktop_scrollHeight"] = h
    report["console_errors"] = errs
    report["requests"] = [r for r in reqs]
    report["contrast"] = pg.evaluate(CONTRAST_JS)

    # mobile 375
    m = b.new_page(viewport={"width": 375, "height": 812})
    m.goto(URL)
    m.wait_for_timeout(1200)
    report["mobile_scrollWidth"] = m.evaluate("document.documentElement.scrollWidth")
    report["mobile_clientWidth"] = m.evaluate("document.documentElement.clientWidth")
    # find overflowing elements
    report["mobile_overflow"] = m.evaluate("""() => {
      const w = document.documentElement.clientWidth;
      const bad = [];
      for (const el of document.querySelectorAll('body *')) {
        const r = el.getBoundingClientRect();
        if (r.width > 0 && (r.right > w + 1 || r.left < -1)) {
          bad.push(el.tagName + '.' + (el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className) + ' right=' + Math.round(r.right));
        }
      }
      return bad.slice(0, 15);
    }""")
    m.screenshot(path=str(OUT / "preview-mobile-01-top.png"))
    mh = m.evaluate("document.body.scrollHeight")
    m.evaluate(f"window.scrollTo(0, {mh}*0.4)")
    m.wait_for_timeout(600)
    m.screenshot(path=str(OUT / "preview-mobile-02-mid.png"))

    # reduced motion check
    rm = b.new_page(viewport={"width": 1280, "height": 900}, reduced_motion="reduce")
    rm.goto(URL)
    rm.wait_for_timeout(800)
    report["reduced_motion"] = rm.evaluate("""() => {
      const bar = document.querySelector('.bar-draw');
      const rule = document.querySelector('.rule-draw');
      const cs = bar ? getComputedStyle(bar) : null;
      return {barTransform: cs ? cs.transform : null, transition: cs ? cs.transitionDuration : null};
    }""")
    b.close()

print(json.dumps(report, ensure_ascii=False, indent=1))
