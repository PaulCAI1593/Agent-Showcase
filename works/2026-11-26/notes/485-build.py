# -*- coding: utf-8 -*-
"""算力粮草台账 · 单文件构建器
输入：notes/build/485-style.css · 485-app.js · notes/build/parts/*.html
输出：works/2026-11-26/creative/2026-11-26-ai-compute-supply-ledger.html
造型层（SVG 芯片/机柜/地图）由本脚本程序化生成，运行时无任何远程依赖。
"""
import base64, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.dirname(HERE)                      # notes/
DAY = os.path.dirname(NOTES)                       # 2026-11-26/
CREATIVE = os.path.join(DAY, "creative")
OUT = os.path.join(CREATIVE, "2026-11-26-ai-compute-supply-ledger.html")
MODEL = os.path.join(NOTES, "model")

COPPER = "#D97B3C"
LIVE = "#63D2A6"
AMBER = "#E7B84B"
ALARM = "#E9705C"
RULE = "#3C4846"
SUB = "#151A19"

# ---------------------------------------------------------------- SVG 造型层
def _die(cx, cy, s, accent, tiles=9, dash=None):
    x, y = cx - s / 2.0, cy - s / 2.0
    st = ' stroke-dasharray="5 4"' if dash else ''
    o = ['<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="4" fill="#1B2422" '
         'stroke="%s" stroke-width="1.4"%s/>' % (x, y, s, s, accent, st)]
    m = s * 0.07
    g = (s - 2 * m) / tiles
    for r in range(tiles):
        for c in range(tiles):
            if (r * 5 + c * 3) % 6 == 0:
                continue
            o.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="0.8" '
                     'fill="%s" opacity="0.26"/>' % (x + m + c * g, y + m + r * g,
                                                     g * 0.70, g * 0.70, accent))
    return "".join(o)


def _stack(x, y, w, h, accent):
    return ('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="2" fill="#232C29" '
            'stroke="%s" stroke-width="1.1"/>'
            '<rect x="%.1f" y="%.1f" width="%.1f" height="2.6" fill="%s" opacity="0.62"/>'
            '<rect x="%.1f" y="%.1f" width="%.1f" height="2.6" fill="%s" opacity="0.62"/>'
            % (x, y, w, h, accent,
               x + w * 0.2, y + 4, w * 0.6, accent,
               x + w * 0.2, y + h - 7, w * 0.6, accent))


def _tr(x1, y1, x2):
    return ('<path d="M%.1f %.1f H%.1f" stroke="%s" stroke-width="1" fill="none" '
            'opacity="0.75"/>' % (x1, y1, x2, RULE))


def _sub():
    return ('<rect x="30" y="92" width="460" height="190" rx="12" fill="%s" '
            'stroke="#2C3533" stroke-width="1.2"/>' % SUB)


def _cap(role, foot):
    return ('<text x="30" y="66" font-family="ui-monospace,Menlo,monospace" font-size="12.5" '
            'letter-spacing="2" fill="%s">%s</text>'
            '<text x="490" y="306" text-anchor="end" font-family="ui-monospace,Menlo,monospace" '
            'font-size="12" fill="#A9A395">%s</text>' % (COPPER, role, foot))


def _svg(body, label):
    return ('<svg viewBox="0 0 520 320" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg">%s</svg>'
            % (label, body))


def art_nvidia():
    o = [_sub()]
    ys = [121, 157, 193, 229]
    for y in ys:
        o.append(_stack(60, y, 26, 30, COPPER))
        o.append(_stack(434, y, 26, 30, COPPER))
        o.append(_tr(208, y + 15, 86))
        o.append(_tr(312, y + 15, 434))
    o.append(_die(260, 190, 104, COPPER))
    o.append(_cap("逐案许可 · HBM", "英伟达"))
    return _svg("".join(o), "英伟达芯片示意：中央芯粒与两侧高带宽内存")


def art_ascend():
    o = [_sub()]
    ys = [142, 194]
    for y in ys:
        o.append(_stack(68, y, 28, 44, LIVE))
        o.append(_stack(424, y, 28, 44, LIVE))
        o.append(_tr(201, y + 22, 96))
        o.append(_tr(319, y + 22, 424))
    o.append(_die(260, 190, 118, LIVE))
    o.append(_cap("国产主力 · 预测市占 50%", "华为昇腾"))
    return _svg("".join(o), "华为昇腾芯片示意：芯粒与两侧内存")


