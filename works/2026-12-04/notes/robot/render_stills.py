"""render_stills.py — 先出三张静帧检查造型与构图（yaw -11 / 0 / +11）"""

import importlib.util
import os

import bpy
import mathutils
import sand3d as s3d

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("companion_robot", os.path.join(HERE, "companion_robot.py"))
cr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cr)

W, H, SAMPLES = 420, 320, 16


def aim(cam, target):
    d = (mathutils.Vector(target) - cam.location)
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def build_world():
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = SAMPLES
    scene.cycles.use_denoising = True
    scene.render.resolution_x, scene.render.resolution_y = W, H

    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0.0

    world = bpy.data.worlds.new("night")
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.014, 0.019, 0.034, 1.0)
    bg.inputs[1].default_value = 1.0
    scene.world = world

    floor = s3d.box("floor", 2600, 2600, 40)
    s3d.material(floor, "concrete", color="#171a21", roughness=0.88)
    s3d.at(floor, z=-40)

    cam_data = bpy.data.cameras.new("cam")
    cam_data.lens = 90
    cam = bpy.data.objects.new("cam", cam_data)
    scene.collection.objects.link(cam)
    cam.location = (-165, -700, 300)
    scene.camera = cam
    aim(cam, (0, 0, 165))

    key_data = bpy.data.lights.new("lamp", type="AREA")
    key_data.energy, key_data.size, key_data.color = 30000, 70, (1.0, 0.80, 0.58)
    lamp = bpy.data.objects.new("lamp", key_data)
    scene.collection.objects.link(lamp)
    lamp.location = (-230, -215, 400)

    rim_data = bpy.data.lights.new("window", type="AREA")
    rim_data.energy, rim_data.size, rim_data.color = 26000, 120, (0.40, 0.62, 1.0)
    rim = bpy.data.objects.new("window", rim_data)
    scene.collection.objects.link(rim)
    rim.location = (330, 280, 330)

    fill_data = bpy.data.lights.new("fill", type="AREA")
    fill_data.energy, fill_data.size, fill_data.color = 1800, 300, (0.72, 0.80, 1.0)
    fill = bpy.data.objects.new("fill", fill_data)
    scene.collection.objects.link(fill)
    fill.location = (240, -330, 150)
    return scene


def main():
    scene = build_world()
    robot = cr.companion_robot()
    scene.render.image_settings.file_format = "PNG"
    for i, yaw in enumerate((-11.0, 0.0, 11.0)):
        s3d.pose(robot, yaw, joint="neck_yaw")
        scene.frame_set(i + 1)
        scene.render.filepath = os.path.join(HERE, "still_%d.png" % i)
        bpy.ops.render.render(write_still=True)
        print("wrote still_%d.png" % i)


if __name__ == "__main__":
    main()
