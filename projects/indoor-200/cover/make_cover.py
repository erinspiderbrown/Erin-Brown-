"""Vivid cover: his race photo (photo2, 1440x1800 -> 1.067x), cut-out with colour hard shadows + white rim over the blurred photo."""
import sys; sys.path.insert(0, '../../editor')
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
from rembg import remove, new_session
from scipy import ndimage
import vivid as V
W, H = 1080, 1920
P = Image.open('br/photo2.jpg').convert('RGB')
s = max(W / P.width, H / P.height); big = P.resize((int(P.width * s) + 1, int(P.height * s) + 1), Image.LANCZOS)
x0 = (big.width - W) // 2; big = big.crop((x0, 0, x0 + W, H))
m = np.array(remove(big, session=new_session('u2net_human_seg'), only_mask=True)) > 128
mi = Image.fromarray(m.astype('uint8') * 255); d = ImageDraw.Draw(mi)
d.polygon([(662, 735), (712, 735), (724, 800), (722, 870), (662, 870)], fill=0)      # spectator's head between his torso and arm
m = np.array(mi) > 128
lab, n = ndimage.label(m); keep = lab == (1 + int(np.argmax(ndimage.sum(np.ones_like(m), lab, range(1, n + 1)))))
mask = Image.fromarray((keep * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
bg = ImageEnhance.Brightness(V.vivid(big).filter(ImageFilter.GaussianBlur(9))).enhance(.8)
subj = V.vivid(big).convert('RGBA'); subj.putalpha(mask)
c = bg.convert('RGBA')
for off, col in (((22, 22), V.PAL[1]), ((-16, 12), V.PAL[0])):
    sh = Image.new('RGBA', (W, H), col + (255,)); sh.putalpha(mask.filter(ImageFilter.MaxFilter(9))); c.alpha_composite(sh, off)
rim = Image.new('RGBA', (W, H), (255, 255, 255, 255)); rim.putalpha(mask.filter(ImageFilter.MaxFilter(9))); c.alpha_composite(rim)
c.alpha_composite(subj)
base = c.copy()
def put(c, L, cx, cy, maxw=1000):
    if L.width > maxw: L = L.resize((maxw, int(L.height * maxw / L.width)), Image.LANCZOS)
    c.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))
T = [V.word_layer('INDOOR 200', 150, V.PAL[0], False), V.word_layer('20.68', 260, V.PAL[1], True), V.word_layer("IT'S ALL EXECUTION", 84, V.PAL[2], False)]
c = base.copy(); put(c, T[0], W / 2, 250); put(c, T[1], W / 2, 1500, 960); put(c, T[2], W / 2, 1720, 980)
c.convert('RGB').save('cover/cover_916.jpg', quality=95)
c = base.crop((0, 300, W, 1740)); put(c, T[0], W / 2, 100); put(c, T[1], W / 2, 1180, 900); put(c, T[2], W / 2, 1370, 960)
c.convert('RGB').save('cover/cover_34.jpg', quality=95)
