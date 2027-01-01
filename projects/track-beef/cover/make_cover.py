"""Wordless cover: one athlete, one real AP photo (Noah Lyles getting shoved, US nationals, Aug 3, 2025), downscaled only.
The out-of-focus background is carried up so the face stays inside the 3:4 profile-grid crop."""
import numpy as np
from PIL import Image, ImageFilter
P = 235; F = 40
a = Image.open('broll/ap_shove.jpg').convert('RGB'); w, h = a.size; H = h - 60          # trims the bottom edge
b = Image.new('RGB', (w, h + P)); b.paste(a, (0, P))
top = a.crop((0, 0, w, 60)).transpose(Image.FLIP_TOP_BOTTOM).resize((w, P + F), Image.BICUBIC).filter(ImageFilter.GaussianBlur(26))
g = np.full((P + F, w), 255.); g[P:] = np.linspace(255, 0, F)[:, None]
b.paste(top, (0, 0), Image.fromarray(g.astype(np.uint8)))
c = np.asarray(b, float).copy(); c[:P] += np.random.default_rng(1).normal(0, 2.5, (P, w, 1)); b = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))
T = H + P; cw = round(T * 9 / 16); x = max(0, int(.265 * w - cw / 2)); print(w, h, cw)
o = b.crop((x, 0, x + cw, T)).resize((1080, 1920), Image.LANCZOS)
N = '../../exports/thumbnails/track_beef_thumb'
o.save(N + '.jpg', quality=96, subsampling=0); o.crop((0, 240, 1080, 1680)).save(N + '_3x4.jpg', quality=96, subsampling=0)
