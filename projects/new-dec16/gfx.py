"""FUTURE-style cards for the Norbuck Park porta-potty story (1080x960). Facts: Dallas Parks (Norbuck, 100.9 acres,
est. 1929) and Lake Highlands Advocate (named for Northwest Highway + Buckner). Usage: python3 gfx.py -> gfx/*.mp4"""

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


def norbuck(im, d, t):
    header(im, d, t, '// THE COURSE  ·  EAST DALLAS, TX', 'NORBUCK PARK', src='SOURCES: DALLAS PARKS · LAKE HIGHLANDS ADVOCATE')
    u = ease((t - .5) / .6)
    x0, y0 = 540, 330
    d.ellipse([x0 - 60, y0 - 60, x0 + 60, y0 + 60], outline=fade(CY, u), width=5)
    d.ellipse([x0 - 18, y0 - 18, x0 + 18, y0 + 18], fill=fade(RED, u))
    rr = 60 + int(80 * ((t * .8) % 1)); a = 1 - ((t * .8) % 1)
    d.ellipse([x0 - rr, y0 - rr, x0 + rr, y0 + rr], outline=fade(CY, u * a), width=2)
    rows = [('NAMED FOR', 'NORthwest Hwy + BUCKner Blvd'.upper()), ('ESTABLISHED', '1929'), ('SIZE', '100.9 ACRES')]
    for i, (a_, b) in enumerate(rows):
        uu = ease((t - 1.2 - i * .5) / .4)
        if uu <= 0: continue
        y = 480 + i * 110; x = 90 + int(50 * (1 - uu))
        d.rectangle([x, y, x + 5, y + 76], fill=CY if i else GOLD)
        text(d, (x + 26, y + 4), a_, F('mono', 26), fill=fade(GREY, uu))
        text(d, (x + 26, y + 30), b, fit(b, 'blk', 46, W - x - 160), fill=fade(WH, uu))

def meet(im, d, t):
    header(im, d, t, '// THE MEET  ·  DALLAS-FORT WORTH', 'WHO WAS THERE', src='')
    for i, s in enumerate(['SOUTHLAKE CARROLL', 'DESOTO', 'DALLAS ROOSEVELT']):
        u = ease((t - .6 - i * .6) / .45)
        if u <= 0: continue
        y = 260 + i * 150; x = 110 + int(60 * (1 - u))
        d.rectangle([x, y + 10, x + 8, y + 90], fill=GOLD if i == 2 else CY)
        glow_text(im, (x + 40, y), s, fit(s, 'blk', 80, W - x - 160), fade(WH, u), r=10)
    if t > 2.6:
        u = ease((t - 2.6) / .5)
        text(d, (540, 760), '+ THE REST OF DFW', F('orb', 36), fill=fade(GREY, u), anchor='mm')

if __name__ == '__main__':
    import sys
    cards = dict(norbuck=(norbuck, 8.9), meet=(meet, 9.6))
    for k in (sys.argv[1:] or cards):
        fn, dur = cards[k]; render(k, dur, fn)
