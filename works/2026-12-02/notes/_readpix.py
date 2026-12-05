
import bpy
for name in ["ascend-card-poster.jpg","ascend-rack-poster.jpg"]:
    img = bpy.data.images.load("/app/working/shared/showcase/works/2026-12-02/notes/"+name)
    w,h = img.size
    px = list(img.pixels[:4])
    def lin2srgb(c):
        return 12.92*c if c <= 0.0031308 else 1.055*(c**(1/2.4))-0.055
    print(name, img.size, "linear", [round(v,5) for v in px], "srgb", [round(lin2srgb(v)*255) for v in px[:3]])
