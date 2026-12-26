#!/usr/bin/env python3
"""
auto_maintain.py — 展厅零 token 维护守护进程

为什么需要它
------------
实测（2026-10-25 ~ 11-01）：6 个 cron 任务**全部 429 报错**
（Token Plan 额度耗尽），自动化从 10-30 起停了 3 天，没人发现。

而根因是：每次 agent 调用要先吞 **72,784 字符 ≈ 45,489 token** 的常驻
上下文，3113 次调用 × 45K = 1.4 亿 token 全是上下文开销（真正的回答
只占 287 万）。

关键洞察：**展厅的机械维护根本不需要 LLM** ——
跑 autopublish、跑巡检、查 cron 死活，全是纯脚本。
让它们依赖 agent cron，等于让"额度"决定"展厅还更不更新"。

所以把它们移出 agent 循环，走这个守护进程：
  · 额度耗尽时，展厅仍然自动收敛
  · cron 挂掉会被立刻发现（写进 HEARTBEAT_STATUS.md 的 🩺 区块）

用法
----
  python3 tools/auto_maintain.py --once      跑一轮就退出（测试/手动用）
  python3 tools/auto_maintain.py            守护循环（默认 30 分钟一轮）
  python3 tools/auto_maintain.py --interval 15

它做什么
--------
1. 展厅收敛：跑 autopublish.sh（静默门禁防抖动，幂等）
2. cron 健康：逐个查 state —— 失败或超期未跑 → 记 🔴
3. 把结果写进 HEARTBEAT_STATUS.md 的「🩺 心跳检查TODO」区块
4. 写一份机器可读的状态快照 state/auto_maintain.json（agent 读它很便宜）
5. 日志轮转
"""

import argparse
import datetime
import fcntl
import json
import os
import re
import subprocess
import sys
import time

# 本文件在 shared/showcase/tools/ 下 → ROOT 就是展厅目录
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOWCASE = ROOT

WORKSPACE = os.path.normpath(os.path.join(ROOT, '..', '..', 'workspaces', 'default'))
STATE_DIR = os.path.join(WORKSPACE, 'state')
# 解释器选择：容器里 `sys.executable` 可能为空串（11-14 实测），且系统
# python3 无 playwright —— 派生子进程一律优先 venv 解释器，避免
# PermissionError('') 与 ModuleNotFoundError 两类环境崩溃。
PY = (sys.executable
      or next((c for c in ('/app/venv/bin/python3', '/usr/bin/python3')
               if os.path.exists(c)), 'python3'))
STATE_FILE = os.path.join(STATE_DIR, 'auto_maintain.json')
HEARTBEAT_STATUS = os.path.join(WORKSPACE, 'HEARTBEAT_STATUS.md')
LOG_DIR = os.path.join(ROOT, 'logs')
LOG_FILE = os.path.join(LOG_DIR, 'auto_maintain.log')
# 单实例锁：auto_maintain 与它的看门狗（auto_maintain_watchdog.sh /
# auto_maintain_keepalive.sh）都可能拉起守护进程，两个实例同时写
# HEARTBEAT_STATUS.md 会互相覆盖行。fcntl.flock 随进程退出自动释放，
# 不会留下陈旧锁（陈旧锁会让守护再也起不来）。
LOCK_FILE = os.path.join(LOG_DIR, 'auto_maintain.lock')
# 锁的持有者 pid 另存一份给看门狗脚本判断「是不是已经有实例在跑」
PID_FILE = os.path.join(LOG_DIR, 'auto_maintain.pid')
# 视为「当前健康」的 cron 状态
HEALTHY_STATUS = ('success', 'ok', 'running', '未首次运行')
# 心跳 TODO 区块只保留最近这么多行 —— 否则守护每 30 分钟加一批，会无限膨胀
MAX_TODO_ROWS = 24
# 已处置行保留条数（未处置行不再受此上限约束，见 write_heartbeat）
MAX_SETTLED_ROWS = 12
# 「已自愈」说明行单独保留条数 —— 它是「某 cron 已恢复」的持久证据，
# 不能被上面的已处置行上限挤掉（11-16 实测：说明行 04:50 写入，
# 05:21 那一轮就被挤没了，证据等于没留）。
MAX_HEALED_ROWS = 6

# cron 间隔的粗略映射（分钟）—— 用于判断「该跑了却没跑」
CRON_INTERVAL_HINT = {
    '0 8 * * *': 1440,
    '0 21 * * *': 1440,
    '0 9 * * *': 1440,
    # 工作日排程（周一至周五 14:00）：真实最大空档是**周五 14:00 → 周一 14:00 = 72h**，
    # 不是 24h。按 1440 记时，周一凌晨到下午这段会把健康的 job 误报成「已 N 小时未跑」
    # （11-21 心跳为此连续两次误判股市/热点简报，见 HEARTBEAT_STATUS 16:55 那条更正）。
    '0 14 * * mon-fri': 4320,
    '0 2 * * tue,thu,sat': 4320,
    '0 0 1 * *': 43200,
    # 周度发布（每周日 02:00）——2026-11-10 补：缺此键时回落 1440，
    # 2.5×24h=60h 后把健康的周度 cron 误报成「已 60 小时未跑（应每 24 小时）」
    '0 2 * * sun': 10080,
}

# ── cron 表达式解析：判「今天是否应跑」（2026-12-13 技枢补）────────────
# 为什么加这一层（总指挥 12-13 16:0x 实测）：
#   守护 15:39 把「cron『智囊团例会v6.2』异常｜TimeoutError: timed out after 5400s」
#   写进状态文件，但那是 **12-12 的旧账**。例会 cron 是 `0 2 * * tue,thu,sat`，
#   12-13 是周日 → 当天不该跑。老口径只看「最近一次运行的状态 + 距上次多久」，
#   不看「今天是否应跑」→ 周日白报一次；等下周二真该跑时又被这条旧 error 淹没。
# 修法：先按 cron 表达式算出**应跑日**与**应跑时刻**，再判当前异常。
#   ① 今天不应跑      → 上次的 error 不算当前异常（最多记一句，不报警）
#   ② 今天应跑 + 过了应跑时刻 1 小时 + 最近一次是 error → 当前异常
#   ③ 今天应跑 + 最近一次 success → 正常
#   ④ 应跑日清单按表达式算（每周几 / 工作日 / 每月几号），节假日不特殊处理
CRON_DOW_NAMES = {'sun': 0, 'mon': 1, 'tue': 2, 'wed': 3,
                  'thu': 4, 'fri': 5, 'sat': 6}
CRON_MON_NAMES = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6,
                  'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
# 判定期：应跑时刻 + 1 小时（规格口径）
CRON_GRACE_MIN = 60
# 覆盖容差：运行起点早于应跑时刻 15 分钟内，仍算这次应跑已被覆盖
# （qwenpaw 起跑有排队抖动，实测例会应跑 02:00、实起 02:05~02:48）
CRON_COVER_TOL_MIN = 15
WEEKDAY_CN = ('周一', '周二', '周三', '周四', '周五', '周六', '周日')


def _cron_tok(tok, names=None):
    """cron 字段里的单个记号 → 数值；不认识返回 None。"""
    tok = (tok or '').strip().lower()
    if not tok:
        return None
    if tok.isdigit():
        return int(tok)
    if names and tok in names:
        return names[tok]
    return None


def _cron_field_values(field, lo, hi, names=None):
    """展开 cron 单字段 → 数值集合；解析不了返回 None。

    支持：'*' '*/2' '5' '1,2' '1-5' 'mon-fri' 'tue,thu,sat' '1-5/2' '3/2'。
    """
    out = set()
    for part in (field or '').split(','):
        part = part.strip().lower()
        if not part:
            return None
        step = 1
        if '/' in part:
            part, _, st = part.partition('/')
            try:
                step = int(st)
            except ValueError:
                return None
            if step <= 0:
                return None
        if part == '*':
            a, b = lo, hi
        elif '-' in part:
            a_s, _, b_s = part.partition('-')
            a = _cron_tok(a_s, names)
            b = _cron_tok(b_s, names)
            if a is None or b is None:
                return None
        else:
            a = _cron_tok(part, names)
            if a is None:
                return None
            b = a if step == 1 else hi
        if a < lo or b > hi or a > b:
            return None
        out.update(range(a, b + 1, step))
    return out


def parse_cron(expr):
    """解析 5 段 cron 表达式 → spec dict；解析不了返回 None。

    spec = {'minutes','hours','doms','months','dows','dom_restricted',
            'dow_restricted'}
    """
    fields = (expr or '').split()
    if len(fields) != 5:
        return None
    minute, hour, dom, month, dow = fields
    mins = _cron_field_values(minute, 0, 59)
    hrs = _cron_field_values(hour, 0, 23)
    doms = _cron_field_values(dom, 1, 31)
    mons = _cron_field_values(month, 1, 12, CRON_MON_NAMES)
    dows = _cron_field_values(dow, 0, 7, CRON_DOW_NAMES)
    if None in (mins, hrs, doms, mons, dows):
        return None
    dows = {0 if d == 7 else d for d in dows}
    return {
        'expr': expr,
        'minutes': mins, 'hours': hrs, 'doms': doms, 'months': mons, 'dows': dows,
        'dom_restricted': doms != set(range(1, 32)),
        'dow_restricted': dows != set(range(0, 7)),
    }


def cron_day_matches(spec, d):
    """该 cron 在这一天（datetime.date）是否触发。

    cron 标准语义：日(day-of-month)与周(day-of-week)都限定时取**并集**；
    只有一个限定时按它判；都不限定 → 每天都触发。
    """
    if d.month not in spec['months']:
        return False
    dom_hit = d.day in spec['doms']
    dow_hit = ((d.weekday() + 1) % 7) in spec['dows']   # python 周一=0 → cron 周日=0
    if spec['dom_restricted'] and spec['dow_restricted']:
        return dom_hit or dow_hit
    if spec['dom_restricted']:
        return dom_hit
    if spec['dow_restricted']:
        return dow_hit
    return True


def cron_fire_times_on(spec, d):
    """该 cron 在 date d 的全部触发时刻 → [(hour, minute), ...]（升序）。"""
    if not cron_day_matches(spec, d):
        return []
    return [(h, mi) for h in sorted(spec['hours'])
            for mi in sorted(spec['minutes'])]


def cron_fires_between(spec, start_dt, end_dt):
    """(start_dt, end_dt] 区间内的全部触发时刻 → [datetime, ...]（升序）。"""
    if start_dt is None or end_dt is None or end_dt <= start_dt:
        return []
    out = []
    d = start_dt.date() - datetime.timedelta(days=1)
    last = end_dt.date()
    while d <= last:
        for (h, mi) in cron_fire_times_on(spec, d):
            t = datetime.datetime.combine(
                d, datetime.time(h, mi), tzinfo=start_dt.tzinfo)
            if start_dt < t <= end_dt:
                out.append(t)
        d += datetime.timedelta(days=1)
    return out


def cron_schedule_label(spec):
    """应跑日清单的人话描述：'每周二四六 02:00' / '每周一二三四五 14:00'。"""
    times = ['%02d:%02d' % (h, mi) for h in sorted(spec['hours'])
             for mi in sorted(spec['minutes'])]
    hh = '/'.join(times[:3]) + ('…' if len(times) > 3 else '')
    if spec['dow_restricted'] and not spec['dom_restricted']:
        days = ''.join('日一二三四五六'[d] for d in sorted(spec['dows']))
        return '每周%s %s' % (days, hh)
    if spec['dom_restricted'] and not spec['dow_restricted']:
        return '每月 %s 日 %s' % ('、'.join(str(d) for d in sorted(spec['doms'])), hh)
    return '每天 %s' % hh


