"""Cover v2: full-bleed, sharp 9:16 slice of the owner's 4807 px Oregon relay photo (downscaled only), punchy grade, vignette, grain.
A: wordless.  B: 'AFTER / OREGON?' headline set behind the athletes (person mask from rembg).
-> exports/thumbnails/oregon_girls_thumb_{A,B}(_3x4).jpg"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from rembg import remove, new_session
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
ph = Image.open('src/raw/photo.webp').convert('RGB')
k = 1920 / ph.height; W = round(ph.width * k); x0 = round((W - 1080) * .42)
bg = ph.resize((W, 1920), Image.LANCZOS).crop((x0, 0, x0 + 1080, 1920))
bg = ImageEnhance.Contrast(bg).enhance(1.12); bg = ImageEnhance.Color(bg).enhance(1.12)
a = np.asarray(bg).astype(np.float32)
yy, xx = np.mgrid[0:1920, 0:1080]; r = np.hypot((xx - 540) / 760, (yy - 900) / 1250)
a *= np.clip(1.15 - .55 * r ** 2, .45, 1)[..., None]                               # vignette
a[..., 0] *= 1.03; a[..., 2] *= .97                                                # slight warmth
def grain(a, s=7):
    return np.clip(a + np.random.default_rng(3).normal(0, s, a.shape[:2])[..., None], 0, 255).astype(np.uint8)
base = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
mask = remove(base, session=new_session('u2net_human_seg'), only_mask=True).filter(ImageFilter.GaussianBlur(1.2))
os.makedirs('../../exports/thumbnails', exist_ok=True)
def save(im, tag, top=240):
    im = Image.fromarray(grain(np.asarray(im).astype(np.float32)))
    im.save(f'../../exports/thumbnails/oregon_girls_thumb_{tag}.jpg', quality=94)
    im.crop((0, top, 1080, top + 1440)).save(f'../../exports/thumbnails/oregon_girls_thumb_{tag}_3x4.jpg', quality=94)
save(base, 'A')
# B: headline behind the subjects
F = ImageFont.truetype('../../editor/assets/fonts/Anton-Regular.ttf', 330)
txt = Image.new('RGBA', base.size, (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
for line, y, col in (('AFTER OREGON?', 235, (255, 225, 26)),):
    w = d.textlength(line, font=F); fs = min(1, 1040 / w)
    f2 = ImageFont.truetype('../../editor/assets/fonts/Anton-Regular.ttf', int(330 * fs)); w = d.textlength(line, font=f2)
    sh = Image.new('RGBA', base.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text(((1080 - w) / 2 + 8, y + 10), line, font=f2, fill=(0, 0, 0, 200), anchor='ls')
    txt = Image.alpha_composite(txt, sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(txt)
    d.text(((1080 - w) / 2, y), line, font=f2, fill=col, anchor='ls', stroke_width=4, stroke_fill=(0, 0, 0))
B = Image.alpha_composite(base.convert('RGBA'), txt)
B.paste(base, (0, 0), mask)
# B (headline) was rejected: owner chose A, the wordless zoomed photo
print('ok')
