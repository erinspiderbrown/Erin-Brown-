"""Wordless PHONE cover: the Capitol dome (Architect of the Capitol photo, cut out at native scale, white rim) in front of
the bill printout with "no more than 20 percent" highlighted and "official roster" circled in red marker, over a blurred Capitol.
-> exports/thumbnails/pcsa_thumb_916.jpg (1080x1920) and pcsa_thumb.jpg (3:4)"""
import importlib.util, os
import numpy as np
from PIL import Image, ImageFilter
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sp = importlib.util.spec_from_file_location('g', 'gfx.py'); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
bg = g.printout(g.BILL1, [])(8.9).convert('RGB')
cut = Image.open('cover/dome_cut.png'); a = np.asarray(cut)[..., 3].copy(); a[a < 140] = 0
from scipy import ndimage
lab, n = ndimage.label(a > 128); big = lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1
a = (big * a).astype(np.uint8); ys = np.where(a.max(1) > 0)[0]; a[ys.max() - 24:] = 0   # drop the ragged base strip
cut.putalpha(Image.fromarray(a)); cut = cut.crop(cut.getbbox())       # native scale, never enlarged
x, y = 1080 - cut.width + 10, 1500 - cut.height
sh = Image.new('RGBA', bg.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 180), (x + 20, y + 14), cut.split()[3])
sh = sh.filter(ImageFilter.GaussianBlur(26)); bg.paste(sh, (0, 0), sh)
rim = cut.split()[3].filter(ImageFilter.MaxFilter(11)); bg.paste((255, 255, 255), (x, y), rim)
bg.paste(cut, (x, y), cut)
bg = g.grain(bg, 5, 1)
bg.save('../../exports/thumbnails/pcsa_thumb_916.jpg', quality=93)
bg.crop((0, 100, 1080, 1540)).save('../../exports/thumbnails/pcsa_thumb.jpg', quality=93)
print('ok', cut.size, (x, y))
