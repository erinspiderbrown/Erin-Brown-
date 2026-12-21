"""Wordless cover for the Seth Clevenger video: the contradiction in one image. Clevenger (Rowan Athletics photo, cut out at
native scale, never enlarged) runs through a giant red 'banned' ring, while a test vial beside him glows green with a check
(no adverse test result). Behind: the USADA award page, tilted and blurred into texture with a yellow highlighter stroke,
over the blurred AP Rowan Athletics sign photo. Film grain. No text. -> exports/thumbnails/clevenger_thumb(_3x4).jpg"""
import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from rembg import remove, new_session
W, H = 1080, 1920
RED, GREEN, CY, GOLD = (255, 50, 60), (70, 255, 150), (61, 242, 255), (255, 220, 60)

def glow(layer, r, k=1.0):
    g = layer.filter(ImageFilter.GaussianBlur(r))
    if k != 1: g.putalpha(g.getchannel('A').point(lambda v: min(255, int(v * k))))
    return g

# background: AP photo 4032x2688 -> 2880x1920 crop, blurred, dark, cold
bg = Image.open('br/cand/nbc.jpg').convert('RGB').resize((2880, 1920), Image.LANCZOS).crop((700, 0, 700 + W, H))
bg = ImageEnhance.Brightness(ImageEnhance.Color(bg.filter(ImageFilter.GaussianBlur(30))).enhance(.35)).enhance(.30)
a = np.asarray(bg).astype(np.float32); a[..., 2] *= 1.35; a[..., 0] *= .75
canvas = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')

# the award page as texture
pg = Image.open('work/doc/p17-17.png').convert('RGB').crop((300, 1500, 3100, 4300)).resize((1400, 1400), Image.LANCZOS)
pd = ImageDraw.Draw(pg, 'RGBA'); pd.rectangle([60, 520, 1340, 600], fill=GOLD + (150,))
pg = ImageEnhance.Brightness(pg.filter(ImageFilter.GaussianBlur(6))).enhance(.32).convert('RGBA')
pg.putalpha(120); pg = pg.rotate(14, expand=True, resample=Image.BICUBIC)
canvas.alpha_composite(pg, ((W - pg.width) // 2 + 120, 120))
v = np.asarray(canvas).astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W]; vig = 1 - .55 * (((xx - W / 2) / W) ** 2 * 2 + ((yy - H * .45) / H) ** 2 * 2.2)
v[..., :3] *= vig[..., None].clip(.25, 1); canvas = Image.fromarray(v.clip(0, 255).astype(np.uint8))

# red banned ring (behind the runner, slash in front)
ring = Image.new('RGBA', (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(ring)
cx, cy, R = 540, 900, 470
rd.ellipse([cx - R, cy - R, cx + R, cy + R], outline=RED + (255,), width=58)
canvas.alpha_composite(glow(ring, 40, 1.6)); canvas.alpha_composite(ring)

# slash across, behind the runner: he runs through the ban
sl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sl)
k = R * .70
sd.line([(cx - k, cy - k), (cx + k, cy + k)], fill=RED + (235,), width=58)
canvas.alpha_composite(glow(sl, 34, 1.4)); canvas.alpha_composite(sl)

# runner cut-out (#16, Rowan photo 2000x1125, native size)
src = Image.open('br/cand/rowan_ClevengerMOP2026Indoor.png').convert('RGB').crop((640, 0, 1240, 1125))
cut = remove(src, session=new_session('u2net'))
al = np.asarray(cut.getchannel('A')).copy()
# keep only the largest blob (drops the runner behind him)
from scipy import ndimage
lab, n = ndimage.label(al > 40)
if n > 1:
    sizes = ndimage.sum(np.ones_like(al), lab, range(1, n + 1)); keep = 1 + int(np.argmax(sizes)); al[lab != keep] = 0
cut.putalpha(Image.fromarray(al))
cut = ImageEnhance.Contrast(ImageEnhance.Color(cut).enhance(1.15)).enhance(1.08)
ox, oy = (W - cut.width) // 2 - 10, 1880 - cut.height
rim = Image.new('RGBA', (W, H), (0, 0, 0, 0)); rim.paste(Image.new('RGBA', cut.size, CY + (255,)), (ox, oy), cut)
canvas.alpha_composite(glow(rim, 18, 1.3)); canvas.alpha_composite(cut, (ox, oy))

# test vial glowing green with a check (bottom right)
vl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); vd = ImageDraw.Draw(vl)
vx, vy, vw, vh = 830, 1330, 150, 430
vd.rounded_rectangle([vx, vy, vx + vw, vy + vh], 70, outline=(230, 250, 255, 255), width=10)
vd.rounded_rectangle([vx + 14, vy + 170, vx + vw - 14, vy + vh - 14], 58, fill=GREEN + (215,))
vd.rectangle([vx - 18, vy - 28, vx + vw + 18, vy + 8], fill=(230, 250, 255, 255))
vd.line([(vx + 34, vy + 300), (vx + 66, vy + 340), (vx + 120, vy + 245)], fill=(255, 255, 255, 255), width=18, joint='curve')
vl = vl.rotate(-10, center=(vx + vw / 2, vy + vh / 2), resample=Image.BICUBIC)
canvas.alpha_composite(glow(vl, 30, 1.5)); canvas.alpha_composite(vl)

# grain + export
out = np.asarray(canvas.convert('RGB')).astype(np.float32)
out += np.random.default_rng(7).normal(0, 6, out.shape)
img = Image.fromarray(out.clip(0, 255).astype(np.uint8))
img.save('../../exports/thumbnails/clevenger_thumb.jpg', quality=94)
img.crop((0, (H - 1440) // 2, W, (H - 1440) // 2 + 1440)).save('../../exports/thumbnails/clevenger_thumb_3x4.jpg', quality=94)
print('cover written')
