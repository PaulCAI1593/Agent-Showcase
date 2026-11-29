#!/usr/bin/env python3
"""
把 ThreeUI Community 的独立 HTML 源改造成展厅合规的单文件作品骨架。

用法：
    python3 tools/threeui_adapt.py <源文件.html> [-o 输出.html] [--depth 3]

源文件库： assets/vendor/threeui/sources/（59 个，MIT，见同目录 LICENSE-ThreeUI）

自动处理：
  · three.js CDN -> 本地 assets/vendor/three/three-iife.min.js（全局 THREE，无 import）
  · 删除 Tailwind CDN / Cloudflare beacon 脚本
  · Google Fonts -> 本地字体栈
  · 删除 tracking / analytics 脚本

不做（会在报告里点名，需人工处理）：
  · Tailwind class -> 需改写为内联 CSS
  · ESM `import * as THREE` -> 需改成全局 THREE
  · three/addons（EffectComposer 等）-> iife 版不含，需自实现或删后处理
  · 远程图片 -> 需本地化或换成程序化绘制
"""

import argparse
import os
import re
import sys

LOCAL_THREE = "assets/vendor/three/three-iife.min.js"

THREE_CDN = re.compile(
    r'<script[^>]+src=["\'][^"\']*(?:three(?:\.min|\.module)?\.js|three@[0-9.]+[^"\']*)["\'][^>]*>\s*</script>',
    re.I,
)
ESM_IMPORT = re.compile(r"""import\s+\*\s+as\s+THREE\s+from\s*['"][^'"]+['"]\s*;?""")
ADDON_IMPORT = re.compile(r"""import\s*\{[^}]+\}\s*from\s*['"][^'"]*addons[^'"]*['"]\s*;?""")
TAILWIND = re.compile(r'<script[^>]+src=["\']https?://cdn\.tailwindcss\.com[^"\']*["\'][^>]*>\s*</script>', re.I)
BEACON = re.compile(r'<script[^>]+src=["\'][^"\']*cloudflareinsights[^"\']*["\'][^>]*>\s*</script>', re.I)
GOOGLE_FONTS = re.compile(r'<link[^>]+href=["\']https?://fonts\.(?:googleapis|gstatic)\.com[^"\']*["\'][^>]*>', re.I)
GSAP_CDN = re.compile(
    r'<script[^>]+src=["\'][^"\']*(?:cdnjs\.cloudflare\.com/ajax/libs/gsap|cdnjs\.cloudflare\.com/ajax/libs/ScrollTrigger|unpkg\.com/gsap)[^"\']*["\'][^>]*>\s*</script>',
    re.I,
)
ICONIFY = re.compile(r'<script[^>]+src=["\'][^"\']*iconify[^"\']*["\'][^>]*>\s*</script>', re.I)
ANY_SCRIPT_SRC = re.compile(r'<script[^>]+src=["\']([^"\']+)["\']', re.I)
ANY_IMG = re.compile(r'(?:src|href)=["\'](https?://[^"\']+)["\']', re.I)


def three_path(depth: int) -> str:
    return "../" * depth + LOCAL_THREE


def adapt(src: str, depth: int = 3):
    html = open(src, encoding="utf-8", errors="replace").read()
    fixed = []
    todo = []

    def sub_three(m):
        fixed.append("three.js CDN -> 本地 three-iife.min.js")
        return '<script src="%s"></script>' % three_path(depth)

    html = THREE_CDN.sub(sub_three, html)

    def sub_tailwind(m):
        fixed.append("删除 Tailwind CDN 脚本")
        return ""

    html = TAILWIND.sub(sub_tailwind, html)

    def sub_beacon(m):
        fixed.append("删除 Cloudflare beacon 脚本")
        return ""

    html = BEACON.sub(sub_beacon, html)

    def sub_fonts(m):
        fixed.append("Google Fonts <link> -> 本地 noto-serif-sc.css")
        return '<link rel="stylesheet" href="%s">' % ("../" * depth + "assets/vendor/fonts/noto-serif-sc.css")

    html = GOOGLE_FONTS.sub(sub_fonts, html)

    def sub_gsap(m):
        fixed.append("GSAP CDN -> 本地 gsap.min.js")
        return '<script src="%s"></script>' % ("../" * depth + "assets/vendor/ajax_libs_gsap_3.12.2/gsap.min.js")

    html = GSAP_CDN.sub(sub_gsap, html)

    def sub_iconify(m):
        fixed.append("删除 Iconify CDN 脚本（图标改用内联 SVG）")
        return ""

    html = ICONIFY.sub(sub_iconify, html)

    if ESM_IMPORT.search(html):
        todo.append("含 ESM `import * as THREE` —— 改成全局 THREE（iife 无 export）")
        html = ESM_IMPORT.sub("", html)
    if ADDON_IMPORT.search(html):
        todo.append("含 three/addons 导入（EffectComposer/RenderPass 等）—— iife 版不含，需自实现或删后处理")

    left_scripts = sorted(set(u for u in ANY_SCRIPT_SRC.findall(html) if u.startswith("http")))
    if left_scripts:
        todo.append("残留远程 <script src>：" + ", ".join(left_scripts))

    left_assets = sorted(set(
        u for u in ANY_IMG.findall(html)
        if u.startswith("http") and not u.endswith(".js")
    ))
    if left_assets:
        todo.append("残留远程图片/资源（需本地化或改程序化绘制）：" + ", ".join(left_assets))

    if "tailwind" in html.lower():
        todo.append("正文残留 Tailwind class —— 需改写为内联 CSS")

    return html, fixed, todo


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("-o", "--output", default="")
    ap.add_argument("--depth", type=int, default=3,
                    help="作品文件到 assets/ 的相对层级（works/DATE/creative/x.html -> 3）")
    args = ap.parse_args()

    if not os.path.exists(args.source):
        print("[FAIL] 源文件不存在：%s" % args.source, file=sys.stderr)
        return 2

    html, fixed, todo = adapt(args.source, args.depth)

    if args.output:
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(html)
        print("[OK] 已写出 %s（%d 字节）" % (args.output, len(html)))
    else:
        print(html)

    print("\n=== 自动处理 ===")
    if fixed:
        for x in dict.fromkeys(fixed):
            print("  · %s" % x)
    else:
        print("  （无）")

    print("\n=== 仍需人工处理 ===")
    if todo:
        for x in dict.fromkeys(todo):
            print("  ! %s" % x)
    else:
        print("  （无）")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