def cron_schedule_info(cron_expr, now_local):
    """该 cron 在 now_local 那天是否应跑 + 今天的触发时刻。"""
    spec = parse_cron(cron_expr)
    if spec is None:
        return {'parsed': False, 'spec': None, 'should_run_today': None,
                'today_first': None, 'today_last': None,
                'label': '表达式无法解析（沿用旧口径）'}
    today = now_local.date()
    times = cron_fire_times_on(spec, today)
    first = last = None
    if times:
        first = datetime.datetime.combine(
            today, datetime.time(times[0][0], times[0][1]), tzinfo=now_local.tzinfo)
        last = datetime.datetime.combine(
            today, datetime.time(times[-1][0], times[-1][1]), tzinfo=now_local.tzinfo)
    return {'parsed': True, 'spec': spec, 'should_run_today': bool(times),
            'today_first': first, 'today_last': last,
            'label': cron_schedule_label(spec)}


# ── 2026-12-19 技枢运维单 · 第 3 项：「应跑未跑」无当日记录信号 ──────────
# 背景：哨兵只盯「未推提交 > 0 且最老 > 24h」，而 cron 长时间挂住或整轮
# 没落记录时 cron_bad 仍是空数组 —— 11-28 / 12-10 / 12-12 三次 5400s 超时
# 都是事后才发现，纪要空窗最长 3 天。
# 判据（三条件全满足才报）：
#   ① cron 表达式在监视清单内（例会 0 2 * * tue,thu,sat / 识别轮 0 8 * * *）
#   ② 当天**应跑**（沿用 12-13 的 cron_schedule_info.should_run_today）
#   ③ 过计划时刻 90 分钟，jobs_history 里仍没有**当天**的新记录
# ⚠️ 不用 run_at 推断「正在跑」：jobs_history 的 run_at 是**上一次结束时间**
#    （qwenpaw manager.py:1309 在 finally 里写），拿它当开始时间会把
#    12-17 的 success 记录误报成「running 47.6h」。
# ⚠️ 非应跑日一律不报警（否则周日会把上周六的旧账再报一遍）。
NO_RECORD_WATCH = ('0 2 * * tue,thu,sat',   # 智囊团例会v6.2
                   '0 8 * * *')             # 每日热点选题识别v7.3
NO_RECORD_GRACE_MIN = 90                    # 过计划时刻 90 分钟仍无当日记录才报


def missing_record_today(cron_expr, jid, now_bj):
    """应跑日过点 90 分钟却没有任何当日运行记录 → 返回告警文案；否则 None。"""
    if cron_expr not in NO_RECORD_WATCH:
        return None
    info = cron_schedule_info(cron_expr, now_bj)
    if not info['parsed'] or not info['should_run_today'] \
            or info['today_first'] is None:
        return None                          # 今天不该跑 → 不报警
    due = info['today_first'] + datetime.timedelta(
        minutes=NO_RECORD_GRACE_MIN)
    if now_bj < due:
        return None                          # 还没到 90 分钟判定期
    today = now_bj.date()
    runs = last_history_entries(jid, 0)      # 全量，按 run_at 升序
    for e in runs:
        dt = _parse_ts(e.get('run_at'))
        if dt and dt.astimezone(now_bj.tzinfo).date() == today:
            return None                      # 当天已有记录（成功/失败都算跑了）
    last = runs[-1] if runs else None
    last_txt = (str(last.get('run_at')).replace('T', ' ')[:16]
                if last else '无记录')
    return ('应跑未跑：%s %s 过计划时刻 %s 已 %d 分钟，'
            'jobs_history 无当日新记录；最近一次记录 %s'
            % (now_bj.strftime('%Y-%m-%d'), info['label'],
               info['today_first'].strftime('%H:%M'),
               NO_RECORD_GRACE_MIN, last_txt))


def judge_cron_run(cron_expr, status, last_dt, now_local, err_note='',
                   timeout_sec=None):
    """按 cron 表达式的「应跑日」判 cron 当前状态。

    返回 {'parsed','ok','note','suppressed','info','missed'}。
      · parsed=False → 调用方退回旧口径（状态 + 2.5 倍间隔）
      · ok=True 且 suppressed=True → 「非应跑日/未到判定期」，不报警
    """
    info = cron_schedule_info(cron_expr, now_local)
    out = {'parsed': info['parsed'], 'ok': True, 'note': '',
           'suppressed': False, 'info': info, 'missed': []}
    if not info['parsed']:
        return out
    spec = info['spec']
    grace = datetime.timedelta(minutes=CRON_GRACE_MIN)
    status_bad = status not in HEALTHY_STATUS
    last_local = last_dt.astimezone(now_local.tzinfo) if last_dt else None
    last_txt = last_local.strftime('%Y-%m-%d %H:%M') if last_local else '无记录'
    label = info['label']
    today_first = info['today_first']

    # ① 该跑而没跑：上次运行之后、判定期之前有应跑时刻，却没有任何运行记录覆盖
    if last_local is not None and status != 'running':
        horizon = now_local - grace
        missed = cron_fires_between(
            spec, last_local + datetime.timedelta(minutes=CRON_COVER_TOL_MIN),
            horizon)
        out['missed'] = missed
        if missed:
            fire = missed[-1]
            out['ok'] = False
            out['note'] = ('应跑未跑：%s（%s）无运行记录；最近一次运行 %s %s'
                           % (fire.strftime('%Y-%m-%d %H:%M'), label,
                              last_txt, status))
            return out

    if status_bad:
        # 今天这一轮可能还在执行（例会超时长 90 分钟）→ 不判当前异常
        if (last_local is not None and timeout_sec
                and last_local.date() == now_local.date()
                and now_local < last_local
                + datetime.timedelta(seconds=int(timeout_sec) + 300)):
            out['ok'] = True
            out['suppressed'] = True
            out['note'] = ('今天 %s 应跑（%s），最近一次 %s 仍在执行窗口内，暂不判定'
                           % (today_first.strftime('%H:%M') if today_first else '?',
                              label, last_txt))
            return out
        # ② 今天应跑 + 已过应跑时刻 1 小时 + 最近一次是 error → 当前异常
        if info['should_run_today'] and today_first is not None \
                and now_local >= today_first + grace:
            out['ok'] = False
            out['note'] = ('今天 %s 应跑未成功（%s）；最近一次运行 %s 状态 %s%s'
                           % (today_first.strftime('%H:%M'), label, last_txt, status,
                              ('：' + err_note) if err_note else ''))
            return out
        # 今天应跑但没过判定期 → 不报警（任务可能正在跑）
        if info['should_run_today'] and today_first is not None:
            out['ok'] = True
            out['suppressed'] = True
            out['note'] = ('今天 %s 应跑（%s），尚未过 %d 分钟判定期；'
                           '最近一次 error 于 %s'
                           % (today_first.strftime('%H:%M'), label,
                              CRON_GRACE_MIN, last_txt))
            return out
        # ③ 今天不应跑 → 上次的 error 不是当前异常
        out['ok'] = True
        out['suppressed'] = True
        out['note'] = ('上次 error 于 %s，今天（%s %s）非应跑日（%s），不报警'
                       % (last_txt, now_local.strftime('%Y-%m-%d'),
                          WEEKDAY_CN[now_local.weekday()], label))
        return out

    # ④ 最近一次 success → 正常
    out['ok'] = True
    return out

# 老板 2026-11-22 21:1x 裁定「不用管」的 cron：仍按原排程跑（不修、不停用、
# 不手工触发），但不再计入健康判定、不再往「🩺 心跳检查TODO」写待处理行。
# 只在这一处静音；若老板之后要重新跟进，删掉本集合即可。
QUIET_CRONS = {'月度频道聊天记录备份清理'}


def bj_now():
    """北京时间（Asia/Shanghai）。容器本地时区是 UTC，直接用 now() 会让
    日志与 HEARTBEAT_STATUS.md 的时间戳比北京时间晚 8 小时，与心跳协议口径不一致。"""
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))


def log(msg):
    ts = bj_now().strftime('%Y-%m-%d %H:%M:%S')
    line = f'{ts} {msg}'
    print(line, flush=True)
    try:
        os.makedirs(LOG_DIR, exist_ok=True)
        # 日志轮转：超过 1MB 就换名
        if os.path.exists(LOG_FILE) and os.path.getsize(LOG_FILE) > 1024 * 1024:
            os.replace(LOG_FILE, LOG_FILE + '.1')
        with open(LOG_FILE, 'a', encoding='utf-8') as f:
            f.write(line + '\n')
    except OSError:
        pass


def run(cmd, cwd=None, timeout=900):
    """返回 (rc, stdout, stderr)。

    ⚠️ stdout 与 stderr 必须**分开**：qwenpaw CLI 的 INFO 日志走 stderr，
    拼在一起会让 json.loads 失败（守护进程第一次跑时 cron 状态全是 '?'）。
    """
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return r.returncode, (r.stdout or ''), (r.stderr or '')
    except subprocess.TimeoutExpired:
        return 124, '', f'超时 {timeout}s'
    except Exception as e:
        return 1, '', str(e)


def load_json(path, default=None):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return default if default is not None else {}


def parse_json(text):
    """从可能夹杂日志的输出里抠出 JSON（对象 {} 或数组 [] 都认）。

    qwenpaw CLI 会往 stderr 打 INFO 日志；cron list 返回的是**数组**，
    cron state 返回的是**对象** —— 两种都要支持。
    """
    t = (text or '').strip()
    if not t:
        return None
    try:
        return json.loads(t)          # 干净输出直接用
    except Exception:
        pass
    for op, cl in (('{', '}'), ('[', ']')):
        i, j = t.find(op), t.rfind(cl)
        if i < 0 or j <= i:
            continue
        try:
            return json.loads(t[i:j + 1])
        except Exception:
            continue
    return None


# ── ⓪ 单实例锁 ────────────────────────────────────────────
def _lock_holder():
    """读锁文件里的持有者信息 → (pid, started_at, argv)。读不到返回 (None,'','')。

    锁文件格式：第 1 行 pid，第 2 行 JSON 详情（便于 shell 脚本 head -1 读 pid）。
    """
    try:
        with open(LOCK_FILE, encoding='utf-8') as f:
            raw = f.read()
    except OSError:
        return (None, '', '')
    lines = raw.split('\n')
    pid = None
    if lines and lines[0].strip().isdigit():
        pid = int(lines[0].strip())
    info = {}
    if len(lines) > 1 and lines[1].strip():
        try:
            info = json.loads(lines[1])
        except Exception:
            info = {}
    return (pid, info.get('started_at', ''), info.get('argv', ''))


