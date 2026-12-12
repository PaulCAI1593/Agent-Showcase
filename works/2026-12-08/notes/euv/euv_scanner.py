# -*- coding: utf-8 -*-
"""euv_scanner.py — 极紫外光刻机（抽象工业造型，造型层全部 sand3d 动词）

尺度：毫米。整机高约 1900，宽 1900。
造型目标：一台「有分量」的光刻机 —— 底座、灯塔、横臂、掩模台、晶圆台，
一条从灯塔射向晶圆台的紫色光路。
"""
import sand3d as s3d


def multi(name, ob):
    return s3d.group(name, *(ob if isinstance(ob, list) else [ob]))


def euv_scanner():
    base = s3d.box("base", 1900, 1040, 150)
    s3d.material(base, "painted_metal", color="#2b313d", roughness=0.44, metallic=0.35)

    plinth = s3d.at(s3d.box("plinth", 1780, 920, 70), z=150)
    s3d.material(plinth, "brushed_steel", color="#9aa4b3", roughness=0.34, metallic=0.7)

    # 灯塔：后立柱
    tower = s3d.at(s3d.box("tower", 640, 780, 1460), z=220, y=250)
    s3d.material(tower, "painted_metal", color="#343b49", roughness=0.38, metallic=0.4)

    tower_face = s3d.at(s3d.box("tower_face", 660, 40, 1200), z=300, y=-160)
    s3d.material(tower_face, "brushed_steel", color="#a3adba", roughness=0.3, metallic=0.75)

    # 横臂：灯塔向前伸出
    arm = s3d.at(s3d.box("arm", 520, 900, 300), z=1420, y=-100)
    s3d.material(arm, "painted_metal", color="#343b49", roughness=0.38, metallic=0.4)

    # 照明头
    head = s3d.at(s3d.box("head", 600, 620, 300), z=1720, y=-120)
    s3d.material(head, "aluminium", color="#ccd4e0", roughness=0.24, metallic=0.85)

    head_ring = s3d.at(s3d.cylinder("head_ring", 420, 70), z=1700, y=-120)
    s3d.material(head_ring, "brushed_steel", color="#aab4c1", roughness=0.28, metallic=0.8)

    # 掩模台
    reticle = s3d.at(s3d.box("reticle", 460, 460, 26), z=1290, y=-120)
    s3d.material(reticle, "brushed_steel", color="#c2cbd7", roughness=0.22, metallic=0.9)

    reticle_gap = s3d.at(s3d.box("reticle_gap", 380, 380, 8), z=1316, y=-120)
    s3d.material(reticle_gap, "glass", color="#4b3f86", roughness=0.12, metallic=0.2, opacity=0.85)

    # 晶圆台
    stage_col = s3d.at(s3d.cylinder("stage_col", 460, 520), z=220, y=-120)
    s3d.material(stage_col, "painted_metal", color="#2e3441", roughness=0.4, metallic=0.45)

    stage = s3d.at(s3d.box("stage", 780, 780, 74), z=740, y=-120)
    s3d.material(stage, "aluminium", color="#bcc5d1", roughness=0.26, metallic=0.8)

    wafer = s3d.at(s3d.cylinder("wafer", 580, 16), z=814, y=-120)
    s3d.material(wafer, "glass", color="#6f5fd6", roughness=0.06, metallic=0.55)

    # 前方装载门板
    door = s3d.at(s3d.box("door", 620, 26, 520), z=300, y=-524)
    s3d.material(door, "painted_metal", color="#222833", roughness=0.5, metallic=0.3)

    handle = s3d.at(s3d.cylinder("handle", 40, 380), z=440, y=-552, rx=90)
    s3d.material(handle, "brushed_steel", color="#98a2b0", roughness=0.3, metallic=0.85)

    # 光路：一束紫光
    beam = s3d.at(s3d.cylinder("beam", 200, 340), z=990, y=-120)
    s3d.material(beam, "light", color="#7f66ff", emission=1.5, roughness=0.4)

    # 侧向散热格栅
    vents = s3d.at(s3d.box("vent", 18, 560, 520), z=420, x=324, y=250)
    s3d.material(vents, "brushed_steel", color="#4c5462", roughness=0.42, metallic=0.7)

    strip = s3d.at(s3d.box("strip", 22, 14, 620), z=420, y=-186, x=250)
    s3d.material(strip, "light", color="#63e0ff", emission=1.8, roughness=0.4)

    strip2 = s3d.at(s3d.box("strip2", 22, 14, 620), z=420, y=-186, x=282)
    s3d.material(strip2, "light", color="#63e0ff", emission=1.4, roughness=0.4)

    return s3d.assembly("euv_scanner", base, plinth, tower, tower_face, arm, head, strip, strip2,
                        head_ring, reticle, reticle_gap, stage_col, stage, wafer,
                        door, handle, beam, vents)
