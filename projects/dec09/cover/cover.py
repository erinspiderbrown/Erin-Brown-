# Cover: Trevor Curry Jr (Batten's official meet photo, Dec 4 2026) cut out big, the "TOP 7 ALL-TIME" 4x4 graphic in a
# Batten-blue ring, curved arrow, blurred indoor-track backdrop in Batten navy with a giant faded "3:26" behind.
import math, numpy as np, scipy.ndimage as ndi
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
W, H = 1080, 1440
F = '/home/user/Erin-Brown-/editor/assets/fonts/'
BLU = (78, 170, 214); NAVY = (12, 24, 58)
def punch(im, c=1.10, s=1.12, b=1.03, sh=1.08):
    return ImageEnhance.Sharpness(ImageEnhance.Brightness(ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(c)).enhance(s)).enhance(b)).enhance(sh)
src = Image.open('curry_story.jpg').convert('RGB')
k = H / src.height; bgp = src.resize((round(src.width * k), H), Image.LANCZOS); x0 = int(bgp.width * 0.33)
bg = bgp.crop((x0, 0, x0 + W, H)).filter(ImageFilter.GaussianBlur(30))
canvas = Image.blend(bg, Image.new('RGB', (W, H), NAVY), 0.6)
glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse([60, 500, 1100, 1300], fill=140)
canvas.paste((40, 110, 170), (0, 0), glow.filter(ImageFilter.GaussianBlur(170)))
f = ImageFont.truetype(F + 'Anton-Regular.ttf', 560)
S = Image.new('L', (W, H), 0); ImageDraw.Draw(S).text((W * 0.5, H * 0.60), '3:26', font=f, fill=255, anchor='mm')
canvas.paste(BLU, (0, 0), S.filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(v * 0.34)))
vg = Image.new('L', (W, H), 0); dv = ImageDraw.Draw(vg)
for i in range(70): dv.rectangle([i * 5, i * 5, W - i * 5, H - i * 5], outline=int(170 * (1 - i / 70)))
canvas.paste((0, 0, 0), (0, 0), vg.filter(ImageFilter.GaussianBlur(50)))
# hero: Curry (native pixels, no enlarging)
X0, Y0 = 530, 130
im = src.crop((X0, Y0, 1610, 800)); m = np.array(Image.open('curry_mask.png').convert('L'))
yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]; ax, ay = xx + X0, yy + Y0
P = Image.new('L', (m.shape[1], m.shape[0]), 0)
ImageDraw.Draw(P).polygon([(x - X0, y - Y0) for x, y in [(1380, 500), (1490, 506), (1545, 470), (1585, 452), (1592, 482), (1560, 540), (1510, 602), (1440, 602), (1380, 565)]], fill=1)
keep = np.array(P) > 0
m[(ax > 1380) & ~keep] = 0; m[ax < 800] = 0
lab, n = ndi.label(m > 100); best = max(range(1, n + 1), key=lambda i: (lab == i).sum())
m = np.where(lab == best, m, 0)
mm = Image.fromarray(m.astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
bb = mm.getbbox(); bb = (800 - X0,) + bb[1:]; im = punch(im.crop(bb)); mm = mm.crop(bb)
hx, hy = 0, 760
sh = Image.new('L', (W, H), 0); sh.paste(mm, (hx + 16, hy + 24)); canvas.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.7)))
rim = Image.new('L', (W, H), 0); rim.paste(mm, (hx, hy)); rim = rim.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(12))
canvas.paste((170, 225, 255), (0, 0), rim.point(lambda v: int(v * 0.4)))
canvas.paste(im, (hx, hy), mm)
# ring: Batten's own "TOP 7 ALL-TIME" 4x4 graphic (downscaled)
R = 225
g = Image.open('../raw/ph/owner_2.jpg').convert('RGB')
tc = punch(g.crop((60, 0, 1160, 1100)), sh=1.0).resize((2 * R, 2 * R), Image.LANCZOS)
cx, cy = 300, 330
gl = Image.new('L', (W, H), 0); ImageDraw.Draw(gl).ellipse([cx - R - 40, cy - R - 40, cx + R + 40, cy + R + 40], fill=200)
canvas.paste((0, 0, 0), (0, 0), gl.filter(ImageFilter.GaussianBlur(26)))
d = ImageDraw.Draw(canvas); d.ellipse([cx - R - 22, cy - R - 22, cx + R + 22, cy + R + 22], fill=BLU)
cm = Image.new('L', (2 * R, 2 * R), 0); ImageDraw.Draw(cm).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255)
canvas.paste(tc, (cx - R, cy - R), cm)
def arrow(p0, p1, p2, w=40, col=BLU):
    pts = [((1-u)**2*p0[0]+2*(1-u)*u*p1[0]+u*u*p2[0], (1-u)**2*p0[1]+2*(1-u)*u*p1[1]+u*u*p2[1]) for u in [i/60 for i in range(61)]]
    a = Image.new('RGBA', (W, H), (0, 0, 0, 0)); da = ImageDraw.Draw(a)
    ang = math.atan2(pts[-1][1]-pts[-5][1], pts[-1][0]-pts[-5][0]); L = 96
    for r, c in ((w//2 + 9, (8, 12, 26, 255)), (w//2, col + (255,))):
        for i in range(len(pts) - 1):
            for kk in range(5):
                x = pts[i][0] + (pts[i+1][0]-pts[i][0])*kk/5; y = pts[i][1] + (pts[i+1][1]-pts[i][1])*kk/5
                da.ellipse([x-r, y-r, x+r, y+r], fill=c)
        e = 14 if r > w//2 else 0
        tip = (p2[0] + math.cos(ang)*(52+e), p2[1] + math.sin(ang)*(52+e))
        da.polygon([tip, (p2[0]+math.cos(ang+2.35)*(L+e), p2[1]+math.sin(ang+2.35)*(L+e)), (p2[0]+math.cos(ang-2.35)*(L+e), p2[1]+math.sin(ang-2.35)*(L+e))], fill=c)
    sd = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd.paste((0, 0, 0, 150), (0, 0), a.split()[3]); sd = sd.filter(ImageFilter.GaussianBlur(14))
    canvas.paste(sd, (8, 12), sd); canvas.paste(a, (0, 0), a)
arrow((570, 300), (800, 330), (640, 700))
out = '../../../exports/thumbnails/batten_4x4_thumb'
canvas.save(out + '_3x4.jpg', quality=95)
full = Image.new('RGB', (W, 1920))
top = canvas.crop((0, 0, W, 6)).resize((W, 240), Image.BILINEAR).filter(ImageFilter.GaussianBlur(30))
bot = canvas.crop((0, H - 6, W, H)).resize((W, 240), Image.BILINEAR).filter(ImageFilter.GaussianBlur(30))
full.paste(top, (0, 0)); full.paste(bot, (0, 1680)); full.paste(canvas, (0, 240))
full.save(out + '.jpg', quality=95)
