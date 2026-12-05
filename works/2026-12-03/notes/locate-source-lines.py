#!/usr/bin/env python3
"""locate-source-lines.py — 在三份本地简报里定位本篇数值的确切行号（交付报告引用用）。"""
import os
import re

SRC = '/app/working/shared/tasks'
FILES = {
    'AI技术动态简报': os.path.join(SRC, '每日AI技术动态简报', '2026-12-02.md'),
    '热点新闻简报': os.path.join(SRC, '每日热点新闻简报', '2026-12-02.md'),
    '股市简报': os.path.join(SRC, '每日股市简报', '2026-12-02.md'),
}
KEYS = ['277ms', '138 tokens/s', '118 元', '98K', '30%—40%', '30% 至 40%', '30%',
        '5000 亿美元', '300 兆瓦', '450 兆瓦', '1.2 吉瓦', '20%', '19 万亿',
        '24800.05', '9883.19', '4.71%', '1.31%']

for tag, path in FILES.items():
    if not os.path.exists(path):
        print('缺失:', path)
        continue
    print('=== %s :: %s ===' % (tag, path))
    lines = open(path, encoding='utf-8').read().split('\n')
    for i, ln in enumerate(lines, 1):
        if any(k in ln for k in KEYS):
            txt = ln.strip()
            if len(txt) > 190:
                txt = txt[:190] + ' …'
            print('  L%-4d %s' % (i, txt))
    print()
