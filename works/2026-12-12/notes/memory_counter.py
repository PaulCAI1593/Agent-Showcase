# -*- coding: utf-8 -*-
"""memory_counter.py — 内存柜台的造型层（sand3d 动词）

尺度：毫米。DDR5 模组 133 × 31 mm，HBM 堆叠 8 层，中间是柜台台面。
造型为按公开规格自建的几何体，不是任何厂商产品实物复刻。
"""
import sand3d as s3d


def multi(name, ob):
    return s3d.group(name, *(ob if isinstance(ob, list) else [ob]))


def dimm(length=133, depth=31, pcb_t=1.6, chip_l=12, chip_w=11, chip_h=1.9, n_chips=8):
    """一条 DDR5 模组：PCB + 8 颗颗粒 + 金手指。"""
    pcb = s3d.box("pcb", length, depth, pcb_t)
    s3d.material(pcb, "plastic", color="#14503f", roughness=0.52)

    chip = s3d.box("chip", chip_l, chip_w, chip_h)
    s3d.material(chip, "plastic", color="#272d39", roughness=0.38)
    pitch = (length - chip_l * 1.6) / float(n_chips)
    chips = s3d.at(chip, on=s3d.grid(n_chips, 1, pitch, 0), z=pcb_t)

    fingers = s3d.box("fingers", length * 0.9, 2.2, 0.5)
    s3d.material(fingers, "brass", color="#d9a441", roughness=0.24, metallic=0.92)
    fingers = s3d.at(fingers, y=-depth / 2 + 1.1, z=0.2)

    notch = s3d.box("notch", 3.0, 2.6, pcb_t + 0.2)
    s3d.material(notch, "plastic", color="#0c332b", roughness=0.6)
    notch = s3d.at(notch, x=-length * 0.18, y=-depth / 2 + 1.3)

    return s3d.group("dimm", pcb, chips, fingers, notch)


def hbm_stack(w=44, d=36, layers=8, layer_t=2.6, gap=1.4, base_t=2.2):
    """HBM 堆叠：中介层 + 8 层硅片 + 金色层间片。"""
    inter = s3d.box("interposer", w + 16, d + 12, base_t)
    s3d.material(inter, "brushed_steel", color="#2b313c", roughness=0.45, metallic=0.6)

    slab = s3d.box("slab", w, d, layer_t)
    s3d.material(slab, "brushed_steel", color="#3a414f", roughness=0.28, metallic=0.72)
    slabs = s3d.at(slab, on=s3d.grid(1, layers, 0, layer_t + gap), z=base_t)

    sep = s3d.box("separator", w + 1.4, d + 1.4, 0.5)
    s3d.material(sep, "brass", color="#d9a441", roughness=0.22, metallic=0.95)
    seps = s3d.at(sep, on=s3d.grid(1, layers, 0, layer_t + gap), z=base_t + layer_t * 0.5)

    post = s3d.box("post", 2.4, 2.4, layer_t * layers + gap * (layers - 1))
    s3d.material(post, "brass", color="#c79a3c", roughness=0.3, metallic=0.9)
    posts = s3d.at(post, on=s3d.grid(2, 2, w / 2 + 4, d / 2 + 2), z=base_t)

    return s3d.group("hbm", inter, slabs, seps, posts)


def counter(w=520, d=300, t=26):
    """柜台台面：一条深色台板 + 前沿金线。"""
    top = s3d.box("counter_top", w, d, t)
    s3d.material(top, "painted_metal", color="#151a22", roughness=0.44, metallic=0.4)

    edge = s3d.box("counter_edge", w, 3.0, 1.2)
    s3d.material(edge, "brass", color="#c79a3c", roughness=0.26, metallic=0.9)
    edge = s3d.at(edge, y=-d / 2 + 1.5, z=t)

    return s3d.group("counter", top, edge)


def memory_counter():
    """一台内存柜台：一块 DDR5 模组 + 一座 HBM 堆栈，立在台面上。"""
    board = dimm()
    board = s3d.at(board, x=-95, y=10, z=26, ry=-8)

    stack = hbm_stack()
    stack = s3d.at(stack, x=95, y=-6, z=26)

    return s3d.assembly("memory_counter", counter(), board, stack)
