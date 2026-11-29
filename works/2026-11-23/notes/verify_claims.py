#!/usr/bin/env python3
"""claims 逐字命中核对（口径与 tools/claim_gate.py 的 normalize 一致）
用法：python3 verify_claims.py <作品路径>
"""
import json, re, sys
PUNCT = '，。、；：""\'\'（）()·—…!！?？「」《》'
def strip_code(h):
    h = re.sub(r'<!--.*?-->', ' ', h, flags=re.S)
    h = re.sub(r'<script\b.*?</script>', ' ', h, flags=re.S|re.I)
    h = re.sub(r'<style\b.*?</style>', ' ', h, flags=re.S|re.I)
    return h
def normalize(s):
    s = re.sub(r'<[^>]+>', ' ', s); s = re.sub(r'\s+', '', s)
    for c in PUNCT: s = s.replace(c, '')
    return s
html = open(sys.argv[1], encoding='utf-8').read()
nb = normalize(strip_code(html))
claims = json.loads(re.search(r'<script type="application/json" id="claims">(.*?)</script>', html, re.S).group(1))
bad = 0
for c in claims:
    ok = normalize(c['quote']) in nb
    bad += 0 if ok else 1
    print(("PASS" if ok else "FAIL"), "|", c['label'], "|", c['value'], "|", c['quote'])
print("total:", len(claims), "| failed:", bad)
sys.exit(1 if bad else 0)
