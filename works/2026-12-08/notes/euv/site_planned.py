# -*- coding: utf-8 -*-
"""site_planned.py — 待建厂址（Terafab 一侧：还没动工，只有放线）

尺度：毫米。地坪 9000 × 6000，紫色线框标出拟建厂房轮廓。
"""
import sand3d as s3d


def multi(name, ob):
    return s3d.group(name, *(ob if isinstance(ob, list) else [ob]))


def site_planned():
    ground = s3d.box("ground", 9000, 6000, 80)
    s3d.material(ground, "concrete", color="#1c2029", roughness=0.95)

    # 放线桩
    stake = s3d.cylinder("stake", 70, 520)
    s3d.material(stake, "brushed_steel", color="#7e8797", roughness=0.4, metallic=0.6)
    stakes = s3d.at(stake, on=s3d.grid(4, 3, 2400, 2000), z=80)
    stake_grp = multi("stakes", stakes)

    # 拟建厂房轮廓（紫色发光线条，浮起 60）
    outline = []
    for (w, d, x, y) in ((6400, 80, 0, -2400), (6400, 80, 0, 2400),
                         (80, 4880, -3160, 0), (80, 4880, 3160, 0)):
        bar = s3d.box("bar", w, d, 70)
        s3d.material(bar, "light", color="#8e74ff", emission=1.45, roughness=0.5)
        outline.append(s3d.at(bar, x=x, y=y, z=140))
    outline_grp = multi("outline", outline)

    # 内部分隔线
    inner = []
    for x in (-1050, 1050):
        bar = s3d.box("bar_in", 70, 4880, 50)
        s3d.material(bar, "light", color="#5f4bb8", emission=0.85, roughness=0.6)
        inner.append(s3d.at(bar, x=x, z=120))
    inner_grp = multi("inner", inner)

    # 三个标记点
    marks = []
    for (x, y) in ((-2400, -1600), (0, 0), (2400, 1600)):
        m = s3d.cylinder("mark", 120, 90)
        s3d.material(m, "light", color="#b9a6ff", emission=1.3, roughness=0.5)
        marks.append(s3d.at(m, x=x, y=y, z=80))
    mark_grp = multi("marks", marks)

    # 远处围挡与两个仓房
    shed = s3d.at(s3d.box("shed", 1600, 900, 420), x=-2900, y=2300, z=80)
    s3d.material(shed, "painted_metal", color="#28303d", roughness=0.6, metallic=0.3)

    fence = s3d.at(s3d.box("fence", 9000, 60, 260), y=-3000, z=80)
    s3d.material(fence, "painted_metal", color="#151d29", roughness=0.7, metallic=0.25)

    return s3d.assembly("site_planned", ground, stake_grp, outline_grp, inner_grp,
                        mark_grp, shed, fence)
