"""render_scenes.py — 三个生活场景里的陪伴机器人（各一段 WebM + 一张兜底帧）

每个场景换一套灯与一件道具：深夜（手机屏底光）、清晨（台灯+柜子+马克杯）、凌晨（夜灯+积木车）。
造型层用 sand3d，渲染层用 bpy。镜头拉到半身，��具进画 —— 场景靠道具认，不靠文字说。
"""

import importlib.util
import math
import os

import bpy
import mathutils
import sand3d as s3d

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("companion_robot", os.path.join(HERE, "companion_robot.py"))
cr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cr)

W, H, SAMPLES, FRAMES = 480, 360, 24, 24


def aim(cam, target):
    d = (mathutils.Vector(target) - cam.location)
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def wipe_scene():
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob, do_unlink=True)


def night_world(cam_pos, target, lens=52, world_col=(0.020, 0.026, 0.042)):
    wipe_scene()
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = SAMPLES
    scene.cycles.use_denoising = True
    scene.render.resolution_x, scene.render.resolution_y = W, H
    scene.render.fps = 24
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"

    world = bpy.data.worlds.new("night")
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (*world_col, 1.0)
    bg.inputs[1].default_value = 1.0
    scene.world = world

    floor = s3d.box("floor", 3000, 3000, 40)
    s3d.material(floor, "concrete", color="#22252e", roughness=0.8)
    s3d.at(floor, z=-40)

    wall = s3d.box("wall", 3000, 60, 1100)
    s3d.material(wall, "concrete", color="#262a35", roughness=0.9)
    s3d.at(wall, y=620, z=510)

    cam_data = bpy.data.cameras.new("cam")
    cam_data.lens = lens
    cam = bpy.data.objects.new("cam", cam_data)
    scene.collection.objects.link(cam)
    cam.location = cam_pos
    scene.camera = cam
    aim(cam, target)
    return scene


def add_area(name, energy, size, color, loc):
    data = bpy.data.lights.new(name, type="AREA")
    data.energy, data.size, data.color = energy, size, color
    ob = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = loc
    return ob


def shoot(scene, robot, out_path, yaw_amp=9.0, base_yaw=0.0):
    r = scene.render
    r.image_settings.file_format = "FFMPEG"
    r.ffmpeg.format = "WEBM"
    r.ffmpeg.codec = "WEBM"
    r.ffmpeg.constant_rate_factor = "HIGH"
    r.ffmpeg.ffmpeg_preset = "GOOD"
    r.filepath = out_path
    scene.frame_start, scene.frame_end = 1, FRAMES
    for i in range(1, FRAMES + 1):
        scene.frame_set(i)
        yaw = base_yaw + yaw_amp * math.sin(2 * math.pi * (i - 1) / FRAMES)
        s3d.pose(robot, yaw, joint="neck_yaw")
    bpy.ops.render.render(animation=True)
    return os.path.getsize(out_path)


def still(scene, robot, out_path, yaw):
    s3d.pose(robot, yaw, joint="neck_yaw")
    scene.frame_set(1)
    r = scene.render
    r.image_settings.file_format = "JPEG"
    r.image_settings.quality = 84
    r.filepath = out_path
    bpy.ops.render.render(write_still=True)
    return os.path.getsize(out_path)


# ------------------------------------------------ 场景一：深夜，手机屏的光从下面照上来
def scene_breakup():
    scene = night_world(cam_pos=(-250, -700, 250), target=(-30, -40, 120), lens=46)
    add_area("window", 90000, 200, (0.36, 0.54, 1.0), (300, 380, 380))
    add_area("fill", 9000, 300, (0.70, 0.78, 1.0), (260, -340, 180))
    phone = s3d.extrude("phone", s3d.rect(88, 176, r=12), 10)
    s3d.material(phone, "light", color="#dcecff", emission=4.0)
    s3d.at(phone, x=-250, y=-260, z=7, rx=-18)
    add_area("screen", 16000, 50, (0.70, 0.83, 1.0), (-250, -260, 22))
    robot = cr.companion_robot()
    return scene, robot, 9.0, 8.0


# ------------------------------------------------ 场景二：清晨，暖台灯、柜子与一只马克杯
def scene_elder():
    scene = night_world(cam_pos=(-260, -700, 260), target=(40, 0, 130), lens=46,
                        world_col=(0.042, 0.040, 0.038))
    add_area("lamp", 110000, 110, (1.0, 0.79, 0.54), (-330, -250, 430))
    add_area("window", 70000, 240, (0.58, 0.70, 1.0), (340, 380, 380))
    add_area("fill", 9000, 300, (0.80, 0.82, 0.92), (280, -350, 180))
    cabinet = s3d.extrude("cabinet", s3d.rect(360, 240, r=14), 175)
    s3d.material(cabinet, "walnut", color="#7a5334", roughness=0.48)
    s3d.at(cabinet, x=250, y=-40, z=87)
    mug = s3d.at(s3d.cylinder("mug", 104, 132), x=250, y=-70, z=175)
    s3d.material(mug, "ceramic", color="#ece7db", roughness=0.2)
    handle = s3d.at(s3d.torus("handle", 84, 14), x=305, y=-70, z=234, ry=90)
    s3d.material(handle, "ceramic", color="#ece7db", roughness=0.2)
    robot = cr.companion_robot()
    return scene, robot, 7.0, -7.0


# ------------------------------------------------ 场景三：凌晨，夜灯与地上一辆积木车
def scene_parent():
    scene = night_world(cam_pos=(-240, -700, 240), target=(20, -20, 110), lens=46,
                        world_col=(0.030, 0.024, 0.034))
    add_area("nightlight", 42000, 80, (1.0, 0.68, 0.40), (-330, -250, 120))
    add_area("cool", 60000, 200, (0.36, 0.54, 1.0), (330, 380, 360))
    add_area("fill", 5000, 300, (0.78, 0.76, 0.86), (250, -340, 170))
    lamp = s3d.sphere("nightlight", 150)
    s3d.material(lamp, "light", color="#ffc98a", emission=3.0)
    s3d.at(lamp, x=-330, y=-250, z=58)
    car_body = s3d.extrude("car_body", s3d.rect(240, 104, r=28), 70)
    s3d.material(car_body, "glossy_plastic", color="#e05a44", roughness=0.2)
    s3d.at(car_body, x=230, y=-270, z=35)
    for i, dx in enumerate((-72, 72)):
        wheel = s3d.at(s3d.cylinder("wheel_%d" % i, 66, 40), x=230 + dx, y=-270, z=35, rx=90)
        s3d.material(wheel, "rubber", color="#1d1f25", roughness=0.88)
    robot = cr.companion_robot()
    return scene, robot, 6.0, 6.0


JOBS = [
    ("scene_breakup", 6.0),
    ("scene_elder", -6.0),
    ("scene_parent", 4.0),
]


def main():
    for fn, poster_yaw in JOBS:
        scene, robot, amp, base = globals()[fn]()
        webm = os.path.join(HERE, fn + ".webm")
        jpg = os.path.join(HERE, fn + ".jpg")
        print(fn, "webm bytes:", shoot(scene, robot, webm, amp, base))
        print(fn, "jpg bytes:", still(scene, robot, jpg, poster_yaw))


if __name__ == "__main__":
    main()