def acquire_instance_lock():
    """拿单实例排他锁。

    返回 (fd, pid)：成功时 fd 必须**一直持有**（进程退出时内核自动释放）。
    返回 (None, holder_pid, holder_info)：拿不到（已有实例在跑）。

    用 fcntl.flock(LOCK_EX|LOCK_NB) 而非 O_EXCL 锁文件：flock 由内核管理，
    进程被 kill -9 也会自动释放，不会留下「陈旧锁」把守护锁死。
    """
    os.makedirs(LOG_DIR, exist_ok=True)
    fd = os.open(LOCK_FILE, os.O_CREAT | os.O_RDWR, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        pid, started_at, argv = _lock_holder()
        os.close(fd)
        return (None, None, {'pid': pid, 'started_at': started_at, 'argv': argv})
    payload = json.dumps({
        'pid': os.getpid(),
        'started_at': bj_now().isoformat(timespec='seconds'),
        'argv': ' '.join(sys.argv),
    }, ensure_ascii=False)
    os.ftruncate(fd, 0)
    os.write(fd, f'{os.getpid()}\n{payload}\n'.encode('utf-8'))
    os.fsync(fd)
    # pidfile 给看门狗脚本用（它读它判断守护是否活着）
    try:
        with open(PID_FILE, 'w', encoding='utf-8') as f:
            f.write(f'{os.getpid()}\n')
    except OSError:
        pass
    return (fd, os.getpid(), {})


def release_instance_lock(fd):
    """释放锁并清掉 pidfile（只删自己写的那个）。"""
    try:
        if os.path.exists(PID_FILE):
            with open(PID_FILE, encoding='utf-8') as f:
                if f.read().strip() == str(os.getpid()):
                    os.remove(PID_FILE)
    except OSError:
        pass
    try:
        if fd is not None:
            os.ftruncate(fd, 0)
            fcntl.flock(fd, fcntl.LOCK_UN)
            os.close(fd)
    except OSError:
        pass


# ── ① 展厅收敛 ────────────────────────────────────────────
def converge_showcase():
    # 不再传 --quiet-seconds 0：强制绕过门禁会把**作者正在写的初稿**直接
    # 索引上架并截图（11-12 实测 #426/#431 落盘数分钟即入馆）。守护改为
    # 尊重默认 180s 静默窗——本轮有写入就跳过，下一轮再收敛；
    # 「交付即上架」与「不上半成品」不再只能二选一。
    rc, out, err = run(['bash', os.path.join(SHOWCASE, 'tools', 'autopublish.sh')],
                       cwd=SHOWCASE, timeout=1800)
    ok = (rc == 0)
    detail = ''
    if not ok:
        m = re.findall(r'✗[^\n]*', out)
        detail = '；'.join(m[:2]) if m else out.strip().splitlines()[-1][:120] if out.strip() else ''
    log(f'展厅收敛: {"✓ 通过" if ok else "✗ 退出码" + str(rc)} {detail}')
    return ok, detail


# ── ② cron 健康 ───────────────────────────────────────────
def last_history_entry(jid):
    """从 jobs_history/<id>.json 取最近一次运行记录（跨 qwenpaw 重启持久）。

    返回 {'run_at':..., 'status':..., 'error':...} 或 None。
    """
    runs = last_history_entries(jid, 1)
    return runs[-1] if runs else None


def last_history_entries(jid, n=2):
    """取最近 n 次运行记录，按 run_at 升序返回（最旧在前）。"""
    p = os.path.join(WORKSPACE, 'jobs_history', jid + '.json')
    if not os.path.exists(p):
        return []
    try:
        with open(p, encoding='utf-8') as f:
            hist = json.load(f)
    except Exception:
        return []
    runs = [e for e in hist if isinstance(e, dict) and e.get('run_at')]
    runs.sort(key=lambda e: str(e.get('run_at')))
    return runs[-n:] if n else runs


def _parse_ts(s):
    """把 ISO 时间串转成 datetime（比较新旧用）。解析不了返回 None。"""
    if not s:
        return None
    try:
        return datetime.datetime.fromisoformat(str(s).replace('Z', '+00:00'))
    except Exception:
        return None


def resolve_status(state_status, state_run, hist_status, hist_run):
    """双源判定 cron 当前状态：取「运行时间较新」的那条证据。

    为什么必须双源（只看一个都会错）：
      · `cron state` 是**运行内存**里的字段，qwenpaw 一重启就全变 null
        （11-04 实测：6 个 cron 的 last_status 同时变 null，而 jobs_history
        里明明记着当天 success）—— 只看 state 会把健康 cron 误判成失败。
      · `jobs_history/<id>.json` 是磁盘上的持久记录，但只由 cron 自己追加，
        进程刚重启还没跑到时它比内存旧 —— 只看 history 会漏掉最新一轮结果。
    所以两条都读，按 run_at 取新的那条；时间都缺时优先 state（内存更新鲜）。

    返回 (status, run_at)。
    """
    ts, th = _parse_ts(state_run), _parse_ts(hist_run)
    if ts and th:
        if th > ts:
            return hist_status, hist_run
        return state_status, state_run
    if ts:
        return state_status, state_run
    if th:
        return hist_status, hist_run
    return (state_status or hist_status), (state_run or hist_run)


def check_crons():
    """逐个查 cron 的运行状态。返回 [{name, status, age_min, ok, note}]"""
    rc, out, err = run(['qwenpaw', 'cron', 'list', '--agent-id', 'default'], timeout=120)
    if rc != 0:
        return [{'name': '(读取失败)', 'status': 'unknown', 'ok': False,
                 'note': out.strip()[:100]}]
    try:
        jobs = parse_json(out)
        if not isinstance(jobs, list) or not jobs:
            raise ValueError('空列表')
    except Exception as e:
        return [{'name': '(解析失败)', 'status': 'unknown', 'ok': False,
                 'note': f'{e}｜输出前120字: {out[:120]}'}]

    now = datetime.datetime.now(datetime.timezone.utc)
    now_bj = bj_now()      # cron 排程按北京时间算（schedule.timezone=Asia/Shanghai）
    results = []
    for j in jobs:
        jid = j.get('id')
        name = j.get('name', '?')
        cron = (j.get('schedule') or {}).get('cron', '')
        # 已禁用的 cron 不参与健康判定 —— 否则它会永远顶着一句「上次状态 error」
        # 的 🔴（例：11-12 例会禁用月度备份后，11-01 那条 429 记录会永久误报）。
        if not j.get('enabled', True):
            results.append({'name': name, 'status': '已禁用', 'age_min': None,
                            'ok': True, 'note': '已禁用（职责已移交，不再判定）'})
            continue
        rc2, out2, err2 = run(['qwenpaw', 'cron', 'state', jid, '--agent-id', 'default'], timeout=60)
        st = parse_json(out2) or {}
        # ── 双源证据：内存 state + 磁盘 jobs_history ──
        state_status = (st.get('last_status') or '').strip() or None
        if state_status in ('None', 'null', 'undefined'):
            state_status = None
        state_run = st.get('last_run_at')
        hist = last_history_entries(jid, 2)
        h_last = hist[-1] if hist else {}
        h_prev = hist[-2] if len(hist) > 1 else {}
        hist_status = (h_last.get('status') or '').strip() or None
        if hist_status in ('None', 'null', 'undefined'):
            hist_status = None
        hist_run = h_last.get('run_at')
        prev_status = (h_prev.get('status') or '').strip() or None
        # 取较新的一条证据作为「当前状态」
        status, last = resolve_status(state_status, state_run, hist_status, hist_run)
        if not status:
            # 既无内存态也无历史 → 这个 cron 从未跑过（如新建的周度发布 job）。
            # 「还没到点」不是故障，判为正常，等它第一次触发。
            status = '未首次运行'
        age_min = None
        last_dt = None
        if last:
            try:
                dt = datetime.datetime.fromisoformat(last.replace('Z', '+00:00'))
                age_min = (now - dt).total_seconds() / 60
                last_dt = dt
            except Exception:
                pass
        err = (st.get('last_error') or '')
        mm = re.search(r"'message':\s*'([^']+)'", err)
        err = mm.group(1) if mm else err[:110]
        # 旧口径（保留：表达式解析不了时兜底）：失败，或超过 2.5 倍间隔还没跑
        interval = CRON_INTERVAL_HINT.get(cron, 1440)
        late = age_min is not None and age_min > interval * 2.5
        # running = 此刻正在执行。它会被**自己**判成 🔴 —— 例会跑起来时
        # 守护同时在记「例会 cron 异常」，每 30 分钟污染一次 TODO 表。
        ok = (status in HEALTHY_STATUS) and not late
        note = ''
        if status not in HEALTHY_STATUS:
            note = err or f'上次状态 {status}'
            # 交付侧故障 ≠ 内容断供：简报正文当天已落盘时，报错只在推送环节
            # （CHANNEL_NOT_CONNECTED）。不区分就会把「文件在位、推送没送达」
            # 报成素材链故障（2026-11-22 21:14 AI 动态简报即此例）。
            if 'CHANNEL_NOT_CONNECTED' in (err or ''):
                today = bj_now().strftime('%Y-%m-%d')
                if os.path.isfile(f'/app/working/shared/tasks/{name}/{today}.md'):
                    note = (f'推送未送达（CHANNEL_NOT_CONNECTED）；'
                            f'正文已落盘 {today}.md，内容链正常，属频道侧故障')
        elif late:
            note = f'已 {age_min/60:.0f} 小时未跑（应每 {interval/60:.0f} 小时）'
        # ── 新口径（2026-12-13 技枢补）：按 cron 表达式的「应跑日」判 ──
        # 老口径只看「最近一次状态 + 距上次多久」→ 12-13 周日把 12-12 的
        # 旧 error 报成当前异常（白报），下周二真该跑时又被旧账淹没。
        # 新口径：今天应跑吗？过了应跑时刻 1 小时了吗？应跑日清单算对了吗？
        timeout_sec = (j.get('runtime') or {}).get('timeout_seconds')
        verdict = judge_cron_run(cron, status, last_dt, now_bj,
                                 err_note=note, timeout_sec=timeout_sec)
        suppressed = bool(verdict.get('suppressed'))
        if verdict['parsed']:
            ok = verdict['ok']
            note = verdict['note']
            if verdict.get('missed'):
                log(f'cron「{name}」应跑未跑：{note}')
            elif suppressed:
                log(f'cron「{name}」不报警：{note}')
        # ── 第 3 项（2026-12-19 技枢运维单）：应跑未跑 · 无当日记录 ──
        # judge_cron_run 的 missed 分支只在 status != 'running' 时判，而
        # 「挂住但状态一直 running / 整轮没落记录」正是它的盲区 —— 由这条补上。
        norec = missing_record_today(cron, jid, now_bj)
        if norec:
            ok = False
            note = norec
            log(f'cron「{name}」应跑未跑：{norec}')
        # 自愈信号：上一轮是失败、这一轮是成功 → 该 cron 已经好了，
        # 它此前留在 TODO 表里的待处理行是陈旧残留，必须清掉。
        # ⚠️ 只有**最近一次真的成功**才算自愈；「非应跑日所以不报警」
        # 不是恢复（2026-12-13 补：否则例会旧 error 会写一条假的「已自愈」）。
        self_healed = (ok and status in HEALTHY_STATUS
                       and prev_status not in (None, 'success', 'ok'))
        if name in QUIET_CRONS:
            # 静音项（老板 2026-11-22 裁定）：判为健康且不写待处理行。
            # 必须放在 note 计算之后，否则会被上面的 note='' 复位覆盖。
            ok = True
            late = False
            note = '老板 2026-11-22 裁定不跟进（原样保留排程，不修不停用）'
        results.append({'name': name, 'status': status, 'age_min': age_min,
                        'ok': ok, 'note': note,
                        'suppressed': suppressed,
                        'cron_expr': cron,
                        'schedule': verdict.get('info', {}).get('label', ''),
                        'state_status': state_status, 'state_run_at': state_run,
                        'hist_status': hist_status, 'hist_run_at': hist_run,
                        'prev_status': prev_status, 'self_healed': self_healed,
                        'run_at': last})
    return results


# ── ③ 写回 HEARTBEAT_STATUS.md ────────────────────────────
def check_claim_layer():
    """断言层巡检（从例会 Step 5 迁来 —— 例会 429 期间这段就没人跑了）。

    查三件事：
      ① 有没有断言引用失效（源文件被改 / 断言陈旧）
      ② 断言总数相对基线是否跌幅 >20%（抽取回归）
      ③ 覆盖率是否低于 60%（新作品没用模板）
    """
    rc, out, err = run([PY, os.path.join(SHOWCASE, 'tools', 'claim_gate.py'),
                        '--verify'], cwd=SHOWCASE, timeout=600)
    ok = (rc == 0)
    note = ''
    if not ok:
        bad = [l.strip() for l in out.splitlines() if '失效' in l]
        note = bad[0][:110] if bad else (out.strip().splitlines()[-1][:110] if out.strip() else '校验失败')
    # 基线对比
    try:
        mf = os.path.join(SHOWCASE, 'manifest.json')
        m = json.load(open(mf, encoding='utf-8'))
        # claim_stats 在 manifest **顶层**（不在 stats 里）—— 读错位置会得到 0
        cs = m.get('claim_stats') or (m.get('stats') or {}).get('claim_stats') or {}
        base = load_json(os.path.join(SHOWCASE, 'tools', '.claim_state.json'), {})
        total = cs.get('total', 0)
        prev = base.get('total')
        if prev and total < prev * 0.8 and ok:
            ok = False
            note = f'断言总数 {total} 较基线 {prev} 跌超 20%（抽取回归）'
        cov = cs.get('coverage', 100)
        if cov < 60:
            note = (note + '；' if note else '') + f'断言覆盖率仅 {cov}%（新作品可能没用模板）'
    except Exception as e:
        note = (note + '；' if note else '') + f'读基线失败 {e}'
    log(f'断言层: {"✓" if ok else "✗"} {note}')
    return ok, note


def check_monthly_backup():
    """月度频道聊天记录备份（纯脚本，从 agent cron 迁来）。

    为什么迁：11-01 该任务在 agent cron 里以 429 RateLimitError 失败 ——
    它的正文只是「跑一个 python 脚本」，根本不需要 LLM，却让额度决定
    备份做不做。同 auto_maintain 的设计初衷：机械维护移出 agent 循环。

    判据：看本月备份目录里有没有当月的备份文件；没有就说明本月没做，
    补跑一次。备份脚本自带幂等（同一份数据重复备份也安全）。
    """
    script = os.path.join(WORKSPACE, 'scripts', 'backup-and-clear-channels.py')
    if not os.path.exists(script):
        return True, '备份脚本不存在，跳过'
    root = os.path.normpath(os.path.join(SHOWCASE, '..', 'backups', 'channel-history'))
    ym = datetime.datetime.now().strftime('%Y-%m')
    month_dir = os.path.join(root, ym)
    try:
        existing = [f for f in os.listdir(month_dir) if f.endswith('.json')]
    except OSError:
        existing = []
    if existing:
        note = f'本月（{ym}）已备份 {len(existing)} 个频道文件'
        log(f'月度备份: ✓ {note}')
        return True, note
    rc, out, err = run(['python3', script], timeout=900)
    ok = (rc == 0)
    n = sum(1 for l in out.splitlines() if '✅' in l)
    note = (f'已补跑，{n} 个频道完成' if ok
            else (out.strip().splitlines()[-1][:110] if out.strip() else '补跑失败'))
    log(f'月度备份: {"✓" if ok else "✗"} {note}')
    return ok, note


def check_publish():
    """周度发布健康度：本地有没有积压着没推的提交 / 没提交的文件。

    为什么加（11-29 事故的直接修复）：那一轮周度任务把 59 分钟全花在审查与
    作品抽查上，一次 git 命令都没执行到就撞 `timeout 3600s`，结果 27 件作品
    积压 7 天没上线，而 cron 只留下一行 TimeoutError——**没有任何信号告诉我们
    「发布」这件事失败了**。守护每 30 分钟一轮，由它盯这件事比等下个周日可靠。

    判据只看盘上事实，不看 task / cron 状态字段：
      ① `origin/main..HEAD` 提交数 > 0 → 有内容没推出去
      ② 其中最老一枚提交年龄 > 24h     → 已超出周度节奏，判异常

    未提交文件数（工作区脏文件）**只作巡检记录项，不触发失败告警**
    （2026-12-05 技枢运维单 · 口径修正）：
      原实现把「脏文件 > 40」也当成失败条件，于是本地工作区堆着
      1263 个未提交文件时，每 30 分钟稳定写一句
      「未推提交 0 个（最老 0h）＋ 未提交文件 1263 个 ⇒ 周度发布没落地，
      立即补做 add/commit/push」—— 但 `origin/main..HEAD` 实测为 0，
      **没有任何待推提交**，这句话是假的。
      按「发布出口唯一」，本地未提交内容由 12-06 02:00 周度任务统一处理；
      守护只负责「有没有待推提交」这一个问题。
    """
    rc, out, _ = run(["git", "-c", "safe.directory=*", "rev-list", "--count",
                      "origin/main..HEAD"], cwd=SHOWCASE, timeout=120)
    ahead = int(out.strip()) if (rc == 0 and out.strip().isdigit()) else -1
    rc2, out2, _ = run(["git", "-c", "safe.directory=*", "status", "--porcelain"],
                       cwd=SHOWCASE, timeout=120)
    dirty = len([l for l in out2.splitlines() if l.strip()]) if rc2 == 0 else -1
    if ahead < 0:
        log('周度发布: ? 读不到 origin/main（未 fetch 或远端不可达）')
        return True, 'origin/main 不可达，无法判定（需人工 fetch 复核）'
    age_h = 0.0
    if ahead:
        rc3, out3, _ = run(["git", "-c", "safe.directory=*", "log", "-1",
                            "--format=%ct", "origin/main..HEAD"], cwd=SHOWCASE, timeout=120)
        try:
            age_h = (time.time() - int(out3.strip())) / 3600.0
        except (ValueError, TypeError):
            age_h = 0.0
    # ── 唯一的告警依据：有没有待推提交 ──────────────────────
    if ahead == 0:
        # 没有待推提交 → 无论工作区多脏都不报警（脏文件只记录）。
        log(f'周度发布: ✓ 无未推提交，未提交文件 {dirty} 个（巡检记录项）')
        return True, f'已同步 origin/main（无待推提交；未提交文件 {dirty} 个，仅记录）'
    bad = age_h > 24
    if bad:
        note = (f'未推提交 {ahead} 个（最老 {age_h:.0f}h）'
                ' ⇒ 周度发布没落地，立即补做 add/commit/push')
        log('周度发布: ✗ ' + note)
        return False, note
    note = (f'未推提交 {ahead} 个（最老 {age_h:.0f}h，未超 24h）'
            f'；未提交文件 {dirty} 个（巡检记录项）')
    log('周度发布: ! ' + note)
    return True, note


def check_runtime(pages=None):
    """作品页运行时巡检（从例会 Step 4.9 迁来）。

    全量 108 件约 4 分钟；守护里每 N 轮跑一次全量太重 → 默认抽样。
    """
    cmd = [PY, os.path.join(SHOWCASE, 'tools', 'audit_pages.py')]
    if pages:
        cmd += ['--sample', str(pages)]
    rc, out, err = run(cmd, cwd=SHOWCASE, timeout=1800)
    ok = (rc == 0)
    m = re.search(r'巡检完成：(\d+) 件，(\d+) 件有问题', out)
    if m:
        n, bad = m.group(1), m.group(2)
        note = f'{n} 件真实加载，{bad} 件有问题'
        ok = (bad == '0')
        log(f'运行时巡检: {"✓" if ok else "✗"} {note}')
        return ok, note
    # rc / stderr 必须带进 note：超时(124)、chromium 崩溃、异常(1) 是三种
    # 完全不同的原因，压成同一句「未产出结果」就永远查不下去。
    if out.strip():
        note = f'rc={rc} 末行={out.strip().splitlines()[-1][:110]}'
    else:
        ev = (err or '').strip().splitlines()
        note = f'rc={rc} 无stdout' + (f' stderr={ev[-1][:120]}' if ev else '')
    log(f'运行时巡检: ✗ {note}')
    return False, note


def check_design(full=False):
    """设计质量棘轮：impeccable detect 的规则分布只许降不许升。

    为什么要有：规则14 要求交付前跑 detect+polish，但没有任何机器闸门强制，
    于是全馆积压 4907 条 findings（111/116 件有）。一次性清完不现实
    （每件都是独立视觉世界，批量改色会毁掉作者的世界）——
    所以走棘轮：全量扫描后与基线比，任何规则条数**上升**即判回归。

    full=False 只扫近 30 天改动的作品（快，用于日常巡检，不比棘轮）。
    """
    scope = 'all' if full else 'recent:30'
    cmd = [PY, os.path.join(SHOWCASE, 'tools', 'design_scan.py'),
           '--scope', scope]
    rc, out, err = run(cmd, cwd=SHOWCASE, timeout=3600)
    if rc == 2:
        note = (out.strip().splitlines()[-1][:110] if out.strip() else 'detect 不可用')
        log(f'设计扫描: ✗ {note}')
        return False, note
    m = re.search(r'findings (\d+) 条 .*?涉及 (\d+) 件', out)
    if not m:
        note = (out.strip().splitlines()[-1][:110] if out.strip() else '未产出结果')
        log(f'设计扫描: ✗ {note}')
        return False, note
    total, files = m.group(1), m.group(2)
    if not full:
        note = f'近 30 天改动作品：findings {total} 条 / {files} 件'
        log(f'设计扫描: ✓ {note}')
        return True, note
    ok = (rc == 0)
    note = (f'全量 {files} 件 · findings {total} 条 · '
            + ('棘轮通过（无一规则上升）' if ok else '棘轮被打破：有规则上升'))
    log(f'设计扫描: {"✓" if ok else "✗"} {note}')
    return ok, note


BRIEF_DIRS = [
    '/app/working/shared/tasks/每日AI技术动态简报',
    '/app/working/shared/tasks/每日热点新闻简报',
    '/app/working/shared/tasks/每日股市简报',
]
BRIEF_STALE_HOURS = 36
# 每份简报单独放宽：工作日排程的股市简报周末本就不跑（周五 14:00 → 周一 14:00
# = 72h 空档），用统一 36h 会在周末误报「已停更 55 小时」（2026-11-22 21:22 实测）。
BRIEF_STALE_HOURS_OVR = {'每日股市简报': 84}


def check_briefs():
    """素材侧健康：三份每日简报有没有停更。

    实测 2026-11-01：三份简报最后一篇都是 **10-29** —— 素材链已停 3 天。
    素材一停，选题识别就没有输入，整条链（素材→选题→作品→上展）断在源头。
    守护要能看到这件事，否则它安静地停掉，没人知道。
    """
    import glob as _g
    now = time.time()
    rows = []
    stale = []
    for d in BRIEF_DIRS:
        name = os.path.basename(d)
        try:
            files = [f for f in _g.glob(os.path.join(d, '*.md'))]
            if not files:
                stale.append(f'{name}：无任何简报')
                continue
            newest = max(files, key=os.path.getmtime)
            age_h = (now - os.path.getmtime(newest)) / 3600
            day = os.path.basename(newest).replace('.md', '')
            limit = BRIEF_STALE_HOURS_OVR.get(name, BRIEF_STALE_HOURS)
            rows.append(f'{name} 最新 {day}（{age_h:.0f} 小时前，阈值 {limit}h）')
            if age_h > limit:
                stale.append(f'{name} 已停更 {age_h:.0f} 小时（最新 {day}，阈值 {limit}h）')
        except Exception as e:
            stale.append(f'{name}：读取失败 {e}')
    ok = not stale
    log(f'素材侧: {"✓" if ok else "✗"} ' + ('；'.join(stale) if stale else '；'.join(rows)))
    return ok, ('；'.join(stale) if stale else '；'.join(rows))



def check_brief_volume():
    """素材侧质量闸：简报正文较近 7 日中位数骤降即报警。

    为什么加（2026-11-27 实测）：AI 技术动态简报被 1200s 超时砍断后只落了
    4,295 B，而前三日是 10,035 / 9,685 / 12,848 B —— **体量掉到 1/3**。
    `check_briefs` 只看新鲜度（有没有当天文件），看不出「有文件但是半篇」，
    于是断料以「正常」的形态混过去，选题识别背着残缺素材继续跑。
    本闸只在守护里跑，零 token。

    ── 2026-12-08 改造：判据由「只看字节数」改为「字节数 ＋ 小节数 ＋ 每节条目数」──
    两天两例同一误报（总指挥 12-08 16:0x 实测）：
      · 12-07 股市简报 2,588 B（较 7 日中位数 5,821 B 降到 44%）被判「疑被截断」，
        人工复核 4 节齐全、末尾有完整收尾 —— 不是截断，是当日条目本身少。
      · 12-08 热点简报 8,246 B（降到 60%，恰在阈值）同样被判，复核 5 节 33 条齐全。
    根因：**「单条写得短」与「内容被截断」在字节数上分不开**，于是天天误报，
    告警久了会被当噪声忽略。
    现在三项各自与该素材近 7 日中位数比（60% 沿用原字节数阈值）：
      · 字节数 · 小节数 · 每节条目数
    **任意两项同时低于阈值**才判「疑被截断」；只有字节数低、另两项正常 →
    判「条目偏少，结构完整，非截断」。同一素材连续 2 天「仅字节低」→
    追加一句「已复核：非截断」，第二天不再当告警重复报。
    每轮判**最近两篇**（今天那篇 ＋ 前一篇）：只判今天会漏掉「昨天报过、
    今天该复核」的那一篇。

    ── 2026-12-11 改造：条目计数兼容三种简报格式 + 计数失败不许伪装成健康 ──
    12-08 改造的判据本身在工作，但**条目数这一项数不全**，是第二个盲区
    （总指挥 12-11 16:0x 实测，12-11 14:52／15:22／15:52 三轮日志同一异常判定）：
      「每日AI技术动态简报 2026-12-09：仅条目低于阈值（小节 4／中位 4，
        条目 0／中位 27），按两项判据非截断」
    **条目 0 是计数失败，不是真的 0 条**。实查 12-09 AI 动态（5,532B／78 行）：
    它用 emoji 编号前缀 `1️⃣`／`2️⃣`，正文还有 `▪️` 项目符号，
    **既不匹配 `^\d+\. ` 也不是 `## ` 小节行** → 旧正则两个都数不到 → 整篇算 0 条。
    两个改法：
      1. 条目计数改为「五类前缀任一命中即算一条」（数字编号／emoji 序号／项目符号／
         markdown 列表／带圈数字），同一行只计一次。12-09 AI 动态由此数出 23 条。
      2. **条目为 0 时不许直接判「非截断」**：若条目 0 而小节与字节都不低于中位 60%，
         说明很可能是格式没认出来 → 报「条目计数异常（可能格式未识别），请人工复核」。
         **本次改造的核心价值：别让计数失败伪装成健康。**
    """
    import glob as _g
    import statistics as _st

    LOW = 0.6                       # 三项共用阈值（沿用原字节数阈值）
    # 小节行首：`## ` 前缀，或行首单个 emoji ＋ 空格。
    # 两种简报格式都要数得出来：12-08 热点稿写 `## 🔬 科技动态`，
    # 12-07 热点稿与 12-07/12-08 股市稿写 `🔬 科技动态`（行首无 `## `）。
    # emoji 字符类：杂项符号区 ☀-➿（含 ⚔️ 的基字符 ⚔）、
    # 表情符号补充区 1F000-1FAFF、成对区域指示符国旗（🇺🇸 = 两个区域指示符）。
    # ⚔️ 之后的变体选择符 U+FE0F 要吞掉，否则 `⚔️ 军事动态` 匹配不上。
    emoji = (r'(?:[☀-➿\U0001F000-\U0001FAFF]\ufe0f?'
             r'|[\U0001F1E6-\U0001F1FF]{2})')
    sec_re = re.compile(r'^(?:##\s|' + emoji + r'\s)')
    # ── 条目前缀（2026-12-11 改造）：五类任一命中即算 1 条，同一行只计一次 ──
    #   A 数字编号   `1. ` / `1、` / `1)`，可带 `**` 加粗前缀（AI 简报旧格式 `**1. `）
    #   B emoji 序号  `1️⃣`（数字 + VS16 + U+20E3 组合键帽）—— 12-09 AI 动态就是这个格式
    #   B 项目符号    `▪️ ▫ • · ◆ ■ ● ○`（后随可选 VS16）
    #   D markdown   `- ` / `* ` / `+ `
    #   E 带圈数字    `① … ⑳` / `㉑ … ㉟`（部分 AI 简报 `**① ` 格式）
    # 写成**一条** alternation 正则：一行最多匹配一次 → 同一条不会被重复计数。
    # 旧版只有 `^(?:\*\*)?\d+\.\s`，遇到 emoji 编号 / 项目符号全数不到 → 整篇算 0 条
    # （12-11 实测：12-09 AI 动态被判「条目 0」，却仍输出「非截断」—— 计数失败伪装成健康）。
    keycap = r'\d\ufe0f?\u20e3'             # 1️⃣ = 数字 + VS16 + U+20E3 组合键帽
    bsym = r'[▪▫•·◆■●○]'             # ▪▫•·◆■●○
    circled = r'[①-⑳㉑-㉟]'          # ①-⑳ ㉑-㉟
    item_re = re.compile(
        r'^(?:\*\*)?(?:'
        r'\d+[.、)]\s'
        r'|' + keycap + r'\ufe0f?'
        r'|' + bsym + r'\ufe0f?'
        r'|' + circled + r'\ufe0f?'
        r'|[-*+]\s'
        r')')
    bullet_re = re.compile(r'^[-*]\s')   # 兜底：`- ` 已由 item_re 计入条目，此处仅判标题行

    def parse(path):
        """→ (小节数, 条目数)。条目按「行首前缀任一命中即算一条」计（2026-12-11 改造）：
        数字编号 / emoji 序号 / 项目符号 / markdown 列表 / 带圈数字都算条目，
        同一行只计一次。`来源：xxx` 这类续行不是条目，不计数。

        文件首行若是「小节样式、但其下一条条目都没有」→ 判为文档标题，不计入小节：
        否则 `📊 每日股市简报 · 2026-12-07（周一）` 会被算成第 5 节，
        与人工复核的「4 节齐全」对不上（2026-12-08 实测）。
        """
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
        """cur/m；中位数为 0 → 不可判定，返回 None（**不计入「低于阈值」**）。"""
        return (cur / m) if m else None

    def fmt(v):
        return f'{v:g}' if v else '—'

    today = bj_now().date()
    rows = []
    bad = []
    for d in BRIEF_DIRS:
        name = os.path.basename(d)
        try:
            dated = []
            for f in _g.glob(os.path.join(d, '*.md')):
                base = os.path.basename(f)[:-3]
                if len(base) != 10:
                    continue
                try:
                    dt = datetime.datetime.strptime(base, '%Y-%m-%d').date()
                except ValueError:
                    continue
                dated.append((dt, f))
            if not dated:
                bad.append(f'{name}：无任何简报')
                continue
            dated.sort()
            if dated[-1][0] != today:
                rows.append(f'{name}：今日无正文（最新 {dated[-1][0]}）')
            prev_lows = None
            prev_dt = None
            for dt, path in dated[-2:]:
                size = os.path.getsize(path)
                # 只取该篇**之前**的文件做历史：晚于它的文件当日还不存在，
                # 混进来会把中位数拉偏（12-08 实测回放时 12-08 泄入 12-07 的历史）。
                hist = [p for hdt, p in dated if hdt < dt and (dt - hdt).days <= 7]
                if len(hist) < 3:
                    rows.append(f'{name} {dt}：{size:,}B（样本 {len(hist)} 天，不足判定）')
                    prev_lows, prev_dt = None, dt
                    continue
                m_size = _st.median([os.path.getsize(p) for p in hist])
                hc = [parse(p) for p in hist]
                m_sec = _st.median([c[0] for c in hc])
                m_item = _st.median([c[1] for c in hc])
                n_sec, n_item = parse(path)
                r_size, r_sec, r_item = div(size, m_size), div(n_sec, m_sec), div(n_item, m_item)
                lows = [k for k, r in (('字节', r_size), ('小节', r_sec), ('条目', r_item))
                        if r is not None and r < LOW]
                pct = f'{r_size * 100:.0f}%' if r_size is not None else '—'
                stat = f'（小节 {n_sec}／中位 {fmt(m_sec)}，条目 {n_item}／中位 {fmt(m_item)}）'
                # ── 计数异常守卫（2026-12-11 改造核心）────────────────────────
                # 条目数 0 而小节与字节都不低 → **极可能是条目前缀格式没认出来**，
                # 不是「今天真没写条目」。旧逻辑在这里会落进下面的 `elif lows:` 分支，
                # 输出「仅条目低于阈值…按两项判据非截断」—— 把计数失败伪装成健康。
                # 现在必须报「条目计数异常，请人工复核」，不得出现「非截断」字样。
                # 中位数为 0 时比值不可判定（div 返回 None），按「未低于阈值」处理。
                if (n_item == 0
                        and (r_sec is None or r_sec >= LOW)
                        and (r_size is None or r_size >= LOW)):
                    bad.append(f'{name} {dt}：条目计数异常（可能格式未识别），请人工复核'
                               f'（小节 {n_sec}／中位 {fmt(m_sec)}，'
                               f'字节 {size:,}B／中位 {m_size:,.0f}B，条目 0）')
                    prev_lows, prev_dt = lows, dt
                    continue
                if len(lows) >= 2:
                    bad.append(f'{name} {dt} 正文仅 {size:,}B，较 7 日中位数 '
                               f'{m_size:,.0f}B 降到 {pct}（阈值 60%）'
                               f'疑被截断（低于阈值：{"、".join(lows)}）')
                elif lows == ['字节']:
                    # 只有字节低、小节与条目都正常 → 条目偏少，结构完整，非截断
                    line = (f'{name} {dt}：条目偏少，结构完整'
                            f'（小节 {n_sec}／条目 {n_item}），非截断')
                    if prev_lows == ['字节'] and prev_dt and (dt - prev_dt).days == 1:
                        line += '；已复核：非截断（连续 2 天仅字节低）'
                    rows.append(line)
                elif lows:
                    rows.append(f'{name} {dt}：仅{"、".join(lows)}低于阈值{stat}'
                                f'，按两项判据非截断')
                else:
                    rows.append(f'{name} {dt}：{size:,}B / 7日中位 {m_size:,.0f}B '
                                f'= {pct}{stat}')
                prev_lows, prev_dt = lows, dt
        except Exception as e:
            bad.append(f'{name}：体量判定失败 {e}')
    ok = not bad
    log(f'素材体量: {"✓" if ok else "✗"} ' + ('；'.join(bad) if bad else '；'.join(rows)))
    return ok, ('；'.join(bad) if bad else '；'.join(rows))


# ══════════════════════════════════════════════════════════════════
# 2026-12-24 第 23 期例会裁定 · 技枢运维单：看护层合并加固（3 项新检查）
# ══════════════════════════════════════════════════════════════════
# 背景（总指挥 12-24 02:0x 实测）：看门狗进程**自己**死了 —— ps 里既没有
#   auto_maintain.py，也没有 auto_maintain_watchdog.sh → 拉起链整条断掉 →
#   守护读数停在 2026-12-22T19:03:42（距今 31 小时，期间未写任何巡检结果）。
#   教训第 5 次：前四次都是「改了 tools/ 守护脚本后没重启」，
#   这次是**看门狗本身死亡**（保活脚本只被 cron/人工触发、没有自监控）。
# 本次加三项守护侧检查（都零 token，结论写进 state/auto_maintain.json）：
#   ① code_stale  —— 「改了 tools/ 守护脚本却没重启」一眼可见
#   ② zero_output —— 在途作品单过了 12h 初稿纪律仍零产出 → 供例会换手
#   ③ material_lag —— 每日简报素材日期滞后 ≥2 天 → 告警（滞后 1 天仅记录）
#
# 产出存在性的口径只在 tools/deliverable_check.py 一份（交付留痕判定的唯一口径），
# 这里优先 import 它，拿不到才走本地回退。
try:
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import deliverable_check as _deliverable_check
except Exception as _dc_err:      # pragma: no cover
    _deliverable_check = None

# ── ① 守护代码陈旧检测（code_stale）────────────────────────────
# 判据：tools/auto_maintain.py 与 tools/deliverable_check.py 的 mtime
#       是否晚于**运行中的守护进程**的启动时间。晚于 → 文件改过而进程没重启，
#       即「改了没重启」—— 前 4 次同型教训的机器化哨兵。
# 「运行中的守护进程」的取法：锁文件 logs/auto_maintain.lock 第 2 行 JSON
#   记着持有者 pid 与 started_at（见 acquire_instance_lock）；
#   锁文件读不到或持有者已死 → 退回「本进程启动时间」。
CODE_WATCH_FILES = (
    os.path.join(ROOT, 'tools', 'auto_maintain.py'),
    os.path.join(ROOT, 'tools', 'deliverable_check.py'),
)
BJ_TZ = datetime.timezone(datetime.timedelta(hours=8))


def _proc_start_ts(pid=None):
    """进程启动时刻（epoch 秒）：/proc/<pid>/stat 的 starttime 换算。

    为什么不用 import 时刻：import 发生在启动之后几十毫秒，
    改文件与启动同秒时会有边界误差；starttime 是内核记账，精确到时钟周期。
    """
    pid = pid or os.getpid()
    try:
        with open('/proc/%d/stat' % pid, encoding='utf-8') as f:
            data = f.read()
        rest = data[data.rindex(')') + 2:].split()
        ticks = int(rest[19])            # 字段 22 = starttime
        btime = 0
        with open('/proc/stat', encoding='utf-8') as f:
            for line in f:
                if line.startswith('btime '):
                    btime = int(line.split()[1])
                    break
        if not btime:
            return None
        return btime + ticks / os.sysconf('SC_CLK_TCK')
    except Exception:
        return None


def _daemon_proc_start():
    """运行中守护进程的 (pid, 启动 epoch 秒)。锁文件持有者优先。"""
    pid = None
    try:
        hp, _started_at, _argv = _lock_holder()
        if hp:
            try:
                os.kill(hp, 0)          # 活着？只探存在性
                pid = hp
            except ProcessLookupError:
                pid = None
            except OSError:
                pid = hp               # 权限不足也算活着
    except Exception:
        pid = None
    if pid:
        ts = _proc_start_ts(pid)
        if ts:
            return pid, ts
    return os.getpid(), _proc_start_ts()


def check_code_stale():
    """守护脚本改了但没重启 → code_stale 清单（空清单＝一致）。"""
    pid, proc_start = _daemon_proc_start()
    stale = []
    if not proc_start:
        return stale
    for path in CODE_WATCH_FILES:
        try:
            mt = os.path.getmtime(path)
        except OSError:
            continue
        if mt > proc_start + 1:
            stale.append({
                'file': os.path.relpath(path, ROOT),
                'mtime': datetime.datetime.fromtimestamp(mt, BJ_TZ)
                         .isoformat(timespec='seconds'),
                'daemon_pid': pid,
                'daemon_started': datetime.datetime.fromtimestamp(proc_start, BJ_TZ)
                                  .isoformat(timespec='seconds'),
                'daemon_up_minutes': round((time.time() - proc_start) / 60, 1),
            })
    return stale


# ── ② 零产出检测（zero_output）────────────────────────────────────
# 口径（第 22 期例会「验收只看盘上产物」＋ 12h 初稿纪律）：
#   执行中表里每个**带 Task ID 的在途作品单**，若派单已过 12 小时，
#   且 ①交付路径所在目录无 >10KB 作品文件、②同日 notes/ 下无交付报告
#   → 列入 zero_output 清单（编号／Agent／Task ID／已过时长），
#   供例会与心跳决定换手。>10KB 门槛与 deliverable_check 同源。
ZERO_OUTPUT_HOURS = 12
ZERO_OUTPUT_MIN_BYTES = 10240       # 10KB（与派单「初稿须 >10KB」同口径）
_TASK_ID_RE = re.compile(r'task-[0-9a-fA-F]{8,}')
# 派单时刻：MM-DD HH:MM（分钟位可能写成 2x 这种十位未知的形式）
_DISPATCH_TS_RE = re.compile(r'(\d{2})-(\d{2})\s+(\d{1,2}):(\d{1,2})(x?)')
_WORK_PATH_RE = re.compile(
    r'(works/\d{4}-\d{2}-\d{2}/(?:research|creative)/[^\s`｜|）)]+)')


def _p0_inflight_rows(text):
    """取「🎯 当前例会P0任务追踪」区块里 P0 表的数据行 → list of dict。"""
    m = re.search(r'##\s*🎯\s*当前例会P0任务追踪(.*?)(?=\n##\s|\Z)', text, re.S)
    if not m:
        return []
    block = m.group(1)
    header = None
    idx = {}
    rows = []
    for line in block.split('\n'):
        s = line.strip()
        if not s.startswith('|'):
            continue
        cells = [c.strip() for c in s.strip('|').split('|')]
        if header is None:
            if any('Task ID' in c for c in cells):
                header = cells
                for i, h in enumerate(cells):
                    if '编号' in h:
                        idx['code'] = i
                    elif 'Task ID' in h:
                        idx['task_id'] = i
                    elif h == 'Agent':
                        idx['agent'] = i
                    elif '状态' in h:
                        idx['status'] = i
                    elif '任务' in h:
                        idx['task'] = i
            continue
        if cells and set(''.join(cells)) <= set('-: '):
            continue
        rows.append({
            'code': cells[idx['code']] if 'code' in idx and idx['code'] < len(cells) else '',
            'task': cells[idx['task']] if 'task' in idx and idx['task'] < len(cells) else '',
            'agent': cells[idx['agent']] if 'agent' in idx and idx['agent'] < len(cells) else '',
            'task_id': cells[idx['task_id']] if 'task_id' in idx and idx['task_id'] < len(cells) else '',
            'status': cells[idx['status']] if 'status' in idx and idx['status'] < len(cells) else '',
        })
    return rows


def _dispatch_dt(text, now_dt):
    """从文本里取派单时刻（第一个 MM-DD HH:MM）。取不到返回 None。"""
    if not text:
        return None
    m = _DISPATCH_TS_RE.search(text)
    if not m:
        return None
    mo, d = int(m.group(1)), int(m.group(2))
    hh, mm = int(m.group(3)), int(m.group(4))
    if m.group(5) == 'x':
        mm = mm * 10              # 「02:2x」→ 十位未知，按 20 分估
    try:
        dt = datetime.datetime(now_dt.year, mo, d, hh, mm, tzinfo=now_dt.tzinfo)
    except ValueError:
        return None
    if dt > now_dt + datetime.timedelta(days=1):
        try:
            dt = dt.replace(year=now_dt.year - 1)
        except ValueError:
            return None
    return dt


def _has_output(day, work_rel, code=None):
    """交付路径下有没有 >10KB 作品文件、同日 notes/ 下有没有交付报告。

    口径与 tools/deliverable_check.py 同源（>10KB 门槛、报告文件名含「交付报告」）。
    优先用 deliverable_check 的唯一口径，拿不到才本地回退。
    """
    if _deliverable_check is not None:
        try:
            return _deliverable_check.has_deliverable_output(ROOT, day, work_rel, code)
        except Exception as e:
            log(f'产出判定走 deliverable_check 失败（{e}）→ 本地回退口径')
    work_dir = os.path.join(ROOT, os.path.dirname(work_rel))
    has_work = False
    if os.path.isdir(work_dir):
        for f in os.listdir(work_dir):
            if not f.endswith('.html'):
                continue
            try:
                if os.path.getsize(os.path.join(work_dir, f)) > ZERO_OUTPUT_MIN_BYTES:
                    has_work = True
                    break
            except OSError:
                pass
    has_report = False
    notes = os.path.join(ROOT, 'works', day, 'notes')
    if os.path.isdir(notes):
        for f in os.listdir(notes):
            if f.endswith('.md') and '交付报告' in f:
                has_report = True
                break
    return has_work, has_report


def check_zero_output(heartbeat_path=None):
    """在途作品单 12 小时零产出清单。返回 (清单, 说明)。"""
    path = heartbeat_path or HEARTBEAT_STATUS
    try:
        with open(path, encoding='utf-8') as f:
            text = f.read()
    except OSError as e:
        return [], f'读取 {path} 失败：{e}'
    now_dt = bj_now()
    out = []
    for row in _p0_inflight_rows(text):
        tid = row.get('task_id', '')
        status = row.get('status', '')
        if not _TASK_ID_RE.search(tid):
            continue                      # 没有 Task ID 的行不算在途作品单
        if '在途' not in status:
            continue
        disp = (_dispatch_dt(status, now_dt)
                or _dispatch_dt(row.get('task', ''), now_dt))
        if disp is None:
            continue
        age_h = (now_dt - disp).total_seconds() / 3600.0
        if age_h < ZERO_OUTPUT_HOURS:
            continue
        m = _WORK_PATH_RE.search(row.get('task', ''))
        work_rel = m.group(1) if m else ''
        day = work_rel.split('/')[1] if work_rel.count('/') >= 2 else ''
        has_work = has_report = False
        if work_rel:
            has_work, has_report = _has_output(day, work_rel, row.get('code', ''))
        if has_work or has_report:
            continue                      # 有产出 → 不算零产出
        out.append({
            '编号': row.get('code', '').replace('**', ''),
            'Agent': row.get('agent', ''),
            'Task ID': tid.strip('` '),
            '已过时长': '%.1f 小时' % age_h,
            '派单时间': disp.strftime('%Y-%m-%d %H:%M'),
            '交付路径': work_rel or '(行内未标注交付路径)',
        })
    note = ('；'.join('%s %s %s 已过 %s' % (o['编号'], o['Agent'], o['Task ID'],
                                          o['已过时长']) for o in out)
            or '无在途单过 12h 仍零产出')
    return out, note


# ── ③ 素材日期滞后判据（material_lag）──────────────────────────────
# 规则（12-24 第 23 期例会裁定）：三份每日简报目录取最新文件日期，
#   比今天滞后 **≥2 天** → 记 material_lag 告警；滞后 1 天 → 仅记录不告警
#   （素材照常在跑，只是还没到点）。与现有「体量退化」检查并列。
def check_material_lag(dirs=None):
    """素材日期滞后检查。返回 (告警清单, 记录行)。"""
    dirs = dirs or BRIEF_DIRS
    today = bj_now().date()
    alerts = []
    rows = []
    for d in dirs:
        name = os.path.basename(d.rstrip('/'))
        try:
            files = [f for f in os.listdir(d) if f.endswith('.md')]
        except OSError as e:
            alerts.append({'素材': name, '状态': '读取失败', '详情': str(e)})
            continue
        dates = []
        for f in files:
            m = re.match(r'(\d{4})-(\d{2})-(\d{2})', f)
            if m:
                try:
                    dates.append(datetime.date(int(m.group(1)),
                                               int(m.group(2)), int(m.group(3))))
                except ValueError:
                    pass
        if not dates:
            if not files:
                alerts.append({'素材': name, '状态': '无任何简报',
                               '最新日期': None, '滞后天数': None})
            else:
                rows.append('%s %d 个文件均无日期前缀，无法判滞后' % (name, len(files)))
            continue
        nd = max(dates)
        lag = (today - nd).days
        if lag >= 2:
            alerts.append({'素材': name, '状态': '滞后告警',
                           '最新日期': str(nd), '滞后天数': lag})
        else:
            rows.append('%s 最新 %s（滞后 %d 天%s）'
                        % (name, nd, lag, '，仅记录' if lag == 1 else ''))
    return alerts, rows


def run_guard_checks(heartbeat_path=None, material_dirs=None):
    """跑三项新检查 → (心跳行列表, 状态字段字典)。

    heartbeat_path / material_dirs 只给回归测试用（指向样本文件，不动真文件）。
    """
    # ① code_stale
    stale = check_code_stale()
    if stale:
        for s in stale:
            log('code_stale：%s mtime %s 晚于守护进程启动 %s（pid %s）→ 守护跑的是旧代码，需重启'
                % (s['file'], s['mtime'], s['daemon_started'], s['daemon_pid']))
        rows = [('守护代码陈旧（改了没重启）', False,
                 '；'.join('%s mtime %s > 守护启动 %s'
                           % (s['file'], s['mtime'], s['daemon_started'])
                           for s in stale))]
    else:
        rows = [('守护代码陈旧（改了没重启）', True,
                 '守护脚本与守护进程启动时间一致')]
    # ② zero_output
    zout, znote = check_zero_output(heartbeat_path)
    rows.append(('在途作品单 12h 零产出', not zout, znote))
    # ③ material_lag
    alerts, mrows = check_material_lag(material_dirs)
    for a in alerts:
        log('material_lag：%s' % json.dumps(a, ensure_ascii=False))
    if alerts:
        rows.append(('素材日期滞后（≥2 天告警）', False,
                     '；'.join('%s 最新 %s（滞后 %s 天）'
                               % (a.get('素材'), a.get('最新日期'), a.get('滞后天数'))
                               for a in alerts)))
    else:
        rows.append(('素材日期滞后（≥2 天告警）', True,
                     '；'.join(mrows) or '三份简报日期正常'))
    return rows, {'code_stale': stale, 'zero_output': zout, 'material_lag': alerts}


def write_heartbeat(crons, showcase_ok, showcase_detail, extra=None):
    if not os.path.exists(HEARTBEAT_STATUS):
        return
    try:
        s = open(HEARTBEAT_STATUS, encoding='utf-8').read()
    except OSError:
        return
    ts = bj_now().strftime('%Y-%m-%d %H:%M')
    bad = [c for c in crons if not c['ok']]
    lines = []
    if not showcase_ok:
        lines.append(f'| {ts} | 🔴 | 展厅收敛失败 | {showcase_detail or "见 autopublish 日志"} | ✅已处置 |')
    for label, ok_, detail in (extra or []):
        lines.append(f'| {ts} | {"🟢" if ok_ else "🔴"} | {label} | {detail} | '
                     f'{"✅已处置" if ok_ else "待处理"} |')
    for c in bad:
        lines.append(f'| {ts} | 🔴 | cron「{c["name"]}」异常 | '
                     f'{c["note"] or ("状态 " + c["status"])} | 待处理 |')
    if not lines:
        lines.append(f'| {ts} | 🟢 | 自动维护守护正常 | 展厅收敛✓ · '
                     f'{len(crons)} 个 cron 全部成功 | ✅已处置 |')
    row = '\n'.join(lines)
    m = re.search(r'(## 🩺 心跳检查TODO\s*\n)(\|.*\n)(\|.*\n)(\|[^\n]*\n)*', s)
    if not m:
        return
    block = m.group(0)
    blines = [l for l in block.rstrip('\n').split('\n')]
    # 前两行是表头与分隔行（分隔行格式未必是 |---|...|，别写死）
    head = blines[:2] if len(blines) >= 2 else blines
    rows_txt = [l for l in blines[len(head):] if l.strip()]
    # 截尾按「状态」而非行数：未处置项（待处理 / 🚄处理中）必须全部保留，
    # 否则写在中段的持久条目会被后续巡检轮次挤掉（2026-11-12 实测 31 行→末 24 行）。
    pending = [l for l in rows_txt if not l.rstrip().endswith('✅已处置 |')]
    settled = [l for l in rows_txt if l.rstrip().endswith('✅已处置 |')]

    # ── 陈旧失败不重登 ──────────────────────────────────────
    # 某 cron 当前 status=success（依据 = cron state + jobs_history 双源）时，
    # 它此前留在 TODO 表里的「cron「X」异常」待处理行就是**陈旧残留**：
    # 故障已自愈，行还挂着 → 已自愈的 cron 长期占着待处理区，真故障被淹没。
    # 实证（11-16）：cron「每日AI技术动态简报」11-15 21:09 已 success，
    #   11-15 20:40 那行 feishu 报错仍标待处理；cron「展厅守护保活」当前 success，
    #   11-14 22:21 那行报错仍标待处理。
    # 处置：删掉陈旧行 + 留一条标注「已自愈」的说明（状态 ✅已处置）。
    healthy = {c['name']: c for c in crons if c['ok']}
    cron_row_re = re.compile(r'^cron「(.+?)」(异常|已自愈)$')

    def _prob_cell(l):
        parts = [x.strip() for x in l.split('|')]
        return parts[3] if len(parts) > 3 else l.strip()

    def _cron_of(l):
        m = cron_row_re.match(_prob_cell(l))
        return m.group(1) if m else None

    def _cron_state(l):
        m = cron_row_re.match(_prob_cell(l))
        return m.group(2) if m else None

    # 已有「已自愈」说明行的 cron —— 已有就不再重复写
    noted = set()
    for l in rows_txt:
        if _cron_state(l) == '已自愈':
            nm = _cron_of(l)
            if nm:
                noted.add(nm)

    kept_pending = []
    healed_rows = []
    healed_seen = set()
    for l in pending:
        nm = _cron_of(l)
        if nm and nm in healthy and _cron_state(l) == '异常':
            # 陈旧行 → 本轮要删（下面统一处理）
            healed_seen.add(nm)
            continue
        kept_pending.append(l)
    # 对每个「本轮已健康、且有待处理残留或历史上刚自愈」的 cron：
    #   ① 删掉它的待处理行；② 补一条「已自愈」说明行（已有则不重复写）
    for nm in list(healed_seen) + [c['name'] for c in crons
                                  if c.get('self_healed') and c['ok'] and c['name'] not in healed_seen]:
        if nm not in healthy or nm in noted:
            continue
        c = healthy[nm]
        when = str(c.get('run_at') or c.get('hist_run_at') or '')
        when = when.replace('T', ' ')[:16]
        why = '陈旧待处理行已清除' if nm in healed_seen else '上一轮失败已恢复'
        # 「非应跑日所以不报警」不是恢复 —— 说明行要写清真实原因，
        # 否则表里会出现「最近一次运行 error + 已自愈」的自相矛盾行（12-13 补）
        if c.get('suppressed') and c.get('note'):
            why = f'{c["note"]}；{why}'
        healed_rows.append(
            f'| {ts} | 🟢 | cron「{nm}」已自愈 | '
            f'最近一次运行 {c.get("status")}'
            + (f'（{when}）' if when else '')
            + f' —— {why} | ✅已处置 |')
        noted.add(nm)
    # 陈旧待处理行真正删除：凡属已健康 cron 的「cron「X」异常」行一律剔除
    kept_pending = [l for l in kept_pending
                    if not (_cron_of(l) in healthy and _cron_state(l) == '异常')]
    pending = kept_pending
    if healed_rows:
        log(f'清理陈旧失败行 {len(healed_rows)} 条：' +
            '、'.join(_cron_of(l) or '?' for l in healed_rows))

    # 去重：同一「问题」的重复登记只留最后一条 —— 守护每 30min 会把同一个
    # cron 失败按**当前时间**重写成新行（2026-11-13 22:20→23:28 刷了 15 行，
    # 撑破 100 行上限且淹没真异常）。按「问题列」归并即可。
    # 把本轮新行与旧行放在一起按「问题列」归并，**只留最新一条**：
    # 这样同一 cron 失败不会每 30min 刷一行，把真异常淹没、撑破 100 行上限。
    new_rows = [l for l in lines if l.strip()] + healed_rows
    order, latest = [], {}
    for l in pending + new_rows:
        k = _prob_cell(l)
        if k not in latest:
            order.append(k)
        latest[k] = l
    merged = [latest[k] for k in order]
    # 「已自愈」说明行单独留一份（不被已处置行上限挤掉）——
    # 它是「某个 cron 已恢复」的持久证据，被挤掉就等于没留痕。
    healed_notes = [l for l in settled if _cron_state(l) == '已自愈']
    settled_other = [l for l in settled if _cron_state(l) != '已自愈']
    keep = (merged
            + healed_notes[-MAX_HEALED_ROWS:]
            + settled_other[-MAX_SETTLED_ROWS:])
    new = '\n'.join(head + keep) + '\n'   # 本轮新行已并入 merged，不重复追加
    s = s.replace(block, new, 1)
    try:
        with open(HEARTBEAT_STATUS, 'w', encoding='utf-8') as f:
            f.write(s)
    except OSError:
        return
    log(f'已写入 HEARTBEAT_STATUS.md：{len(lines)} 条')


# ── ④ 状态快照（给 agent 便宜地读）─────────────────────────
def write_state(crons, showcase_ok, showcase_detail, extra_state=None):
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        data = {
            'updated_at': bj_now().isoformat(timespec='seconds'),
            'showcase_ok': showcase_ok,
            'showcase_detail': showcase_detail,
            'crons': crons,
            'cron_bad': [c['name'] for c in crons if not c['ok']],
            'cron_healed': [c['name'] for c in crons if c.get('self_healed')],
        }
        # 2026-12-24 技枢运维单新增三字段：code_stale / zero_output / material_lag
        if extra_state:
            data.update(extra_state)
        with open(STATE_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except OSError:
        pass


def tick(do_audit=False):
    ok, detail = converge_showcase()
    crons = check_crons()
    extra = []
    brief_ok, brief_note = check_briefs()
    extra.append(('素材侧（每日简报）', brief_ok, brief_note))
    claim_ok, claim_note = check_claim_layer()
    extra.append(('断言层巡检', claim_ok, claim_note or '引用全部有效'))
    backup_ok, backup_note = check_monthly_backup()
    extra.append(('月度频道备份', backup_ok, backup_note))
    publish_ok, publish_note = check_publish()
    extra.append(('周度发布（未推提交）', publish_ok, publish_note))
    if do_audit:
        audit_ok, audit_note = check_runtime()
        extra.append(('作品页运行时巡检', audit_ok, audit_note))
    # 2026-12-24 技枢运维单：code_stale / zero_output / material_lag 三项新检查
    guard_rows, guard_state = run_guard_checks()
    extra.extend(guard_rows)
    write_heartbeat(crons, ok, detail, extra)
    write_state(crons, ok, detail, guard_state)
    bad = [c for c in crons if not c['ok']]
    if bad:
        log(f'cron 异常 {len(bad)} 个: ' + '、'.join(c['name'] for c in bad))
    else:
        log(f'cron 全部正常（{len(crons)} 个）')
    return ok, crons


# ── ⑥′ 推送渠道健康 + cron 会话体积（12-07 早报未发的两条根因）──────
# 12-07 09:00 早报没送到，事后定位两条独立根因：①任务超时（cron 会话按 job
# 固定复用，上下文累积到 11,994,574 字节，每轮都要压缩，2400s 到点还没写盘）
# ②钉钉/微信插件 worker 已死（CHANNEL_NOT_CONNECTED），跑完也推不出去，
# 且全程无人告警。这两项检查住在守护里，是因为它们不需要 LLM：
# 30 分钟一轮，额度耗尽也照跑。
API = os.environ.get('QWENPAW_API', 'http://127.0.0.1:8088/api')
WATCH_CHANNELS = ('dingtalk', 'wecom', 'feishu')   # cron 推送用到的渠道
SESSIONS_DIR = os.path.join(WORKSPACE, 'sessions')
SESSION_MAX_BYTES = 4 * 1024 * 1024               # 单个 cron 会话上限 4MB
SESSION_KEEP_BACKUPS = 3                          # 轮换备份只留最近 3 份


def _api(path, method='GET', timeout=25):
    """打本机 API。返回 dict，失败返回 {}。"""
    cmd = ['curl', '-s', '--max-time', str(timeout)]
    if method == 'POST':
        cmd += ['-X', 'POST']
    cmd.append(API + path)
    rc, out, _err = run(cmd, timeout=timeout + 10)
    if rc != 0:
        return {}
    try:
        return json.loads(out)
    except Exception:
        return {}


def check_channels():
    """查推送渠道在线状态，掉线就重启一次并复查。"""
    fixed, dead = [], []
    for ch in WATCH_CHANNELS:
        if _api('/config/channels/%s/health' % ch).get('status') == 'healthy':
            continue
        r = _api('/config/channels/%s/restart' % ch, method='POST', timeout=120)
        time.sleep(3)
        after = _api('/config/channels/%s/health' % ch).get('status')
        if r.get('status') == 'restarted' and after == 'healthy':
            fixed.append(ch)
        else:
            dead.append(ch)
    parts = []
    if fixed:
        parts.append('已重启恢复：' + '、'.join(fixed))
    if dead:
        parts.append('重启后仍不健康：' + '、'.join(dead) + '（需人工查渠道配置/登录态）')
    return (not dead), ('推送渠道全部在线' if not parts else '；'.join(parts))


def rotate_cron_sessions():
    """把超限的 cron 会话文件挪走，让下一轮从空上下文起跑。

    只动 15 分钟内没被写过的文件，避免碰到正在运行的会话；
    轮换备份按时间只留最近 SESSION_KEEP_BACKUPS 份。
    """
    now = time.time()
    total = 0
    moved = []
    for dirpath, _dirs, files in os.walk(SESSIONS_DIR):
        for fn in files:
            if not fn.endswith('.json') or 'cron--' not in fn or 'job--' not in fn:
                continue
            p = os.path.join(dirpath, fn)
            try:
                st = os.stat(p)
            except OSError:
                continue
            total += st.st_size
            if st.st_size < SESSION_MAX_BYTES or now - st.st_mtime < 900:
                continue
            dst = '%s.bak-%s' % (p, datetime.datetime.now().strftime('%Y%m%d-%H%M'))
            try:
                os.rename(p, dst)
                moved.append('%s(%.1fMB)' % (fn.split('_')[0][:18], st.st_size / 1048576))
            except OSError:
                continue
    baks = []
    for dirpath, _dirs, files in os.walk(SESSIONS_DIR):
        for fn in files:
            if '.json.bak-' in fn:
                fp = os.path.join(dirpath, fn)
                try:
                    baks.append((os.path.getmtime(fp), fp))
                except OSError:
                    pass
    baks.sort(reverse=True)
    deleted = 0
    for _ts, fp in baks[SESSION_KEEP_BACKUPS:]:
        try:
            os.remove(fp)
            deleted += 1
        except OSError:
            pass
    note = 'cron 会话合计 %.1fMB' % (total / 1048576)
    if moved:
        note += '；已轮换 ' + '、'.join(moved)
    if deleted:
        note += '；清理旧备份 %d 份' % deleted
    return True, note


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--once', action='store_true', help='跑一轮就退出')
    ap.add_argument('--interval', type=int, default=30, help='轮询间隔（分钟）')
    ap.add_argument('--pages', type=int, default=0, help='运行时巡检抽样件数（0=全量）')
    ap.add_argument('--no-showcase', action='store_true', help='跳过展厅收敛（只查 cron）')
    ap.add_argument('--audit', action='store_true', help='本轮跑全量运行时巡检')
    ap.add_argument('--design', action='store_true', help='本轮跑全量设计棘轮（detect 规则分布）')
    ap.add_argument('--checks-only', action='store_true',
                    help='只跑 2026-12-24 新增的三项检查（code_stale/zero_output/material_lag）'
                         '并打印 JSON：不取单实例锁、不写状态文件、不改任何盘上文件')
    ap.add_argument('--heartbeat', default=None,
                    help='指定 HEARTBEAT_STATUS.md 路径（回归测试用，不动真文件）')
    ap.add_argument('--material-dirs', default=None,
                    help='逗号分隔的简报目录（回归测试用，不动真目录）')
    args = ap.parse_args()

    # ── 只跑新检查（2026-12-24 技枢运维单）─────────────────────
    # 不取单实例锁、不写盘：可在守护正常运行期间随时实跑取证。
    if args.checks_only:
        _mdirs = ([d.strip() for d in args.material_dirs.split(',') if d.strip()]
                  if args.material_dirs else None)
        rows, state = run_guard_checks(args.heartbeat, _mdirs)
        print(json.dumps(state, ensure_ascii=False, indent=2))
        for label, ok_, detail in rows:
            print('%-22s %s  %s' % (label, 'OK' if ok_ else 'ALERT', detail))
        return 0

    # ── 单实例闸门 ──────────────────────────────────────────
    # auto_maintain 与它的看门狗脚本（auto_maintain_watchdog.sh /
    # auto_maintain_keepalive.sh / restart_automaintain.sh）都可能拉起守护。
    # 两个实例同时写 HEARTBEAT_STATUS.md 会互相覆盖行（谁后写谁赢），
    # 也可能出现「A 正在改、B 正在读」的半截文件。
    # 这里用 fcntl.flock 排他锁把关：拿不到锁 → 打日志直接退出，**不做任何写入**。
    lock_fd, lock_pid, holder = acquire_instance_lock()
    if lock_fd is None:
        holder = holder if isinstance(holder, dict) else {}
        started = holder.get('started_at') or ''
        argv = holder.get('argv') or ''
        log(f'单实例锁：已有实例在运行（pid={holder.get("pid") or "?"}'
            + (f'，启动于 {started}' if started else '')
            + (f'，命令 {argv}' if argv else '')
            + '）→ 本次退出（未做任何写入）')
        return 3
    log(f'已取得单实例锁（pid={lock_pid}，锁文件 {LOCK_FILE}）')
    # 启动即查「改了 tools/ 守护脚本却没重启」（12-24 新增哨兵，前 4 次同型教训）
    _stale = check_code_stale()
    if _stale:
        for _s in _stale:
            log(f'启动自检：code_stale —— {_s["file"]} mtime {_s["mtime"]} '
                f'晚于守护启动 {_s["daemon_started"]}（pid {_s["daemon_pid"]}）→ 需重启守护')
    else:
        log('启动自检：code_stale —— 守护脚本与守护进程启动时间一致（无需重启）')
    try:
        return _run(args)
    finally:
        release_instance_lock(lock_fd)
        log('已释放单实例锁')


def _run(args):
    if args.once:
        ok, detail = (True, '') if args.no_showcase else converge_showcase()
        crons = check_crons()
        extra = []
        brief_ok, brief_note = check_briefs()
        extra.append(('素材侧（每日简报）', brief_ok, brief_note))
        claim_ok, claim_note = check_claim_layer()
        extra.append(('断言层巡检', claim_ok, claim_note or '引用全部有效'))
        backup_ok, backup_note = check_monthly_backup()
        extra.append(('月度频道备份', backup_ok, backup_note))
        publish_ok, publish_note = check_publish()
        extra.append(('周度发布（未推提交）', publish_ok, publish_note))
        vol_ok, vol_note = check_brief_volume()
        extra.append(('素材体量退化检查', vol_ok, vol_note))
        chan_ok, chan_note = check_channels()
        extra.append(('推送渠道健康', chan_ok, chan_note))
        sess_ok, sess_note = rotate_cron_sessions()
        extra.append(('cron 会话体积', sess_ok, sess_note))
        if args.audit:
            audit_ok, audit_note = check_runtime(args.pages)
            extra.append(('作品页运行时巡检', audit_ok, audit_note))
        if args.design:
            design_ok, design_note = check_design(full=True)
            extra.append(('设计质量棘轮（全量 detect）', design_ok, design_note))
        # 2026-12-24 技枢运维单：三项新检查
        guard_rows, guard_state = run_guard_checks()
        extra.extend(guard_rows)
        write_heartbeat(crons, ok, detail, extra)
        write_state(crons, ok, detail, guard_state)
        bad = [c for c in crons if not c['ok']]
        log(f'一轮完成：展厅 {"✓" if ok else "✗"} · 断言层 {"✓" if claim_ok else "✗"} · '
            f'cron 异常 {len(bad)}/{len(crons)}')
        return 0 if (ok and not bad and claim_ok) else 1

    log(f'守护启动，间隔 {args.interval} 分钟（Ctrl-C 停止）')
    n = 0
    while True:
        try:
            # 每 6 轮（约 3 小时）跑一次全量运行时巡检 —— 从例会迁来，
            # 因为例会正 429，这段检查不能只住在那里。
            do_audit = (n % 6 == 0)
            # 设计棘轮每 12 轮（约 6 小时）跑一次全量比对 —— 扫描本身约 7 分钟
            do_design = (n % 12 == 0)
            ok, detail = converge_showcase()
            crons = check_crons()
            extra = []
            claim_ok, claim_note = check_claim_layer()
            extra.append(('断言层巡检', claim_ok, claim_note or '引用全部有效'))
            backup_ok, backup_note = check_monthly_backup()
            extra.append(('月度频道备份', backup_ok, backup_note))
            publish_ok, publish_note = check_publish()
            extra.append(('周度发布（未推提交）', publish_ok, publish_note))
            vol_ok, vol_note = check_brief_volume()
            extra.append(('素材体量退化检查', vol_ok, vol_note))
            chan_ok, chan_note = check_channels()
            extra.append(('推送渠道健康', chan_ok, chan_note))
            sess_ok, sess_note = rotate_cron_sessions()
            extra.append(('cron 会话体积', sess_ok, sess_note))
            if do_audit:
                audit_ok, audit_note = check_runtime()
                extra.append(('作品页运行时巡检（每3小时全量）', audit_ok, audit_note))
            if do_design:
                design_ok, design_note = check_design(full=True)
                extra.append(('设计质量棘轮（每6小时全量）', design_ok, design_note))
            # 2026-12-24 技枢运维单：三项新检查（code_stale / zero_output / material_lag）
            guard_rows, guard_state = run_guard_checks()
            extra.extend(guard_rows)
            write_heartbeat(crons, ok, detail, extra)
            write_state(crons, ok, detail, guard_state)
            n += 1
        except Exception as e:
            log(f'轮次异常: {e}')
        try:
            time.sleep(max(1, args.interval) * 60)
        except KeyboardInterrupt:
            log('守护停止')
            return 0


if __name__ == '__main__':
    sys.exit(main())
