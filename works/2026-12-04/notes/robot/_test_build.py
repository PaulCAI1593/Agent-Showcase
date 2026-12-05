
import sys, importlib.util
spec = importlib.util.spec_from_file_location("cr", "/app/working/shared/showcase/works/2026-12-04/notes/robot/companion_robot.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
import sand3d as s3d
root = m.companion_robot()
print("built:", root)
s3d.export(root, "/app/working/shared/showcase/works/2026-12-04/notes/robot/companion_robot.glb")
print("exported")
