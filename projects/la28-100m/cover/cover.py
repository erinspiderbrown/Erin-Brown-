# LA28 women's 100m cover. Hero: Julien Alfred (Zurich Diamond League 2026, Commons CC BY-SA 4.0) cut out big;
# ring: Sha'Carri Richardson (Commons CC BY 2.0) in a pink ring with a curved arrow; backdrop: the LA Memorial Coliseum (Commons CC BY 4.0), the LA28 track venue, replacing the Paris 2024 women's 100 m
# final (Commons CC BY-SA 2.0) blurred + darkened with a giant faded "LA28" mark. LA28 pink/cyan palette, almost no text.
# Outputs: 3:4 (1080x1440), 9:16 upload cover (1080x1920, 3:4 + edge fades) and a 16:9 YouTube thumbnail (1920x1080).
import math, os, numpy as np, scipy.ndimage as ndi
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F = '/home/user/Erin-Brown-/editor/assets/fonts/'
PINK = (255, 46, 136); CYAN = (0, 214, 255); NAVY = (8, 10, 30)
OUT = '../../../exports/thumbnails/la28_womens_100m_thumb'


def punch(im, c=1.08, s=1.12, b=1.03, sh=1.05):
    return ImageEnhance.Sharpness(ImageEnhance.Brightness(ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(c)).enhance(s)).enhance(b)).enhance(sh)


