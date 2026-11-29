#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""qa_483.py — #483 作品的功能与契约自检（只读，不改作品）

检查项：
  A. claims 6 条 quote 是否在正文逐字存在（用 claim_gate 同款归一化）
  B. beat meta / claims 块 / 远程依赖 0
  C. 四项交互是否真的改变 DOM
  D. 375px 无横向滚动；console 无 error
"""
import json
import os
import re
import sys

from playwright.sync_api import sync_playwright

FILE = "/app/working/shared/showcase/works/2026-11-26/creative/2026-11-26-cobalt-swift-two-pipes.html"
PUNCT = "。，、；：？！“”‘’（）《》〈〉【】〔〕…—·-,.?!\"'()[]{}<>/\\|;:=+*&#@%$~`^_"

def normalize(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"\s+", "", s)
    for c in PUNCT:
        s = s.replace(c, "")
    return s

raw = open(FILE, encoding="utf-8").read()
body = re.sub(r"(?is)<style\b[^>]*>.*?</style>", " ", raw)
body = re.sub(r"(?is)<script\b[^>]*id=\"claims\"[^>]*>.*?</script>", " ", body)
body = re.sub(r"(?is)<script\b[^>]*>.*?</script>", " ", body)
nbody = normalize(body)

cl = json.loads(re.search(r'(?s)<script type="application/json" id="claims">(.*?)</script>', raw).group(1))
print("== A. claims 逐字核对 ==")
allok = True
for i, c in enumerate(cl, 1):
    hit = normalize(c["quote"]) in nbody
    allok &= hit
    print(f"  {i}. {'HIT ' if hit else 'MISS'} value={c['value']!r} label={c['label']!r} quote={c['quote']!r}")
print(f"  claims 条数 = {len(cl)} (3~8 区间: {3 <= len(cl) <= 8})；全部 HIT = {allok}")

print("== B. 契约 ==")
print("  beat meta:", re.search(r'<meta name="showcase-beat" content="([^"]+)"', raw).group(1))
print("  远程 src/href:", len(re.findall(r'<(?:script|img|link)[^>]*(?:src|href)="https?://', raw)))
print("  fetch/XHR:", len(re.findall(r"\bfetch\(|new XMLHttpRequest", raw)))
print("  收尾:", raw.rstrip()[-30:].replace("\n", " "))

print("== C/D. 交互与 375px ==")
errs = []
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    pg = br.new_page(viewport={"width": 1440, "height": 900})
    pg.on("pageerror", lambda e: errs.append(str(e)[:160]))
    pg.on("console", lambda m: errs.append("console:" + m.text[:160]) if m.type == "error" else None)
    pg.goto("file://" + FILE, wait_until="load")
    pg.wait_for_timeout(800)

    r1 = pg.text_content("#ro-index")
    pg.eval_on_selector("#price-range", "el => { el.value = 45000; el.dispatchEvent(new Event('input')) }")
    pg.wait_for_timeout(300)
    r2 = pg.text_content("#ro-index")
    print(f"  交互1 钴价滑块：指数 {r1} -> {r2} 变化 = {r1 != r2}；档位 = {pg.text_content('#ro-band')}")

    s1 = pg.text_content("#stage-mine")
    pg.eval_on_selector("#date-range", "el => { el.value = 3; el.dispatchEvent(new Event('input')) }")
    pg.wait_for_timeout(300)
    s2 = pg.text_content("#stage-mine")
    print(f"  交互2 阶段机：文案长度 {len(s1)} -> {len(s2)} 变化 = {s1 != s2}；时间轴节点 on = {pg.eval_on_selector_all('.tl-node.on', 'els => els.length')}")
    print(f"  交互2 清算管当前：{s2[:40]}...")

    pg.click(".mrow[data-i='2']")
    pg.wait_for_timeout(400)
    print(f"  交互3 绕过矩阵：标题 = {pg.text_content('#m-title')}；成本条 = {pg.eval_on_selector_all('.cost .cb i', 'els => els.map(e => e.style.width)')}")

    pg.click(".lrow >> nth=0")
    pg.click(".lrow >> nth=4")
    pg.wait_for_timeout(300)
    print(f"  交互4 台账钉住：已钉住 {pg.text_content('#pin-count')}；条目 = {pg.eval_on_selector_all('.pin', 'els => els.length')}")

    pg.set_viewport_size({"width": 375, "height": 780})
    pg.wait_for_timeout(400)
    ov = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
    print(f"  375px 横向溢出 = {ov} px（0 = 通过）")
    br.close()

print("== 运行时错误 ==")
print("  无" if not errs else "  有: " + "; ".join(errs))
sys.exit(0 if (allok and not errs and ov == 0) else 1)
