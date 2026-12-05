#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""claim_label_consistency.py — 标签一致性**双向**校验器（包十三 ＋ 包十七扩展版）

双向 = 两个方向
--------------
  正向（包十三已有）：**同标签** 不同值      → 冲突候选（跨件同标签是否取同一个值）
  反向（包十七新增）：**不同标签** 同值同指标 → 别名族 / 分叉（同一指标是否用了多个名字）

包十三的实测盲区（11-24 两篇作品各踩一坑）
-------------------------------------------
  #473 `腾讯混元 Hy4 MoE 总参数（11-20 开源口径）` = 770B
  #474 `混元 Hy4 总参数`                          = 770B
  全库既有 `混元 Hy4正式版总参数`                = 770B
  ⇒ 同指标同数值三个名字。包十三只查「同标签不同值」，这三个标签互不相同，
    全部落进「一致 37 组」里 —— 分叉藏在里面看不见。

三档结论分类（包十七新增，取代笼统的「真分叉」）
----------------------------------------------
  档① 真冲突·须裁定          同标签 ＋ 同日期 ＋ 不同值
  档② 粒度不足·疑似合法差异    标签**既无日期又无主体**（不得直接报成真冲突）
  档③ 合法差异·序列形态       同标签 ＋ 不同日期 ＋ 不同值

档② 是本期最大痛点：不拆开，人工裁定会被无日期标签淹没。
（11-26 例会裁定的两组「真分叉」全部属于档②：一条缺日期，一条缺主体。）

硬约束
------
  只读扫描。**不改作品、不改 enrich.json 的 claims、不改 manifest/index。**
  退出码：0 = 扫描完成（发现待裁定项**不算失败**）；1 = 工具自身错误；2 = 参数非法。
  `--gate` 可选：档① 真冲突存在时返回 1，供以后接闸门；本单**不接**。

归一口径共享
------------
  目录遍历 / base 归一 / 主体词典 / 主干归一 **全部在 `tools/label_norm.py`**。
  包十六的 `check_semantic_vocab.py` 必须 import 同一模块，**不得复制**，
  否则两个口径会互相打架。

用法
----
  python3 tools/claim_label_consistency.py                    # 全量扫描 + 五份输出
  python3 tools/claim_label_consistency.py --source both      # 另并入 <script id="claims">
  python3 tools/claim_label_consistency.py --alias-similarity 0.9
  python3 tools/claim_label_consistency.py --selftest         # 内置自测
  python3 tools/claim_label_consistency.py --gate             # 档① 存在时返回 1
  python3 tools/claim_label_consistency.py --list-labels      # 只列全库既有标签原文
