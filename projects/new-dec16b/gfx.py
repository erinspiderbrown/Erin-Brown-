"""FUTURE-style cards for the Patrick Henner / Georgia story (1080x960). Facts: The Athletic (Dec 16, 2026) and UGA's
statement as reported by FOX 5 Atlanta; career dates per br/FACTS.md. Usage: python3 gfx.py [card ...] -> gfx/*.mp4"""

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



def rows(im, d, t, items, t0=.7, step=.55, y0=230, gap=118, big=46):
    for i, (k, v, c) in enumerate(items):
        u = ease((t - t0 - i * step) / .4)
        if u <= 0: continue
        y = y0 + i * gap; x = 90 + int(50 * (1 - u))
        d.rectangle([x, y, x + 6, y + 84], fill=fade(c, u))
        text(d, (x + 28, y + 2), k, F('mono', 26), fill=fade(GREY, u))
        text(d, (x + 28, y + 32), v, fit(v, 'blk', big, W - x - 150), fill=fade(WH, u))

def timeline(im, d, t):
    header(im, d, t, '// UNIVERSITY OF GEORGIA  ·  CROSS COUNTRY', 'THE TIMELINE', src='SOURCES: THE ATHLETIC (DEC 16, 2026) · UGA via FOX 5 ATLANTA')
    rows(im, d, t, [('2022', 'HENNER TAKES OVER UGA XC', CY), ('JUNE 2023', 'RUNNERS RAISE CONCERNS', RED),
                    ('DAYS LATER', 'HE RETIRES. NO ANNOUNCEMENT', GOLD), ('AFTER', 'COACHES PRIVATELY', CY),
                    ('DEC 16, 2026', 'THE ATHLETIC REPORTS IT', WH)], step=.9)

def uga(im, d, t):
    header(im, d, t, "// UGA'S RESPONSE  ·  DEC 16, 2026", 'WHAT UGA SAYS', src='SOURCE: UGA STATEMENT via FOX 5 ATLANTA')
    rows(im, d, t, [('CAMPUS POLICE', 'NO EVIDENCE OF CRIMINAL CONDUCT', CY), ('EQUAL OPPORTUNITY OFFICE', 'NO POLICY VIOLATION FOUND', CY),
                    ('2025 OUTSIDE LAW FIRM*', 'NO UGA, NCAA OR SEC VIOLATIONS', GOLD)], step=.8, gap=140, big=42)
    if t > 3.2:
        u = ease((t - 3.2) / .5)
        text(d, (90, 700), '*REVIEW OF CONCERNS "LARGELY UNRELATED"', F('mono', 24), fill=fade(GREY, u))
        text(d, (90, 732), ' TO HENNER\'S DEPARTURE, PER UGA', F('mono', 24), fill=fade(GREY, u))


def career(im, d, t):
    header(im, d, t, '// PATRICK HENNER  ·  COACHING CAREER', 'THE RESUME', src='SOURCES: GEORGETOWN · ARIZONA STATE · GEORGIA ATHLETICS')
    rows(im, d, t, [('1987-1999', 'JAMES MADISON', CY), ('1999-2015', 'GEORGETOWN', CY), ('~2017-2020', 'USC', CY),
                    ('2020-2022', 'ARIZONA STATE', CY), ('JUNE 2022', 'GEORGIA: HEAD XC COACH', GOLD)], t0=.5, step=.7, y0=220, gap=112)

CARDS = dict(career=(career, 10.0), timeline=(timeline, 9.0), uga=(uga, 9.0))
if __name__ == '__main__':
    import sys
    for k in (sys.argv[1:] or CARDS):
        fn, dur = CARDS[k]; render(k, dur, fn)
