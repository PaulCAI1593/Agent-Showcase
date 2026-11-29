#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_semantic_vocab.py —— 规则15 封闭语义词汇表检查器（包十八）

判定依据（唯一真源，不自造规则）
--------------------------------
`docs/OPERATIONS.md:357-358`：

    封闭语义词汇表只约束承载数据的语义块（不要自创 class 名）：
      .metrics > .metric > (.metric-value/.metric-label/.metric-source)、
      .verdict、.timeline > .timeline-item、.evidence > .evidence-item

`docs/OPERATIONS.md:421`：禁止给**研究类**作品自创统计块 class 名。
`docs/OPERATIONS.md` 新作品一节：创意类不套模板、形式完全自由。

定级口径（自上而下，先命中先定级）
----------------------------------
  1. closed_core      封闭核心类 —— OPERATIONS.md 明列的 10 个 class
  2. template_derived 官方模板 templates/work.html 自带、但不在核心 10 类里
                      （evidence-quote / timeline-date / verdict-band …）。
                      **不算自创**：把官方模板自己的 class 判成自创＝假警报。
  3. decorative       白名单装饰 / 局部样式类，逐条附理由，见 DEFAULT_WHITELIST
  4. family_derived   封闭族派生：`<核心类><分隔符><纯字母词组>`，
                      如 timeline-title / metric-tile-value。
                      **不算自创**。后缀含数字的不算（metric-label2 是拼写变体）。
  5. custom_p0        自创统计块 class · 高置信：类名含统计块词，
                      且该元素（或其后代）确实渲染一个数值
  6. custom_p1        自创统计块 class · 中置信：类名含统计块词但元素未见数值；
                      或封闭族被改名（X-metrics / X-timeline 这类）
  7. neutral          其余 class，与统计块无关

  P0/P1 分档理由：规则15 罚的是「自创 class 名」，所以**类名**是主证据，
  **数值渲染**是佐证。只看类名会把布局类误伤；只看数值会漏掉拼写变体。
  故两者都要，并分档：P0 直接可改，P1 需人工一眼确认。

硬约束
------
  * **只读**：不写任何作品文件，不改 enrich.json / manifest.json / index.html。
  * **不接闸门**：本工具**没有**被 build_manifest.py --check 或 claim_gate.py
    调用；--gate 只是本工具自己的可选退出码开关，默认关。
  * **新作品达标、老作品只记录**：达标线以作品日期切（默认 2026-11-26），
    线前作品只记分、不阻断。
  * **口径唯一真源**：目录遍历等复用 tools/label_norm.py，不复制粘贴。

退出码
------
  0 = 扫描完成（**发现待整改项不算失败**）
  1 = 工具自身错误
  2 = 参数错误
  3 = 仅在显式 --gate 且达标线内确有自创统计块 class 时返回

用法
----
  python3 tools/check_semantic_vocab.py
  python3 tools/check_semantic_vocab.py --json out.json
  python3 tools/check_semantic_vocab.py --since 2026-11-26 --gate
  python3 tools/check_semantic_vocab.py --whitelist-file my-whitelist.json
  python3 tools/check_semantic_vocab.py --selftest
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import label_norm as ln          # noqa: E402  —— 口径唯一真源，禁复制

DEFAULT_WORKS = ln.DEFAULT_WORKS
SHOWCASE = ln.SHOWCASE

TOOL_NAME = 'tools/check_semantic_vocab.py'
TOOL_VERSION = '包十八'

# ---------------------------------------------------------------- 封闭集
# 1. 封闭核心类：OPERATIONS.md:357-358 明列的 10 个
CLOSED_CORE = (
    'metrics', 'metric', 'metric-value', 'metric-label', 'metric-source',
    'verdict', 'timeline', 'timeline-item', 'evidence', 'evidence-item',
)
CLOSED_CORE_SET = set(CLOSED_CORE)

# 2. 模板派生类：templates/work.html 自己在用，但不在核心 10 类里
TEMPLATE_DERIVED = (
    'evidence-quote', 'evidence-source',
    'timeline-date', 'timeline-detail', 'timeline-title',
    'verdict-band', 'verdict-note',
)
TEMPLATE_DERIVED_SET = set(TEMPLATE_DERIVED)

# 3. 统计块词表
#    STRONG_STEMS：类名直接宣称「这是一个统计块」的词。
#                  命中即判统计块类（stat / metric / kpi / num / value …）。
#    STRONG_WORDS：复合词里的数据词（price / change / growth …），
#                  只有与其它段组合时才当统计块，单独出现需元素渲染数值。
STRONG_STEMS = {
    'stat', 'stats', 'statistic', 'statistics',
    'metric', 'metrics',
    'kpi', 'kpis',
    'num', 'nums', 'number', 'numbers',
    'value', 'values',
    'count', 'cnt',
    'total', 'totals', 'sum',
    'amount', 'amt',
    'score', 'scorecard',
    'readout', 'delta',
    'pct', 'percent', 'percentage', 'rate', 'ratio',
    'digit', 'digits', 'headline', 'big',
}
STRONG_WORDS = {
    'value', 'num', 'number', 'count', 'cnt', 'total', 'sum',
    'amount', 'amt', 'score', 'rate', 'pct', 'percent', 'ratio',
    'delta', 'change', 'price', 'growth', 'gain', 'loss',
    'stat', 'stats', 'metric', 'metrics', 'kpi', 'snapshot',
    'readout', 'ticker', 'insight', 'impact', 'headline',
    'index', 'volume', 'revenue', 'profit',
}
# 图表 / 装饰 / 配色词：出现在复合类名里说明这是「图的零件」或配色修饰，
# 不是统计块本身。首段是强统计块词时不管它（stat-grid 仍是统计块）。
CHROME_SEGMENTS = {
    'chart', 'graph', 'bar', 'fill', 'track', 'line', 'path', 'area',
    'dot', 'marker', 'axis', 'legend', 'tooltip',
    'wrap', 'wrapper', 'inner', 'body', 'foot',
    'tag', 'label', 'caption', 'icon', 'arrow', 'controls', 'slider',
    'text', 'quote',
    'orange', 'red', 'green', 'blue', 'gold', 'purple', 'gray', 'grey',
    'yellow', 'pink', 'cyan', 'teal', 'white', 'black',
    'dark', 'light', 'calm', 'warn', 'hot', 'cold', 'muted', 'dim',
    'soft', 'plain', 'simple', 'fancy', 'story',
    'year', 'close', 'day', 'focus', 'cut', 'seal', 'night', 'edge', 'extra',
}

