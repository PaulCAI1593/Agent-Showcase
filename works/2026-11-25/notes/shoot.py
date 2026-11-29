#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""shoot.py — 作品预览图生成器（过程材料）

用法:
  python3 shoot.py                      # 桌面 + 移动 两张全页图
  python3 shoot.py --width 1440 --out preview-desktop.png --full
  python3 shoot.py --clip "#act-open" --out crop.png
"""
import argparse
import pathlib
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path("/app/working/shared/showcase/works/2026-11-25")
PAGE = ROOT / "creative" / "2026-11-25-cobalt-swift-cutoff.html"
NOTES = ROOT / "notes"
CHROME = "/usr/bin/chromium"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--width", type=int, default=1440)
    ap.add_argument("--height", type=int, default=900)
    ap.add_argument("--out", default="preview-desktop.png")
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--clip", default="")
    ap.add_argument("--reduce", action="store_true")
    ap.add_argument("--click", default="")
    ap.add_argument("--scroll", type=int, default=0)
    ap.add_argument("--evaljs", default="")
    a = ap.parse_args()

    errs = []
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox", "--font-render-hinting=none"])
        ctx = br.new_context(viewport={"width": a.width, "height": a.height},
                             device_scale_factor=2 if a.width < 500 else 1,
                             reduced_motion="reduce" if a.reduce else "no-preference")
        pg = ctx.new_page()
        pg.on("console", lambda m: errs.append("[console.%s] %s" % (m.type, m.text)))
        pg.on("pageerror", lambda e: errs.append("[pageerror] %s" % e))
        pg.goto("file://" + str(PAGE), wait_until="load")
        pg.wait_for_timeout(2600)
        if a.click:
            pg.click(a.click)
            pg.wait_for_timeout(900)
        if a.evaljs:
            pg.evaluate(a.evaljs)
            pg.wait_for_timeout(1200)
        if a.scroll:
            pg.evaluate("window.scrollTo(0,%d)" % a.scroll)
            pg.wait_for_timeout(700)
        out = NOTES / a.out
        if a.clip:
            pg.locator(a.clip).first.screenshot(path=str(out))
        else:
            pg.screenshot(path=str(out), full_page=a.full)
        # 横向溢出检测
        ov = pg.evaluate("""() => {
            const d = document.documentElement;
            const bad = [];
            document.querySelectorAll('*').forEach(el => {
                const r = el.getBoundingClientRect();
                if (r.right > d.clientWidth + 1 || r.left < -1) {
                    bad.push(el.tagName + '.' + (el.className||'').toString().slice(0,40) + ' @' + Math.round(r.left) + '-' + Math.round(r.right));
                }
            });
            return {scrollW: d.scrollWidth, clientW: d.clientWidth, bad: bad.slice(0,12)};
        }""")
        br.close()
    print("SAVED", out)
    print("OVERFLOW", ov)
    if errs:
        print("JS ISSUES:")
        for e in errs[:20]:
            print("  ", e)
    else:
        print("JS ISSUES: none")


if __name__ == "__main__":
    main()
