import json, os
from playwright.sync_api import sync_playwright
HTML="/app/working/shared/showcase/works/2026-11-21/creative/2026-11-21-anthropic-coopetition-web.html"
URL="file://"+HTML
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path="/usr/bin/chromium",args=["--no-sandbox"])
    m=b.new_page(viewport={"width":375,"height":812},is_mobile=True,has_touch=True)
    m.goto(URL,wait_until="load"); m.wait_for_timeout(900)
    m.evaluate("() => document.getElementById('net').scrollIntoView()"); m.wait_for_timeout(1200)
    before=m.evaluate("""() => {const d=document.getElementById('dossier').getBoundingClientRect();
      const c=document.querySelector('.core-bd').getBoundingClientRect();
      return {sheet:{x:Math.round(d.x),y:Math.round(d.y),w:Math.round(d.width),h:Math.round(d.height)},
              core:{x:Math.round(c.x),y:Math.round(c.y),w:Math.round(c.width)},
              coreCoveredBySheet: !(c.bottom<=d.top||c.top>=d.bottom||c.right<=d.left||c.left>=d.right)};}""")
    m.click('[data-id="google"]'); m.wait_for_timeout(800)
    after=m.evaluate("""() => {const d=document.getElementById('dossier').getBoundingClientRect();
      const c=document.querySelector('.core-bd').getBoundingClientRect();
      const cs=getComputedStyle(document.getElementById('dossier'));
      return {sheet:{x:Math.round(d.x),y:Math.round(d.y),w:Math.round(d.width),h:Math.round(d.height)},
              core:{x:Math.round(c.x),y:Math.round(c.y),w:Math.round(c.width)},
              position:cs.position, transform:cs.transform,
              coreCoveredBySheet: !(c.bottom<=d.top||c.top>=d.bottom||c.right<=d.left||c.left>=d.right),
              netSectionStillVisibleAbove: d.top>0};}""")
    # close sheet and confirm core visible again
    try:
        m.click('.dclose'); m.wait_for_timeout(600)
        closed=m.evaluate("""() => {const d=document.getElementById('dossier').getBoundingClientRect();
          const c=document.querySelector('.core-bd').getBoundingClientRect();
          return {sheetY:Math.round(d.y), coreY:Math.round(c.y),
                  coreVisible: c.x>0&&c.y>0&&c.width>0&&c.y<window.innerHeight};}""")
    except Exception as e:
        closed={"error":str(e)}
    print(json.dumps({"closed_sheet":before,"open_sheet":after,"after_close":closed},ensure_ascii=False,indent=1))
    b.close()
