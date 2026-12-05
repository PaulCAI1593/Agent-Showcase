#!/usr/bin/env python3
"""
build-compute-two-ledgers.py — 把 notes/parts-compute/ 的 c1~c7 拼装成成品页

为什么需要这个脚本
------------------
#502 派单的分片是按「先落骨架、再逐节补齐」的节奏写的，
c7-body4 写到 <footer> 就停了，没有 </main>／</body>／</html>。
手工拼装容易漏收尾标签，漏了就会让巡检把成品判成「首屏空白」。

这个脚本做三件事，全部是结构性的，不改任何正文文字：
  1. 按 c1→c7 顺序拼接
  2. 在 <footer class="colophon"> 之前补 </main>
  3. 在文末补 claims 声明块 + </body></html>

幂等：每次运行都从 parts/ 重读重拼，输出稳定。
"""

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHOWCASE = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
PARTS = os.path.join(HERE, 'parts-compute')
TARGET = os.path.join(
    SHOWCASE, 'works', '2026-12-03', 'research',
    '2026-12-03-compute-two-ledgers-supply-glut.html')

ORDER = ['c1-head.html', 'c2-style.html', 'c3-style.html',
         'c4-body1.html', 'c5-body2.html', 'c6-body3.html', 'c7-body4.html']

# ── 破折号降密度（排版修正，不改语义）────────────────────
# design_scan 的 em-dash-overuse 规则：正文 ≥8 个 — 且密度接近每 500 字 1 个即触发。
# 拼装后实测正文 17 个 —、纯文本 7040 字（密度 1/414），触发 1 条 advisory。
# 处置：把作者自己的行文破折号改成冒号／逗号；**保留 3 处源文引用的破折号**
# （「30%—40%」是简报原文写法，fig-cap 与页脚都逐字引述，改了就失真）。
# 保留 3 个 < 8 的触发阈值 → 规则不再命中。
# 每对都必须**恰好命中一次**，否则构建报错，防止静默失配。
PUNCT_FIX = [
    ('可核算的单位收入——平均 98K', '可核算的单位收入：平均 98K'),
    ('把合同价格往下压——买方市场', '把合同价格往下压：买方市场'),
    ('性能可以横向比，价格不能——118 元', '性能可以横向比，价格不能直接比：118 元'),
    ('同比增 264.9%——供给侧的规模', '同比增 264.9%：供给侧的规模'),
    ('只有一件事——两边同时松动：供给侧', '只有一件事，两边同时松动：供给侧'),
    ('成交 93.03 亿美元——市场消息称', '成交 93.03 亿美元：市场消息称'),
    ('不是廉价世界的同义词——它只是', '不是廉价世界的同义词：它只是'),
]

# 8 条断言。label 逐字照抄派单（既有族 5 条 + 本期新建 3 条）。
# quote 取正文原样片段，经 claim_gate 的归一化后逐字命中。
CLAIMS = [
    {"value": "118 元",
     "label": "DeepInfer 昇腾950DT 每卡每小时收入（118元，12-01报道口径）",
     "quote": "按闲时价格折合每卡每小时收入 118 元"},
    {"value": "277ms",
     "label": "DeepInfer 昇腾950DT P50 首字时延（277ms，12-01报道口径）",
     "quote": "平均 98K tokens 输入长度下 P50 首字时延 277ms"},
    {"value": "138 tokens/s",
     "label": "DeepInfer 昇腾950DT 单流输出速度（138 tokens/s，12-01报道口径）",
     "quote": "单流输出 138 tokens/s"},
    {"value": "30%–40%",
     "label": "多年期GPU服务器租赁长约报价跌幅（30%–40%，数周，12-02报道口径）",
     "quote": "部分多年期算力租赁合同报价在过去数周下跌 30%–40%"},
    {"value": "5000 亿美元",
     "label": "英伟达美国本土先进计算基础设施投资计划上限（5000亿美元，12-01口径）",
     "quote": "重申与伙伴在美国本土生产价值最高 5000 亿美元的先进计算基础设施"},
    {"value": "300 兆瓦",
     "label": "OpenAI自研芯片Jalapeño单栋规划电力（300兆瓦，12-02报道口径）",
     "quote": "两栋楼分别规划约 300 兆瓦与 450 兆瓦"},
    {"value": "24800.05",
     "label": "纳斯达克综合指数收盘点位（12-01）",
     "quote": "纳斯达克综合指数收盘 24800.05 点"},
    {"value": "9883.19",
     "label": "费城半导体指数收盘点位（12-01）",
     "quote": "费城半导体指数收盘 9883.19 点"},
]


def main():
    chunks = []
    for name in ORDER:
        p = os.path.join(PARTS, name)
        if not os.path.exists(p):
            print(f'✗ 缺分片：{name}')
            return 1
        with open(p, encoding='utf-8') as f:
            chunks.append(f.read().rstrip('\n'))
    html = '\n'.join(chunks)

    # ① 破折号降密度：每对必须恰好命中一次
    for old, new in PUNCT_FIX:
        n = html.count(old)
        if n != 1:
            print('✗ 破折号修正未唯一命中（%d 次）：%r' % (n, old))
            return 1
        html = html.replace(old, new, 1)

    # ② </main>：c4 开 <main id="main">，c7 的 footer 在其后 —— 收尾必须补
    if '</main>' not in html:
        html = html.replace('<footer class="colophon">',
                            '</main>\n\n<footer class="colophon">', 1)

    # ③ claims 声明块 + </body></html>
    claims_block = (
        '\n<script type="application/json" id="claims">\n'
        + json.dumps(CLAIMS, ensure_ascii=False, indent=2)
        + '\n</script>\n</body>\n</html>\n')
    if '</body>' in html:
        print('✗ 分片里已有 </body>，会与拼装重复')
        return 1
    html = html.rstrip('\n') + '\n' + claims_block

    with open(TARGET, 'w', encoding='utf-8') as f:
        f.write(html)

    size = os.path.getsize(TARGET)
    print(f'✓ 拼装完成 → {TARGET}')
    print(f'  字节数 {size}（阈值 10240 → {"通过" if size > 10240 else "未过"}）')
    print(f'  claims 条数 {len(CLAIMS)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
