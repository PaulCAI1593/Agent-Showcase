#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""qa_audit.py — 按 impeccable audit 参考的 5 个维度做可执行检查

输出: 对比度实测 / 触控目标尺寸 / 触摸拖动滑块 / 键盘可达与焦点 / 横向溢出 / 降级
"""
import json
from playwright.sync_api import sync_playwright

PAGE = "/app/working/shared/showcase/works/2026-11-25/creative/2026-11-25-cobalt-swift-cutoff.html"
res = {}

CONTRAST_JS = """() => {
  function lum(rgb){
    const f = c => { c/=255; return c<=0.04045 ? c/12.92 : Math.pow((c+0.055)/1.055,2.4); };
    return 0.2126*f(rgb[0])+0.7152*f(rgb[1])+0.0722*f(rgb[2]);
  }
  function parse(s){
    const m = s.match(/rgba?\\(([^)]+)\\)/); if(!m) return null;
    const p = m[1].split(',').map(x=>parseFloat(x));
    return {rgb:[p[0],p[1],p[2]], a: p.length>3 ? p[3] : 1};
  }
  function effBg(el){
    let n = el;
    while (n && n !== document.documentElement) {
      const c = parse(getComputedStyle(n).backgroundColor);
      if (c && c.a > 0.9) return c.rgb;
      n = n.parentElement;
    }
    return [255,255,255];
  }
  const out = [];
  document.querySelectorAll('body *').forEach(el => {
    const t = Array.from(el.childNodes).filter(n => n.nodeType===3 && n.textContent.trim()).map(n=>n.textContent.trim()).join('');
    if (!t) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || parseFloat(cs.opacity) < 0.5) return;
    if (el.closest('.sr-only')) return;
    const fg = parse(cs.color); if (!fg) return;
    const bg = effBg(el);
    const l1 = lum(fg.rgb), l2 = lum(bg);
    const ratio = (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05);
    const size = parseFloat(cs.fontSize), weight = parseInt(cs.fontWeight)||400;
    const large = size >= 24 || (size >= 18.66 && weight >= 700);
    const need = large ? 3 : 4.5;
    out.push({t: t.slice(0,30), sel: el.tagName.toLowerCase()+'.'+(el.className||'').toString().trim().split(/\\s+/)[0],
              ratio: Math.round(ratio*100)/100, need, size, pass: ratio >= need});
  });
  return out;
}"""

TARGETS_JS = """() => {
  const sels = 'button, input, a[href], label, [role=radio], [role=tab], summary';
  const out = [];
  document.querySelectorAll(sels).forEach(el => {
    if (el.closest('.sr-only')) return;
    const r = el.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) return;
    out.push({sel: (el.tagName.toLowerCase()+'.'+(el.className||'').toString().trim().split(/\\s+/)[0]).slice(0,40),
              w: Math.round(r.width), h: Math.round(r.height), ok: r.width >= 24 && r.height >= 24});
  });
  return out;
}"""

with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])

    # ── 桌面：对比度 / 触控尺寸 / 交互 ──
    ctx = br.new_context(viewport={"width":1440,"height":900})
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append("console:"+m.text) if m.type=="error" else None)
    pg.goto("file://"+PAGE, wait_until="load"); pg.wait_for_timeout(2600)

    con = pg.evaluate(CONTRAST_JS)
    res["contrast_total"] = len(con)
    res["contrast_fail"] = [c for c in con if not c["pass"]]
    res["contrast_min"] = min((c["ratio"] for c in con), default=None)

    tgt = pg.evaluate(TARGETS_JS)
    res["targets_total"] = len(tgt)
    res["targets_fail"] = [t for t in tgt if not t["ok"]]

    # 交互 1：时间轴键盘
    pg.focus("#tl-range")
    before = pg.eval_on_selector("#tl-range", "e => e.value")
    pg.keyboard.press("ArrowRight")
    pg.wait_for_timeout(400)
    after = pg.eval_on_selector("#tl-range", "e => e.value")
    cap = pg.eval_on_selector("#tl-caption .cap:not([hidden]) .cap-place", "e => e.textContent.trim()")
    res["timeline_keyboard"] = {"before": before, "after": after, "caption": cap, "ok": before == "0" and after == "1"}

    # 交互 2：点击站点
    pg.click('.stop[data-stop="4"]'); pg.wait_for_timeout(700)
    res["timeline_click_stop4"] = {"value": pg.eval_on_selector("#tl-range","e=>e.value"),
                                   "rocket": pg.eval_on_selector("#rocket","e=>e.getBoundingClientRect().top<400"),
                                   "traj": pg.eval_on_selector(".mk-traj","e=>getComputedStyle(e).opacity")}

    # 交互 3：切断方式切换
    pg.click('label[for="cm-cobalt"]'); pg.wait_for_timeout(700)
    con_dim = pg.evaluate(CONTRAST_JS)
    res["contrast_dimmed_total"] = len(con_dim)
    res["contrast_dimmed_fail"] = [x for x in con_dim if not x["pass"]]
    res["switch_cobalt"] = {"swift_dim": pg.eval_on_selector('.panel[data-pipe="swift"]',"e=>e.classList.contains('dim')"),
                            "verdict": pg.eval_on_selector("#verdict","e=>e.textContent.trim().slice(0,24)"),
                            "compound": pg.eval_on_selector("#compound","e=>getComputedStyle(e).display")}
    pg.click('label[for="cm-both"]'); pg.wait_for_timeout(700)
    res["switch_both"] = {"compound": pg.eval_on_selector("#compound","e=>getComputedStyle(e).display")}

    # 交互 4：量测行展开
    pg.click(".panel[data-pipe='cobalt'] .metric"); pg.wait_for_timeout(500)
    res["metric_expand"] = {"open": pg.eval_on_selector(".panel[data-pipe='cobalt'] .metric","e=>e.classList.contains('open')"),
                            "noteVisible": pg.eval_on_selector(".panel[data-pipe='cobalt'] .metric-note","e=>getComputedStyle(e).display")}

    # 交互 5：反事实标签
    pg.click("#tab-pol"); pg.wait_for_timeout(600)
    res["tabs"] = {"faultHidden": pg.eval_on_selector("#pane-fault","e=>e.hidden"),
                   "polHidden": pg.eval_on_selector("#pane-pol","e=>e.hidden"),
                   "keyCell": pg.eval_on_selector(".key-cell","e=>e.textContent.trim()")}

    res["js_errors_desktop"] = errs
    res["hscroll_desktop"] = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
    ctx.close()

    # ── 移动：触摸拖动滑块 ──
    mctx = br.new_context(viewport={"width":375,"height":812}, has_touch=True, is_mobile=True)
    mp = mctx.new_page()
    mp.goto("file://"+PAGE, wait_until="load"); mp.wait_for_timeout(2600)
    res["hscroll_mobile"] = mp.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
    res["targets_mobile"] = [t for t in mp.evaluate(TARGETS_JS) if not t["ok"]]

    mp.locator("#tl-range").scroll_into_view_if_needed()
    mp.wait_for_timeout(600)
    box = mp.locator("#tl-range").bounding_box()
    # 触摸拖动：从左端拖到约 75% 处
    sy = box["y"] + box["height"]/2
    sx, tx = box["x"] + 4, box["x"] + box["width"]*0.76
    mp.touchscreen.tap(sx, sy); mp.wait_for_timeout(400)
    v0 = mp.eval_on_selector("#tl-range","e=>e.value")
    mp.touchscreen.tap(tx, sy); mp.wait_for_timeout(600)
    v1 = mp.eval_on_selector("#tl-range","e=>e.value")
    cap_m = mp.eval_on_selector("#tl-caption .cap:not([hidden]) .cap-place","e=>e.textContent.trim()")
    res["touch_drag"] = {"box": {k: round(v,1) for k,v in box.items()}, "v0": v0, "v1": v1, "caption": cap_m, "ok": v0 != v1 or v1 == "3"}

    # 触摸：面板按钮可点
    res["touch_metric"] = mp.evaluate("""() => { const b = document.querySelector('.panel .metric'); b.click(); return {open: b.classList.contains('open'), w: Math.round(b.getBoundingClientRect().width)}; }""")
    mctx.close()

    # ── 降级：prefers-reduced-motion ──
    rctx = br.new_context(viewport={"width":1440,"height":900}, reduced_motion="reduce")
    rp = rctx.new_page()
    rp.goto("file://"+PAGE, wait_until="load"); rp.wait_for_timeout(1800)
    res["reduced_motion"] = {"animClass": rp.eval_on_selector("body","e=>e.classList.contains('anim')"),
                             "cutOpacity": rp.eval_on_selector(".pipe[data-pipe='cobalt'] .cut","e=>getComputedStyle(e).opacity"),
                             "flowAnim": rp.eval_on_selector(".pipe[data-pipe='cobalt'] .flowwrap","e=>getComputedStyle(e).animationName")}
    rctx.close()
    br.close()

import pathlib as _pl
_pl.Path("/app/working/shared/showcase/works/2026-11-25/notes/qa-audit.json").write_text(
    json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False, indent=1))
