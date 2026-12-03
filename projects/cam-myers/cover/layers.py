"""Cam Myers cover layers: cut-out from the owner's flag/medal photo (native size), Brussels photo as background:
a graded full-bleed background and a cut-out subject PNG, composed in cover/cover.html."""
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from rembg import remove, new_session
W, H = 1080, 1920
P = Image.open('/tmp/claude-0/-home-user-Erin-Brown-/44aa0cd6-8023-5301-82fa-277e8bea228e/scratchpad/raw17/p5.png').convert('RGB')          # owner's photo, native 1206 px (not enlarged)
BGP = Image.open('/tmp/claude-0/-home-user-Erin-Brown-/44aa0cd6-8023-5301-82fa-277e8bea228e/scratchpad/raw17/p3.png').convert('RGB')        # Brussels DL final, blurred background
def film(im, warm=1.0):
    a = np.asarray(im).astype(np.float32) / 255
    a = a + 0.14 * (a - 0.5) * (1 - np.abs(2 * a - 1))                         # S-curve
    lum = a.mean(axis=2, keepdims=True)
    a = a * (1 - 0.18) + lum * 0.18                                            # slight desat
    a[..., 0] += 0.03 * warm * lum[..., 0]; a[..., 2] += 0.05 * (1 - lum[..., 0]) - 0.02   # warm highs, teal shadows
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
SC = 1.0
Ps = P.resize((int(P.width * SC), int(P.height * SC)), Image.LANCZOS)
m = remove(Ps, session=new_session('u2net_human_seg'), only_mask=True).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.0))
subj = film(ImageEnhance.Sharpness(Ps).enhance(1.3), 1.2).convert('RGBA'); subj.putalpha(m)
bb = m.point(lambda v: 255 if v > 40 else 0).getbbox(); subj = subj.crop(bb); subj.save('cover/subject.png')
r = H / BGP.height; bw = int(W / r); x0 = max(0, (BGP.width - bw) // 2)
bg = BGP.crop((x0, 0, x0 + bw, BGP.height)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(26))
bg = film(ImageEnhance.Brightness(bg).enhance(0.5), 0.6); bg.save('cover/bg.jpg', quality=95)
print('subject', subj.size)
