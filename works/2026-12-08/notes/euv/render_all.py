# -*- coding: utf-8 -*-
"""render_all.py — 渲染层（bpy）：三段片段 + 三张海报

造型来自同目录 *.py（sand3d 动词），这里只管相机/灯光/出图。
要点（2026-12-08 实测）：
  * 场景单位是毫米 → 相机 clip_end 必须放大（默认 100 会把整个模型裁掉）
  * 灯光功率按距离平方给，SCALE 环境变量统一调曝光
产物落在 notes/euv/，由 build_euv_fab.py base64 内联进作品页。
"""
import importlib.util
import math
import os

import bpy
import mathutils
import sand3d as s3d

HERE = os.path.dirname(os.path.abspath(__file__))
W = int(os.environ.get("EUV_W", "640"))
H = int(os.environ.get("EUV_H", "360"))
SAMPLES = int(os.environ.get("EUV_SAMPLES", "16"))
FRAMES = int(os.environ.get("EUV_FRAMES", "24"))
SCALE = float(os.environ.get("EUV_SCALE", "1.0"))
POSTER_ONLY = os.environ.get("EUV_POSTER_ONLY", "0") == "1"


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def aim(cam, target):
    d = (mathutils.Vector(target) - cam.location)
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def place(cam, target, radius, az0, z):
    a = math.radians(az0)
    cam.location = (target[0] + radius * math.cos(a),
                    target[1] + radius * math.sin(a), z)
    aim(cam, target)


def fresh_world(bg, strength=1.0):
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = SAMPLES
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 3
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 2
    scene.cycles.transmission_bounces = 2
    scene.cycles.volume_bounces = 0
    scene.cycles.transparent_max_bounces = 2
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.05
    scene.render.resolution_x, scene.render.resolution_y = W, H
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"

    world = bpy.data.worlds.new("w")
    world.use_nodes = True
    bg_node = world.node_tree.nodes["Background"]
    bg_node.inputs[0].default_value = (bg[0], bg[1], bg[2], 1.0)
    bg_node.inputs[1].default_value = strength
    scene.world = world
    return scene


def add_area(scene, name, energy, size, color, loc):
    d = bpy.data.lights.new(name, type="AREA")
    d.energy, d.size, d.color = energy * SCALE, size, color
    o = bpy.data.objects.new(name, d)
    scene.collection.objects.link(o)
    o.location = loc
    return o


def add_point(scene, name, energy, color, loc):
    d = bpy.data.lights.new(name, type="POINT")
    d.energy, d.color = energy * SCALE, color
    o = bpy.data.objects.new(name, d)
    scene.collection.objects.link(o)
    o.location = loc
    return o


def add_camera(scene, lens=50):
    d = bpy.data.cameras.new("cam")
    d.lens = lens
    d.clip_start = 1.0
    d.clip_end = 400000.0
    c = bpy.data.objects.new("cam", d)
    scene.collection.objects.link(c)
    scene.camera = c
    return c


def floor(scene, color="#12151b", rough=0.95, size=16000):
    f = s3d.box("floor", size, size, 60)
    s3d.material(f, "concrete", color=color, roughness=rough)
    s3d.at(f, z=-60)
    return f


def render_clip(scene, path, cam, target, radius, az0, sweep, z):
    r = scene.render
    r.image_settings.file_format = "FFMPEG"
    r.ffmpeg.format = "WEBM"
    r.ffmpeg.codec = "WEBM"
    r.ffmpeg.constant_rate_factor = "HIGH"
    r.ffmpeg.ffmpeg_preset = "GOOD"
    r.filepath = path
    scene.frame_start, scene.frame_end = 1, FRAMES
    for i in range(1, FRAMES + 1):
        scene.frame_set(i)
        t = (i - 1) / float(FRAMES - 1)
        place(cam, target, radius, az0 + sweep * t, z)
    bpy.ops.render.render(animation=True)
    return os.path.getsize(path)


