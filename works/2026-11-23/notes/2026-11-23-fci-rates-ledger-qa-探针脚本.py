#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""#468 作品结构实测探针（只读，不改作品）"""
import re, sys, json, hashlib

P = "/app/working/shared/showcase/works/2026-11-23/research/2026-11-23-fci-rates-ledger.html"
raw = open(P, encoding="utf-8").read()
b = open(P, "rb").read()

print("=== 0. 文件 ===")
print("path       :", P)
print("bytes      :", len(b))
print("chars      :", len(raw))
print("sha256     :", hashlib.sha256(b).hexdigest())

print("\n=== 1. 标签计数（源文本正则）===")
for name, pat in [
    ("<section",            r"<section\b"),
    ("</section>",          r"</section>"),
    ("<dl",                 r"<dl\b"),
    ("</dl>",               r"</dl>"),
    ("<table",              r"<table\b"),
    ("</table>",            r"</table>"),
    ("<tr",                 r"<tr\b"),
    ("class=\"metric\"",     r"class=\"metric\""),
    ("class=\"metric-value\"", r"class=\"metric-value\""),
    ("class=\"metric-label\"", r"class=\"metric-label\""),
    ("class=\"metric-source\"", r"class=\"metric-source\""),
    ("<dl> inside mast-meta", None),
    ("addEventListener",    r"addEventListener"),
    ("<h1",                 r"<h1\b"),
    ("<h2",                 r"<h2\b"),
    ("<h3",                 r"<h3\b"),
    ("<svg",                r"<svg\b"),
    ("<figure",             r"<figure\b"),
    ("SLOT 标记",            r"<!--\s*SLOT-[A-Z]\s*-->"),
    ("http(s) 外链",         r"https?://[^\s\"')]+"),
]:
    if pat is None:
        continue
    print(f"{name:22s}: {len(re.findall(pat, raw))}")

print("\n=== 2. 远程依赖（http/https 引用，非注释内文本）===")
urls = sorted(set(re.findall(r"https?://[^\s\"')]+", raw)))
for u in urls:
    print("  ", u)
print("  count:", len(urls))

print("\n=== 3. 去标签可见字数 ===")
# 去掉 script / style / 注释
t = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
t = re.sub(r"<script\b.*?</script>", "", t, flags=re.S | re.I)
t = re.sub(r"<style\b.*?</style>", "", t, flags=re.S | re.I)
t = re.sub(r"<[^>]+>", "", t)
vis_all = t
# 变体 A：全部可见文本，含空白
a = len(vis_all)
# 变体 B：去所有空白
b2 = len(re.sub(r"\s+", "", vis_all))
# 变体 C：按 CJK 字符计（每个 CJK 记 1，其余非空白串按词计）
cjk = re.findall(r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]", vis_all)
words = re.findall(r"[A-Za-z0-9]+", re.sub(r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]", " ", vis_all))
c = len(cjk) + len(words)
print("  A 含空白全量        :", a)
print("  B 去空白全量        :", b2)
print("  C CJK字+西文词      :", c, f"(CJK {len(cjk)} + 西文/数字词 {len(words)})")
# 变体 D：正文 main 内
m = re.search(r"<main\b.*?</main>", raw, flags=re.S | re.I)
mt = m.group(0) if m else ""
mt = re.sub(r"<!--.*?-->", "", mt, flags=re.S)
mt = re.sub(r"<script\b.*?</script>", "", mt, flags=re.S | re.I)
mt = re.sub(r"<style\b.*?</style>", "", mt, flags=re.S | re.I)
mt = re.sub(r"<[^>]+>", "", mt)
print("  D main 内去空白     :", len(re.sub(r"\s+", "", mt)))
# 变体 E：body 内去空白
bd = re.search(r"<body\b.*?</body>", raw, flags=re.S | re.I)
bt = re.sub(r"<!--.*?-->", "", bd.group(0), flags=re.S)
bt = re.sub(r"<script\b.*?</script>", "", bt, flags=re.S | re.I)
bt = re.sub(r"<style\b.*?</style>", "", bt, flags=re.S | re.I)
bt = re.sub(r"<[^>]+>", "", bt)
print("  E body 内去空白     :", len(re.sub(r"\s+", "", bt)))

print("\n=== 4. claims 块 ===")
cm = re.search(r'<script type="application/json" id="claims">(.*?)</script>', raw, flags=re.S)
if not cm:
    print("  claims 块: 未找到")
else:
    data = json.loads(cm.group(1))
    print("  条数:", len(data))
    body_no_claims = re.sub(r'<script type="application/json" id="claims">.*?</script>', "", raw, flags=re.S)
    for i, c in enumerate(data, 1):
        q = c["quote"]
        print(f"  [{i}] label={c['label']}")
        print(f"      value={c['value']!r}  quote={q!r}")
        print(f"      quote 在全文出现次数={raw.count(q)}  在去掉claims块后出现次数={body_no_claims.count(q)}")
        print(f"      label 在正文出现次数={body_no_claims.count(c['label'])}")
        print(f"      value 在正文出现次数={body_no_claims.count(c['value'])}")

print("\n=== 5. .metric 块逐条 ===")
blocks = re.findall(r'<div class="metric">(.*?)</div>\s*</div>', raw, flags=re.S)
blocks = re.findall(r'<div class="metric">(.*?)(?=<div class="metric">|</div>\s*</div>\s*<p class="note")', raw, flags=re.S)
print("  .metric 块数:", len(blocks))
for i, blk in enumerate(blocks, 1):
    v = re.search(r'class="metric-value">(.*?)</div>', blk, flags=re.S)
    l = re.search(r'class="metric-label">(.*?)</div>', blk, flags=re.S)
    s = re.search(r'class="metric-source">(.*?)</div>', blk, flags=re.S)
    g = lambda m: re.sub(r"\s+", " ", m.group(1)).strip() if m else "<缺失>"
    print(f"  [{i}] value={g(v)}")
    print(f"      label={g(l)}")
    print(f"      source={g(s)}")

print("\n=== 6. beat / meta ===")
for m in re.finditer(r'<meta\s+name="([^"]+)"\s+content="([^"]*)"', raw):
    print(f"  meta {m.group(1)} = {m.group(2)}")
