#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""派单#500 三维产物构建 · 2026-12-02-ascend-118-yuan-hour

造型层：sand3d 动词（box/cylinder/torus/group/material/transform/export）
渲染层：bpy（相机 TRACK_TO + 位置关键帧 + Cycles + FFMPEG/WEBM）

用法：
  python 2026-12-02-ascend-3d-build.py test    # 只建几何 + 导 .glb
  python 2026-12-02-ascend-3d-build.py still   # 两张首帧 JPEG（poster）
  python 2026-12-02-ascend-3d-build.py webm    # 首帧 JPEG + 48 帧 WebM x2
解释器：/app/working/skill_pool/_venvs/sand3d/bin/python
"""
import math
import os
import sys

sys.path.append('/app/working/workspaces/agents/content-creator/skills/sand3d/scripts')
import sand3d as s3d
import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
POSTER_CARD = os.path.join(HERE, 'ascend-card-poster.jpg')
POSTER_RACK = os.path.join(HERE, 'ascend-rack-poster.jpg')
WEBM_CARD = os.path.join(HERE, 'ascend-card.webm')
WEBM_RACK = os.path.join(HERE, 'ascend-rack.webm')
GLB_CARD = os.path.join(HERE, 'ascend-card-model.glb')

mode = sys.argv[1] if len(sys.argv) > 1 else 'still'
DO_CARD = mode in ('still', 'webm', 'test')
DO_RACK = mode in ('still', 'webm', 'rack')

for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob, do_unlink=True)
for block in (bpy.data.meshes, bpy.data.cameras, bpy.data.lights):
    for item in list(block):
        if item.users == 0:
            block.remove(item)

s3d.units('m')

CARD_L = 0.267
CARD_H = 0.111
PCB_T = 0.0026
Z_TOP = CARD_H / 2.0
Z_BOT = -CARD_H / 2.0


def build_card(prefix, z0=0.0, fans=True, led=True):
    """一张昇腾 950DT 加速卡：PCB 立起，散热鳍片在 +Y 面，芯片封装在 -Y 面。"""
    parts = []
    # PCB（X 长 / Y 厚 / Z 高）
    pcb = s3d.box(prefix + '_pcb', CARD_L, PCB_T, CARD_H)
    pcb = s3d.transform(pcb, y=-PCB_T / 2, z=z0 + Z_BOT)
    s3d.material(pcb, 'plastic', color='#1A2028', roughness=0.55)
    parts.append(pcb)

    # 散热底板（竖直，与 PCB 平行）
    base = s3d.box(prefix + '_base', 0.190, 0.004, 0.076)
    base = s3d.transform(base, x=0.006, y=0.0027, z=z0 + 0.006)
    s3d.material(base, 'aluminium', color='#8D959D', roughness=0.38, metallic=1.0)
    parts.append(base)

    # 鳍片 44 片
    nfin = 44
    for i in range(nfin):
        fx = 0.006 - 0.0905 + i * (0.181 / (nfin - 1))
        fin = s3d.box('%s_fin%02d' % (prefix, i), 0.0011, 0.030, 0.076)
        fin = s3d.transform(fin, x=fx, y=0.0195, z=z0 + 0.006)
        s3d.material(fin, 'aluminium', color='#B4BCC4', roughness=0.3, metallic=1.0)
        parts.append(fin)

    # 均热板 / 芯片封装（-Y 面，金色）
    hs = s3d.box(prefix + '_die', 0.062, 0.0075, 0.062)
    hs = s3d.transform(hs, x=0.024, y=-0.0051, z=z0 - 0.031)
    s3d.material(hs, 'brass', color='#BE8A2C', roughness=0.28, metallic=1.0)
    parts.append(hs)

    # 核心阵列 4x4
    for r in range(4):
        for c in range(4):
            core = s3d.box('%s_core%d%d' % (prefix, r, c), 0.0115, 0.0016, 0.0115)
            core = s3d.transform(core,
                                  x=0.024 - 0.019 + c * 0.0127,
                                  y=-0.0096,
                                  z=z0 - 0.024 + r * 0.0127)
            s3d.material(core, 'plastic', color='#20272F', roughness=0.4)
            parts.append(core)

    # 供电模块（-Y 面）
    for i in range(6):
        vrm = s3d.box('%s_vrm%d' % (prefix, i), 0.015, 0.011, 0.012)
        vrm = s3d.transform(vrm, x=-0.100 + i * 0.021, y=-0.0068, z=z0 + 0.010)
        s3d.material(vrm, 'plastic', color='#252C35', roughness=0.45)
        parts.append(vrm)

    # 金手指
    for r in range(2):
        for i in range(3):
            finger = s3d.box('%s_fg%d%d' % (prefix, r, i), 0.086, 0.0011, 0.0022)
            finger = s3d.transform(finger, x=-0.020,
                                    y=-0.0032 - r * 0.0014,
                                    z=z0 + Z_BOT + 0.004 + i * 0.0027)
            s3d.material(finger, 'brass', color='#C9A24B', roughness=0.25, metallic=0.95)
            parts.append(finger)

    # 挡板
    br = s3d.box(prefix + '_bracket', 0.0016, 0.112, 0.104)
    br = s3d.transform(br, x=-CARD_L / 2 + 0.0009, y=0.0, z=z0 + Z_BOT + 0.052)
    s3d.material(br, 'steel', color='#7B838B', roughness=0.42, metallic=1.0)
    parts.append(br)

    # 状态灯（-Y 面顶边）
    if led:
        l = s3d.box(prefix + '_led', 0.028, 0.0016, 0.0024)
        l = s3d.transform(l, x=0.100, y=-0.0022, z=z0 + Z_TOP - 0.006)
        s3d.material(l, 'plastic', color='#FFC24A', emission=3.0, roughness=0.35)
        parts.append(l)

    # 风扇（+Y 面）
    if fans:
        for k, (fx, fz) in enumerate(((-0.086, 0.030), (-0.030, -0.014))):
            ring = s3d.torus('%s_fanring%d' % (prefix, k), 0.044, 0.005)
            ring = s3d.transform(ring, x=fx, y=0.0185, z=z0 + fz, rx=90)
            s3d.material(ring, 'plastic', color='#1C222A', roughness=0.45)
            parts.append(ring)
            hub = s3d.cylinder('%s_hub%d' % (prefix, k), 0.013, 0.007)
            hub = s3d.transform(hub, x=fx, y=0.0155, z=z0 + fz, rx=90)
            s3d.material(hub, 'aluminium', color='#A8B0B8', roughness=0.32, metallic=1.0)
            parts.append(hub)
            for b in range(7):
                blade = s3d.box('%s_blade%d%d' % (prefix, k, b), 0.034, 0.0016, 0.009)
                blade = s3d.transform(blade, x=fx, y=0.0165, z=z0 + fz,
                                      ry=b * 360.0 / 7 + 12 * k)
                s3d.material(blade, 'plastic', color='#272E37', roughness=0.45)
                parts.append(blade)
    return parts


def hide_all_meshes():
    for ob in bpy.data.objects:
        if ob.type == 'MESH':
            ob.hide_render = True
            ob.hide_viewport = True


# ── 场景 A：单卡 ────────────────────────────────────────────────────────
card_parts = build_card('c')
card_root = s3d.group('ascend950dt', *card_parts)
s3d.export(card_root, GLB_CARD)
print('glb ->', GLB_CARD, os.path.getsize(GLB_CARD), 'bytes', flush=True)
if mode == 'test':
    print('card parts:', len(card_parts))
    sys.exit(0)

scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 28
scene.cycles.use_denoising = True
scene.cycles.denoiser = 'OPENIMAGEDENOISE'
scene.render.resolution_x = 640
scene.render.resolution_y = 360
scene.render.fps = 24

world = bpy.data.worlds.new('space')
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes['Background']
bg.inputs[0].default_value = (0.010, 0.013, 0.020, 1.0)
bg.inputs[1].default_value = 1.0

cam_data = bpy.data.cameras.new('cam')
cam_data.lens = 55
cam = bpy.data.objects.new('cam', cam_data)
scene.collection.objects.link(cam)
scene.camera = cam

tgt = bpy.data.objects.new('tgt', None)
scene.collection.objects.link(tgt)
tgt.location = (0.0, 0.0, 0.0)
con = cam.constraints.new('TRACK_TO')
con.target = tgt
con.track_axis = 'TRACK_NEGATIVE_Z'
con.up_axis = 'UP_Y'

key_data = bpy.data.lights.new('key', type='AREA')
key_data.energy, key_data.size = 13, 1.1
key_data.color = (0.86, 0.92, 1.0)
key = bpy.data.objects.new('key', key_data)
scene.collection.objects.link(key)
key.location = (-0.35, -0.45, 0.55)
key.rotation_euler = (math.radians(34), 0, math.radians(-38))

rim_data = bpy.data.lights.new('rim', type='AREA')
rim_data.energy, rim_data.size = 16, 0.8
rim_data.color = (1.0, 0.76, 0.44)
rim = bpy.data.objects.new('rim', rim_data)
scene.collection.objects.link(rim)
rim.location = (0.50, 0.38, 0.38)
rim.rotation_euler = (math.radians(64), 0, math.radians(128))

fill_data = bpy.data.lights.new('fill', type='AREA')
fill_data.energy, fill_data.size = 4.5, 0.8
fill = bpy.data.objects.new('fill', fill_data)
scene.collection.objects.link(fill)
fill.location = (0.05, -0.52, 0.10)
fill.rotation_euler = (math.radians(84), 0, math.radians(4))

sun_data = bpy.data.lights.new('sun', type='SUN')
sun_data.energy = 0.18
sun = bpy.data.objects.new('sun', sun_data)
scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(48), 0, math.radians(-24))


def place(yaw_deg, elev_deg=16.0, r=0.62, tz=0.0):
    y = math.radians(yaw_deg)
    e = math.radians(elev_deg)
    cam.location = (r * math.cos(e) * math.sin(y),
                    -r * math.cos(e) * math.cos(y),
                    r * math.sin(e) + tz)


def render_still(path, pose):
    place(*pose)
    scene.render.image_settings.file_format = 'JPEG'
    scene.render.image_settings.quality = 82
    scene.render.filepath = path
    scene.frame_set(1)
    bpy.ops.render.render(write_still=True)
    print('still ->', path, os.path.getsize(path), 'bytes', flush=True)


def render_webm(path, frames, pose_fn):
    for i in range(1, frames + 1):
        pose_fn(i, frames)
        cam.keyframe_insert('location', frame=i)
    scene.render.image_settings.file_format = 'FFMPEG'
    scene.render.ffmpeg.format = 'WEBM'
    scene.render.ffmpeg.codec = 'WEBM'
    scene.render.ffmpeg.constant_rate_factor = 'HIGH'
    scene.render.ffmpeg.ffmpeg_preset = 'GOOD'
    scene.render.filepath = path
    scene.frame_start, scene.frame_end = 1, frames
    bpy.ops.render.render(animation=True)
    print('webm ->', path, os.path.getsize(path), 'bytes', flush=True)


# 场景 A 渲染
tgt.location = (0.005, 0.0, 0.0)
if DO_CARD:
    render_still(POSTER_CARD, (-34, 11, 0.56, -0.004))
if mode in ('webm', 'rack') and DO_CARD:
    def pose_card(i, n):
        t = (i - 1) / float(n)
        place(-34 + 42 * t, 11 + 5 * math.sin(2 * math.pi * t), 0.56 - 0.035 * t, -0.004)
    render_webm(WEBM_CARD, 48, pose_card)

# ── 场景 B：一柜六卡 ────────────────────────────────────────────────────
hide_all_meshes()
key_data.energy, rim_data.energy, fill_data.energy, sun_data.energy = 7.5, 9.0, 2.6, 0.11
rack_parts = []
for i in range(6):
    rack_parts += build_card('r%d' % i, z0=0.060 + i * 0.118, fans=False)
for side in (-1, 1):
    post = s3d.box('rack_post%d' % side, 0.012, 0.30, 0.78)
    post = s3d.transform(post, x=side * 0.150, y=0.0, z=0.39)
    s3d.material(post, 'steel', color='#414950', roughness=0.48, metallic=1.0)
    rack_parts.append(post)
for i in range(6):
    shelf = s3d.box('rack_shelf%d' % i, 0.312, 0.24, 0.008)
    shelf = s3d.transform(shelf, x=0.0, y=-0.02, z=0.0 + i * 0.118)
    s3d.material(shelf, 'steel', color='#303740', roughness=0.52, metallic=1.0)
    rack_parts.append(shelf)
rack_root = s3d.group('rack', *rack_parts)

tgt.location = (0.0, 0.0, 0.36)
if DO_RACK:
    render_still(POSTER_RACK, (22, 12, 1.62, 0.33))
if mode in ('webm', 'rack') and DO_RACK:
    def pose_rack(i, n):
        t = (i - 1) / float(n)
        place(22 - 28 * t, 12 + 3 * math.sin(2 * math.pi * t), 1.62 - 0.34 * t, 0.33)
    render_webm(WEBM_RACK, 48, pose_rack)
