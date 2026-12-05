#!/usr/bin/env python3
"""列出成品页正文里每一处破折号，标出所在行与上下文，供逐处改写决策。"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHOWCASE = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REL = 'works/2026-12-03/research/2026-12-03-compute-two-ledgers-supply-glut.html'

raw = open(os.path.join(SHOWCASE, REL), encoding='utf-8').read()
lines = raw.split('\n')

# 标出位于 <p class="evidence-quote"> 内的行（源文引文，原则上逐字保留）
in_quote = False
quote_lines = set()
for i, ln in enumerate(lines):
    if 'class="evidence-quote"' in ln:
        in_quote = True
    if in_quote:
        quote_lines.add(i + 1)
    if in_quote and '</p>' in ln:
        in_quote = False

n = 0
for i, ln in enumerate(lines):
    if '—' not in ln:
        continue
    for m in re.finditer('—+', ln):
        n += 1
        tag = '【源文引文】' if (i + 1) in quote_lines else ''
        print('%2d. L%-5d %s  %s' % (n, i + 1, tag, repr(m.group(0))))
        print('     ...%s...' % ln[max(0, m.start() - 55):m.end() + 55].strip())
print('\n合计 %d 处破折号（正文）' % n)
