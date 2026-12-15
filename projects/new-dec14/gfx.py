"""FUTURE-style fact cards for the Lee Fryer video (1080x960, 30 fps). Checked facts only (see research.md):
BBC, Yorkshire Post/PA (CPS), ParalympicsGB profile, British Wheelchair Basketball. Charges are allegations: he denies them.
The word is censored as R*PE on screen. Usage: python3 gfx.py -> gfx/*.mp4"""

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


def fade(c, u): return tuple(int(v * clamp(u)) for v in c)

# ---------------------------------------------------------------- who he is ("a guy named Lee Fryer")
def profile(im, d, t):
    header(im, d, t, '// ATHLETE FILE  ·  PARALYMPICSGB', 'LEE FRYER', src='SOURCES: PARALYMPICSGB · BBC')
    rows = [('SPORT', 'WHEELCHAIR BASKETBALL · GB'), ('FROM', 'PONTEFRACT, WEST YORKSHIRE'), ('BORN', '23 MARCH 2000 (AGE 26)'),
            ('CLASS', '4.0')]
    for i, (a, b) in enumerate(rows):
        u = ease((t - .5 - i * .3) / .4)
        if u <= 0: continue
        y = 230 + i * 86; x = 70 + int(50 * (1 - u))
        d.rectangle([x, y, x + 5, y + 56], fill=CY)
        text(d, (x + 26, y + 12), a, F('mono', 28), fill=fade(GREY, u))
        text(d, (x + 190, y + 6), b, fit(b, 'xb', 40, W - x - 260), fill=fade(WH, u))
    if t > 2.0:
        u = ease((t - 2.0) / .5)
        glow_text(im, (540, 640), 'PARIS 2024 PARALYMPICS', F('orb', 40), fade(CY, u), anchor='mm', r=8)
        glow_text(im, (540, 730), 'SILVER MEDAL', F('blk', 84), fade(GOLD, u), anchor='mm', r=14)
        text(d, (540, 810), 'FINAL: USA 73 – 69 GB', F('mono', 30), fill=fade(GREY, u), anchor='mm')

# ---------------------------------------------------------------- the charges ("charged with 11 counts")
def charges(im, d, t):
    header(im, d, t, '// CHARGED, NOT CONVICTED  ·  HE DENIES THEM', 'THE CHARGES', src='SOURCES: BBC · CPS VIA PA')
    u = ease((t - .4) / 1.2)
    glow_text(im, (70, 200), f'{int(round(17 * u))}', F('blk', 150), GOLD, r=16)
    text(d, (300, 236), 'CHARGES IN TOTAL', F('orb', 34), fill=fade(WH, u))
    text(d, (300, 290), 'ONE COMPLAINANT', F('mono', 28), fill=fade(GREY, u))
    if t > 1.4:
        uu = ease((t - 1.4) / .4)
        d.rounded_rectangle([70, 390, W - 70, 470], radius=10, fill=fade(RED, uu))
        text(d, (540, 430), '11 COUNTS OF R*PE', F('blk', 50), fill=WH, anchor='mm')
    rest = ['VOYEURISM', 'INTENTIONAL STRANGULATION', 'CONTROLLING / COERCIVE BEHAVIOUR', 'ASSAULT (ACTUAL BODILY HARM)',
            'POSSESSION OF A CLASS A DRUG', 'PERVERTING THE COURSE OF JUSTICE']
    for i, s in enumerate(rest):
        uu = ease((t - 2.0 - i * .25) / .35)
        if uu <= 0: continue
        y = 500 + i * 56
        text(d, (90 + int(40 * (1 - uu)), y), '+ 1  ' + s, F('mono', 30), fill=fade(WH, uu))

# ---------------------------------------------------------------- where/when ("all throughout Europe")
def where(im, d, t):
    header(im, d, t, '// WHERE THE OFFENCES ARE ALLEGED', 'THREE COUNTRIES', src='SOURCES: BBC · INDEPENDENT')
    for i, s in enumerate(['ENGLAND', 'SPAIN', 'SOUTH AFRICA']):
        u = ease((t - .6 - i * .5) / .45)
        if u <= 0: continue
        y = 250 + i * 130; x = 110 + int(60 * (1 - u))
        d.ellipse([x, y + 18, x + 34, y + 52], outline=CY, width=4); d.ellipse([x + 11, y + 29, x + 23, y + 41], fill=CY)
        glow_text(im, (x + 70, y), s, F('blk', 72), fade(WH, u), r=10)
    if t > 2.4:
        u = ease((t - 2.4) / .5)
        text(d, (540, 700), 'ALLEGED BETWEEN', F('mono', 30), fill=fade(GREY, u), anchor='mm')
        glow_text(im, (540, 770), 'MAY 2021 – MAY 2026', F('blk', 66), fade(GOLD, u), anchor='mm', r=12)

# ---------------------------------------------------------------- court ("going to hell for this")
def court(im, d, t):
    header(im, d, t, '// LEEDS CROWN COURT  ·  19 NOV 2026', 'IN COURT', src='SOURCES: CPS VIA PA · BBC')
    rows = [('PLEA', 'NOT GUILTY', '16 CHARGES · NO PLEA ON VOYEURISM'), ('STATUS', 'IN CUSTODY', 'REMANDED'),
            ('GB TEAM', 'REMOVED', 'SUSPENDED BY BWB, JULY 2026')]
    for i, (a, b, c) in enumerate(rows):
        u = ease((t - .5 - i * .45) / .4)
        if u <= 0: continue
        y = 220 + i * 140; x = 70 + int(50 * (1 - u))
        d.rectangle([x, y, x + 6, y + 110], fill=CY if i else GOLD)
        text(d, (x + 30, y + 4), a, F('mono', 28), fill=fade(GREY, u))
        glow_text(im, (x + 30, y + 36), b, F('blk', 58), fade(WH, u), r=8)
        text(d, (x + 200, y + 6), '·  ' + c, F('mono', 24), fill=fade(GREY, u))
    if t > 2.2:
        u = ease((t - 2.2) / .5)
        text(d, (540, 690), 'TRIAL STARTS', F('mono', 30), fill=fade(GREY, u), anchor='mm')
        glow_text(im, (540, 765), '22 MARCH 2027', F('blk', 76), fade(GOLD, u), anchor='mm', r=14)

if __name__ == '__main__':
    import sys
    cards = dict(profile=(profile, 4.6), charges=(charges, 6.2), where=(where, 5.6), court=(court, 5.2))
    for k in (sys.argv[1:] or cards):
        fn, dur = cards[k]; render(k, dur, fn)
