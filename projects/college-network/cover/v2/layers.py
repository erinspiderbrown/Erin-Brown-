"""Vibrant cover layers (Dec 9 redo). Real Commons photos at native res, never enlarged."""
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from rembg import remove, new_session
from scipy import ndimage
S = new_session('u2net_human_seg')
def punch(im, sat=1.25, con=1.12, bri=1.04):
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con)
    return ImageEnhance.Brightness(im).enhance(bri)
def cut(src, out, keep=1, box=None):
    P = Image.open(src).convert('RGB')
    if box: P = P.crop(box)
    m = remove(P, session=S, only_mask=True).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))
    a = np.array(m); lab, n = ndimage.label(a > 96)
    if n > keep:
        sizes = ndimage.sum(np.ones_like(a), lab, range(1, n + 1)); top = 1 + np.argsort(sizes)[::-1][:keep]
        a = a * np.isin(lab, top)
    m = Image.fromarray(a.astype('uint8'))
    s = punch(P).convert('RGBA'); s.putalpha(m)
    bb = m.point(lambda v: 255 if v > 40 else 0).getbbox(); s = s.crop(bb); m = m.crop(bb)
    s.save(f'cover/v2/{out}.png')
    # sticker: thick white border baked in
    pad = 40; big = Image.new('L', (m.width + 2 * pad, m.height + 2 * pad)); big.paste(m, (pad, pad))
    d = np.array(big) > 100; d = ndimage.binary_dilation(d, iterations=22)
    border = Image.fromarray((d * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
    st = Image.new('RGBA', big.size, (255, 255, 255, 0)); st.putalpha(border)
    st.alpha_composite(s, (pad, pad)); st.save(f'cover/v2/{out}_sticker.png')
    print(out, s.size)
cut('br/zuckerberg_2009.jpg', 'zuck09')
cut('br/zuckerberg_2012_techcrunch.jpg', 'zuck12')
cut('br/brin_page_schmidt_2008.jpg', 'brinpage', keep=2, box=(1100, 0, 2916, 2217))
for f, o, sat in [('br/lecture_hall_brown.jpg', 'hall', 1.35), ('br/harvard_yard_autumn.jpg', 'yard', 1.5)]:
    punch(Image.open(f).convert('RGB'), sat, 1.1, 1.08).save(f'cover/v2/{o}.jpg', quality=95)