# 表格数值列 / 行 / 对齐用的短名（白名单按标签生效，见 DEFAULT_WHITELIST）
TABLE_DATA_NAMES = {
    'num', 'n', 'v', 'rv', 'amt', 'amount', 'price', 'pct', 'rate',
    'delta', 'value', 'number', 'count', 'cnt', 'total', 'sum', 'score',
    'change', 'growth', 'percent', 'fig', 'figure', 'td', 'col',
    'right', 'center', 'arrow', 'up', 'down',
}

# 4. 白名单：显式排除的纯装饰 / 局部样式 class，逐条附理由
#    kind = exact（前缀全等） / prefix（前缀匹配） / tagscoped（限标签）
WHITELIST_RULES = [
    # ---- 派单（包十六第 2 条）点名必须不得误伤的装饰类
    {'kind': 'exact', 'name': 'tag', 'reason': '派单指定装饰类：分类标签，承载文字不承载数据'},
    {'kind': 'exact', 'name': 'badge', 'reason': '派单指定装饰类：角标，承载文字不承载数据'},
    {'kind': 'exact', 'name': 'fig', 'reason': '派单指定装饰类：图注容器'},
    {'kind': 'exact', 'name': 'label', 'reason': '派单指定装饰类：通用表单/图注标签'},
    {'kind': 'exact', 'name': 'hint', 'reason': '派单指定装饰类：提示文字'},
    {'kind': 'exact', 'name': 'caption', 'reason': '派单指定装饰类：图说'},
    {'kind': 'exact', 'name': 'preset', 'reason': '派单指定装饰类：预设展示位'},
    # ---- 官方模板 templates/work.html 里的非语义 class
    {'kind': 'exact', 'name': 'colophon', 'reason': '官方模板自带版式类'},
    {'kind': 'exact', 'name': 'lede', 'reason': '官方模板自带版式类：导语'},
    {'kind': 'exact', 'name': 'masthead', 'reason': '官方模板自带版式类：报头'},
    {'kind': 'exact', 'name': 'mast-grid', 'reason': '官方模板自带版式类：报头栅格'},
    {'kind': 'exact', 'name': 'mast-meta', 'reason': '官方模板自带版式类：报头元信息'},
    {'kind': 'exact', 'name': 'shell', 'reason': '官方模板自带版式类：外框'},
    {'kind': 'exact', 'name': 'standfirst', 'reason': '官方模板自带版式类：引题'},
    # ---- 展厅既有交付报告（2026-11-26-484 交付报告:91）已明文归为
    #      「装饰与局部样式类」的名字，沿用同一口径
    {'kind': 'exact', 'name': 'toc', 'reason': '既有交付报告归为装饰类：目录'},
    {'kind': 'exact', 'name': 'note', 'reason': '既有交付报告归为装饰类：注释块'},
    {'kind': 'exact', 'name': 'ask', 'reason': '既有交付报告归为装饰类：提问块'},
    {'kind': 'exact', 'name': 'answer', 'reason': '既有交付报告归为装饰类：回答块'},
    {'kind': 'exact', 'name': 'figure', 'reason': '既有交付报告归为装饰类：图容器'},
    {'kind': 'exact', 'name': 'figure-scroll', 'reason': '既有交付报告归为装饰类：横向滚动容器'},
    {'kind': 'exact', 'name': 'chart', 'reason': '既有交付报告归为装饰类：图表容器'},
    {'kind': 'exact', 'name': 'fig-cap', 'reason': '既有交付报告归为装饰类：图说'},
    {'kind': 'exact', 'name': 'table-wrap', 'reason': '既有交付报告归为装饰类：表格滚动容器'},
    {'kind': 'exact', 'name': 'up', 'reason': '既有交付报告归为装饰类：涨跌方向修饰'},
    {'kind': 'exact', 'name': 'down', 'reason': '既有交付报告归为装饰类：涨跌方向修饰'},
    {'kind': 'exact', 'name': 'long', 'reason': '既有交付报告归为装饰类：长文修饰'},
    {'kind': 'exact', 'name': 'src', 'reason': '既有交付报告归为装饰类：出处行'},
    {'kind': 'exact', 'name': 'sub', 'reason': '既有交付报告归为装饰类：次级文字'},
    {'kind': 'exact', 'name': 'd', 'reason': '既有交付报告归为装饰类：通用差值修饰'},
    # ---- 表格里的数值列 / 行：局部样式，不是语义块
    {'kind': 'tagscoped', 'name': 'num', 'tags': ('td', 'th'),
     'reason': '限表格单元格：数值列右对齐（既有交付报告归为局部样式类）；'
               '用在 div/span/p 上仍按统计块判'},
    {'kind': 'tagscoped', 'name': 'amt', 'tags': ('td', 'th'),
     'reason': '限表格单元格：金额列对齐（既有交付报告归为局部样式类）；'
               '用在 div/span/p 上仍按统计块判'},
    {'kind': 'tablecell', 'reason': '限表格单元格：数值列/行的局部样式类，'
                                    '表格不是封闭语义块（.metrics/.verdict/…）'},
    # ---- 站点注入的 chrome，不是作品自带的语义块
    {'kind': 'prefix', 'name': 'sb-', 'reason': '展厅注入的返回链/状态条前缀（站点 chrome）'},
    {'kind': 'prefix', 'name': 'showcase-', 'reason': '展厅注入的返回链前缀（站点 chrome）'},
]

