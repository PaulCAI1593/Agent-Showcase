
import sys, os
sys.path.append('/app/working/workspaces/agents/content-creator/skills/sand3d/scripts')
import sand3d as s3d, bpy
s3d.units('m')
a = s3d.box('a', 0.1, 0.1, 0.1)
s3d.material(a, 'painted_metal', color='#151B23', roughness=0.62, metallic=0.25)
b = s3d.box('b', 0.1, 0.1, 0.1)
s3d.material(b, 'glossy_plastic', color='#1B222A', roughness=0.35)
for ob in bpy.data.objects:
    if ob.type != 'MESH': continue
    for m in ob.data.materials:
        if not m: continue
        n = m.node_tree.nodes.get('Principled BSDF')
        if n:
            print(ob.name, '|', m.name, '| base', tuple(round(x,4) for x in n.inputs['Base Color'].default_value),
                  '| rough', round(n.inputs['Roughness'].default_value,3),
                  '| metal', round(n.inputs['Metallic'].default_value,3))
