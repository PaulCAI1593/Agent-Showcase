import json
from playwright.sync_api import sync_playwright
PAGE = "/app/working/shared/showcase/works/2026-11-25/creative/2026-11-25-cobalt-swift-cutoff.html"
JS = """() => {
  const out = [];
  document.querySelectorAll('.doc').forEach((doc, di) => {
    const r = doc.getBoundingClientRect();
    const rows = [];
    doc.querySelectorAll('*').forEach(el => {
      if (el.children.length) return;
      const t = (el.textContent||'').trim();
      if (!t) return;
      const rg = document.createRange(); rg.selectNodeContents(el);
      Array.from(rg.getClientRects()).forEach(x => {
        if (x.width < 1 || x.height < 1) return;
        rows.push({g: [Math.round(x.top-r.top), Math.round(r.bottom-x.bottom), Math.round(x.left-r.left), Math.round(r.right-x.right)],
                   t: t.slice(0,20), tag: el.tagName+'.'+(el.className||'')});
      });
    });
    rows.sort((a,b)=>Math.min(...a.g)-Math.min(...b.g));
    out.push({doc: di, pad: getComputedStyle(doc).padding, box:[Math.round(r.width),Math.round(r.height)], top5: rows.slice(0,5)});
  });
  return out;
}"""
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    pg = br.new_context(viewport={"width":1440,"height":900}).new_page()
    pg.goto("file://"+PAGE, wait_until="load"); pg.wait_for_timeout(2200)
    res = pg.evaluate(JS); br.close()
for d in res:
    print("doc", d["doc"], "pad", d["pad"], "box", d["box"])
    for x in d["top5"]:
        print("    gaps(t,b,l,r)=", x["g"], x["tag"], "«", x["t"], "»")
