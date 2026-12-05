#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""render_check_safety_cost.py —— 本件渲染体检（只读，不改作品）

检查项：
  1. console 错误 / 页面异常
  2. 横向溢出（375 / 768 / 1280 三档）
  3. 元素越界（宽度超出视口的元素清单）
  4. 小于 12px 的正文级文本
  5. prefers-reduced-motion 下动效是否关闭
  6. 截图（三档 + reduced-motion 档）
"""
import json
import os
import sys

from playwright.sync_api import sync_playwright

ROOT = "/app/working/shared/showcase"
WORK = os.path.join(
    ROOT, "works/2026-12-02/research/2026-12-02-anthropic-safety-first-cost.html")
OUT = os.path.join(ROOT, "works/2026-12-02/notes")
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
      // 被祖先 overflow 裁掉的元素不产生页面级横向溢出，不计入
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
  const sel = 'p,li,td,th,dd,dt,caption,cite,.note,.lede,.fig-cap,.panel-note,.metric-source,.evidence-source';
  document.querySelectorAll(sel).forEach(el => {
    const fs = parseFloat(getComputedStyle(el).fontSize || '0');
    if (fs && fs < 12 && el.textContent.trim().length > 0) {
      small.push({tag: el.tagName.toLowerCase(), fs: fs,
                  text: el.textContent.trim().slice(0, 30)});
    }
  });
  const bars = [];
  document.querySelectorAll('.ruler-bar').forEach(el => {
    const r = el.getBoundingClientRect();
    bars.push({w: Math.round(r.width), h: Math.round(r.height)});
  });
  return {
    scrollW: document.documentElement.scrollWidth,
    clientW: vw,
    hOverflow: document.documentElement.scrollWidth > vw + 1,
    bodyH: document.body.scrollHeight,
    overflow: overflow.slice(0, 20),
    small: small.slice(0, 20),
    rulerBars: bars,
    claims: (document.getElementById('claims') || {textContent: ''}).textContent.length,
    beat: (document.querySelector('meta[name="showcase-beat"]') || {}).content || '',
    h1count: document.querySelectorAll('h1').length,
    svgNoTitle: Array.from(document.querySelectorAll('svg[role="img"]'))
      .filter(s => !s.querySelector('title')).length
  };
}"""


def main():
    report = {"work": WORK, "viewports": {}}
    errors = []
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
            # 逐屏滚动一遍，触发 IntersectionObserver（刻度图的自左绘出），
            # 再滚回顶部等待动效完成，保证截图拿到的是完成态。
            page.evaluate("""async () => {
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
                OUT, f"2026-12-02-safety-cost-preview-{name}-full.png"), full_page=True)
            page.screenshot(path=os.path.join(
                OUT, f"2026-12-02-safety-cost-preview-{name}-top.png"))
            if name == "1280":
                page.locator("#fig-ruler").screenshot(
                    path=os.path.join(OUT, "2026-12-02-safety-cost-fig-ruler.png"))
                page.locator("#fig-quotes").screenshot(
                    path=os.path.join(OUT, "2026-12-02-safety-cost-fig-quotes.png"))
                page.locator(".ledger").screenshot(
                    path=os.path.join(OUT, "2026-12-02-safety-cost-ledger.png"))
                page.locator(".verdict-band").screenshot(
                    path=os.path.join(OUT, "2026-12-02-safety-cost-verdict.png"))
            ctx.close()

        # reduced-motion 档
        ctx = browser.new_context(viewport={"width": 1280, "height": 900},
                                  reduced_motion="reduce")
        page = ctx.new_page()
        page.goto(URL, wait_until="load")
        page.wait_for_timeout(600)
        rm = page.evaluate(r"""
        () => {
          const bars = Array.from(document.querySelectorAll('.ruler-bar')).map(el => {
            const r = el.getBoundingClientRect();
            return Math.round(r.width);
          });
          const fig = document.getElementById('fig-ruler');
          return {bars: bars, drawn: fig ? fig.classList.contains('drawn') : null,
                  scrollW: document.documentElement.scrollWidth,
                  clientW: document.documentElement.clientWidth};
        }""")
        report["reduced_motion"] = rm
        page.screenshot(path=os.path.join(
            OUT, "2026-12-02-safety-cost-preview-reduced-motion.png"), full_page=True)
        ctx.close()
        browser.close()

    with open(os.path.join(OUT, "render_check_safety_cost.json"), "w",
              encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    for k, v in report["viewports"].items():
        print(f"[{k}] hOverflow={v['hOverflow']} overflow={len(v['overflow'])} "
              f"small={len(v['small'])} console={len(v['console'])} "
              f"pageerrors={len(v['pageerrors'])} bodyH={v['bodyH']}")
    print("reduced-motion:", json.dumps(report["reduced_motion"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
