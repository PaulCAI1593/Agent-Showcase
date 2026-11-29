import bpy, os, math
MODEL_DIR = "/app/working/shared/showcase/works/2026-11-26/notes/model"
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ledger_power.glb"))
sc = bpy.context.scene
mn=[1e9]*3; mx=[-1e9]*3
for ob in bpy.data.objects:
    if ob.type != "MESH": continue
    for c in ob.bound_box:
        w = ob.matrix_world @ __import__("mathutils").Vector(c)
        for i in range(3):
            mn[i]=min(mn[i],w[i]); mx[i]=max(mx[i],w[i])
print("bounds min", [round(v,3) for v in mn])
print("bounds max", [round(v,3) for v in mx])
print("n objects", len(bpy.data.objects))
mats = set()
for ob in bpy.data.objects:
    if ob.type=="MESH" and ob.data.materials:
        mats.add(ob.data.materials[0].name if ob.data.materials[0] else "None")
print("materials:", sorted(mats)[:20])