"""

import argparse
import csv
import datetime
import json
import os
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from label_norm import (                                    # noqa: E402
    DEFAULT_WORKS, SHOWCASE, HTMLScanner, clean, extract_dates, iter_works,
    nearest_date, norm_base, parse_value, today_local, trunk_similarity,
    value_key, work_subjects, normalize_trunk,
)

# ---------------------------------------------------------------- 档位
TIER1 = 'conflict_same_day'          # 档① 真冲突·须裁定
TIER2 = 'granularity_insufficient'    # 档② 粒度不足·疑似合法差异
TIER3 = 'legitimate_series'           # 档③ 合法差异·序列形态

TIER_CN = {
    TIER1: '档① 真冲突·须裁定',
    TIER2: '档② 粒度不足·疑似合法差异',
    TIER3: '档③ 合法差异·序列形态',
}

VERDICT_CN = {
    TIER1: '真冲突·须裁定（档①）',
    TIER2: '粒度不足·疑似合法差异（档②）',
    TIER3: '合法差异·序列形态（档③）',
    'mixed_snapshot': '日期标注不齐（须人工确认）',
    'approx_match': '近似一致（容差内）',
    'format_diff': '写法差异（数值相同）',
    'intra_work_repeat': '同件内重复（对比表，非跨件分叉）',
    'consistent': '一致',
    'alias_name': '别名族·同值不同名（须统一命名）',
    'series_qualifier': '同主干·仅限定语不同（序列，正常写法）',
    'caliber_fork': '同主干·不同口径（取值差异非冲突）',
    'alias_fork': '别名族·异值（分叉，须裁定）',
    'alias_candidate': '候选别名族（近似主干）',
}

# 判定表（报告 §3 与本表一一对应）
TIER_TABLE = [
    ('快照日期', '主体前缀', '档位', '含义', '处置'),
    ('有且唯一', '任意', '档①', '同标签同日期不同值', '必须人工裁定'),
    ('无', '无', '档②', '标签既无日期又无主体，无法判定是否同一快照',
     '不得报成真冲突；先补日期或补主体前缀'),
    ('无', '有', '档①', '同主体同口径不同值', '必须人工裁定'),
    ('≥2 个', '任意', '档③', '取值跨多个快照，属序列形态', '合法差异，不报'),
]


def adjudicate(occs):
    """给一组「取值不一致」的断言定档。

    判定表（与 TIER_TABLE 一致）：
      | 快照日期 | 主体前缀 | 档 |
      | 有且唯一 | 任意     | ① |
      | 无       | 无       | ② |
      | 无       | 有       | ① |
      | ≥2 个    | 任意     | ③ |
    """
    snaps = {o['snapshot'] for o in occs if o['snapshot']}
    all_dated = all(o['has_date'] for o in occs)
    all_subjects = all(o['has_subject'] for o in occs)
    if len(snaps) >= 2:
        return TIER3, ('取值跨 %d 个快照日期（%s），属序列形态的合法差异'
                       % (len(snaps), '、'.join(sorted(snaps))))
    if all_dated and len(snaps) == 1:
        return TIER1, '同标签同日期（%s）不同值' % list(snaps)[0]
    if not all_dated and not all_subjects:
        return TIER2, '标签既无日期又无主体，无法判定是否同一快照'
    if not all_subjects:
        return TIER1, '标签日期标注不齐，但主体前缀一致，仍属同口径冲突'
    return TIER1, '同标签同主体同口径不同值'


# ---------------------------------------------------------------- scan
def scan(works_root, source, window):
    """扫全库，返回 occurrences 列表（每条带 base / trunk / subject 判定结果）。"""
    occ = []
    works = iter_works(works_root)
    for rel, wd, path in works:
        try:
            with open(path, encoding='utf-8') as f:
                raw = f.read()
        except (OSError, UnicodeDecodeError):
            continue
        sc = HTMLScanner()
        try:
            sc.feed(raw)
            sc.close()
        except Exception:
            continue
        wsub = work_subjects(rel, sc.title)
        seen = set()
        buckets = []
        if source in ('metric', 'both'):
            buckets += sc.blocks + sc.loose
        for b in buckets:
            lab = clean(b.get('metric-label'))
            if not lab:
                continue
            val = clean(b.get('metric-value'))
            if (lab, val) in seen:
                continue
            seen.add((lab, val))
            occ.append({'file': rel, 'work_date': wd.isoformat(),
                        'kind': 'metric-label', 'label': lab, 'value': val,
                        'work_subject': wsub})
        if source in ('claims', 'both') and isinstance(sc.claims, list):
            for c in sc.claims:
                if not isinstance(c, dict):
                    continue
                lab = clean(str(c.get('label') or ''))
                if not lab:
                    continue
                val = clean(str(c.get('value') or ''))
                if (lab, val) in seen:
                    continue
                seen.add((lab, val))
                occ.append({'file': rel, 'work_date': wd.isoformat(),
                            'kind': 'claims', 'label': lab, 'value': val,
                            'work_subject': wsub})
    for o in occ:
        wd = datetime.date(*map(int, o['work_date'].split('-')))
        t = normalize_trunk(o['label'], wd, window)
        o['dates'] = t['dates']
        o['base'] = t['base']
        o['snapshot'] = t['snapshot']
        o['trunk'] = t['trunk']
        o['trunk_with_subject'] = t['trunk_with_subject']
        o['subject'] = t['subject']
        o['subject_alias'] = t['subject_alias']
        o['has_subject'] = t['has_subject']
        o['has_date'] = t['has_date']
        o['trunk_steps'] = t['steps']
        o['name_core'] = t['name_core']
        o['qualifier'] = t['qualifier']
        o['outlet'] = t['outlet']
        o['num'], o['unit'], o['approx'], _ = parse_value(o['value'])
        o['value_key'] = value_key(o['value'])
    return occ


def classify(sub_occ, tolerance):
    """同一 (base, 日期) 子组内的值是否一致。

    -> (verdict, detail)
       verdict in consistent | format_diff | approx_match | conflict
    """
    vals = [o['value'] for o in sub_occ if o['value']]
    if len(vals) <= 1:
        return 'consistent', '单条记录，无从比较'
    parsed = [parse_value(v) for v in vals]
    nums = [p[0] for p in parsed if p[0] is not None]
    keys = {p[3] for p in parsed}
    if len(keys) == 1:
        return 'consistent', '归一后完全相同'
    if nums and len(nums) == len(parsed):
        lo, hi = min(nums), max(nums)
        if lo == hi:
            units = sorted({p[1] for p in parsed})
            return 'format_diff', '数值相同、写法不同（单位：%s）' % ' / '.join(units)
        if lo != 0 and (hi - lo) / abs(lo) <= tolerance:
            return 'approx_match', '数值在容差 %.1f%% 内（%s）' % (
                tolerance * 100, ' / '.join(sorted(keys)))
        kind = conflict_kind(parsed)
        return 'conflict', '数值不同（%s）：%s' % (
            kind, ' / '.join(sorted(keys)))
    kind = conflict_kind(parsed)
    return 'conflict', '值不可比（%s）：%s' % (
        kind, ' / '.join(sorted(keys)))


def conflict_kind(parsed):
    """真分叉的分诊提示，供人工裁定时先看哪一类。

      unit  —— 量纲不同（点 vs %、亿美元 vs 家）
               ⇒ 标签没承载主体/口径，同名不同物，先给标签加限定词
      sign  —— 绝对值相同、符号相反（-10.73% vs 10.73%）
               ⇒ 跌幅/涨幅的正负号约定不一致，统一约定即可
      value —— 同量纲不同数值
               ⇒ 真值分叉，回原文逐条核对出处与快照日期
    """
    units = {p[1] for p in parsed}
    if len(units) > 1:
        return 'unit'
    nums = [p[0] for p in parsed if p[0] is not None]
    if len(nums) >= 2 and len({abs(n) for n in nums}) == 1:
        return 'sign'
    return 'value'


# ---------------------------------------------------------------- 正向
def group_and_judge(occ, tolerance):
    """正向：按 base 分组 -> 按 (base, 快照日期) 分子组比较 -> 组级结论（三档）。"""
    by_base = defaultdict(list)
    for o in occ:
        by_base[o['base']].append(o)

    groups = []
    for base, items in by_base.items():
        if len(items) < 2:
            continue
        files = sorted({i['file'] for i in items})
        sub = defaultdict(list)
        for i in items:
            sub[i['snapshot']].append(i)

        sub_reports, verdicts = [], set()
        tier_hits = []
        for snap in sorted(sub):
            occs = sub[snap]
            v, detail = classify(occs, tolerance)
            verdicts.add(v)
            tier, reason = '', ''
            if v == 'conflict':
                cross_sub = len({o['file'] for o in occs}) >= 2
                if cross_sub:
                    tier, reason = adjudicate(occs)
                    tier_hits.append({'snapshot': snap or '（无日期）',
                                      'tier': tier, 'reason': reason,
                                      'n': len(occs)})
            sub_reports.append({
                'snapshot': snap or '（无日期）',
                'n': len(occs),
                'values': sorted({o['value'] for o in occs if o['value']}),
                'files': sorted({o['file'] for o in occs}),
                'verdict': v,
                'kind': (detail.split('（')[1].rstrip('）')
                         if v == 'conflict' and '（' in detail else ''),
                'detail': detail,
                'tier': tier,
                'tier_reason': reason,
            })

        has_date = any(i['snapshot'] for i in items)
        no_date = any(not i['snapshot'] for i in items)
        mixed = has_date and no_date
        cross = len(files) >= 2
        tiers = {t['tier'] for t in tier_hits}

        if TIER1 in tiers:
            verdict = TIER1
            concl = ('真分叉（跨 %d 件）：同标签同日期不同值，须人工裁定。'
                     % len(files))
        elif TIER2 in tiers:
            verdict = TIER2
            concl = ('粒度不足·疑似合法差异（跨 %d 件）：该标签既无日期又无主体，'
                     '取值差异可能来自不同快照或不同主体，**不得直接报成真冲突**。'
                     % len(files))
        elif TIER3 in tiers:
            verdict = TIER3
            concl = ('合法差异·序列形态：取值跨 %d 个快照日期，各快照内部一致。'
                     % len(tier_hits))
        elif mixed:
            verdict = 'mixed_snapshot'
            concl = ('同标签部分带日期、部分不带日期，无法判定是否同一快照，'
                     '须人工确认标签是否该补日期。')
        elif len(sub) > 1:
            verdict = TIER3
            concl = '合法差异·序列形态：%d 个不同快照日期/口径，各快照内部值一致。' % len(sub)
        elif 'approx_match' in verdicts:
            verdict = 'approx_match'
            concl = '近似一致：数值在容差内，写法不同。'
        elif 'format_diff' in verdicts:
            verdict = 'format_diff'
            concl = '写法差异：数值相同，单位或千分位写法不同。'
        elif 'conflict' in verdicts:
            verdict = 'intra_work_repeat'
            concl = ('同一件作品内同标签出现多个值（对比表并列行的常见写法），'
                     '不构成跨件分叉，仅留档。')
        else:
            verdict = 'consistent'
            concl = '一致：同标签同快照跨件取值相同。'

        groups.append({
            'direction': 'forward',
            'base': base,
            'verdict': verdict,
            'tier': verdict if verdict in (TIER1, TIER2, TIER3) else '',
            'conclusion': concl,
            'scope': 'cross_work' if cross else 'intra_work',
            'conflict_kinds': sorted({k for s in sub_reports
                                      for k in (s.get('kind') or '').split(',')
                                      if k}),
            'mixed_date': mixed,
            'n_occurrences': len(items),
            'n_files': len(files),
            'files': files,
            'snapshots': sorted({i['snapshot'] for i in items if i['snapshot']}),
            'label_variants': sorted({i['label'] for i in items}),
            'values': sorted({i['value'] for i in items if i['value']}),
            'trunks': sorted({i['trunk'] for i in items}),
            'subjects': sorted({i['subject'] for i in items if i['subject']}),
            'work_subjects': sorted({
                s[0] for i in items for s in i.get('work_subject', {}).get('slug', [])
            }),
            'tier_hits': tier_hits,
            'subgroups': sub_reports,
        })

    order = {TIER1: 0, TIER2: 1, TIER3: 2, 'mixed_snapshot': 3,
             'approx_match': 4, 'format_diff': 5, 'intra_work_repeat': 6,
             'consistent': 7}
    groups.sort(key=lambda g: (order.get(g['verdict'], 9),
                               -g['n_occurrences'], g['base']))
    return groups


# ---------------------------------------------------------------- 反向
def find_alias_families(occ, min_trunk_len):
    """反向：不同标签、同主干（同指标）—— 分四类，不混报。

      alias_name        同值 + 指标名本体不同  → 真别名，须人工统一命名
      series_qualifier  同值 + 指标名本体相同  → 只是限定语不同，序列的正常写法
      caliber_fork      异值 + 各带不同口径限定 → 取值差异来自口径，不是数据冲突
      alias_fork        异值 + 同口径          → 分叉，按三档判定表裁定

    同主干 = 归一化主干相同（去日期 / 去出处限定 / 去主体前缀 / 去版本口径修饰词）。

    分组口径：**先按主体前缀分子组**。
      同一主体下的多标签才是「同一指标写了几个名字」；
      不同主体下的多标签是「两个主体的同名指标」，不是别名，
      归入 subject_gaps（标签缺主体前缀）另作提示。
    """
    by_trunk = defaultdict(list)
    for o in occ:
        if len(o['trunk']) >= min_trunk_len:
            by_trunk[o['trunk']].append(o)

    families = []
    for trunk, items in by_trunk.items():
        labels = sorted({i['label'] for i in items})
        if len(labels) < 2:
            continue
        by_subject = defaultdict(list)
        for i in items:
            by_subject[i['subject']].append(i)
        for subject, sitems in by_subject.items():
            slabels = sorted({i['label'] for i in sitems})
            if len(slabels) < 2:
                continue
            name_cores = sorted({i['name_core'] for i in sitems})
            quals = sorted({i['qualifier'] for i in sitems})
            by_val = defaultdict(list)
            for i in sitems:
                by_val[i['value_key']].append(i)

            if len(by_val) == 1:
                tier = ''
                if len(name_cores) > 1:
                    kind, verdict = 'alias_name', 'alias_name'
                    reason = ('同一主干、同主体、同值，%d 个**指标名本体**并存：%s'
                              % (len(name_cores), ' ／ '.join(name_cores)))
                else:
                    kind, verdict = 'series_qualifier', 'series_qualifier'
                    reason = ('同一主干、同主体、同值，指标名本体相同，'
                              '差别只在限定语 —— 属时间序列的正常写法，无需裁定')
            else:
                by_qual = defaultdict(list)
                for i in sitems:
                    by_qual[i['qualifier']].append(i)
                same_qual_conflict = any(
                    len({i['value_key'] for i in qitems}) > 1
                    for qitems in by_qual.values())
                if not same_qual_conflict and len(quals) > 1 and all(quals):
                    kind, verdict = 'caliber_fork', 'caliber_fork'
                    tier = ''
                    reason = ('同一主干下有 %d 种口径限定（%s），取值差异来自口径不同，'
                              '**不是数据冲突**；须人工确认统一口径还是分开命名'
                              % (len(quals), ' ／ '.join(quals)))
                else:
                    kind, verdict = 'fork', 'alias_fork'
                    tier, reason = adjudicate(sitems)

            families.append({
                'direction': 'reverse',
                'trunk': trunk,
                'subject': subject,
                'kind': kind,
                'verdict': verdict,
                'tier': tier,
                'reason': reason,
                'labels': slabels,
                'label_variants': slabels,
                'name_cores': name_cores,
                'qualifiers': quals,
                'values': sorted({i['value'] for i in sitems}),
                'n_occurrences': len(sitems),
                'n_files': len({i['file'] for i in sitems}),
                'files': sorted({i['file'] for i in sitems}),
                'snapshots': sorted({i['snapshot'] for i in sitems if i['snapshot']}),
                'steps': {i['label']: i['trunk_steps'] for i in sitems},
                'occurrences': [{
                    'file': i['file'], 'work_date': i['work_date'],
                    'label': i['label'], 'value': i['value'],
                    'snapshot': i['snapshot'], 'kind': i['kind'],
                    'trunk': i['trunk'], 'steps': i['trunk_steps'],
                    'name_core': i['name_core'], 'qualifier': i['qualifier'],
                    'outlet': i['outlet'],
                } for i in sitems],
            })
    order = {'alias_name': 0, 'alias_fork': 1, 'caliber_fork': 2,
             'series_qualifier': 3}
    families.sort(key=lambda f: (order.get(f['kind'], 9),
                                 -f['n_occurrences'], f['trunk']))
    return families


def find_alias_candidates(occ, min_trunk_len, sim_threshold):
    """候选别名族：**同值** + **主干近似但不完全相同**（阈值可调）。

    与 find_alias_families 的区别：那里主干必须逐字相同；这里允许近似，
    用于捕捉归一规则没覆盖到的同义写法。结果单列，需人工确认。
    """
    by_value = defaultdict(list)
    for o in occ:
        if len(o['trunk']) >= min_trunk_len:
            by_value[o['value_key']].append(o)

    pairs = []
    for vkey, items in by_value.items():
        trunks = sorted({i['trunk'] for i in items})
        for a in range(len(trunks)):
            for b in range(a + 1, len(trunks)):
                ta, tb = trunks[a], trunks[b]
                sim = trunk_similarity(ta, tb)
                if sim < sim_threshold:
                    continue
                la = sorted({i['label'] for i in items if i['trunk'] == ta})
                lb = sorted({i['label'] for i in items if i['trunk'] == tb})
                if not la or not lb or la == lb:
                    continue
                pairs.append({
                    'value': items[0]['value'],
                    'value_key': vkey,
                    'trunk_a': ta, 'trunk_b': tb,
                    'similarity': sim,
                    'labels_a': la, 'labels_b': lb,
                    'files': sorted({i['file'] for i in items}),
                })
    pairs.sort(key=lambda p: -p['similarity'])
    return pairs


def find_subject_gaps(occ, min_trunk_len):
    """标签缺主体前缀：同一指标名被**多个主体**共用，且**取值随主体而异**。

    触发条件（三条同时成立才报，避免把市场类指标误报成缺主体）：
      1. 标签本身**没有**主体前缀，且**没有**快照日期（与档② 同条件）；
      2. 作品文件名 slug 里认出的主体 ≥ 2 个；
      3. 这些作品上的取值**不止一个** —— 取值随主体而异，说明这是主体专属指标。

    漏报的保守代价（标题里的主体不算触发源，只作旁证）：
      文件名不带主体的作品（如 `2026-11-05-wartime-compute-governance`）会被漏掉，
      但标题里出现的公司名经常是「背景提及」而非「指标主体」，
      拿它触发会把「现货黄金收盘价」这类市场指标误报成缺主体（实测过）。

    同一主干下已有多个**带主体前缀**的标签时，另给一条「前缀写法不统一」的提示。
    """
    gaps = []
    seen = set()

    by_base = defaultdict(list)
    for o in occ:
        by_base[o['base']].append(o)
    for base, items in by_base.items():
        if any(i['has_subject'] for i in items):
            continue                      # 标签已带主体前缀，不算缺
        if any(i['has_date'] for i in items):
            # 带快照日期的标签是「市场类指标」的常态写法：
            # 它在主体无关的作品里反复取不同快照值，不是缺主体。
            # 无日期 + 无主体前缀，才是档② 与本清单共同的判定条件。
            continue
        slug_subj = {}
        for i in items:
            for canon, _alias in i.get('work_subject', {}).get('slug', []):
                slug_subj.setdefault(canon, set()).add(i['file'])
        if len(slug_subj) < 2:
            continue
        if len({i['value'] for i in items}) < 2:
            continue                      # 取值不随主体变化 ⇒ 主体无关指标
        key = ('A', base)
        if key in seen:
            continue
        seen.add(key)
        title_subj = sorted({s[0] for i in items
                             for s in i.get('work_subject', {}).get('title', [])})
        gaps.append({
            'kind': 'base_shared_by_subjects',
            'key': base,
            'labels': sorted({i['label'] for i in items}),
            'subjects': sorted(slug_subj),
            'title_subjects': title_subj,
            'subject_files': {k: sorted(v) for k, v in slug_subj.items()},
            'suggested_labels': ['%s %s' % (s, base) for s in sorted(slug_subj)],
            'n_occurrences': len(items),
            'files': sorted({i['file'] for i in items}),
            'values': sorted({i['value'] for i in items}),
            'note': '标签本身无主体前缀，文件名主体 ≥2 个且取值随主体而异 —— '
                    '建议给每个主体各加前缀。',
        })

    by_trunk = defaultdict(list)
    for o in occ:
        if len(o['trunk']) >= min_trunk_len:
            by_trunk[o['trunk']].append(o)
    for trunk, items in by_trunk.items():
        subs = {i['subject'] for i in items if i['subject']}
        if len(subs) < 2:
            continue
        key = ('B', trunk)
        if key in seen:
            continue
        seen.add(key)
        gaps.append({
            'kind': 'trunk_multi_subject_prefix',
            'key': trunk,
            'labels': sorted({i['label'] for i in items}),
            'subjects': sorted(subs),
            'title_subjects': [],
            'subject_files': {},
            'suggested_labels': [],
            'n_occurrences': len(items),
            'files': sorted({i['file'] for i in items}),
            'values': sorted({i['value'] for i in items}),
            'note': '同一主干下已有多个带主体前缀的写法 —— 建议统一主体前缀写法。',
        })
    gaps.sort(key=lambda g: (-len(g['subjects']), -g['n_occurrences']))
    return gaps


# ---------------------------------------------------------------- output
def write_json(path, payload):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)


def write_csv(path, groups):
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['direction', 'group_verdict', 'group_tier', 'base_label',
                    'trunk', 'snapshot', 'n_occurrences', 'n_files', 'values',
                    'files', 'sub_verdict', 'sub_tier', 'detail', 'sub_reason',
                    'label_variants'])
        for g in groups:
            for sub in g['subgroups']:
                w.writerow([g.get('direction', 'forward'), g['verdict'],
                            g.get('tier', ''), g['base'],
                            ' | '.join(g.get('trunks', [])),
                            sub['snapshot'], sub['n'], len(sub['files']),
                            ' | '.join(sub['values']),
                            ' ; '.join(sub['files']),
                            sub['verdict'], sub.get('tier', ''),
                            sub['detail'], sub.get('tier_reason', ''),
                            ' | '.join(g['label_variants'])])


def write_alias_csv(path, families):
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['family_kind', 'verdict', 'tier', 'trunk', 'subject',
                    'name_core', 'qualifier', 'outlet',
                    'label', 'value', 'snapshot', 'work_date', 'source_kind',
                    'file', 'trunk_steps'])
        for fam in families:
            for o in fam['occurrences']:
                w.writerow([fam['kind'], fam['verdict'], fam.get('tier', ''),
                            fam['trunk'], fam['subject'] or '（无主体前缀）',
                            o['name_core'], o['qualifier'], o['outlet'],
                            o['label'], o['value'], o['snapshot'],
                            o['work_date'], o['kind'], o['file'],
                            ' / '.join(o['steps'])])


def write_md(path, meta, groups, families, candidates, gaps):
    counts = Counter(g['verdict'] for g in groups)
    t1 = [g for g in groups if g['verdict'] == TIER1]
    t2 = [g for g in groups if g['verdict'] == TIER2]
    t3 = [g for g in groups if g['verdict'] == TIER3]
    L = []
    A = L.append
    A('# 同标签跨件同值 · **双向**扩展报告（包十七）')
    A('')
    A('生成时间：%s　工具：`tools/claim_label_consistency.py`（包十三 ＋ 包十七扩展版）'
      % meta['generated_at'])
    A('')
    A('## 1. 结论')
    A('')
    A('- 扫描 %d 件作品，抽到 %d 条标签-值对，%d 个 base 标签。'
      % (meta['n_works'], meta['n_occurrences'], meta['n_base']))
    A('- **正向**（同标签不同值）：档① 真冲突 %d 组、档② 粒度不足 %d 组、'
      '档③ 合法差异·序列形态 %d 组。'
      % (len(t1), len(t2), len(t3)))
    kc = Counter(f['kind'] for f in families)
    A('- **反向**（不同标签同主干）：别名族 %d 个（同值别名 %d / 异值分叉 %d / '
      '口径分叉 %d / 序列 %d），候选别名族 %d 对。'
      % (len(families), kc.get('alias_name', 0), kc.get('alias_fork', 0),
         kc.get('caliber_fork', 0), kc.get('series_qualifier', 0),
         len(candidates)))
    A('- **主体前缀缺失**提示 %d 条。' % len(gaps))
    A('')
    A('## 2. 覆盖与判定口径')
    A('')
    A('| 项 | 值 |')
    A('|---|---|')
    A('| 扫描作品 | %d 件 |' % meta['n_works'])
    A('| 断言来源 | %s |' % meta['source'])
    A('| 抽到标签-值对 | %d 条 |' % meta['n_occurrences'])
    A('| 唯一 base 标签 | %d 个 |' % meta['n_base'])
    A('| 参与跨件比较的 base 组 | %d 个 |' % meta['n_groups'])
    A('| 唯一归一化主干 | %d 个 |' % meta['n_trunks'])
    A('| 别名族（含候选） | %d 个 |' % (len(families) + len(candidates)))
    A('| 数值容差 | %.1f%% |' % (meta['tolerance'] * 100))
    A('| 月-日识别窗口 | ±%d 天 |' % meta['date_window'])
    A('| 主干最短长度 | %d 字符 |' % meta['min_trunk_len'])
    A('| 候选别名相似度阈值 | %.2f |' % meta['alias_similarity'])
    A('')
    A('**归一口径共享**：目录遍历、base 归一、主体词典、主干归一全部在 '
      '`tools/label_norm.py`，包十三 / 包十六 / 本工具共用同一份，'
      '避免两个口径互相打架。')
    A('')
    A('## 3. 三档判定表（正向结论分类）')
    A('')
    A('| %s |' % ' | '.join(TIER_TABLE[0]))
    A('|---|---|---|---|---|')
    for row in TIER_TABLE[1:]:
        A('| %s |' % ' | '.join(row))
    A('')
    A('判定顺序：先看**快照日期**（跨 ≥2 个 → 档③），再看**主体前缀**'
      '（无日期且无主体 → 档②），其余 → 档①。')
    A('')
    A('## 4. 组级结论分布（正向）')
    A('')
    A('| 结论 | 组数 |')
    A('|---|---|')
    for k in [TIER1, TIER2, TIER3, 'mixed_snapshot', 'approx_match',
              'format_diff', 'intra_work_repeat', 'consistent']:
        if counts.get(k):
            A('| %s | %d |' % (VERDICT_CN[k], counts[k]))
    A('')
    A('## 5. 档① 真冲突·须裁定')
    A('')
    if not t1:
        A('无。')
    for i, g in enumerate(t1, 1):
        A('### 5.%d %s' % (i, g['base']))
        A('')
        A('- 出现：%d 次 / %d 件作品' % (g['n_occurrences'], g['n_files']))
        A('- 标签原文：%s' % ' ／ '.join('`%s`' % v for v in g['label_variants']))
        A('- 归一化主干：%s' % ' ／ '.join('`%s`' % v for v in g['trunks']))
        A('- 结论：%s' % g['conclusion'])
        A('')
        A('| 快照 | 值 | 作品 | 判定 |')
        A('|---|---|---|---|')
        for s in g['subgroups']:
            A('| %s | %s | %s | %s |' % (
                s['snapshot'],
                ' ／ '.join('`%s`' % v for v in s['values']),
                '<br>'.join('`%s`' % f for f in s['files']),
                s['detail']))
        A('')
    A('## 6. 档② 粒度不足·疑似合法差异（**不得直接报成真冲突**）')
    A('')
    if not t2:
        A('无。')
    for i, g in enumerate(t2, 1):
        A('### 6.%d %s' % (i, g['base']))
        A('')
        A('- 出现：%d 次 / %d 件作品' % (g['n_occurrences'], g['n_files']))
        A('- 标签原文：%s' % ' ／ '.join('`%s`' % v for v in g['label_variants']))
        A('- 归一化主干：%s' % ' ／ '.join('`%s`' % v for v in g['trunks']))
        A('- 作品主体：%s' % ('、'.join(g['work_subjects']) or '（未识别）'))
        A('- 结论：%s' % g['conclusion'])
        A('')
        A('| 快照 | 值 | 作品 | 判定 |')
        A('|---|---|---|---|')
        for s in g['subgroups']:
            A('| %s | %s | %s | %s |' % (
                s['snapshot'],
                ' ／ '.join('`%s`' % v for v in s['values']),
                '<br>'.join('`%s`' % f for f in s['files']),
                s['detail']))
        A('')
        A('**建议处置**（本单不自动改）：给标签补快照日期后缀，或补主体前缀；'
          '若两件作品分属不同公司，则须各加主体前缀。')
        A('')
    A('## 7. 档③ 合法差异·序列形态（仅留档）')
    A('')
    if not t3:
        A('无。')
    for g in t3:
        A('- **%s** — %d 个快照：%s'
          % (g['base'], len(g['subgroups']),
             '、'.join(s['snapshot'] for s in g['subgroups'])))
    A('')
    A('## 8. 反向检测 · 别名族清单（不同标签 / 同主干）')
    A('')
    A('主干归一规则：去日期 → 去括号限定语 → 去主体前缀 → 去版本口径修饰词 '
      '→ 去标点空白。每个参与标签都列出归一化主干与命中的规则。')
    A('')
    if not families:
        A('无。')
    for i, fam in enumerate(families, 1):
        kind_cn = {'alias_name': '别名', 'alias_fork': '分叉',
                   'caliber_fork': '口径分叉',
                   'series_qualifier': '序列'}.get(fam['kind'], fam['kind'])
        A('### 8.%d [%s] 主干 `%s`%s'
          % (i, kind_cn, fam['trunk'],
             ('　主体：`%s`' % fam['subject']) if fam['subject'] else '　主体：（无主体前缀）'))
        A('')
        A('- 参与标签：%s' % ' ／ '.join('`%s`' % v for v in fam['labels']))
        A('- 取值：%s' % ' ／ '.join('`%s`' % v for v in fam['values']))
        A('- 出现：%d 次 / %d 件作品' % (fam['n_occurrences'], fam['n_files']))
        A('- 判定：%s%s' % (VERDICT_CN[fam['verdict']],
                            ('　—— ' + fam['reason']) if fam.get('reason') else ''))
        A('')
        A('| 标签 | 值 | 快照 | 作品 | 归一化步骤 |')
        A('|---|---|---|---|---|')
        for o in fam['occurrences']:
            A('| `%s` | `%s` | %s | `%s` | %s |'
              % (o['label'], o['value'], o['snapshot'] or '（无日期）',
                 o['file'], ' / '.join(o['steps']) or '（无归一动作）'))
        A('')
    A('## 9. 反向检测 · 候选别名族（同值 + 主干近似，阈值 %.2f）'
      % meta['alias_similarity'])
    A('')
    if not candidates:
        A('无。')
    for i, c in enumerate(candidates, 1):
        A('%d. 主干 `%s` ↔ `%s`（相似度 %.3f，同值 `%s`）'
          % (i, c['trunk_a'], c['trunk_b'], c['similarity'], c['value']))
        A('   - 标签 A：%s' % ' ／ '.join('`%s`' % v for v in c['labels_a']))
        A('   - 标签 B：%s' % ' ／ '.join('`%s`' % v for v in c['labels_b']))
    A('')
    A('## 10. 标签缺主体前缀（提示，**本单不自动改任何作品**）')
    A('')
    if not gaps:
        A('无。')
    for i, g in enumerate(gaps, 1):
        A('### 10.%d %s' % (i, g['key']))
        A('')
        A('- 信号：%s' % g['note'])
        A('- 涉及标签：%s' % ' ／ '.join('`%s`' % v for v in g['labels']))
        A('- 涉及主体：%s' % '、'.join(g['subjects']))
        A('- 建议改法：%s'
          % (' ／ '.join('`%s`' % v for v in g['suggested_labels'])
             if g['suggested_labels'] else '（统一已有前缀写法）'))
        A('- 涉及作品：%d 件' % len(g['files']))
        A('')
    A('## 11. 输出文件')
    A('')
    A('- `%s` — 机器可读全量清单（正向组 + 反向族 + 候选 + 主体提示）'
      % os.path.basename(meta['path_json']))
    A('- `%s` — 正向组逐子组一行' % os.path.basename(meta['path_csv']))
    A('- `%s` — 别名族逐条出现一行' % os.path.basename(meta['path_alias_csv']))
    A('- `%s` — 别名族机器可读' % os.path.basename(meta['path_alias_json']))
    A('- `%s` — 本报告' % os.path.basename(path))
    A('')
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L))


# ---------------------------------------------------------------- selftest
def selftest():
    """纯函数自测：日期识别 / base 归一 / 值比较 / 主干归一 / 三档判定。不碰作品文件。"""
    ok, fail = 0, 0

    def chk(name, got, want):
        nonlocal ok, fail
        if got == want:
            ok += 1
        else:
            fail += 1
            print('  FAIL %s: got=%r want=%r' % (name, got, want))

    wd = datetime.date(2026, 11, 16)
    chk('paren-date', extract_dates('现货黄金收盘价（11-13）', wd, 60)[0], ['11-13'])
    chk('slash-date', extract_dates('费城半导体指数 · 11/05 单日跌幅', wd, 60)[0],
        ['11-05'])
    chk('inline-date', extract_dates('英伟达 11-13 收盘价', wd, 60)[0], ['11-13'])
    chk('full-date', extract_dates('Anthropic 现金及流动性（2026-09-30）', wd, 60)[0],
        ['2026-09-30'])
    chk('ver-dash', extract_dates('Ling-3.2-flash 上下文长度', wd, 60)[0], [])
    chk('ver-dot', extract_dates('CloudRobo-WM1.2 基准排名', wd, 60)[0], [])
    chk('no-date', extract_dates('全球 HBM 制造商数量', wd, 60)[0], [])
    chk('two-dates',
        extract_dates('纳斯达克综合指数本周累跌（11-16 至 11-20 收盘口径）', wd, 60)[0],
        ['11-16', '11-20'])
    chk('base-strip', norm_base(extract_dates('现货黄金收盘价（11-13）', wd, 60)[1]),
        '现货黄金收盘价')
    chk('base-inline', norm_base(extract_dates('英伟达 11-13 收盘价', wd, 60)[1]),
        '英伟达 收盘价')
    chk('base-caliber',
        norm_base(extract_dates('CME 12月会议加息25个基点概率（11-13口径）', wd, 60)[1]),
        'CME 12月会议加息25个基点概率（口径）')

    per = extract_dates('CME 至 2027 年 1 月累计加息50个基点概率（11-13口径）', wd, 60)
    chk('period-not-snapshot', per[0], ['11-13'])
    chk('period-in-base', norm_base(per[1]),
        'CME 至 2027 年 1 月累计加息50个基点概率（口径）')
    chk('nearest-date', nearest_date(['2027-01', '11-13'], wd), '11-13')

    def cls(vals, tol=0.005):
        return classify([{'value': v} for v in vals], tol)[0]

    chk('val-comma', cls(['3,894.52 美元/盎司', '3894.52 美元/盎司']), 'consistent')
    chk('val-suffix', cls(['78%', '78％']), 'consistent')
    chk('val-unit', cls(['1,080 亿美元', '1,080']), 'format_diff')
    chk('val-approx', cls(['约 9000 亿美元', '9,009 亿美元']), 'approx_match')
    chk('val-conflict', cls(['8,249 亿美元', '8,954 亿美元']), 'conflict')
    chk('val-same', cls(['78%', '78%']), 'consistent')
    chk('val-none-vs-num', cls(['不适用', '3.03 倍']), 'conflict')
    chk('kind-sign', classify([{'value': '-10.73%'}, {'value': '10.73%'}], 0.005)[0],
        'conflict')
    chk('kind-sign-det',
        conflict_kind([parse_value('-10.73%'), parse_value('10.73%')]), 'sign')
    chk('kind-unit-det',
        conflict_kind([parse_value('10,328.3 点'), parse_value('62.1%')]), 'unit')
    chk('kind-value-det',
        conflict_kind([parse_value('8,249 亿美元'), parse_value('8,954 亿美元')]),
        'value')

    # ---- 主干归一（包十七新增）
    tr = lambda s: normalize_trunk(s, datetime.date(2026, 11, 24), 60)['trunk']
    chk('trunk-hy4-official', tr('混元 Hy4正式版总参数'), 'hy4总参数')
    chk('trunk-hy4-selfmade1', tr('腾讯混元 Hy4 MoE 总参数（11-20 开源口径）'),
        'hy4总参数')
    chk('trunk-hy4-selfmade2', tr('混元 Hy4 总参数'), 'hy4总参数')
    chk('trunk-hy4-active-1', tr('腾讯混元 Hy4 激活参数（11-20 开源口径）'),
        'hy4激活参数')
    chk('trunk-hy4-active-2', tr('混元 Hy4 激活参数（49B 口径）'), 'hy4激活参数')
    chk('trunk-hy4-ctx-1', tr('腾讯混元 Hy4 上下文长度（11-20 开源口径）'),
        'hy4上下文长度')
    chk('trunk-hy4-ctx-2', tr('混元 Hy4 上下文长度（100 万 Token 口径）'),
        'hy4上下文长度')
    chk('trunk-hy4-flash-distinct', tr('Hy4 flash 总参数'), 'hy4flash总参数')
    chk('trunk-meta-vs-anthropic',
        tr('Meta 表外承诺合计上限'), tr('Anthropic 表外承诺合计上限'))
    chk('trunk-no-subject', tr('表外承诺合计上限'), '表外承诺合计上限')
    chk('trunk-index-kept', tr('纳斯达克综合指数本周累跌（11-16 至 11-20 收盘口径）'),
        '纳斯达克综合指数本周累跌')

    # ---- 值归一
    chk('value-key-1', value_key('770B'), value_key('770B'))
    chk('value-key-2', value_key('8,249 亿美元'), value_key('8249 亿美元'))
    chk('value-key-3', value_key('不适用'), value_key('不适用'))
    chk('value-key-4', value_key('约 9000 亿美元') == value_key('9000 亿美元'), False)

    # ---- 三档判定（包十七新增）
    def occ(label, value, snapshot='', has_date=False, has_subject=False,
            subject=''):
        return {'label': label, 'value': value, 'snapshot': snapshot,
                'has_date': has_date, 'has_subject': has_subject,
                'subject': subject}

    chk('tier1-same-day',
        adjudicate([occ('X', '1', '11-13', True), occ('X', '2', '11-13', True)])[0],
        TIER1)
    chk('tier2-no-date-no-subject',
        adjudicate([occ('X', '1'), occ('X', '2')])[0], TIER2)
    chk('tier1-no-date-with-subject',
        adjudicate([occ('X', '1', '', False, True),
                    occ('X', '2', '', False, True)])[0], TIER1)
    chk('tier3-multi-snapshot',
        adjudicate([occ('X', '1', '11-13', True), occ('X', '2', '11-17', True)])[0],
        TIER3)

    print('selftest: %d passed, %d failed' % (ok, fail))
    return 0 if fail == 0 else 1


# ---------------------------------------------------------------- list-labels
def list_labels(args):
    """打印全库既有指标标签原文（每行一条，去重、UTF-8、不截断）。

    为什么要有这个参数（2026-12-05 技枢运维单）：
      AGENTS.md 规则16 写明「派单前必跑 `claim_label_consistency.py --list-labels`
      并逐条比对；命中同义族逐字抄既有原文，零命中才可新建」，
      但该参数**从未实现** —— argparse 直接报
      `unrecognized arguments: --list-labels` 并退出 1，
      闸门2 的标签预检只能退回人工 grep（11-26 / 11-29 两份交付报告都实测记录了
      这个报错，见 works/2026-11-29/notes/2026-11-29-hbm-supplier-reshape-交付报告.md §7.4）。

    口径：
      · 复用 `scan()` —— 与一致性校验**同一套归一**（label_norm.py），
        不另写一套标签提取逻辑，避免两套口径互相打架。
      · 输出**原文**（label 字段，未做 base/trunk 归一）——
        预检要逐字抄的就是原文，不是归一后的残干。
      · 每行一条、去重、排序 —— 与 notes/476-label-universe.txt 的既有格式一致。
      · stdout 输出，UTF-8，不截断；退出码 0（空库也返回 0）。
      · 不写任何输出文件，不碰 enrich.json / manifest.json / index.html。
    """
    try:
        occ = scan(args.works_root, args.source, args.date_window)
    except Exception as exc:                      # 工具自身错误 -> 1
        print('错误：扫描失败 %s' % exc, file=sys.stderr)
        return 1
    labels = sorted({o['label'] for o in occ if o.get('label')})
    out = sys.stdout
    try:
        for lab in labels:
            out.write(lab + '\n')
        out.flush()
    except BrokenPipeError:
        # 下游管道提前关闭（`| head -50`）→ 吞掉 SIGPIPE 噪声，
        # 否则解释器退出时再抛一次「Exception ignored」，退出码变 1，
        # 验收命令 `... --list-labels | head -50` 就会误判为失败。
        try:
            devnull = os.open(os.devnull, os.O_WRONLY)
            os.dup2(devnull, sys.stdout.fileno())
        except OSError:
            pass
    return 0


# ---------------------------------------------------------------- main
def main(argv=None):
    ap = argparse.ArgumentParser(
        description='标签一致性双向校验器（规则15 ④ 机器化 ＋ 包十七反向检测）')
    ap.add_argument('--works-root', default=DEFAULT_WORKS,
                    help='作品根目录（默认 %s）' % DEFAULT_WORKS)
    ap.add_argument('--source', choices=['metric', 'claims', 'both'],
                    default=None,
                    help='断言来源：metric=.metric-label DOM（默认）；'
                         'claims=<script id="claims">；both=两者并集。'
                         '注：--list-labels 默认取 both（标签预检要看到全库口径）')
    ap.add_argument('--out-dir', default=None,
                    help='输出目录（默认 <showcase>/works/<今天>/notes）')
    ap.add_argument('--format', choices=['json', 'csv', 'md', 'all'],
                    default='all')
    ap.add_argument('--tolerance', type=float, default=0.005,
                    help='数值相对容差（默认 0.005 = 0.5%%）')
    ap.add_argument('--date-window', type=int, default=60,
                    help='月-日与作品日期最大间隔天数（默认 60）')
    ap.add_argument('--min-trunk-len', type=int, default=4,
                    help='主干最短字符数，短于此不参与别名族判定（默认 4）')
    ap.add_argument('--alias-similarity', type=float, default=0.86,
                    help='候选别名族的主干相似度阈值（默认 0.86）')
    ap.add_argument('--suffix', default='', help='输出文件名后缀')
    ap.add_argument('--prefix', default='',
                    help='输出文件名前缀（默认空；包十三首轮文件用日期前缀，'
                         '本扩展默认不覆盖首轮产物）')
    ap.add_argument('--stamp', default=None,
                    help='输出目录日期戳（默认 Asia/Shanghai 今日）')
    ap.add_argument('--appendix', default=None,
                    help='把该 Markdown 文件原样追加到报告末尾（交付边界/执行记录用）')
    ap.add_argument('--gate', action='store_true',
                    help='档① 真冲突存在时退出码 1（默认关：本单只出清单）')
    ap.add_argument('--selftest', action='store_true', help='跑内置自测')
    ap.add_argument('--list-labels', action='store_true',
                    help='只输出全库既有指标标签原文（每行一条，去重、UTF-8、不截断），'
                         '不做一致性判定；供派单前的标签预检比对用')
    ap.add_argument('--quiet', action='store_true')
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()

    # --source 未显式指定时的默认：--list-labels 取 both（预检要看到全库口径），
    # 其余模式保持 metric（原行为不变）。
    if args.source is None:
        args.source = 'both' if args.list_labels else 'metric'

    if not os.path.isdir(args.works_root):
        print('错误：作品根目录不存在 %s' % args.works_root, file=sys.stderr)
        return 2
    if not 0 < args.alias_similarity <= 1:
        print('错误：--alias-similarity 须在 (0,1] 区间', file=sys.stderr)
        return 2

    if args.list_labels:
        return list_labels(args)

    stamp = args.stamp or today_local().isoformat()
    if not re.match(r'^\d{4}-\d{2}-\d{2}$', stamp):
        print('错误：--stamp 须为 YYYY-MM-DD，收到 %r' % stamp, file=sys.stderr)
        return 2
    out_dir = args.out_dir or os.path.join(SHOWCASE, 'works', stamp, 'notes')
    os.makedirs(out_dir, exist_ok=True)

    try:
        occ = scan(args.works_root, args.source, args.date_window)
        groups = group_and_judge(occ, args.tolerance)
        families = find_alias_families(occ, args.min_trunk_len)
        candidates = find_alias_candidates(occ, args.min_trunk_len,
                                           args.alias_similarity)
        gaps = find_subject_gaps(occ, args.min_trunk_len)
    except Exception as exc:                      # 工具自身错误 -> 1
        print('错误：扫描失败 %s' % exc, file=sys.stderr)
        return 1

    t1 = [g for g in groups if g['verdict'] == TIER1]
    t2 = [g for g in groups if g['verdict'] == TIER2]
    t3 = [g for g in groups if g['verdict'] == TIER3]

    pfx = args.prefix
    stem = pfx + 'label-consistency-双向'
    pj = os.path.join(out_dir, stem + '清单.json')
    pc = os.path.join(out_dir, stem + '清单.csv')
    pm = os.path.join(out_dir, pfx + 'label-consistency-双向扩展报告.md')
    pa_csv = os.path.join(out_dir, pfx + 'label-consistency-别名族清单.csv')
    pa_json = os.path.join(out_dir, pfx + 'label-consistency-别名族清单.json')

    meta = {
        'generated_at': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'tool': 'tools/claim_label_consistency.py',
        'version': '包十三 + 包十七（双向扩展版）',
        'works_root': os.path.abspath(args.works_root),
        'source': args.source,
        'tolerance': args.tolerance,
        'date_window': args.date_window,
        'min_trunk_len': args.min_trunk_len,
        'alias_similarity': args.alias_similarity,
        'n_works': len(iter_works(args.works_root)),
        'n_occurrences': len(occ),
        'n_base': len({o['base'] for o in occ}),
        'n_trunks': len({o['trunk'] for o in occ}),
        'n_groups': len(groups),
        'n_tier1': len(t1), 'n_tier2': len(t2), 'n_tier3': len(t3),
        'n_alias_families': len(families),
        'n_alias_candidates': len(candidates),
        'n_subject_gaps': len(gaps),
        'path_json': pj, 'path_csv': pc, 'path_md': pm,
        'path_alias_csv': pa_csv, 'path_alias_json': pa_json,
    }

    if args.format in ('json', 'all'):
        write_json(pj, {'meta': meta, 'groups': groups,
                         'alias_families': families,
                         'alias_candidates': candidates,
                         'subject_gaps': gaps,
                         'occurrences': occ})
    if args.format in ('csv', 'all'):
        write_csv(pc, groups)
        write_alias_csv(pa_csv, families)
        write_json(pa_json, {'meta': meta, 'alias_families': families,
                             'alias_candidates': candidates,
                             'subject_gaps': gaps})
    if args.format in ('md', 'all'):
        write_md(pm, meta, groups, families, candidates, gaps)
        if args.appendix:
            if not os.path.isfile(args.appendix):
                print('错误：--appendix 文件不存在 %s' % args.appendix,
                      file=sys.stderr)
                return 2
            with open(args.appendix, encoding='utf-8') as f:
                extra = f.read()
            with open(pm, 'a', encoding='utf-8') as f:
                f.write('\n' + extra.rstrip() + '\n')

    if not args.quiet:
        print('标签一致性双向校验（包十三 + 包十七）')
        print('  作品 %d 件 / 标签-值 %d 条 / base 标签 %d 个 / 主干 %d 个'
              % (meta['n_works'], meta['n_occurrences'],
                 meta['n_base'], meta['n_trunks']))
        print('  正向：档① %d 组 · 档② %d 组 · 档③ %d 组'
              % (len(t1), len(t2), len(t3)))
        kc = Counter(f['kind'] for f in families)
        print('  反向：别名族 %d 个 · 候选 %d 对'
              % (len(families), len(candidates)))
        for k in ['alias_name', 'alias_fork', 'caliber_fork', 'series_qualifier']:
            if kc.get(k):
                print('      %-28s %d' % (VERDICT_CN[k], kc[k]))
        print('  主体前缀缺失提示 %d 条' % len(gaps))
        c = Counter(g['verdict'] for g in groups)
        for k in [TIER1, TIER2, TIER3, 'mixed_snapshot', 'approx_match',
                  'format_diff', 'intra_work_repeat', 'consistent']:
            if c.get(k):
                print('    %-28s %d' % (VERDICT_CN[k], c[k]))
        for p in (pj, pc, pa_csv, pa_json, pm):
            if os.path.exists(p):
                print('  -> %s' % p)

    if args.gate and t1:
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