def poster(scene, path, cam, target, radius, az0, z, quality=86):
    r = scene.render
    r.image_settings.file_format = "JPEG"
    r.image_settings.quality = quality
    r.filepath = path
    scene.frame_set(1)
    place(cam, target, radius, az0, z)
    bpy.ops.render.render(write_still=True)
    return os.path.getsize(path)


def shot(scene, cam, target, radius, az0, sweep, z, clip, jpg):
    if not POSTER_ONLY:
        n = render_clip(scene, clip, cam, target, radius, az0, sweep, z)
    else:
        n = 0
    m = poster(scene, jpg, cam, target, radius, az0, z)
    print("%s clip=%d jpg=%d" % (os.path.basename(jpg), n, m), flush=True)


def scene_hero():
    s3d.empty_scene()
    scene = fresh_world((0.016, 0.020, 0.038), 1.0)
    floor(scene, "#12151b", 0.95)
    model = load("euv_scanner").euv_scanner()
    s3d.export(model, os.path.join(HERE, "euv_scanner.glb"))

    add_area(scene, "key", 210000000, 1400, (1.0, 0.95, 0.86), (-2600, -2400, 3600))
    add_area(scene, "rim", 120000000, 1200, (0.46, 0.60, 1.0), (2800, 2200, 2400))
    add_area(scene, "fill", 70000000, 3000, (0.72, 0.78, 1.0), (2200, -3200, 900))
    add_point(scene, "beam", 800000, (0.62, 0.45, 1.0), (0, -120, 1150))

    cam = add_camera(scene, 55)
    shot(scene, cam, (0, -60, 1000), 6000, -128, 30, 1500,
         os.path.join(HERE, "euv_scanner.webm"), os.path.join(HERE, "euv_scanner.jpg"))


def scene_built():
    s3d.empty_scene()
    scene = fresh_world((0.012, 0.016, 0.030), 1.0)
    floor(scene, "#0d0f15", 0.95)
    model = load("site_built").site_built()
    s3d.export(model, os.path.join(HERE, "site_built.glb"))

    add_area(scene, "moon", 300000000, 3000, (0.36, 0.46, 0.9), (-3000, 3000, 5200))
    add_point(scene, "work_a", 40000000, (1.0, 0.82, 0.56), (-3200, 1600, 2750))
    add_point(scene, "work_b", 25000000, (1.0, 0.80, 0.54), (1400, 2200, 2350))
    add_area(scene, "edge", 80000000, 1600, (0.55, 0.68, 1.0), (3200, -2800, 1500))

    cam = add_camera(scene, 44)
    shot(scene, cam, (600, 100, 2400), 17000, -142, 22, 4600,
         os.path.join(HERE, "site_built.webm"), os.path.join(HERE, "site_built.jpg"))


def scene_planned():
    s3d.empty_scene()
    scene = fresh_world((0.020, 0.024, 0.048), 1.0)
    floor(scene, "#0b0d14", 0.96)
    model = load("site_planned").site_planned()
    s3d.export(model, os.path.join(HERE, "site_planned.glb"))

    add_area(scene, "dusk", 220000000, 4000, (0.52, 0.60, 1.0), (-2000, 3600, 4000))
    add_area(scene, "horizon", 70000000, 2600, (0.30, 0.38, 0.85), (3400, -3000, 700))
    add_point(scene, "violet", 250000, (0.55, 0.40, 1.0), (0, 0, 1400))

    cam = add_camera(scene, 46)
    shot(scene, cam, (0, 0, 500), 8600, -118, 24, 2600,
         os.path.join(HERE, "site_planned.webm"), os.path.join(HERE, "site_planned.jpg"))


if __name__ == "__main__":
    which = os.environ.get("EUV_SCENE", "all")
    if which in ("all", "hero"):
        scene_hero()
    if which in ("all", "built"):
        scene_built()
    if which in ("all", "planned"):
        scene_planned()
    print("RENDER_DONE", flush=True)
