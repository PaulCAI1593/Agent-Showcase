#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""label_norm.py — 标签归一规则共享模块（包十三 / 包十六 共用唯一真源）

为什么单独成模块
----------------
包十三（`claim_label_consistency.py`）与包十六（`check_semantic_vocab.py`）都要用同一套：

  1. 目录遍历口径 —— 哪些目录算「作品目录」、哪些文件名算「断言载体」；
  2. base 标签归一 —— 先剥快照日期得到 base，再按 (base, 快照日期) 分组比较；
  3. 主体词典与主干（trunk）归一 —— 别名族检测与「标签缺主体前缀」检测共用。

两套口径各写一份必然漂移：同一个标签在两个工具里算出两个 base，
人工裁定时无从判断「到底哪个口径对」，两个闸门会互相打架。
故本模块是**唯一真源**：其它工具一律 `import label_norm`，**不得复制粘贴**。

本模块不写任何文件，只做纯函数与目录遍历。

术语
----
base  标签剥掉快照日期后的形式，跨件比较的分组键（规则15 ④ 的「同一指标」判定）。
trunk 标签在 base 之上再做「去括号限定语 / 去主体前缀 / 去版本口径修饰词 / 去标点空格」
      之后的主干，用来判定「不同标签是否指同一指标」（别名族检测）。
subject 标签或作品名里的**公司/机构主体**（Meta、Anthropic、腾讯…）。
      指标对象（纳斯达克、费城半导体…）**不在**主体词典里，避免过度剥离造成误并。
