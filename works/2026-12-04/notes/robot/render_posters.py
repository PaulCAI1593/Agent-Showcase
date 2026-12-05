"""render_posters.py — 每个场景出一张静态兜底帧（reduced-motion 下显示）"""

import importlib.util
import os

import bpy
import sand3d as s3d

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("render_scenes", os.path.join(HERE, "render_scenes.py"))
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)

JOBS = [
    ("scene_breakup", "scene_breakup.jpg", 6.0),
    ("scene_elder", "scene_elder.jpg", -6.0),
    ("scene_parent", "scene_parent.jpg", 4.0),
]


def main():
    for fn, out, yaw in JOBS:
        scene, robot, _amp, _base = getattr(rs, fn)()
        s3d.pose(robot, yaw, joint="neck_yaw")
        scene.frame_set(1)
        r = scene.render
        r.image_settings.file_format = "JPEG"
        r.image_settings.quality = 82
        r.filepath = os.path.join(HERE, out)
        bpy.ops.render.render(write_still=True)
        print("wrote", out, os.path.getsize(os.path.join(HERE, out)))


if __name__ == "__main__":
    main()
