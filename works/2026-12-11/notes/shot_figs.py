import os
from playwright.sync_api import sync_playwright
url = 'file://' + os.path.abspath('../research/2026-12-11-fed-decision-three-tables.html')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox','--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width':1280,'height':1000})
    pg.goto(url, wait_until='networkidle'); pg.wait_for_timeout(900)
    figs = pg.query_selector_all('figure.figure')
    print('figures:', len(figs))
    for i, f in enumerate(figs, 1):
        f.scroll_into_view_if_needed(); pg.wait_for_timeout(250)
        f.screenshot(path='过程材料-1280-图%d.png' % i)
    # 表三表格截图
    tables = pg.query_selector_all('.table-wrap')
    for i, t in enumerate(tables, 1):
        t.scroll_into_view_if_needed(); pg.wait_for_timeout(200)
        t.screenshot(path='过程材料-1280-表%d.png' % i)
    print('tables:', len(tables))
    b.close()
