"""render_robot.py — 夜灯下的陪伴机器人：渲染 WebM 片段 + 首帧海报

渲染层用 bpy（相机/灯光/背景/出图），造型来自 companion_robot.py。
"""

import importlib.util
import math
import os
import sys

import bpy
import sand3d as s3d

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("companion_robot", os.path.join(HERE, "companion_robot.py"))
cr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cr)

W, H, FRAMES, SAMPLES = 480, 360, 24, 12


def build_world():
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = SAMPLES
    scene.cycles.use_denoising = True
    scene.render.resolution_x, scene.render.resolution_y = W, H
    scene.render.fps = 24
    scene.render.film_transparent = False

    # 深夜：几乎无环境光，靠两盏灯造出轮廓
    world = bpy.data.worlds.new("night")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.016, 0.020, 0.032, 1.0)
    world.node_tree.nodes["Background"].inputs[1].default_value = 1.0
    scene.world = world

    floor = s3d.box("floor", 2400, 2400, 40)
    s3d.material(floor, "concrete", color="#14161c", roughness=0.85)

    cam_data = bpy.data.cameras.new("cam")
    cam_data.lens = 58
    cam = bpy.data.objects.new("cam", cam_data)
    scene.collection.objects.link(cam)
    cam.location = (-96, -430, 250)
    cam.rotation_euler = (math.radians(80), 0, math.radians(-12))
    scene.camera = cam

    # 桌灯：暖，从左前打
    key_data = bpy.data.lights.new("lamp", type="AREA")
    key_data.energy, key_data.size, key_data.color = 2600, 90, (1.0, 0.82, 0.62)
    lamp = bpy.data.objects.new("lamp", key_data)
    scene.collection.objects.link(lamp)
    lamp.location = (-190, -230, 330)

    # 窗外冷光：从右后勾边
    rim_data = bpy.data.lights.new("window", type="AREA")
    rim_data.energy, rim_data.size, rim_data.color = 1800, 160, (0.46, 0.68, 1.0)
    rim = bpy.data.objects.new("window", rim_data)
    scene.collection.objects.link(rim)
    rim.location = (280, 320, 300)

    fill_data = bpy.data.lights.new("fill", type="AREA")
    fill_data.energy, fill_data.size, fill_data.color = 260, 200, (0.72, 0.80, 1.0)
    fill = bpy.data.objects.new("fill", fill_data)
    scene.collection.objects.link(fill)
    fill.location = (220, -320, 140)
    return scene


def render_clip(scene, robot, out_path):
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
        # 缓慢左右转头，一圈正好回到起点（可无缝循环）
        yaw = 11.0 * math.sin(2 * math.pi * (i - 1) / FRAMES)
        s3d.pose(robot, yaw, joint="neck_yaw")
    bpy.ops.render.render(animation=True)
    return os.path.getsize(out_path)


def render_poster(scene, robot, out_path):
    s3d.pose(robot, 0, joint="neck_yaw")
    scene.frame_set(1)
    r = scene.render
    r.image_settings.file_format = "JPEG"
    r.image_settings.quality = 88
    r.filepath = out_path
    bpy.ops.render.render(write_still=True)
    return os.path.getsize(out_path)


def main():
    scene = build_world()
    robot = cr.companion_robot()
    clip = os.path.join(HERE, "companion_robot.webm")
    poster = os.path.join(HERE, "companion_robot_poster.jpg")
    s3d.export(robot, os.path.join(HERE, "companion_robot.glb"))
    print("webm bytes:", render_clip(scene, robot, clip))
    print("poster bytes:", render_poster(scene, robot, poster))
    with open(os.path.join(HERE, "base64.txt"), "w") as fh:
        import base64
        fh.write("VIDEO=" + base64.b64encode(open(clip, "rb").read()).decode() + "\n")
        fh.write("POSTER=" + base64.b64encode(open(poster, "rb").read()).decode() + "\n")
    print("done")


if __name__ == "__main__":
    main()
