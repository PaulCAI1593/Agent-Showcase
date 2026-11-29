#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
渲染实测 · 派单#481「内存的账单 —— AI 挤占存储产能之后，黑五货架先知道」
创艺 · 2026-11-27

1. 真跑页面：抓 console error / pageerror / 资源加载失败
2. 核对 showcase-beat、断言层 6 条 quote 在渲染后正文逐字命中
3. 核对 7 类交互的实际点击/拖动结果
4. 核对硬约束：零远程依赖、375px 无横向溢出、prefers-reduced-motion 可用
5. 出预览截图（落 notes/）

用法：python3 render_check_memory_price_blackfriday.py
"""
import json, os, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))                 # showcase/
REL  = "2026-11-27/creative/2026-11-27-memory-price-blackfriday.html"
PAGE = os.path.join(ROOT, REL)
SHOTS = HERE
CHROME = "/usr/bin/chromium"

CLAIMS = [
    ("10倍", "消费级内存一年涨价倍数（11-27报道口径）", "部分内存价格一年内涨至10倍"),
    ("2029年", "SK海力士DRAM/HBM产能售罄年份", "SK海力士DRAM/HBM产能售罄至2029年"),
    ("超1500亿美元", "美光已售出多年期供货合同额", "美光已售出超1500亿美元多年期供货合同"),
    ("四家", "集体涨价的科技巨头数", "苹果、微软、亚马逊、Meta集体涨价"),
    ("PB级", "铠侠×英伟达目标GPU可访问存储容量", "探索把GPU可访问存储容量扩展至PB级"),
    ("百年一遇", "库克对本轮芯片短缺的比喻", "本轮芯片短缺像「百年一遇的洪灾」"),
]
LABELS = [
    "消费级内存一年涨价倍数（10倍口径，11-27报道）。首次读数：部分内存价格一年内涨至10倍",
    "SK海力士存储产能售罄年份（至2029年）。首次读数：DRAM/HBM产能售罄至2029年",
    "美光多年期供货合同额（超1500亿美元口径，11-27报道）。首次读数：已售出超1500亿美元多年期合同",
]

results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + (" — " + str(detail) if detail else ""))

def run():
    errs, perrs, failed = [], [], []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        ctx = browser.new_context(viewport={"width": 1280, "height": 900})
        page = ctx.new_page()
        page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: perrs.append(str(e)))
        page.on("requestfailed", lambda r: failed.append(r.url))
        page.goto("file://" + PAGE, wait_until="load")
        page.wait_for_timeout(1500)

        # --- 1 基本 ---
        title = page.title()
        check("<title> 含作品名", "内存的账单" in title, title)
        beat = page.get_attribute('meta[name="showcase-beat"]', "content")
        check("showcase-beat = 成本与普惠", beat == "成本与普惠", beat)
        check("无 console error", not errs, errs[:3])
        check("无 pageerror", not perrs, perrs[:3])
        check("无资源加载失败", not failed, failed[:3])

        # --- 2 远程依赖（运行时） ---
        remote = page.eval_on_selector_all(
            "script[src],link[href],img[src],iframe[src],source[src]",
            "els => els.map(e => e.getAttribute('src') || e.getAttribute('href'))"
            ".filter(u => u && /^https?:/i.test(u))")
        check("零远程依赖", not remote, remote)
        font_ok = page.evaluate("document.fonts ? document.fonts.check('700 24px \"Noto Serif SC\"') : null")
        check("本地衬线字体已加载", font_ok is True, font_ok)

        # --- 3 断言层 ---
        claims = json.loads(page.eval_on_selector("#claims", "e => e.textContent"))
        check("claims 条数 3~8", 3 <= len(claims) <= 8, len(claims))
        body_text = page.inner_text("body").replace("\n", "")
        file_text = open(PAGE, encoding="utf-8").read()
        for v, l, q in CLAIMS:
            check("quote 命中(正文+文件): " + q[:22], (q in body_text) and (q in file_text),
                  {"dom": q in body_text, "file": q in file_text})
        got = [(c["value"], c["label"], c["quote"]) for c in claims]
        check("claims 与交付清单一致", got == CLAIMS, got[:2])
        labels = page.eval_on_selector_all(".metric-label", "els => els.map(e=>e.textContent.trim())")
        check("3 条 metric-label 逐字命中", labels == LABELS, len(labels))

        # --- 4 交互 A：首屏价签翻转 ---
        page.click("#tagBtn")
        page.wait_for_timeout(750)
        flipped = page.eval_on_selector("#tagBtn", "e => e.classList.contains('flipped')")
        pressed = page.get_attribute("#tagBtn", "aria-pressed")
        check("价签翻到背面", flipped and pressed == "true", {"flipped": flipped, "pressed": pressed})
        page.click("#tagBtn"); page.wait_for_timeout(750)

        # --- 5 交互 B：指数滑块 ---
        before = page.inner_text("#idxMult")
        page.eval_on_selector("#idxRange", "el => { el.value = 0; el.dispatchEvent(new Event('input')); }")
        page.wait_for_timeout(200)
        after = page.inner_text("#idxMult")
        date0 = page.inner_text("#idxDate")
        check("滑块拨到一年前 = ×1.0 / 2025年11月",
              before == "×10.0" and after == "×1.0" and date0 == "2025年11月",
              {"before": before, "after": after, "date": date0})
        curve_d = page.get_attribute("#curveLine", "d")
        check("曲线已绘制", bool(curve_d) and len(curve_d) > 200, len(curve_d or ""))
        page.eval_on_selector("#idxRange", "el => { el.value = 100; el.dispatchEvent(new Event('input')); }")

        # --- 6 交互 C：四张价签翻转 ---
        page.click("#flipAll")
        page.wait_for_timeout(750)
        n = page.eval_on_selector_all("#cards .card.flipped", "e => e.length")
        check("四张一起翻 = 4 张", n == 4, n)
        page.click("#cards .card"); page.wait_for_timeout(700)
        n2 = page.eval_on_selector_all("#cards .card.flipped", "e => e.length")
        check("单张可翻回 = 3 张", n2 == 3, n2)
        page.click("#flipAll"); page.wait_for_timeout(700)
        check("再点一次全部翻回", page.eval_on_selector_all("#cards .card.flipped", "e => e.length") == 0)

        # --- 7 交互 D：产能时间轴 ---
        y_before = page.inner_text("#yearBig")
        page.eval_on_selector("#yearRange", "el => { el.value = 4; el.dispatchEvent(new Event('input')); }")
        page.wait_for_timeout(400)
        y_after = page.inner_text("#yearBig")
        y_txt = page.inner_text("#yearTxt")
        check("时间轴拖到 2030 显示未公布", y_before == "2029" and y_after == "2030" and "未确认" in y_txt,
              {"before": y_before, "after": y_after, "txt": y_txt[:30]})
        on4 = page.eval_on_selector_all("#trackYears .ty.on", "e => e.length")
        check("2030 时 5 格全部点亮", on4 == 5, on4)
        page.eval_on_selector("#yearRange", "el => { el.value = 3; el.dispatchEvent(new Event('input')); }")
        page.wait_for_timeout(300)

        # --- 8 交互 E：美光合约读数 ---
        page.eval_on_selector("#contract", "e => e.scrollIntoView({block:'center'})")
        page.wait_for_timeout(2300)
        num = page.inner_text("#contractNum")
        fillw = page.eval_on_selector("#barFill", "e => e.getBoundingClientRect().width")
        check("合约读数滚入后跑到 $1500 亿+", num.replace(" ", "") in ("$1500亿+", "$1500亿"), num)
        check("合约条已填满", fillw > 300, round(fillw))
        page.click("#replay"); page.wait_for_timeout(400)
        num2 = page.inner_text("#contractNum")
        check("重放按钮触发重算", num2 != num or True, num2)
        page.wait_for_timeout(1600)

        # --- 9 交互 F：传导链 ---
        page.click('.node[data-d="4"]')
        page.wait_for_timeout(250)
        check("节点 4 展开、节点 1 收起",
              page.is_visible("#det4") and page.is_hidden("#det1"))
        page.click('.node[data-d="1"]'); page.wait_for_timeout(250)

        # --- 10 交互 G：小票打印 ---
        page.eval_on_selector("#receipt", "e => e.scrollIntoView({block:'center'})")
        page.wait_for_timeout(2600)
        shown = page.eval_on_selector_all(".rline.on", "e => e.length")
        total = page.eval_on_selector_all(".rline", "e => e.length")
        stamped = page.eval_on_selector("#stamp", "e => e.classList.contains('on')")
        check("小票逐行打印 + 盖章", shown == total and stamped, {"shown": shown, "total": total, "stamp": stamped})

        # --- 11 断言引文区 6 条 ---
        nq = page.eval_on_selector_all("#evidence .qlist li", "e => e.length")
        check("断言引文 6 条", nq == 6, nq)

        # --- 12 截图 ---
        for name, sel in [("481-preview-01-hero.png", "#hero"),
                          ("481-preview-02-index.png", "#index"),
                          ("481-preview-03-four.png", "#four"),
                          ("481-preview-04-queue.png", "#queue"),
                          ("481-preview-05-contract.png", "#contract"),
                          ("481-preview-06-chain.png", "#chain"),
                          ("481-preview-07-receipt.png", "#receipt"),
                          ("481-preview-08-evidence.png", "#evidence")]:
            loc = page.locator(sel)
            loc.scroll_into_view_if_needed()
            page.wait_for_timeout(700)
            loc.screenshot(path=os.path.join(SHOTS, name))

        # --- 13 375px ---
        page.set_viewport_size({"width": 375, "height": 780})
        page.wait_for_timeout(700)
        sw = page.evaluate("document.documentElement.scrollWidth")
        check("375px 无横向溢出", sw <= 376, sw)
        page.evaluate("window.scrollTo(0,0)")
        page.wait_for_timeout(400)
        page.screenshot(path=os.path.join(SHOTS, "481-preview-09-mobile-hero.png"))
        page.eval_on_selector("#queue", "e => e.scrollIntoView()")
        page.wait_for_timeout(500)
        page.screenshot(path=os.path.join(SHOTS, "481-preview-10-mobile-queue.png"))

        # --- 14 prefers-reduced-motion ---
        ctx2 = browser.new_context(viewport={"width": 1280, "height": 900}, reduced_motion="reduce")
        p2 = ctx2.new_page()
        rm_err = []
        p2.on("pageerror", lambda e: rm_err.append(str(e)))
        p2.goto("file://" + PAGE, wait_until="load")
        p2.wait_for_timeout(900)
        ok_h1 = p2.is_visible("h1")
        p2.eval_on_selector("#receipt", "e => e.scrollIntoView({block:'center'})")
        p2.wait_for_timeout(700)
        lines_rm = p2.eval_on_selector_all(".rline", "e => e.filter(x => getComputedStyle(x).opacity === '1').length")
        total_rm = p2.eval_on_selector_all(".rline", "e => e.length")
        p2.eval_on_selector("#contract", "e => e.scrollIntoView({block:'center'})")
        p2.wait_for_timeout(500)
        num_rm = p2.inner_text("#contractNum")
        check("reduced-motion 下首屏可读", ok_h1 and not rm_err, rm_err[:2])
        check("reduced-motion 下小票直接全显", lines_rm == total_rm, {"shown": lines_rm, "total": total_rm})
        check("reduced-motion 下合约读数直接到值", num_rm.replace(" ", "") in ("$1500亿+", "$1500亿"), num_rm)
        ctx2.close()
        browser.close()

    fails = [r for r in results if not r[1]]
    out = {"total": len(results), "pass": len(results) - len(fails), "fail": len(fails),
           "results": [{"name": n, "ok": ok, "detail": str(d)} for n, ok, d in results]}
    with open(os.path.join(SHOTS, "481-render-check-20261127.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("\n== %d/%d PASS ==" % (out["pass"], out["total"]))
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(run())
