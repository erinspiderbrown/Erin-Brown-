"""Wordless PHONE cover v2: Usain Bolt at Beijing 2008, age 21 (Richard Giles, CC BY-SA 2.0; cut out, never enlarged, white rim)
over the marked-up printout of the Boccia et al. 2021 study (17% / 21%), on the blurred Stade de France photo (aschutz57, CC BY-SA 2.0), with grain.
-> exports/thumbnails/fastkids_thumb_916.jpg (1080x1920) and fastkids_thumb.jpg (3:4)"""
import importlib.util, os
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
from rembg import remove, new_session
from scipy import ndimage
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sp = importlib.util.spec_from_file_location('g', 'gfx.py'); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
W, H = 1080, 1920
# background: Paris 2024 stadium (3200 px photo), blurred
bg = g.g.photo_bg('broll/photos/sdf_2024_athletics_a.jpg', W, H, (.62, .45), blur=18, dark=.22)
bg = ImageEnhance.Color(bg).enhance(1.15)
# warm stadium-light bloom top-left
gl = Image.new('L', (W, H), 0); ImageDraw.Draw(gl).ellipse((-300, -380, 700, 520), fill=150); gl = gl.filter(ImageFilter.GaussianBlur(160))
bg = Image.composite(Image.new('RGB', (W, H), (255, 236, 200)), bg, gl.point(lambda v: int(v * .55)))
# prop: the printout, as paper (slight shading), tilted, with a soft contact shadow
pg = g.study_page(6.9, rings=('17%', '21%')).convert('RGB').crop((0, 0, 980, 620))   # title + the 17%/21% quote + "= about 1 in 5"
pg = pg.resize((int(pg.width * .86), int(pg.height * .86)), Image.LANCZOS)
shade = np.linspace(1.0, .9, pg.height)[:, None, None] * np.linspace(.96, 1.0, pg.width)[None, :, None]
pg = Image.fromarray(np.clip(np.asarray(pg, np.float32) * shade, 0, 255).astype(np.uint8))
pg = pg.convert('RGBA').rotate(-7, expand=True, resample=Image.BICUBIC)
px, py = 0, 250
psh = Image.new('RGBA', bg.size, (0, 0, 0, 0)); psh.paste((0, 0, 0, 200), (px + 20, py + 34), pg.split()[3])
psh = psh.filter(ImageFilter.GaussianBlur(28)); bg.paste(psh, (0, 0), psh); bg.paste(pg, (px, py), pg)
# subject
src = Image.open('broll/photos/bolt_beijing2008_src.png').convert('RGB')
cut = remove(src, session=new_session('u2net_human_seg'))
a = np.asarray(cut)[..., 3]
lab, n = ndimage.label(a > 128); big = lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1
cut.putalpha(Image.fromarray((big * a).astype(np.uint8))); cut = cut.crop(cut.getbbox())
cut = cut.crop((0, 0, cut.width, int(cut.height * .62)))      # head to upper thigh: the source's lower legs are motion-soft
s = min(1.0, 1240 / cut.height); cut = cut.resize((int(cut.width * s), int(cut.height * s)), Image.LANCZOS)   # never enlarged
x, y = W - cut.width + 30, H - cut.height
sh = Image.new('RGBA', bg.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 200), (x - 24, y + 10), cut.split()[3])
sh = sh.filter(ImageFilter.GaussianBlur(30)); bg.paste(sh, (0, 0), sh)
bg.paste((255, 255, 255), (x, y), cut.split()[3].filter(ImageFilter.MaxFilter(13))); bg.paste(cut, (x, y), cut)
# bottom vignette so the frame edge never reads as a hard cut
v = Image.new('L', (W, H), 0); vd = np.clip((np.arange(H) - (H - 260)) / 260, 0, 1)[:, None] * np.ones((1, W))
bg = Image.composite(Image.new('RGB', (W, H), (8, 10, 20)), bg, Image.fromarray((vd * 170).astype(np.uint8)))
bg = g.g.grain(bg, 5, 1)
bg.save('../../exports/thumbnails/fastkids_thumb_916.jpg', quality=94)
bg.crop((0, 220, 1080, 1660)).save('../../exports/thumbnails/fastkids_thumb.jpg', quality=94)
print('ok', cut.size, (x, y))