# 5. 达标线：作品日期 >= 该日期即「新作品」
DEFAULT_CUTOFF = '2026-11-26'

# ---------------------------------------------------------------- 数值识别
_YMD = re.compile(r'\d{4}\s*[-/]\s*\d{1,2}\s*[-/]\s*\d{1,2}')
_YM = re.compile(r'\d{4}\s*[-/]\s*\d{1,2}')
_MD_CN = re.compile(r'\d{1,2}\s*月\s*\d{1,2}\s*日')
_YEAR_CN = re.compile(r'\d{4}\s*年')
_YEAR = re.compile(r'(?<![\d.])(?:19|20)\d{2}(?![\d.])')
_VALUE_HEAD = re.compile(r'^[\s\-+~≈↑↓▲▼•·|]*[$¥€£₩]?\d')


def strip_dates(text):
    """剥掉日期/年份，剩下的数字才算「数据载荷」。"""
    s = _YMD.sub(' ', text or '')
    s = _YM.sub(' ', s)
    s = _MD_CN.sub(' ', s)
    s = _YEAR_CN.sub(' ', s)
    s = _YEAR.sub(' ', s)
    return s


def is_value_like(text):
    """这段文字本身是不是一个「数值」。

    判据三条同时成立：
      1. 剥掉日期后**以数字或货币符号开头**（排除「2026 年全球 AI…」这类句子）；
      2. 含数字；
      3. 汉字/字母（非数值成分）不超过 12 个（排除长句）。
    「44% YoY」「340 万块申请」「$83.90 → $77.50」判真；
    「已公开评论129」「Agent即基础设施」判假。
    """
    s = strip_dates(text).strip()
    if not s or len(s) > 60:
        return False
    if not _VALUE_HEAD.match(s):
        return False
    if not any(ch.isdigit() for ch in s):
        return False
    words = sum(1 for ch in s if '\u4e00' <= ch <= '\u9fa5' or ch.isalpha())
    return words <= 12


# ---------------------------------------------------------------- 轻量 DOM
VOID_TAGS = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
             'link', 'meta', 'param', 'source', 'track', 'wbr',
             'basefont', 'frame', 'isindex'}
# SVG 内部节点：图表渲染细节，不是 DOM 语义块
SVG_TAGS = {'svg', 'g', 'path', 'rect', 'circle', 'ellipse', 'line',
            'polyline', 'polygon', 'text', 'tspan', 'defs', 'use',
            'marker', 'symbol', 'lineargradient', 'radialgradient'}


class _Node:
    __slots__ = ('tag', 'cls', 'children', 'text', 'has_value')

    def __init__(self, tag, cls):
        self.tag = tag
        self.cls = cls
        self.children = []
        self.text = ''
        self.has_value = False


class _DomBuilder(HTMLParser):
    """建一棵最小 DOM 树。容忍手写 HTML 的标签未闭合。"""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = _Node('#root', '')
        self.stack = [self.root]
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        node = _Node(tag, a.get('class') or '')
        self.stack[-1].children.append(node)
        if tag in ('script', 'style'):
            self.skip += 1
        if tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID_TAGS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag in ('script', 'style') and self.skip > 0:
            self.skip -= 1
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        if self.skip:
            return
        if self.stack:
            self.stack[-1].text += data


def mark_values(root):
    """后序遍历：给每个节点标记「自身或后代是否渲染了一个数值」。

    SVG 子树不参与标记 —— 图表里的坐标轴刻度不是统计块。
    """
    def walk(node):
        own = is_value_like(node.text)
        child_has = False
        for ch in node.children:
            if ch.tag in SVG_TAGS:
                continue
            if walk(ch):
                child_has = True
        node.has_value = own or child_has
        return node.has_value
    for ch in root.children:
        walk(ch)


def iter_class_nodes(root):
    """深度优先遍历所有带 class 属性的元素（跳过 SVG 内部）。"""
    stack = [root]
    while stack:
        n = stack.pop()
        if n.cls and n.tag not in SVG_TAGS:
            yield n
        stack.extend(reversed(n.children))


# ---------------------------------------------------------------- 分类
_SEP = re.compile(r'[-_]')
_FAMILY_SUFFIX = re.compile(r'[a-z]+([-_]+[a-z]+)*')


def segments(token):
    return [s for s in _SEP.split(token) if s]


def is_family_derived(token):
    """封闭族派生：`<核心类><分隔符><纯字母词组>`，后缀不得含数字。

    `timeline-title` ✔（族内，合规）；`metric--calm` ✔（核心类的状态修饰）；
    `metric-label2` ✘（后缀带数字，是拼写变体，按自创判）。
    """
    for core in CLOSED_CORE_SET:
        for sep in ('-', '_'):
            if token.startswith(core + sep):
                suffix = token[len(core) + 1:].lstrip('-_')
                if suffix and _FAMILY_SUFFIX.fullmatch(suffix):
                    return core
    return ''


def closed_family_renamed(token):
    """封闭族被改名：`<任意词>-<核心类>`，如 X-metrics / X-timeline。

    这类 class 语义上就是 .metrics / .timeline，但没沿用封闭词汇表 → 自创。
    """
    segs = segments(token)
    if len(segs) < 2:
        return ''
    if segs[-1] in CLOSED_CORE_SET:
        return segs[-1]
    return ''


