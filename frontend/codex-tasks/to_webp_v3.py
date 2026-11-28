"""Convert round-4 Codex PNGs to sized WebP for homepage v3. Usage: python to_webp_v3.py <generated dir>"""
import os, sys
from PIL import Image

d = sys.argv[1]

def cover(im, tw, th, y=0.5):
    w, h = im.size
    s = max(tw / w, th / h)
    im = im.resize((round(w * s), round(h * s)), Image.LANCZOS)
    w, h = im.size
    l, t = (w - tw) // 2, int((h - th) * y)
    return im.crop((l, t, l + tw, t + th))

SPEC = {"hero-v3-desktop": (1920, 823), "hero-v3-mobile": (900, 1125), "col-new": (800, 1000),
        "col-men": (800, 1000), "col-women": (800, 1000), "editorial": (1600, 900)}
for name, (tw, th) in SPEC.items():
    im = Image.open(os.path.join(d, name + ".png")).convert("RGB")
    out = os.path.join(d, name + ".webp")
    cover(im, tw, th).save(out, quality=78, method=6)
    print(name, os.path.getsize(out) // 1024, "KB")
    if name == "col-new":  # face/neck crop for the "New in" circle
        w, h = im.size
        im.crop((int(w * .25), int(h * .12), int(w * .75), int(h * .12 + w * .5))).resize((150, 150), Image.LANCZOS).save(
            os.path.join(d, "col-new-thumb.webp"), quality=80)
