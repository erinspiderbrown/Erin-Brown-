"""Cover layers from the TechCrunch Disrupt 2012 photo of Mark Zuckerberg (CC BY 2.0; 3000x1996, never enlarged)."""
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from rembg import remove, new_session
from scipy import ndimage
W, H = 1080, 1920
P = Image.open('br/zuckerberg_2012_techcrunch.jpg').convert('RGB')
def film(im, warm=1.0):
    a = np.asarray(im).astype(np.float32) / 255
    a = a + 0.14 * (a - 0.5) * (1 - np.abs(2 * a - 1))
    lum = a.mean(axis=2, keepdims=True); a = a * .85 + lum * .15
    a[..., 0] += 0.03 * warm * lum[..., 0]; a[..., 2] += 0.05 * (1 - lum[..., 0]) - 0.02
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
m = remove(P, session=new_session('u2net_human_seg'), only_mask=True).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.0))
a = np.array(m); lab, n = ndimage.label(a > 96)
if n > 1:
    big = 1 + int(np.argmax(ndimage.sum(np.ones_like(a), lab, range(1, n + 1)))); m = Image.fromarray((a * (lab == big)).astype('uint8'))
subj = film(P, 1.2).convert('RGBA'); subj.putalpha(m)
bb = m.point(lambda v: 255 if v > 40 else 0).getbbox(); subj = subj.crop(bb); subj.save('cover/subject.png')
half = int(P.height * 9 / 32); cx = int(P.width * .4)
bg = P.crop((cx - half, 0, cx + half, P.height)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(18))
film(ImageEnhance.Brightness(bg).enhance(0.5), 0.6).save('cover/bg.jpg', quality=95)
print('subject', subj.size, bb)
