"""Animated FUTURE-style data cards for the Camryn Dailey 7.09 video (Dec 21, 2026), 1080x960, 30 fps.
Checked numbers only: 7.09 (DyeStat: national record in her first high school meet; the clip the owner sent: "US #1 time of 7.09 AND
sets a high school national record"), 7.27 (MileSplit: won Nike Indoor Nationals 60 m, Mar 2026, as an 8th grader), World U20
indoor record 7.07 (Ewa Swoboda, Torun, 12 Feb 2016, World Athletics), 2026 World Indoors final (World Athletics: Dosso 7.00,
Sears 7.03, Alfred 7.03). The owner's own marks (45 / 20.7 / 7.06) are as he states them.  usage: python3 gfx.py -> gfx/*.mp4"""
import os, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FD = '/home/user/Erin-Brown-/editor/assets/fonts'
W, H, FPS = 1080, 960, 30
CY, VI, WH, RED, GOLD, GREY = (61, 242, 255), (122, 92, 255), (255, 255, 255), (255, 70, 85), (255, 214, 80), (150, 170, 190)
_f = {}
def F(name, size):
    k = (name, size)
    if k not in _f:
        p = {'orb': 'Orbitron.ttf', 'mono': 'IBMPlexMono-Medium.ttf', 'blk': 'Montserrat-Black.ttf', 'xb': 'Montserrat-ExtraBold.ttf'}[name]
        f = ImageFont.truetype(os.path.join(FD, p), size)
        if name == 'orb':
            try: f.set_variation_by_axes([900])
            except Exception: pass
        _f[k] = f
    return _f[k]

def ease(u): u = min(max(u, 0), 1); return 1 - (1 - u) ** 3
def clamp(u): return min(max(u, 0), 1)

def bg(t):
    a = np.zeros((H, W, 3), np.float32)
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    a[..., 0] = 4 + 10 * y; a[..., 1] = 8 + 14 * y; a[..., 2] = 18 + 26 * y
    g = np.exp(-((x - .5) ** 2 / .18 + (y - .35) ** 2 / .12)) * 22
    a[..., 1] += g * .6; a[..., 2] += g
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    off = int(t * 12) % 60
    for gx in range(-60 + off, W, 60): d.line([(gx, 0), (gx, H)], fill=(14, 26, 42))
    for gy in range(0, H, 60): d.line([(0, gy), (W, gy)], fill=(14, 26, 42))
    sy = int((t * 260) % (H + 200)) - 100           # slow scan sweep
    d.rectangle([0, sy, W, sy + 2], fill=(30, 70, 95))
    return im

def brackets(d, a=1.0):
    c = tuple(int(v * a) for v in CY); L = 46
    for (x, y, sx, sy) in [(28, 28, 1, 1), (W - 28, 28, -1, 1), (28, H - 28, 1, -1), (W - 28, H - 28, -1, -1)]:
        d.line([(x, y), (x + sx * L, y)], fill=c, width=3); d.line([(x, y), (x, y + sy * L)], fill=c, width=3)

def text(d, xy, s, f, fill=WH, anchor='la', stroke=0, sfill=(0, 0, 0)):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill)

def glow_text(im, xy, s, f, fill, anchor='la', r=14):
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).text(xy, s, font=f, fill=fill + (255,), anchor=anchor)
    gl = lay.filter(ImageFilter.GaussianBlur(r)); im.paste(gl, (0, 0), gl); im.paste(lay, (0, 0), lay)

def fit(s, name, size, maxw):
    while size > 10 and F(name, size).getlength(s) > maxw: size -= 2
    return F(name, size)

def header(im, d, t, kicker, title, src='SOURCE: WORLD ATHLETICS'):
    u = ease(t / .5)
    text(d, (70, 70), kicker, F('mono', 26), fill=tuple(int(c * u) for c in CY))
    x = int(-40 * (1 - u)) + 70
    glow_text(im, (x, 104), title, fit(title, 'orb', 54, W - 140), WH, r=10)
    d.line([(70, 182), (70 + int((W - 140) * ease(t / .8)), 182)], fill=CY, width=2)
    text(d, (W - 70, H - 64), src, F('mono', 20), fill=GREY, anchor='ra')

