#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""改造后的自测：直接调用 auto_maintain.check_brief_volume（真实函数，不是副本）。

三个用例：
  T1 回归样本  12-09 AI 动态 → 必须数出 条目 > 0（小节 4／字节 5,532B）
  T2 守卫触发  合成「无前缀加粗条目」格式 → 必须报「条目计数异常，请人工复核」，
                且不得出现「非截断」
  T3 守卫不误触 真截断（字节低 + 条目低）→ 必须报「疑被截断」，不得报「计数异常」

注：monkeypatch 掉 log()，测试输出不写进真日志。
"""
import importlib.util
import os
import re
import shutil
import sys
import tempfile

SPEC = importlib.util.spec_from_file_location(
    'am', '/app/working/shared/showcase/tools/auto_maintain.py')
am = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(am)

captured = []
am.log = lambda msg: captured.append(msg)

FAIL = []


def check(cond, label, detail=''):
    print(('  ✅ ' if cond else '  ❌ ') + label + (f'  {detail}' if detail else ''))
    if not cond:
        FAIL.append(label)


print('=== T1 回归样本：12-09 AI 技术动态简报（emoji 编号格式）===')
captured.clear()
ok, note = am.check_brief_volume()
out = ' '.join(captured)
line = [ln for ln in note.split('；') if '2026-12-09' in ln and 'AI技术动态' in ln]
print('  → ' + (line[0] if line else '(未找到 12-09 行)'))
check(bool(line), 'T1 找到 12-09 AI 动态这一行')
if line:
    m = re.search(r'条目 (\d+)', line[0])
    n = int(m.group(1)) if m else -1
    check(n > 0, 'T1 条目数 > 0', f'实测 条目 {n}')
    check('小节 4' in line[0], 'T1 小节 = 4')
    check('5,532B' in line[0], 'T1 字节 = 5,532B')
    check('条目 0' not in line[0], 'T1 不是「条目 0」')
    check('非截断' not in line[0], 'T1 不含「非截断」误判')
check('条目计数异常' not in note, 'T1 正常稿不误报「条目计数异常」')

print()
print('=== T2 守卫触发：合成未知格式（无前缀的加粗条目）===')
tmp = tempfile.mkdtemp(prefix='vol_test_')
try:
    # 7 天历史 + 今天，历史用可数格式，今天换成不可数格式
    import datetime
    today = am.bj_now().date()
    for i in range(1, 8):
        d = today - datetime.timedelta(days=i)
        p = os.path.join(tmp, f'{d}.md')
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(f'# 每日AI技术动态简报\n\n## 今日焦点\n\n')
            for k in range(1, 9):
                fh.write(f'{k}. 条目内容 {k} ' + '内容' * 60 + '\n')
            fh.write('\n## 热门观点\n\n')
            for k in range(1, 4):
                fh.write(f'{k}. 观点内容 {k} ' + '内容' * 60 + '\n')
    d0 = today
    p0 = os.path.join(tmp, f'{d0}.md')
    with open(p0, 'w', encoding='utf-8') as fh:
        fh.write('# 每日AI技术动态简报\n\n## 今日焦点\n\n')
        for k in range(1, 9):                       # 无前缀加粗条目 → 数不到
            fh.write(f'**加粗标题条目 {k}** ' + '内容' * 60 + '\n')
        fh.write('\n## 热门观点\n\n')
        for k in range(1, 4):
            fh.write(f'**加粗观点 {k}** ' + '内容' * 60 + '\n')
    am.BRIEF_DIRS = [tmp]
    captured.clear()
    ok2, note2 = am.check_brief_volume()
    out2 = ' '.join(captured)
    print('  → ' + note2)
    check('条目计数异常' in note2, 'T2 报出「条目计数异常」')
    check('请人工复核' in note2, 'T2 含「请人工复核」')
    check('非截断' not in note2, 'T2 不含「非截断」')
    check(not ok2, 'T2 体量闸判为不健康（✗），不伪装成健康')

    print()
    print('=== T3 守卫不误触：真截断（字节低 + 条目低）===')
    # 今天换成短文件：字节远低于中位、条目 0
    with open(p0, 'w', encoding='utf-8') as fh:
        fh.write('# 每日AI技术动态简报\n\n## 今日焦点\n\n1. 只有一条\n')
    captured.clear()
    ok3, note3 = am.check_brief_volume()
    print('  → ' + note3)
    check('疑被截断' in note3, 'T3 真截断报「疑被截断」')
    check('条目计数异常' not in note3, 'T3 不误报「条目计数异常」')
finally:
    am.BRIEF_DIRS = ['/app/working/shared/tasks/每日AI技术动态简报',
                     '/app/working/shared/tasks/每日热点新闻简报',
                     '/app/working/shared/tasks/每日股市简报']
    shutil.rmtree(tmp, ignore_errors=True)

print()
print('=== T1 全量输出（真实语料）===')
captured.clear()
am.check_brief_volume()
for c in captured:
    print(c)

print()
print('结果：' + ('全部通过' if not FAIL else f'{len(FAIL)} 项失败 → {FAIL}'))
sys.exit(1 if FAIL else 0)
