"""Wordless cover for the Burns / Henner video. Connor Burns (owner's Oregon race photo) cut out mid-shrug, in front of a
giant glowing Instagram DM paper plane with an unread dot; Patrick Henner (USC Athletics headshot) in a red-ring inset.
Cinematic cold grade, blurred real background, film grain. No text. -> exports/thumbnails/burns_henner_thumb(_3x4).jpg"""
import numpy as np, os
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
from rembg import remove, new_session
W, H = 1080, 1920
photo = Image.open('raw/photo2.png').convert('RGB').crop((0, 170, 1206, 170 + 2144)).resize((W, H), Image.LANCZOS)
cut = remove(photo, session=new_session('u2net_human_seg'))                       # RGBA, same frame
# background: same photo, blurred, darkened, cold
bg = photo.filter(ImageFilter.GaussianBlur(28))
bg = ImageEnhance.Brightness(ImageEnhance.Color(bg).enhance(.45)).enhance(.42)
a = np.asarray(bg).astype(np.float32); a[..., 2] *= 1.25; a[..., 0] *= .85; bg = Image.fromarray(a.clip(0, 255).astype(np.uint8))
def full(layer, xy):
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); o.alpha_composite(layer, (max(xy[0], 0), max(xy[1], 0))) if xy[0] >= 0 and xy[1] >= 0 else o.paste(layer, xy, layer); return o
def put(layer, xy, r, k):
    f = full(layer, xy); canvas.alpha_composite(glow(f, r, k)); canvas.alpha_composite(f)
def glow(layer, r, k=1.0):
    p = r * 3; big = Image.new('RGBA', (layer.width + 2 * p, layer.height + 2 * p), (0, 0, 0, 0)); big.paste(layer, (p, p))
    g = big.filter(ImageFilter.GaussianBlur(r)).crop((p, p, p + layer.width, p + layer.height))
    if k != 1: g.putalpha(g.getchannel('A').point(lambda v: min(255, int(v * k))))
    return g
canvas = bg.convert('RGBA')
# Instagram DM icon (outlined paper plane, IG gradient) above his head, with an unread dot
S = 4; pw = 640
mask = Image.new('L', (pw * S, pw * S), 0); md = ImageDraw.Draw(mask)
P = lambda pts: [(x * S, y * S) for x, y in pts]
A, B, C, D = (40, 250), (600, 40), (390, 600), (285, 355)
md.line(P([A, B, C, D, A]), fill=255, width=42 * S, joint='curve'); md.line(P([D, B]), fill=255, width=42 * S)
for q in (A, B, C, D): md.ellipse([(q[0] - 21) * S, (q[1] - 21) * S, (q[0] + 21) * S, (q[1] + 21) * S], fill=255)
mask = mask.resize((pw, pw), Image.LANCZOS)
yy, xx = np.mgrid[0:pw, 0:pw] / pw; t = (xx * .55 + (1 - yy) * .45)[..., None]
c0, c1, c2 = np.array([254, 218, 117]), np.array([214, 41, 118]), np.array([79, 91, 213])
grad = np.where(t < .5, c0 + (c1 - c0) * (t / .5), c1 + (c2 - c1) * ((t - .5) / .5))
plane = Image.fromarray(grad.astype(np.uint8)).convert('RGBA'); plane.putalpha(mask)
px, py = 400, 20
put(plane, (px, py), 45, 1.8)
dot = Image.new('RGBA', (170, 170), (0, 0, 0, 0)); dd = ImageDraw.Draw(dot)
dd.ellipse([10, 10, 160, 160], fill=(255, 40, 60, 255)); dd.ellipse([10, 10, 160, 160], outline=(255, 255, 255, 255), width=12)
put(dot, (px + 500, py + 10), 25, 1.5)
# faint empty chat bubbles drifting (no text)
bub = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(bub)
for x, y, w, h in [(40, 760, 300, 110), (70, 900, 220, 100), (760, 1020, 280, 110)]:
    bd.rounded_rectangle([x, y, x + w, y + h], radius=50, fill=(255, 255, 255, 38), outline=(255, 255, 255, 90), width=3)
    for k in range(3): bd.ellipse([x + w / 2 - 50 + k * 40, y + h / 2 - 10, x + w / 2 - 30 + k * 40, y + h / 2 + 10], fill=(255, 255, 255, 120))
canvas.alpha_composite(bub)
# Connor: scaled down a touch (bottom-anchored) so the DM icon reads above him
K = .84; cw, ch = int(W * K), int(H * K)
def place(img):
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); o.paste(img.resize((cw, ch), Image.LANCZOS), ((W - cw) // 2 - 20, H - ch)); return o
cut = place(cut)
# Connor: rim light + punchy grade
c = ImageEnhance.Contrast(ImageEnhance.Color(cut.convert('RGB')).enhance(1.15)).enhance(1.12).convert('RGBA'); c.putalpha(cut.getchannel('A'))
rim = Image.new('RGBA', (W, H), (255, 255, 255, 0)); rim.putalpha(cut.getchannel('A').filter(ImageFilter.MaxFilter(11)))
canvas.alpha_composite(glow(rim, 22, 1.2)); canvas.alpha_composite(rim); canvas.alpha_composite(c)
# Henner inset: circle, white + red ring, glow (bottom left)
hp = Image.open('../new-dec16b/raw/photo1.jpg').convert('RGB'); s = hp.width
hp = hp.crop((int(s * .14), int(s * .05), int(s * .86), int(s * .77))).resize((330, 330), Image.LANCZOS)
hp = ImageEnhance.Color(hp).enhance(.75)
m = Image.new('L', (330, 330), 0); ImageDraw.Draw(m).ellipse([0, 0, 329, 329], fill=255); hp = hp.convert('RGBA'); hp.putalpha(m)
ring = Image.new('RGBA', (400, 400), (0, 0, 0, 0)); rd = ImageDraw.Draw(ring)
rd.ellipse([0, 0, 399, 399], fill=(232, 35, 30, 255)); rd.ellipse([18, 18, 381, 381], fill=(255, 255, 255, 255))
cx, cy = 40, 1010
put(ring, (cx, cy), 40, 1.5); canvas.alpha_composite(hp, (cx + 35, cy + 35))
# cinematic finish: vignette + grain
out = canvas.convert('RGB'); a = np.asarray(out).astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W]; v = 1 - .55 * (((xx - W / 2) / (W * .75)) ** 2 + ((yy - H * .45) / (H * .7)) ** 2)
a *= v.clip(.35, 1)[..., None]; a += np.random.default_rng(7).normal(0, 5, a.shape)
out = Image.fromarray(a.clip(0, 255).astype(np.uint8))
os.makedirs('../../exports/thumbnails', exist_ok=True)
out.save('../../exports/thumbnails/burns_henner_thumb.jpg', quality=94)
out.crop((0, 0, 1080, 1440)).save('../../exports/thumbnails/burns_henner_thumb_3x4.jpg', quality=94)
print('ok')
