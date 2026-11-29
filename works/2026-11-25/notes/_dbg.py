import json, pathlib
from playwright.sync_api import sync_playwright
PAGE = "/app/working/shared/showcase/works/2026-11-25/creative/2026-11-25-cobalt-swift-cutoff.html"
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    pg = br.new_context(viewport={"width":1440,"height":900}).new_page()
    reqs = []
    pg.on("response", lambda r: reqs.append((r.status, r.url[-70:])) if "font" in r.url or "woff" in r.url else None)
    pg.goto("file://"+PAGE, wait_until="load")
    pg.wait_for_timeout(3000)
    out = pg.evaluate("""() => {
      const h1 = document.querySelector('h1');
      const cs = getComputedStyle(h1);
      const bore = document.querySelector('.pipe[data-pipe="cobalt"] .bore');
      const bs = getComputedStyle(bore);
      const br_ = bore.getBoundingClientRect();
      const loaded = [];
      document.fonts.forEach(f => loaded.push(f.family+"/"+f.weight+"/"+f.status));
      return {
        h1font: cs.fontFamily, h1weight: cs.fontWeight,
        boreBg: bs.backgroundColor, boreRect: [br_.left, br_.width],
        pipeRect: (()=>{const r=document.querySelector('.pipe').getBoundingClientRect(); return [r.left,r.width]})(),
        loaded: loaded,
        serifAvailable: document.fonts.check('700 40px "Noto Serif SC"'),
        sheetPad: getComputedStyle(document.querySelector('.sheet')).padding,
      };
    }""")
    print(json.dumps(out, ensure_ascii=False, indent=1)[:2500])
    print("FONT REQS:", reqs[:12])
    br.close()
