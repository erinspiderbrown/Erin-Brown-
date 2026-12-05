"""Charlotte 22.53 cover: Charlotte cut out of the owner's Brisbane finish photo at native size, the same photo blurred
behind (stadium seats), composed in cover/cover.html."""
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from rembg import remove, new_session
from scipy import ndimage
W, H = 1080, 1920
P = Image.open('raw/p1.jpg').convert('RGB')                        # owner's photo, 2048x1366, native size (not enlarged)
def film(im, warm=1.0):
    a = np.asarray(im).astype(np.float32) / 255
    a = a + 0.10 * (a - 0.5) * (1 - np.abs(2 * a - 1))
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
C = P.crop((720, 0, 1300, 1366))                                  # Charlotte's lane only
m = remove(C, session=new_session('u2net_human_seg'), only_mask=True)
a = np.array(m); lab, n = ndimage.label(a > 96)
if n > 1:
    big = 1 + int(np.argmax(ndimage.sum(np.ones_like(a), lab, range(1, n + 1)))); a = a * (lab == big)
m = Image.fromarray(a.astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.0))
subj = film(ImageEnhance.Sharpness(C).enhance(1.15)).convert('RGBA'); subj.putalpha(m)
bb = m.point(lambda v: 255 if v > 40 else 0).getbbox(); subj = subj.crop(bb); subj.save('cover/subject.png')
r = H / P.height; bw = int(W / r); x0 = max(0, (P.width - bw) // 2)
bg = P.crop((x0, 0, x0 + bw, P.height)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(26))
bg = film(ImageEnhance.Brightness(bg).enhance(0.55)); bg.save('cover/bg.jpg', quality=95)
print('subject', subj.size)
