# Cover in the owner's reference style: the yellow school bus he hid behind as the big sharp hero (Commons photo, cut out,
# downscaled only), an exhausted 400 runner in a thick school-bus-yellow ring, bold curved arrow, blurred track backdrop
# with a giant faded "400" behind. No headline text.
import sys, math, numpy as np, scipy.ndimage as ndi
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
W, H = 1080, 1440
F = '/home/user/Erin-Brown-/editor/assets/fonts/'
YEL = (255, 196, 20); WHITE = (255, 255, 255); NAVY = (10, 14, 30)
def punch(im, c=1.12, s=1.15, b=1.04, sh=1.1):
    return ImageEnhance.Sharpness(ImageEnhance.Brightness(ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(c)).enhance(s)).enhance(b)).enhance(sh)
run = Image.open('../raw/ph/lactic.jpg').convert('RGB')
k = H / run.height; bgp = run.resize((round(run.width * k), H), Image.LANCZOS); x0 = int(bgp.width * 0.30)
bg = bgp.crop((x0, 0, x0 + W, H)).filter(ImageFilter.GaussianBlur(34))
canvas = Image.blend(bg, Image.new('RGB', (W, H), NAVY), 0.62)
glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse([100, 600, 1100, 1400], fill=120)
canvas.paste((120, 90, 10), (0, 0), glow.filter(ImageFilter.GaussianBlur(170)))
f = ImageFont.truetype(F + 'Anton-Regular.ttf', 640)
S = Image.new('L', (W, H), 0); ImageDraw.Draw(S).text((W * 0.52, H * 0.50), '400', font=f, fill=255, anchor='mm')
canvas.paste(YEL, (0, 0), S.filter(ImageFilter.GaussianBlur(5)).point(lambda v: int(v * 0.30)))
vg = Image.new('L', (W, H), 0); dv = ImageDraw.Draw(vg)
for i in range(70): dv.rectangle([i * 5, i * 5, W - i * 5, H - i * 5], outline=int(170 * (1 - i / 70)))
canvas.paste((0, 0, 0), (0, 0), vg.filter(ImageFilter.GaussianBlur(50)))
# hero: the bus
im = Image.open('../raw/ph/bus_windsor.jpg').convert('RGB'); m = np.array(Image.open('bus_mask.png').convert('L'))
lab, n = ndi.label(m > 100); best = max(range(1, n + 1), key=lambda i: (lab == i).sum())
mm = Image.fromarray(np.where(lab == best, m, 0).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.0))
bb = mm.getbbox(); im = im.crop(bb); mm = mm.crop(bb)
s = 1260 / im.width; hero = punch(im).resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); mm = mm.resize(hero.size, Image.LANCZOS)
hx, hy = W - hero.width + 150, H - hero.height - 90
sh = Image.new('L', (W, H), 0); sh.paste(mm, (hx + 18, hy + 26)); canvas.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * 0.7)))
rim = Image.new('L', (W, H), 0); rim.paste(mm, (hx, hy)); rim = rim.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(12))
canvas.paste((255, 230, 150), (0, 0), rim.point(lambda v: int(v * 0.35)))
canvas.paste(hero, (hx, hy), mm)
PB = (900, 1165, 995, 1222); canvas.paste(canvas.crop(PB).filter(ImageFilter.GaussianBlur(9)), PB[:2])
# ring: exhausted 400 runner (native pixels, downscaled)
R = 235
tc = punch(run.crop((1250, 250, 2350, 1350)), sh=1.05).resize((2 * R, 2 * R), Image.LANCZOS)
cx, cy = 300, 320
gl = Image.new('L', (W, H), 0); ImageDraw.Draw(gl).ellipse([cx - R - 40, cy - R - 40, cx + R + 40, cy + R + 40], fill=200)
canvas.paste((0, 0, 0), (0, 0), gl.filter(ImageFilter.GaussianBlur(26)))
d = ImageDraw.Draw(canvas); d.ellipse([cx - R - 22, cy - R - 22, cx + R + 22, cy + R + 22], fill=YEL)
cm = Image.new('L', (2 * R, 2 * R), 0); ImageDraw.Draw(cm).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255)
canvas.paste(tc, (cx - R, cy - R), cm)
def arrow(p0, p1, p2, w=40, col=YEL):
    pts = [((1-u)**2*p0[0]+2*(1-u)*u*p1[0]+u*u*p2[0], (1-u)**2*p0[1]+2*(1-u)*u*p1[1]+u*u*p2[1]) for u in [i/60 for i in range(61)]]
    a = Image.new('RGBA', (W, H), (0, 0, 0, 0)); da = ImageDraw.Draw(a)
    ang = math.atan2(pts[-1][1]-pts[-5][1], pts[-1][0]-pts[-5][0]); L = 96
    for r, c in ((w//2 + 9, (10, 10, 14, 255)), (w//2, col + (255,))):
        for i in range(len(pts) - 1):
            for k in range(5):
                x = pts[i][0] + (pts[i+1][0]-pts[i][0])*k/5; y = pts[i][1] + (pts[i+1][1]-pts[i][1])*k/5
                da.ellipse([x-r, y-r, x+r, y+r], fill=c)
        e = 14 if r > w//2 else 0
        tip = (p2[0] + math.cos(ang)*(52+e), p2[1] + math.sin(ang)*(52+e))
        da.polygon([tip, (p2[0]+math.cos(ang+2.35)*(L+e), p2[1]+math.sin(ang+2.35)*(L+e)), (p2[0]+math.cos(ang-2.35)*(L+e), p2[1]+math.sin(ang-2.35)*(L+e))], fill=c)
    sd = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd.paste((0, 0, 0, 150), (0, 0), a.split()[3]); sd = sd.filter(ImageFilter.GaussianBlur(14))
    canvas.paste(sd, (8, 12), sd); canvas.paste(a, (0, 0), a)
AR = [float(v) for v in sys.argv[1:7]] if len(sys.argv) > 6 else [560, 330, 800, 380, 780, 640]
arrow((AR[0], AR[1]), (AR[2], AR[3]), (AR[4], AR[5]))
out = '../../../exports/thumbnails/hid_behind_bus_thumb'
canvas.save(out + '_3x4.jpg', quality=95)
full = Image.new('RGB', (W, 1920))
top = canvas.crop((0, 0, W, 6)).resize((W, 240), Image.BILINEAR).filter(ImageFilter.GaussianBlur(30))
bot = canvas.crop((0, H - 6, W, H)).resize((W, 240), Image.BILINEAR).filter(ImageFilter.GaussianBlur(30))
full.paste(top, (0, 0)); full.paste(bot, (0, 1680)); full.paste(canvas, (0, 240))
full.save(out + '.jpg', quality=95)
