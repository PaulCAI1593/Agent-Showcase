#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""派单#500 交付自检：文件 / 断言 / 远程依赖 / 无障碍属性 / 声明块。"""
import json, os, re, sys

WORK = '/app/working/shared/showcase/works/2026-12-02/creative/2026-12-02-ascend-118-yuan-hour.html'
REPORT = '/app/working/shared/showcase/works/2026-12-02/notes/2026-12-02-ascend-118-yuan-hour-交付报告.md'

ok = True
def check(name, cond, detail=''):
    global ok
    ok = ok and bool(cond)
    print(('PASS  ' if cond else 'FAIL  ') + name + (('  | ' + detail) if detail else ''))

src = open(WORK, encoding='utf-8').read()
size = os.path.getsize(WORK)
check('作品文件存在且 >10KB', size > 10240, str(size) + ' bytes')

urls = sorted(set(re.findall(r'https?://[^\s"\'()]+', src)))
check('零远程依赖（无 http/https 引用）', not urls, '; '.join(urls) if urls else '0 处')

beat = re.search(r'<meta name="showcase-beat" content="([^"]+)">', src)
check('追踪线声明存在且在封闭集内',
      bool(beat) and beat.group(1) in '地缘与能源 · 厂商与算力权力 · 开源 vs 闭源之争 · 估值与资本 宏观利率与股市 · 算力·能耗·环境 · 就业与劳动 · 机器人与具身 安全与治理 · 工具链与产业主权 · 应用落地 · 成本与普惠',
      beat.group(1) if beat else 'missing')

m = re.search(r'<script type="application/json" id="claims">(.*?)</script>', src, re.S)
check('断言声明块存在', bool(m))
claims = json.loads(m.group(1)) if m else []
check('断言条数 3~8', 3 <= len(claims) <= 8, str(len(claims)))
for c in claims:
    for k in ('value', 'label', 'quote'):
        if k not in c:
            check('断言缺字段 ' + k, False, c.get('label', ''))
    check('quote 逐字存在：' + c['label'], c['quote'] in src, repr(c['quote']))

REQUIRED_LABELS = {
    '昇腾 950 预填充吞吐（425 TFLOPS，11-30 报道口径）': '425 TFLOPS',
    '费城半导体指数收盘点位（11-30）': '9438.71',
    'CME 12月会议加息25个基点概率（11-30口径）': '94.1%',
    'DeepInfer 昇腾950DT 每卡每小时收入（118元，12-01报道口径）': '118 元',
    'DeepInfer 昇腾950DT P50 首字时延（277ms，12-01报道口径）': '277ms',
    'DeepInfer 昇腾950DT 单流输出速度（138 tokens/s，12-01报道口径）': '138 tokens/s',
}
labels = {c['label']: c['value'] for c in claims}
for lab, val in REQUIRED_LABELS.items():
    check('标签逐字照抄：' + lab, labels.get(lab) == val, 'value=' + str(labels.get(lab)))
new_labels = [l for l in labels if l.startswith('DeepInfer')]
check('新建标签不超过 3 条', len(new_labels) <= 3, str(len(new_labels)) + ' 条')

vids = re.findall(r'<video[^>]*>', src)
check('三维片段数量 = 2', len(vids) == 2, str(len(vids)))
for i, v in enumerate(vids):
    check('video#%d muted' % i, 'muted' in v)
    check('video#%d playsinline' % i, 'playsinline' in v)
    check('video#%d poster 兜底' % i, 'poster="data:image/jpeg;base64,' in v)
    check('video#%d 显式 width/height' % i, ('width="640"' in v and 'height="360"' in v))
check('reduced-motion 降级样式存在', 'prefers-reduced-motion:reduce' in src and 'stage-still' in src)
check('base64 内联 WebM', src.count('data:video/webm;base64,') == 2, str(src.count('data:video/webm;base64,')))
check('无 <script src> 外链', '<script src=' not in src)
check('viewport meta', 'width=device-width' in src)

body = re.search(r'<body[^>]*>(.*)</body>', src, re.S).group(1)
body_text = re.sub(r'<script.*?</script>', '', body, flags=re.S)
body_text = re.sub(r'<[^>]+>', '', body_text)
body_text = re.sub(r'\s+', '', body_text)
print('正文长度（口径 E：body 内去空白字符）=', len(body_text))
check('报告存在且 >=1200B', os.path.exists(REPORT) and os.path.getsize(REPORT) >= 1200,
      (str(os.path.getsize(REPORT)) + ' bytes') if os.path.exists(REPORT) else 'missing')
print('RESULT:', 'ALL PASS' if ok else 'HAS FAILURES')
sys.exit(0 if ok else 1)
