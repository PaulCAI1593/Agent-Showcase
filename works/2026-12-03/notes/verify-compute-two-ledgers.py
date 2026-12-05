#!/usr/bin/env python3
"""
verify-compute-two-ledgers.py — 成品页离线校验（不跑全量巡检）

四项：
  ① 标签闭合：HTMLParser 逐标签配对，报告未闭合与错位
  ② 断言过闸：直接调用 claim_gate 的 declared_claims / filter_declared，
     逐条看 quote 是否逐字命中正文、label 是否触发 G2 可疑启发式
  ③ 结构要素：beat meta / claims 块 / main 收尾 / body、html 收尾
  ④ 逐字命中行号：每条 quote 在正文里的行号（供交付报告引用）
"""

import os
import re
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
SHOWCASE = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(SHOWCASE, 'tools'))
import claim_gate as cg  # noqa: E402

REL = 'works/2026-12-03/research/2026-12-03-compute-two-ledgers-supply-glut.html'
TARGET = os.path.join(SHOWCASE, REL)

VOID = {'meta', 'link', 'br', 'img', 'hr', 'input', 'source', 'wbr', 'col',
        'area', 'base', 'embed', 'param', 'track', 'source'}


class Balance(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.stack.append((tag, self.getpos()))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append('多余的闭合标签 </%s> @%s' % (tag, self.getpos()))
            return
        if self.stack[-1][0] != tag:
            self.errors.append('错位: </%s> @%s，栈顶是 <%s> @%s'
                               % (tag, self.getpos(), self.stack[-1][0], self.stack[-1][1]))
            for i in range(len(self.stack) - 1, -1, -1):
                if self.stack[i][0] == tag:
                    del self.stack[i:]
                    break
        else:
            self.stack.pop()


def main():
    raw = open(TARGET, encoding='utf-8').read()
    lines = raw.split('\n')

    print('=== ① 标签闭合 ===')
    p = Balance()
    p.feed(raw)
    unclosed = ['<%s>@%s' % (t, pos) for t, pos in p.stack]
    print('  未闭合标签:', unclosed if unclosed else '无')
    print('  错位错误  :', p.errors if p.errors else '无')

    print('\n=== ② 断言过闸（claim_gate 原逻辑）===')
    declared = cg.declared_claims(raw)
    print('  声明条数:', len(declared) if declared else 0)
    kept = cg.filter_declared(raw, declared)
    print('  过闸条数:', len(kept))
    body_norm = cg.normalize(re.sub(r'<[^>]+>', ' ', cg.strip_code(raw)))
    for c in (declared or []):
        reasons = []
        if not cg.verify_quote(c['quote'], body_norm):
            reasons.append('quote未命中')
        sus = cg.is_suspect_label(c['label'])
        if sus:
            reasons.append('G2:' + ','.join(sus))
        if cg.META_LABEL.match(c['label'].strip()):
            reasons.append('META_LABEL')
        flag = 'OK  ' if not reasons else 'FAIL'
        hits = [i + 1 for i, ln in enumerate(lines) if c['quote'] in ln]
        print('  [%s] %-14s | %s' % (flag, c['value'], c['label']))
        print('         quote=%r  行号=%s %s'
              % (c['quote'], hits[:3] if hits else '未命中', reasons if reasons else ''))

    print('\n=== ③ 结构要素 ===')
    checks = [
        ('<meta name="showcase-beat" content="成本与普惠">', 1),
        ('<script type="application/json" id="claims">', 1),
        ('<main id="main">', 1),
        ('</main>', 1),
        ('</body>', 1),
        ('</html>', 1),
    ]
    for pat, want in checks:
        got = raw.count(pat)
        print('  %-58s → %d %s' % (pat[:56], got, 'OK' if got == want else '不符'))

    size = os.path.getsize(TARGET)
    print('\n=== ④ 体量 ===')
    print('  字节数 %d（阈值 10240 → %s）' % (size, '通过' if size > 10240 else '未过'))
    return 0 if not unclosed and not p.errors and len(kept) == len(declared or []) else 1


if __name__ == '__main__':
    sys.exit(main())
