#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_cobalt_swift.py — 组装并校验《被切断的两根管子——钴与 SWIFT 的同一天》

单文件作品组装器。分片源码在 notes/src/，产物落在 creative/。
每次追加一节就跑一次，保证落盘节奏可查。

用法:
  python3 build_cobalt_swift.py --stage 0      # 骨架：head + body 骨架 + 空 claims 块
  python3 build_cobalt_swift.py --stage 1..4   # 逐节追加并落盘
  python3 build_cobalt_swift.py --check        # 只校验，不写产物

校验项:
  1) claims[].quote 必须在成品 HTML 中逐字存在
  2) claims[].label 必须与 .metric-label 原文一致（同一串）
  3) claims[].value 必须能在 quote 中命中
"""
import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path("/app/working/shared/showcase/works/2026-11-25")
SRC = ROOT / "notes" / "src"
OUT = ROOT / "creative" / "2026-11-25-cobalt-swift-cutoff.html"

TITLE = "被切断的两根管子——钴与 SWIFT 的同一天"
DESC = ("两根管子，同一天被切断：一根是刚果（金）的钴，一根是 SWIFT 网络里的俄罗斯银行。"
        "拖动时间轴，看清「断供」与「断通道」如何落在同一天，又如何分岔。")
BEAT = "地缘与能源"

FAVICON = ("data:image/svg+xml,"
           "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
           "%3Crect width='32' height='32' rx='7' fill='%23EDE7DB'/%3E"
           "%3Crect x='3' y='11' width='26' height='6' rx='1' fill='%231B4F91'/%3E"
           "%3Crect x='3' y='21' width='26' height='6' rx='1' fill='%238C5309'/%3E"
           "%3Cpath d='M19 6l3 5-3 5-3-5z' fill='%23A62B1E'/%3E"
           "%3Cpath d='M9 16l3 5-3 5-3-5z' fill='%23A62B1E'/%3E"
           "%3C/svg%3E")

HEAD = """<!DOCTYPE html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="showcase-beat" content="{beat}">
<meta name="description" content="{desc}">
<link rel="icon" href="{favicon}">
<style>
{style}
</style>
</head>
<body class="anim">
<div class="sheet">
{acts}
</div>
<script type="application/json" id="claims">
{claims}
</script>
<script>
{js}
</script>
</body>
</html>
"""


def read(p, default=""):
    p = pathlib.Path(p)
    return p.read_text(encoding="utf-8") if p.exists() else default


def assemble(stage, font_css=""):
    style = read(SRC / "style.css")
    if font_css:
        style = font_css + "\n" + style
    parts = []
    for i in range(1, 5):
        if i <= stage:
            parts.append(read(SRC / f"act{i}.html"))
        else:
            parts.append("<!-- act%d pending -->" % i)
    acts = "\n".join(parts)
    js = read(SRC / "app.js") if stage >= 2 else ""
    claims_path = ROOT / "notes" / "claims.json"
    claims = "[]"
    if claims_path.exists() and stage >= 3:
        claims = json.dumps(json.loads(read(claims_path)), ensure_ascii=False, indent=2)
    return HEAD.format(title=TITLE, desc=DESC, beat=BEAT, favicon=FAVICON,
                       style=style, acts=acts, claims=claims, js=js)


def check(html):
    """返回 (ok, lines)"""
    lines = []
    ok = True
    body = html
    claims_raw = re.search(r'<script type="application/json" id="claims">(.*?)</script>', html, re.S)
    if not claims_raw:
        return False, ["FAIL: 未找到 claims 声明块"]
    try:
        claims = json.loads(claims_raw.group(1))
    except Exception as exc:
        return False, ["FAIL: claims 不是合法 JSON: %s" % exc]
    if not (3 <= len(claims) <= 8):
        ok = False
        lines.append("FAIL: claims 条数 %d，不在 3~8" % len(claims))
    labels_dom = set(re.findall(r'class="[^"]*metric-label[^"]*"[^>]*>(.*?)</', html, re.S))
    labels_dom = {re.sub(r"\s+", " ", x).strip() for x in labels_dom}
    for c in claims:
        for k in ("value", "label", "quote"):
            if k not in c:
                ok = False
                lines.append("FAIL: claim 缺字段 %s -> %r" % (k, c))
        q = c.get("quote", "")
        if q not in body:
            ok = False
            lines.append("FAIL: quote 未在正文逐字命中 -> %r" % q)
        else:
            lines.append("OK  : quote 逐字命中 -> %r" % q)
        if c.get("value", "") not in q:
            ok = False
            lines.append("FAIL: value 未落在 quote 内 -> %r / %r" % (c.get("value"), q))
        lab = c.get("label", "")
        if lab not in labels_dom:
            ok = False
            lines.append("FAIL: label 与 .metric-label 原文不一致 -> %r" % lab)
        else:
            lines.append("OK  : label 与 .metric-label 一致 -> %r" % lab)
    if '<meta name="showcase-beat" content="%s">' % BEAT not in html:
        ok = False
        lines.append("FAIL: 追踪线声明缺失")
    else:
        lines.append("OK  : 追踪线声明 %s" % BEAT)
    remote_ok = True
    for bad in ("https://", "http://"):
        hits = [m for m in re.findall(r'(?:src|href)="([^"]+)"', html) if m.startswith(bad)]
        if hits:
            remote_ok = False
            ok = False
            lines.append("FAIL: 远程依赖 -> %s" % hits)
    if remote_ok:
        lines.append("OK  : 无远程依赖")
    return ok, lines


def build_font_css(text_html, stage):
    """调用子集化工具，把用到的思源宋体切出来 base64 内联。失败则回落到仓库内相对路径。"""
    import subprocess, tempfile, os
    tool = ROOT / "notes" / "build_font_subset.py"
    if stage < 1 or not tool.exists():
        return ""
    tmp = ROOT / "notes" / ".subset-src.html"
    tmp.write_text(text_html, encoding="utf-8")
    out = ROOT / "notes" / ".subset-font.css"
    py = "/app/venv/bin/python3"
    r = subprocess.run([py, str(tool), "--html", str(tmp), "--out", str(out)],
                       capture_output=True, text=True, timeout=600)
    if r.returncode != 0 or not out.exists() or out.stat().st_size < 1000:
        print("FONT: 子集化失败 -> 回落相对路径 @import")
        print((r.stderr or "")[-600:])
        return "@import url('../../../assets/vendor/fonts/noto-serif-sc.css');"
    print("FONT: 已内联思源宋体子集 %.1f KB (base64)" % (out.stat().st_size / 1024))
    return out.read_text(encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", type=int, default=0)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--no-font", action="store_true")
    a = ap.parse_args()
    probe = assemble(a.stage)
    font_css = "" if a.no_font else build_font_css(probe, a.stage)
    html = assemble(a.stage, font_css)
    ok, lines = check(html)
    for l in lines:
        print(l)
    if a.check:
        print("CHECK RESULT:", "PASS" if ok else "FAIL")
        sys.exit(0 if ok else 1)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print("WROTE %s (%d bytes, stage=%d)" % (OUT, len(html.encode("utf-8")), a.stage))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
