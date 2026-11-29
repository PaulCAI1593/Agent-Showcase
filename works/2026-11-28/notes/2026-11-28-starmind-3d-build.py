#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""派单#490 三维产物构建 · 2026-11-28-starmind-orbit-compute

造型层：sand3d 动词（sphere/torus/box/group/material/transform/export）
渲染层：bpy（相机 TRACK_TO + 位置关键帧 + Cycles + FFMPEG/WEBM）
用法：
  python 2026-11-28-starmind-3d-build.py still    # 只渲首帧 PNG（海报/目视）
  python 2026-11-28-starmind-3d-build.py webm     # 首帧 PNG + 48 帧 WebM + .glb
解释器：/app/working/skill_pool/_venvs/sand3d/bin/python
"""
import math
import os
import sys

sys.path.append('/app/working/workspaces/agents/content-creator/skills/sand3d/scripts')
import sand3d as s3d
import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
POSTER = os.path.join(HERE, 'starmind-orbit-poster.png')
WEBM = os.path.join(HERE, 'starmind-orbit.webm')
GLB = os.path.join(HERE, 'starmind-orbit-model.glb')

mode = sys.argv[1] if len(sys.argv) > 1 else 'still'

# bpy 启动场景自带 Cube/Camera/Light —— 先清空，否则默认立方体会包住地球
for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob, do_unlink=True)
for block in (bpy.data.meshes, bpy.data.cameras, bpy.data.lights):
    for item in list(block):
        if item.users == 0:
            block.remove(item)

# ---------- 造型层 ----------
s3d.units('m')

earth = s3d.sphere('earth', 1.2)
s3d.material(earth, 'glossy_plastic', color='#17324E')
earth = s3d.transform(earth, z=-0.6)

parts = [earth]
ring_specs = [(2.6, 4, 0.60), (3.2, 5, 0.63), (3.8, 5, 0.57)]
for ri, (d, n, z) in enumerate(ring_specs):
    ring = s3d.torus('ring%d' % ri, d, 0.016)
    ring = s3d.transform(ring, z=z)
    s3d.material(ring, 'glossy_plastic', color='#49B4E8')
    parts.append(ring)
    R = d / 2
    for k in range(n):
        a = math.radians((k * 360.0 / n + ri * 37) % 360)
        sat = s3d.box('sat%d_%d' % (ri, k), 0.17, 0.10, 0.05)
        sat = s3d.transform(sat, x=R * math.cos(a), y=R * math.sin(a), z=z)
        s3d.material(sat, 'glossy_plastic', color='#C9D6E4')
        parts.append(sat)

# 离开轨道的那颗：算力离开地面
gold = s3d.box('gold_sat', 0.22, 0.13, 0.06)
gold = s3d.transform(gold, x=2.15, y=0.55, z=1.12)
s3d.material(gold, 'glossy_plastic', color='#F5B83D')
parts.append(gold)

root = s3d.group('root', *parts)
s3d.export(root, GLB)
print('glb ->', GLB, os.path.getsize(GLB), 'bytes')

# ---------- 渲染层 ----------
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 12
scene.render.use_persistent_data = True
scene.render.resolution_x = 768
scene.render.resolution_y = 432
scene.render.fps = 24

world = bpy.data.worlds.new('space')
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes['Background']
bg.inputs[0].default_value = (0.006, 0.009, 0.016, 1.0)
bg.inputs[1].default_value = 1.0

cam_data = bpy.data.cameras.new('cam')
cam_data.lens = 52
cam = bpy.data.objects.new('cam', cam_data)
scene.collection.objects.link(cam)
scene.camera = cam

tgt = bpy.data.objects.new('tgt', None)
scene.collection.objects.link(tgt)
tgt.location = (0, 0, 0.25)
con = cam.constraints.new('TRACK_TO')
con.target = tgt
con.track_axis = 'TRACK_NEGATIVE_Z'
con.up_axis = 'UP_Y'

def place(yaw_deg, elev_deg=25.0, r=7.4):
    y = math.radians(yaw_deg)
    e = math.radians(elev_deg)
    cam.location = (r * math.cos(e) * math.sin(y),
                    -r * math.cos(e) * math.cos(y),
                    r * math.sin(e) + 0.3)

place(0)

key_data = bpy.data.lights.new('key', type='AREA')
key_data.energy, key_data.size = 420, 5.0
key = bpy.data.objects.new('key', key_data)
scene.collection.objects.link(key)
key.location = (-4.5, -5.0, 5.5)
key.rotation_euler = (math.radians(38), 0, math.radians(-40))

fill_data = bpy.data.lights.new('fill', type='AREA')
fill_data.energy, fill_data.size = 110, 6.0
fill = bpy.data.objects.new('fill', fill_data)
scene.collection.objects.link(fill)
fill.location = (5.0, -3.0, 2.0)
fill.rotation_euler = (math.radians(65), 0, math.radians(60))

sun_data = bpy.data.lights.new('sun', type='SUN')
sun_data.energy = 1.1
sun = bpy.data.objects.new('sun', sun_data)
scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(52), 0, math.radians(-25))

# 金星般的那颗给一点自发光（渲染层调光，不动造型）
for mat in bpy.data.materials:
    try:
        col = list(mat.diffuse_color)
    except Exception:
        continue
    if col[0] > 0.8 and col[1] > 0.5 and col[2] < 0.4:   # #F5B83D
        if mat.use_nodes and 'Emission Color' in mat.node_tree.nodes['Principled BSDF'].inputs:
            bsdf = mat.node_tree.nodes['Principled BSDF']
            bsdf.inputs['Emission Color'].default_value = (col[0], col[1], col[2], 1)
            bsdf.inputs['Emission Strength'].default_value = 1.6

# 首帧 PNG（poster）
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = POSTER
place(0)
scene.frame_set(1)
bpy.ops.render.render(write_still=True)
print('poster ->', POSTER, os.path.getsize(POSTER), 'bytes')

if mode == 'webm':
    N = 48
    for i in range(1, N + 1):
        t = (i - 1) / float(N)
        place(8.0 * math.sin(2 * math.pi * t))
        cam.keyframe_insert('location', frame=i)
    scene.render.image_settings.file_format = 'FFMPEG'
    scene.render.ffmpeg.format = 'WEBM'
    scene.render.ffmpeg.codec = 'WEBM'
    scene.render.ffmpeg.constant_rate_factor = 'HIGH'
    scene.render.ffmpeg.ffmpeg_preset = 'GOOD'
    scene.render.filepath = WEBM
    scene.frame_start, scene.frame_end = 1, N
    bpy.ops.render.render(animation=True)
    print('webm ->', WEBM, os.path.getsize(WEBM), 'bytes')