def stat_class_test(token):
    """类名是否宣称「这是一个统计块」。

    -> (命中方式 or '', 说明)
    命中方式 ∈ strong（命中强统计块词）/ compound（复合词里的数据词）/
                single（单个数据词）
    """
    segs = segments(token)
    if not segs:
        return '', ''
    head = segs[0]
    if head in STRONG_STEMS:
        return 'strong', '类名首段是统计块词「%s」' % head
    if any(s in CHROME_SEGMENTS for s in segs):
        return '', ''
    for s in segs:
        if s in STRONG_STEMS:
            return 'strong', '类名含统计块词「%s」' % s
    if len(segs) >= 2:
        for s in segs:
            if s in STRONG_WORDS:
                return 'compound', '类名含数据词「%s」' % s
        return '', ''
    for s in segs:
        if s in STRONG_WORDS:
            return 'single', '类名是数据词「%s」' % s
    return '', ''


def whitelist_hit(token, tag, rules):
    """白名单命中判定。-> (命中规则 or None, 理由 or '')"""
    segs = segments(token)
    for rule in rules:
        kind = rule.get('kind')
        name = rule.get('name', '')
        if kind == 'exact':
            if token == name:
                return rule, rule.get('reason', '')
        elif kind == 'prefix':
            if token.startswith(name):
                return rule, rule.get('reason', '')
        elif kind == 'tagscoped':
            if tag in tuple(rule.get('tags', ())) and (
                    token == name or token.startswith(name + '-')):
                return rule, rule.get('reason', '')
        elif kind == 'tablecell':
            if tag in ('td', 'th', 'tr') and any(s in TABLE_DATA_NAMES for s in segs):
                return rule, rule.get('reason', '')
    return None, ''


def classify_token(token, tag, has_value, rules, own_value=None):
    """给单个 class token 定级。

    参数
      has_value  该元素或其后代是否渲染了一个数值（子树口径）
      own_value  该元素**自身**的文本是否就是一个数值（自身口径）；
                 为 None 时退化为 has_value

    -> (等级, 说明)
    等级 ∈ closed_core / template_derived / family_derived / decorative /
             custom_p0 / custom_p1 / neutral
    """
    if own_value is None:
        own_value = has_value
    if token in CLOSED_CORE_SET:
        return 'closed_core', '封闭核心类（OPERATIONS.md:357）'
    if token in TEMPLATE_DERIVED_SET:
        return 'template_derived', '官方模板 templates/work.html 在用，非自创'
    rule, reason = whitelist_hit(token, tag, rules)
    if rule is not None:
        return 'decorative', reason
    core = is_family_derived(token)
    if core:
        return 'family_derived', '封闭族派生（%s + 后缀），合规' % core
    renamed = closed_family_renamed(token)
    if renamed:
        return 'custom_p1', '封闭族被改名（应为 .%s），未沿用封闭词汇表' % renamed
    way, why = stat_class_test(token)
    if not way:
        return 'neutral', '非统计块类名'
    if way == 'single' and not own_value:
        # 单个数据词（price / change / ticker …）：只有元素自身渲染数值才算
        return 'neutral', '数据词但元素自身不是数值，按非统计块处理'
    multi = len(segments(token)) >= 2
    if own_value or (multi and has_value):
        return 'custom_p0', '%s，且元素渲染了数值' % why
    return 'custom_p1', '%s，但该元素未见数值载荷（仅记录，待人工确认）' % why


# ---------------------------------------------------------------- 扫描
def scan_work(path, rules):
    """扫一件作品 -> 元素级记录列表。"""
    try:
        with open(path, encoding='utf-8', errors='ignore') as fh:
            src = fh.read()
    except OSError:
        return [], 0
    parser = _DomBuilder()
    try:
        parser.feed(src)
        parser.close()
    except Exception:
        pass
    mark_values(parser.root)
    records = []
    for node in iter_class_nodes(parser.root):
        tokens = node.cls.split()
        if not tokens:
            continue
        own = re.sub(r'\s+', ' ', node.text).strip()
        own_value = is_value_like(own)
        # 同一元素上若已带封闭语义类，则其余 class 一律视为该类的样式修饰，
        # 不自创语义（实测：`metric-value num` 的 num 是修饰，不是新语义块）
        anchor = ''
        for t in tokens:
            if t in CLOSED_CORE_SET or t in TEMPLATE_DERIVED_SET or is_family_derived(t):
                anchor = t
                break
        for token in tokens:
            if anchor and token != anchor and token not in CLOSED_CORE_SET \
                    and token not in TEMPLATE_DERIVED_SET \
                    and not is_family_derived(token):
                level = 'decorative'
                reason = '封闭语义块 .%s 的样式修饰，不自创语义' % anchor
            else:
                level, reason = classify_token(token, node.tag, node.has_value,
                                               rules, own_value)
            records.append({
                'token': token,
                'tag': node.tag,
                'level': level,
                'reason': reason,
                'has_value': node.has_value,
                'own_text': own[:120],
            })
    return records, len(src)


