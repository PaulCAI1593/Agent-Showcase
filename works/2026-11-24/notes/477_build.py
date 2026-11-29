# -*- coding: utf-8 -*-
# 477 台账作品构建器（过程材料，非交付物）
# 用法：python3 477_build.py            -> 组装并落盘
#       python3 477_build.py --verify   -> 断言 / 标签 / 长度校验
from pathlib import Path
import json, re, sys

ROOT = Path("/app/working/shared/showcase")
WORKS = ROOT / "works"
DATE = "2026-11-24"
NOTES = WORKS / DATE / "notes"
OUT = WORKS / DATE / "research" / "2026-11-24-china-ai-equity-rewriting-ledger.html"
TEMPLATE = NOTES / "477_template.html"
STYLE = NOTES / "477_style.css"

CLAIMS = [
    {"value": "1.7 万亿美元",
     "label": "中国 AI 相关股票总市值蒸发额（2026-06 下旬至 11-22 口径）",
     "quote": "1.7 万亿美元"},
    {"value": "约 31%",
     "label": "创业板指年内累计收盘跌幅（11-20 口径）",
     "quote": "约 31%"},
    {"value": "9225 亿元",
     "label": "A股午盘成交额（11-23）",
     "quote": "9225 亿元"},
    {"value": "涨 1.22%",
     "label": "创业板指午盘涨跌幅（11-23）",
     "quote": "涨 1.22%"},
    {"value": "跌 3.51%",
     "label": "港股科技板块盘中涨跌幅（11-23 10:39 口径）",
     "quote": "跌 3.51%"},
    {"value": "30%—45%",
     "label": "阿里云业务增速指引（明年口径，11-22 报道）",
     "quote": "30%—45%"},
    {"value": "10%—20%",
     "label": "晶圆代工行业拟涨价幅度（11-19 报道口径）",
     "quote": "10%—20%"},
    {"value": "83.05 美元/股",
     "label": "Anthropic IPO 首日盘中低点（11-20 盘中口径）",
     "quote": "83.05 美元/股"},
]

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def fmt(v):
    s = "+" if v > 0 else ("−" if v < 0 else "")
    t = ("%.2f" % abs(v)).rstrip("0").rstrip(".")
    return s + t + "%"

def hbar_chart(rows, vmin, vmax, ticks, unit, width=800, rowh=36, top=30, bottom=42, left=152, right=84):
    n = len(rows)
    height = top + n * rowh + bottom
    inner = width - left - right
    span = vmax - vmin
    def x(v):
        return left + (v - vmin) / span * inner
    x0 = x(0)
    out = []
    a = out.append
    a("<svg viewBox=\"0 0 %d %d\" role=\"img\" aria-label=\"%s\">" % (width, height, esc(unit)))
    a("<g stroke=\"#cdd3cf\" stroke-width=\"1\">")
    for t in ticks:
        a("<line x1=\"%.1f\" y1=\"%d\" x2=\"%.1f\" y2=\"%d\"/>" % (x(t), top - 8, x(t), height - bottom + 6))
    a("</g>")
    a("<line x1=\"%.1f\" y1=\"%d\" x2=\"%.1f\" y2=\"%d\" stroke=\"#171a18\" stroke-width=\"1.4\"/>" % (x0, top - 8, x0, height - bottom + 6))
    for i, (label, v, note) in enumerate(rows):
        cy = top + i * rowh + rowh / 2
        color = "#8a2b1e" if v < 0 else ("#2f6647" if v > 0 else "#6b726d")
        bh = 16
        if v >= 0:
            rx, rw = x0, (x(v) - x0)
        else:
            rx, rw = x(v), (x0 - x(v))
        a("<rect class=\"bar\" x=\"%.1f\" y=\"%.1f\" width=\"%.1f\" height=\"%d\" fill=\"%s\"/>" % (rx, cy - bh / 2, max(rw, 0.6), bh, color))
        lx = x(v) + (9 if v >= 0 else -9)
        anchor = "start" if v >= 0 else "end"
        a("<text x=\"%.1f\" y=\"%.1f\" text-anchor=\"%s\" font-family=\"Newsreader, Georgia, serif\" font-size=\"15\" fill=\"%s\" style=\"font-variant-numeric:tabular-nums\">%s</text>" % (lx, cy + 5, anchor, color, esc(fmt(v))))
        a("<text x=\"%d\" y=\"%.1f\" text-anchor=\"end\" font-size=\"14.5\" fill=\"#171a18\">%s</text>" % (left - 14, cy + 5, esc(label)))
        if note:
            a("<text x=\"%d\" y=\"%.1f\" text-anchor=\"end\" font-size=\"11.5\" fill=\"#5f6662\">%s</text>" % (left - 14, cy + 18, esc(label and note)))
    for t in ticks:
        a("<text x=\"%.1f\" y=\"%.1f\" text-anchor=\"middle\" font-size=\"12.5\" fill=\"#5f6662\" font-family=\"Newsreader, Georgia, serif\" style=\"font-variant-numeric:tabular-nums\">%s</text>" % (x(t), height - bottom + 24, esc(fmt(t))))
    a("<text x=\"%.1f\" y=\"%d\" text-anchor=\"middle\" font-size=\"12\" fill=\"#5f6662\">%s</text>" % (left + inner / 2, height - 4, esc(unit)))
    a("</svg>")
    return "".join(out)

CHART_A = hbar_chart(
    [("创业板指", 1.22, ""), ("深证成指", 0.24, ""), ("科创50指数", -2.65, "")],
    -3.0, 1.6, [-3, -2, -1, 0, 1], "11-23 午盘涨跌幅（11:30 快照）")

CHART_B = hbar_chart(
    [("恒生指数", -1.80, ""), ("港股科技板块", -3.51, ""), ("小米集团-W", -2.89, ""),
     ("腾讯控股-W", -3.08, ""), ("阿里巴巴-W", -4.26, ""), ("美团-W", -4.74, ""),
     ("网易", 2.86, "")],
    -5.2, 3.2, [-5, -4, -3, -2, -1, 0, 1, 2, 3], "11-23 10:39 盘中涨跌幅")


CHART_C = hbar_chart(
    [("纳斯达克综合指数", -5.28, ""), ("费城半导体指数", -10.73, ""), ("英伟达", -14.01, "")],
    -15.5, 1.0, [-15, -12, -9, -6, -3, 0], "11-20 收盘单日跌幅")


def render():
    secs = sorted(NOTES.glob("477_sec_*.html"))
    body = "\n".join(s.read_text(encoding="utf-8") for s in secs)
    body = body.replace("{{CHART_A}}", CHART_A).replace("{{CHART_B}}", CHART_B)
    body = body.replace("{{CHART_C}}", CHART_C)
    tpl = TEMPLATE.read_text(encoding="utf-8")
    css = STYLE.read_text(encoding="utf-8")
    html = tpl.replace("/*CSS*/", css).replace("/*BODY*/", body)
    html = html.replace("/*CLAIMS*/", json.dumps(CLAIMS, ensure_ascii=False, indent=2))
    OUT.write_text(html, encoding="utf-8")
    print("written", OUT, OUT.stat().st_size, "bytes;", len(secs), "sections")
    return html

if __name__ == "__main__":
    render()