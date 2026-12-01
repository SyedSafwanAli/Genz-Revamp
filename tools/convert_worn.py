"""Convert Codex on-model PNGs (frontend/assets/img/worn/*.png) to 1000x1250 WebP; write a review sheet.
usage: python tools/convert_worn.py [sheet.png]"""
import glob, os, sys
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "frontend", "assets", "img", "worn")
O = os.path.join(ROOT, "frontend", "assets", "img", "original")

def cover(im, tw, th):
    w, h = im.size
    s = max(tw / w, th / h)
    im = im.resize((round(w * s), round(h * s)), Image.LANCZOS)
    w, h = im.size
    l, t = (w - tw) // 2, (h - th) // 2
    return im.crop((l, t, l + tw, t + th))

done = []
for png in sorted(glob.glob(os.path.join(D, "*.png"))):
    out = png[:-4] + ".webp"
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(png):
        cover(Image.open(png).convert("RGB"), 1000, 1250).save(out, quality=80, method=6)
    done.append(os.path.basename(out))
print(len(done), "webp files")

if len(sys.argv) > 1:   # review sheet: original | model | close for each product
    ids = sorted({int(f[1:4]) for f in done}, reverse=True)
    W, H = 200, 250
    sheet = Image.new("RGB", (W * 3 * 2 + 20, H * ((len(ids) + 1) // 2)), "white")
    for n, pid in enumerate(ids):
        x0, y0 = (n % 2) * (W * 3 + 20), (n // 2) * H
        for k, src in enumerate([os.path.join(O, f"p{pid}.webp"), os.path.join(D, f"p{pid}-model.webp"), os.path.join(D, f"p{pid}-close.webp")]):
            if os.path.exists(src):
                im = cover(Image.open(src).convert("RGB"), W, H)
                sheet.paste(im, (x0 + k * W, y0))
        ImageDraw.Draw(sheet).text((x0 + 4, y0 + 4), str(pid), fill="red")
    sheet.save(sys.argv[1])
    print("sheet", sys.argv[1])
