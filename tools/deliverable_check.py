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
  noimp    匹配到且非骨架，但全文不含 "impeccable"
  ok       合格
作品级（作品本体，2026-12-01 新增两条硬判定）：
  claims   `<script type="application/json" id="claims">` 声明块条数 < 3 → 不合格
  占位     正文出现「待填充」「占位」且次数 > 0 → 不合格（半成品骨架）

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

只读保证：本模块只做 scandir / stat / 文本读取，绝不写、改名、删除任何文件。
"""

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
def count_placeholders(text: str) -> int:
    """数「占字段槽」的占位标记次数（见模块头「占位标记的判定口径」）。"""
    n = 0
    for pat in _SLOT_PATTERNS:
        for m in pat.finditer(text):
            s, e = m.span("m")
            if s > 0 and re.match(_CJK, text[s - 1]):
                continue
            if e < len(text) and re.match(_CJK, text[e]):
                continue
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


# ── 报告级分级 ───────────────────────────────────────────────────
def classify(paths):
    """按最「合格」的那份定级：任一报告 ok 即 ok。返回 (state, 最大字节数)。

    报告级不合格有三种：
      missing  没有匹配报告
      stub     字节数不足（< STUB_BYTES）**或** 正文仍是占位骨架
      noimp    够长且不是骨架，但全文不含 "impeccable"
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
        if sz >= STUB_BYTES and "impeccable" in low and ph == 0:
            best = "ok"
            break
        if sz < STUB_BYTES or ph > 0:
            if best == "missing":
                best = "stub"
        elif "impeccable" not in low:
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


def analyze_day(root: str, day: str):
    """分析某日作品：报告匹配 + 作品级硬判定。返回 (rows, agg, index)。"""
    root = repo_root(root)
    works = _day_works(root, day)
    slugs = {work_slug(n) for _s, n, _p, _r in works}
    code_map = codes_for_day(root, day)
    notes_dir = os.path.join(root, "works", day, "notes")
    index, records = build_match_index(notes_dir, day, code_map, slugs)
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

        cc = claims_count(path)
        exempt = claims_exempt(rel, day, exempt_set)
        claims_ok = True if exempt else (cc is not None and cc >= CLAIMS_MIN)
        ph = count_placeholders(_read_cached(path, 4000000))
        rep_ph = max([count_placeholders(_read_cached(p)) for p in hit_paths], default=0)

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
            state, why = "noimp", "交付报告无 impeccable 记录"
        else:
            state, why = "ok", "合格"

        res.append({
            "day": day, "kind": sub, "file": rel, "slug": slug,
            "code": slug2code.get(slug),
            "state": state, "why": why,
            "report_state": report_state, "report_size": size,
            "claims_count": cc, "claims_ok": claims_ok, "claims_exempt": exempt,
            "placeholder_hits": ph, "report_placeholders": rep_ph,
            "match_why": sorted({h["why"] for h in hits}),
            "reports": [h["name"] for h in hits],
        })
    agg = {k: sum(1 for r in res if r["state"] == k)
           for k in ("ok", "missing", "stub", "noimp")}
    agg["total"] = len(res)
    agg["claims_bad"] = sum(1 for r in res if not r["claims_ok"] and not r["claims_exempt"])
    agg["placeholder_bad"] = sum(1 for r in res if r["placeholder_hits"] > 0)
    return res, agg, index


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
                                    "claims_bad", "placeholder_bad")}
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
    import sys
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    rows, tot, days = scan(root, recent_days=n)
    print("扫描日期:", ", ".join(days))
    for r in rows:
        if r["state"] != "ok":
            print("  %-8s %7dB  %s  ← %s" % (r["state"], r["report_size"],
                  r["file"].split("works/")[-1], ",".join(r["reports"]) or "(无)"))
    print("汇总:", json.dumps(tot, ensure_ascii=False))
    bad = tot["missing"] + tot["stub"] + tot["noimp"]
    print("不合格 %d / %d 件（%.0f%%）" % (bad, tot["total"],
          (bad / tot["total"] * 100) if tot["total"] else 0))
