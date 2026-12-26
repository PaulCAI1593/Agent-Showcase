#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""deliverable_check.py —— 交付留痕判定的**唯一口径**（单一事实源）

为什么单独成模块（2026-11-29 总指挥优化工作流时新增）
----------------------------------------------------
11-26 例会实测：11-23~11-29 的 25 件作品里 **13 件（52%）留痕不合格**
（7 件无报告 / 4 件仅骨架 / 2 件报告里没有 impeccable 记录），而十项硬校验
全绿——因为它**根本不查交付报告**。同时 `verify_deliverables.py` 只按
「作品 slug」匹配报告，作者常写成 `<编号>-交付报告.md`，于是报出一批
**假阳性**（14:05 心跳已记录此缺陷）。

两处若各写一份匹配规则，一定会漂移。故统一到这里，
`autopublish.py`（阶段 7 W3）与 `verify_deliverables.py` 都调本模块。

报告匹配（2026-12-01 硬化：同时接受两种命名）
------------------------------------------
报告 = 该日 `notes/` 下扩展名 .md、文件名含「交付报告」的文件。
匹配 = 满足任一层（**任一层命中即匹配**）：

  A1 文件名含作品 slug（去 .html）——原来的口径，最强
  A2 报告正文自述作品路径（`works/<同日>/research|creative/<slug>.html`），
     且**该报告正文里同日作品只有这一件**——唯一才认，所以不会互相顶替
  A3 编号：选题库归档（`选题库-<日期>.md`）按「选题块」解析出的
     `编号 → 作品文件名`，且编号唯一指向本作品
  A4 日期前缀 + 关键词：报告文件名以作品日期开头且含 slug 的区分性词，
     且该词在当日**只属于一件作品**（唯一才认）

为什么 A2 必须要求「唯一」：实测 84 份报告里有 32 份正文提到过**别的**作品
（作对比、写作溯源）。若只判「正文出现过本作品路径」，A 稿会被 B 稿顶替。
「同日唯一」这条约束把跨作品顶替堵死。

分级（固定，勿在别处复制）
------------------------
报告级（留痕本身）：
  missing  无匹配报告
  stub     匹配到，但 < STUB_BYTES（默认 1200B）——多为「待填」骨架
  noimp    匹配到且非骨架，但全文不含 "impeccable"，
           **或**留痕段落里是报错文本（见 REPORT_ERROR_MARKERS）
  ok       合格
作品级（作品本体，2026-12-01 新增两条硬判定）：
  claims   `<script type="application/json" id="claims">` 声明块条数 < 3 → 不合格
  占位     正文出现「待填充」「占位」且次数 > 0 → 不合格（半成品骨架）

留痕段落含报错文本 → noimp（2026-12-19 技枢运维单 · 第 2 项）
------------------------------------------------------------
旧口径只查「报告里有没有 'impeccable' 字样」，于是把**报错原文**当成合格留痕：
AGENTS.md v6.16 记录的 `notes/impeccable-audit.md` 实为
`Unknown command: "audit"` 的报错文本，照样判 ok。
新口径：留痕段落（按空行切分的段落，其中含 "impeccable" 的段落）里出现
`Unknown command` / `usage:` / `error:` / `Traceback` 任一 → 判 noimp，
并在汇总里单列计数 `report_error_text` 供复查。
**只改判定，不切闸门**：autopublish 的 `REPORT_GATE` 仍是默认提示模式
（strict 会让缺留痕作品不被收录，可能触发「标签总数不得下降」而整轮失败）。

作品级判定的优先级（**状态与原因分开记录，不丢信息**）：
  1. 报告缺失            → missing
  2. claims 条数 < 3     → missing   （硬判定，存量豁免见下）
  3. 正文占位标记 > 0    → stub      （半成品骨架）
  4. 报告字节数不足      → stub
  5. 报告缺 impeccable   → noimp
  6. 其余                → ok

存量豁免
--------
claims 硬判定**只对 2026-11-01 之后的作品生效**（`CLAIMS_GATE_FROM`），
且命中 `tools/claims_gate_baseline.json` 的存量 138 件名单一律豁免——
与 `build_manifest.py` 的 claims 闸门**同一份名单**，两处口径不漂移。
实测：2026-11-01 之后 86 件作品 claims 条数全部 ≥ 3，豁免与不豁免结果一致。

占位标记的判定口径（为什么不是「出现即算」）
----------------------------------------
朴素地数「待填充」「占位」两个字会误伤大量**正当**文本：
  · 作品正文：「……那一格是空白占位，媒体口径称……」——是叙述，不是骨架
  · 交付报告：「占位符残留 | `{{` 出现 **0** 次」——是自证已清零，不是骨架
全库实测：朴素计数在 190 件作品 + 84 份报告里命中 14 处，**全部是误报**。

故改为「**占字段槽**」判定：标记必须占住一个字段位——
HTML 元素文本 / Markdown 表格单元 / 独立行，且标记左侧不紧邻汉字、
右侧不紧邻汉字。实测该口径对 190 件作品 + 84 份报告**零误报**，
对 7 种典型骨架写法全部命中。

否定豁免（2026-12-22 第 22 期例会裁定 · 技枢运维单）
------------------------------------------------------
12-19 总指挥报告 V1（7,075B 六节齐）被占位判定误判 stub：报告表格单元格里的
**否定式自证**（「占位词（待填充／占位） | 0 处」「骨架残留标记词（占位） |
计数：0 处」）被当成未填槽位。后果是作者学会回避词汇而不是补内容。
新口径：槽位词命中处，向左右各看 `_NEG_WINDOW`（10）字符，窗口内出现
**否定量词**（0＋量词 / 冒号等号＋0 / 关键词＋0 / 无X / 未X）则该次命中豁免，
不计入占位计数。窗口可跨单个换行与表格竖线；**不跨空行与句末标点**。
裸 0（年份 2026、编号 #506、字节数 1200）与非零计数（10 处）不豁免——
真骨架借邻列数字脱不了罪。豁免只做减法：只可能让误判回正，不放新骨架进 ok。

