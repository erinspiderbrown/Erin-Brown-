"""Wordless cover for "How to Run the Indoor 200": the owner (his own indoor race photo, raw/p2.jpg, native scale, never
enlarged) cut out mid-stride, bursting through a giant glowing indoor oval drawn as the video's 4-phase race model
(drive cyan / chill violet / re-accelerate gold / home red). Background: his indoor-track photo raw/p3.jpg (downscaled),
blurred, dark and cold. Film grain. No text. -> exports/thumbnails/indoor200_thumb(_3x4).jpg"""
import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from rembg import remove, new_session
W, H = 1080, 1920
# ---- background (p3 1728x2160 -> 1536x1920, centre crop)
bg = Image.open('raw/p3.jpg').convert('RGB'); bg = bg.resize((1536, 1920), Image.LANCZOS).crop((228, 0, 228 + W, H))
bg = bg.filter(ImageFilter.GaussianBlur(24))
bg = ImageEnhance.Brightness(ImageEnhance.Color(bg).enhance(.5)).enhance(.38)
a = np.asarray(bg).astype(np.float32); a[..., 2] *= 1.3; a[..., 0] *= .8
yy = np.linspace(0, 1, H)[:, None, None]; a *= (1 - .45 * yy ** 2)          # darker toward the bottom
canvas = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')

def glow(layer, r, k=1.0):
    g = layer.filter(ImageFilter.GaussianBlur(r))
    if k != 1: g.putalpha(g.getchannel('A').point(lambda v: min(255, int(v * k))))
    return g

# ---- the 4-phase oval, drawn flat then laid down in perspective
CY_, VI_, GO_, RE_ = (61, 242, 255), (140, 105, 255), (255, 214, 80), (255, 70, 85)
S = 2; OW, OH = 2400 * S, 1200 * S
flat = Image.new('RGBA', (OW, OH), (0, 0, 0, 0)); fd = ImageDraw.Draw(flat)
r = 470 * S; L = 40 / 60 * math.pi * r; cx, cy = OW / 2, OH / 2
def pt(m, off=0):
    m %= 200; rr = r + off; hx = L / 2
    if m < 60: a_ = math.pi / 2 - math.pi * m / 60; return cx + hx + rr * math.cos(a_), cy + rr * math.sin(a_)
    m -= 60
    if m < 40: return cx + hx - L * m / 40, cy - rr
    m -= 40
    if m < 60: a_ = -math.pi / 2 - math.pi * m / 60; return cx - hx + rr * math.cos(a_), cy + rr * math.sin(a_)
    m -= 60; return cx - hx + L * m / 40, cy + rr
def band(m0, m1, w, c):
    n = int((m1 - m0) * 3) + 2; P = lambda off: [pt(m0 + (m1 - m0) * i / (n - 1), off) for i in range(n)]
    fd.polygon(P(-w / 2) + P(w / 2)[::-1], fill=c)
band(0, 100, 150 * S, (20, 24, 52, 235)); band(100, 200, 150 * S, (20, 24, 52, 235))
for m0, m1, c in [(0, 45, CY_), (45, 135, VI_), (135, 170, GO_), (170, 200, RE_)]: band(m0 + .6, m1 - .6, 70 * S, c + (255,))
for off in (-75 * S, 75 * S):
    for m in range(0, 200): band(m, m + 1.02, 5 * S, (120, 140, 220, 200))
flat = flat.resize((2400, 1200), Image.LANCZOS)
# perspective: squash, tilt
bb0 = flat.getbbox(); flat = flat.crop(bb0)
ov = flat.resize((1180, 330), Image.LANCZOS).rotate(-6, resample=Image.BICUBIC, expand=True)
ox, oy = (W - ov.width) // 2, 1390 - ov.height // 2
lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay.paste(ov, (ox, oy), ov)
canvas.alpha_composite(glow(lay, 38, 1.6)); canvas.alpha_composite(glow(lay, 12, 1.1)); canvas.alpha_composite(lay)