def scan_works(works_root, rules):
    """扫全馆 -> 每件作品的统计结果。"""
    works = []
    for rel, work_date, path in ln.iter_works(works_root):
        records, size = scan_work(path, rules)
        buckets = {k: Counter() for k in
                   ('closed_core', 'template_derived', 'family_derived',
                    'custom_p0', 'custom_p1', 'decorative', 'neutral')}
        elem_count = Counter()
        for rec in records:
            buckets[rec['level']][rec['token']] += 1
            elem_count[rec['level']] += 1
        samples = {}
        for rec in records:
            if rec['level'] in ('custom_p0', 'custom_p1'):
                tok = rec['token']
                if tok not in samples and rec['own_text']:
                    samples[tok] = rec['own_text']
        closed_n = elem_count['closed_core']
        tmpl_n = elem_count['template_derived']
        family_n = elem_count['family_derived']
        p0_n = elem_count['custom_p0']
        p1_n = elem_count['custom_p1']
        data_blocks = closed_n + tmpl_n + family_n + p0_n + p1_n
        works.append({
            'rel_path': rel,
            'work_date': work_date.isoformat(),
            'type': rel.split('/')[1] if '/' in rel else '',
            'slug': os.path.basename(rel)[:-5],
            'bytes': size,
            'closed_core_classes': dict(buckets['closed_core']),
            'template_derived_classes': dict(buckets['template_derived']),
            'family_derived_classes': dict(buckets['family_derived']),
            'custom_stat_p0': dict(buckets['custom_p0']),
            'custom_stat_p1': dict(buckets['custom_p1']),
            'decorative_classes': dict(buckets['decorative']),
            'closed_block_elements': closed_n,
            'template_block_elements': tmpl_n,
            'family_block_elements': family_n,
            'custom_p0_elements': p0_n,
            'custom_p1_elements': p1_n,
            'data_block_elements': data_blocks,
            'hit_closed': closed_n > 0,
            'has_metric_label': 'metric-label' in buckets['closed_core'],
            'coverage_strict': round(closed_n / data_blocks, 4) if data_blocks else 0.0,
            'coverage_sanctioned': round((closed_n + tmpl_n) / data_blocks, 4) if data_blocks else 0.0,
            'custom_p0_count': len(buckets['custom_p0']),
            'custom_p1_count': len(buckets['custom_p1']),
            'custom_samples': samples,
        })
    return works


# ---------------------------------------------------------------- 汇总
def build_distribution(works):
    """全馆 class token 分布（按作品计 + 按元素计）。"""
    tok_works = defaultdict(set)
    tok_elems = Counter()
    tok_level = {}
    fields = (('closed_core_classes', 'closed_core'),
              ('template_derived_classes', 'template_derived'),
              ('family_derived_classes', 'family_derived'),
              ('custom_stat_p0', 'custom_p0'),
              ('custom_stat_p1', 'custom_p1'),
              ('decorative_classes', 'decorative'))
    for w in works:
        for field, level in fields:
            for tok, n in w[field].items():
                tok_works[tok].add(w['rel_path'])
                tok_elems[tok] += n
                tok_level.setdefault(tok, level)
    rows = [{'class': tok, 'works': len(tok_works[tok]),
             'elements': tok_elems[tok], 'level': tok_level[tok]}
            for tok in tok_works]
    rows.sort(key=lambda r: (-r['works'], -r['elements'], r['class']))
    return rows


def build_custom_list(works):
    """自创统计块 class 清单，附判定依据与样例。

    定级是**全局的**：同一 class 在某件作品里渲染数值、在另一件里没有，
    取**较严的一档**（P0）。否则同一 class 会同时出现在 P0 与 P1，
    清单里出现重复项，统计口径也对不上。
    """
    agg = {}
    for w in works:
        for tier, field in (('P0', 'custom_stat_p0'), ('P1', 'custom_stat_p1')):
            for tok, n in w[field].items():
                item = agg.setdefault(tok, {
                    'class': tok, 'tier': 'P1', 'elements': 0,
                    'works': [], 'reason': '', 'stem': '', 'sample': '',
                    'tiers_seen': set(),
                })
                item['tiers_seen'].add(tier)
                item['elements'] += n
                item['works'].append(w['rel_path'])
                if not item['sample']:
                    item['sample'] = (w.get('custom_samples', {}) or {}).get(tok, '')
    for item in agg.values():
        item['tier'] = 'P0' if 'P0' in item['tiers_seen'] else 'P1'
        del item['tiers_seen']
    out = []
    for tok, item in agg.items():
        way, why = stat_class_test(tok)
        renamed = closed_family_renamed(tok)
        item['stem'] = (renamed or (segments(tok)[0] if segments(tok) else tok))
        if renamed:
            item['reason'] = '封闭族被改名（应为 .%s）' % renamed
        elif way == 'strong':
            item['reason'] = '%s；元素渲染数值' % why if tier == 'P0' \
                else '%s；该元素未见数值载荷，需人工确认' % why
        else:
            item['reason'] = '%s；元素渲染数值' % why if tier == 'P0' \
                else '%s；该元素未见数值载荷，需人工确认' % why
        item['work_count'] = len(item['works'])
        item['works'] = sorted(item['works'])
        out.append(item)
    out.sort(key=lambda d: (d['tier'], -d['work_count'], -d['elements'], d['class']))
    return out


def build_stem_summary(custom):
    """自创 class 按词根聚合 —— 整改时按词根批量改叫，比逐个 class 省事。"""
    stems = {}
    for c in custom:
        s = stems.setdefault(c['stem'], {
            'stem': c['stem'], 'tiers': set(), 'classes': [], 'works': set(),
            'elements': 0,
        })
        s['tiers'].add(c['tier'])
        s['classes'].append(c['class'])
        s['works'].update(c['works'])
        s['elements'] += c['elements']
    rows = []
    for s in stems.values():
        rows.append({
            'stem': s['stem'],
            'tiers': '/'.join(sorted(s['tiers'])),
            'class_count': len(s['classes']),
            'classes': sorted(s['classes']),
            'work_count': len(s['works']),
            'elements': s['elements'],
        })
    rows.sort(key=lambda r: (-r['class_count'], -r['work_count'], r['stem']))
    return rows


# ---------------------------------------------------------------- 输出
def write_csv(path, works):
    cols = ['work_date', 'type', 'slug', 'rel_path', 'bytes', 'hit_closed',
            'has_metric_label', 'closed_core_classes', 'template_derived_classes',
            'family_derived_classes', 'custom_stat_p0', 'custom_stat_p1',
            'closed_block_elements', 'template_block_elements',
            'family_block_elements', 'custom_p0_elements', 'custom_p1_elements',
            'data_block_elements', 'coverage_strict', 'coverage_sanctioned',
            'custom_p0_count', 'custom_p1_count']
    with open(path, 'w', newline='', encoding='utf-8-sig') as fh:
        wr = csv.writer(fh)
        wr.writerow(cols)
        for w in works:
            row = []
            for c in cols:
                v = w.get(c)
                if isinstance(v, dict):
                    v = ';'.join(sorted(v)) if v else ''
                row.append(v)
            wr.writerow(row)


