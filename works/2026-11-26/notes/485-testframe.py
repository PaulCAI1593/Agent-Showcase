import bpy, math, os, time
from mathutils import Vector
MODEL_DIR = "/app/working/shared/showcase/works/2026-11-26/notes/model"
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ledger_power.glb"))
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE_NEXT"
sc.render.resolution_x = 640
sc.render.resolution_y = 480
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = os.path.join(MODEL_DIR, "test_frame.png")
try: sc.eevee.taa_render_samples = 12
except Exception: pass
try: sc.view_settings.view_transform = "Standard"
except Exception: pass
world = bpy.data.worlds.new("W"); sc.world = world; world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.021, 0.030, 0.028, 1.0)
bg.inputs[1].default_value = 1.0
def add_light(name, kind, loc, energy, color=(1,1,1), size=4.0, rot=(0,0,0)):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = color
    if kind == "AREA": ld.size = size
    ob = bpy.data.objects.new(name, ld); ob.location = loc; ob.rotation_euler = rot
    sc.collection.objects.link(ob); return ob
add_light("key", "AREA", (-4.0, 8.0, 9.0), 3200, (1.0,0.93,0.84), 9.0, (math.radians(42),0,math.radians(-28)))
add_light("rim", "AREA", (7.0,-6.0,6.0), 1600, (0.36,0.86,0.70), 7.0, (math.radians(58),0,math.radians(145)))
add_light("fill", "AREA", (-8.0,-5.0,3.5), 550, (0.95,0.62,0.35), 8.0, (math.radians(78),0,math.radians(-110)))
cd = bpy.data.cameras.new("C"); cam = bpy.data.objects.new("C", cd)
sc.collection.objects.link(cam); sc.camera = cam; cd.lens = 38
T=(0.3,0.7,1.35); R=14.5; a=math.radians(52)
cam.location=(T[0]+R*math.cos(a), T[1]+R*math.sin(a), 6.2)
d=(T[0]-cam.location[0], T[1]-cam.location[1], T[2]-cam.location[2])
cam.rotation_euler=Vector(d).to_track_quat("-Z","Y").to_euler()
mn=[1e9]*3; mx=[-1e9]*3
import mathutils
for ob in bpy.data.objects:
    if ob.type!="MESH": continue
    for c in ob.bound_box:
        w=ob.matrix_world@mathutils.Vector(c)
        for i in range(3):
            mn[i]=min(mn[i],w[i]); mx[i]=max(mx[i],w[i])
print("bounds min",[round(v,2) for v in mn],"max",[round(v,2) for v in mx])
t=time.time(); bpy.ops.render.render(write_still=True)
print("SECONDS:", round(time.time()-t,2))
