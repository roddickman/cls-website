# Makes smaller WebP copies of each photo in images/ into images/v/ for srcset.
import os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")
V = os.path.join(D, "v"); os.makedirs(V, exist_ok=True)
WIDTHS = (480, 800, 1200, 1600)
for f in sorted(os.listdir(D)):
    stem, ext = os.path.splitext(f)
    if ext.lower() not in (".jpg", ".jpeg", ".png", ".webp"): continue
    im = Image.open(os.path.join(D, f)); im.load()
    if im.mode not in ("RGB", "RGBA"): im = im.convert("RGB")
    for w in WIDTHS:
        if w >= im.width and w != WIDTHS[0]: break
        tw = min(w, im.width); out = os.path.join(V, f"{stem}-{tw}.webp")
        if os.path.exists(out): continue
        im.resize((tw, round(im.height * tw / im.width)), Image.LANCZOS).save(out, "WEBP", quality=76, method=6)