HERO = Image.open('alfred_zurich26.jpg').convert('RGB'); HM = np.array(Image.open('alfred_mask.png').convert('L'))
lab, n = ndi.label(HM > 100); best = max(range(1, n + 1), key=lambda i: (lab == i).sum()); HM = np.where(lab == best, HM, 0)
HMI = Image.fromarray(HM.astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
BB = HMI.getbbox(); HERO = punch(HERO.crop(BB)); HMI = HMI.crop(BB)
BG = Image.open('coliseum.jpg').convert('RGB')
RING = 'richardson.jpg' if os.path.exists('richardson.jpg') else None
RING_BOX = tuple(map(int, open('richardson_box.txt').read().split())) if os.path.exists('richardson_box.txt') else None


def cover_bg(W, H, fx=0.5, fy=0.45):
    k = max(W / BG.width, H / BG.height) * 1.15
    b = BG.resize((round(BG.width * k), round(BG.height * k)), Image.LANCZOS)
    x0 = int((b.width - W) * fx); y0 = int((b.height - H) * fy)
    return b.crop((x0, y0, x0 + W, y0 + H)).filter(ImageFilter.GaussianBlur(max(W, H) / 260))


def build(W, H, hero_h, hero_x, mark_xy, mark_size, ring_c, ring_r, arrow_pts, tag_xy, tag_size):
    c = Image.blend(punch(cover_bg(W, H), c=1.1, s=1.2), Image.new('RGB', (W, H), NAVY), 0.45)
    for col, box, a in ((PINK, (W * .35, H * .05, W * 1.1, H * .95), 80), (CYAN, (-W * .2, H * .45, W * .45, H * 1.2), 90)):
        g = Image.new('L', (W, H), 0); ImageDraw.Draw(g).ellipse(box, fill=a); c.paste(col, (0, 0), g.filter(ImageFilter.GaussianBlur(max(W, H) / 7)))
    # giant LA28 mark behind the athlete (gradient pink -> cyan, faded)
    f = ImageFont.truetype(F + 'Anton-Regular.ttf', mark_size)
    M = Image.new('L', (W, H), 0); ImageDraw.Draw(M).text(mark_xy, 'LA28', font=f, fill=255, anchor='mm')
    grad = Image.linear_gradient('L').rotate(90).resize((W, H)); gcol = Image.composite(Image.new('RGB', (W, H), PINK), Image.new('RGB', (W, H), CYAN), grad)
    c.paste(gcol, (0, 0), M.filter(ImageFilter.GaussianBlur(2)).point(lambda v: int(v * .55)))
    st = M.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(3)); c.paste((255, 255, 255), (0, 0), st.point(lambda v: int(v * .22)))
    # vignette
    vg = Image.new('L', (W, H), 0); dv = ImageDraw.Draw(vg)
    for i in range(60): dv.rectangle([i * W / 120, i * H / 120, W - i * W / 120, H - i * H / 120], outline=int(170 * (1 - i / 60)))
    c.paste((0, 0, 0), (0, 0), vg.filter(ImageFilter.GaussianBlur(max(W, H) / 25)))
    # hero (downscale only)
    s = hero_h / HERO.height; assert s <= 1
    im = HERO.resize((round(HERO.width * s), round(HERO.height * s)), Image.LANCZOS); mm = HMI.resize(im.size, Image.LANCZOS)
    hx, hy = int(hero_x - im.width / 2), H - im.height
    sh = Image.new('L', (W, H), 0); sh.paste(mm, (hx + 18, hy + 26)); c.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * .7)))
    rim = Image.new('L', (W, H), 0); rim.paste(mm, (hx, hy)); rim = rim.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(14))
    c.paste((255, 170, 215), (0, 0), rim.point(lambda v: int(v * .45)))
    c.paste(im, (hx, hy), mm)
    d = ImageDraw.Draw(c)
    if RING:
        cx, cy = ring_c; R = ring_r
        g = Image.open(RING).convert('RGB'); x0, y0, x1, y1 = RING_BOX
        tc = punch(g.crop((x0, y0, x1, y1)), sh=1.0).resize((2 * R, 2 * R), Image.LANCZOS)
        gl = Image.new('L', (W, H), 0); ImageDraw.Draw(gl).ellipse([cx - R - 50, cy - R - 50, cx + R + 50, cy + R + 50], fill=210)
        c.paste((0, 0, 0), (0, 0), gl.filter(ImageFilter.GaussianBlur(28)))
        gp = Image.new('L', (W, H), 0); ImageDraw.Draw(gp).ellipse([cx - R - 30, cy - R - 30, cx + R + 30, cy + R + 30], fill=180)
        c.paste(PINK, (0, 0), gp.filter(ImageFilter.GaussianBlur(22)))
        d.ellipse([cx - R - 24, cy - R - 24, cx + R + 24, cy + R + 24], fill=PINK)
        cm = Image.new('L', (2 * R, 2 * R), 0); ImageDraw.Draw(cm).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255)
        c.paste(tc, (cx - R, cy - R), cm)
        arrow(c, *arrow_pts, w=max(30, W // 30))
    # one small integrated tag
    ft = ImageFont.truetype(F + 'Montserrat-Black.ttf', tag_size); txt = '3 ROUNDS · 1 DAY'
    tw = d.textlength(txt, font=ft); x, y = tag_xy; pad = tag_size * .45
    sl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sl)
    sk = tag_size * .35
    ds.polygon([(x - pad + sk, y - pad), (x + tw + pad + sk, y - pad), (x + tw + pad - sk, y + tag_size * 1.1 + pad), (x - pad - sk, y + tag_size * 1.1 + pad)], fill=PINK + (255,))
    sd = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd.paste((0, 0, 0, 160), (0, 0), sl.split()[3]); sd = sd.filter(ImageFilter.GaussianBlur(12))
    c.paste(sd, (8, 12), sd); c.paste(sl, (0, 0), sl)
    d = ImageDraw.Draw(c); d.text((x, y), txt, font=ft, fill='white')
    # light grain
    rng = np.random.default_rng(3); a = np.asarray(c).astype(np.int16) + rng.normal(0, 4, (H, W, 1)).astype(np.int16)
    return Image.fromarray(np.clip(a, 0, 255).astype('uint8'))


def arrow(canvas, p0, p1, p2, w=40, col=PINK):
    W, H = canvas.size
    pts = [((1-u)**2*p0[0]+2*(1-u)*u*p1[0]+u*u*p2[0], (1-u)**2*p0[1]+2*(1-u)*u*p1[1]+u*u*p2[1]) for u in [i/60 for i in range(61)]]
    a = Image.new('RGBA', (W, H), (0, 0, 0, 0)); da = ImageDraw.Draw(a)
    ang = math.atan2(pts[-1][1]-pts[-5][1], pts[-1][0]-pts[-5][0]); L = w * 2.4
    for r, cc in ((w//2 + 9, (255, 255, 255, 255)), (w//2, col + (255,))):
        for i in range(len(pts) - 1):
            for kk in range(5):
                x = pts[i][0] + (pts[i+1][0]-pts[i][0])*kk/5; y = pts[i][1] + (pts[i+1][1]-pts[i][1])*kk/5
                da.ellipse([x-r, y-r, x+r, y+r], fill=cc)
        e = 14 if r > w//2 else 0
        tip = (p2[0] + math.cos(ang)*(w*1.3+e), p2[1] + math.sin(ang)*(w*1.3+e))
        da.polygon([tip, (p2[0]+math.cos(ang+2.35)*(L+e), p2[1]+math.sin(ang+2.35)*(L+e)), (p2[0]+math.cos(ang-2.35)*(L+e), p2[1]+math.sin(ang-2.35)*(L+e))], fill=cc)
    sd = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd.paste((0, 0, 0, 150), (0, 0), a.split()[3]); sd = sd.filter(ImageFilter.GaussianBlur(14))
    canvas.paste(sd, (8, 12), sd); canvas.paste(a, (0, 0), a)


W, H = 1080, 1440
c34 = build(W, H, hero_h=1250, hero_x=640, mark_xy=(W * .5, H * .30), mark_size=600, ring_c=(245, 300), ring_r=190,
            arrow_pts=((250, 560), (260, 700), (380, 760)), tag_xy=(70, 1310), tag_size=54)
c34.save(OUT + '_3x4.jpg', quality=95)
full = Image.new('RGB', (W, 1920))
full.paste(c34.crop((0, 0, W, 6)).resize((W, 240), Image.BILINEAR).filter(ImageFilter.GaussianBlur(30)), (0, 0))
full.paste(c34.crop((0, H - 6, W, H)).resize((W, 240), Image.BILINEAR).filter(ImageFilter.GaussianBlur(30)), (0, 1680))
full.paste(c34, (0, 240)); full.save(OUT + '.jpg', quality=95)
W, H = 1920, 1080
yt = build(W, H, hero_h=1060, hero_x=1330, mark_xy=(W * .47, H * .47), mark_size=640, ring_c=(400, 420), ring_r=220,
           arrow_pts=((560, 680), (760, 800), (980, 660)), tag_xy=(150, 900), tag_size=64)
yt.save(OUT + '_youtube_16x9.jpg', quality=95)
print('ok', RING)
