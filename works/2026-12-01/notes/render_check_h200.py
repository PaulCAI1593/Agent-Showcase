#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""render_check_h200.py —— 本件渲染体检（只读，不改作品）

检查项：
  1. console 错误 / 页面异常
  2. 横向溢出（375 / 768 / 1280 三档）
  3. 元素越界（宽度超出视口的元素清单）
  4. 小于 12px 的正文级文本
  5. 截图（三档 + reduced-motion 档）
"""
import json
import os
import sys

from playwright.sync_api import sync_playwright

ROOT = "/app/working/shared/showcase"
WORK = os.path.join(
    ROOT, "works/2026-12-01/research/2026-12-01-h200-dual-channel-cutoff.html")
OUT = os.path.join(ROOT, "works/2026-12-01/notes")
URL = "file://" + WORK

VIEWPORTS = [("375", 375, 812), ("768", 768, 1024), ("1280", 1280, 900)]

PROBE = r"""
() => {
  const vw = document.documentElement.clientWidth;
  const overflow = [];
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) return;
    if (r.right > vw + 1.5 || r.left < -1.5) {
      overflow.push({
        tag: el.tagName.toLowerCase(),
        cls: (el.className && el.className.baseVal !== undefined
              ? el.className.baseVal : el.className || '').toString().slice(0, 60),
        left: Math.round(r.left), right: Math.round(r.right), vw: vw
      });
    }
  });
  const small = [];
  const sel = 'p,li,td,th,dd,dt,caption,cite,.note,.lede,.scope-note,.meter-note,.fig-cap';
  document.querySelectorAll(sel).forEach(el => {
    const fs = parseFloat(getComputedStyle(el).fontSize || '0');
    if (fs && fs < 12 && el.textContent.trim().length > 0) {
      small.push({tag: el.tagName.toLowerCase(), fs: fs,
                  text: el.textContent.trim().slice(0, 30)});
    }
  });
  return {
    scrollW: document.documentElement.scrollWidth,
    clientW: vw,
    hOverflow: document.documentElement.scrollWidth > vw + 1,
    bodyH: document.body.scrollHeight,
    overflow: overflow.slice(0, 20),
    small: small.slice(0, 20),
    claims: (document.getElementById('claims') || {textContent: ''}).textContent.length
  };
}
"""


def main():
    report = {"url": URL, "viewports": [], "console": [], "pageerrors": []}
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox","--disable-dev-shm-usage","--font-render-hinting=none"])
        for name, w, h in VIEWPORTS:
            page = browser.new_page(viewport={"width": w, "height": h},
                                    device_scale_factor=2 if w < 800 else 1)
            page.on("console", lambda m: report["console"].append(
                "%s %s: %s" % (name, m.type, m.text)) if m.type in ("error", "warning") else None)
            page.on("pageerror", lambda e: report["pageerrors"].append(str(e)))
            page.goto(URL, wait_until="load")
            page.wait_for_timeout(900)
            res = page.evaluate(PROBE)
            res["viewport"] = name
            report["viewports"].append(res)
            page.screenshot(path=os.path.join(
                OUT, "2026-12-01-h200-preview-%s-full.png" % name),
                full_page=True)
            page.screenshot(path=os.path.join(
                OUT, "2026-12-01-h200-preview-%s-top.png" % name))
            page.close()

        # reduced-motion 档
        ctx = browser.new_context(viewport={"width": 1280, "height": 900},
                                  reduced_motion="reduce")
        page = ctx.new_page()
        page.goto(URL, wait_until="load")
        page.wait_for_timeout(500)
        page.evaluate("""() => {
            const s = document.querySelector('.schematic');
            s.scrollIntoView();
        }""")
        page.wait_for_timeout(600)
        rm = page.evaluate(
            "() => {const d=document.querySelectorAll('.schematic .draw');"
            "const hs=document.querySelectorAll('.schematic .head');"
            "return {drawOffset:[...d].map(e=>getComputedStyle(e).strokeDashoffset),"
            "headOpacity:[...hs].map(e=>getComputedStyle(e).opacity)};}")
        report["reducedMotion"] = rm
        page.screenshot(path=os.path.join(
            OUT, "2026-12-01-h200-preview-reduced-motion.png"))
        ctx.close()
        browser.close()

    print(json.dumps(report, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
