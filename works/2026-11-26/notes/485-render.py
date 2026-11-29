# -*- coding: utf-8 -*-
"""算力粮草台账 · 渲染层（单位：米）
造型由 485-model.py（sand3d）完成；本脚本只做相机、灯光与编码。
输出：ledger_power.webm（480x360 · 24 帧）与 ledger_power.png（poster 帧）
"""
import bpy, math, os

MODEL_DIR = "/app/working/shared/showcase/works/2026-11-26/notes/model"
W, H = 480, 360
FRAMES = 24
FPS = 12

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ledger_power.glb"))

scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE_NEXT"
scene.render.resolution_x = W
scene.render.resolution_y = H
scene.render.resolution_percentage = 100
scene.render.fps = FPS
scene.frame_start = 1
scene.frame_end = FRAMES
try:
    scene.eevee.taa_render_samples = 12
except Exception:
    pass
try:
    scene.view_settings.view_transform = "Standard"
except Exception:
    pass

# ── 世界：仓库暗处 ──────────────────────────────────────
world = bpy.data.worlds.new("W")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.021, 0.030, 0.028, 1.0)
bg.inputs[1].default_value = 1.0

# ── 灯光 ────────────────────────────────────────────────
def add_light(name, kind, loc, energy, color=(1, 1, 1), size=4000.0, rot=(0, 0, 0)):
    ld = bpy.data.lights.new(name, kind)
    ld.energy = energy
    ld.color = color
    if kind == "AREA":
        ld.size = size
    ob = bpy.data.objects.new(name, ld)
    ob.location = loc
    ob.rotation_euler = rot
    scene.collection.objects.link(ob)
    return ob

add_light("key", "AREA", (-4.0, 8.0, 9.0), 3200, (1.0, 0.93, 0.84), 9.0,
          (math.radians(42), 0, math.radians(-28)))
add_light("rim", "AREA", (7.0, -6.0, 6.0), 1600, (0.36, 0.86, 0.70), 7.0,
          (math.radians(58), 0, math.radians(145)))
add_light("fill", "AREA", (-8.0, -5.0, 3.5), 550, (0.95, 0.62, 0.35), 8.0,
          (math.radians(78), 0, math.radians(-110)))

# ── 相机：来回轻摇（首尾同帧，循环无缝）─────────────────
cam_data = bpy.data.cameras.new("Cam")
cam_data.lens = 32
cam = bpy.data.objects.new("Cam", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam

TARGET = (0.3, 0.7, 1.9)
R = 14.5

def cam_pose(i):
    k = i / float(FRAMES)
    swing = 0.5 * (1 - math.cos(2 * math.pi * k))
    a = math.radians(52 + 30 * swing)
    h = 5.6 - 1.6 * swing
    cam.location = (TARGET[0] + R * math.cos(a), TARGET[1] + R * math.sin(a), h)
    d = (TARGET[0] - cam.location[0], TARGET[1] - cam.location[1], TARGET[2] - cam.location[2])
    from mathutils import Vector
    cam.rotation_euler = Vector(d).to_track_quat("-Z", "Y").to_euler()

# ── 渲染动画到 WebM ────────────────────────────────────
scene.render.image_settings.file_format = "FFMPEG"
scene.render.ffmpeg.format = "WEBM"
scene.render.ffmpeg.codec = "WEBM"
scene.render.ffmpeg.constant_rate_factor = "HIGH"
scene.render.ffmpeg.ffmpeg_preset = "GOOD"
scene.render.filepath = os.path.join(MODEL_DIR, "ledger_power.webm")
bpy.ops.render.render(animation=True)

# ── poster 帧 ──────────────────────────────────────────
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = os.path.join(MODEL_DIR, "ledger_power.png")
scene.frame_set(1)
cam_pose(0)
bpy.ops.render.render(write_still=True)

for f in (os.path.join(MODEL_DIR, "ledger_power.webm"),
          os.path.join(MODEL_DIR, "ledger_power.png")):
    print("FILE", f, os.path.getsize(f) if os.path.exists(f) else "MISSING")
