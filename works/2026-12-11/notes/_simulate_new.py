#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""临时模拟：新判据（多前缀条目 + 计数异常守卫）跑一遍三份简报最近两篇，
对照当前日志。改代码前用，交付后删除。"""
import glob
import os
import re
import statistics as st
import datetime

DIRS = [
    '/app/working/shared/tasks/每日AI技术动态简报',
    '/app/working/shared/tasks/每日热点新闻简报',
    '/app/working/shared/tasks/每日股市简报',
]
LOW = 0.6

emoji = (r'(?:[☀-➿\U0001F000-\U0001FAFF]\ufe0f?'
         r'|[\U0001F1E6-\U0001F1FF]{2})')
sec_re = re.compile(r'^(?:##\s|' + emoji + r'\s)')
bullet_re = re.compile(r'^[-*]\s')

KEYCAP = r'\d\ufe0f?\u20e3'
BSYM = r'[▪▫•·◆■●○]'
new_item_re = re.compile(
    r'^(?:\*\*)?(?:'
    r'\d+[.、)]\s'
    r'|' + KEYCAP + r'\s?'
    r'|' + BSYM + r'\ufe0f?\s'
    r'|[-*+]\s'
    r')')
old_item_re = re.compile(r'^(?:\*\*)?\d+\.\s')


def parse(path, item_re):
    with open(path, encoding='utf-8', errors='replace') as fh:
        lines = fh.read().split('\n')
    first = next((i for i, ln in enumerate(lines) if ln.strip()), None)
    secs = []
    for i, ln in enumerate(lines):
        s = ln.strip()
        if sec_re.match(s):
            secs.append([i, 0, 0])
        elif item_re.match(s):
            if not secs:
                secs.append([i, 0, 0])
            secs[-1][1] += 1
        elif secs and bullet_re.match(s):
            secs[-1][2] += 1
    if len(secs) > 1 and secs[0][0] == first and not (secs[0][1] or secs[0][2]):
        secs = secs[1:]
    return len(secs), sum(s[1] for s in secs)


def div(cur, m):
    return (cur / m) if m else None


def fmt(v):
    return f'{v:g}' if v else '—'


today = datetime.date(2026, 12, 11)
rows = []
bad = []
for d in DIRS:
    name = os.path.basename(d)
    dated = []
    for f in glob.glob(os.path.join(d, '*.md')):
        base = os.path.basename(f)[:-3]
        if len(base) != 10:
            continue
        try:
            dt = datetime.datetime.strptime(base, '%Y-%m-%d').date()
        except ValueError:
            continue
        dated.append((dt, f))
    dated.sort()
    if dated[-1][0] != today:
        rows.append(f'{name}：今日无正文（最新 {dated[-1][0]}）')
    prev_lows = None
    prev_dt = None
    for dt, path in dated[-2:]:
        size = os.path.getsize(path)
        hist = [p for hdt, p in dated if hdt < dt and (dt - hdt).days <= 7]
        if len(hist) < 3:
            rows.append(f'{name} {dt}：{size:,}B（样本 {len(hist)} 天，不足判定）')
            prev_lows, prev_dt = None, dt
            continue
        m_size = st.median([os.path.getsize(p) for p in hist])
        hc = [parse(p, new_item_re) for p in hist]
        m_sec = st.median([c[0] for c in hc])
        m_item = st.median([c[1] for c in hc])
        n_sec, n_item = parse(path, new_item_re)
        # 旧逻辑对照
        o_sec, o_item = parse(path, old_item_re)
        r_size, r_sec, r_item = div(size, m_size), div(n_sec, m_sec), div(n_item, m_item)
        lows = [k for k, r in (('字节', r_size), ('小节', r_sec), ('条目', r_item))
                if r is not None and r < LOW]
        pct = f'{r_size * 100:.0f}%' if r_size is not None else '—'
        stat = f'（小节 {n_sec}／中位 {fmt(m_sec)}，条目 {n_item}／中位 {fmt(m_item)}）'
        print(f'  [dbg] {name} {dt} 旧(节{o_sec}/条{o_item}) '
              f'新(节{n_sec}/条{n_item}) 中位(节{m_sec}/条{m_item}) '
              f'字节{size:,} 中位{m_size:,.0f} -> {pct} lows={lows}')
        # ---- 新增守卫：条目 0 而结构/体量都健康 ----
        if (n_item == 0
                and (r_sec is None or r_sec >= LOW)
                and (r_size is None or r_size >= LOW)):
            rows.append(f'{name} {dt}：条目计数异常（可能格式未识别），请人工复核'
                        f'（小节 {n_sec}／中位 {fmt(m_sec)}，字节 {size:,}B／中位 {m_size:,.0f}B，条目 0）')
            prev_lows, prev_dt = lows, dt
            continue
        if len(lows) >= 2:
            bad.append(f'{name} {dt} 正文仅 {size:,}B，较 7 日中位数 '
                       f'{m_size:,.0f}B 降到 {pct}（阈值 60%）'
                       f'疑被截断（低于阈值：{"、".join(lows)}）')
        elif lows == ['字节']:
            line = (f'{name} {dt}：条目偏少，结构完整'
                    f'（小节 {n_sec}／条目 {n_item}），非截断')
            if prev_lows == ['字节'] and prev_dt and (dt - prev_dt).days == 1:
                line += '；已复核：非截断（连续 2 天仅字节低）'
            rows.append(line)
        elif lows:
            rows.append(f'{name} {dt}：仅{"、".join(lows)}低于阈值{stat}，按两项判据非截断')
        else:
            rows.append(f'{name} {dt}：{size:,}B / 7日中位 {m_size:,.0f}B = {pct}{stat}')
        prev_lows, prev_dt = lows, dt

print()
print('=== 新逻辑输出（模拟）===')
print('素材体量: ' + ('；'.join(bad) if bad else '；'.join(rows)))
