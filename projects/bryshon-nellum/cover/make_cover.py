"""Nellum cover: his USATF portrait at native pixels (never enlarged, face untouched), two lines in the owner's style.
-> exports/thumbnails/bryshon_nellum_thumb.jpg, _3x4.jpg"""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf'
W, H, OY = 1080, 1920, 215
src = Image.open('../photos/usatf2017.jpg').convert('RGB'); ph = src.crop((377, 0, 1457, 1440))
a = np.zeros((H, W, 3), np.float32); p = np.asarray(ph, np.float32)
top = np.asarray(ph.crop((0, 0, W, 30)).resize((W, 1), Image.BOX).filter(ImageFilter.GaussianBlur(20)), np.float32)
a[:OY] = top; a[OY:OY + 1440] = p; a[OY + 1440:] = p[-1:]
for k in range(60): a[OY + k] = a[OY + k] * (k / 60) + top[0] * (1 - k / 60)
y = np.arange(H, dtype=np.float32)[:, None, None]; x = np.arange(W, dtype=np.float32)[None, :, None]
f = np.clip((y - 1395) / 240, 0, 1); f = f * f * (3 - 2 * f); a = a * (1 - f) + np.array([9, 12, 22], np.float32) * f     # jacket falls off into dark navy
r = np.sqrt(((x - 540) / 760) ** 2 + ((y - 800) / 1150) ** 2); a *= 1 - .42 * np.clip(r - .55, 0, 1)                    # studio falloff at the edges
cv = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')
sh = Image.new('RGBA', cv.size); ds = ImageDraw.Draw(sh); tp = Image.new('RGBA', cv.size); dt = ImageDraw.Draw(tp)
for t, c, size, yy in (('SHOT IN BOTH LEGS', (255, 255, 255), 98, 1430), ('OLYMPICS?', (255, 204, 46), 168, 1520)):
    fo = ImageFont.truetype(FONT, size); ds.text((546, yy + 9), t, font=fo, fill=(0, 0, 0, 190), anchor='ma'); dt.text((540, yy), t, font=fo, fill=c, anchor='ma')
    print(t, dt.textbbox((540, yy), t, font=fo, anchor='ma'))
cv = Image.alpha_composite(Image.alpha_composite(cv, sh.filter(ImageFilter.GaussianBlur(12))), tp).convert('RGB')
O = '../../../exports/thumbnails/bryshon_nellum_thumb'
cv.save(O + '.jpg', quality=95); cv.crop((0, 260, W, 1700)).save(O + '_3x4.jpg', quality=95)