def write_json(path, payload):
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=2)


def write_custom_csv(path, custom):
    cols = ['tier', 'class', 'stem', 'elements', 'work_count', 'sample', 'reason', 'works']
    with open(path, 'w', newline='', encoding='utf-8-sig') as fh:
        wr = csv.writer(fh)
        wr.writerow(cols)
        for c in custom:
            wr.writerow([c['tier'], c['class'], c['stem'], c['elements'],
                         c['work_count'], c.get('sample', ''), c['reason'],
                         ';'.join(c['works'])])


def load_rules(whitelist_file):
    rules = [dict(r) for r in WHITELIST_RULES]
    if not whitelist_file:
        return rules
    with open(whitelist_file, encoding='utf-8') as fh:
        extra = json.load(fh)
    items = extra.get('rules', []) if isinstance(extra, dict) else extra
    for r in items:
        rules.append(r)
    return rules


# ---------------------------------------------------------------- 摘要
def print_summary(works, dist, custom, stems, cutoff, violations):
    total = len(works)
    hit = sum(1 for w in works if w['hit_closed'])
    ml = sum(1 for w in works if w['has_metric_label'])
    research = [w for w in works if w['type'] == 'research']
    creative = [w for w in works if w['type'] == 'creative']
    sum_closed = sum(w['closed_block_elements'] for w in works)
    sum_data = sum(w['data_block_elements'] for w in works)
    sum_sanc = sum(w['closed_block_elements'] + w['template_block_elements']
                   for w in works)
    p0 = [c for c in custom if c['tier'] == 'P0']
    p1 = [c for c in custom if c['tier'] == 'P1']
    new_works = [w for w in works if w['work_date'] >= cutoff]
    new_viol = [w for w in new_works if w['custom_p0_count'] > 0]

    out = []
    a = out.append
    a('=' * 70)
    a('封闭语义词汇表检查器（规则15）· %s' % TOOL_VERSION)
    a('依据：docs/OPERATIONS.md:357 封闭语义词汇表 · :421 禁自创统计块 class')
    a('=' * 70)
    a('扫描作品：%d 件（research %d / creative %d）'
      % (total, len(research), len(creative)))
    a('')
    a('【覆盖率 · 作品级】分母 = 全馆作品数')
    a('  含 ≥1 封闭核心类的作品：%d / %d = %.1f%%' % (hit, total, 100.0 * hit / total))
    a('  含 `.metric-label` 的作品：%d / %d = %.1f%%' % (ml, total, 100.0 * ml / total))
    if research:
        rh = sum(1 for w in research if w['hit_closed'])
        a('  研究类（规则15 适用范围）：%d / %d = %.1f%%'
          % (rh, len(research), 100.0 * rh / len(research)))
    if creative:
        ch = sum(1 for w in creative if w['hit_closed'])
        a('  创意类（不套模板，仅记录）：%d / %d = %.1f%%'
          % (ch, len(creative), 100.0 * ch / len(creative)))
    a('')
    a('【覆盖率 · 元素级】分母 = 承载数据的语义块元素总数')
    a('  语义块元素：%d 个' % sum_data)
    a('  封闭核心类元素：%d 个 = %.1f%%'
      % (sum_closed, 100.0 * sum_closed / sum_data if sum_data else 0))
    a('  封闭核心 + 模板派生：%d 个 = %.1f%%'
      % (sum_sanc, 100.0 * sum_sanc / sum_data if sum_data else 0))
    a('')
    a('【class 分布 Top 30】按作品计（已剔除 sb-* 站点 chrome）')
    a('  %-26s %7s %8s  %s' % ('class', '作品', '元素', '定级'))
    shown = 0
    for r in dist:
        if r['class'].startswith('sb-'):
            continue
        if shown >= 30:
            break
        a('  %-26s %7d %8d  %s' % (r['class'], r['works'], r['elements'], r['level']))
        shown += 1
    chrome = sum(r['works'] for r in dist if r['class'].startswith('sb-'))
    a('  （另有 sb-* 站点 chrome class %d 种，已整体排除）' % chrome)
    a('')
    a('【自创统计块 class】')
    a('  P0 高置信（类名含统计块词 + 元素渲染数值）：%d 个 class' % len(p0))
    a('  P1 中置信（类名含统计块词但未见数值，或封闭族改名）：%d 个 class' % len(p1))
    a('  自创词根 Top 12：')
    for s in stems[:12]:
        a('    %-16s %2d 个 class / %3d 件作品  [%s]'
          % (s['stem'], s['class_count'], s['work_count'], s['tiers']))
    a('')
    a('【达标线】作品日期 >= %s 视为新作品' % cutoff)
    a('  新作品：%d 件' % len(new_works))
    a('  达标线内存在 P0 自创 class 的作品：%d 件' % len(new_viol))
    for w in new_viol[:10]:
        a('    - %s' % w['rel_path'])
        a('      自创：%s' % ', '.join(sorted(w['custom_stat_p0'])))
    a('')
    a('本工具只读：未改作品、未改 enrich.json / manifest.json / index.html；')
    a('未接入 build_manifest.py --check。退出码 0 = 扫描完成（发现待整改项不算失败）。')
    a('=' * 70)
    print('\n'.join(out))
    return '\n'.join(out)


