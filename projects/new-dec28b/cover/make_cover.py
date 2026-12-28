"""Wordless PHONE cover: Gout Gout (owner-supplied photo; cut out at native scale, white rim) over the Calendar-app screen
(Dec 2026, the 29th circled) on his other photo, blurred, with grain. -> exports/thumbnails/gout_bday_thumb_916.jpg + 3:4"""
import importlib.util, os
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from rembg import remove, new_session
from scipy import ndimage
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sp = importlib.util.spec_from_file_location('g', 'gfx.py'); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
W, H = 1080, 1920
bg = g.g.photo_bg('broll/photos/gout_c.jpg', W, H, (.62, .4), blur=24, dark=.15)
bg = ImageEnhance.Color(bg).enhance(1.1)
ph = g.bday(2.9).crop((0, 0, 1080, 1360)).resize((600, 756), Image.LANCZOS)    # prop: the calendar, 29 circled
phone = Image.new('RGB', (640, 796), (30, 30, 34)); phone.paste(ph, (20, 20)); phone = g.g.rounded(phone, 56)
phone = phone.rotate(-8, expand=True, resample=Image.BICUBIC)
px, py = 10, 230
sh = Image.new('RGBA', bg.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 190), (px + 20, py + 34), phone.split()[3])
sh = sh.filter(ImageFilter.GaussianBlur(30)); bg.paste(sh, (0, 0), sh); bg.paste(phone, (px, py), phone)
src = Image.open('broll/photos/gout_a.jpg').convert('RGB')
cut = remove(src, session=new_session('u2net_human_seg'))
a = np.asarray(cut)[..., 3]
lab, n = ndimage.label(a > 128); big = lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1
cut.putalpha(Image.fromarray((big * a).astype(np.uint8))); cut = cut.crop(cut.getbbox())
s = min(1.0, 1500 / cut.height); cut = cut.resize((int(cut.width * s), int(cut.height * s)), Image.LANCZOS)   # never enlarged
x, y = W - cut.width + 20, H - cut.height
sh = Image.new('RGBA', bg.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 200), (x - 24, y + 10), cut.split()[3])
sh = sh.filter(ImageFilter.GaussianBlur(30)); bg.paste(sh, (0, 0), sh)
bg.paste((255, 255, 255), (x, y), cut.split()[3].filter(ImageFilter.MaxFilter(13))); bg.paste(cut, (x, y), cut)
bg = g.g.grain(bg, 5, 1)
bg.save('../../exports/thumbnails/gout_bday_thumb_916.jpg', quality=94)
bg.crop((0, 220, 1080, 1660)).save('../../exports/thumbnails/gout_bday_thumb.jpg', quality=94)
print('ok', cut.size, (x, y), src.size)
