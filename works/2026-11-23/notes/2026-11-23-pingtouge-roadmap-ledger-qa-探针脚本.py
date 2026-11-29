
import json, sys, os
from playwright.sync_api import sync_playwright

OUT=sys.argv[1]; NOTES=sys.argv[2]
url="file://"+OUT
JS = """
() => {
  const lum=(c)=>{const m=c.match(/rgba?\\(([^)]+)\\)/);if(!m)return null;const p=m[1].split(',').map(Number);
    const f=(v)=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)};
    return 0.2126*f(p[0])+0.7152*f(p[1])+0.0722*f(p[2]);};
  const bgOf=(el)=>{let e=el;while(e){const b=getComputedStyle(e).backgroundColor;
    if(b&&!/rgba\\(0, 0, 0, 0\\)|transparent/.test(b))return b;e=e.parentElement;}return 'rgb(232,235,233)';};
  const ratio=(a,b)=>{const l1=lum(a),l2=lum(b);if(l1===null||l2===null)return null;
    const hi=Math.max(l1,l2),lo=Math.min(l1,l2);return (hi+0.05)/(lo+0.05);};
  const out={overflow:document.documentElement.scrollWidth-document.documentElement.clientWidth,
    headings:[...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h=>h.tagName),
    sections:document.querySelectorAll('section').length,
    tables:document.querySelectorAll('table').length,
    metrics:document.querySelectorAll('.metrics .metric').length,
    timeline:document.querySelectorAll('.timeline .timeline-item').length,
    evidence:document.querySelectorAll('.evidence .evidence-item').length,
    verdicts:document.querySelectorAll('.verdict').length,
    lowContrast:[],fonts:{},smallText:[]};
  const els=[...document.querySelectorAll('p,li,td,th,span,cite,figcaption,h1,h2,h3,div,text')];
  for(const el of els){
    if(!el.children.length && el.textContent.trim()){
      const cs=getComputedStyle(el);
      const fs=parseFloat(cs.fontSize);
      if(fs<12) out.smallText.push({t:el.textContent.trim().slice(0,20),fs:fs});
      const r=ratio(cs.color,bgOf(el));
      if(r!==null&&r<4.5&&fs>=18===false&&el.textContent.trim().length>1)
        out.lowContrast.push({t:el.textContent.trim().slice(0,24),r:Math.round(r*100)/100,fs:fs,
          cls:el.className&&el.className.baseVal===undefined?String(el.className):''});
    }
  }
  out.fonts={h1:getComputedStyle(document.querySelector('h1')).fontFamily,
    body:getComputedStyle(document.body).fontFamily,
    serifLoaded:document.fonts.check('16px "Noto Serif SC"'),
    numLoaded:document.fonts.check('16px Newsreader')};
  return out;
}
"""
with sync_playwright() as p:
    br=p.chromium.launch(executable_path="/usr/bin/chromium",args=["--no-sandbox"])
    for name,w,h in [("desktop",1440,900),("tablet",1024,800),("mobile",375,812)]:
        pg=br.new_page(viewport={"width":w,"height":h})
        errs=[];cons=[];fails=[]
        pg.on("console",lambda m: cons.append(m.type+": "+m.text))
        pg.on("pageerror",lambda e: errs.append(str(e)))
        pg.on("requestfailed",lambda r: fails.append(r.url.split("/")[-1]+" :: "+str(r.failure)))
        pg.goto(url, wait_until="load"); pg.wait_for_timeout(1200)
        res=pg.evaluate(JS)
        res["console"]=cons; res["pageerror"]=errs; res["requestfailed"]=fails
        res["viewport"]=f"{w}x{h}"
        pg.screenshot(path=os.path.join(NOTES,f"qa-{name}.png"), full_page=(name=="mobile"))
        pg.screenshot(path=os.path.join(NOTES,f"qa-{name}-fold.png"))
        print("=== "+name+" ===")
        print(json.dumps(res,ensure_ascii=False,indent=1)[:3000])
        pg.close()
    br.close()
