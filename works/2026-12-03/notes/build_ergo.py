#!/usr/bin/env python3
"""build_ergo.py — 组装最终单文件作品：字体子集 base64 内联 + 写入 creative/ 目录。"""
import base64, os, re, sys, json
from fontTools.ttLib import TTFont
from fontTools.subset import Subsetter, Options

ROOT = "/app/working/shared/showcase"
NOTES = os.path.join(ROOT, "works/2026-12-03/notes")
SRC = os.path.join(NOTES, "2026-12-03-ergo-trillion-sparse-tide-src.html")
OUT = os.path.join(ROOT, "works/2026-12-03/creative/2026-12-03-ergo-trillion-sparse-tide.html")
FONTS = os.path.join(ROOT, "assets/vendor/fonts")

# --- 1. 收集源文件里用到的字符 ---
def collect_chars(path):
    html = open(path, encoding="utf-8").read()
    html = re.sub(r"<script\b.*?</script>", " ", html, flags=re.S | re.I)
    html = re.sub(r"<style\b.*?</style>", " ", html, flags=re.S | re.I)
    html = re.sub(r"<!--.*?-->", " ", html, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", html)
    return set(text)

def parse_ranges(css_path):
    css = open(css_path, encoding="utf-8").read()
    out = []
    for blk in re.findall(r"@font-face\{(.*?)\}", css, re.S):
        w = re.search(r"font-weight:(\d+)", blk)
        s = re.search(r"src:url\('([^']+)'\)", blk)
        u = re.search(r"unicode-range:([^;]+);", blk)
        if not (w and s and u):
            continue
        rngs = []
        for tok in u.group(1).split(","):
            tok = tok.strip()
            mm = re.match(r"U\+([0-9A-Fa-f]+)-([0-9A-Fa-f]+)$", tok)
            if mm:
                rngs.append((int(mm.group(1), 16), int(mm.group(2), 16)))
            else:
                mm = re.match(r"U\+([0-9A-Fa-f]+)$", tok)
                if mm:
                    c = int(mm.group(1), 16)
                    rngs.append((c, c))
        out.append({"weight": int(w.group(1)), "file": s.group(1),
                    "ranges": rngs, "urange": u.group(1).strip()})
    return out

def in_ranges(cp, ranges):
    for a, b in ranges:
        if a <= cp <= b:
            return True
    return False

def subset_font(src, chars, extra=""):
    f = TTFont(src)
    opts = Options()
    opts.flavor = "woff2"
    opts.desubroutinize = True
    opts.drop_tables += ["DSIG"]
    opts.layout_features = ["kern", "liga", "calt", "locl", "ccmp", "vert", "vrt2"]
    opts.name_IDs = [1, 2, 3, 4, 6]
    opts.notdef_outline = True
    opts.recalc_bounds = True
    sub = Subsetter(options=opts)
    sub.populate(text="".join(chars) + extra)
    sub.subset(f)
    tmp = src + ".subset.woff2"
    f.save(tmp)
    data = open(tmp, "rb").read()
    os.remove(tmp)
    return data

def main():
    chars = collect_chars(SRC)
    css_path = os.path.join(FONTS, "noto-serif-sc.css")
    faces = parse_ranges(css_path)
    blocks = []
    for face in faces:
        need = {c for c in chars if ord(c) > 0x2000 and in_ranges(ord(c), face["ranges"])}
        if not need:
            continue
        path = os.path.join(FONTS, face["file"])
        if not os.path.exists(path):
            continue
        b64 = base64.b64encode(subset_font(path, need)).decode()
        blocks.append(
            "@font-face{font-family:'Noto Serif SC';font-style:normal;"
            f"font-weight:{face['weight']};font-display:swap;"
            f"src:url(data:font/woff2;base64,{b64}) format('woff2');"
            f"unicode-range:{face['urange']};}}")
    css = "\n".join(blocks)
    html = open(SRC, encoding="utf-8").read().replace("/*@FONTS@*/", css)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(html)
    print(json.dumps({"out": OUT, "bytes": len(html.encode("utf-8")),
                      "font_faces": len(blocks), "chars": len(chars)}, ensure_ascii=False))

if __name__ == "__main__":
    main()
