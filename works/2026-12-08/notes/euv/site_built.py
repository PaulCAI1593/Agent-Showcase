# -*- coding: utf-8 -*-
"""site_built.py — 在建晶圆厂（台积电 P5 一侧：已浇筑、已上塔吊）

尺度：毫米。楼高约 4200，占地 9000 × 6000。
"""
import sand3d as s3d


def multi(name, ob):
    return s3d.group(name, *(ob if isinstance(ob, list) else [ob]))


def site_built():
    slab = s3d.box("slab", 9000, 6000, 120)
    s3d.material(slab, "concrete", color="#35383f", roughness=0.9)

    # 柱网
    col = s3d.box("col", 260, 260, 4200)
    s3d.material(col, "concrete", color="#4d515c", roughness=0.86)
    cols = s3d.at(col, on=s3d.grid(5, 4, 1800, 1500), z=120)
    col_grp = multi("cols", cols)

    # 楼板梁
    beam_x = s3d.box("beam_x", 9000, 200, 300)
    s3d.material(beam_x, "concrete", color="#454953", roughness=0.88)
    beams = s3d.at(beam_x, on=s3d.grid(1, 4, 0, 1500), z=4320)
    beam_grp = multi("beams", beams)

    # 塔吊：立柱 + 臂
    mast = s3d.at(s3d.box("mast", 240, 240, 5200), x=3400, y=-2000, z=120)
    s3d.material(mast, "painted_metal", color="#d69a33", roughness=0.5, metallic=0.4)

    jib = s3d.at(s3d.box("jib", 5200, 190, 190), x=1700, y=-2000, z=5220)
    s3d.material(jib, "painted_metal", color="#d69a33", roughness=0.5, metallic=0.4)

    counter = s3d.at(s3d.box("counter", 700, 440, 440), x=-700, y=-2000, z=5150)
    s3d.material(counter, "concrete", color="#5a5e69", roughness=0.9)

    cab = s3d.at(s3d.box("cab", 340, 280, 320), x=2400, y=-2000, z=4970)
    s3d.material(cab, "painted_metal", color="#a87c2a", roughness=0.55, metallic=0.4)

    # 工地灯（两盏）
    lamp_a = s3d.at(s3d.cylinder("lamp_a", 420, 70), x=-3200, y=1600, z=2900, rx=90)
    s3d.material(lamp_a, "light", color="#ffd9a0", emission=2.6, roughness=0.4)
    lamp_b = s3d.at(s3d.cylinder("lamp_b", 340, 70), x=1400, y=2200, z=2500, rx=90)
    s3d.material(lamp_b, "light", color="#ffc98a", emission=2.2, roughness=0.4)

    # 灯架
    pole_a = s3d.at(s3d.cylinder("pole_a", 90, 2900), x=-3200, y=1600, z=120)
    s3d.material(pole_a, "brushed_steel", color="#6e7684", roughness=0.45, metallic=0.7)

    # 围挡
    fence = s3d.at(s3d.box("fence", 9000, 60, 300), y=-3000, z=120)
    s3d.material(fence, "painted_metal", color="#28374d", roughness=0.6, metallic=0.3)

    return s3d.assembly("site_built", slab, col_grp, beam_grp, mast, jib, counter,
                        cab, lamp_a, lamp_b, pole_a, fence)