def art_v900():
    o = [_sub()]
    for y in (130, 194):
        o.append(_stack(60, y, 28, 56, AMBER))
        o.append(_tr(190, y + 28, 88))
    o.append(_stack(432, 162, 28, 56, AMBER))
    o.append(_tr(330, 190, 432))
    o.append(_die(260, 190, 140, AMBER))
    o.append(_cap("自研自产 · 单卡 216GB", "平头哥真武 V900"))
    return _svg("".join(o), "平头哥真武 V900 芯片示意：大芯粒与单侧内存")


def art_tpu():
    o = [_sub()]
    for sx, sy in ((52, 108), (434, 108), (52, 232), (434, 232)):
        o.append('<rect x="%d" y="%d" width="34" height="34" rx="3" fill="#1B2422" '
                 'stroke="%s" stroke-width="1.1" opacity="0.85"/>' % (sx, sy, LIVE))
    ys = [134, 174, 214]
    for y in ys:
        o.append(_stack(70, y, 26, 32, LIVE))
        o.append(_stack(424, y, 26, 32, LIVE))
        o.append(_tr(214, y + 16, 96))
        o.append(_tr(306, y + 16, 424))
    o.append(_die(260, 190, 92, LIVE))
    o.append(_cap("自研闭环 · TPU 8tx / 8i Max", "谷歌 TPU"))
    return _svg("".join(o), "谷歌 TPU 示意：芯粒、内存与卫星小芯粒")


def art_decart():
    o = [_sub()]
    o.append(_die(260, 190, 112, "#5A6664", dash=True))
    o.append('<rect x="176" y="126" width="168" height="130" rx="6" fill="%s" fill-opacity="0.18" '
             'stroke="%s" stroke-width="1.5" stroke-dasharray="6 5"/>' % (AMBER, AMBER))
    for i in range(5):
        yy = 140 + i * 12
        o.append('<path d="M192 %d H328" stroke="%s" stroke-width="1.6" opacity="0.75"/>' % (yy, AMBER))
    for x in (214, 260, 306):
        o.append('<path d="M%d 258 v14 M%d 272 l-6 -7 M%d 272 l6 -7" stroke="%s" '
                 'stroke-width="1.6" fill="none" stroke-linecap="round"/>' % (x, x, x, AMBER))
    o.append('<text x="260" y="196" text-anchor="middle" font-family="ui-monospace,Menlo,monospace" '
             'font-size="12" letter-spacing="2" fill="%s">OPTIMIZATION</text>' % AMBER)
    o.append(_cap("软件层 · 不造芯片", "Decart 优化栈"))
    return _svg("".join(o), "Decart 优化栈示意：叠在别人芯片上的软件层")


def art_ternary():
    o = [_sub()]
    o.append('<path d="M184 118 H336 L344 226 H176 Z" fill="#1B2422" stroke="%s" stroke-width="1.4"/>' % LIVE)
    o.append('<rect x="248" y="158" width="24" height="24" rx="2" fill="#232C29" stroke="%s" stroke-width="1.2"/>' % LIVE)
    for i in range(3):
        for j in range(3):
            if (i + j) % 2 == 0:
                continue
            o.append('<rect x="%.1f" y="%.1f" width="5" height="5" fill="%s" opacity="0.8"/>'
                     % (250 + j * 6, 160 + i * 6, LIVE))
    for i, v in enumerate(("-1", "0", "+1")):
        o.append('<rect x="%d" y="196" width="16" height="12" rx="2" fill="#232C29" stroke="%s" '
                 'stroke-width="1" opacity="0.9"/>' % (232 + i * 22, LIVE))
        o.append('<text x="%d" y="206" text-anchor="middle" font-family="ui-monospace,Menlo,monospace" '
                 'font-size="8" fill="#A9A395">%s</text>' % (240 + i * 22, v))
    o.append('<rect x="166" y="230" width="188" height="12" rx="3" fill="#232C29" stroke="%s" stroke-width="1.2"/>' % LIVE)
    o.append('<text x="260" y="222" text-anchor="middle" font-family="ui-monospace,Menlo,monospace" '
             'font-size="11.5" letter-spacing="1" fill="%s">27B  →  5.9GB</text>' % LIVE)
    o.append(_cap("三值权重 · 笔记本级", "本地模型"))
    return _svg("".join(o), "三值本地模型示意：笔记本里的 27B 三值模型")