# ---------------------------------------------------------------- 自测
def selftest():
    failures = []

    def chk(name, got, want):
        if got != want:
            failures.append('%s: got %r want %r' % (name, got, want))

    rules = WHITELIST_RULES
    chk('closed metric-label', classify_token('metric-label', 'div', True, rules)[0], 'closed_core')
    chk('closed evidence-item', classify_token('evidence-item', 'div', True, rules)[0], 'closed_core')
    chk('template evidence-quote', classify_token('evidence-quote', 'div', True, rules)[0], 'template_derived')
    chk('template timeline-title', classify_token('timeline-title', 'div', True, rules)[0], 'template_derived')
    chk('family timeline-detail-card', classify_token('timeline-detail-card', 'div', True, rules)[0], 'family_derived')
    chk('family metric--calm', classify_token('metric--calm', 'figure', True, rules)[0], 'family_derived')
    chk('family metric__u', classify_token('metric__u', 'span', True, rules)[0], 'family_derived')
    chk('family verdict-strip-note', classify_token('verdict-strip-note', 'div', True, rules)[0], 'family_derived')
    chk('metric-label2 not family', is_family_derived('metric-label2'), '')
    chk('metric-label2 custom p0', classify_token('metric-label2', 'div', True, rules)[0], 'custom_p0')
    chk('stat-value p0', classify_token('stat-value', 'div', True, rules)[0], 'custom_p0')
    chk('stat-value p1 no value', classify_token('stat-value', 'div', False, rules)[0], 'custom_p1')
    chk('kpi-num p0', classify_token('kpi-num', 'div', True, rules)[0], 'custom_p0')
    chk('hero-stat p0', classify_token('hero-stat', 'div', True, rules)[0], 'custom_p0')
    chk('big-line p1', classify_token('big-line', 'div', False, rules)[0], 'custom_p1')
    chk('ro-cap neutral', classify_token('ro-cap', 'div', True, rules)[0], 'neutral')
    chk('tag decorative', classify_token('tag', 'span', False, rules)[0], 'decorative')
    chk('badge decorative', classify_token('badge', 'span', False, rules)[0], 'decorative')
    chk('fig decorative', classify_token('fig', 'p', False, rules)[0], 'decorative')
    chk('label decorative', classify_token('label', 'span', False, rules)[0], 'decorative')
    chk('hint decorative', classify_token('hint', 'p', False, rules)[0], 'decorative')
    chk('caption decorative', classify_token('caption', 'p', False, rules)[0], 'decorative')
    chk('preset decorative', classify_token('preset', 'div', False, rules)[0], 'decorative')
    chk('num on td decorative', classify_token('num', 'td', True, rules)[0], 'decorative')
    chk('num on div p0', classify_token('num', 'div', True, rules)[0], 'custom_p0')
    chk('cell-num on td decorative', classify_token('cell-num', 'td', True, rules)[0], 'decorative')
    chk('num-c on td decorative', classify_token('num-c', 'td', True, rules)[0], 'decorative')
    chk('sb-cnt decorative', classify_token('sb-cnt', 'span', True, rules)[0], 'decorative')
    chk('wrap neutral', classify_token('wrap', 'div', True, rules)[0], 'neutral')
    chk('shell decorative', classify_token('shell', 'div', True, rules)[0], 'decorative')
    chk('highlight-orange neutral', classify_token('highlight-orange', 'span', True, rules)[0], 'neutral')
    chk('price-chart neutral', classify_token('price-chart', 'div', True, rules)[0], 'neutral')
    chk('timeline-dot2 neutral', classify_token('timeline-dot2', 'div', True, rules)[0], 'neutral')
    chk('grid-metrics p1 renamed', classify_token('grid-metrics', 'div', True, rules)[0], 'custom_p1')
    chk('deal-timeline p1 renamed', classify_token('deal-timeline', 'div', True, rules)[0], 'custom_p1')

    chk('value 70%', is_value_like('70%'), True)
    chk('value 1.6T', is_value_like('1.6T'), True)
    chk('value 44% YoY', is_value_like('44% YoY'), True)
    chk('value $83.90 arrow', is_value_like('$83.90 → $77.50'), True)
    chk('value 340万块申请', is_value_like('340 万块申请'), True)
    chk('value 0', is_value_like('0'), True)
    chk('not value year label', is_value_like('2026 年全球 AI Agent 市场规模'), False)
    chk('not value prose', is_value_like('已公开评论129'), False)
    chk('not value words', is_value_like('Agent即基础设施'), False)
    chk('not value text', is_value_like('AI Index 2026'), False)
    chk('not value date', is_value_like('2026-11-25'), False)

    dom = _DomBuilder()
    dom.feed('<div class="metric"><span class="metric-value">70%</span>'
             '<span class="metric-label">份额</span></div>')
    mark_values(dom.root)
    nodes = list(iter_class_nodes(dom.root))
    chk('dom node count', len(nodes), 3)
    chk('dom first cls', nodes[0].cls, 'metric')
    chk('dom has_value parent', nodes[0].has_value, True)

    dom2 = _DomBuilder()
    dom2.feed('<td class="num">1,234</td><style>.x{}</style>')
    n2 = list(iter_class_nodes(dom2.root))
    chk('dom style skipped', len(n2), 1)

    dom3 = _DomBuilder()
    dom3.feed('<div class="wrap"><svg><text>120</text></svg></div>')
    mark_values(dom3.root)
    n3 = list(iter_class_nodes(dom3.root))
    chk('svg text not class node', len(n3), 1)
    chk('svg value not counted', n3[0].has_value, False)

    if failures:
        print('自测失败 %d 项：' % len(failures))
        for f in failures:
            print('  - %s' % f)
        return 1
    print('自测全部通过（%d 项）' % 45)
    return 0


