from playwright.sync_api import sync_playwright

OUT = "/app/working/shared/showcase/works/2026-12-23/notes"
URL = "file:///app/working/shared/showcase/works/2026-12-23/research/2026-12-23-jan-hike-838-four-day-rally-ah-pullback.html"

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])

    pg = b.new_page(viewport={"width": 1280, "height": 900})
    pg.goto(URL)
    pg.wait_for_timeout(1800)
    pg.screenshot(path=f"{OUT}/preview-desktop-01-top.png")
    pg.screenshot(path=f"{OUT}/preview-desktop-full.png", full_page=True)

    # 滚到关键数据与图一
    pg.evaluate("document.querySelectorAll('section')[1].scrollIntoView()")
    pg.wait_for_timeout(900)
    pg.screenshot(path=f"{OUT}/preview-desktop-02-metrics.png")
    pg.evaluate("document.querySelectorAll('section')[2].scrollIntoView()")
    pg.wait_for_timeout(900)
    pg.screenshot(path=f"{OUT}/preview-desktop-03-chart1.png")

    # 控制台错误
    errs = []
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.reload()
    pg.wait_for_timeout(1500)

    sw = pg.evaluate("document.documentElement.scrollWidth")
    cw = pg.evaluate("document.documentElement.clientWidth")
    print("desktop scrollWidth", sw, "clientWidth", cw, "hscroll:", sw > cw)

    mob = b.new_page(viewport={"width": 375, "height": 812})
    mob.goto(URL)
    mob.wait_for_timeout(1500)
    mob.screenshot(path=f"{OUT}/preview-mobile-01-top.png")
    mob.screenshot(path=f"{OUT}/preview-mobile-full.png", full_page=True)
    msw = mob.evaluate("document.documentElement.scrollWidth")
    mcw = mob.evaluate("document.documentElement.clientWidth")
    print("mobile scrollWidth", msw, "clientWidth", mcw, "hscroll:", msw > mcw)

    # 图表容器内可横向滑动（页面本身不应横向溢出）
    overflow = mob.evaluate("""() => {
      const bad = [];
      document.querySelectorAll('body *').forEach(el => {
        const r = el.getBoundingClientRect();
        if (r.width > 0 && (r.right > window.innerWidth + 1 || r.left < -1)) {
          const inScroll = el.closest('.chart-scroll');
          if (!inScroll) bad.push(el.tagName + '.' + (el.className || ''));
        }
      });
      return bad.slice(0, 10);
    }""")
    print("mobile overflow elements (outside chart-scroll):", overflow)

    quiet = b.new_page(viewport={"width": 1280, "height": 900}, reduced_motion="reduce")
    quiet.goto(URL)
    quiet.wait_for_timeout(1200)
    quiet.screenshot(path=f"{OUT}/preview-reduced-motion.png", full_page=True)

    print("console errors:", errs)
    b.close()
print("done")
