import json
from pathlib import Path
from playwright.sync_api import sync_playwright
HTML="/app/working/shared/showcase/works/2026-11-21/creative/2026-11-21-anthropic-coopetition-web.html"
URL="file://"+HTML
PRED="""() => {const c=document.querySelector('.core-bd').getBoundingClientRect();
  return {coreVisible:c.x>0&&c.y>0&&c.width>0, y:Math.round(c.y), scrollY:Math.round(window.scrollY)};}"""
res={}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path="/usr/bin/chromium",args=["--no-sandbox"])
    # control 1: desktop 1280, measured at #time (same measurement point as mobile flag)
    d=b.new_page(viewport={"width":1280,"height":900})
    d.goto(URL,wait_until="load"); d.wait_for_timeout(800)
    d.evaluate("() => document.getElementById('time').scrollIntoView()"); d.wait_for_timeout(1200)
    res["desktop_at_time_same_predicate"]=d.evaluate(PRED)
    d.close()
    # control 2: mobile 375 with prefers-reduced-motion: reduce, measured at #net
    m=b.new_page(viewport={"width":375,"height":812},is_mobile=True,has_touch=True,reduced_motion="reduce")
    m.goto(URL,wait_until="load"); m.wait_for_timeout(800)
    m.evaluate("() => document.getElementById('net').scrollIntoView()"); m.wait_for_timeout(1000)
    res["mobile375_reducedmotion_at_net"]=m.evaluate(PRED)
    res["mobile375_reducedmotion_coreStyle"]=m.evaluate("""() => {const c=getComputedStyle(document.querySelector('.core-bd'));
      return {display:c.display,visibility:c.visibility,opacity:c.opacity,fill:c.fill};}""")
    m.close()
    # control 3: mobile 375, predicate evaluated at each section scroll position
    m2=b.new_page(viewport={"width":375,"height":812},is_mobile=True,has_touch=True)
    m2.goto(URL,wait_until="load"); m2.wait_for_timeout(800)
    per={}
    for sec in ["net","climax","time","ledger"]:
        m2.evaluate("id => document.getElementById(id).scrollIntoView()", sec); m2.wait_for_timeout(700)
        per[sec]=m2.evaluate(PRED)
    res["mobile375_predicate_by_section"]=per
    m2.close(); b.close()
print(json.dumps(res,ensure_ascii=False,indent=1))
Path("/app/working/shared/showcase/works/2026-11-21/notes/2026-11-21-463-control-probe.json").write_text(json.dumps(res,ensure_ascii=False,indent=1),encoding="utf-8")
