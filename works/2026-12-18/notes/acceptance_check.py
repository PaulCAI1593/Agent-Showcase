# -*- coding: utf-8 -*-
"""交付验收：文件大小、断言逐字命中、语义词汇表、追踪线、远程依赖、对比度。"""
import json, re, os

P = "/app/working/shared/showcase/works/2026-12-18/research/2026-12-18-domestic-compute-price-ledger.html"
html = open(P, encoding="utf-8").read()
size = len(html.encode("utf-8"))
lines = []
lines.append("文件            : %s" % P)
lines.append("字节数          : %d  (>10KB 门槛 10240 -> %s)" % (size, "通过" if size > 10240 else "未通过"))
lines.append("远程依赖(http)  : %s" % (re.findall(r'(?:src|href)\s*=\s*["\']https?://[^"\']+', html) or "无"))
lines.append("本地资源引用    : %s" % re.findall(r'@import url\([^)]+\)', html))
lines.append("未替换占位符    : %s" % (re.findall(r'\{\{.*?\}\}', html) or "无"))
lines.append("追踪线          : %s" % re.search(r'name="showcase-beat" content="([^"]+)"', html).group(1))
lines.append("标题            : %s" % re.search(r'<title>(.*?)</title>', html, re.S).group(1))

m = re.search(r'<script type="application/json" id="claims">(.*?)</script>', html, re.S)
claims = json.loads(m.group(1))
lines.append("断言条数        : %d  (3~8 区间 -> %s)" % (len(claims), "通过" if 3 <= len(claims) <= 8 else "未通过"))
allhit = True
for c in claims:
    hit = c["quote"] in html
    allhit &= hit
    lines.append("  [%s] value=%-14s quote=%-14s label=%s" % ("逐字命中" if hit else "未命中",
                 c["value"], c["quote"], c["label"]))
lines.append("全部 quote 逐字命中: %s" % ("是" if allhit else "否"))

vocab = [
    (".metrics > .metric", r'<div class="metrics">\s*<div class="metric">'),
    (".metric-value", r'class="metric-value'),
    (".metric-label", r'class="metric-label"'),
    (".metric-source", r'class="metric-source"'),
    (".verdict", r'class="verdict"'),
    (".timeline > .timeline-item", r'class="timeline">.*?<li class="timeline-item">'),
    (".timeline-date / .timeline-title / .timeline-detail", r'class="timeline-(date|title|detail)"'),
    (".evidence > .evidence-item", r'class="evidence">.*?<div class="evidence-item">'),
    (".evidence-quote / .evidence-source", r'class="evidence-(quote|source)"'),
]
lines.append("语义词汇表      :")
for name, pat in vocab:
    lines.append("  [%s] %s" % ("有" if re.search(pat, html, re.S) else "缺", name))

labels = re.findall(r'<div class="metric-label">(.*?)</div>', html, re.S)
lines.append("指标标签（%d 条）：" % len(labels))
for l in labels:
    lines.append("  · %s" % re.sub(r"<[^>]+>", "", l))

def lum(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    f = lambda x: x/12.92 if x <= 0.03928 else ((x+0.055)/1.055)**2.4
    r, g, b = [f(x) for x in c]; return 0.2126*r+0.7152*g+0.0722*b
def cr(a, b):
    la, lb = lum(a), lum(b); hi, lo = max(la, lb), min(la, lb); return (hi+0.05)/(lo+0.05)
pairs = [("正文 #171a18 / 纸面 #eaedea", "#171a18", "#eaedea"),
         ("次要文字 #4f5551 / 纸面", "#4f5551", "#eaedea"),
         ("三级文字 #646b67 / 纸面", "#646b67", "#eaedea"),
         ("强调 #7d5a1c / 纸面", "#7d5a1c", "#eaedea"),
         ("深带文字 #eef0ee / #121513", "#eef0ee", "#121513"),
         ("深带次要 #b3bbb6 / #121513", "#b3bbb6", "#121513"),
         ("口径色 #3c5a6e / 纸面", "#3c5a6e", "#eaedea"),
         ("警示色 #a8451f / 纸面", "#a8451f", "#eaedea")]
lines.append("文字对比度（正文阈值 4.5:1）：")
worst = 99
for name, fg, bg in pairs:
    v = cr(fg, bg); worst = min(worst, v)
    lines.append("  %-34s %.2f:1  %s" % (name, v, "通过" if v >= 4.5 else "未通过"))
lines.append("最低值          : %.2f:1" % worst)
lines.append("非文本图形最低  : 3:1 阈值 —— 条形填充最低 #3c5a6e 对纸面 %.2f:1" % cr("#3c5a6e", "#eaedea"))

out = "\n".join(lines)
print(out)
open("/app/working/shared/showcase/works/2026-12-18/notes/acceptance-check.txt", "w", encoding="utf-8").write(out + "\n")
