#!/usr/bin/env python3
"""
probe-firstscreen.py — 首屏可见叶子实测（复刻 audit_pages.py 的判定口径）

audit_pages.py 只在判「首屏空白」时才打印问题，不打印实际可见数。
这里用同一套判定（合成可见性 + 首屏内 + 排除 fixed）把数字打出来，
作为交付报告里「首屏可见叶子 > 0」的实测证据。
"""

import os
import sys

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SHOWCASE = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REL = 'works/2026-12-03/research/2026-12-03-compute-two-ledgers-supply-glut.html'

VIS_JS = """() => {
    const vh = window.innerHeight;
    const text = e => (e.textContent || '').trim();
    const cands = [...document.querySelectorAll('body *')].filter(e => {
        if (!text(e)) return false;
        const hasTextChild = [...e.childNodes].some(
            n => n.nodeType === 3 && (n.textContent || '').trim().length);
        const hasVisibleChild = [...e.children].some(c => text(c));
        if (!hasTextChild && !hasVisibleChild) return false;
        const r = e.getBoundingClientRect();
        if (r.height <= 2 || r.width <= 2) return false;
        if (r.bottom <= 0 || r.top >= vh) return false;
        if (getComputedStyle(e).position === 'fixed') return false;
        let op = 1, el = e;
        while (el && el !== document.body) {
            const cs = getComputedStyle(el);
            op *= parseFloat(cs.opacity);
            if (cs.visibility === 'hidden' || cs.display === 'none') { op = 0; break; }
            el = el.parentElement;
        }
        return op > 0.05;
    });
    return {len: cands.length, sample: cands.slice(0,6).map(e => (e.textContent||'').trim().slice(0,28))};
}"""

HIDDEN_JS = """() => {
    const vh = window.innerHeight;
    const els = [...document.querySelectorAll('section, .hero, main, .wrap')];
    let n = 0;
    els.forEach(e => {
        const cs = getComputedStyle(e);
        const r = e.getBoundingClientRect();
        const inView = r.top < vh * 0.9 && r.bottom > 0;
        if (r.height > 40 && inView && (cs.opacity === '0' || cs.visibility === 'hidden')) n++;
    });
    return n;
}"""


def main():
    url = 'file://' + os.path.join(SHOWCASE, REL)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
        pg = br.new_page(viewport={'width': 1260, 'height': 800})
        errors = []
        pg.on('pageerror', lambda e: errors.append(str(e)[:200]))
        pg.goto(url, wait_until='load', timeout=30000)
        pg.wait_for_timeout(2200)
        vis = pg.evaluate(VIS_JS)
        hidden = pg.evaluate(HIDDEN_JS)
        title = pg.title()
        br.close()

    print('页面标题      :', title)
    print('首屏可见元素  : %d（audit_pages 阈值 4）' % vis['len'])
    print('首屏被隐藏容器: %d' % hidden)
    print('JS 运行时错误 : %d' % len(errors))
    for e in errors:
        print('   ', e)
    print('首屏文本样本  :')
    for s in vis['sample']:
        print('   -', s)
    return 0 if vis['len'] >= 4 and hidden == 0 and not errors else 1


if __name__ == '__main__':
    sys.exit(main())