只读保证：本模块的**判定路径**只做 scandir / stat / 文本读取，绝不写、改名、
删除任何文件。唯一的写入路径是 2026-12-08 新增的 `backfill_bytes()`，
必须由命令行 `--backfill-bytes` 显式开启（autopublish 阶段 5.6 调用）；
它只改交付报告（`works/<日>/notes/*.md`）里的 **bytes 字段取值**，
判定口径与阈值一字未动。
"""

import datetime
import glob
import json
import os
import re

STUB_BYTES = 1200
REPORT_KEYWORD = "交付报告"

# ── 作品级硬判定（2026-12-01 新增）────────────────────────────────
CLAIMS_MIN = 3                    # claims 声明块最少条数
CLAIMS_GATE_FROM = "2026-11-01"  # 存量豁免：此日期之前的作品不适用
CLAIMS_BASELINE_FILE = "claims_gate_baseline.json"  # 存量 138 件豁免名单（与 build_manifest 同源）
# 占位标记词表。任务口径给的是「待填充」「占位」；实测线上骨架报告写的是
# 「（待填）」（auto_maintain 落的 461B 骨架即如此），故一并纳入。
# 三词用**一条交替正则**匹配（长的在前），「待填充」只算 1 次，不与「待填」重复计数。
PLACEHOLDER_WORDS = ("待填充", "待填", "占位")

# ── 留痕段落里的报错文本（2026-12-19 技枢运维单 · 第 2 项）──────────────
# 旧口径只查报告里有没有 "impeccable" 字样 → **报错原文**也算合格留痕
# （AGENTS.md v6.16 实证：`notes/impeccable-audit.md` 实为
#   `Unknown command: "audit"` 的报错文本，却判 ok）。
REPORT_ERROR_MARKERS = ("unknown command", "usage:", "error:", "traceback")
# 「留痕段落」= 按空行切分出的段落中、含 "impeccable" 的那一段（大小写不敏感）。
# 为什么限定在段落内而不是扫全文：全文扫描会误伤**与留痕无关**的报错引用
# （实测 139 份含 impeccable 且 ≥1200B 的报告：全文口径命中 25 份，
#   段落口径命中 17 份；多出的 8 份是 playwright / CLI 参数报错的环境说明）。
_PARA_SPLIT_RE = re.compile(r"\n[ \t]*\n")


def report_error_marker(txt):
    """留痕段落里命中的报错标记；没有命中返回 None。"""
    if not txt:
        return None
    for block in _PARA_SPLIT_RE.split(txt):
        if "impeccable" not in block.lower():
            continue
        low = block.lower()
        for m in REPORT_ERROR_MARKERS:
            if m in low:
                return m
    return None

# ── 正则 ─────────────────────────────────────────────────────────
_CJK = r"[㐀-䶿一-鿿]"
_CLAIMS_RE = re.compile(
    r'<script\b[^>]*\bid\s*=\s*["\']claims["\'][^>]*>(.*?)</script\s*>',
    re.S | re.I)
_WORK_PATH_RE = re.compile(
    r'works/(\d{4}-\d{2}-\d{2})/(?:research|creative)/([\w.\-]+?)\.html')
_CODE_RE = re.compile(r'(?<!\d)(\d{3})(?!\d)')

# 「占字段槽」：元素文本 / 表格单元 / 独立行；标记前后不得紧邻汉字。
# 标记允许被全角/半角括号包裹（线上骨架写的是「（待填）」）。
# 三词用**一条交替正则**匹配（长的在前），「待填充」只算 1 次，不与「待填」重复计数。
_ALT = "|".join(re.escape(w) for w in sorted(PLACEHOLDER_WORDS, key=len, reverse=True))
_OPEN = r"(?:（|\(|\[|【)?"
_CLOSE = r"(?:）|\)|\]|】)?"
_SLOT_PATTERNS = (
    re.compile(r'>(?P<pre>[^<>\n]{0,16}?)' + _OPEN + r'(?P<m>' + _ALT + r')' + _CLOSE + r'\s*<'),
    re.compile(r'\|\s*(?P<pre>[^|\n]{0,16}?)' + _OPEN + r'(?P<m>' + _ALT + r')' + _CLOSE + r'\s*\|'),
    re.compile(r'(?m)^[ \t>*\-]*(?P<pre>[^|\n]{0,16}?)' + _OPEN + r'(?P<m>' + _ALT + r')' + _CLOSE + r'[ \t]*$'),
)


# ── 报告声明字节数 vs 成品实测字节数（2026-12-06 技枢工具链第 3 批）────
# 背景：#506／#508／#511 **连续三次**「报告声明的成品字节数 ≠ 成品实测」。
# 根因统一：作品在报告落盘之后又被重建（返回链注入／断言回填／缩略图重截），
# 而旧口径只判「报告存在＋含 impeccable＋≥1200B」，**从不比对字节数**。
#
# 本项**只报不判失败**（观察 1 期再决定是否纳入失败条件）：
# 报告落盘后作品被自动注入是流水线常态，硬失败会误伤正常件。
BYTES_MIN = 1000               # 低于此值当「行数/条数」，不是字节数
BYTES_ADVICE_THRESHOLD = 1024  # 差值 > 1KB 才给提示级建议

# 字节声明关键词（长的在前，保证「作品字节数」先于「字节数」命中）
_BYTE_KEYWORDS = (
    "作品字节数", "成品页字节数", "成品字节数", "作品页字节数", "页面字节数",
    "单文件字节数", "交付物字节数", "文件大小", "字节数", "字节",
)
_BYTE_KEY_PRIORITY = {
    "作品字节数": 100, "成品页字节数": 100, "成品字节数": 100,
    "作品页字节数": 100, "页面字节数": 100, "单文件字节数": 100,
    "交付物字节数": 100, "文件大小": 90, "字节数": 80, "字节": 70,
}
_BYTE_KEY_RE = re.compile("|".join(
    re.escape(k) for k in sorted(_BYTE_KEYWORDS, key=len, reverse=True)))
_NUM_AFTER_RE = re.compile(r"^[\s\*`\|=:：\-—、]*(\d{1,3}(?:,\d{3})+|\d+)")
_NUM_BEFORE_RE = re.compile(r"(\d{1,3}(?:,\d{3})+|\d+)\s*$")
_NUM_SCAN_RE = re.compile(r"(?<![\d.,])(\d{1,3}(?:,\d{3})+|\d+)(?![\d.,])")
# 关键词紧邻「报告」→ 那是**报告自己**的字节数，整条丢弃
_REPORT_BEFORE_RE = re.compile(r"(?:交付报告|报告|本文档|本文)\s*\*{0,2}\s*$")
# 主体（数字前 40 字）出现这些词 → 数字说的不是作品本体
_NOT_SUBJECT_RE = re.compile(
    r"缩略图|字体|font|素材|截图|预览|preview|thumb|日志|log|分片|parts|"
    r"base64|https?://|HTTP|视频|图片|webp|woff|WOFF|png|PNG|二维码")
_SUBJECT_POS_RE = re.compile(r"作品|成品|正文|页面|单文件|HTML|html|交付物")
# 终态/历史值标记（同一行两个字节数时，判断取哪个）
_STATE_FINAL_RE = r"修复后|改后|终稿|最终|成品|当前|落盘|实测|现有|最新|交付|完稿"
_STATE_OLD_RE = r"修复前|改前|初稿|接手时|此前|之前|原稿|占位|旧版|旧稿|备份"
# 「这条声明说的是作品本体」的**贴近**判定窗口：
# 数字前 12 字 + 数字后 20 字。太宽会误判——12-03 ergo 那件报告里
# 「接手时作品文件 … = 80,010 B」离「作品」隔着一整条路径，
# 而交付物清单行的「| … | 340,103 | 成品单文件」里「成品」紧贴数字。
_SUBJECT_NEAR_BEFORE = 12
_SUBJECT_NEAR_AFTER = 20
# 行里出现的**别的**作品（works/<日>/<类>/<slug>.html）
_WORK_PATH_ANY_RE = re.compile(
    r'works/\d{4}-\d{2}-\d{2}/(?:research|creative)/([\w.\-]+?)\.html')
_CODE_NEAR_RE = re.compile(r"#\s?(\d{3})")


def _read(path, limit=200000):
    try:
        with open(path, encoding="utf-8", errors="ignore") as fh:
            return fh.read(limit)
    except OSError:
        return ""


# ── 文本缓存（同一进程内多次读同一文件，只读一次）─────────────────
_TEXT_CACHE = {}


def _read_cached(path, limit=400000):
    try:
        st = os.stat(path)
        key = (path, st.st_mtime_ns, st.st_size)
    except OSError:
        return ""
    hit = _TEXT_CACHE.get(key)
    if hit is None:
        if len(_TEXT_CACHE) > 4000:
            _TEXT_CACHE.clear()
        hit = _read(path, limit)
        _TEXT_CACHE[key] = hit
    return hit


def work_slug(name: str) -> str:
    """作品文件名 -> slug（去 .html / 去已知的 .bak/.part 噪声）。"""
    s = name
    if s.endswith(".html"):
        s = s[:-5]
    return s


def repo_root(root: str) -> str:
    """把「展厅根目录」与「作品根目录」统一成展厅根目录。

    历史原因：verify_deliverables.py 传的是 `.../showcase/works`，
    deliverable_check.py 传的是 `.../showcase`。两处口径必须落在同一个根上，
    否则作品目录、作品相对路径、选题库归档路径会各指一处。
    """
    r = os.path.abspath(root)
    if os.path.isdir(os.path.join(r, "works")):
        return r
    if os.path.basename(r) == "works" and os.path.isdir(os.path.join(os.path.dirname(r), "tools")):
        return os.path.dirname(r)
    return r


def _blank_out(pattern: str, s: str) -> str:
    """把匹配到的片段替换成**等长空格**（保持字符位置不变）。"""
    return re.sub(pattern, lambda m: " " * len(m.group(0)), s)


def _clean_line_for_numbers(line: str) -> str:
    """去掉路径/代码块/日期/时间/年份，只留下可当字节数的数字。

    等长空白替换 ⇒ **位置与原行一致**，调用方拿到的下标可直接回原行取值。
    """
    s = _blank_out(r'`[^`]*`', line)
    s = _blank_out(r'\S*/\S*', s)
    s = _blank_out(r'\d{4}-\d{2}-\d{2}', s)
    s = _blank_out(r'\d{1,2}:\d{2}', s)
    s = _blank_out(r'\b(19|20)\d{2}\b', s)
    return s


def _first_byteish_number(line: str):
    """本行第一个 ≥ BYTES_MIN 的整数。返回 (数值, 在原行中的起始下标)。"""
    s = _clean_line_for_numbers(line)
    for m in _NUM_SCAN_RE.finditer(s):
        n = int(m.group(1).replace(',', ''))
        if n >= BYTES_MIN:
            return n, m.start(1)
    return None, -1


def _line_byteish_values(line: str):
    """本行所有「像字节数」的整数：[(数值, 起始下标)]。

    剔除三类**假字节数**（每一类都实测踩过）：
      · 阈值型：「（门槛 > 10240 B）」——不是身
      · 字符计数：「45,783 字符」——字符数不是字节数
      · 增量注释：「（差 1001 B ＝ claims 数组本身）」——是差值不是身
    """
    s = _clean_line_for_numbers(line)
    out = []
    for m in _NUM_SCAN_RE.finditer(s):
        n = int(m.group(1).replace(',', ''))
        if n < BYTES_MIN:
            continue
        pos = m.start(1)
        if _is_threshold(line, pos):
            continue
        if _is_char_count(line, pos, pos + len(m.group(1))):
            continue
        if _is_delta(line, pos):
            continue
        out.append((n, pos))
    return out


def _is_threshold(line: str, pos: int) -> bool:
    """该数字是不是「门槛/阈值」而不是真身字节数。

    实测踩过的坑：`| 作品字节数 | **62577 B**（门槛 > 10240 B） |`
    —— 同一行里有两个四位数，取错就是差 5 万字节的假阳性。
    """
    pre = line[max(0, pos - 12):pos]
    return bool(re.search(r"门槛|阈值|至少|大于|小于|超过|不少于|不超过|下限|上限|"
                          r">|<|≥|≤|必须|应≥|应>|不得", pre))


def _is_char_count(line: str, pos: int, numend: int) -> bool:
    """数字的单位是「字符」而非字节（`45,783 字符` ≠ 字节数）。"""
    return bool(re.match(r"\s*字符", line[numend:numend + 8]))


def _is_delta(line: str, pos: int) -> bool:
    """数字是「差值/增量」而不是身（`（差 1001 B ＝ …）`）。"""
    pre = line[max(0, pos - 12):pos]
    return bool(re.search(r"(?:差|相差|净增|增量|减少|增加|多了|少了|变化)\s*[=约]?\s*$", pre))


def _state_marker(line: str, pos: int):
    """该数字是「终态值」还是「历史值」：返回 'final' / 'old' / None。

    实测踩过的坑：`| 作品字节数 | 71,978 B | 71,937 B |` 与
    `（修复后 54,602 字节；修复前 54,651 字节）`——同一行两个数，
    取哪个要看它是改前还是改后，不能一律取最后一个。
    """
    before = line[max(0, pos - 12):pos]
    after = line[pos:pos + 10]
    if re.search(_STATE_FINAL_RE, before) or re.search(_STATE_FINAL_RE, after):
        return 'final'
    if re.search(_STATE_OLD_RE, before) or re.search(_STATE_OLD_RE, after):
        return 'old'
    return None


def _choose_line_value(line: str, vals):
    """一行里挑出「那一个」字节数。返回 (值, 位置) 或 None。

    规则（按序）：
      1. 只有一个「终态」标记值（修复后/终稿/成品/落盘…）→ 取它
      2. 只有一个「历史」标记值（修复前/初稿/接手时…）→ 取**非**历史值的那个
      3. 其余（同一行两列：旧值 | 新值）→ 取**最后**一个
    """
    if not vals:
        return None
    if len(vals) == 1:
        return vals[0]
    marks = [_state_marker(line, pos) for _v, pos in vals]
    finals = [v for v, m in zip(vals, marks) if m == 'final']
    if len(finals) == 1:
        return finals[0]
    olds = [v for v, m in zip(vals, marks) if m == 'old']
    if len(olds) == 1:
        rest = [v for v, m in zip(vals, marks) if m != 'old']
        if rest:
            return rest[0]
    return vals[-1]


def byte_candidates(report_text: str, slug: str):
    """抽取报告里「与该作品相关」的字节数声明候选。

    判定顺序（先命中者优先）：
      1. 关键词在数字前：「作品落盘 62,376 字节」→ 取关键词前的数字
      2. 关键词在数字后：「字节数 62,577」「作品字节数 | **62577 B**」→ 取关键词后的数字
      3. 兜底：本行点名本作品文件（`…/<slug>.html`）→ 取本行第一个像字节数的数字

    排除：报告自身、外部资源（字体/缩略图/截图/http）、别件作品。
    优先级：作品级关键词 > 泛关键词 > 兜底；同级取**行号靠前**的那条
    （报告的正式声明通常在开头，正文里的历史字节数是回忆，不是声明）。

    2026-12-08 新增 `col`：该声明数字在行内的起始列（0 基）。
    只给字节数回填用（要把声明值就地改成实测值），**不参与排序与判定**，
    因此判定口径与阈值一字未动。
    """
    out = []
    for i, line in enumerate(report_text.splitlines(), 1):
        others = {m.group(1) for m in _WORK_PATH_ANY_RE.finditer(line)} - {slug}
        # 本行点名本作品文件，且**不是** .bak/.part 备份
        clean_self = bool(re.search(re.escape(slug) + r'\.html(?![\w.\-])', line))
        self_file = bool(re.search(re.escape(slug) + r'\.html', line))
        self_named = slug in line
        if others and not (self_file or self_named):
            continue                       # 本行只提到别的作品
        if ".bak" in line and not clean_self:
            continue                       # 这一行说的是备份件，不是成品
        # 主体贴近判定用**去路径版**：否则路径尾部的 ".html" 会假命中「html」，
        # 把「接手时作品文件 … = 80,010 B」误判成「这条在说作品本体」。
        cleaned = _clean_line_for_numbers(line)
        line_vals = _line_byteish_values(line)
        chosen = _choose_line_value(line, line_vals)
        hit_here = False
        for km in _BYTE_KEY_RE.finditer(line):
            kw = km.group(0)
            pre = line[max(0, km.start() - 30):km.start()]
            if _REPORT_BEFORE_RE.search(pre):
                continue                   # 报告自己的字节数
            post = line[km.end():km.end() + 60]
            m = _NUM_AFTER_RE.match(post)
            if m:
                val, numpos = m.group(1), km.end() + m.start(1)
            else:
                m2 = _NUM_BEFORE_RE.search(pre)
                if not m2:
                    continue
                val, numpos = m2.group(1), km.start() - len(m2.group(0))
            n = int(val.replace(',', ''))
            if n < BYTES_MIN:
                continue                   # 行数/条数，不是字节数
            numend = numpos + len(val)
            subject = line[max(0, numpos - 40):numpos]
            # 「本报告自己的旧稿/占位稿」→ 说的不是作品本体
            if (re.search(r"报告|本文|占位稿|备份稿|改前", subject)
                    and not re.search(r"作品|成品|正文|页面|单文件", subject)):
                continue
            if not (self_file or self_named) and _NOT_SUBJECT_RE.search(subject):
                continue                   # 说的是别的文件
            # 同一行有多个字节数（`| 旧值 | 新值 |`、`修复后 X；修复前 Y`）
            # → 取该行**认定的**那一个（终态优先，否则取最后一个）
            if chosen and chosen[0] != n and any(v == n for v, _ in line_vals):
                n, numpos = chosen
                numend = numpos + len(f"{n:,}") if f"{n:,}" in line else numpos + len(str(n))
            prio = _BYTE_KEY_PRIORITY.get(kw, 60)
            near = cleaned[max(0, numpos - _SUBJECT_NEAR_BEFORE):numend + _SUBJECT_NEAR_AFTER]
            if _SUBJECT_POS_RE.search(near):
                prio += 15                 # 主体明说是作品/成品
            hit_here = True
            out.append({'value': n, 'line': i, 'keyword': kw, 'prio': prio,
                        'col': numpos,
                        'snippet': line.strip()[:160]})
        if not hit_here and clean_self:
            n, numpos = _first_byteish_number(line)
            if n:
                numend = numpos + len(f"{n:,}") if f"{n:,}" in line else numpos + len(str(n))
                near = cleaned[max(0, numpos - _SUBJECT_NEAR_BEFORE):numend + _SUBJECT_NEAR_AFTER]
                prio = 40 + (15 if _SUBJECT_POS_RE.search(near) else 0)
                out.append({'value': n, 'line': i, 'keyword': '本行点名作品文件',
                            'prio': prio, 'col': numpos,
                            'snippet': line.strip()[:160]})
    return out


def declared_work_bytes(report_text: str, slug: str):
    """报告为该作品声明的字节数（正式口径）。返回 (value|None, detail|None)。"""
    cands = byte_candidates(report_text, slug)
    if not cands:
        return None, None
    cands.sort(key=lambda c: (-c['prio'], c['line']))
    return cands[0]['value'], cands[0]


def code_near_work(root: str, day: str, slug: str):
    """从选题库归档里取「离该作品最近」的编号（**备用**口径）。

    12-06 选题库的 `### 选题1：…` 标题里**没有**编号（编号只在「派单登记」
    段与摘要行出现），旧的「标题取编号」口径取不到 #511。
    这里补一条：**作品路径出现处 ±8 行内最近的 `#NNN`**。
    只用于展示（旧 `code` 字段口径不动，两条并存不互相覆盖）。
    """
    root = repo_root(root)
    for d in _archive_dirs(root):
        p = os.path.join(d, "选题库-" + day + ".md")
        if not os.path.exists(p):
            continue
        lines = _read(p, 2000000).splitlines()
        best = None
        for i, line in enumerate(lines):
            if slug not in line:
                continue
            for j in range(max(0, i - 8), min(len(lines), i + 9)):
                m = _CODE_NEAR_RE.search(lines[j])
                if m:
                    dist = abs(j - i)
                    if best is None or dist < best[0]:
                        best = (dist, m.group(1))
        if best:
            return best[1]
    return None


# ── 存量豁免名单 ─────────────────────────────────────────────────
def load_claims_exempt(root: str) -> set:
    """读存量豁免名单（与 build_manifest.py 的 claims 闸门同源）。读不到返回空集。"""
    root = repo_root(root)
    for base in (os.path.join(root, "tools"), os.path.dirname(os.path.abspath(__file__))):
        p = os.path.join(base, CLAIMS_BASELINE_FILE)
        if not os.path.exists(p):
            continue
        try:
            with open(p, encoding="utf-8") as fh:
                data = json.load(fh)
        except (OSError, ValueError):
            continue
        files = data.get("files") if isinstance(data, dict) else data
        if isinstance(files, list):
            return {f for f in files if isinstance(f, str)}
    return set()


def claims_exempt(rel_path: str, day: str, exempt_set: set) -> bool:
    """该作品是否豁免 claims 硬判定：命中存量名单，或作品日期早于生效日。"""
    if rel_path and rel_path in exempt_set:
        return True
    return bool(day) and day < CLAIMS_GATE_FROM


# ── 作品级：claims 条数 ──────────────────────────────────────────
def claims_count(path: str):
    """返回 claims 声明块的条数；无声明块或 JSON 不可解析时返回 None。"""
    m = _CLAIMS_RE.search(_read_cached(path, 4000000))
    if not m:
        return None
    try:
        data = json.loads(m.group(1))
    except (ValueError, TypeError):
        return None
    if isinstance(data, list):
        return len(data)
    if isinstance(data, dict):
        for k in ("claims", "items", "list", "data"):
            if isinstance(data.get(k), list):
                return len(data[k])
        return 0
    return None


# ── 作品级：占位标记 ─────────────────────────────────────────────
# 否定豁免（2026-12-22 第 22 期例会裁定）：见模块头「否定豁免」。
_NEG_WINDOW = 10   # 槽位词左右各看 10 字符（派单口径：紧邻 10 字符内）
# 否定量词只认**量化写法**；裸 0 / 非零计数不在此列（照判，不豁免）。
_NEG_QUANT_RE = re.compile(
    r"(?:计数|计为|共计|合计|共|残留|出现|命中|检出|清零|归零)\s*[:：=＝]?\s*0"
    r"|[:：=＝]\s*0"
    r"|(?<![\d.,])0\s*(?:处|个|条|次|项|字)"
    r"|无(?:残留|占位|待填|占字段|标记|命中|记录|字段)"
    r"|未(?:出现|见|检出|命中|残留|发现|有)"
)
# 硬边界字符：空行（段落界，成对 \n）与句末标点 —— 窗口不越过它们
_NEG_SENTENCE_END = "。！？!?"
_NEG_PARA = "\n"


def _neg_window(text: str, s: int, e: int) -> str:
    """槽位词 text[s:e] 的否定量词判定窗口：左右各 _NEG_WINDOW 字符。

    可跨单个换行与表格竖线（同句/紧邻口径）；撞上空行或句末标点即裁断——
    上一段的「0 处」救不了这一段的真占位。
    """
    lo = max(0, s - _NEG_WINDOW)
    hi = min(len(text), e + _NEG_WINDOW)
    # 左：在 [lo, s) 内找最近的硬边界，裁到边界之后
    for i in range(s - 1, lo - 1, -1):
        c = text[i]
        if c in _NEG_SENTENCE_END:
            lo = i + 1
            break
        if c == _NEG_PARA and i > 0 and text[i - 1] == _NEG_PARA:
            lo = i + 1
            break
        # 单个 \n：不裁（可跨行），继续向左
    # 右：在 [e, hi) 内找最近的硬边界，裁到边界之前
    for i in range(e, hi):
        c = text[i]
        if c in _NEG_SENTENCE_END:
            hi = i
            break
        if c == _NEG_PARA and i + 1 < len(text) and text[i + 1] == _NEG_PARA:
            hi = i
            break
    return text[lo:hi]


def _slot_negated(text: str, s: int, e: int) -> bool:
    """槽位词 text[s:e] 是否落在否定量词窗口内（是 → 该次命中豁免）。"""
    return bool(_NEG_QUANT_RE.search(_neg_window(text, s, e)))


def count_placeholders(text: str) -> int:
    """数「占字段槽」的占位标记次数（见模块头「占位标记的判定口径」）。

    否定式自证（如「（待填充） | 0 处」「（占位） | 计数：0 处」）不计数——
    见模块头「否定豁免」；真占位照计。
    """
    n = 0
    for pat in _SLOT_PATTERNS:
        for m in pat.finditer(text):
            s, e = m.span("m")
            if s > 0 and re.match(_CJK, text[s - 1]):
                continue
            if e < len(text) and re.match(_CJK, text[e]):
                continue
            if _slot_negated(text, s, e):
                continue          # 否定式自证：不是未填槽位
            n += 1
    return n


# ── 编号 → 作品（选题库归档，按「选题块」解析）────────────────────
def _archive_dirs(root: str):
    """选题库归档目录候选。第一个命中即用（旧路径保留兼容）。"""
    cands = [
        os.path.normpath(os.path.join(root, "..", "knowledge", "memory", "archive")),
        os.path.normpath(os.path.join(root, "..", "knowledge", "memory")),
        os.path.normpath(os.path.join(root, "..", "..", "knowledge", "memory", "archive")),
    ]
    env = os.environ.get("TOPIC_ARCHIVE_DIR")
    if env:
        cands.insert(0, os.path.normpath(env))
    seen, out = set(), []
    for c in cands:
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out


def _parse_codes(txt: str) -> dict:
    """按「选题块」解析 `编号 -> 作品文件名集合`。

    只认**标题行**里的编号，块内第一个作品路径即该题交付物。
    若跨行乱取编号，会把 A 题的编号配到 B 题的作品上——报告互相顶替的根因。
    """
    out = {}
    for blk in re.split(r'(?m)^(?=###\s)', txt):
        if not blk.strip():
            continue
        head = blk.splitlines()[0]
        m = re.search(r'#\s?(\d{3})', head)
        if not m:
            continue
        pm = _WORK_PATH_RE.search(blk)
        if not pm:
            continue
        out.setdefault(m.group(1), set()).add(pm.group(2))
    return out


def codes_for_day(root: str, day: str):
    """从选题库归档里取该日的「编号 -> 交付作品文件名」映射（可选，缺文件不报错）。"""
    out = {}
    for d in _archive_dirs(root):
        p = os.path.join(d, "选题库-" + day + ".md")
        if not os.path.exists(p):
            continue
        out.update(_parse_codes(_read(p, 2000000)))
        if out:
            break
    return out


# ── 报告索引与匹配 ───────────────────────────────────────────────
def report_records(notes_dir: str, day: str = None):
    """notes/ 下所有「交付报告」文件的索引。"""
    out = []
    if not os.path.isdir(notes_dir):
        return out
    if day is None:
        day = os.path.basename(os.path.dirname(os.path.abspath(notes_dir)))
    for name in sorted(os.listdir(notes_dir)):
        if not name.endswith(".md") or REPORT_KEYWORD not in name:
            continue
        p = os.path.join(notes_dir, name)
        try:
            sz = os.path.getsize(p)
        except OSError:
            sz = 0
        txt = _read_cached(p)
        declared = {}
        for m in _WORK_PATH_RE.finditer(txt):
            declared.setdefault(m.group(1), set()).add(m.group(2))
        codes = set(_CODE_RE.findall(name))
        codes |= set(re.findall(r'#\s?(\d{3})', txt[:4000]))
        out.append({
            "name": name, "path": p, "bytes": sz,
            "declared": declared,          # {日期: {slug,...}} 正文自述的作品
            "codes": codes,                # 文件名/标题里的编号
            "day": day,
        })
    return out


def _slug_tokens(slug: str):
    """slug 的区分性词元（长度 ≥ 5、含字母）。"""
    toks = set()
    for t in re.split(r'[^0-9A-Za-z]+', slug):
        if len(t) >= 5 and re.search(r'[A-Za-z]', t):
            toks.add(t.lower())
    return toks


def build_match_index(notes_dir: str, day: str, code_map=None, works_slugs=None):
    """建立「作品 slug -> 报告路径列表」索引（一次扫描，供当日全部作品复用）。

    works_slugs: 当日作品 slug 集合，用于 A4 关键词唯一性判定。
    """
    records = report_records(notes_dir, day)
    code_map = code_map or {}
    # 编号 -> slug（只保留唯一指向；同一编号指向多件则放弃该编号）
    code2slug = {}
    for code, slugs in code_map.items():
        if len(slugs) == 1:
            code2slug[code] = next(iter(slugs))
    # 关键词 -> slug（只保留唯一归属）
    kw2slug = {}
    if works_slugs:
        for slug in works_slugs:
            for tok in _slug_tokens(slug):
                kw2slug.setdefault(tok, set()).add(slug)
    kw2slug = {k: next(iter(v)) for k, v in kw2slug.items() if len(v) == 1}

    index = {}
    for rec in records:
        name = rec["name"]
        same_day = rec["declared"].get(day) or set()
        for slug in works_slugs or []:
            hit = False
            why = ""
            if slug in name:
                hit, why = True, "A1 文件名含 slug"
            elif len(same_day) == 1 and slug in same_day:
                hit, why = True, "A2 正文自述且同日唯一"
            else:
                for code in rec["codes"]:
                    if code2slug.get(code) == slug:
                        hit, why = True, "A3 编号唯一指向"
                        break
                if not hit and name.startswith(day):
                    for tok in _slug_tokens(slug):
                        if tok in name.lower() and kw2slug.get(tok) == slug:
                            hit, why = True, "A4 日期前缀+关键词唯一"
                            break
            if hit:
                index.setdefault(slug, []).append({"path": rec["path"], "name": name,
                                                  "bytes": rec["bytes"], "why": why})
    return index, records


def match_reports(notes_dir: str, slug: str, code_map=None, code=None, day=None,
                  index=None, works_slugs=None):
    """返回与该作品匹配的报告路径列表（兼容旧调用签名）。"""
    if index is None:
        if day is None:
            day = os.path.basename(os.path.dirname(os.path.abspath(notes_dir)))
        index, _ = build_match_index(notes_dir, day, code_map, works_slugs or {slug})
    hits = index.get(slug) or []
    return sorted({h["path"] for h in hits})


# ── 当日索引缓存（notes/ 目录内容变化时自动重建）────────────────
_DAY_INDEX_CACHE = {}


def _notes_stamp(notes_dir: str):
    """notes/ 目录指纹：文件名 + mtime + 字节数。变了就重建索引。"""
    if not os.path.isdir(notes_dir):
        return ()
    out = []
    for name in sorted(os.listdir(notes_dir)):
        try:
            st = os.stat(os.path.join(notes_dir, name))
            out.append((name, st.st_mtime_ns, st.st_size))
        except OSError:
            out.append((name, 0, 0))
    return tuple(out)


def day_index(root: str, day: str):
    """当日「作品 slug -> 匹配报告列表」索引（进程内缓存，notes/ 变了就重建）。"""
    root = repo_root(root)
    notes_dir = os.path.join(root, "works", day, "notes")
    stamp = _notes_stamp(notes_dir)
    key = (root, day)
    hit = _DAY_INDEX_CACHE.get(key)
    if hit is not None and hit[0] == stamp:
        return hit[1]
    works = _day_works(root, day)
    slugs = {work_slug(n) for _s, n, _p, _r in works}
    code_map = codes_for_day(root, day)
    index, _records = build_match_index(notes_dir, day, code_map, slugs)
    _DAY_INDEX_CACHE[key] = (stamp, index)
    return index


def match_work_reports(root: str, day: str, slug: str):
    """某日某作品匹配到的报告记录列表（每条含 path / name / bytes / why）。"""
    return day_index(root, day).get(slug) or []


# ── 产出存在性口径（2026-12-24 技枢运维单 · 第 23 期例会裁定）─────
# 为什么加在这个模块：本模块是**交付留痕判定的唯一口径**，不许在别处复制。
#   auto_maintain.py 的「零产出检测」（在途作品单过了 12h 初稿纪律仍无产出）
#   要判「产出在不在」，判据必须与派单正文一致：
#     ① 交付路径所在目录有 >10KB 的作品文件（派单：初稿须 >10KB）
#     ② 同日 notes/ 下有交付报告（派单：验收只看盘上产物）
#   门槛与本模块同源，避免两处各写一套数漂移。
MIN_WORK_BYTES = 10240          # 10KB（派单「初稿须 >10KB」口径）


def has_deliverable_output(root: str, day: str, work_rel: str, code: str = None):
    """产出存在性判定 → (has_work, has_report)。

    work_rel 形如 ``works/2026-12-24/research/2026-12-24-xxx.html``（相对展厅根）。
    code 是该作品单的编号（HEARTBEAT_STATUS「执行中」表第 1 列），可为空。

    · has_work   = 交付路径那支文件 >MIN_WORK_BYTES，或同目录另有 >MIN_WORK_BYTES 的作品
    · has_report = 同日 notes/ 下有报告认领了这支作品：
                   文件名含 slug／正文提到作品文件名／正文提到该编号
                   （对应本模块的匹配层 A1／A2／A3 —— 报告在、但作品还没落盘也算有产出）
    只读：不写、不改名、不删除任何文件。
    """
    root = repo_root(root)
    work_path = os.path.join(root, work_rel)
    work_dir = os.path.dirname(work_path)
    base = os.path.basename(work_rel)
    slug = work_slug(base)

    # ── 作品本体 ──
    # 口径：**这一单自己的产出**。不按「同目录任意作品」算 ——
    #   同一天同目录常有别的作品，若按目录整体算，任何单都不会被判零产出
    #   （实测：works/2026-12-24/research/ 里已有 #557 的成品，
    #     若按目录算，任何指向该目录的未完成单都会被误判为「有产出」）。
    # 例外：文件名带本单特征词（slug 去日期后的前 3 段）且 >10KB 的文件也算本单的产出
    #   （作者把文件名写得不完全一致时的兜底）。
    distinctive = "-".join(slug.split("-")[3:6])
    has_work = False
    try:
        if os.path.isfile(work_path) and os.path.getsize(work_path) > MIN_WORK_BYTES:
            has_work = True
    except OSError:
        pass
    if not has_work and distinctive and os.path.isdir(work_dir):
        try:
            for f in os.listdir(work_dir):
                if not f.endswith(".html") or distinctive not in f:
                    continue
                try:
                    if os.path.getsize(os.path.join(work_dir, f)) > MIN_WORK_BYTES:
                        has_work = True
                        break
                except OSError:
                    continue
        except OSError:
            pass

    # ── 交付报告 ──
    has_report = False
    notes_dir = os.path.join(root, "works", day, "notes")
    if os.path.isdir(notes_dir):
        try:
            names = [f for f in os.listdir(notes_dir) if f.endswith(".md")]
        except OSError:
            names = []
        # 编号只认「#编号」写法：裸数字会撞上字节数（如 9,999B）
        code_re = None
        if code:
            code_re = re.compile(r"#\s*%s(?!\d)" % re.escape(code))
        for f in names:
            p = os.path.join(notes_dir, f)
            if slug in f or base in f:
                has_report = True
                break
            try:
                with open(p, encoding="utf-8", errors="ignore") as fh:
                    txt = fh.read(200000)
            except OSError:
                continue
            if base in txt or (code_re is not None and code_re.search(txt)):
                has_report = True
                break
    return has_work, has_report


# ── 报告级分级 ───────────────────────────────────────────────────
def classify(paths):
    """按最「合格」的那份定级：任一报告 ok 即 ok。返回 (state, 最大字节数)。

    报告级不合格有三种：
      missing  没有匹配报告
      stub     字节数不足（< STUB_BYTES）**或** 正文仍是占位骨架
      noimp    够长且不是骨架，但全文不含 "impeccable"，
               **或**留痕段落里是报错文本（REPORT_ERROR_MARKERS）
    """
    if not paths:
        return "missing", 0
    best = "missing"
    mx = 0
    for p in paths:
        try:
            sz = os.path.getsize(p)
        except OSError:
            continue
        mx = max(mx, sz)
        txt = _read_cached(p)
        low = txt.lower()
        ph = count_placeholders(txt)
        err = report_error_marker(txt)
        if sz >= STUB_BYTES and "impeccable" in low and ph == 0 and not err:
            best = "ok"
            break
        if sz < STUB_BYTES or ph > 0:
            if best == "missing":
                best = "stub"
        elif "impeccable" not in low or err:
            if best != "ok":
                best = "noimp"
    return best, mx


# ── 当日分析 ─────────────────────────────────────────────────────
def _day_works(root: str, day: str):
    """当日作品：(kind, name, path, rel)。排除 .bak / .part / 隐藏文件。"""
    out = []
    base = os.path.join(root, "works", day)
    for sub in ("research", "creative"):
        d = os.path.join(base, sub)
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            if not name.endswith(".html") or ".bak" in name or ".part" in name:
                continue
            if name.startswith("."):
                continue
            out.append((sub, name, os.path.join(d, name),
                        f"works/{day}/{sub}/{name}"))
    return out


def _day_match_index(root: str, day: str):
    """当日作品 + 报告匹配索引（判定与字节回填**共用同一份口径**）。

    2026-12-08 新增：字节回填必须改的是**判定实际读的那份报告**，
    否则会出现「回填了 A 报告、判定读的是 B 报告」的错位。
    故把 analyze_day 的匹配装配抽成这个函数，两边共用，零漂移。
    """
    root = repo_root(root)
    works = _day_works(root, day)
    slugs = {work_slug(n) for _s, n, _p, _r in works}
    code_map = codes_for_day(root, day)
    notes_dir = os.path.join(root, "works", day, "notes")
    index, records = build_match_index(notes_dir, day, code_map, slugs)
    return works, code_map, index


def analyze_day(root: str, day: str):
    """分析某日作品：报告匹配 + 作品级硬判定。返回 (rows, agg, index)。"""
    root = repo_root(root)
    works, code_map, index = _day_match_index(root, day)
    slug2code = {}
    for c, ss in code_map.items():
        for s in ss:
            slug2code.setdefault(s, c)
    exempt_set = load_claims_exempt(root)

    res = []
    for sub, name, path, rel in works:
        slug = work_slug(name)
        hits = index.get(slug) or []
        hit_paths = [h["path"] for h in hits]
        report_state, size = classify(hit_paths)
        # 留痕段落是否为报错文本（2026-12-19 第 2 项）—— 供 why 与汇总计数用
        rep_err = None
        for _p in hit_paths:
            _m = report_error_marker(_read_cached(_p))
            if _m:
                rep_err = _m
                break
        if report_state != "noimp":
            rep_err = None          # 只在被判 noimp 时计账，避免把 ok 件算进去

        cc = claims_count(path)
        exempt = claims_exempt(rel, day, exempt_set)
        claims_ok = True if exempt else (cc is not None and cc >= CLAIMS_MIN)
        ph = count_placeholders(_read_cached(path, 4000000))
        rep_ph = max([count_placeholders(_read_cached(p)) for p in hit_paths], default=0)

        # ── 报告声明字节数 vs 成品实测字节数（2026-12-06 新增，只报不判失败）
        actual_bytes = os.path.getsize(path)
        declared_bytes = None
        bytes_detail = None
        bytes_diff = None
        bytes_advice = None
        if hit_paths:
            rep_txt = _read_cached(hit_paths[0])
            declared_bytes, bytes_detail = declared_work_bytes(rep_txt, slug)
            if declared_bytes is not None:
                bytes_diff = declared_bytes - actual_bytes
                if bytes_diff != 0 and abs(bytes_diff) > BYTES_ADVICE_THRESHOLD:
                    bytes_advice = (
                        f"报告声明 {declared_bytes:,} B，作品实测 {actual_bytes:,} B，"
                        f"差 {bytes_diff:+,} B：报告应在作品最后一次落盘之后写，"
                        f"或用 `stat -c%s` 重测")

        if report_state == "missing":
            state, why = "missing", "无匹配交付报告"
        elif not claims_ok:
            state = "missing"
            why = ("claims 声明块缺失或不可解析" if cc is None
                   else f"claims 声明块条数 {cc} < {CLAIMS_MIN}")
        elif ph > 0:
            state, why = "stub", f"作品正文占位标记 {ph} 处"
        elif report_state == "stub":
            state, why = "stub", (f"交付报告仅 {size}B < {STUB_BYTES}B" if rep_ph == 0
                                  else f"交付报告仍是占位骨架（占位标记 {rep_ph} 处）")
        elif report_state == "noimp":
            state = "noimp"
            why = (f"交付报告留痕段落含报错文本（{rep_err}）" if rep_err
                   else "交付报告无 impeccable 记录")
        else:
            state, why = "ok", "合格"

        res.append({
            "day": day, "kind": sub, "file": rel, "slug": slug,
            "code": slug2code.get(slug),
            "code_near": code_near_work(root, day, slug),
            "state": state, "why": why,
            "report_state": report_state, "report_size": size,
            "report_error_text": rep_err,
            "claims_count": cc, "claims_ok": claims_ok, "claims_exempt": exempt,
            "placeholder_hits": ph, "report_placeholders": rep_ph,
            "match_why": sorted({h["why"] for h in hits}),
            "reports": [h["name"] for h in hits],
            # 字节数一致性（只报不判失败）
            "declared_bytes": declared_bytes,
            "actual_bytes": actual_bytes,
            "bytes_diff": bytes_diff,
            "bytes_mismatch": (declared_bytes is not None and bytes_diff != 0),
            "bytes_source": (f"{bytes_detail['keyword']}@L{bytes_detail['line']}"
                             if bytes_detail else None),
            "bytes_advice": bytes_advice,
        })
    agg = {k: sum(1 for r in res if r["state"] == k)
           for k in ("ok", "missing", "stub", "noimp")}
    agg["total"] = len(res)
    agg["claims_bad"] = sum(1 for r in res if not r["claims_ok"] and not r["claims_exempt"])
    # 留痕段落是报错文本而被判 noimp 的件数（2026-12-19 第 2 项，供复查）
    agg["report_error_text"] = sum(1 for r in res if r.get("report_error_text"))
    agg["placeholder_bad"] = sum(1 for r in res if r["placeholder_hits"] > 0)
    agg["bytes_declared"] = sum(1 for r in res if r["declared_bytes"] is not None)
    agg["bytes_mismatch"] = sum(1 for r in res if r["bytes_mismatch"])
    agg["bytes_advice"] = sum(1 for r in res if r["bytes_advice"])
    return res, agg, index


# ── 字节数回填（2026-12-08 技枢运维单）──────────────────────────────
# 背景：12-07 实测近 7 日 12 件作品里 **9 件失真**，其中 8 件差值恒为 −3,448B。
# 成因不是作者写错：作品在**报告落盘之后**又被 autopublish 阶段 5.5 改写 ——
#   ① add_backlink.py         注入返回链（每件稳定增约 3.4KB）
#   ③ refresh_archive_bar.py  回填档案条（断言数/件数随 claims 变）
# 而旧口径只判「报告存在＋含 impeccable＋≥1200B」，**从不比对字节数**，
# 于是报告里的声明值从此与成品脱节。
#
# 12-06 有人建议把 bytes_mismatch 升为「判失败」，**已被撤回**
# （会误伤 75% 正常件）。裁定两条：
#   ① bytes_mismatch 保持「只报不判失败」——本节**没有改任何判定口径与阈值**
#   ② 正解是工具侧在注入后回填报告中的成品字节数 ← **本节实现这一条**
#
# 回填契约：
#   · **幂等** —— 声明值 == 实测值时一个字节都不动（第二次跑零改动、零备份）
#   · **不抹痕迹** —— 改写处留一行 HTML 注释标记（原声明 / 实测 / ISO 时间戳）
#   · **备份** —— 改写**前后各落一份** `.bak` 到 `works/<日>/notes/`
#                  （作品目录 research/creative/ 里不留任何备份）
#   · **只动 bytes 字段** —— ok / missing / stub / noimp / claims_bad /
#                  placeholder_bad 的口径与阈值一字未改
BACKFILL_MARKER = "bytes-backfilled"
_NUM_TOKEN_RE = re.compile(r"\d[\d,]*")
_FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")


def _fmt_bytes_like(original: str, value: int) -> str:
    """按原声明的书写风格格式化新值（原值带千分位 → 新值也带，反之不带）。"""
    return f"{value:,}" if "," in original else str(value)


def _fenced_line_set(lines):
    """围栏代码块内的行号集合（含围栏行本身）。

    只为一件事服务：**不把报告里原样抄录的命令输出当成声明去改写**。
    实测踩过的坑：`ls -l` 的原始输出（`-rw-r--r-- 1 root root 62577 Dec  6 00:33 …`）
    落在围栏代码块里，它是**当时的事实**，改了就等于伪造验收证据。
    """
    out = set()
    open_ch = None
    for i, line in enumerate(lines):
        m = _FENCE_RE.match(line)
        if open_ch is None:
            if m:
                open_ch = m.group(1)[0]
                out.add(i)
            continue
        out.add(i)
        if m and m.group(1)[0] == open_ch:
            open_ch = None
    return out


def _number_span(line_text: str, col, value: int):
    """(col) 处那个数字的精确文本区间 (start, end)；定位不到返回 (None, None)。"""
    if col is None or col < 0 or col > len(line_text):
        return None, None
    m = _NUM_TOKEN_RE.match(line_text, col)
    if m and int(m.group(0).replace(",", "")) == value:
        return m.start(), m.end()
    lo = max(0, col - 60)
    hi = min(len(line_text), col + 60)
    for mm in _NUM_TOKEN_RE.finditer(line_text, lo, hi):
        if int(mm.group(0).replace(",", "")) == value:
            return mm.start(), mm.end()
    return None, None


def _backfill_insert_at(lines, idx: int) -> int:
    """标记行的插入下标。

    声明行若是 markdown 表格行（以 `|` 开头），标记插到**整张表之后**：
    HTML 注释插在表格中间会把表格截断（GFM 遇非表格行即断表）。
    """
    if 0 <= idx < len(lines) and lines[idx].lstrip().startswith("|"):
        j = idx + 1
        while j < len(lines) and lines[j].lstrip().startswith("|"):
            j += 1
        return j
    return idx + 1


def backfill_bytes(root: str, recent_days: int = 7, dry: bool = False, days=None):
    """把交付报告里声明的成品字节数回填为成品实测字节数（幂等）。

    改哪些位置（口径与 `byte_candidates` 严格一致，不另立一套「什么算声明」）
    ------------------------------------------------------------------
      · **主声明**（优先级最高的那条候选）—— 总是改（它是口径认定的声明）
      · **同值复述**（值 == 主声明值、且不在围栏代码块里的其它候选）—— 一并改
        （报告的验收清单表里常把同一个数再写一遍，不改就等于留了个失真）
      · **不同值的历史数**（如「接手时 80,010 B」）—— **不动**
        （它是制作过程的事实，改了等于伪造制作记录）
      · **围栏代码块里的 `ls -l` 原始输出** —— **不动**
        （原样引用的命令输出，改了等于伪造验收证据）

    只改 bytes 字段的**取值**，不改任何判定口径。
    返回 {"summary": {...}, "changed": [...], "unresolved": [...]}。
    """
    root = repo_root(root)
    if days is None:
        all_days = sorted(os.path.basename(p)
                          for p in glob.glob(os.path.join(root, "works", "20*"))
                          if os.path.isdir(p))
        days = all_days[-recent_days:]
    changed, unresolved = [], []
    for day in days:
        works, _code_map, index = _day_match_index(root, day)
        for _sub, name, path, rel in works:
            slug = work_slug(name)
            hits = index.get(slug) or []
            if not hits:
                continue
            # ⚠️ 必须改的是**判定实际读的那份报告**（hits[0]，与 analyze_day 同源）
            report_path = hits[0]["path"]
            txt = _read_cached(report_path)
            cands = byte_candidates(txt, slug)
            if not cands:
                continue
            cands.sort(key=lambda c: (-c["prio"], c["line"]))
            actual = os.path.getsize(path)
            canonical = cands[0]
            declared = canonical["value"]
            if declared == actual:
                continue                      # 已一致 → 幂等：不动文件、不落备份
            lines = txt.split("\n")
            fenced = _fenced_line_set(lines)
            # 目标清单：主声明 + 同值复述（排除围栏代码块里的原始命令输出）
            targets = [canonical]
            for c in cands[1:]:
                if c["value"] != declared:
                    continue                  # 不同值 = 历史值/别的文件 → 不动
                if (c["line"] - 1) in fenced:
                    continue                  # 原样抄录的命令输出 → 不动
                targets.append(c)
            spans = []
            for c in targets:
                li = c["line"] - 1
                if li < 0 or li >= len(lines):
                    continue
                s, e = _number_span(lines[li], c.get("col"), c["value"])
                if s is None:
                    continue
                spans.append((li, s, e, c))
            if not spans:
                unresolved.append({"file": rel, "why": "定位不到声明数字"})
                continue
            # ① 先把数字改掉（自下而上、同行自右向左，行号与列号都不漂）
            for li, s, e, c in sorted(spans, key=lambda x: (-x[0], -x[1])):
                old_text = lines[li][s:e]
                new_text = _fmt_bytes_like(old_text, actual)
                lines[li] = lines[li][:s] + new_text + lines[li][e:]
            # ② 再插标记行（一次性组装，避免插入导致的行号漂移）
            ts = datetime.datetime.now().astimezone().isoformat()
            after = {}
            for li, s, e, c in sorted(spans, key=lambda x: (-x[0], -x[1])):
                marker = ("<!-- %s: %s %s L%d 原声明 %s 实测 %s -->"
                          % (BACKFILL_MARKER, ts, slug, c["line"],
                             c["value"], actual))
                pos = _backfill_insert_at(lines, li)
                after.setdefault(pos - 1, []).append(marker)
            new_lines = []
            for i, line in enumerate(lines):
                new_lines.append(line)
                for m in after.get(i, []):
                    new_lines.append(m)
            new_txt = "\n".join(new_lines)
            item = {"file": rel, "report": report_path, "day": day,
                    "declared": declared, "actual": actual,
                    "line": canonical["line"], "targets": len(spans),
                    "markers": [m for ms in after.values() for m in ms]}
            if dry:
                item["dry"] = True
                changed.append(item)
                continue
            notes_dir = os.path.dirname(report_path)
            base = os.path.basename(report_path)
            stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
            bak_pre = os.path.join(notes_dir, base + ".bak." + stamp + ".pre")
            bak_post = os.path.join(notes_dir, base + ".bak." + stamp + ".post")
            with open(bak_pre, "w", encoding="utf-8") as fh:
                fh.write(txt)                  # 改写前
            with open(report_path, "w", encoding="utf-8") as fh:
                fh.write(new_txt)              # 改写
            with open(bak_post, "w", encoding="utf-8") as fh:
                fh.write(new_txt)              # 改写后
            item["bak_pre"] = bak_pre
            item["bak_post"] = bak_post
            changed.append(item)
    return {"summary": {"days": len(days), "changed": len(changed),
                         "unresolved": len(unresolved), "dry": bool(dry)},
            "changed": changed, "unresolved": unresolved}


def check_day(root: str, day: str, only_recent=True):
    """扫某日作品，返回 (逐件结果列表, 汇总 dict)。只读。"""
    res, agg, _ = analyze_day(root, day)
    return res, agg


def scan(root: str, days=None, recent_days=7):
    """扫多日；days=None 时取最近 recent_days 个有作品的日期。"""
    root = repo_root(root)
    if days is None:
        all_days = sorted(os.path.basename(p) for p in glob.glob(os.path.join(root, "works", "20*"))
                          if os.path.isdir(p))
        days = all_days[-recent_days:]
    rows, tot = [], {k: 0 for k in ("ok", "missing", "stub", "noimp", "total",
                                    "claims_bad", "placeholder_bad",
                                    "report_error_text",
                                    "bytes_declared", "bytes_mismatch", "bytes_advice")}
    for day in days:
        r, a = check_day(root, day)
        rows += r
        for k in tot:
            tot[k] += a.get(k, 0)
    return rows, tot, list(days)


def match_all_reports(root: str):
    """全库匹配：返回 (报告路径集合 -> 命中该报告的作品文件列表)。

    用于「报告无作品」判定：**全库**口径。一份报告若在别的日期目录下，
    但确实对应某件作品，则不算孤儿（避免假阳性）。
    """
    root = repo_root(root)
    out = {}
    days = sorted(os.path.basename(p) for p in glob.glob(os.path.join(root, "works", "20*"))
                  if os.path.isdir(p))
    for day in days:
        works = _day_works(root, day)
        if not works:
            continue
        slugs = {work_slug(n) for _s, n, _p, _r in works}
        code_map = codes_for_day(root, day)
        notes_dir = os.path.join(root, "works", day, "notes")
        index, records = build_match_index(notes_dir, day, code_map, slugs)
        rel = {work_slug(n): r for _s, n, _p, r in works}
        for slug, hits in index.items():
            for h in hits:
                out.setdefault(h["path"], set()).add(rel.get(slug, slug))
    return out


if __name__ == "__main__":
    import argparse
    import sys

    _default_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser(
        description="交付留痕判定（唯一口径）＋ 报告字节数回填")
    ap.add_argument("root", nargs="?", default=_default_root,
                    help="展厅根目录（默认：脚本上级目录）")
    ap.add_argument("days", nargs="?", type=int, default=7,
                    help="回溯天数（默认 7）")
    ap.add_argument("--backfill-bytes", action="store_true",
                    help="把报告里声明的成品字节数回填为成品实测字节数（幂等）")
    ap.add_argument("--recent-days", type=int, default=None,
                    help="覆盖回溯天数（等价于位置参数 days）")
    ap.add_argument("--dry-run", action="store_true", help="只报不改")
    _args = ap.parse_args()

    root = _args.root
    n = _args.recent_days if _args.recent_days is not None else _args.days
    if _args.backfill_bytes:
        _rep = backfill_bytes(root, recent_days=n, dry=_args.dry_run)
        print("字节数回填: " + json.dumps(_rep["summary"], ensure_ascii=False))
        for _c in _rep["changed"]:
            print("  回填 %s → %s B（原声明 %s B）· %s"
                  % (_c["file"].split("works/")[-1], f"{_c['actual']:,}",
                     f"{_c['declared']:,}", os.path.basename(_c["report"])))
        for _u in _rep["unresolved"]:
            print("  ! 未定位 %s → %s" % (_u["file"].split("works/")[-1], _u["why"]))
    rows, tot, days = scan(root, recent_days=n)
    print("扫描日期:", ", ".join(days))
    for r in rows:
        if r["state"] != "ok":
            print("  %-8s %7dB  %s  ← %s" % (r["state"], r["report_size"],
                  r["file"].split("works/")[-1], ",".join(r["reports"]) or "(无)"))
    # 字节数一致性（只报不判失败）
    bm = [r for r in rows if r.get("bytes_mismatch")]
    if bm:
        print("字节数不一致（报告声明 ≠ 成品实测，只报不判失败）:")
        for r in bm:
            code = r.get("code") or r.get("code_near") or "—"
            print("  #%-4s 声明 %8s B  实测 %8s B  差 %+7d B  %s"
                  % (code, f"{r['declared_bytes']:,}", f"{r['actual_bytes']:,}",
                     r["bytes_diff"], r["file"].split("works/")[-1]))
    ba = [r for r in rows if r.get("bytes_advice")]
    for r in ba:
        print("  提示: %s → %s" % (r["file"].split("works/")[-1], r["bytes_advice"]))
    print("汇总:", json.dumps(tot, ensure_ascii=False))
    if tot.get("report_error_text"):
        print("留痕段落含报错文本（据此判 noimp）: %d 件" % tot["report_error_text"])
    bad = tot["missing"] + tot["stub"] + tot["noimp"]
    print("不合格 %d / %d 件（%.0f%%）" % (bad, tot["total"],
          (bad / tot["total"] * 100) if tot["total"] else 0))
