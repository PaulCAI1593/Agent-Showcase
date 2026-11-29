#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
渲染实测 · 派单#490「一百万个轨道 —— FCC 放行 SpaceX「Starmind」轨道算力星座」
创艺 · 2026-11-28

1. 真跑页面：console error / pageerror / 资源失败 / 远程请求
2. showcase-beat、claims 6 条 quote 在渲染后正文逐字命中
3. 交互实测：时间轴拖动+日期按钮、密度滑块三档、反方三信号拼句
4. 硬约束：375px 无横向溢出、prefers-reduced-motion 可用
5. 预览截图落 notes/

用法：python3 render_check_2026-11-28-starmind-orbit-compute.py
"""
import json, os, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))             # works/
SHOWCASE = os.path.abspath(os.path.join(HERE, "..", "..", ".."))   # showcase/
REL = "2026-11-28/creative/2026-11-28-starmind-orbit-compute.html"
PAGE = os.path.join(ROOT, REL)
SHOTS = HERE
CHROME = "/usr/bin/chromium"
sys.path.insert(0, os.path.join(SHOWCASE, "tools"))
import claim_gate as cg

results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(("PASS  " if ok else "FAIL  ") + name + (" — " + str(detail) if detail else ""))

def norm(s):
    return cg.normalize(s)

def main():
    errs, perrs, failed, remote = [], [], [], []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        ctx = browser.new_context(viewport={"width": 1280, "height": 900})
        page = ctx.new_page()
        page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: perrs.append(str(e)))
        page.on("requestfailed", lambda r: failed.append(r.url))
        page.on("request", lambda r: remote.append(r.url) if r.url.startswith(("http://", "https://")) else None)
        page.goto("file://" + PAGE, wait_until="load")
        page.wait_for_timeout(1800)

        # 1 基本
        title = page.title()
        check("<title> 含作品名", "一百万个轨道" in title, title)
        beat = page.get_attribute('meta[name="showcase-beat"]', "content")
        check("showcase-beat = 厂商与算力权力", beat == "厂商与算力权力", beat)

        # 2 claims 渲染后命中
        claims = json.loads(page.inner_text("#claims"))
        check("claims 条数 3~8", 3 <= len(claims) <= 8, len(claims))
        body_txt = norm(page.content())   # 与 claim_gate 同口径：源文去标签比对
        for c in claims:
            check("quote 命中: " + c["label"][:24], norm(c["quote"]) in body_txt, c["value"])

        # 3 交互 · 时间轴
        page.eval_on_selector("#tlRange", "el => { el.value = 200; el.dispatchEvent(new Event('input')); }")
        page.wait_for_timeout(250)
        on_date = page.inner_text(".tl-card.on .tl-date")
        on_line = page.inner_text(".tl-card.on .tl-line")
        check("时间轴拖到 11-25 档", "11-25" in on_date, on_date + " / " + on_line)
        check("11-25 档显示 100万颗", "100万颗" in page.inner_text(".tl-card.on"), "")
        page.click('.tl-dates button[data-i="3"]')
        page.wait_for_timeout(250)
        check("日期按钮跳 2033 档", "2033" in page.inner_text(".tl-card.on .tl-date"), page.inner_text(".tl-card.on .tl-date"))
        sat_t = page.get_attribute("#tlSat", "transform")
        check("卫星手柄已移动", bool(sat_t) and sat_t != "translate(16.0,180.0)", sat_t)

        # 4 交互 · 密度滑块
        def set_d(v):
            page.eval_on_selector("#dRange", "el => { el.value = %d; el.dispatchEvent(new Event('input')); }" % v)
            page.wait_for_timeout(300)
        set_d(0)
        n0, s0 = page.inner_text("#dNum"), page.inner_text("#dState")
        px0 = page.eval_on_selector("#densCanvas", "c => c.toDataURL().length")
        set_d(667)
        n1, s1 = page.inner_text("#dNum"), page.inner_text("#dState")
        px1 = page.eval_on_selector("#densCanvas", "c => c.toDataURL().length")
        set_d(1000)
        n2, s2 = page.inner_text("#dNum"), page.inner_text("#dState")
        check("滑块 1 千档", n0 == "1,000" and s0 == "未到里程碑", n0 + "/" + s0)
        check("滑块 10 万档过里程碑", n1 == "100,000" and s1 == "过里程碑", n1 + "/" + s1)
        check("滑块 100 万档顶上限", n2 == "1,000,000" and s2 == "顶到上限", n2 + "/" + s2)
        check("画布非空且随密度变化", px0 > 5000 and px1 > 5000 and px0 != px1, "%d vs %d" % (px0, px1))

        # 5 交互 · 反方三信号
        btns = page.query_selector_all(".dis-btn")
        check("反方信号 3 个", len(btns) == 3, len(btns))
        for b in btns:
            b.click()
            page.wait_for_timeout(120)
        items_on = page.eval_on_selector_all(".dis-item", "els => els.filter(e => getComputedStyle(e).display !== 'none').length")
        sum_on = page.eval_on_selector(".dis-sum", "e => getComputedStyle(e).display !== 'none'")
        check("三信号全开", items_on == 3, items_on)
        check("拼出完整句", sum_on and "sentient sun" in page.inner_text(".dis-sentence"), page.inner_text(".dis-sentence")[:40])
        page.click('.dis-btn[aria-pressed="true"]')
        page.wait_for_timeout(150)
        check("信号可再点关", page.eval_on_selector_all(".dis-item", "els => els.filter(e => getComputedStyle(e).display !== 'none').length") == 2, "")
        page.click('.dis-btn[aria-pressed="false"]')
        page.wait_for_timeout(150)
        check("信号可再点开", page.eval_on_selector_all(".dis-item", "els => els.filter(e => getComputedStyle(e).display !== 'none').length") == 3, "")

        # 6 hero 画布非空
        hero_px = page.eval_on_selector("#heroCanvas", "c => c.toDataURL().length")
        check("hero 画布非空", hero_px > 5000, hero_px)

        # 6b 内联 WebM（sand3d 造型 + bpy 渲染）
        vid = page.eval_on_selector(".ask-media video",
            "v => ({rs:v.readyState, w:v.videoWidth, h:v.videoHeight, dur:Math.round(v.duration*10)/10, err:v.error?v.error.code:0, paused:v.paused, src:v.currentSrc.slice(0,30)})")
        check("内联 WebM 可播(768x432)", vid["rs"] >= 2 and vid["w"] == 768 and vid["h"] == 432 and vid["err"] == 0, vid)
        check("WebM 自动播放中", vid["paused"] is False, vid)
        check("video src 为 data: 内联", vid["src"].startswith("data:video/webm"), vid["src"])

        # 7 截图
        page.evaluate("window.scrollTo(0,0)")
        page.wait_for_timeout(600)
        page.screenshot(path=os.path.join(SHOTS, "490-preview-01-hero.png"))
        for sec, name in [("#money", "02-timeline"), ("#quota", "03-dashboard"),
                          ("#density", "04-density"), ("#dissent", "05-dissent"), ("#ask", "06-ask")]:
            page.locator(sec).scroll_into_view_if_needed()
            page.wait_for_timeout(500)
            page.screenshot(path=os.path.join(SHOTS, "490-preview-%s.png" % name))

        # 8 375px 无横向溢出
        ctx2 = browser.new_context(viewport={"width": 375, "height": 780})
        m = ctx2.new_page()
        m.goto("file://" + PAGE, wait_until="load")
        m.wait_for_timeout(1200)
        sw = m.evaluate("document.documentElement.scrollWidth")
        check("375px 无横向滚动", sw <= 375, "scrollWidth=%s" % sw)
        m.screenshot(path=os.path.join(SHOTS, "490-preview-07-mobile-hero.png"))
        m.locator("#density").scroll_into_view_if_needed()
        m.wait_for_timeout(500)
        m.screenshot(path=os.path.join(SHOTS, "490-preview-08-mobile-density.png"))
        # 手机端交互仍可用
        m.eval_on_selector("#dRange", "el => { el.value = 1000; el.dispatchEvent(new Event('input')); }")
        m.wait_for_timeout(300)
        check("375px 滑块可用", m.inner_text("#dState") == "顶到上限", m.inner_text("#dState"))
        ctx2.close()

        # 9 reduced-motion
        ctx3 = browser.new_context(viewport={"width": 1280, "height": 900}, reduced_motion="reduce")
        r3 = ctx3.new_page()
        r3.goto("file://" + PAGE, wait_until="load")
        r3.wait_for_timeout(1200)
        rhero = r3.eval_on_selector("#heroCanvas", "c => c.toDataURL().length")
        check("reduced-motion 下 hero 静态帧可见", rhero > 5000, rhero)
        r3.eval_on_selector("#tlRange", "el => { el.value = 100; el.dispatchEvent(new Event('input')); }")
        r3.wait_for_timeout(200)
        check("reduced-motion 下时间轴可用", "11-23" in r3.inner_text(".tl-card.on .tl-date"), "")
        rv = r3.eval_on_selector(".ask-media video", "v => getComputedStyle(v).display")
        check("reduced-motion 下视频隐藏", rv == "none", rv)
        rs = r3.eval_on_selector(".ask-still", "e => getComputedStyle(e).display")
        check("reduced-motion 下静帧显示", rs == "block", rs)
        cue_anim = r3.eval_on_selector(".scrollcue", "e => getComputedStyle(e).animationName")
        check("reduced-motion 下滚动提示不动", cue_anim == "none", cue_anim)
        r3.locator("#quota").scroll_into_view_if_needed()
        r3.wait_for_timeout(700)
        qw = r3.eval_on_selector(".q-fill", "e => e.getBoundingClientRect().width")
        check("reduced-motion 下配额条直接到位", qw > 0, qw)
        ctx3.close()

        # 10 运行时错误汇总
        check("console error = 0", len(errs) == 0, errs[:3])
        check("pageerror = 0", len(perrs) == 0, perrs[:3])
        check("资源失败 = 0", len(failed) == 0, failed[:3])
        check("零远程请求", len(remote) == 0, remote[:3])

        browser.close()

    total = len(results); bad = [n for n, ok in results if not ok]
    print("\n%d/%d PASS" % (total - len(bad), total))
    if bad:
        print("FAIL:", bad)
    out = os.path.join(HERE, "490-render-check-20261128.json")
    json.dump({"total": total, "failed": bad,
               "results": [{"name": n, "ok": ok} for n, ok in results]},
              open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("json ->", out)
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
