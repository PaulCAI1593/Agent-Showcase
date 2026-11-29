#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Smiley Sans（得意黑）子集化：抽取本作品实际用到的字符 -> woff2 -> base64 内联。
来源：/app/working/shared/examples/office-web/assets/SmileySans-Oblique.ttf
许可：SIL Open Font License 1.1（可商用、可内联）。仅取用字，不随包分发原始字体文件。
用法：python3 subset_smileysans.py <source.html>
输出：notes/SmileySans-subset.woff2 + notes/SmileySans-subset.b64.txt
"""
import base64, io, os, re, sys
from fontTools import subset
from fontTools.ttLib import TTFont

SRC = "/app/working/shared/examples/office-web/assets/SmileySans-Oblique.ttf"
OUT_DIR = os.path.dirname(os.path.abspath(__file__))

def main():
    html_path = sys.argv[1]
    html = open(html_path, encoding="utf-8").read()
    body = re.sub(r"<script.*?</script>", " ", html, flags=re.S)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", body)
    chars = set(text) | set("0123456789.%+-×≈·—…()《》、，。：；？！／/|:")
    chars |= set(chr(c) for c in range(0x4E00, 0x9FA6)) if False else set()
    unicodes = sorted({ord(c) for c in chars if ord(c) > 0x1F})
    font = TTFont(SRC)
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.desubroutinize = True
    opts.drop_tables += ["DSIG"]
    opts.layout_features = ["*"]
    s = subset.Subsetter(options=opts)
    s.populate(unicodes=unicodes)
    s.subset(font)
    buf = io.BytesIO()
    font.flavor = "woff2"
    font.save(buf)
    data = buf.getvalue()
    woff = os.path.join(OUT_DIR, "SmileySans-subset.woff2")
    with open(woff, "wb") as f:
        f.write(data)
    with open(os.path.join(OUT_DIR, "SmileySans-subset.b64.txt"), "w", encoding="utf-8") as f:
        f.write(base64.b64encode(data).decode("ascii"))
    print("glyphs:", len(unicodes), "woff2 bytes:", len(data), "base64 chars:", len(base64.b64encode(data)))

if __name__ == "__main__":
    main()
