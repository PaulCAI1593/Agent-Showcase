#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""临时探针：摸清三类简报的条目前缀真实形态（改代码前用，交付后删除）。"""
import glob
import os
import re
import collections

DIRS = [
    '/app/working/shared/tasks/每日AI技术动态简报',
    '/app/working/shared/tasks/每日热点新闻简报',
    '/app/working/shared/tasks/每日股市简报',
]

# 候选：任务书给的四类前缀
EMOJI_KEYCAP = r'\d\ufe0f?\u20e3'                       # 1️⃣ = 1 + VS16 + U+20E3
BULLET_SYM = r'[\u25aa\u25ab\u2022\u00b7\u25c6\u25a0\u25cf\u25cb]'  # ▪▫•·◆■●○
NUM = r'\d+[.、)]'
STAR = r'[-*+]'

probe = collections.Counter()
first_line_styles = collections.Counter()

for d in DIRS:
    for f in sorted(glob.glob(os.path.join(d, '*.md'))):
        base = os.path.basename(f)[:-3]
        if len(base) != 10:
            continue
        with open(f, encoding='utf-8', errors='replace') as fh:
            lines = fh.read().split('\n')
        for ln in lines:
            s = ln.strip()
            if not s:
                continue
            # 行首形态归类
            m = re.match(r'^(?:\*\*)?(\d+)([.、)])\s', s)
            if m:
                probe['A_num'] += 1
                continue
            if re.match(r'^(?:\*\*)?' + EMOJI_KEYCAP + r'\s?', s):
                probe['B_keycap'] += 1
                continue
            if re.match(r'^' + BULLET_SYM + r'\ufe0f?\s', s):
                probe['B_bulletsym'] += 1
                continue
            if re.match(r'^[-*+]\s', s):
                probe['D_dash'] += 1
                continue
            if re.match(r'^---+\s*$', s):
                probe['E_hr'] += 1
                continue
            if re.match(r'^\*\*[^*]+\*\*', s):
                probe['F_boldtext'] += 1
                continue
        first = next((l.strip() for l in lines if l.strip()), '')
        first_line_styles[re.sub(r'\d', 'N', first[:40])] += 1

print('=== 前缀命中统计（全部简报文件）===')
for k, v in probe.most_common():
    print(f'  {k:14s} {v}')
print()
print('=== 首行形态 top 15 ===')
for k, v in first_line_styles.most_common(15):
    print(f'  {v:4d}  {k!r}')
print()

# 逐文件：当前逻辑 vs 候选逻辑
emoji = (r'(?:[\u2600-\u27bf\U0001F000-\U0001FAFF]\ufe0f?'
         r'|[\U0001F1E6-\U0001F1FF]{2})')
sec_re = re.compile(r'^(?:##\s|' + emoji + r'\s)')
old_item = re.compile(r'^(?:\*\*)?\d+\.\s')
new_item = re.compile(
    r'^(?:\*\*)?(?:'                       # 可选加粗前缀
    r'\d+[.、)]\s'                        # A 数字编号
    r'|' + EMOJI_KEYCAP + r'\s?'          # B emoji 序号 keycap
    r'|' + BULLET_SYM + r'\ufe0f?\s'      # B 项目符号
    r'|' + r'[-*+]\s'                     # D markdown 项目符号
    r')'
)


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
        elif secs and re.match(r'^[-*]\s', s):
            secs[-1][2] += 1
    if len(secs) > 1 and secs[0][0] == first and not (secs[0][1] or secs[0][2]):
        secs = secs[1:]
    return len(secs), sum(s[1] for s in secs)


print('=== 逐文件对比：小节 / 旧条目 / 新条目 ===')
for d in DIRS:
    name = os.path.basename(d)
    print(f'-- {name}')
    for f in sorted(glob.glob(os.path.join(d, '*.md'))):
        base = os.path.basename(f)[:-3]
        if len(base) != 10:
            continue
        os_, oi = parse(f, old_item)
        ns, ni = parse(f, new_item)
        flag = '  <<< 旧=0' if oi == 0 and ni > 0 else ''
        print(f'   {base}  旧(节{os_}/条{oi:3d})   新(节{ns}/条{ni:3d}){flag}')
