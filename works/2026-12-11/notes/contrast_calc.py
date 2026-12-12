def lum(h):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    f=lambda c: c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def ratio(a,b):
    la,lb=lum(a),lum(b); hi,lo=max(la,lb),min(la,lb)
    return (hi+0.05)/(lo+0.05)
PAIRS=[
 ('正文 --ink / --paper','#171a18','#eaedea'),
 ('次要 --ink-2 / --paper','#4f5551','#eaedea'),
 ('三级 --ink-3 / --paper','#646b67','#eaedea'),
 ('陈铜 --brass / --paper','#7d5a1c','#eaedea'),
 ('陈铜 --brass / --brass-wash（图内标签）','#7d5a1c','#efe4cc'),
 ('石板 --slate / --slate-wash（图内标签）','#3d4a55','#e1e7ec'),
 ('三级 --ink-3 / 图三灰块','#646b67','#e8eae8'),
 ('涨 --up / --paper','#2d5016','#eaedea'),
 ('跌 --down / --paper','#a8382b','#eaedea'),
 ('三级 --ink-3 / --paper-raised','#646b67','#f4f6f4'),
 ('正文 --ink / --paper-raised','#171a18','#f4f6f4'),
 ('深色带 --deep-ink / --deep','#eef0ee','#121513'),
 ('深色带 --deep-2 / --deep','#b3bbb6','#121513'),
]
print('%-44s %8s  %s' % ('配对','对比度','判定'))
for n,a,b in PAIRS:
    r=ratio(a,b)
    print('%-44s %7.2f:1  %s' % (n,r,'PASS (≥4.5)' if r>=4.5 else 'FAIL'))
