"""Wordless cover (owner, Dec 29, 2026: "Don't put words on it. Just use a singular person"). Real photo, downscaled only.
The out-of-focus background is carried up 260 px so the face stays inside the 3:4 profile-grid crop."""
import numpy as np
from PIL import Image, ImageFilter
P = 260
a = Image.open('broll/wc_kipchoge_kavarna2012.jpg').convert('RGB'); w, h = a.size
b = Image.new('RGB', (w, h+P)); b.paste(a, (0, P))
F = 50
top = a.crop((0, 0, w, 60)).transpose(Image.FLIP_TOP_BOTTOM).resize((w, P+F), Image.BICUBIC).filter(ImageFilter.GaussianBlur(26))
g = np.full((P+F, w), 255.); g[P:] = np.linspace(255, 0, F)[:, None]
b.paste(top, (0, 0), Image.fromarray(g.astype(np.uint8)))
n = np.random.default_rng(1).normal(0, 2, (P, w, 1)); c = np.asarray(b, float).copy(); c[:P] += n
b = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))
cw = round((h+P)*9/16); x = 200
o = b.crop((x, 0, x+cw, h+P)).resize((1080, 1920), Image.LANCZOS)
T = '../../exports/thumbnails/kenya_distance_thumb_nowords'
o.save(T+'.jpg', quality=96, subsampling=0); o.crop((0, 240, 1080, 1680)).save(T+'_3x4.jpg', quality=96, subsampling=0)
