# Cover in the owner's reference style: big sharp hero (Allyson Felix, Front Office Sports press photo 1500x1000,
# cut out, downscaled only), Noah Lyles in a thick gold ring (CITIUS MAG press photo), bold curved arrow,
# heavily blurred money-green backdrop with a giant gold "$" behind. No headline text. Nothing enlarged.
import numpy as np, scipy.ndimage as ndi, math
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
W, H = 1080, 1440
F = '/home/user/Erin-Brown-/editor/assets/fonts/'
GREEN = (6, 52, 30); GOLD = (255, 200, 61); WHITE = (255, 255, 255)
def punch(im, c=1.12, s=1.18, b=1.04, sh=1.15):
    return ImageEnhance.Sharpness(ImageEnhance.Brightness(ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(c)).enhance(s)).enhance(b)).enhance(sh)
bgp = Image.open('raw/ph/lyles_rm.jpg').convert('RGB')
k = H / bgp.height; bgp = bgp.resize((round(bgp.width * k), H), Image.LANCZOS); x0 = (bgp.width - W) // 2
bg = bgp.crop((x0, 0, x0 + W, H)).filter(ImageFilter.GaussianBlur(34))
canvas = Image.blend(bg, Image.new('RGB', (W, H), GREEN), 0.72)
glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse([200, 300, 1000, 1200], fill=110)
canvas.paste((40, 150, 80), (0, 0), glow.filter(ImageFilter.GaussianBlur(160)))
f = ImageFont.truetype(F + 'Anton-Regular.ttf', 1300)
S = Image.new('L', (W, H), 0); ImageDraw.Draw(S).text((W * 0.66, H * 0.50), '$', font=f, fill=255, anchor='mm')
canvas.paste(GOLD, (0, 0), S.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.55)))
vg = Image.new('L', (W, H), 0); dv = ImageDraw.Draw(vg)
for i in range(70): dv.rectangle([i * 5, i * 5, W - i * 5, H - i * 5], outline=int(160 * (1 - i / 70)))
canvas.paste((0, 10, 5), (0, 0), vg.filter(ImageFilter.GaussianBlur(50)))
# hero: Felix
im = Image.open('raw/ph/felix_fos.jpg').convert('RGB'); m = np.array(Image.open('cover/felix_fos_mask.png').convert('L'))
lab, n = ndi.label(m > 60); best = max(range(1, n + 1), key=lambda i: (lab == i).sum())
mm = Image.fromarray(np.where(lab == best, m, 0).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
hero = punch(im, c=1.18, s=1.0, b=1.06, sh=1.1)
s = 0.94; hero = hero.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); mm = mm.resize(hero.size, Image.LANCZOS)
hx, hy = -95, H - hero.height + 4
sh = Image.new('L', (W, H), 0); sh.paste(mm, (hx + 18, hy + 22)); canvas.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.65)))
rim = Image.new('L', (W, H), 0); rim.paste(mm, (hx, hy)); rim = rim.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(10))
canvas.paste((255, 225, 150), (0, 0), rim.point(lambda v: int(v * 0.45)))
canvas.paste(hero, (hx, hy), mm)
# circle: Lyles
t = Image.open('raw/ph/lyles_citius.jpg').convert('RGB'); R = 205
tc = punch(t.crop((1470, 210, 2050, 790)), sh=1.05).resize((2 * R, 2 * R), Image.LANCZOS)
cx, cy = 285, 300
d = ImageDraw.Draw(canvas)
gl = Image.new('L', (W, H), 0); ImageDraw.Draw(gl).ellipse([cx - R - 40, cy - R - 40, cx + R + 40, cy + R + 40], fill=200)
canvas.paste((0, 0, 0), (0, 0), gl.filter(ImageFilter.GaussianBlur(26)))
d.ellipse([cx - R - 22, cy - R - 22, cx + R + 22, cy + R + 22], fill=GOLD)
cm = Image.new('L', (2 * R, 2 * R), 0); ImageDraw.Draw(cm).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255)
canvas.paste(tc, (cx - R, cy - R), cm)
def arrow(p0, p1, p2, w=40, col=GOLD):
    pts = [((1-u)**2*p0[0]+2*(1-u)*u*p1[0]+u*u*p2[0], (1-u)**2*p0[1]+2*(1-u)*u*p1[1]+u*u*p2[1]) for u in [i/60 for i in range(61)]]
    a = Image.new('RGBA', (W, H), (0, 0, 0, 0)); da = ImageDraw.Draw(a)
    ang = math.atan2(pts[-1][1]-pts[-5][1], pts[-1][0]-pts[-5][0]); L = 96
    for r, c in ((w//2 + 9, (10, 20, 10, 255)), (w//2, col + (255,))):
        for i in range(len(pts) - 1):
            for k in range(5):
                x = pts[i][0] + (pts[i+1][0]-pts[i][0])*k/5; y = pts[i][1] + (pts[i+1][1]-pts[i][1])*k/5
                da.ellipse([x-r, y-r, x+r, y+r], fill=c)
        e = 14 if r > w//2 else 0
        tip = (p2[0] + math.cos(ang)*(52+e), p2[1] + math.sin(ang)*(52+e))
        da.polygon([tip, (p2[0]+math.cos(ang+2.35)*(L+e), p2[1]+math.sin(ang+2.35)*(L+e)), (p2[0]+math.cos(ang-2.35)*(L+e), p2[1]+math.sin(ang-2.35)*(L+e))], fill=c)
    sd = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd.paste((0, 0, 0, 150), (0, 0), a.split()[3]); sd = sd.filter(ImageFilter.GaussianBlur(14))
    canvas.paste(sd, (8, 12), sd); canvas.paste(a, (0, 0), a)
import sys
AR = [float(v) for v in sys.argv[1:7]] if len(sys.argv) > 6 else [500, 340, 720, 330, 670, 475]
arrow((AR[0], AR[1]), (AR[2], AR[3]), (AR[4], AR[5]))
canvas.save('../../exports/thumbnails/afford_to_run_thumb_3x4.jpg', quality=95)
full = Image.new('RGB', (W, 1920))
top = canvas.crop((0, 0, W, 6)).resize((W, 240), Image.BILINEAR).filter(ImageFilter.GaussianBlur(30))
bot = canvas.crop((0, H - 6, W, H)).resize((W, 240), Image.BILINEAR).filter(ImageFilter.GaussianBlur(30))
full.paste(top, (0, 0)); full.paste(bot, (0, 1680)); full.paste(canvas, (0, 240))
full.save('../../exports/thumbnails/afford_to_run_thumb.jpg', quality=95)
