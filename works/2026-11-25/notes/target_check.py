from playwright.sync_api import sync_playwright
PAGE = "/app/working/shared/showcase/works/2026-11-25/creative/2026-11-25-cobalt-swift-cutoff.html"
JS = """() => {
  const out = [];
  document.querySelectorAll('label[for], .stop, .metric, .cf-tabs button, #tl-range, .switch label').forEach(el => {
    const r = el.getBoundingClientRect();
    out.push({sel: (el.tagName.toLowerCase()+'.'+(el.className||'').toString().trim().split(/\\s+/)[0]).slice(0,34),
              w: Math.round(r.width), h: Math.round(r.height), ok: r.width>=24 && r.height>=24});
  });
  return out;
}"""
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    for w in (1440, 375):
        pg = br.new_context(viewport={"width":w,"height":900}).new_page()
        pg.goto("file://"+PAGE, wait_until="load"); pg.wait_for_timeout(2400)
        rows = pg.evaluate(JS)
        bad = [r for r in rows if not r["ok"]]
        print(f"viewport {w}: {len(rows)} targets, {len(bad)} under 24x24")
        for r in bad: print("   ", r)
        # 文本缩放到 200%（等效于 body 字号放大）
        pg.evaluate("document.documentElement.style.fontSize='32px'")
        pg.wait_for_timeout(500)
        ov = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
        print(f"   200% 文本缩放横向溢出: {ov}")
        pg.close()
    br.close()
