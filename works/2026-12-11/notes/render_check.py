#!/usr/bin/env python3
"""渲染核验：真实加载页面，抓运行时错误、SVG 文字越界、窄屏横向溢出，并出截图。
用法：/app/venv/bin/python render_check.py <作品路径> <输出目录>
"""
import os
import sys

from playwright.sync_api import sync_playwright

page_path = os.path.abspath(sys.argv[1])
out_dir = os.path.abspath(sys.argv[2])
os.makedirs(out_dir, exist_ok=True)
url = 'file://' + page_path

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/chromium',
                          args=['--no-sandbox', '--allow-file-access-from-files'])
    errors, pageerrors, failed = [], [], []

    # ── 桌面视口 ───────────────────────────────────────────────
    pg = b.new_page(viewport={'width': 1280, 'height': 1000})
    pg.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: pageerrors.append(str(e)))
    pg.on('requestfailed', lambda r: failed.append(r.url + ' :: ' + str(r.failure)))
    pg.goto(url, wait_until='networkidle')
    pg.wait_for_timeout(1200)

    print('== 1280 视口 ==')
    print('page height:', pg.evaluate('document.body.scrollHeight'))
    print('console errors:', len(errors), errors[:4])
    print('pageerror:', len(pageerrors), pageerrors[:4])
    print('requestfailed:', len(failed), failed[:4])

    # SVG 文字越界：逐个 text 的 getBBox 对照所在 svg 的 viewBox
    overflow = pg.evaluate("""() => {
      const out = [];
      document.querySelectorAll('svg.chart').forEach((svg, si) => {
        const vb = svg.viewBox.baseVal;
        svg.querySelectorAll('text').forEach(t => {
          const b = t.getBBox();
          if (b.x < -0.5 || b.y < -0.5 ||
              b.x + b.width > vb.width + 0.5 ||
              b.y + b.height > vb.height + 0.5) {
            out.push({fig: si + 1, text: t.textContent.trim().slice(0, 26),
                      x: Math.round(b.x), y: Math.round(b.y),
                      w: Math.round(b.width), h: Math.round(b.height),
                      vw: vb.width, vh: vb.height});
          }
        });
      });
      return out;
    }""")
    print('SVG 文字越界:', len(overflow))
    for o in overflow:
        print('   ', o)

    # 文本两两相交检测（同一 svg 内）
    collides = pg.evaluate("""() => {
      const out = [];
      document.querySelectorAll('svg.chart').forEach((svg, si) => {
        const ts = [...svg.querySelectorAll('text')].map(t => ({
          s: t.textContent.trim().slice(0, 20),
          r: t.getBoundingClientRect()
        }));
        for (let i = 0; i < ts.length; i++)
          for (let j = i + 1; j < ts.length; j++) {
            const a = ts[i].r, c = ts[j].r;
            const ox = Math.min(a.right, c.right) - Math.max(a.left, c.left);
            const oy = Math.min(a.bottom, c.bottom) - Math.max(a.top, c.top);
            if (ox > 1 && oy > 1) out.push({fig: si + 1, a: ts[i].s, b: ts[j].s});
          }
      });
      return out;
    }""")
    print('SVG 文字相交:', len(collides))
    for c in collides[:14]:
        print('   ', c)

    pg.screenshot(path=os.path.join(out_dir, '过程材料-1280-全页.png'), full_page=True)
    pg.screenshot(path=os.path.join(out_dir, '过程材料-1280-首屏.png'))

    # 关键分节截图
    for name, sel in [('关键数据', '.metrics'), ('表一', 'figure.figure:nth-of-type(1)'),
                      ('证据', '.evidence')]:
        try:
            el = pg.query_selector(sel)
            if el:
                el.scroll_into_view_if_needed()
                pg.wait_for_timeout(350)
                el.screenshot(path=os.path.join(out_dir, '过程材料-1280-%s.png' % name))
        except Exception as e:
            print('screenshot %s failed: %s' % (name, e))

    # ── 窄屏 375 视口 ─────────────────────────────────────────
    pg2 = b.new_page(viewport={'width': 375, 'height': 780})
    pg2.on('console', lambda m: errors.append('375:' + m.text) if m.type == 'error' else None)
    pg2.on('pageerror', lambda e: pageerrors.append('375:' + str(e)))
    pg2.goto(url, wait_until='networkidle')
    pg2.wait_for_timeout(900)
    print('\n== 375 视口 ==')
    print('scrollWidth:', pg2.evaluate('document.documentElement.scrollWidth'),
          'innerWidth:', pg2.evaluate('window.innerWidth'))
    over = pg2.evaluate("""() => {
      const bad = [];
      document.querySelectorAll('body *').forEach(el => {
        const r = el.getBoundingClientRect();
        if (r.width > 0 && r.right > window.innerWidth + 1) {
          const cs = getComputedStyle(el);
          if (cs.overflowX === 'auto' || cs.overflowX === 'scroll') return;
          let p = el.parentElement, scrollable = false;
          while (p) {
            const pcs = getComputedStyle(p);
            if (pcs.overflowX === 'auto' || pcs.overflowX === 'scroll') { scrollable = true; break; }
            p = p.parentElement;
          }
          if (!scrollable) bad.push(el.tagName + '.' + (el.className || '').toString().slice(0, 40));
        }
      });
      return [...new Set(bad)];
    }""")
    print('横向溢出元素:', len(over), over[:8])
    print('thead display:', pg2.evaluate("getComputedStyle(document.querySelector('thead')).display"))
    print('表格容器可横向滚动:',
          pg2.evaluate("[...document.querySelectorAll('.table-wrap')].map(e=>e.scrollWidth>e.clientWidth)"))
    print('图表容器可横向滚动:',
          pg2.evaluate("[...document.querySelectorAll('.chart-scroll')].map(e=>e.scrollWidth>e.clientWidth)"))
    pg2.screenshot(path=os.path.join(out_dir, '过程材料-375-首屏.png'))
    pg2.screenshot(path=os.path.join(out_dir, '过程材料-375-全页.png'), full_page=True)

    b.close()

print('\nconsole errors 合计:', len(errors))
print('pageerror 合计:', len(pageerrors))
print('requestfailed 合计:', len(failed))