"""

import datetime
import json
import os
import re
from html.parser import HTMLParser

# ---------------------------------------------------------------- path
HERE = os.path.dirname(os.path.abspath(__file__))
SHOWCASE = os.path.dirname(HERE)
DEFAULT_WORKS = os.path.join(SHOWCASE, 'works')

# 与包十三首轮完全一致：notes/ 是过程文件区，不算作品；备份文件不算作品
EXCLUDE_DIRS = {'_archive', 'thumbs', '.git', '__pycache__', 'notes',
                'templates', 'tools', 'assets', 'workspaces'}


def today_local():
    """展厅口径日期 = Asia/Shanghai。容器时钟是 UTC，直接用 date.today()
    会把 11-24 02:00 的产物写成 11-23（实测踩过）。"""
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo('Asia/Shanghai')).date()
    except Exception:
        return (datetime.datetime.utcnow()
                + datetime.timedelta(hours=8)).date()


def iter_works(works_root):
    """-> [(rel, work_date, path)]，排除 notes/ 与备份文件。"""
    out = []
    for dirpath, dirnames, filenames in os.walk(works_root):
        dirnames[:] = [d for d in dirnames if d not in EXCLUDE_DIRS]
        rel_dir = os.path.relpath(dirpath, works_root)
        parts = rel_dir.split(os.sep)
        if len(parts) < 2 or not re.match(r'^\d{4}-\d{2}-\d{2}$', parts[0]):
            continue
        try:
            wd = datetime.date(*map(int, parts[0].split('-')))
        except ValueError:
            continue
        for fn in filenames:
            if not fn.endswith('.html') or '.bak' in fn:
                continue
            out.append((os.path.relpath(os.path.join(dirpath, fn), works_root),
                        wd, os.path.join(dirpath, fn)))
    out.sort()
    return out


# ---------------------------------------------------------------- date
FULL_DATE = re.compile(r'(?:19|20)\d{2}\s*[-/.年]\s*\d{1,2}\s*[-/.月]\s*\d{1,2}')
# 两侧不紧邻 ASCII 字母数字，分隔符只认 - 和 /
MD_DATE = re.compile(r'(?<![0-9A-Za-z.])(\d{1,2})\s*([-/])\s*(\d{1,2})(?![0-9A-Za-z.])')
DATE_CTX = re.compile(
    r'收盘|盘中|盘前|午盘|口径|发布|报道|披露|截至|单日|点位|涨跌幅|跌幅|涨幅|'
    r'结算|报价|低点|高点|指引|财报|纪要|目标价|挂牌日|读数|周|季|时|分')
PAREN_OPEN = re.compile(r'[（(【\[][^（()）【\]】]*$')


def clean(s):
    return re.sub(r'\s+', ' ', s or '').strip()


def extract_dates(label, work_date, window):
    """返回 (dates, residual)。

    dates: 完整日期 -> 'YYYY-MM-DD'；年月 -> 'YYYY-MM'；月-日 -> 'MM-DD'。
    residual: 剥掉日期后的标签，用作跨件分组的 base。
    """
    dates = []
    s = label
    for m in list(FULL_DATE.finditer(s)):
        nums = re.findall(r'\d+', m.group(0))
        if len(nums) >= 3:
            y, mo, d = int(nums[0]), int(nums[1]), int(nums[2])
            if 1 <= mo <= 12 and 1 <= d <= 31:
                dates.append('%04d-%02d-%02d' % (y, mo, d))
                s = s[:m.start()] + ' ' + s[m.end():]
    # 不把「2027 年 1 月」「2026-05」当快照日期剥掉：它们是**期间参照**，
    # 必须留在 base 标签里，否则合法时序会被判成真分叉。
    md_hits = []
    for m in MD_DATE.finditer(s):
        mo, d = int(m.group(1)), int(m.group(3))
        if not (1 <= mo <= 12 and 1 <= d <= 31):
            continue
        pre, post = s[:m.start()], s[m.end():]
        in_paren = bool(PAREN_OPEN.search(pre))
        near_ctx = bool(DATE_CTX.search(pre[-8:]) or DATE_CTX.search(post[:8]))
        try:
            cand = datetime.date(work_date.year, mo, d)
        except ValueError:
            continue
        if in_paren or near_ctx or abs((cand - work_date).days) <= window:
            md_hits.append((m.start(), m.end(), '%02d-%02d' % (mo, d)))
    for start, end, _token in reversed(md_hits):
        s = s[:start] + ' ' + s[end:]
    dates += [t for _a, _b, t in md_hits]
    return dates, s


def _date_distance(token, work_date):
    """候选日期到作品日期的天数；解析不出就返回一个大数。"""
    try:
        if len(token) == 10:
            d = datetime.date(*map(int, token.split('-')))
        elif len(token) == 7:
            y, m = token.split('-')
            d = datetime.date(int(y), int(m), 15)
        elif len(token) == 5:
            m, dd = token.split('-')
            d = datetime.date(work_date.year, int(m), int(dd))
        else:
            return 10 ** 6
    except ValueError:
        return 10 ** 6
    return abs((d - work_date).days)


def nearest_date(dates, work_date):
    """快照日期 = 离作品日期最近的那个候选。"""
    return min(dates, key=lambda t: (_date_distance(t, work_date), t))


def norm_base(residual):
    """把剥掉日期的标签变成可跨件比较的 base 标签。"""
    s = residual
    s = re.sub(r'[（(]\s*[)）]', '', s)
    s = re.sub(r'[（(][\s，,、；;]*([^）)]*?)[\s，,、；;]*[)）]', r'（\1）', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s.strip(' ，,、；;·—-')


# ---------------------------------------------------------------- value
NUM_RE = re.compile(r'[-+]?\d[\d,]*\.?\d*')
# 全角数字/符号在中文作品里常见（78％、１２３），比较前折成半角
_FW = str.maketrans({'％': '%', '～': '~', '．': '.', '，': ',', '＋': '+',
                     '－': '-', '０': '0', '１': '1', '２': '2', '３': '3',
                     '４': '4', '５': '5', '６': '6', '７': '7', '８': '8',
                     '９': '9'})
APPROX_PREFIX = re.compile(r'^(约|大约|近|大概|~|≈|左右)\s*')
APPROX_TOKEN = re.compile(r'约|~|≈|左右|上下')


def parse_value(v):
    """-> (num, unit, approx, key)。num 为 None 表示值里没有数字。"""
    raw = clean(v)
    s = raw
    approx = bool(APPROX_PREFIX.match(s)) or bool(APPROX_TOKEN.search(s[:4]))
    s = APPROX_PREFIX.sub('', s)
    s = s.translate(_FW).replace(',', '').replace('，', '')
    m = NUM_RE.search(s)
    if not m:
        return None, '', approx, re.sub(r'\s+', '', raw)
    num = float(m.group(0))
    unit = s[m.end():].strip()
    return num, unit, approx, re.sub(r'\s+', '', s)


def value_key(v):
    """值的**归一化比较键**：别名族检测的「同值」判定用它。

    - 有数字 -> 'n:<数字>|<单位>'（单位大小写与空白归一）
    - 无数字 -> 'r:<原文去空白>'（例如「不适用」「四平台」）
    近似前缀（约/左右）不参与比较，避免「约 9000」与「9009」被判同值。
    """
    num, unit, approx, raw = parse_value(v)
    if num is None:
        return 'r:' + raw
    if approx:
        return 'a:' + ('%g' % num) + '|' + unit.lower().replace(' ', '')
    return 'n:%g|%s' % (num, unit.lower().replace(' ', ''))


def values_equal(a, b, tolerance=0.0):
    """两个值是否同值（用于别名族的「同值」判定）。"""
    na, ua, aa, ra = parse_value(a)
    nb, ub, ab, rb = parse_value(b)
    if na is None or nb is None:
        return ra == rb
    if aa != ab:
        return False
    if na == nb:
        return True
    if tolerance and ua.lower() == ub.lower() and na and nb:
        lo, hi = min(na, nb), max(na, nb)
        return lo != 0 and (hi - lo) / abs(lo) <= tolerance
    return False


# ---------------------------------------------------------------- subject
# 主体词典 = **公司 / 机构主体**。指标对象（纳斯达克、费城半导体、黄金、原油…）
# 刻意**不收**：它们是「指标是什么」的一部分，剥掉会把两个不同指标并成一个主干。
#
# 每个条目：canonical -> 别名列表。匹配时按别名长度倒序取最长命中。
SUBJECT_LEXICON = {
    # ---- 中国科技公司（「混元」必须留：它是腾讯的产品线前缀，
    #      去掉它，`混元 Hy4 激活参数（49B 口径）` 与
    #      `腾讯混元 Hy4 激活参数（11-20 开源口径）` 就并不到一起）
    '腾讯': ['腾讯混元', '腾讯云', '腾讯', 'tencent', 'hunyuan', 'wechat', '混元'],
    '阿里': ['阿里巴巴', '阿里云', '阿里', 'alibabacloud', 'alibaba', 'aliyun'],
    '字节': ['字节跳动', '字节', 'bytedance'],
    '百度': ['百度', 'baidu'],
    '华为': ['华为', 'huawei'],
    '小米': ['小米', 'xiaomi'],
    '京东': ['京东', 'jd.com'],
    '美团': ['美团', 'meituan'],
    '比亚迪': ['比亚迪', 'byd'],
    '深度求索': ['深度求索', 'deepseek'],
    '智谱': ['智谱', 'zhipu'],
    '月之暗面': ['月之暗面', 'moonshot'],
    '百川': ['百川', 'baichuan'],
    '阶跃星辰': ['阶跃星辰', 'stepfun'],
    '零一万物': ['零一万物', '零一'],
    'MiniMax': ['minimax'],
    '商汤': ['商汤', 'sensetime'],
    '快手': ['快手', 'kuaishou'],
    '蚂蚁': ['蚂蚁', 'ant group', 'alipay'],
    '美光': ['美光', 'micron'],
    '台积电': ['台积电', 'tsmc'],
    '三星': ['三星', 'samsung'],
    '海力士': ['海力士', 'sk hynix', 'hynix'],
    'ASML': ['asml'],
    '寒武纪': ['寒武纪', 'cambricon'],
    '中芯国际': ['中芯国际', 'smic'],
    '宇树': ['宇树', 'unitree'],
    '蔚来': ['蔚来', 'nio'],
    '小鹏': ['小鹏', 'xpeng'],
    '理想': ['理想汽车', 'li auto'],
    # ---- 海外科技公司
    'Anthropic': ['anthropic'],
    'OpenAI': ['openai', 'chatgpt'],
    'Meta': ['meta', 'facebook', 'meta ai'],
    'Google': ['google', 'alphabet', 'deepmind'],
    '微软': ['微软', 'microsoft', 'copilot'],
    '亚马逊': ['亚马逊', 'amazon', 'aws'],
    '苹果': ['苹果', 'apple'],
    '英伟达': ['英伟达', 'nvidia'],
    'AMD': ['amd', 'instinct'],
    '英特尔': ['英特尔', 'intel'],
    '高通': ['高通', 'qualcomm'],
    '博通': ['博通', 'broadcom'],
    '特斯拉': ['特斯拉', 'tesla'],
    'SpaceX': ['spacex'],
    'xAI': ['xai'],
    'Mistral': ['mistral'],
    'Cohere': ['cohere'],
    'Perplexity': ['perplexity'],
    'Databricks': ['databricks'],
    'CoreWeave': ['coreweave'],
    'OpenRouter': ['openrouter'],
    'HuggingFace': ['huggingface', 'hugging face'],
    'ModelScope': ['modelscope'],
    'GitHub': ['github'],
    'GitCode': ['gitcode'],
    'Palantir': ['palantir'],
    'Cursor': ['cursor'],
    'Figure': ['figure ai'],
    'ScaleAI': ['scale ai'],
    'Revolut': ['revolut'],
    'Zscaler': ['zscaler'],
    'CrowdStrike': ['crowdstrike'],
    'SemiAnalysis': ['semianalysis'],
    'Reuters': ['reuters'],
    'UBS': ['ubs'],
    '美联储': ['美联储', 'federal reserve', 'fed'],
}

# 主体前缀只从**标签开头**剥，且别名长度 >= 2 才认（避免 'a'、'ai' 之类误伤）
_SUBJECT_ALIASES = []
for _canon, _aliases in SUBJECT_LEXICON.items():
    for _a in _aliases:
        if len(_a) >= 2:
            _SUBJECT_ALIASES.append((_canon, _a))
_SUBJECT_ALIASES.sort(key=lambda x: -len(x[1]))

# 指标对象（**不剥**，仅留档，说明为何不收进主体词典）
METRIC_OBJECT_EXAMPLES = ['纳斯达克', '标普', '费城半导体', '道琼斯', '黄金', '原油',
                          '比特币', '联邦基金利率', 'CPI', 'GDP', '美元指数']


def detect_leading_subject(text):
    """-> (canonical, alias) 或 (None, None)。只认**开头**的主体前缀。"""
    if not text:
        return None, None
    low = text.lower()
    for canon, alias in _SUBJECT_ALIASES:
        if low.startswith(alias.lower()):
            rest = text[len(alias):]
            # 后面必须接分隔符或中文，避免 'meta' 命中 'metaverse'
            if rest and not (rest[0].isspace() or '一' <= rest[0] <= '鿿'
                             or rest[0] in '·・,，、:：/-—('):
                continue
            return canon, alias
    return None, None


def find_subjects_in_text(text):
    """-> [(canonical, alias)]，按出现位置排序（用于从标题里认作品主体）。"""
    if not text:
        return []
    low = text.lower()
    hits = []
    for canon, alias in _SUBJECT_ALIASES:
        pos = low.find(alias.lower())
        if pos < 0:
            continue
        hits.append((pos, canon, alias))
    hits.sort()
    out, seen = [], set()
    for _pos, canon, alias in hits:
        if canon in seen:
            continue
        seen.add(canon)
        out.append((canon, alias))
    return out


def work_subjects(rel_path, title=''):
    """从作品文件名 slug + 标题里认主体。

    -> {'slug': [(canon, alias)], 'title': [(canon, alias)]}
    slug 命中最可信（文件名是作者自己定的）；标题命中只作旁证。
    """
    import os as _os
    base = _os.path.basename(rel_path).lower()
    base = re.sub(r'\.html$', '', base)
    base = re.sub(r'^\d{4}-\d{2}-\d{2}-', '', base)
    slug_hits = []
    for token in base.split('-'):
        for canon, alias in _SUBJECT_ALIASES:
            if token == alias.lower() and canon not in [c for c, _a in slug_hits]:
                slug_hits.append((canon, alias))
                break
    return {'slug': slug_hits, 'title': find_subjects_in_text(title)}


# ---------------------------------------------------------------- qualifier
# 版本 / 口径 / 架构修饰词。出现在 trunk 里会遮蔽「同一指标不同叫法」，
# 故从主干里剥掉；**原文标签与 base 标签不受影响**。
QUALIFIER_TOKENS = [
    '正式版', '正式', '开源版', '开源', '预览版', '预览', '公开版', '公开',
    '实测版', '实测', '口径', '版本', 'preview', 'rc', 'beta', 'moe',
    '架构', '稠密', 'dense', '架构体',
]
_QUAL_RE = re.compile('|'.join(re.escape(t) for t in
                               sorted(QUALIFIER_TOKENS, key=len, reverse=True)),
                      re.IGNORECASE)

# **定义性口径标记词**：括号里出现这些词，说明括号内容**改变指标定义**
# （含/剔除、期间、范围、单位…），必须留在主干里，否则两个不同口径会被并成一个。
# 反之，括号里只剩日期、出处、来源（口径/收盘/报道/财报…）时，它**不改变指标定义**，
# 可以从主干里剥掉 —— 这正是 `混元 Hy4 激活参数（49B 口径）` 与
# `腾讯混元 Hy4 激活参数（11-20 开源口径）` 判为同一指标的依据。
DEFINITION_MARKERS = [
    '剔除', '不含', '含', '仅', '净额', '毛值', '毛额',
    '决议前', '决议后', '调整前', '调整后', '合并前', '合并后',
    '税前', '税后', '剔除前', '剔除后',
    '上半年', '下半年', '以来', '年初', '年末', '季度', '月度', '年度',
    '预测', '至今', '期间', '天',
    '上限情景', '下限情景', '上限', '下限', '全部', '部分', '合计', '平均',
    '中位', '占比', '增幅', '降幅', '同比', '环比',
    '国内', '海外', '全球', '每百万', '聚合', '美元',
]
_DEFINITION_RE = re.compile('|'.join(re.escape(t) for t in DEFINITION_MARKERS),
                            re.IGNORECASE)


def is_definition_qualifier(text):
    """括号内容是否**改变指标定义**（口径限定），True 则该括号保留在主干里。"""
    t = (text or '').strip()
    if not t:
        return False
    if _DEFINITION_RE.search(t):
        return True
    if '、' in t:                       # 范围清单（地区/品类多选）＝定义
        return True
    if re.fullmatch(r'[A-Za-z0-9 .%\-]{1,8}', t):   # 短拉丁词（ARR / FP8 / TPP）
        return True
    return False


# trunk 归一的最终形态：去标点、去空白、拉丁转小写、全角转半角
_TRUNK_STRIP = re.compile(r'[\s·・,，、;；:：!！?？\-—–_/\\|、·\'"“”‘’()（）【】\[\]{}<>《》]+')
_FULLWIDTH = str.maketrans('０１２３４５６７８９ＡＢＣＤＥＦＧＨＩＪＫＬＭＮＯＰＱＲＳＴＵＶＷＸＹＺ'
                           'ａｂｃｄｅｆｇｈｉｊｋｌｍｎｏｐｑｒｓｔｕｖｗｘｙｚ'
                           '（）：，；？！　％',
                           '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
                           'abcdefghijklmnopqrstuvwxyz'
                           '():,;?! %')


def _strip_brackets(s):
    """去掉括号内容（口径/来源/日期等限定语），记录被去掉的内容。"""
    removed = []
    out = s
    for _ in range(4):
        m = re.search(r'[（(]([^）)]*)[)）]', out)
        if not m:
            break
        removed.append(m.group(1).strip())
        out = out[:m.start()] + ' ' + out[m.end():]
    return out, removed


def normalize_trunk(label, work_date=None, window=60, strip_subject=True):
    """把标签归一成**主干（trunk）**，并给出可解释的规则轨迹。

    规则顺序（每一步都记录，便于人工复核）：
      1. strip_date      剥快照日期（复用 extract_dates 的同一套判定）
      2. split_bracket   括号内容分两类：**定义性口径**保留在主干里，
                         **出处/日期限定**从主干里剥掉
      3. strip_subject   去掉开头的主体前缀（公司/机构）
      4. strip_qualifier 去掉版本/口径/架构修饰词
      5. normalize       去标点空白、全角转半角、拉丁转小写

    另给出三个派生字段：
      name_core 标签去掉全部括号内容后的「指标名本体」——
                两个标签的 name_core 相同 ⇒ 只是限定语不同（序列），不是别名。
      qualifier  定义性口径内容（无则空串）—— 不同 qualifier 的取值差异属不同口径。
      outlet     出处/日期限定内容（无则空串）。

    -> dict: {
         'label', 'dates', 'snapshot', 'base',
         'subject', 'subject_alias', 'has_subject', 'has_date',
         'trunk', 'trunk_with_subject', 'name_core', 'qualifier', 'outlet',
         'steps'
       }
    """
    steps = []
    text = clean(label)

    dates, residual = ([], text)
    if work_date is not None:
        dates, residual = extract_dates(text, work_date, window)
        if dates:
            steps.append('strip_date: 剥快照日期 %s' % ','.join(dates))
    base = norm_base(residual)

    definition_parts, outlet_parts = [], []

    def _split_bracket(match):
        inner = match.group(1).strip()
        if is_definition_qualifier(inner):
            definition_parts.append(inner)
            return match.group(0)          # 定义性口径：保留
        outlet_parts.append(inner)
        return ' '                        # 出处/日期限定：剥掉

    trunk_text = re.sub(r'[（(]([^）)]*)[)）]', _split_bracket, base)
    if definition_parts:
        steps.append('keep_bracket: 保留口径限定「%s」'
                     % '」「'.join(definition_parts))
    if outlet_parts:
        steps.append('strip_bracket: 剥掉出处限定「%s」'
                     % '」「'.join(outlet_parts))

    name_core = re.sub(r'[（(][^）)]*[)）]', ' ', base)
    name_core = re.sub(r'\s+', ' ', name_core).strip(' ，,、；;·—-')

    canon, alias = detect_leading_subject(trunk_text)
    subject = canon or ''
    if canon and strip_subject:
        trunk_text = trunk_text[len(alias):].lstrip(' ·・,，-—')
        steps.append('strip_subject: 去掉主体前缀「%s」' % alias)

    qual_hits = sorted({m.group(0) for m in _QUAL_RE.finditer(trunk_text)})
    if qual_hits:
        trunk_text = _QUAL_RE.sub('', trunk_text)
        steps.append('strip_qualifier: 去掉修饰词 %s' % '/'.join(qual_hits))

    trunk = _TRUNK_STRIP.sub('', trunk_text.translate(_FULLWIDTH)).lower()
    trunk_with_subject = trunk
    if subject:
        trunk_with_subject = _TRUNK_STRIP.sub(
            '', ('%s %s' % (subject, trunk_text)).translate(_FULLWIDTH)).lower()

    return {
        'label': clean(label),
        'dates': dates,
        'snapshot': nearest_date(dates, work_date) if (dates and work_date) else '',
        'base': base,
        'subject': subject,
        'subject_alias': alias or '',
        'has_subject': bool(subject),
        'has_date': bool(dates),
        'trunk': trunk,
        'trunk_with_subject': trunk_with_subject,
        'name_core': name_core,
        'qualifier': ' / '.join(definition_parts),
        'outlet': ' / '.join(outlet_parts),
        'steps': steps,
    }


# ---------------------------------------------------------------- similarity
def _bigrams(s):
    if len(s) < 2:
        return {s} if s else set()
    return {s[i:i + 2] for i in range(len(s) - 1)}


def trunk_similarity(a, b, contain_min_len=6):
    """两个主干的相似度 0..1：字符 bigram Jaccard 与 token 包含度取大者。

    包含度（a 是 b 的子串）给 0.90 —— 用来捕捉「标签被截断/加了后缀」的写法差异。
    但只在**两边都够长**（默认 >= 6 字符）时才启用：短主干的包含几乎必然成立
    （`token` 是 `买到的 token` 的子串），会把无关指标淹掉（实测过，候选 20 对里
    大半是 `token` 系噪声）。
    """
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    ga, gb = _bigrams(a), _bigrams(b)
    jac = len(ga & gb) / float(len(ga | gb)) if (ga | gb) else 0.0
    ta, tb = set(a.split()), set(b.split())
    if ta and tb:
        inter = len(ta & tb)
        contain = inter / float(min(len(ta), len(tb)))
        jac = max(jac, contain)
    if min(len(a), len(b)) >= contain_min_len and (a in b or b in a):
        jac = max(jac, 0.90)
    return round(jac, 4)


# ---------------------------------------------------------------- scan
class HTMLScanner(HTMLParser):
    """抽取 .metric-label / .metric-value / .metric-source、<script id="claims">、<title>。

    用 html.parser 建最小事件流，按 .metric 元素的作用域配对 value/label ——
    不用正则近邻配对：正则会把「人民币融资规模」配到「12年」（实测误配）。
    """

    VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
            'link', 'meta', 'param', 'source', 'track', 'wbr'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.metric_stack = []
        self.blocks = []
        self.loose = []
        self._open_stack = []
        self.claims = None
        self._in_claims = False
        self._claims_buf = ''
        self.title = ''
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get('class') or '').split()
        self.depth += 1
        if tag == 'script' and a.get('id') == 'claims':
            self._in_claims = True
            self._claims_buf = ''
            self._open_stack.append((tag, None, None))
            return
        if tag == 'title':
            self._in_title = True
            self._open_stack.append((tag, None, None))
            return
        if tag in self.VOID or tag in ('script', 'style'):
            self._open_stack.append((tag, None, None))
            return
        target, key = None, None
        if 'metric' in cls:
            self.metric_stack.append(self.depth)
            self.blocks.append({})
        for k in ('metric-label', 'metric-value', 'metric-source'):
            if k in cls:
                bucket = self.blocks[-1] if self.metric_stack else None
                if bucket is None:
                    bucket = {}
                    self.loose.append(bucket)
                bucket[k] = ''
                target, key = bucket, k
                break
        self._open_stack.append((tag, target, key))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if self._in_claims and tag == 'script':
            self._in_claims = False
            try:
                self.claims = json.loads(self._claims_buf)
            except (ValueError, TypeError):
                self.claims = None
        if self._in_title and tag == 'title':
            self._in_title = False
        if self._open_stack:
            self._open_stack.pop()
        if self.metric_stack and self.metric_stack[-1] == self.depth:
            self.metric_stack.pop()
        self.depth -= 1

    def handle_data(self, data):
        if self._in_claims:
            self._claims_buf += data
            return
        if self._in_title:
            self.title += data
            return
        for _t, target, key in reversed(self._open_stack):
            if target is not None and key:
                target[key] = target.get(key, '') + data
                return
