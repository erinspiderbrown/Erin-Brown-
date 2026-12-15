"""Animated FUTURE-style data cards for the Jordan Anthony vs J Johnson video (1080x960, 30 fps).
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

TOP = {'jprofile', 'ja2026', 'usatf'}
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

# ---------------------------------------------------------------- J JOHNSON profile (top half while the coach says "70%")
def jprofile(im, d, t):
    header(im, d, t, '// ATHLETE FILE  ·  WORLD ATHLETICS ID 14734953', 'J JOHNSON')
    if t > .5:
        u = ease((t - .5) / .4)
        text(d, (70, 214), 'FIRST NAME ON FILE:', F('mono', 30), fill=tuple(int(c * u) for c in GREY))
        glow_text(im, (430, 196), '"J"', F('blk', 64), GOLD, r=12)
        text(d, (560, 214), 'THE LETTER.', F('mono', 30), fill=tuple(int(c * u) for c in GOLD))
        text(d, (70, 268), 'USA  ·  BORN 20 NOV 1999', F('mono', 28), fill=tuple(int(c * u) for c in GREY))
    rows = [('60 M', '6.74', '9 FEB 2018 · CLEMSON (INDOOR)'), ('55 M', '6.36', '14 JAN 2017 · LYNCHBURG'), ('200 M', '21.53', '12 MAR 2017 · NEW YORK (INDOOR)')]
    text(d, (70, 336), 'PERSONAL BESTS', F('orb', 26), fill=CY)
    for i, (ev, v, sub) in enumerate(rows):
        u = ease((t - 1.2 - i * .45) / .45)
        if u <= 0: continue
        y = 384 + i * 132; x = 70 + int(60 * (1 - u))
        d.rectangle([x, y, x + 6, y + 104], fill=CY if i == 0 else VI)
        text(d, (x + 30, y + 4), ev, F('mono', 32), fill=GREY)
        glow_text(im, (x + 30, y + 38), v, F('blk', 66), GOLD if i == 0 else WH, r=10)
        text(d, (x + 330, y + 58), sub, F('mono', 26), fill=GREY)
    if t > 3.4:
        u = ease((t - 3.4) / .5)
        yrs = int(round(8 * u))
        glow_text(im, (70, 790), f'60 M PB IS {yrs} YEARS OLD', F('orb', 40), RED, r=10)

# ---------------------------------------------------------------- Jordan Anthony 2026 (top half while coach says "peak year")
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

# ---------------------------------------------------------------- tale of the tape (bottom, "JJ Johnson beating Jordan Anthony")
def tape(im, d, t):
    header(im, d, t, '// THE MATCHUP  ·  60 METRES', 'TALE OF THE TAPE')
    ua = ease((t - .4) / .5)
    glow_text(im, (270 - int(80 * (1 - ua)), 250), 'JORDAN', F('orb', 44), CY, anchor='mm', r=8)
    glow_text(im, (270 - int(80 * (1 - ua)), 304), 'ANTHONY', F('orb', 44), CY, anchor='mm', r=8)
    glow_text(im, (810 + int(80 * (1 - ua)), 250), 'J', F('orb', 44), RED, anchor='mm', r=8)
    glow_text(im, (810 + int(80 * (1 - ua)), 304), 'JOHNSON', F('orb', 44), RED, anchor='mm', r=8)
    if t > .7: glow_text(im, (540, 278), 'VS', F('blk', 60), WH, anchor='mm', r=10)
    rows = [('60 M BEST', '6.41', '6.74'), ('SET IN', '2026', '2018'), ('2026 WORLD INDOOR 60 M', 'GOLD', '—')]
    for i, (lab, a, b) in enumerate(rows):
        u = ease((t - 1.3 - i * .55) / .45)
        if u <= 0: continue
        y = 400 + i * 110
        if lab:
            d.line([(110, y - 16), (W - 110, y - 16)], fill=(30, 60, 80), width=1)
            text(d, (540, y + 34), lab, F('mono', 26), fill=GREY, anchor='mm')
        big = 'blk' if i < 2 else 'orb'
        sz = 64 if i < 2 else 34
        col_a = GOLD if i == 0 else WH
        text(d, (270, y + 34), a, F(big, sz), fill=tuple(int(c * u) for c in col_a), anchor='mm')
        text(d, (810, y + 34), b, F(big, sz), fill=tuple(int(c * u) for c in WH), anchor='mm')
    if t > 4.0:
        u = ease((t - 4.0) / .5)
        glow_text(im, (540, 830), 'GAP: 0.33 SECONDS', F('orb', 40), tuple(int(c * u) for c in RED), anchor='mm', r=10)

# ---------------------------------------------------------------- 2025-26 60 m times; highlight 6.64 then 6.51 on the voice
RUNS = [('25', 6.57), ('25', 6.57), ('25', 6.60), ('25', 6.54), ('25', 6.47), ('25', 6.49),
        ('26', 6.57), ('26', 6.64), ('26', 6.51), ('26', 6.43), ('26', 6.51), ('26', 6.45), ('26', 6.54), ('26', 6.43), ('26', 6.41)]
def seasons(im, d, t):
    header(im, d, t, '// JORDAN ANTHONY  ·  EVERY 60 M, 2025–2026', 'SLOWEST RACE: 6.64')
    x0, x1, y0, y1 = 120, W - 90, 260, 760          # 6.70 at y1 (bottom) -> 6.35 at y0
    def Y(v): return y1 - (6.70 - v) / (6.70 - 6.35) * (y1 - y0)
    for v in (6.40, 6.50, 6.60, 6.70):
        d.line([(x0, Y(v)), (x1, Y(v))], fill=(26, 48, 66)); text(d, (x0 - 14, Y(v)), f'{v:.2f}', F('mono', 22), fill=GREY, anchor='rm')
    n = len(RUNS); sx = (x1 - x0 - 40) / (n - 1)
    pts = [(x0 + 20 + i * sx, Y(v)) for i, (_, v) in enumerate(RUNS)]
    k = clamp((t - .4) / 2.2) * (n - 1)
    for i in range(n - 1):
        if k <= i: break
        f = min(1, k - i); a, b = pts[i], pts[i + 1]
        d.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=CY, width=4)
    for i, p in enumerate(pts):
        if k + .01 < i: break
        d.ellipse([p[0] - 8, p[1] - 8, p[0] + 8, p[1] + 8], fill=WH)
    sep = x0 + 20 + 5.5 * sx
    d.line([(sep, y0 - 20), (sep, y1 + 10)], fill=(60, 80, 110), width=2)
    text(d, ((x0 + sep) / 2, y1 + 36), '2025', F('orb', 28), fill=GREY, anchor='mm')
    text(d, ((sep + x1) / 2, y1 + 36), '2026', F('orb', 28), fill=GREY, anchor='mm')
    def hit(i, t0, col, lab, dy):
        if t < t0: return
        u = ease((t - t0) / .35); p = pts[i]; r = 10 + 22 * (1 - u) + 6
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], outline=col, width=4)
        glow_text(im, (p[0], p[1] + dy), lab, F('blk', 54), col, anchor='mm', r=10)
    hit(7, 3.0, RED, '6.64', 60)
    hit(8, 5.85, GOLD, '6.51', -66)
    if t > 6.4:
        text(d, (540, 850), '1 FEB 2026: 6.64   →   13 FEB 2026: 6.51', F('mono', 28), fill=WH, anchor='mm')

# ---------------------------------------------------------------- head to head vs Bromell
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

# ---------------------------------------------------------------- race sim: both at their best
def race(im, d, t):
    header(im, d, t, '// SIMULATION  ·  BOTH AT THEIR PERSONAL BEST', '60 M: 6.41 vs 6.74', src='TIMES: WORLD ATHLETICS · GAP ESTIMATED AT AVERAGE PACE')
    x0, x1 = 110, W - 110
    lanes = [('ANTHONY', 6.41, CY, 330), ('J JOHNSON', 6.74, RED, 520)]
    rt = max(0, t - 1.0)                                     # race clock (real time)
    for name, T, col, y in lanes:
        d.rectangle([x0, y - 70, x1, y + 70], fill=(10, 20, 32))
        for m in range(0, 61, 10):
            xx = x0 + (x1 - x0) * m / 60; d.line([(xx, y - 70), (xx, y + 70)], fill=(30, 50, 70))
        text(d, (x0 + 10, y - 62), name, F('orb', 26), fill=col)
        # constant-pace position (illustrative); finished runners stay at the line
        pos = min(1, rt / T); px = x0 + (x1 - x0) * pos
        d.rectangle([x0, y - 6, px, y + 6], fill=col)
        d.ellipse([px - 20, y - 20, px + 20, y + 20], fill=col)
        if rt >= T: text(d, (x1 - 10, y + 40), f'{T:.2f}', F('blk', 44), fill=WH, anchor='rm')
    text(d, (x1, 238), 'FINISH', F('mono', 22), fill=GREY, anchor='ra')
    clock = min(rt, 6.74)
    glow_text(im, (540, 690), f'{clock:.2f}', F('blk', 96), WH, anchor='mm', r=14)
    if rt > 6.41:   # freeze-frame gap when Anthony hits the line
        gap = 60 * (1 - 6.41 / 6.74)
        u = ease((rt - 6.41) / .4)
        xa = x0 + (x1 - x0) * (6.41 / 6.74)
        d.line([(xa, 520 - 40), (xa, 520 + 40)], fill=GOLD, width=4); d.line([(xa, 520 - 40), (x1, 520 - 40)], fill=GOLD, width=3)
        if t > 1.0 + 6.9:
            glow_text(im, (540, 800), f'≈{gap:.1f} M BEHIND   +0.33 S', F('blk', 50), tuple(int(c * u) for c in GOLD), anchor='mm', r=10)

# ---------------------------------------------------------------- USATF indoors 2026 (top half while coach says it)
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

if __name__ == '__main__':
    import sys
    jobs = {'jprofile': (9.9, jprofile), 'ja2026': (9.0, ja2026), 'tape': (9.2, tape), 'seasons': (8.4, seasons),
            'h2h': (11.2, h2h), 'race': (14.8, race), 'usatf': (5.7, usatf)}
    for k in (sys.argv[1:] or jobs):
        render(k, *jobs[k])