spot = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(spot).ellipse([140, 330, 940, 1330], fill=(70, 120, 255, 120))
canvas.alpha_composite(spot.filter(ImageFilter.GaussianBlur(140)))
# ---- the runner (p2 1440x1800, native scale)
ph = Image.open('raw/p2.jpg').convert('RGB')
cut = remove(ph, session=new_session('u2net_human_seg'))
import cv2
al = np.asarray(cut.getchannel('A')); n, lab, st, _ = cv2.connectedComponentsWithStats((al > 40).astype(np.uint8))
big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); keep = cv2.dilate((lab == big).astype(np.uint8), np.ones((9, 9), np.uint8))
er = Image.new('L', cut.size, 255)   # erase the seated spectator visible between his torso and right arm
ER = [(832, 672), (846, 672), (866, 700), (906, 792), (918, 850), (918, 948), (975, 948), (1000, 990), (1000, 1090), (862, 1090), (862, 975), (830, 975), (830, 948)]
ImageDraw.Draw(er).polygon(ER, fill=0)
pa = np.asarray(ph).astype(int); era = np.asarray(er).copy()
edge = {}
for y in range(672, 949):                 # left edge of the erase follows the purple jersey edge row by row
    r_, g_, b_ = pa[y, 780:880].T
    pur = np.where((b_ > 95) & (b_ > g_ + 35) & (r_ > g_ + 5))[0]
    if len(pur): edge[y] = 780 + pur.max() + 2
ys = sorted(edge); ev = np.array([edge[y] for y in ys]); evs = np.array([np.median(ev[max(0, i - 10): i + 11]) for i in range(len(ev))]).astype(int)
for y, x0 in zip(ys, evs):
    seg = era[y, x0:880]; first = np.where(seg == 0)[0]
    if len(first): era[y, x0:x0 + first[0]] = 0          # close any strip between the jersey edge and the polygon
er = Image.fromarray(era).filter(ImageFilter.GaussianBlur(1.2))
cut.putalpha(Image.fromarray((al * keep * (np.asarray(er) / 255.)).astype(np.uint8)))
bb = cut.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox(); print('subject bbox', bb)
sub = cut.crop(bb)
c = ImageEnhance.Contrast(ImageEnhance.Color(sub.convert('RGB')).enhance(1.15)).enhance(1.1).convert('RGBA'); c.putalpha(sub.getchannel('A'))
px, py = (W - sub.width) // 2 + 10, 500
pl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); pl.paste(c, (px, py), c)
rim = Image.new('RGBA', (W, H), (190, 245, 255, 0)); ra = pl.getchannel('A').filter(ImageFilter.MaxFilter(9))
gap = Image.new('L', (W, H), 255); gap.paste(er.crop((bb[0], bb[1], bb[2], bb[3])), (px, py))
ra = Image.fromarray(np.minimum(np.asarray(ra), np.maximum(np.asarray(gap), np.asarray(pl.getchannel('A'))))); rim.putalpha(ra)
canvas.alpha_composite(glow(rim, 26, 1.3)); canvas.alpha_composite(rim); canvas.alpha_composite(pl)
# front part of the oval passes in front of his legs (the near home straight) -> he is running *in* the lap
front = lay.copy(); fm = Image.new('L', (W, H), 0); ImageDraw.Draw(fm).rectangle([0, oy + int(ov.height * .62), W, H], fill=255)
legs = pl.getchannel('A').point(lambda v: 255 if v > 0 else 0)
fa = np.minimum(np.asarray(front.getchannel('A')), np.asarray(fm)); fa = np.where(np.asarray(legs) > 0, (fa * .0).astype(np.uint8), fa)
# (keep him fully in front: legs stay visible; only add a soft speed streak behind)
streak = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(streak)
for i, col in enumerate([CY_, VI_, GO_]):
    y = py + int(sub.height * (.38 + .12 * i)); sd.rectangle([0, y, px + 60, y + 10], fill=col + (150,))
streak = streak.filter(ImageFilter.GaussianBlur(5))
canvas = Image.alpha_composite(canvas, Image.new('RGBA', (W, H)))  # no-op keeps type
under = Image.new('RGBA', (W, H)); under.alpha_composite(streak)
canvas2 = canvas.copy(); canvas2.alpha_composite(pl)   # (speed streaks dropped: cleaner)
canvas = canvas2
# ---- grade + grain + vignette
out = np.asarray(canvas.convert('RGB')).astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W]; rr = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H * .55) / (H / 2)) ** 2)
out *= np.clip(1 - .45 * np.clip(rr - .6, 0, 1) ** 1.4, 0, 1)[..., None]
out += np.random.default_rng(3).normal(0, 5, out.shape[:2])[..., None]
img = Image.fromarray(out.clip(0, 255).astype(np.uint8))
img.save('../../exports/thumbnails/indoor200_thumb.jpg', quality=95)
img.crop((0, 240, 1080, 1680)).save('../../exports/thumbnails/indoor200_thumb_3x4.jpg', quality=95)
print('ok')