# ---------------------------------------------------------------- main
def main(argv=None):
    ap = argparse.ArgumentParser(
        description='规则15 封闭语义词汇表检查器（只读扫描，不改作品、不接闸门）')
    ap.add_argument('--works-root', default=DEFAULT_WORKS,
                    help='作品根目录（默认 %s）' % DEFAULT_WORKS)
    ap.add_argument('--out-dir', default=None,
                    help='输出目录（默认 <showcase>/works/<今天>/notes）')
    ap.add_argument('--stamp', default=None, help='输出目录日期戳（默认 Asia/Shanghai 今日）')
    ap.add_argument('--json', dest='json_path', default=None,
                    help='把完整结果 JSON 写到该路径')
    ap.add_argument('--csv', dest='csv_path', default=None,
                    help='把逐作品覆盖率 CSV 写到该路径')
    ap.add_argument('--dist-csv', dest='dist_csv', default=None,
                    help='把 class 分布 CSV 写到该路径')
    ap.add_argument('--custom-csv', dest='custom_csv', default=None,
                    help='把自创统计块 class 清单 CSV 写到该路径')
    ap.add_argument('--whitelist-file', default=None,
                    help='白名单 JSON（{"rules": [...]}），追加到默认白名单之后')
    ap.add_argument('--cutoff', default=DEFAULT_CUTOFF,
                    help='达标线日期（作品日期 >= 该值即新作品，默认 %s）' % DEFAULT_CUTOFF)
    ap.add_argument('--gate', action='store_true',
                    help='仅本工具：达标线内存在 P0 自创 class 时退出码 3（默认关）')
    ap.add_argument('--quiet', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()

    if not os.path.isdir(args.works_root):
        print('错误：作品根目录不存在 %s' % args.works_root, file=sys.stderr)
        return 2
    if not re.match(r'^\d{4}-\d{2}-\d{2}$', args.cutoff):
        print('错误：--cutoff 须为 YYYY-MM-DD，收到 %r' % args.cutoff, file=sys.stderr)
        return 2

    stamp = args.stamp or ln.today_local().isoformat()
    out_dir = args.out_dir or os.path.join(SHOWCASE, 'works', stamp, 'notes')

    try:
        rules = load_rules(args.whitelist_file)
        works = scan_works(args.works_root, rules)
        dist = build_distribution(works)
        custom = build_custom_list(works)
        stems = build_stem_summary(custom)
    except Exception as exc:
        print('错误：扫描失败 %s' % exc, file=sys.stderr)
        return 1

    new_works = [w for w in works if w['work_date'] >= args.cutoff]
    violations = [w for w in new_works if w['custom_p0_count'] > 0]

    total = len(works)
    hit = sum(1 for w in works if w['hit_closed'])
    ml = sum(1 for w in works if w['has_metric_label'])
    sum_closed = sum(w['closed_block_elements'] for w in works)
    sum_data = sum(w['data_block_elements'] for w in works)
    sum_sanc = sum(w['closed_block_elements'] + w['template_block_elements']
                   for w in works)

    payload = {
        'tool': TOOL_NAME,
        'version': TOOL_VERSION,
        'generated_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'works_root': os.path.abspath(args.works_root),
        'cutoff': args.cutoff,
        'closed_core': list(CLOSED_CORE),
        'template_derived': list(TEMPLATE_DERIVED),
        'whitelist': rules,
        'strong_stems': sorted(STRONG_STEMS),
        'strong_words': sorted(STRONG_WORDS),
        'summary': {
            'works_total': total,
            'works_with_closed': hit,
            'works_with_closed_pct': round(100.0 * hit / total, 2) if total else 0,
            'works_with_metric_label': ml,
            'works_with_metric_label_pct': round(100.0 * ml / total, 2) if total else 0,
            'data_block_elements': sum_data,
            'closed_block_elements': sum_closed,
            'sanctioned_block_elements': sum_sanc,
            'element_coverage_strict_pct': round(100.0 * sum_closed / sum_data, 2) if sum_data else 0,
            'element_coverage_sanctioned_pct': round(100.0 * sum_sanc / sum_data, 2) if sum_data else 0,
            'custom_p0_classes': len([c for c in custom if c['tier'] == 'P0']),
            'custom_p1_classes': len([c for c in custom if c['tier'] == 'P1']),
            'new_works': len(new_works),
            'new_works_with_p0': len(violations),
        },
        'class_distribution': dist,
        'custom_stat_classes': custom,
        'custom_stat_stems': stems,
        'works': works,
    }

    try:
        os.makedirs(out_dir, exist_ok=True)
        base = os.path.join(out_dir, '%s-封闭语义词汇表' % stamp)
        csv_path = args.csv_path or (base + '-覆盖率清单.csv')
        json_path = args.json_path or (base + '-覆盖率清单.json')
        dist_csv = args.dist_csv or (base + '-class分布.csv')
        custom_csv = args.custom_csv or (base + '-自创统计块class清单.csv')
        write_csv(csv_path, works)
        write_json(json_path, payload)
        write_custom_csv(custom_csv, custom)
        with open(dist_csv, 'w', newline='', encoding='utf-8-sig') as fh:
            wr = csv.writer(fh)
            wr.writerow(['class', 'works', 'elements', 'level'])
            for r in dist:
                wr.writerow([r['class'], r['works'], r['elements'], r['level']])
    except OSError as exc:
        print('错误：写清单失败 %s' % exc, file=sys.stderr)
        return 1

    print_summary(works, dist, custom, stems, args.cutoff, violations)
    if not args.quiet:
        print('')
        print('清单输出：')
        print('  覆盖率 CSV  %s' % csv_path)
        print('  覆盖率 JSON %s' % json_path)
        print('  class 分布  %s' % dist_csv)
        print('  自创清单   %s' % custom_csv)

    if args.gate and violations:
        print('门槛：达标线内 %d 件作品存在 P0 自创统计块 class' % len(violations),
              file=sys.stderr)
        return 3
    return 0


if __name__ == '__main__':
    sys.exit(main())
