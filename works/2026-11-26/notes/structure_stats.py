#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""structure_stats.py — #479 作品结构实测（只读，不改作品）

用法: python3 structure_stats.py [作品路径]
输出: 去标签可见字数、标签计数、交互绑定、内联图计数、远程依赖计数
"""
import json
import re
import sys

PATH = sys.argv[1] if len(sys.argv) > 1 else (
    "/app/working/shared/showcase/works/2026-11-25/creative/"
    "2026-11-25-cobalt-swift-cutoff.html")
raw = open(PATH, encoding="utf-8").read()
lines = raw.split("\n")

# ── 去标签可见字数：先摘掉 script / style / 注释，再去标签，再去空白 ──
vis = re.sub(r"(?is)<script\b[^>]*>.*?</script>", " ", raw)
vis = re.sub(r"(?is)<style\b[^>]*>.*?</style>", " ", vis)
vis = re.sub(r"(?is)<!--.*?-->", " ", vis)
vis = re.sub(r"(?s)<[^>]+>", " ", vis)
no_space = re.sub(r"\s+", "", vis)
with_space = re.sub(r"\s+", " ", vis).strip()

print("FILE", PATH)
print("BYTES", len(raw.encode("utf-8")))
print("LINES", len(lines))
print("VISIBLE_CHARS_NO_SPACE", len(no_space))
print("VISIBLE_CHARS_WITH_SPACE", len(with_space))
print("VISIBLE_CJK_CHARS", len(re.findall(r"[\u4e00-\u9fff]", vis)))
print("VISIBLE_LATIN_TOKENS", len(re.findall(r"[A-Za-z][A-Za-z0-9%.-]*", vis)))
print("VISIBLE_NUM_TOKENS", len(re.findall(r"\d[\d,.]*", vis)))
print()
for t in ["section", "button", "svg", "img", "video", "canvas", "h1", "h2", "h3", "p", "li", "span"]:
    print("TAG_%s" % t.upper(), len(re.findall(r"(?i)<%s\b" % t, raw)))
print("TAG_RADIO_INPUT", len(re.findall(r"(?i)<input[^>]*type=[\"\']?radio", raw)))
print("TAG_RANGE_INPUT", len(re.findall(r"(?i)<input[^>]*type=[\"\']?range", raw)))
print()
print("ADDEVENTLISTENER_TOTAL", len(re.findall(r"addEventListener\s*\(", raw)))
for i, l in enumerate(lines, 1):
    for m in re.finditer(r"(\w+)\.addEventListener\(\s*[\"\']([a-z]+)[\"\']", l):
        print("  BIND L%d %s.addEventListener(%s)" % (i, m.group(1), m.group(2)))
print()
print("INLINE_SVG_ROOTS", len(re.findall(r"(?i)<svg\b", raw)))
for t in ["rect", "circle", "path", "line", "polygon", "text", "defs"]:
    print("  SHAPE_%s" % t.upper(), len(re.findall(r"(?i)<%s\b" % t, raw)))
print("BASE64_DATA_URI", len(re.findall(r"data:[a-zA-Z0-9/+.-]+;base64,", raw)))
print("BASE64_PAYLOAD_BYTES", sum(len(m) for m in re.findall(r"base64,([A-Za-z0-9+/=]+)", raw)))
print("NON_BASE64_DATA_URI", len(re.findall(r"data:image/", raw)))
print("BASE64_FONT_FACE", len(re.findall(r"@font-face", raw)))
print()
print("REMOTE_SRC_HREF", len(re.findall(r"(?i)(?:src|href)\s*=\s*[\"\']https?://", raw)))
print("REMOTE_URL_CSS", len(re.findall(r"(?i)@import|url\(\s*[\"\']?https?://", raw)))
print("FETCH_XHR", len(re.findall(r"\bfetch\s*\(|XMLHttpRequest", raw)))
print("SCRIPT_WITH_SRC", len(re.findall(r"(?i)<script[^>]*\ssrc=", raw)))
print("ALL_HTTP_URLS", len(re.findall(r"https?://", raw)))
print()
print("SHOWCASE_BEAT_META", re.findall(r"<meta[^>]*showcase-beat[^>]*>", raw))
print("CLAIMS_BLOCKS", len(re.findall(r"<script type=[\"\']application/json[\"\'] id=[\"\']claims[\"\']", raw)))
print("METRIC_LABEL_SPANS", len(re.findall(r"<span class=[\"\'][^\"\']*\bmetric-label\b[^\"\']*[\"\']>", raw)))
