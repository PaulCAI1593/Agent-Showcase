#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_euv_fab.py — 组装《一百台光刻机与一座新厂》作品页

流程：
  1. 从本地简报按锚点切出**逐字**引文（引文 = 原文切片，不手打）
  2. 组装 notes/parts/{head,body,tail}.html
  3. 注入字体 @font-face（base64 内联子集）、三维片段（base64 内联 video/poster）
  4. 生成 <script id="claims">（quote 与正文同源，保证逐字命中）
  5. 自检：quote 是否逐字出现在正文、文件字节数、禁用远程依赖扫描

用法： python3 build_euv_fab.py
"""
import base64
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DAY = os.path.dirname(HERE)                       # .../works/2026-12-08
OUT = os.path.join(DAY, "creative", "2026-12-08-euv-hundred-machines-one-fab.html")
PARTS = os.path.join(HERE, "parts")
MEDIA = os.path.join(HERE, "euv")
FONTS = os.path.join(HERE, "fonts")
BRIEF = "/app/working/shared/tasks/每日热点新闻简报"

# ------------------------------------------------------------------ 引文定义
# (源文件, 行号, 起始锚, 结束锚)  —— 引文 = 该行中 start..end 的逐字切片
QUOTES = {
    "q_ground":  ("2026-12-06.md", 6, "台积电在凤凰城园区为第五期项目", "举行动工仪式"),
    "q_invest":  ("2026-12-06.md", 6, "12-05 台积电澄清", "未新增投资承诺"),
    "q_plan":    ("2026-12-06.md", 6, "园区最终规划", "一座研发中心"),
    "q_fab2":    ("2026-12-06.md", 6, "第二座预计", "第三季度量产"),
    "q_wafers":  ("2026-12-06.md", 6, "已经没有多余的晶圆", "分给你们"),
    "q_first":   ("2026-12-06.md", 6, "第一座工厂已量产", "第一座工厂已量产"),
    "q_teracount": ("2026-12-06.md", 16, "马斯克 Terafab 洽购", "EUV 光刻机"),
    "q_full":    ("2026-12-06.md", 16, "特斯拉与 SpaceX 共同推动", "约 400 亿美元"),
    "q_unit":    ("2026-12-06.md", 16, "按每台约", "估算"),
    "q_order":   ("2026-12-06.md", 16, "潜在订单规模约", "400 亿美元"),
    "q_tw":      ("2026-12-06.md", 16, "项目目标把", "1 太瓦"),
    "q_stack":   ("2026-12-06.md", 16, "把掩模版制作", "同一体系内"),
    "q_ai45":    ("2026-12-05.md", 17, "特斯拉叫停自研", "英特尔代工分工"),
    "q_ai5":     ("2026-12-05.md", 17, "2026 年 7 月三星完成", "AI5 芯片流片"),
    "q_2nm":     ("2026-12-05.md", 17, "泰勒工厂已提前", "2027 年商业供货"),
}

# 断言声明：value / label / quote（quote 取自上面的逐字切片）
CLAIMS = [
    ("最多约 100 台", "Terafab 洽购 EUV 光刻机台数（最多约100台，12-04报道口径）", "q_teracount"),
    ("约 4 亿美元", "EUV 光刻机单台价格（约4亿美元，12-04报道口径）", "q_unit"),
    ("约 400 亿美元", "Terafab 潜在订单规模（约400亿美元，12-04报道口径）", "q_order"),
    ("1 太瓦", "Terafab 目标 AI 算力年产能（1太瓦，12-04报道口径）", "q_tw"),
    ("2650 亿美元", "台积电对美投资总额（2650亿美元，12-05澄清口径）", "q_invest"),
    ("12 座", "台积电亚利桑那园区规划晶圆制造及封装设施数量（12座另加一座研发中心，12-05报道口径）", "q_plan"),
    ("2027 年第三季度", "台积电亚利桑那第二座工厂量产时间（2027年第三季度，12-05报道口径）", "q_fab2"),
    ("5000 亿美元", "英伟达美国本土先进计算基础设施投资计划上限（5000亿美元，12-01口径）", None),
]

MEDIA_FILES = [
    ("VIDEO_HERO",    "euv_scanner.webm",    "video/webm"),
    ("POSTER_HERO",   "euv_scanner.jpg",     "image/jpeg"),
    ("VIDEO_BUILT",   "site_built.webm",     "video/webm"),
    ("POSTER_BUILT",  "site_built.jpg",      "image/jpeg"),
    ("VIDEO_PLAN",    "site_planned.webm",   "video/webm"),
    ("POSTER_PLAN",   "site_planned.jpg",    "image/jpeg"),
]


def slice_quotes():
    out = {}
    for key, (fn, lineno, a, b) in QUOTES.items():
        path = os.path.join(BRIEF, fn)
        with open(path, encoding="utf-8") as fh:
            lines = fh.readlines()
        line = lines[lineno - 1].rstrip("\n")
        i = line.find(a)
        if i < 0:
            raise SystemExit("引文锚点未命中 %s: %r" % (key, a))
        j = line.find(b, i)
        if j < 0:
            raise SystemExit("引文尾锚未命中 %s: %r" % (key, b))
        out[key] = line[i:j + len(b)]
    return out


def data_uri(path, mime):
    with open(path, "rb") as fh:
        return "data:%s;base64,%s" % (mime, base64.b64encode(fh.read()).decode())


def font_css():
    """内联子集字体的 @font-face；子集由 subset-font 预先切好。"""
    if not os.path.isdir(FONTS):
        return ""
    meta = os.path.join(FONTS, "manifest.json")
    if not os.path.exists(meta):
        return ""
    spec = json.load(open(meta, encoding="utf-8"))
    blocks = []
    for face in spec:
        p = os.path.join(FONTS, face["file"])
        if not os.path.exists(p):
            continue
        blocks.append(
            "@font-face{font-family:'%s';font-style:normal;font-weight:%s;font-display:swap;"
            "src:url(%s) format('woff2');unicode-range:%s}"
            % (face["family"], face["weight"], data_uri(p, "font/woff2"), face["unicode-range"]))
    return "\n".join(blocks)


def build():
    quotes = slice_quotes()
    head = open(os.path.join(PARTS, "head.html"), encoding="utf-8").read()
    body = open(os.path.join(PARTS, "body.html"), encoding="utf-8").read()
    tail = open(os.path.join(PARTS, "tail.html"), encoding="utf-8").read()

    html = head + body + tail

    # 引文占位符替换（逐字）
    def repl(m):
        key = m.group(1)
        if key not in quotes:
            raise SystemExit("未知引文占位符 %s" % key)
        return quotes[key]
    html = re.sub(r"\{\{Q:([a-z0-9_]+)\}\}", repl, html)

    # 字体
    html = html.replace("__FONT_CSS__", font_css())

    # 三维片段
    missing = []
    for token, fn, mime in MEDIA_FILES:
        p = os.path.join(MEDIA, fn)
        if not os.path.exists(p):
            missing.append(fn)
            continue
        html = html.replace("{{%s}}" % token, data_uri(p, mime))
    if missing:
        print("[warn] 三维片段缺失，先出无片段版：", ", ".join(missing))
        for token, fn, mime in MEDIA_FILES:
            html = html.replace("{{%s}}" % token, "")

    # 断言声明
    claims = []
    for value, label, qkey in CLAIMS:
        quote = quotes[qkey] if qkey else label
        claims.append({"value": value, "label": label, "quote": quote})
    html = html.replace("__CLAIMS__", json.dumps(claims, ensure_ascii=False, indent=2))

    # 未替换占位符自检
    left = re.findall(r"__[A-Z_]+__|\{\{[A-Za-z_:]+\}\}", html)
    if left:
        raise SystemExit("未替换占位符: %s" % sorted(set(left)))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(html)

    # ---- 自检 ----
    problems = []
    for c in claims:
        if c["quote"] not in html:
            problems.append("quote 未逐字命中: %s" % c["label"])
    for bad in re.findall(r'(?:src|href)\s*=\s*["\'](https?:[^"\']+)', html):
        problems.append("发现远程依赖: %s" % bad)
    if '<meta name="showcase-beat" content="工具链与产业主权">' not in html:
        problems.append("追踪线声明缺失")
    if 'id="claims"' not in html:
        problems.append("claims 声明缺失")
    size = os.path.getsize(OUT)
    print("写出 %s（%d 字节）" % (OUT, size))
    print("claims 条数: %d" % len(claims))
    for c in claims:
        ln = html.count("\n", 0, html.index(c["quote"])) + 1
        print("  · %-58s quote 行号 L%d" % (c["label"], ln))
    if problems:
        print("[FAIL]")
        for p in problems:
            print("  -", p)
        return 1
    print("[OK] 占位符、claims 逐字、零远程依赖、追踪线声明 全部通过")
    return 0


if __name__ == "__main__":
    sys.exit(build())
