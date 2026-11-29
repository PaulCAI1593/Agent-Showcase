import json, os
from playwright.sync_api import sync_playwright

HTML="/app/working/shared/showcase/works/2026-11-21/creative/2026-11-21-anthropic-coopetition-web.html"
NOTES="/app/working/shared/showcase/works/2026-11-21/notes"
URL="file://"+HTML
JS="""() => {
  const c=document.querySelector('.core-bd');
  const svg=document.getElementById('netSvg');
  const cs=getComputedStyle(c);
  const r=c.getBoundingClientRect();
  const sr=svg.getBoundingClientRect();
  const csS=getComputedStyle(svg);
  return {
    coreRect:{x:Math.round(r.x),y:Math.round(r.y),w:Math.round(r.width),h:Math.round(r.height)},
    coreComputed:{display:cs.display,visibility:cs.visibility,opacity:cs.opacity,fill:cs.fill,stroke:cs.stroke,strokeWidth:cs.strokeWidth,pointerEvents:cs.pointerEvents},
    svgRect:{x:Math.round(sr.x),y:Math.round(sr.y),w:Math.round(sr.width),h:Math.round(sr.height)},
    svgComputed:{display:csS.display,visibility:csS.visibility,opacity:csS.opacity,overflow:csS.overflow},
    scrollY:Math.round(window.scrollY), innerW:window.innerWidth,
    inViewport: r.x>0 && r.y>0 && r.width>0 && r.y < window.innerHeight,
    offscreenAbove: r.bottom < 0,
    docScrollW:document.documentElement.scrollWidth,
    coreVisibleCheck: (()=>{const b=c.getBoundingClientRect(); return b.x>0 && b.y>0 && b.width>0;})()
  };
}"""
res={}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path="/usr/bin/chromium",args=["--no-sandbox"])
    m=b.new_page(viewport={"width":375,"height":812},is_mobile=True,has_touch=True)
    errs=[]; m.on("pageerror",lambda e:errs.append(str(e)))
    m.goto(URL,wait_until="load"); m.wait_for_timeout(1000)

    # (1) at net section, before clicking
    m.evaluate("() => document.getElementById('net').scrollIntoView()"); m.wait_for_timeout(1400)
    res["at_net_before_click"]=m.evaluate(JS)
    m.screenshot(path=os.path.join(NOTES,"2026-11-21-463-m-net-corebd.png"))

    # (2) at net section after clicking google (dossier open, same as section-check)
    m.click('[data-id="google"]'); m.wait_for_timeout(900)
    res["at_net_after_click"]=m.evaluate(JS)
    m.screenshot(path=os.path.join(NOTES,"2026-11-21-463-m-net-dossier-open.png"))

    # (3) exact point where section-check measures (after scrolling to #time)
    m.evaluate("() => document.getElementById('time').scrollIntoView()"); m.wait_for_timeout(1500)
    res["at_time_where_checkmeasures"]=m.evaluate(JS)

    # (4) elementFromPoint at core center (is something covering it?)
    m.evaluate("() => document.getElementById('net').scrollIntoView()"); m.wait_for_timeout(900)
    res["hit_test"]=m.evaluate("""() => {
      const c=document.querySelector('.core-bd').getBoundingClientRect();
      const cx=c.x+c.width/2, cy=c.y+c.height/2;
      const els=document.elementsFromPoint(cx,cy).slice(0,5).map(e=>e.tagName+(e.id?'#'+e.id:'')+(e.className&&e.className.baseVal!==undefined?'.'+e.className.baseVal:(e.className?'.'+e.className:'')));
      return {cx:Math.round(cx),cy:Math.round(cy),els:els};
    }""")
    res["pageerrors_mobile"]=errs
    m.close()

    # desktop reference
    d=b.new_page(viewport={"width":1280,"height":900})
    d.goto(URL,wait_until="load"); d.wait_for_timeout(900)
    d.evaluate("() => document.getElementById('net').scrollIntoView()"); d.wait_for_timeout(900)
    res["desktop_at_net"]=d.evaluate(JS)
    d.close(); b.close()
print(json.dumps(res,ensure_ascii=False,indent=1))
open(os.path.join(NOTES,"2026-11-21-463-corebd-probe.json"),"w",encoding="utf-8").write(json.dumps(res,ensure_ascii=False,indent=1))
