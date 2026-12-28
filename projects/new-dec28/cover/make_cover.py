"""Wordless PHONE cover: Usain Bolt at Beijing 2008, age 21 (Richard Giles, CC BY-SA 2.0; cut out, never enlarged, white rim)
in front of the Stopwatch-app screen (9.58, age 22) on the blurred Stade de France photo (aschutz57, CC BY-SA 2.0), with grain.
-> exports/thumbnails/fastkids_thumb_916.jpg (1080x1920) and fastkids_thumb.jpg (3:4)"""
import importlib.util, os
import numpy as np
from PIL import Image, ImageFilter
from rembg import remove, new_session
from scipy import ndimage
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sp = importlib.util.spec_from_file_location('g', 'gfx.py'); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
bg = g.g.photo_bg('broll/photos/sdf_2024_athletics_a.jpg', 1080, 1920, (.45, .4), blur=30, dark=.35)
ph = g.stopwatch(5.0, 1920).resize((640, 1138), Image.LANCZOS)          # prop: the stopwatch at 9.58
phone = Image.new('RGB', (680, 1178), (40, 40, 44)); phone.paste(ph, (20, 20)); phone = g.g.rounded(phone, 60)
phone = phone.rotate(7, expand=True, resample=Image.BICUBIC)
g.g.shadowed(bg, phone, (-40, 170), r=34, off=(14, 30), a=170, rad=60)
src = Image.open('broll/photos/bolt_beijing2008_src.png').convert('RGB')
cut = remove(src, session=new_session('u2net_human_seg'))
a = np.asarray(cut)[..., 3]
lab, n = ndimage.label(a > 128); big = lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1
cut.putalpha(Image.fromarray((big * a).astype(np.uint8))); cut = cut.crop(cut.getbbox())
cut = cut.crop((0, 0, cut.width, int(cut.height * .66)))      # head to mid-thigh: the source's lower legs are motion-soft
al = np.asarray(cut.split()[3], np.float32); fade = np.clip((cut.height - np.arange(cut.height)) / 260, 0, 1)[:, None]
cut.putalpha(Image.fromarray((al * fade).astype(np.uint8)))   # fade out at the bottom edge of the frame
s = min(1.0, 1500 / cut.height); cut = cut.resize((int(cut.width * s), int(cut.height * s)), Image.LANCZOS)   # never enlarged
x, y = 1080 - cut.width - 10, 1920 - cut.height
sh = Image.new('RGBA', bg.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 180), (x + 20, y + 12), cut.split()[3])
sh = sh.filter(ImageFilter.GaussianBlur(26)); bg.paste(sh, (0, 0), sh)
bg.paste((255, 255, 255), (x, y), cut.split()[3].filter(ImageFilter.MaxFilter(11))); bg.paste(cut, (x, y), cut)
bg = g.g.grain(bg, 5, 1)
bg.save('../../exports/thumbnails/fastkids_thumb_916.jpg', quality=93)
bg.crop((0, 240, 1080, 1680)).save('../../exports/thumbnails/fastkids_thumb.jpg', quality=93)
print('ok', cut.size, (x, y))
