import asyncio, os
from playwright.async_api import async_playwright

URL = "file:///app/working/shared/showcase/works/2026-12-04/research/2026-12-04-pqc-migration-eight-giants.html"
OUT = "/app/working/shared/showcase/works/2026-12-04/notes"

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox","--allow-file-access-from-files"])
        for name, w, h in [("mobile-390", 390, 844), ("tablet-768", 768, 1024)]:
            pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
            await pg.goto(URL, wait_until="load")
            await pg.wait_for_timeout(1500)
            # 横向溢出检查
            overflow = await pg.evaluate("""() => {
              const de = document.documentElement;
              const bad = [];
              document.querySelectorAll('body *').forEach(el => {
                const r = el.getBoundingClientRect();
                if (r.width > 0 && (r.right > de.clientWidth + 1 || r.left < -1)) {
                  bad.push(el.className + ' | ' + el.tagName + ' | right=' + Math.round(r.right));
                }
              });
              return {scrollW: de.scrollWidth, clientW: de.clientWidth, bad: bad.slice(0, 8)};
            }""")
            print(name, "scrollWidth=", overflow["scrollW"], "clientWidth=", overflow["clientW"])
            for x in overflow["bad"]:
                print("   溢出:", x)
            await pg.screenshot(path=os.path.join(OUT, f"preview-{name}.png"), full_page=False)
            # 表格堆叠态验证
            if name == "mobile-390":
                for tid in ["sheet-close", "sheet-policy", "sheet-gaps"]:
                    info = await pg.evaluate("""(id) => {
                        const t = document.getElementById(id);
                        const th = t.querySelector('tbody th');
                        const td = t.querySelector('tbody td');
                        const cs = getComputedStyle(td, '::before');
                        return {thead: getComputedStyle(t.querySelector('thead')).display,
                                before: cs.content, beforeVisible: cs.content !== 'none'};
                    }""", tid)
                    print("   ", tid, info)
            await pg.close()
        await b.close()

asyncio.run(main())
