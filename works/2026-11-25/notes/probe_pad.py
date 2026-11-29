import json
from playwright.sync_api import sync_playwright
PAGE = "/app/working/shared/showcase/works/2026-11-25/creative/2026-11-25-cobalt-swift-cutoff.html"
JS = """() => {
  const out = [];
  document.querySelectorAll('body *').forEach(el => {
    const cs = getComputedStyle(el);
    const hasBorder = parseFloat(cs.borderTopWidth)||parseFloat(cs.borderRightWidth)||parseFloat(cs.borderBottomWidth)||parseFloat(cs.borderLeftWidth);
    const bg = cs.backgroundColor;
    const hasBg = bg && bg !== 'rgba(0, 0, 0, 0)' && bg !== 'transparent';
    if (!hasBorder && !hasBg) return;
    if (el.tagName === 'SVG' || el.closest('svg')) return;
    const r = el.getBoundingClientRect();
    if (r.width < 30 || r.height < 10) return;
    // 取直接文本节点
    let best = null;
    const walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    let n;
    while ((n = walk.nextNode())) {
      if (!n.textContent.trim()) continue;
      const rg = document.createRange(); rg.selectNodeContents(n);
      const rects = Array.from(rg.getClientRects()).filter(x => x.width > 0 && x.height > 0);
      for (const t of rects) {
        const gaps = {t: t.top - r.top, b: r.bottom - t.bottom, l: t.left - r.left, rr: r.right - t.right};
        if (!best || Math.min(gaps.t,gaps.b,gaps.l,gaps.rr) < best.min) {
          best = {min: Math.min(gaps.t,gaps.b,gaps.l,gaps.rr), gaps, txt: n.textContent.trim().slice(0,26)};
        }
      }
    }
    if (best && best.min < 12) {
      out.push({sel: el.tagName.toLowerCase()+'.'+(el.className||'').toString().trim().split(/\\s+/).slice(0,2).join('.'),
                min: Math.round(best.min*10)/10, gaps: {t:Math.round(best.gaps.t), b:Math.round(best.gaps.b), l:Math.round(best.gaps.l), r:Math.round(best.gaps.rr)},
                border: hasBorder, bg: hasBg, txt: best.txt});
    }
  });
  return out;
}"""
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    pg = br.new_context(viewport={"width":1440,"height":900}).new_page()
    pg.goto("file://"+PAGE, wait_until="load"); pg.wait_for_timeout(2200)
    res = pg.evaluate(JS)
    br.close()
for x in res:
    print(f"{x['min']:6}  {x['sel'][:42]:44s} gaps={x['gaps']} border={x['border']} bg={x['bg']}  «{x['txt']}»")
print("count:", len(res))
