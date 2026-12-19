#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""自测：守护 cron 判定的「非应跑日误报」口径修正（2026-12-13 技枢）

跑法：
  cd /app/working/shared/showcase && python3 works/2026-12-13/notes/自测-cron应跑日判定.py

口径（改造后）：
  ① 今天不应跑            → 上次 error 不是当前异常（记一句，不报警）
  ② 今天应跑 + 过了应跑时刻 1 小时 + 最近一次是 error → 当前异常
  ③ 今天应跑 + 最近一次 success → 正常
  ④ 应跑日清单按 cron 表达式算（每周几 / 工作日），节假日不特殊处理
  ⑤ 应跑未跑（该跑没跑）→ 当前异常
"""
import datetime
import importlib.util
import json
import os
import subprocess
import sys

TOOL = '/app/working/shared/showcase/tools/auto_maintain.py'
BJ = datetime.timezone(datetime.timedelta(hours=8))

spec = importlib.util.spec_from_file_location('am', TOOL)
am = importlib.util.module_from_spec(spec)
spec.loader.exec_module(am)

PASS, FAIL = [], []


def check(label, got, want):
    ok = (got == want)
    (PASS if ok else FAIL).append(label)
    print('  [%s] %s → got=%s want=%s' % ('PASS' if ok else 'FAIL', label, got, want))


def verdict(cron, status, last_dt, now, err_note='', timeout_sec=None):
    return am.judge_cron_run(cron, status, last_dt, now, err_note=err_note,
                             timeout_sec=timeout_sec)


# ─────────────────────────────────────────────────────────────
print('=' * 78)
print('A. 表达式解析（应跑日清单算对不对）')
print('=' * 78)
for expr, want_label, want_run in [
    ('0 2 * * tue,thu,sat', '每周二四六 02:00', False),   # 12-13 周日
    ('0 2 * * sun', '每周日 02:00', True),                # 12-13 周日
    ('0 14 * * mon-fri', '每周一二三四五 14:00', False),   # 12-13 周日
    ('0 8 * * *', '每天 08:00', True),
    ('0 0 1 * *', '每月 1 日 00:00', False),
]:
    now = datetime.datetime(2026, 12, 13, 16, 0, tzinfo=BJ)   # 周日
    info = am.cron_schedule_info(expr, now)
    check('%s → 标签' % expr, info['label'], want_label)
    check('%s → 今天是否应跑' % expr, info['should_run_today'], want_run)

# 节假日不特殊处理：元旦当天（周三）按「每月 1 日」判 → 应跑
now = am.cron_schedule_info('0 0 1 * *',
                            datetime.datetime(2027, 1, 1, 9, 0, tzinfo=BJ))
check('节假日不特殊处理：2027-01-01 每月 1 日 → 应跑', now['should_run_today'], True)

# ─────────────────────────────────────────────────────────────
print()
print('=' * 78)
print('B. 回归自测（规格要求：周日跑这个判据）')
print('=' * 78)
sun_16 = datetime.datetime(2026, 12, 13, 16, 0, tzinfo=BJ)      # 12-13 周日 16:00
err_5400 = 'TimeoutError: timed out after 5400s'

print('B1. 例会「0 2 * * tue,thu,sat」：最近一次是 12-12 的 error')
v = verdict('0 2 * * tue,thu,sat', 'error',
            datetime.datetime(2026, 12, 12, 2, 43, 5, tzinfo=BJ), sun_16, err_5400)
check('B1 不报警（ok=True）', v['ok'], True)
check('B1 标记为 suppressed', v['suppressed'], True)
check('B1 note 含「非应跑日」', '非应跑日' in v['note'], True)
check('B1 note 含「不报警」', '不报警' in v['note'], True)
print('      note:', v['note'])

print('B2. 周度发布「0 2 * * sun」：今天（周日）没跑')
v = verdict('0 2 * * sun', 'success',
            datetime.datetime(2026, 12, 6, 2, 18, 46, tzinfo=BJ), sun_16)
check('B2 报警（ok=False）', v['ok'], False)
check('B2 note 含「应跑未跑」', '应跑未跑' in v['note'], True)
print('      note:', v['note'])

print('B3. 周度发布「0 2 * * sun」：今天跑了且成功')
v = verdict('0 2 * * sun', 'success',
            datetime.datetime(2026, 12, 13, 2, 21, 37, tzinfo=BJ), sun_16)
check('B3 不报警', v['ok'], True)
check('B3 无 missed', len(v['missed']), 0)

print('B4. 工作日 cron「0 14 * * mon-fri」：周末的 error 不算当前异常')
v = verdict('0 14 * * mon-fri', 'error',
            datetime.datetime(2026, 12, 11, 14, 5, 23, tzinfo=BJ), sun_16,
            'TimeoutError: timed out after 2400s')
check('B4 不报警', v['ok'], True)
check('B4 note 含「非应跑日」', '非应跑日' in v['note'], True)
print('      note:', v['note'])

print('B5. 应跑日当天跑失败 → 报警（当天 12-12 周六 16:00）')
sat_16 = datetime.datetime(2026, 12, 12, 16, 0, tzinfo=BJ)
v = verdict('0 2 * * tue,thu,sat', 'error',
            datetime.datetime(2026, 12, 12, 2, 43, 5, tzinfo=BJ), sat_16, err_5400)
check('B5 报警', v['ok'], False)
check('B5 note 含「应跑未成功」', '应跑未成功' in v['note'], True)
print('      note:', v['note'])

print('B6. 应跑日刚到点未过判定期（周二 12-15 02:30）→ 不报警')
tue_0230 = datetime.datetime(2026, 12, 15, 2, 30, tzinfo=BJ)
v = verdict('0 2 * * tue,thu,sat', 'error',
            datetime.datetime(2026, 12, 12, 2, 43, 5, tzinfo=BJ), tue_0230, err_5400)
check('B6 不报警', v['ok'], True)
check('B6 note 含「判定期」', '判定期' in v['note'], True)
print('      note:', v['note'])

print('B7. 应跑日过了判定期仍没跑（周二 12-15 04:00）→ 报警')
tue_0400 = datetime.datetime(2026, 12, 15, 4, 0, tzinfo=BJ)
v = verdict('0 2 * * tue,thu,sat', 'error',
            datetime.datetime(2026, 12, 12, 2, 43, 5, tzinfo=BJ), tue_0400, err_5400)
check('B7 报警', v['ok'], False)
print('      note:', v['note'])

print('B8. 「非应跑日」不得掩盖真漏跑：周度发布上次 11-29 失败，今天周一')
mon_16 = datetime.datetime(2026, 12, 14, 16, 0, tzinfo=BJ)
v = verdict('0 2 * * sun', 'error',
            datetime.datetime(2026, 11, 29, 3, 0, 4, tzinfo=BJ), mon_16,
            'TimeoutError: timed out after 3600s')
check('B8 报警（漏跑了 11-29 之后的应跑日）', v['ok'], False)
check('B8 note 含「应跑未跑」', '应跑未跑' in v['note'], True)
print('      note:', v['note'])

# ─────────────────────────────────────────────────────────────
print()
print('=' * 78)
print('C. 线上 7 个 cron 实数据对照（新旧口径）')
print('=' * 78)
WS = '/app/working/workspaces/default'
out = subprocess.run(['qwenpaw', 'cron', 'list', '--agent-id', 'default'],
                     capture_output=True, text=True, timeout=120)
jobs = json.loads(out.stdout)
now_bj = am.bj_now()
print('现在（北京时间）:', now_bj.strftime('%Y-%m-%d %H:%M:%S'),
      am.WEEKDAY_CN[now_bj.weekday()])
print()
print('%-26s %-22s %-10s %-10s %s' % ('cron', '表达式', '最近一次', '旧口径', '新口径'))
print('-' * 110)
for j in jobs:
    jid = j['id']
    name = j['name']
    expr = (j.get('schedule') or {}).get('cron', '')
    if not j.get('enabled', True):
        print('%-26s %-22s %-10s %-10s %s' % (name[:24], expr, '-', '已禁用', '已禁用（不判定）'))
        continue
    st = subprocess.run(['qwenpaw', 'cron', 'state', jid, '--agent-id', 'default'],
                        capture_output=True, text=True, timeout=60)
    try:
        stj = json.loads(st.stdout)
    except Exception:
        stj = {}
    hist = am.last_history_entries(jid, 2)
    h_last = hist[-1] if hist else {}
    state_status = (stj.get('last_status') or '').strip() or None
    state_run = stj.get('last_run_at')
    hist_status = (h_last.get('status') or '').strip() or None
    hist_run = h_last.get('run_at')
    status, last = am.resolve_status(state_status, state_run, hist_status, hist_run)
    if not status:
        status = '未首次运行'
    last_dt = am._parse_ts(last) if last else None
    # 旧口径
    age_min = None
    if last_dt:
        age_min = (now_bj.astimezone(datetime.timezone.utc) - last_dt).total_seconds() / 60
    interval = am.CRON_INTERVAL_HINT.get(expr, 1440)
    late = age_min is not None and age_min > interval * 2.5
    old_ok = (status in am.HEALTHY_STATUS) and not late
    # 新口径
    v = verdict(expr, status, last_dt, now_bj,
                err_note=(stj.get('last_error') or ''),
                timeout_sec=(j.get('runtime') or {}).get('timeout_seconds'))
    new_ok = v['ok'] if v['parsed'] else old_ok
    mark = '  ← 变化' if old_ok != new_ok else ''
    print('%-26s %-22s %-10s %-10s %-10s%s' % (
        name[:24], expr, status,
        'ok' if old_ok else 'ALARM',
        'ok' if new_ok else 'ALARM', mark))
    if not new_ok:
        print('        新口径 note:', v['note'])
    elif v.get('suppressed'):
        print('        新口径 note:', v['note'])

print()
print('=' * 78)
print('结果：PASS %d 项 / FAIL %d 项' % (len(PASS), len(FAIL)))
if FAIL:
    for f in FAIL:
        print('  FAIL:', f)
print('=' * 78)
sys.exit(1 if FAIL else 0)
