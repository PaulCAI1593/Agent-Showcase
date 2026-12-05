#!/usr/bin/env python3
"""拼装《91.9% 的十二月》研究件：head + body 两段 + body 尾段。

分片在 works/2026-12-05/notes/parts/ 下，本脚本只做拼接，
产物写到 works/2026-12-05/research/ 下唯一交付路径。
"""
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # works/2026-12-05
SHOWCASE = os.path.dirname(os.path.dirname(os.path.dirname(BASE)))     # showcase/
PARTS = os.path.join(BASE, 'notes', 'parts')
OUT = os.path.join(BASE, 'research',
                   '2026-12-05-fomc-december-pricing-pre-nonfarm.html')

FILES = ['p1-head.html', 'p2-body.html', 'p3-body.html']

def main():
    chunks = []
    for fn in FILES:
        p = os.path.join(PARTS, fn)
        with open(p, encoding='utf-8') as f:
            chunks.append(f.read())
    html = '\n'.join(chunks)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(html)
    print('写出 %s (%d bytes)' % (OUT, len(html.encode('utf-8'))))

if __name__ == '__main__':
    main()
