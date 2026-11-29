#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fix_dashes.py - 把正文里的破折号换成冒号 / 省略号（impeccable detect: em-dash-overuse）"""
import io

P = "/app/working/shared/showcase/works/2026-11-26/creative/2026-11-26-cobalt-swift-two-pipes.html"
s = io.open(P, encoding="utf-8").read()

PAIRS = [
    ("每日热点新闻简报/2026-11-24.md:40 — ARECOMS", "每日热点新闻简报/2026-11-24.md:40：ARECOMS"),
    ("每日热点新闻简报/2026-11-24.md:34 — 拟将约 60", "每日热点新闻简报/2026-11-24.md:34：拟将约 60"),
    ("每日热点新闻简报/2026-11-25.md:27 — 发射 96", "每日热点新闻简报/2026-11-25.md:27：发射 96"),
    ("每日热点新闻简报/2026-11-25.md:29 — 攻击点", "每日热点新闻简报/2026-11-25.md:29：攻击点"),
    ("每日热点新闻简报/2026-11-26.md:60 — 美债", "每日热点新闻简报/2026-11-26.md:60：美债"),
    ("每日热点新闻简报/2026-11-26.md:70 — 乌军", "每日热点新闻简报/2026-11-26.md:70：乌军"),
    ("每日股市简报/2026-11-26.md:5 — 板块", "每日股市简报/2026-11-26.md:5：板块"),
    ('<span class="v num" id="ro-index">—</span>', '<span class="v num" id="ro-index">…</span>'),
    ('<span class="v num" id="ro-share">—</span>', '<span class="v num" id="ro-share">…</span>'),
    ('<span class="v num" id="ro-step">—</span>', '<span class="v num" id="ro-step">…</span>'),
    ('<span class="v" id="ro-band">—</span>', '<span class="v" id="ro-band">…</span>'),
    ("小金属板块涨幅居前——抢的是时间。", "小金属板块涨幅居前，抢的是时间。"),
]
for old, new in PAIRS:
    assert s.count(old) == 1, (s.count(old), old[:48])
    s = s.replace(old, new)
io.open(P, "w", encoding="utf-8").write(s)
print("dash fixes applied:", len(PAIRS))
