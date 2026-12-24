"""Wordless PHONE cover: Dwain Chambers (Paul Foot, CC BY-SA 2.0; cut out, downscaled only, white rim) in front of
the phone screen of The Irish Times' "Sprinter Chambers reveals drugs cocktail" on a blurred photo, with grain.
-> exports/thumbnails/chambers_doping_thumb_916.jpg (1080x1920) and chambers_doping_thumb.jpg (3:4)"""
import importlib.util, os
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from rembg import remove, new_session
from scipy import ndimage
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sp = importlib.util.spec_from_file_location('g', 'gfx.py'); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
bg = g.g.photo_bg('broll/dl/c8.jpg', 1080, 1920, (.5, .4), blur=30, dark=.35)
# prop: the article as a phone screen
ph = g.safari('cocktail', 1920)(0.0).resize((640, 1138), Image.LANCZOS)
phone = Image.new('RGB', (680, 1178), (18, 18, 20)); phone.paste(ph, (20, 20)); phone = g.g.rounded(phone, 60)
phone = phone.rotate(7, expand=True, resample=Image.BICUBIC)
g.g.shadowed(bg, phone, (-40, 150), r=34, off=(14, 30), a=170, rad=60)
src = Image.open('broll/dl/c8.jpg').convert('RGB').crop((1500, 350, 2700, 2600))   # around Chambers
# SAM (point prompts on Chambers) picks him out from the runners beside/behind him; u2net gives the fine edge
sam = remove(src, session=new_session('sam'), only_mask=True,
             sam_prompt=[{'type': 'point', 'data': p, 'label': 1} for p in ([400, 360], [420, 680], [420, 1200], [380, 1640], [660, 2000], [300, 240], [800, 840], [450, 120], [410, 290], [850, 810], [300, 1900])])
sam = sam.resize(src.size, Image.BILINEAR).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(4))
cut = remove(src, session=new_session('u2net_human_seg'))
sm = np.asarray(sam, np.float32); a = np.asarray(cut)[..., 3].astype(np.float32) * sm / 255
a[:300] = np.maximum(a[:300], np.asarray(sam.filter(ImageFilter.MinFilter(13)), np.float32)[:300])   # u2net drops the raised fist; SAM keeps it
a = a.astype(np.uint8)
lab, n = ndimage.label(a > 128); big = lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1
cut.putalpha(Image.fromarray((big * a).astype(np.uint8))); cut = cut.crop(cut.getbbox())
s = min(1.0, 1500 / cut.height); cut = cut.resize((int(cut.width * s), int(cut.height * s)), Image.LANCZOS)   # never enlarged
x, y = 1080 - cut.width + 60, 1920 - cut.height + 120
sh = Image.new('RGBA', bg.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 180), (x + 20, y + 12), cut.split()[3])
sh = sh.filter(ImageFilter.GaussianBlur(26)); bg.paste(sh, (0, 0), sh)
bg.paste((255, 255, 255), (x, y), cut.split()[3].filter(ImageFilter.MaxFilter(11))); bg.paste(cut, (x, y), cut)
bg = g.g.grain(bg, 5, 1)
bg.save('../../exports/thumbnails/chambers_doping_thumb_916.jpg', quality=93)
bg.crop((0, 240, 1080, 1680)).save('../../exports/thumbnails/chambers_doping_thumb.jpg', quality=93)
print('ok', cut.size, (x, y))
