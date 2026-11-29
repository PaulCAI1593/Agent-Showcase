from PIL import Image
im = Image.open("ledger_power.png").convert("RGB")
im.save("ledger_power_poster.jpg", quality=88, optimize=True)
print("poster jpg", im.size)