STAGE_ART = {
    "nvidia": art_nvidia, "ascend": art_ascend, "v900": art_v900,
    "tpu": art_tpu, "decart": art_decart, "ternary": art_ternary,
}


def art_map():
    nodes = [
        ("permit", "i-doc",   "许可",     "BIS 逐案 · 87.9 万块"),
        ("fab",    "i-wafer", "设计代工", "国产替代 · 2028 覆盖"),
        ("memory", "i-dimm",  "存储",     "长约锁定 · 2031 诉求"),
        ("rig",    "i-rack",  "整机",     "超节点 · Mac mini"),
        ("ops",    "i-ops",   "算力运营", "优化栈 · TPU"),
        ("grid",   "i-pylon", "电网",     "自建电厂 · 十年等待"),
    ]
    o = ['<svg viewBox="0 0 360 748" role="group" aria-label="供应链地图" xmlns="http://www.w3.org/2000/svg">']
    o.append('<text x="180" y="28" text-anchor="middle" font-family="ui-monospace,Menlo,monospace" '
             'font-size="11.5" letter-spacing="3" fill="#A9A395">粮草线 · 从纸到度电</text>')
    ys = [92, 212, 332, 452, 572, 692]
    for i in range(len(ys) - 1):
        o.append('<path class="maproute" d="M180 %d C 180 %d 180 %d 180 %d"/>'
                 % (ys[i] + 42, ys[i] + 60, ys[i + 1] - 60, ys[i + 1] - 42))
    for (key, icon, name, cap), y in zip(nodes, ys):
        o.append('<g class="mapnode" data-node="%s" tabindex="0" role="button" aria-label="%s">' % (key, name))
        o.append('<rect class="mapnode__box" x="52" y="%.1f" width="256" height="84" rx="10"/>' % (y - 42))
        o.append('<use class="mapnode__icon" href="#%s" x="70" y="%.1f" width="30" height="30"/>' % (icon, y - 15))
        o.append('<text class="mapnode__name" x="114" y="%.1f">%s</text>' % (y - 4, name))
        o.append('<text class="mapnode__cap" x="114" y="%.1f">%s</text>' % (y + 18, cap))
        o.append('</g>')
    o.append('</svg>')
    return "".join(o)


# ---------------------------------------------------------------- 组装
def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

def video_block():
    webm = os.path.join(MODEL, "ledger_power.webm")
    if not os.path.exists(webm) or os.path.getsize(webm) < 500:
        return ('<div class="reel__fallback" style="padding:2.6rem 1.2rem;text-align:center;'
                'font-family:var(--mono);font-size:.8rem;color:#A9A395">三维片段未生成</div>')
    with open(webm, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    poster = ""
    for cand, mime in (("ledger_power_poster.jpg", "image/jpeg"),
                       ("ledger_power.png", "image/png")):
        cp = os.path.join(MODEL, cand)
        if os.path.exists(cp):
            with open(cp, "rb") as f:
                poster = ' poster="data:%s;base64,%s"' % (
                    mime, base64.b64encode(f.read()).decode())
            break
    return ('<video id="reel-video" autoplay muted playsinline loop%s '
            'aria-label="芯片、机柜、数据中心与电网的空间关系渲染片段">'
            '<source src="data:video/webm;base64,%s" type="video/webm"></video>' % (poster, b64))


def main():
    css = read(os.path.join(HERE, "485-style.css"))
    js = read(os.path.join(HERE, "485-app.js"))
    parts = []
    for name in sorted(os.listdir(os.path.join(HERE, "parts"))):
        if name.endswith(".html"):
            parts.append(read(os.path.join(HERE, "parts", name)))
    html = "".join(parts)

    html = html.replace("/*__CSS__*/", css)
    html = html.replace("/*__JS__*/", js)
    html = html.replace("<!--VIDEO-->", video_block())
    html = html.replace("<!--ART:MAP-->", art_map())
    for key, fn in STAGE_ART.items():
        html = html.replace("<!--ART:%s-->" % key, fn())

    left = re.findall(r"<!--[A-Z]+:[a-zA-Z]+-->", html)
    if left:
        print("!! 未替换的占位符:", left)

    os.makedirs(CREATIVE, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print("built:", OUT, os.path.getsize(OUT), "bytes")
    print("http(s) 外链数:", len(re.findall(r'(?:src|href)\s*=\s*["\']https?://', html)))


if __name__ == "__main__":
    main()
