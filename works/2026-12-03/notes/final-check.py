#!/usr/bin/env python3
"""final-check.py — 交付报告里引用的每个具体数字，最后核一遍。"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SHOWCASE = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REL = 'works/2026-12-03/research/2026-12-03-compute-two-ledgers-supply-glut.html'
raw = open(os.path.join(SHOWCASE, REL), encoding='utf-8').read()
lines = raw.split('\n')

print('=== ① .metric 块行号 ===')
starts = [i + 1 for i, ln in enumerate(lines) if 'class="metric"' in ln]
ends = [i + 1 for i, ln in enumerate(lines) if 'class="metric-source"' in ln]
print('  metric 起始行:', starts)
print('  metric-source 结束行:', ends)
print('  metric 组数:', len(starts))

print('\n=== ② 隐藏规则计数（支撑「不是死规则隐藏」的结论）===')
print('  opacity:0   :', raw.count('opacity:0'), '/', raw.count('opacity: 0'))
print('  visibility:hidden :', raw.count('visibility:hidden'), '/', raw.count('visibility: hidden'))
print('  IntersectionObserver :', raw.count('IntersectionObserver'))
print('  display:none :', raw.count('display:none'), '/', raw.count('display: none'))

print('\n=== ③ 破折号残留 ===')
import html as H
b = raw[raw.index('<body>'):]
t = re.sub(r'<!--.*?-->', '', b, flags=re.S)
t = re.sub(r'<[^>]+>', ' ', t)
t = H.unescape(t)
print('  剥标签后 — 次数:', t.count(chr(0x2014)), '（阈值 8）')
print('  剥标签后 -- 次数:', t.count('--'))
print('  残留处所在行:')
for i, ln in enumerate(lines, 1):
    if chr(0x2014) in ln:
        print('    L%d' % i)

print('\n=== ④ 语义词汇表 class 使用 ===')
for c in ['metric-value', 'metric-label', 'metric-source', 'verdict', 'timeline-item',
          'timeline-date', 'timeline-title', 'timeline-detail',
          'evidence-item', 'evidence-quote', 'evidence-source']:
    print('  .%-16s ×%d' % (c, raw.count('class="%s"' % c) + raw.count('class="%s ' % c)))

print('\n=== ⑤ 字节数 ===')
p = os.path.join(SHOWCASE, REL)
print('  作品 %d B' % os.path.getsize(p))
rp = os.path.join(HERE, '2026-12-03-compute-two-ledgers-supply-glut-交付报告.md')
print('  报告 %d B' % os.path.getsize(rp))
print('  作品目录内 .bak 残留:', [f for f in os.listdir(os.path.dirname(p)) if '.bak' in f] or '无')
