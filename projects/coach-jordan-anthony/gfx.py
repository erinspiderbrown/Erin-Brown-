"""Animated FUTURE-style data cards for the coach / Jordan Anthony follow-up (Dec 15, 2026), built from the Dec 12 cards (1080x960, 30 fps).
Every number is checked: World Athletics profile of J Johnson (id 14734953) and the owner's World Athletics screenshots
of Jordan Anthony (results 2025/2026, H2H vs Bromell). Usage: python3 gfx.py  -> gfx/*.mp4
"""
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

def ja2026(im, d, t):
    header(im, d, t, '// JORDAN ANTHONY  ·  2026 INDOOR SEASON', 'WORLD INDOOR CHAMPION')
    u = ease((t - .6) / 1.4)
    v = 7.00 - (7.00 - 6.41) * u
    glow_text(im, (W // 2, 420), f'{v:.2f}', F('blk', 230), GOLD, anchor='mm', r=22)
    if t > 1.6:
        text(d, (W // 2, 560), '60 M  ·  TORUŃ, 20 MAR 2026  ·  WORLD LEAD', F('mono', 30), fill=GREY, anchor='mm')
    rows = [('USATF INDOORS · 1 MAR', '6.45', '1ST'), ('WORLD INDOORS · 20 MAR', '6.41', '1ST')]
    for i, (a, b, c) in enumerate(rows):
        uu = ease((t - 2.4 - i * .4) / .4)
        if uu <= 0: continue
        y = 640 + i * 90; x = 120 + int(50 * (1 - uu))
        d.rectangle([x, y, W - 120, y + 70], outline=(40, 90, 120), width=2)
        text(d, (x + 24, y + 20), a, F('mono', 28), fill=GREY)
        text(d, (W - 300, y + 8), b, F('blk', 48), fill=WH)
        text(d, (W - 180, y + 20), c, F('orb', 28), fill=CY)

H2H = [('CLEMSON · 10 FEB 2023', '6.68', '6.42', False), ('TYSON · 13 FEB 2026', '6.43', '6.53', True),
       ('USATF INDOORS · 1 MAR 2026', '6.45', '6.47', True), ('WORLD INDOORS · 20 MAR 2026', '6.41', '6.45', True)]
def h2h(im, d, t):
    header(im, d, t, '// HEAD TO HEAD  ·  60 METRES', 'ANTHONY vs BROMELL')
    text(d, (640, 222), 'ANTHONY', F('orb', 26), fill=CY, anchor='mm'); text(d, (850, 222), 'BROMELL', F('orb', 26), fill=VI, anchor='mm')
    for i, (m, a, b, w) in enumerate(H2H):
        u = ease((t - .5 - i * .55) / .4)
        if u <= 0: continue
        y = 262 + i * 100; x = 90 + int(60 * (1 - u))
        d.rectangle([x, y, W - 90, y + 80], fill=(10, 22, 34), outline=(40, 90, 120) if w else (90, 40, 50), width=2)
        text(d, (x + 22, y + 26), m, F('mono', 24), fill=GREY)
        text(d, (640, y + 40), a, F('blk', 46), fill=GOLD if w else WH, anchor='mm')
        text(d, (850, y + 40), b, F('blk', 46), fill=WH if w else GOLD, anchor='mm')
        text(d, (W - 110, y + 40), 'W' if w else 'L', F('orb', 34), fill=CY if w else RED, anchor='rm')
    if t > 3.2:
        u = ease((t - 3.2) / .6)
        glow_text(im, (540, 770 + int(30 * (1 - u))), '3 – 1', F('blk', 120), tuple(int(c * u) for c in GOLD), anchor='mm', r=20)
        text(d, (540, 862), 'ANTHONY LEADS THE SERIES', F('mono', 26), fill=tuple(int(c * u) for c in WH), anchor='mm')

def usatf(im, d, t):
    header(im, d, t, '// USATF INDOOR CHAMPIONSHIPS  ·  1 MAR 2026', '60 M FINAL', src='SOURCE: WORLD ATHLETICS / USATF')
    rows = [('1', 'JORDAN ANTHONY', '6.45', CY), ('2', 'TRAYVON BROMELL', '6.47', WH), ('', 'NOAH LYLES', '6.51', WH)]
    for i, (p, n, v, c) in enumerate(rows):
        u = ease((t - .5 - i * .5) / .4)
        if u <= 0: continue
        y = 260 + i * 150; x = 90 + int(60 * (1 - u))
        d.rectangle([x, y, W - 90, y + 120], fill=(10, 22, 34), outline=(40, 90, 120) if i == 0 else (40, 55, 75), width=3 if i == 0 else 2)
        if p: text(d, (x + 40, y + 60), p, F('orb', 54), fill=c, anchor='lm')
        text(d, (x + 130, y + 60), n, fit(n, 'blk', 46, 520), fill=c, anchor='lm')
        text(d, (W - 120, y + 60), v, F('blk', 60), fill=GOLD if i == 0 else WH, anchor='rm')
    if t > 2.4:
        u = ease((t - 2.4) / .5)
        glow_text(im, (540, 790), 'ANTHONY BEAT LYLES', F('orb', 50), tuple(int(c * u) for c in CY), anchor='mm', r=12)

# ---------------------------------------------------------------- every 60 m 2025-26; the 6.4x runs light up
RUNS = [('25', 6.57), ('25', 6.57), ('25', 6.60), ('25', 6.54), ('25', 6.47), ('25', 6.49),
        ('26', 6.57), ('26', 6.64), ('26', 6.51), ('26', 6.43), ('26', 6.51), ('26', 6.45), ('26', 6.54), ('26', 6.43), ('26', 6.41)]
def sixfour(im, d, t):
    header(im, d, t, '// JORDAN ANTHONY  ·  EVERY 60 M, 2025–2026', '6.4-SOMETHING, AGAIN AND AGAIN')
    x0, x1, y0, y1 = 120, W - 90, 260, 740
    def Y(v): return y1 - (6.70 - v) / (6.70 - 6.35) * (y1 - y0)
    for v in (6.40, 6.50, 6.60, 6.70):
        d.line([(x0, Y(v)), (x1, Y(v))], fill=(26, 48, 66)); text(d, (x0 - 14, Y(v)), f'{v:.2f}', F('mono', 22), fill=GREY, anchor='rm')
    d.rectangle([x0, Y(6.40), x1, Y(6.50)], fill=(12, 34, 44))
    n = len(RUNS); sx = (x1 - x0 - 40) / (n - 1)
    pts = [(x0 + 20 + i * sx, Y(v)) for i, (_, v) in enumerate(RUNS)]
    k = clamp((t - .4) / 1.8) * (n - 1)
    for i in range(n - 1):
        if k <= i: break
        f = min(1, k - i); a, b = pts[i], pts[i + 1]
        d.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=(60, 110, 140), width=3)
    sub = [i for i, (_, v) in enumerate(RUNS) if v < 6.50]
    for i, p in enumerate(pts):
        if k + .01 < i: break
        d.ellipse([p[0] - 7, p[1] - 7, p[0] + 7, p[1] + 7], fill=WH)
    sep = x0 + 20 + 5.5 * sx
    d.line([(sep, y0 - 20), (sep, y1 + 10)], fill=(60, 80, 110), width=2)
    text(d, ((x0 + sep) / 2, y1 + 36), '2025', F('orb', 28), fill=GREY, anchor='mm')
    text(d, ((sep + x1) / 2, y1 + 36), '2026', F('orb', 28), fill=GREY, anchor='mm')
    for c, i in enumerate(sub):
        t0 = 2.3 + c * .28
        if t < t0: continue
        u = ease((t - t0) / .3); p = pts[i]; r = 8 + 20 * (1 - u) + 4
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], outline=GOLD, width=4)
        text(d, (p[0], p[1] + (36 if c == 1 else -34)), f'{RUNS[i][1]:.2f}', F('blk', 30), fill=GOLD, anchor='mm')
    if t > 2.3 + len(sub) * .28 + .2:
        u = ease((t - 2.3 - len(sub) * .28 - .2) / .4)
        glow_text(im, (540, 850), f'{len(sub)} RACES UNDER 6.50', F('orb', 44), tuple(int(c * u) for c in GOLD), anchor='mm', r=10)

# ---------------------------------------------------------------- Tyson Invitational 6.43
def tyson(im, d, t):
    header(im, d, t, '// TYSON INVITATIONAL  ·  FAYETTEVILLE, ARKANSAS', 'BEFORE USATF INDOORS')
    u = ease((t - .5) / 1.2)
    v = 7.00 - (7.00 - 6.43) * u
    glow_text(im, (W // 2, 430), f'{v:.2f}', F('blk', 230), GOLD, anchor='mm', r=22)
    if t > 1.5:
        a = ease((t - 1.5) / .4)
        text(d, (W // 2, 575), 'JORDAN ANTHONY  ·  60 M  ·  13 FEB 2026', F('mono', 32), fill=tuple(int(c * a) for c in WH), anchor='mm')
    if t > 2.4:
        a = ease((t - 2.4) / .4)
        text(d, (W // 2, 660), 'USATF INDOORS: 1 MAR 2026  (16 DAYS LATER)', F('mono', 28), fill=tuple(int(c * a) for c in GREY), anchor='mm')

# ---------------------------------------------------------------- J Johnson Jr's latest 60 m (owner's MileSplit screenshot)
def milesplit(im, d, t):
    header(im, d, t, '// NYC PARKS MEET  ·  60 M  ·  DEC 2026', 'HIS LATEST 60 M', src='SOURCE: MILESPLIT (NYC PARKS RESULTS)')
    rows = [('1', 'NOAH GRANT', 'WAGNER · SO', '6.77'), ('2', 'J JOHNSON JR', 'JJJ BRAND', '6.83'), ('3', 'DOMINIC INZERILLA', 'MOLLOY · SO', '6.91')]
    for i, (p, n, s, v) in enumerate(rows):
        u = ease((t - .5 - i * .45) / .4)
        if u <= 0: continue
        hi = i == 1
        y = 250 + i * 150; x = 90 + int(60 * (1 - u))
        d.rectangle([x, y, W - 90, y + 124], fill=(30, 14, 20) if hi else (10, 22, 34), outline=RED if hi else (40, 55, 75), width=3 if hi else 2)
        text(d, (x + 40, y + 62), p, F('orb', 54), fill=RED if hi else GREY, anchor='lm')
        text(d, (x + 130, y + 44), n, fit(n, 'blk', 44, 520), fill=WH, anchor='lm')
        text(d, (x + 132, y + 92), s, F('mono', 24), fill=GREY, anchor='lm')
        text(d, (W - 120, y + 62), v, F('blk', 60), fill=GOLD if hi else WH, anchor='rm')
    if t > 2.6:
        u = ease((t - 2.6) / .5)
        glow_text(im, (540, 800), '2ND PLACE: 6.83', F('orb', 50), tuple(int(c * u) for c in RED), anchor='mm', r=12)

# ---------------------------------------------------------------- the matchup as it stands
def matchup(im, d, t):
    header(im, d, t, '// THE 60 M MATCHUP  ·  LATEST RESULTS', 'THE GAP', src='SOURCES: WORLD ATHLETICS · MILESPLIT')
    ua = ease((t - .3) / .5)
    for x, nm, col in ((270, ('JORDAN', 'ANTHONY'), CY), (810, ('J JOHNSON', 'JR'), RED)):
        dx = int(80 * (1 - ua)) * (-1 if x < 540 else 1)
        glow_text(im, (x + dx, 250), nm[0], F('orb', 42), col, anchor='mm', r=8)
        glow_text(im, (x + dx, 302), nm[1], F('orb', 42), col, anchor='mm', r=8)
    if t > .7: glow_text(im, (540, 276), 'VS', F('blk', 60), WH, anchor='mm', r=10)
    rows = [('LATEST 60 M', '6.41', '6.83'), ('WHERE', 'WORLD INDOORS', 'NYC PARKS MEET'), ('RESULT', 'GOLD', '2ND')]
    for i, (lab, a, b) in enumerate(rows):
        u = ease((t - 1.2 - i * .5) / .45)
        if u <= 0: continue
        y = 400 + i * 120
        d.line([(110, y - 16), (W - 110, y - 16)], fill=(30, 60, 80), width=1)
        text(d, (540, y + 34), lab, F('mono', 24), fill=GREY, anchor='mm')
        if i == 0:
            text(d, (270, y + 34), a, F('blk', 72), fill=tuple(int(c * u) for c in GOLD), anchor='mm')
            text(d, (810, y + 34), b, F('blk', 72), fill=tuple(int(c * u) for c in WH), anchor='mm')
        else:
            text(d, (270, y + 34), a, fit(a, 'orb', 30, 300), fill=tuple(int(c * u) for c in WH), anchor='mm')
            text(d, (810, y + 34), b, fit(b, 'orb', 30, 300), fill=tuple(int(c * u) for c in WH), anchor='mm')
    if t > 3.2:
        u = ease((t - 3.2) / .5)
        glow_text(im, (540, 830), 'GAP: 0.42 SECONDS', F('orb', 44), tuple(int(c * u) for c in RED), anchor='mm', r=10)

if __name__ == '__main__':
    import sys, json
    durs = json.load(open('work/gfx_durs.json')) if os.path.exists('work/gfx_durs.json') else {}
    jobs = {'pollbg': lambda im, d, t: None, 'ja2026': ja2026, 'h2h': h2h, 'usatf': usatf, 'sixfour': sixfour, 'tyson': tyson, 'milesplit': milesplit, 'matchup': matchup}
    for k in (sys.argv[1:] or jobs):
        render(k, durs.get(k, 8.0), jobs[k])
