#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_fonts.py — 校验页面里每个思源宋体元素的字形都被内联子集覆盖（不回落系统字体）"""
import json
import pathlib
from playwright.sync_api import sync_playwright

PAGE = "/app/working/shared/showcase/works/2026-11-25/creative/2026-11-25-cobalt-swift-cutoff.html"

with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    pg = br.new_context(viewport={"width": 1440, "height": 900}).new_page()
    pg.goto("file://" + PAGE, wait_until="load")
    pg.wait_for_timeout(2500)
    out = pg.evaluate("""() => {
      const bad = [];
      const seen = new Set();
      document.querySelectorAll('*').forEach(el => {
        const cs = getComputedStyle(el);
        if (!/Noto Serif SC/.test(cs.fontFamily)) return;
        const txt = (el.textContent || '').trim();
        if (!txt || seen.has(txt)) return;
        seen.add(txt);
        const f = cs.fontWeight + ' ' + cs.fontSize + ' "Noto Serif SC"';
        if (!document.fonts.check(f, txt)) {
          bad.push({w: cs.fontWeight, sz: cs.fontSize, t: txt.slice(0, 40)});
        }
      });
      const faces = [];
      document.fonts.forEach(f => faces.push(f.family + '/' + f.weight + '/' + f.status));
      return {bad, faces, loaded: document.fonts.status};
    }""")
    br.close()
print(json.dumps(out, ensure_ascii=False, indent=1)[:4000])
print("FONT COVERAGE:", "PASS" if not out["bad"] else "FAIL (%d)" % len(out["bad"]))
