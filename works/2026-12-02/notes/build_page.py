#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""拼装作品页：parts 顺序拼接 + 三维片段 base64 内联。"""
import base64, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(HERE, 'parts')
OUT = '/app/working/shared/showcase/works/2026-12-02/creative/2026-12-02-ascend-118-yuan-hour.html'
ORDER = ['part-00-head.html', 'part-01-hero.html', 'part-02-time.html',
         'part-03-calc.html', 'part-04-compare.html', 'part-05-industry.html',
         'part-06-foot.html']

def b64(name):
    p = os.path.join(HERE, name)
    if not os.path.exists(p):
        return ''
    return base64.b64encode(open(p, 'rb').read()).decode()

html = []
for name in ORDER:
    html.append(open(os.path.join(PARTS, name), encoding='utf-8').read())
src = '\n'.join(html)

subs = {
    '__WEBM_CARD__': b64('ascend-card.webm'),
    '__POST_CARD__': b64('ascend-card-poster.jpg'),
    '__WEBM_RACK__': b64('ascend-rack.webm'),
    '__POST_RACK__': b64('ascend-rack-poster.jpg'),
}
for k, v in subs.items():
    src = src.replace(k, v)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(src)
print('out:', OUT, os.path.getsize(OUT), 'bytes')
missing = [k for k, v in subs.items() if not v]
if missing:
    print('WARNING missing media:', missing)
