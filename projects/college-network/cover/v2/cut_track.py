import sys, numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from rembg import remove, new_session
from scipy import ndimage
src, out = sys.argv[1], sys.argv[2]; box = tuple(map(int, sys.argv[3].split(','))) if len(sys.argv) > 3 else None
P = Image.open(src).convert('RGB')
if box: P = P.crop(box)
m = remove(P, session=new_session('u2net_human_seg'), only_mask=True).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))
a = np.array(m); lab, n = ndimage.label(a > 96)
if n > 1:
    big = 1 + int(np.argmax(ndimage.sum(np.ones_like(a), lab, range(1, n + 1)))); a = a * (lab == big)
m = Image.fromarray(a.astype('uint8'))
s = ImageEnhance.Contrast(ImageEnhance.Color(P).enhance(1.3)).enhance(1.1).convert('RGBA'); s.putalpha(m)
bb = m.point(lambda v: 255 if v > 40 else 0).getbbox(); s = s.crop(bb); m = m.crop(bb); s.save(f'cover/v2/{out}.png')
pad = 40; big = Image.new('L', (m.width + 2 * pad, m.height + 2 * pad)); big.paste(m, (pad, pad))
d = ndimage.binary_dilation(np.array(big) > 100, iterations=20)
st = Image.new('RGBA', big.size, (255, 255, 255, 0)); st.putalpha(Image.fromarray((d * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)))
st.alpha_composite(s, (pad, pad)); st.save(f'cover/v2/{out}_sticker.png'); print(out, s.size)
