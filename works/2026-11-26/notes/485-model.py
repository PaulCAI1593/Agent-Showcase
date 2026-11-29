# -*- coding: utf-8 -*-
"""算力粮草台账 · 三维片段造型层（单位：mm）
造型动词全部来自 sand3d：芯片 → 机柜 → 数据中心 → 电网。
导出 glb（沙盒导出时统一换算为米）。
"""
import sand3d as s3d

s3d.empty_scene()

STEEL = "#2C3533"
COPPER = "#C9752F"
GOLD = "#D9A441"
LED = "#63D2A6"


def rack(name, w=720, d=1000, h=2100, t=45, units=9):
    """机柜：四立柱 + 顶底板 + 一格格服务器"""
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.box(name + "_post", t, t, h),
                                x=sx * (w - t) / 2, y=sy * (d - t) / 2))
    parts.append(s3d.at(s3d.box(name + "_top", w, d, t), z=h - t))
    parts.append(s3d.at(s3d.box(name + "_bot", w, d, t)))
    parts.append(s3d.at(s3d.box(name + "_back", w, t, h - 2 * t), y=-(d - t) / 2, z=t))
    for i in range(units):
        parts.append(s3d.at(s3d.box(name + "_u%d" % i, w - 2.2 * t, d * 0.72, h * 0.052),
                            z=160 + i * (h - 340) / units))
    return parts


def chip(name, pkg=1500, die=780):
    """一颗被抽出来的芯片：封装 + 裸片 + 引脚"""
    parts = [s3d.at(s3d.box(name + "_pkg", pkg, pkg, 130), z=140),
             s3d.at(s3d.box(name + "_die", die, die, 38), z=270)]
    n = 7
    for i in range(n):
        x = -pkg / 2 + 100 + i * (pkg - 200) / (n - 1)
        parts.append(s3d.at(s3d.box(name + "_px", 55, 55, 130), x=x, y=-pkg / 2 + 45))
        parts.append(s3d.at(s3d.box(name + "_py", 55, 55, 130), x=x, y=pkg / 2 - 45))
    return parts


def pylon(name, h=7000, base=1500):
    """输电铁塔：塔身四腿 + 横撑 + 两层横担 + 绝缘子"""
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.box(name + "_leg", 75, 75, h),
                                x=sx * base / 2, y=sy * base / 2))
    for z in (h * 0.45, h * 0.75):
        parts.append(s3d.at(s3d.box(name + "_x", base * 1.15, 70, 70), z=z))
    for z, w in ((h * 0.78, 3400), (h * 0.55, 2600)):
        parts.append(s3d.at(s3d.box(name + "_arm", w, 100, 120), z=z))
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.cylinder(name + "_ins", 160, 340),
                                x=sx * w / 2, z=z - 340))
    return parts


def wire(name, p0, p1, sag=750, d=35, steps=7):
    """一段带垂度的电线"""
    pts = []
    for i in range(steps):
        k = i / (steps - 1.0)
        pts.append((p0[0] + (p1[0] - p0[0]) * k,
                    p0[1] + (p1[1] - p0[1]) * k,
                    p0[2] + (p1[2] - p0[2]) * k - sag * 4 * k * (1 - k)))
    return s3d.wire(name, pts, d)


# ── 场地 ────────────────────────────────────────────────
floor = s3d.at(s3d.box("floor", 16000, 11000, 120), x=400, y=-600)
s3d.material(floor, "concrete", color="#202927")
plinth = s3d.at(s3d.box("plinth", 7400, 3000, 100), x=-1000, y=400)
s3d.material(plinth, "steel", color="#232B29")

# ── 数据中心：四台机柜 ──────────────────────────────────
rack_x = [-3400, -1900, -400, 1100]
all_parts = []
for i, x in enumerate(rack_x):
    rp = rack("rack%d" % i)
    for p in rp:
        s3d.transform(p, x=x, y=400)
    all_parts += rp
    strip = s3d.at(s3d.box("led%d" % i, 35, 20, 1550), x=x - 300, y=920, z=300)
    s3d.material(strip, "glass", color=LED, emission=1.6, opacity=1.0)
    all_parts.append(strip)

# ── 一颗被抽出来的芯片 ─────────────────────────────────
cp = chip("chip")
for p in cp:
    s3d.transform(p, x=1800, y=3700, z=3000, rx=-34, ry=20)
for p in cp:
    if p.name.endswith("_die"):
        s3d.material(p, "brushed_steel", color="#B9C2C4")
    elif p.name.endswith("_pkg"):
        s3d.material(p, "aluminium", color="#7F878B")
    else:
        s3d.material(p, "brass", color=GOLD)
all_parts += cp

# ── 电网：铁塔 + 电线 ─────────────────────────────────
pp = pylon("pylon", h=6500)
for p in pp:
    s3d.transform(p, x=5200, y=-2900)
    s3d.material(p, "steel", color="#4A5553")
all_parts += pp

for i, x in enumerate(rack_x[:3]):
    w = wire("w%d" % i, (5200 - 1700, -2900, 5070), (x, 400, 2100), sag=850)
    s3d.material(w, "copper", color=COPPER)
    all_parts.append(w)

# 「一度电」：电线落到机房的那一点
spark = s3d.at(s3d.sphere("spark", 340), x=1100, y=400, z=2350)
s3d.material(spark, "glass", color=LED, emission=3.0)
all_parts.append(spark)

# ── 汇总导出 ───────────────────────────────────────────
root = s3d.group("ledger", floor, plinth, *all_parts)
s3d.export(root, "/app/working/shared/showcase/works/2026-11-26/notes/model/ledger_power.glb")
print("MODEL OK")
