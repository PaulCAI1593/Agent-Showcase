#!/usr/bin/env python3
"""断言逐字回查 + 指标标签核对（对应 claim_gate 的归一化口径）。
用法：/app/venv/bin/python check_claims.py <作品路径>
"""
import json
import os
import re
import sys

PUNCT = '，。、；：""\'\'（）()·—…!！?？「」《》'


def normalize(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'\s+', '', s)
    for c in PUNCT:
        s = s.replace(c, '')
    return s


def strip_code(html):
    html = re.sub(r'<!--.*?-->', '', html, flags=re.S)
    html = re.sub(r'<script\b.*?</script>', '', html, flags=re.S | re.I)
    html = re.sub(r'<style\b.*?</style>', '', html, flags=re.S | re.I)
    html = re.sub(r'<(title|h1)\b[^>]*>.*?</\1>', r'<\1></\1>', html, flags=re.S | re.I)
    return html


path = sys.argv[1]
raw = open(path, encoding='utf-8').read()
body = normalize(re.sub(r'<[^>]+>', ' ', strip_code(raw)))

claims = json.loads(re.search(
    r'<script type="application/json" id="claims">\s*(\[.*?\])\s*</script>',
    raw, re.S).group(1))

print('claims 条数：%d' % len(claims))
ok = 0
for i, c in enumerate(claims, 1):
    hit = normalize(c['quote']) in body
    ok += hit
    print('  %d %-6s value=%-12s label=%s' % (i, 'OK' if hit else 'MISS',
          c['value'], c['label']))
print('逐字命中：%d/%d' % (ok, len(claims)))

# ── 指标标签核对：.metric-label 只允许出现指定原文 ──────────────────
ALLOWED = [
    'CME 12月会议加息25个基点概率（12-09 口径）',
    'CME 12月会议加息50个基点概率（12-09 口径）',
    'CME 至 2027 年 1 月累计加息50个基点概率（12-09 口径）',
    '纳斯达克综合指数收盘点位（12-09）',
    '费城半导体指数 · 12/09 单日涨幅',
    '上证指数午盘点位（12-10）',
    '深证成指午盘涨跌幅（12-10）',
    '科创50午盘涨跌幅（12-10）',
    '恒生指数午盘点位（12-10）',
    '美国11月非农新增就业（12-04 公布口径）',
    '当前联邦基金利率区间',
    '纽约联储1年通胀预期（12-08 公布口径）',
    '红皮书商业零售销售周同比（12-08 口径）',
]
labels = re.findall(r'<div class="metric-label">(.*?)</div>', raw, re.S)
labels = [re.sub(r'<[^>]+>', '', l).strip() for l in labels]
print('\n.metric-label 共 %d 个' % len(labels))
bad = [l for l in labels if l not in ALLOWED]
for l in labels:
    print('  %s %s' % ('OK ' if l in ALLOWED else 'BAD', l))
print('越界标签：%d' % len(bad))

# ── 指标值核对 ────────────────────────────────────────────────────
EXPECT = {
    '当前联邦基金利率区间': '4.00%–4.25%',
    '美国11月非农新增就业（12-04 公布口径）': '-0.6万人',
    'CME 12月会议加息25个基点概率（12-09 口径）': '94.9%',
    'CME 12月会议加息50个基点概率（12-09 口径）': '5.1%',
    'CME 至 2027 年 1 月累计加息50个基点概率（12-09 口径）': '67.0%',
    '纳斯达克综合指数收盘点位（12-09）': '24063.38点',
    '费城半导体指数 · 12/09 单日涨幅': '涨超3%',
    '上证指数午盘点位（12-10）': '3673.08点',
    '深证成指午盘涨跌幅（12-10）': '2.34%',
    '科创50午盘涨跌幅（12-10）': '4.15%',
    '恒生指数午盘点位（12-10）': '22439.6点',
    '纽约联储1年通胀预期（12-08 公布口径）': '3.49%',
    '红皮书商业零售销售周同比（12-08 口径）': '9.6%',
}
cards = re.findall(
    r'<div class="metric-value[^"]*">(.*?)</div>\s*<div class="metric-label">(.*?)</div>',
    raw, re.S)
vbad = 0
for v, l in cards:
    v = re.sub(r'<[^>]+>', '', v).strip()
    l = re.sub(r'<[^>]+>', '', l).strip()
    exp = EXPECT.get(l)
    if exp is None:
        print('  BAD 未登记标签 %s' % l); vbad += 1
    elif exp != v:
        print('  BAD %s 值=%s 应为=%s' % (l, v, exp)); vbad += 1
print('指标值不符：%d' % vbad)

# ── 标签齐备性 ────────────────────────────────────────────────────
missing = [k for k in EXPECT if k not in labels]
print('缺失指标：%s' % (missing if missing else '无'))

print('\n文件大小：%d B' % os.path.getsize(path))
sys.exit(0 if (ok == len(claims) and not bad and not vbad and not missing) else 1)
