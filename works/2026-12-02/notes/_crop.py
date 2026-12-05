
import sys, bpy, numpy as np
src, dst, x0, y0, x1, y1 = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7])
img = bpy.data.images.load(src)
w, h = img.size
px = np.array(img.pixels[:], dtype=np.float32).reshape(h, w, 4)
# bpy pixels are bottom-up
px = px[::-1]
crop = px[y0:y1, x0:x1]
ch, cw = crop.shape[0], crop.shape[1]
out = bpy.data.images.new("crop", width=cw, height=ch, alpha=True)
out.pixels = crop[::-1].ravel().tolist()
out.filepath_raw = dst
out.file_format = 'PNG'
out.save()
print("crop ->", dst, cw, ch)
