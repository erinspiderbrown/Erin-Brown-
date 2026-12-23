"""Wordless cover (phone style): Kidali (owner-supplied Oregon photo, cut out at native scale, never enlarged) stands in front
of the ADAK register printout with the ban dates highlighted and the steroid entry circled in red marker, over a blurred
track. Grain. -> exports/thumbnails/oregon_kidali_thumb(_3x4).jpg"""
import importlib.util, os, sys
import numpy as np
from PIL import Image, ImageOps, ImageFilter, ImageDraw
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sp = importlib.util.spec_from_file_location('g2', 'gfx2.py'); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
from rembg import remove, new_session
from scipy import ndimage
bg = g.printout(4.2).convert('RGB')
ph = ImageOps.exif_transpose(Image.open('br/own/kidali_bu.jpg')).convert('RGB')
cut = remove(ph, session=new_session('u2net'))
a = np.asarray(cut)[..., 3]; lab, n = ndimage.label(a > 128); big = lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1
cut.putalpha(Image.fromarray((big * a).astype(np.uint8))); cut = cut.crop(cut.getbbox())
x, y = 1080 - cut.width + 50, 1920 - cut.height + 160
sh = Image.new('RGBA', bg.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), (x + 18, y + 10), cut.split()[3])
bg.paste(sh.filter(ImageFilter.GaussianBlur(24)), (0, 0), sh.filter(ImageFilter.GaussianBlur(24)))
rim = cut.split()[3].filter(ImageFilter.MaxFilter(9)); bg.paste((255, 255, 255), (x, y), rim)
bg.paste(cut, (x, y), cut)
bg = g.grain(bg, 5, 1)
os.makedirs('../../exports/thumbnails', exist_ok=True)
bg.save('../../exports/thumbnails/oregon_kidali_thumb.jpg', quality=93)
bg.crop((0, 240, 1080, 1680)).save('../../exports/thumbnails/oregon_kidali_thumb_3x4.jpg', quality=93)
print('ok', cut.size, (x, y))
