#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""claim_verify.py — #479 断言逐字命中核对（只读，不改作品）

对每条 claim:
  1. quote 是否逐字出现在作品可见正文里（去 script/style/注释/标签后归一化空白）
  2. quote 是否在源文件里按字节逐字命中（给出行号）
  3. value 是否出现在 quote 内
  4. claims.label 是否与正文 .metric-label 逐字一致
用法: python3 claim_verify.py [作品路径] [claims.json 路径]
"""
import json
import re
import sys

HTML = sys.argv[1] if len(sys.argv) > 1 else (
    "/app/working/shared/showcase/works/2026-11-25/creative/"
    "2026-11-25-cobalt-swift-cutoff.html")
CLAIMS = sys.argv[2] if len(sys.argv) > 2 else (
    "/app/working/shared/showcase/works/2026-11-25/notes/claims.json")

raw = open(HTML, encoding="utf-8").read()
lines = raw.split("\n")
claims = json.load(open(CLAIMS, encoding="utf-8"))

vis = re.sub(r"(?is)<script\b[^>]*>.*?</script>", " ", raw)
vis = re.sub(r"(?is)<style\b[^>]*>.*?</style>", " ", vis)
vis = re.sub(r"(?is)<!--.*?-->", " ", vis)
vis = re.sub(r"(?s)<[^>]+>", " ", vis)
norm = lambda s: re.sub(r"\s+", "", s)
vis_n = norm(vis)

# claims 块自身所在行区间（用于区分"正文命中"与"只命中 claims 块"）
m = re.search(r'<script type="application/json" id="claims">', raw)
blk_start = raw[:m.start()].count("\n") + 1 if m else 0
blk_end = blk_start
if m:
    blk_end = raw[:raw.index("</script>", m.start())].count("\n") + 1

ok_all = True
for i, c in enumerate(claims, 1):
    q, v, lab = c["quote"], c["value"], c["label"]
    body_lines = [n for n, l in enumerate(lines, 1)
                  if q in l and not (blk_start <= n <= blk_end)]
    all_lines = [n for n, l in enumerate(lines, 1) if q in l]
    ml = ('<span class="metric-label">' + lab + "</span>") in raw
    hit = norm(q) in vis_n
    vin = v in q
    ok = bool(hit and body_lines and ml and vin)
    ok_all = ok_all and ok
    print("[%d] %s" % (i, "PASS" if ok else "FAIL"))
    print("    label  : " + lab)
    print("    value  : " + v)
    print("    quote  : " + q)
    print("    quote_in_rendered_text : %s" % hit)
    print("    byte_exact_body_lines  : %s" % body_lines)
    print("    byte_exact_all_lines   : %s" % all_lines)
    print("    value_in_quote         : %s" % vin)
    print("    metric_label_match     : %s" % ml)
print()
print("claims_block_lines: %d-%d" % (blk_start, blk_end))
print("ALL_PASS: %s" % ok_all)
