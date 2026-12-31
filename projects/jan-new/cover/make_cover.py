"""Wordless cover (house cover style): the owner's Oregon relay photo, the four athletes cut out (downscaled only, never enlarged)
with a white rim over a blurred, darkened copy of the same photo. Grain. -> exports/thumbnails/oregon_girls_thumb(_3x4).jpg"""
import os
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from rembg import remove, new_session
from scipy import ndimage
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
ph = Image.open('src/raw/photo.webp').convert('RGB')
# background: a 9:16 slice of the same photo, downscaled, blurred and darkened
k = 1920 / ph.height; bgw = round(ph.width * k)
bg = ph.resize((bgw, 1920), Image.LANCZOS).crop(((bgw - 1080) // 2, 0, (bgw - 1080) // 2 + 1080, 1920))
bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(28))).enhance(.55)
# subjects: cut out at a downscaled size (photo is 4807 px wide)
sw = 1500; small = ph.resize((sw, round(ph.height * sw / ph.width)), Image.LANCZOS)
cut = remove(small, session=new_session('u2net_human_seg'))
a0 = np.asarray(cut)[..., 3]; full = ndimage.binary_fill_holes(ndimage.binary_closing(a0 > 100, structure=np.ones((41, 41)), iterations=1))
cut = small.convert('RGBA'); cut.putalpha(Image.fromarray(np.where(full & (a0 < 200), 255, a0).astype(np.uint8)))
cut = cut.crop(cut.getbbox()); x, y = (1080 - cut.width) // 2, 1920 - cut.height + 4
sh = Image.new('RGBA', bg.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 180), (x + 16, y + 12), cut.split()[3])
sh = sh.filter(ImageFilter.GaussianBlur(26)); bg.paste(sh, (0, 0), sh)
rim = cut.split()[3].filter(ImageFilter.MaxFilter(11)); bg.paste((255, 255, 255), (x, y), rim)
bg.paste(cut, (x, y), cut)
a = np.asarray(bg).astype(np.float32); rng = np.random.default_rng(1)
a = np.clip(a + rng.normal(0, 6, a.shape[:2])[..., None], 0, 255).astype(np.uint8); bg = Image.fromarray(a)
os.makedirs('../../exports/thumbnails', exist_ok=True)
bg.save('../../exports/thumbnails/oregon_girls_thumb.jpg', quality=93)
bg.crop((0, 240, 1080, 1680)).save('../../exports/thumbnails/oregon_girls_thumb_3x4.jpg', quality=93)
print('ok', cut.size, (x, y))
