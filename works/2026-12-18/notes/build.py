#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""作品单 #543 · 构建脚本
把三个构建分片组装成单文件 HTML；每写完一节立即落盘一次，
每次落盘的文件都是完整可开的（含空 claims 块与 </body></html>）。
"""
import os, sys, hashlib, time

BASE  = "/app/working/shared/showcase/works/2026-12-18"
NOTES = os.path.join(BASE, "notes")
OUT   = os.path.join(BASE, "research", "2026-12-18-domestic-compute-price-ledger.html")

sys.path.insert(0, NOTES)
from build_a import PART_A
from build_b import PART_B
from build_c import PART_C

EMPTY_CLAIMS = '\n<script type="application/json" id="claims">\n[\n]\n</script>\n</body>\n</html>\n'


def write(parts, tag):
    html = "".join(parts)
    if "</html>" not in html:
        html += EMPTY_CLAIMS
    tmp = OUT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(html)
    os.replace(tmp, OUT)
    raw = html.encode("utf-8")
    print("[build] %-12s bytes=%-7d sha256=%s" % (tag, len(raw), hashlib.sha256(raw).hexdigest()[:16]))
    return html


if __name__ == "__main__":
    t0 = time.time()
    write([PART_A], "skeleton")
    write([PART_A, PART_B], "sec1-4")
    write([PART_A, PART_B, PART_C], "full")
    print("[build] out=%s  elapsed=%.2fs" % (OUT, time.time() - t0))
