#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""render_check_hormuz.py —— 本件渲染体检（只读，不改作品）

检查项：
  1. console 错误 / 页面异常
  2. 横向溢出（375 / 768 / 1280 三档）
  3. 元素越界（宽度超出视口的元素清单）
  4. 小于 12px 的正文级文本
  5. prefers-reduced-motion 下动效是否关闭
  6. 图表与断言层的存在性（svg title / claims 条数 / beat）
  7. 截图（三档 + reduced-motion 档 + 图区）
"""
import json
import os
import sys

from playwright.sync_api import sync_playwright

ROOT = "/app/working/shared/showcase"
DAY = "2026-12-03"
SLUG = "2026-12-03-hormuz-oil-opec-price-chain"
WORK = os.path.join(ROOT, f"works/{DAY}/research/{SLUG}.html")
OUT = os.path.join(ROOT, f"works/{DAY}/notes")
URL = "file://" + WORK
CHROME = "/usr/bin/chromium"

VIEWPORTS = [("375", 375, 812), ("768", 768, 1024), ("1280", 1280, 900)]

PROBE = r"""
() => {
  const vw = document.documentElement.clientWidth;
  const overflow = [];
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) return;
    if (el.classList && el.classList.contains('skip-link')) return;
    if (r.right > vw + 1.5 || r.left < -1.5) {
      let clipped = false, a = el.parentElement;
      while (a && a !== document.body) {
        if (getComputedStyle(a).overflowX !== 'visible') { clipped = true; break; }
        a = a.parentElement;
      }
      if (clipped) return;
      overflow.push({
        tag: el.tagName.toLowerCase(),
        cls: (el.className && el.className.baseVal !== undefined
              ? el.className.baseVal : el.className || '').toString().slice(0, 60),
        left: Math.round(r.left), right: Math.round(r.right), vw: vw
      });
    }
  });
  const small = [];
  const sel = 'p,li,td,th,dd,dt,caption,cite,.lede,.fig-note,.fig-cap,' +
              '.metric-source,.metric-label,.metric-value,.evidence-source,' +
              '.bar-name,.bar-val,.bar-scale,.bar-group-title,.timeline-detail,' +
              '.timeline-date,.timeline-title,.colophon p,.colophon li,.colophon h3';
  document.querySelectorAll(sel).forEach(el => {
    const fs = parseFloat(getComputedStyle(el).fontSize || '0');
    if (fs && fs < 12 && el.textContent.trim().length > 0) {
      small.push({tag: el.tagName.toLowerCase(), fs: fs,
                  text: el.textContent.trim().slice(0, 30)});
    }
  });
  const fills = [];
  document.querySelectorAll('.bar-fill').forEach(el => {
    const r = el.getBoundingClientRect();
    fills.push({w: Math.round(r.width), h: Math.round(r.height)});
  });
  let claims = 0;
  try { claims = JSON.parse(document.getElementById('claims').textContent).length; }
  catch (e) { claims = -1; }
  return {
    scrollW: document.documentElement.scrollWidth,
    clientW: vw,
    hOverflow: document.documentElement.scrollWidth > vw + 1,
    bodyH: document.body.scrollHeight,
    overflow: overflow.slice(0, 20),
    small: small.slice(0, 20),
    barFills: fills,
    claims: claims,
    beat: (document.querySelector('meta[name="showcase-beat"]') || {}).content || '',
    h1count: document.querySelectorAll('h1').length,
    sections: document.querySelectorAll('main section').length,
    metricCount: document.querySelectorAll('.metrics > .metric').length,
    svgNoTitle: Array.from(document.querySelectorAll('svg[role="img"]'))
      .filter(s => !s.querySelector('title')).length,
    drawnSections: document.querySelectorAll('main section.drawn').length
  };
}"""


def main():
    report = {"work": WORK, "viewports": {}}
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=CHROME,
            args=["--no-sandbox", "--disable-dev-shm-usage", "--font-render-hinting=none"])
        for name, w, h in VIEWPORTS:
            ctx = browser.new_context(viewport={"width": w, "height": h},
                                      device_scale_factor=1)
            page = ctx.new_page()
            console = []
            page.on("console", lambda m: console.append(f"{m.type}: {m.text}"))
            pageerrs = []
            page.on("pageerror", lambda e: pageerrs.append(str(e)))
            page.goto(URL, wait_until="load")
            page.wait_for_timeout(700)
            # 逐屏滚动一遍，触发 IntersectionObserver（区块分隔线自左绘出）
            page.evaluate("""async () => {
              document.documentElement.style.scrollBehavior = 'auto';
              const step = window.innerHeight * 0.8;
              for (let y = 0; y < document.body.scrollHeight; y += step) {
                window.scrollTo(0, y);
                await new Promise(r => setTimeout(r, 90));
              }
              window.scrollTo(0, 0);
            }""")
            page.wait_for_timeout(1400)
            probe = page.evaluate(PROBE)
            probe["console"] = console
            probe["pageerrors"] = pageerrs
            report["viewports"][name] = probe
            page.screenshot(path=os.path.join(
                OUT, f"{SLUG}-preview-{name}-full.png"), full_page=True)
            page.screenshot(path=os.path.join(
                OUT, f"{SLUG}-preview-{name}-top.png"))
            if name == "1280":
                page.locator(".scale-svg").screenshot(
                    path=os.path.join(OUT, f"{SLUG}-fig-scale.png"))
                page.locator(".verdict-band").screenshot(
                    path=os.path.join(OUT, f"{SLUG}-verdict.png"))
            ctx.close()

        # reduced-motion 档
        ctx = browser.new_context(viewport={"width": 1280, "height": 900},
                                  reduced_motion="reduce")
        page = ctx.new_page()
        page.goto(URL, wait_until="load")
        page.wait_for_timeout(600)
        rm = page.evaluate(r"""
        () => {
          const fills = Array.from(document.querySelectorAll('.bar-fill')).map(el =>
            Math.round(el.getBoundingClientRect().width));
          const sec = document.querySelector('main section:nth-of-type(3)');
          const before = sec ? getComputedStyle(sec, '::before') : null;
          return {
            fills: fills.slice(0, 6),
            drawn: document.querySelectorAll('main section.drawn').length,
            lineTransform: before ? before.transform : null,
            scrollW: document.documentElement.scrollWidth,
            clientW: document.documentElement.clientWidth
          };
        }""")
        report["reduced_motion"] = rm
        page.screenshot(path=os.path.join(
            OUT, f"{SLUG}-preview-reduced-motion.png"), full_page=True)
        ctx.close()
        browser.close()

    with open(os.path.join(OUT, f"render_check_{SLUG}.json"), "w",
              encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    for k, v in report["viewports"].items():
        print(f"[{k}] hOverflow={v['hOverflow']} overflow={len(v['overflow'])} "
              f"small={len(v['small'])} console={len(v['console'])} "
              f"pageerrors={len(v['pageerrors'])} bodyH={v['bodyH']} "
              f"claims={v['claims']} beat={v['beat']} metrics={v['metricCount']} "
              f"svgNoTitle={v['svgNoTitle']} drawn={v['drawnSections']}")
        if v["overflow"]:
            print("   overflow:", json.dumps(v["overflow"], ensure_ascii=False))
        if v["small"]:
            print("   small:", json.dumps(v["small"], ensure_ascii=False))
        if v["console"]:
            print("   console:", json.dumps(v["console"][:5], ensure_ascii=False))
    print("reduced-motion:", json.dumps(report["reduced_motion"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