TOP = set()
def render(name, dur, draw):
    os.makedirs('gfx', exist_ok=True)
    out = f'gfx/{name}.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                          '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        t = i / FPS; im = bg(t); d = ImageDraw.Draw(im); brackets(d, ease(t / .4)); draw(im, d, t)
        if name in TOP:   # top-half card: shrink so the captions (lower part of the top half) sit below the content
            small = im.resize((int(W * .8), int(H * .8)), Image.LANCZOS); im = bg(t); im.paste(small, ((W - small.width) // 2, 0))
        p.stdin.write(im.convert('RGB').tobytes())
    p.stdin.close(); p.wait(); print('wrote', out)

def prog(im, d, t):
    header(im, d, t, '// CAMRYN DAILEY  ·  60 METRES', '9 MONTHS LATER', src='SOURCE: MILESPLIT / DYESTAT')
    rows = [('8TH GRADE', 'NIKE INDOOR NATIONALS · MAR 2026', 7.27, WH), ('9TH GRADE', 'FIRST HIGH SCHOOL MEET · DEC 2026', 7.09, GOLD)]
    for i, (g, m, v, c) in enumerate(rows):
        t0 = .5 + i * 1.3
        u = ease((t - t0) / .45)
        if u <= 0: continue
        y = 250 + i * 230; x = 90 + int(60 * (1 - u))
        d.rectangle([x, y, W - 90, y + 190], fill=(10, 22, 34), outline=(40, 90, 120) if i else (40, 55, 75), width=3 if i else 2)
        text(d, (x + 36, y + 34), g, F('orb', 36), fill=CY)
        text(d, (x + 36, y + 96), m, fit(m, 'mono', 26, 560), fill=GREY)
        cnt = 7.60 - (7.60 - v) * ease((t - t0) / 1.0)
        (glow_text(im, (W - 130, y + 95), f'{cnt:.2f}', F('blk', 110), c, anchor='rm', r=16) if i else
         text(d, (W - 130, y + 95), f'{cnt:.2f}', F('blk', 110), fill=c, anchor='rm'))
    if t > 3.2:
        u = ease((t - 3.2) / .5)
        glow_text(im, (540, 790), '0.18 FASTER', F('orb', 56), tuple(int(c * u) for c in CY), anchor='mm', r=12)
        text(d, (540, 850), 'HIGH SCHOOL NATIONAL RECORD', F('mono', 26), fill=tuple(int(c * u) for c in WH), anchor='mm')

def me(im, d, t):
    header(im, d, t, '// MY MARKS  ·  WHEN I FIRST RAN 45 / 20.7', 'ME vs A 9TH GRADER', src='MY TIMES, AS I RAN THEM')
    rows = [('400 M', '45'), ('200 M', '20.7'), ('60 M', '7.06')]
    for i, (e, v) in enumerate(rows):
        u = ease((t - .4 - i * .45) / .4)
        if u <= 0: continue
        y = 230 + i * 92; x = 120 + int(50 * (1 - u))
        d.line([(x, y + 80), (W - 120, y + 80)], fill=(30, 60, 80), width=1)
        text(d, (x + 10, y + 40), e, F('orb', 34), fill=GREY, anchor='lm')
        text(d, (W - 130, y + 40), v, F('blk', 64), fill=WH, anchor='rm')
    if t > 2.0:
        u = ease((t - 2.0) / .5)
        for j, (nm, v, c) in enumerate([('ME', '7.06', WH), ('DAILEY', '7.09', GOLD)]):
            cx = 300 + j * 480
            text(d, (cx, 560), nm, F('orb', 34), fill=tuple(int(k * u) for k in CY), anchor='mm')
            glow_text(im, (cx, 650), v, F('blk', 110), tuple(int(k * u) for k in c), anchor='mm', r=14)
        text(d, (540, 650), 'VS', F('orb', 40), fill=tuple(int(k * u) for k in GREY), anchor='mm')
    if t > 3.0:
        u = ease((t - 3.0) / .5)
        glow_text(im, (540, 800), 'GAP: 0.03 SECONDS', F('orb', 48), tuple(int(c * u) for c in RED), anchor='mm', r=10)

def u20(im, d, t):
    header(im, d, t, '// WORLD U20 INDOOR RECORD  ·  60 M WOMEN', 'HOW CLOSE IS SHE?', src='SOURCE: WORLD ATHLETICS')
    rows = [('WORLD U20 RECORD', 'EWA SWOBODA · 2016', 7.07, CY), ('CAMRYN DAILEY', '9TH GRADE · DEC 2026', 7.09, GOLD)]
    for i, (n, s, v, c) in enumerate(rows):
        u = ease((t - .5 - i * .9) / .45)
        if u <= 0: continue
        y = 250 + i * 210; x = 90 + int(60 * (1 - u))
        d.rectangle([x, y, W - 90, y + 170], fill=(10, 22, 34), outline=(40, 90, 120), width=2)
        text(d, (x + 36, y + 50), n, fit(n, 'blk', 46, 520), fill=WH, anchor='lm')
        text(d, (x + 36, y + 115), s, F('mono', 26), fill=GREY, anchor='lm')
        glow_text(im, (W - 130, y + 85), f'{v:.2f}', F('blk', 100), c, anchor='rm', r=14)
    if t > 2.4:
        u = ease((t - 2.4) / .5)
        glow_text(im, (540, 760), '0.02 AWAY', F('orb', 64), tuple(int(c * u) for c in RED), anchor='mm', r=12)
        text(d, (540, 830), 'AND SHE IS ONLY IN 9TH GRADE', F('mono', 26), fill=tuple(int(c * u) for c in WH), anchor='mm')

def worlds(im, d, t):
    header(im, d, t, '// WORLD INDOORS 2026  ·  60 M WOMEN FINAL', 'THE WORLD vs A 9TH GRADER', src='SOURCE: WORLD ATHLETICS')
    rows = [('1  ZAYNAB DOSSO', 7.00, WH), ('2  JACIOUS SEARS', 7.03, WH), ('3  JULIEN ALFRED', 7.03, CY), ('CAMRYN DAILEY (HS)', 7.09, GOLD)]
    x0, x1 = 110, W - 110
    for i, (n, v, c) in enumerate(rows):
        t0 = .5 + i * .45; u = ease((t - t0) / .8)
        if u <= 0: continue
        y = 240 + i * 130
        text(d, (x0, y), n, fit(n, 'blk', 38, 520), fill=c)
        full = (x1 - x0) * (1 - (v - 6.90) / 0.40)
        d.rectangle([x0, y + 56, x0 + int(full * u), y + 92], fill=c if i == 3 else (40, 110, 150) if i != 2 else CY)
        text(d, (x1, y + 4), f'{v:.2f}', F('blk', 46), fill=c, anchor='ra')
    if t > 2.8:
        u = ease((t - 2.8) / .5)
        glow_text(im, (540, 800), '0.06 OFF THE BRONZE', F('orb', 50), tuple(int(c * u) for c in GOLD), anchor='mm', r=10)

if __name__ == '__main__':
    import sys, json
    durs = json.load(open('work/gfx_durs.json')) if os.path.exists('work/gfx_durs.json') else {}
    jobs = {'pollbg': lambda im, d, t: None, 'prog': prog, 'me': me, 'u20': u20, 'worlds': worlds}
    for k in (sys.argv[1:] or jobs):
        render(k, durs.get(k, 8.0), jobs[k])
