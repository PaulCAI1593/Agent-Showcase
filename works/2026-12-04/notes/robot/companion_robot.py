"""companion_robot.py — 深夜客厅里的陪伴机器人（胸像级）

造型层全部用 sand3d 动词；渲染层（相机/灯光/出图）用 bpy。
造型目标：柔白外壳 + 深色面屏 + 一条会亮的眼带 —— 一台"看起来该被信任"的机器。
尺度：毫米。肩宽 250，头高 138，整尊高约 272。
"""

import sand3d as s3d

YOKE_H = 104
NECK_Z = 96
NECK_H = 44
HEAD_Z = 138
FACE_Z = 54
FACE_W = 104
FACE_H = 82


def companion_robot():
    bust = s3d.group(
        "companion_bust",
        shoulder_yoke(),
        s3d.at(neck_post(), z=NECK_Z),
    )
    f = s3d.local(bust, z=HEAD_Z)
    head = s3d.at(head_assembly(), on=f)
    s3d.joint("neck_yaw", head, f, kind="revolute", axis="+Y", range=(-30, 30))
    return s3d.assembly("companion_robot", bust, head)


def shoulder_yoke(w=250, d=118, h=YOKE_H, r=30):
    body = s3d.loft(
        "yoke",
        s3d.station(z=0, w=w, d=d, n=4),
        s3d.station(z=h * 0.38, w=w * 0.97, d=d * 0.94, n=4),
        s3d.station(z=h * 0.78, w=w * 0.72, d=d * 0.78, n=3),
        s3d.station(z=h, w=w * 0.34, d=d * 0.5, n=3),
    )
    body = s3d.fillet(body, r, edges="all")
    s3d.material(body, "painted_metal", color="#e9edf4", roughness=0.36)
    return s3d.group("shoulder_yoke", body)


def neck_post(d=46, h=NECK_H):
    post = s3d.cylinder("neck_post", d=d, h=h)
    post = s3d.fillet(post, 6, edges="all")
    s3d.material(post, "brushed_steel", color="#8f98a4", roughness=0.4)
    return s3d.group("neck_post", post)


def head_assembly():
    shell = head_shell()
    visor = s3d.at(face_plate(), z=FACE_Z, y=-54, rx=90)
    eye_l = s3d.at(eye(), z=FACE_Z + 8, x=-27, y=-63, rx=90)
    eye_r = s3d.at(eye(), z=FACE_Z + 8, x=27, y=-63, rx=90)
    ear = s3d.at(side_disc(), z=FACE_Z + 4, x=-72, ry=90)
    ear_r = s3d.at(side_disc(), z=FACE_Z + 4, x=72, ry=90)
    return s3d.group("head", shell, visor, eye_l, eye_r, ear, ear_r)


def head_shell(w=136, d=124, h=138):
    head = s3d.loft(
        "head_shell",
        s3d.station(z=0, w=w * 0.78, d=d * 0.82, n=3),
        s3d.station(z=h * 0.3, w=w, d=d, n=3),
        s3d.station(z=h * 0.72, w=w * 0.99, d=d * 0.98, n=3),
        s3d.station(z=h, w=w * 0.66, d=d * 0.7, n=3),
    )
    head = s3d.fillet(head, 18, edges="all")
    s3d.material(head, "painted_metal", color="#f0f3f8", roughness=0.32)
    return s3d.group("head_shell", head)


def face_plate(w=FACE_W, h=FACE_H, t=9):
    plate = s3d.extrude("face_plate", s3d.superellipse(w, h, n=3), t)
    plate = s3d.fillet(plate, 4, edges="all")
    s3d.material(plate, "glossy_plastic", color="#1b2029", roughness=0.38)
    return s3d.group("face_plate", plate)


def eye(w=30, h=13, t=5):
    lamp = s3d.extrude("eye", s3d.superellipse(w, h, n=3), t)
    s3d.material(lamp, "light", color="#8ceaff", emission=1.6)
    return s3d.group("eye", lamp)


def side_disc(d=26, t=8):
    disc = s3d.cylinder("side_disc", d=d, h=t)
    disc = s3d.fillet(disc, 2, edges="all")
    s3d.material(disc, "brushed_steel", color="#9aa3ae", roughness=0.35)
    return s3d.group("side_disc", disc)
