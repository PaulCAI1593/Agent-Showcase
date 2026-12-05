#!/usr/bin/env python3
"""build_robot_ethics.py — 组装《不许产生感情》作品页（素材内联，不重做三维）

用法： python3 build_robot_ethics.py
素材目录： ../robot/（三维产物，已渲染完毕，本脚本只做内联与拼装）
"""
import base64, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROBOT = os.path.join(HERE, "robot")
OUT = os.path.abspath(os.path.join(HERE, "..", "creative",
                                    "2026-12-04-robot-affection-ethics.html"))


def b64_file(name):
    with open(os.path.join(ROBOT, name), "rb") as fh:
        return base64.b64encode(fh.read()).decode()


def data_uri(mime, payload):
    return "data:%s;base64,%s" % (mime, payload)


def main():
    raw = open(os.path.join(ROBOT, "base64.txt"), encoding="utf-8").read()
    pairs = dict(l.split("=", 1) for l in raw.strip().split("\n") if "=" in l)

    css = "".join(open(os.path.join(HERE, "parts", "part%d.css" % i),
                       encoding="utf-8").read() for i in (1, 2, 3))
    body = "".join(open(os.path.join(HERE, "parts", "html_%s.html" % x),
                        encoding="utf-8").read() for x in ("a", "b", "c", "d", "e"))
    html = body.replace("__CSS__", css)

    subs = {
        "__VIDEO_B64__":          data_uri("video/webm", pairs["VIDEO"]),
        "__POSTER_B64__":         data_uri("image/jpeg", pairs["POSTER"]),
        "__BREAKUP_VIDEO_B64__":  data_uri("video/webm", b64_file("scene_breakup.webm")),
        "__BREAKUP_POSTER_B64__": data_uri("image/jpeg", b64_file("scene_breakup.jpg")),
        "__ELDER_POSTER_B64__":   data_uri("image/jpeg", b64_file("scene_elder.jpg")),
        "__PARENT_POSTER_B64__":  data_uri("image/jpeg", b64_file("scene_parent.jpg")),
    }
    for k, v in subs.items():
        html = html.replace(k, v)
    left = re.findall(r"__[A-Z_]+__", html)
    if left:
        print("未替换的占位符:", left)
        return 1
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("写出 %s（%d 字节）" % (OUT, os.path.getsize(OUT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
