"""Cover layers: Kipchoge cut-out (Bob Ramsak / Wikimedia, CC BY-SA 4.0, 2212x3200, downscaled only) and the Iten gate,
blurred and darkened, as the background. usage: python3 cover/layers.py"""
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from rembg import remove, new_session
W, H = 1080, 1920
def film(im, warm=1.0):
    a = np.asarray(im).astype(np.float32) / 255
    a = a + 0.14 * (a - 0.5) * (1 - np.abs(2 * a - 1))
    lum = a.mean(axis=2, keepdims=True); a = a * .85 + lum * .15
    a[..., 0] += 0.03 * warm * lum[..., 0]; a[..., 2] += 0.05 * (1 - lum[..., 0]) - 0.02
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
P = Image.open('broll/wc_kipchoge_kavarna2012.jpg').convert('RGB')
Ps = P.resize((int(P.width * .7), int(P.height * .7)), Image.LANCZOS)
m = remove(Ps, session=new_session('u2net_human_seg'), only_mask=True).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.0))
s = film(ImageEnhance.Contrast(Ps).enhance(1.06), 1.1).convert('RGBA'); s.putalpha(m)
bb = m.point(lambda v: 255 if v > 40 else 0).getbbox(); s = s.crop(bb); s.save('cover/subject.png'); print('subject', s.size)
G = Image.open('broll/wc_iten_gate.jpg').convert('RGB')
bg = G.resize((W, int(G.height * W / G.width)), Image.LANCZOS).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(14))
film(ImageEnhance.Brightness(bg).enhance(.55), .6).save('cover/bg.jpg', quality=95)
