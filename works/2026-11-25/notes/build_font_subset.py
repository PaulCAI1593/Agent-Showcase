#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_font_subset.py — 把自托管的思源宋体切片子集化，并 base64 内联进单文件作品。

为什么这么做：
  creative-brief 的硬约束 1 是「单文件 HTML」，约束 2 是「零远程依赖」。
  直接 @import ../../../assets/... 会让作品依赖仓库目录，不是真正自包含。
  这里把用到的字形切成一个 woff2，base64 后写进 <style>，作品双击即开。

用法:
  /app/venv/bin/python3 build_font_subset.py --html <作品 html> --out <css 片段>
  /app/venv/bin/python3 build_font_subset.py --text <纯文本文件> --out <css 片段>
"""
import argparse
import base64
import pathlib
import re
import sys
from html.parser import HTMLParser

from fontTools import subset
from fontTools.ttLib import TTFont

FONT_DIR = pathlib.Path("/app/working/shared/showcase/assets/vendor/fonts")
# (weight, 目录名, 需要的最低像素)
WEIGHTS = [
    (700, "noto-serif-sc-700", 0),
    (600, "noto-serif-sc-600", 0),
]
# 备用安全字符（数字、常用标点、拉丁、常用量测符号）
SAFE = ("0123456789"
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        "abcdefghijklmnopqrstuvwxyz"
        "·—→←↑↓×÷±≈≥≤≠、。，；：？！“”‘’（）《》「」【】"
        "%$€£¥#@&*+=/\\<>[]{}|~^_`"
        "℃°′″")
CJK_PUNCT = "，。、；：？！“”‘’（）《》「」『』【】〔〕—…·～￥"


class _Collector(HTMLParser):
    """按 class 收集正文：全量一份，指定 class 再收一份。"""

    def __init__(self, targets):
        super().__init__(convert_charrefs=True)
        self.targets = set(targets)
        self.stack = []
        self.all = set()
        self.part = set()

    def handle_starttag(self, tag, attrs):
        cls = (dict(attrs).get("class") or "").split()
        self.stack.append(any(t in cls for t in self.targets))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if not data:
            return
        self.all.update(data)
        if any(self.stack):
            self.part.update(data)


def collect_text(src):
    if src.suffix.lower() == ".html":
        raw = src.read_text(encoding="utf-8")
        raw = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
        raw = re.sub(r"<style.*?</style>", " ", raw, flags=re.S)
        raw = re.sub(r"<[^>]+>", " ", raw)
    else:
        raw = src.read_text(encoding="utf-8")
    return raw


def slice_files(wdir):
    d = FONT_DIR / wdir
    return sorted(d.glob("sc*.woff2"))


def cover_codepoints(font):
    cps = set()
    for table in font["cmap"].tables:
        if table.isUnicode():
            cps.update(table.cmap.keys())
    return cps


def fmt_range(cps):
    cps = sorted(cps)
    out, i = [], 0
    while i < len(cps):
        j = i
        while j + 1 < len(cps) and cps[j + 1] == cps[j] + 1:
            j += 1
        if j - i >= 1:
            out.append("U+%X-%X" % (cps[i], cps[j]))
        else:
            out.append("U+%X" % cps[i])
        i = j + 1
    return ",".join(out)


def build(chars_by_weight):
    """返回 (css, 统计列表)。chars_by_weight: {700: set(str), 600: set(str)}"""
    css_parts, stats = [], []
    for weight, wdir, _ in WEIGHTS:
        want = {ord(c) for c in chars_by_weight.get(weight, set())}
        if not want:
            continue
        files = slice_files(wdir)
        if not files:
            continue
        for fp in files:
            font = TTFont(str(fp))
            cps_all = cover_codepoints(font)
            mine = want & cps_all
            if not mine:
                continue
            opts = subset.Options()
            opts.flavor = "woff2"
            opts.desubroutinize = True
            opts.layout_features = ["*"]
            opts.name_IDs = ["*"]
            opts.notdef_outline = True
            opts.drop_tables += ["DSIG"]
            opts.recalc_bounds = True
            sub = subset.Subsetter(options=opts)
            sub.populate(unicodes=sorted(mine))
            sub.subset(font)
            font.flavor = "woff2"
            tmp = pathlib.Path("/tmp/subset-%d-%s.woff2" % (weight, fp.stem))
            font.save(str(tmp))
            raw = tmp.read_bytes()
            data = base64.b64encode(raw).decode("ascii")
            cps = cover_codepoints(font)
            css_parts.append(
                "@font-face{font-family:'Noto Serif SC';font-style:normal;font-weight:%d;"
                "font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2');"
                "unicode-range:%s}" % (weight, data, fmt_range(cps)))
            stats.append((weight, fp.stem, len(raw), len(cps)))
    return "\n".join(css_parts), stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", type=pathlib.Path)
    ap.add_argument("--text", type=pathlib.Path)
    ap.add_argument("--out", type=pathlib.Path, required=True)
    ap.add_argument("--classes600", default="open-sub,open-lede,verdict")
    a = ap.parse_args()
    src = a.html or a.text
    raw = collect_text(src)
    col = _Collector([c for c in a.classes600.split(",") if c])
    col.feed(raw)
    col.close()
    safe = set(SAFE) | set(CJK_PUNCT)
    chars700 = (col.all | safe) | col.part
    chars600 = (col.part | safe)
    css, stats = build({700: chars700, 600: chars600})
    a.out.write_text(css, encoding="utf-8")
    total = 0
    for w, tag, size, n in stats:
        total += size
        print("  subset w%s %-8s %7d B  glyphs~%d" % (w, tag, size, n))
    print("TOTAL raw %d B  base64 %d B  chars700 %d chars600 %d"
          % (total, len(css), len(chars700), len(chars600)))


if __name__ == "__main__":
    main()
