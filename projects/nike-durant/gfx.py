"""FUTURE-style data / scenario cards for the Nike / Kevin Durant video (Dec 23, 2026), 1080x960, 30 fps.
Sources: CNBC (Dec 21: first signed 2007, lifetime deal 2023, 19 signature shoes), SI (Dec 21: $60M / 7 years in 2007, KD1 2008 ->
KD19 June 2026, FBL launches Apr 2027, citing ESPN: violated contract via investment in a league competing with EYBL), Yahoo Sports
(Dec 22: Spiro; LeBron expected to dissolve his FBL stake and keep Nike ties, per Shams Charania; 50-50 JV talks per Front Office
Sports), NBC Sports (Dec 21: Nike asked Durant to withdraw, he refused). usage: python3 gfx.py -> gfx/*.mp4"""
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

def lifetime(im, d, t):
    header(im, d, t, '// KEVIN DURANT x NIKE', 'FROM ROOKIE TO TERMINATED', src='SOURCE: CNBC / SPORTS ILLUSTRATED')
    pts = [(170, '2007', 'SIGNED AS A ROOKIE', '7 YRS · $60M', WH, .5), (540, '2023', 'LIFETIME DEAL', 'JOINING JORDAN & LEBRON', GOLD, 1.5),
           (910, 'DEC 21', 'TERMINATED', 'EFFECTIVE IMMEDIATELY', RED, 2.6)]
    y = 430; k = clamp((t - .5) / 2.2)
    d.line([(170, y), (170 + int(740 * k), y)], fill=(60, 110, 140), width=6)
    for x, yr, a, b, c, t0 in pts:
        u = ease((t - t0) / .4)
        if u <= 0: continue
        r = int(26 * u); d.ellipse([x - r, y - r, x + r, y + r], fill=c)
        glow_text(im, (x, y - 80), yr, F('blk', 64 if yr != 'DEC 21' else 56), c, anchor='mm', r=10)
        text(d, (x, y + 70), a, fit(a, 'orb', 28, 330), fill=c, anchor='mm')
        text(d, (x, y + 116), b, fit(b, 'mono', 22, 330), fill=GREY, anchor='mm')
    if t > 3.4:
        u = ease((t - 3.4) / .5)
        text(d, (540, 760), '"HE IS NO LONGER A NIKE ATHLETE"', F('orb', 34), fill=tuple(int(v * u) for v in WH), anchor='mm')
        text(d, (540, 812), '— NIKE STATEMENT', F('mono', 24), fill=tuple(int(v * u) for v in GREY), anchor='mm')

def shoes(im, d, t):
    header(im, d, t, '// THE KD LINE', 'KD1 (2008) TO KD19 (2026)', src='SOURCE: CNBC / SPORTS ILLUSTRATED')
    k = clamp((t - .4) / 2.2); n = int(round(1 + 18 * k))
    glow_text(im, (540, 380), f'{n}', F('blk', 220), GOLD, anchor='mm', r=20)
    text(d, (540, 520), 'SIGNATURE SHOES WITH NIKE', F('orb', 34), fill=WH, anchor='mm')
    for i in range(19):
        x = 95 + i * 47; on = i < n
        d.rounded_rectangle([x, 600, x + 36, 640], 8, fill=GOLD if on else (24, 40, 58))
    text(d, (95, 670), 'KD1', F('mono', 22), fill=GREY); text(d, (985, 670), 'KD19', F('mono', 22), fill=GREY, anchor='ra')
    if t > 2.9:
        u = ease((t - 2.9) / .5)
        glow_text(im, (540, 790), 'FIRST NIKE DEAL: 2007, $60M', F('orb', 40), tuple(int(c * u) for c in CY), anchor='mm', r=10)

STEPS = [('KD INVESTS', 'FUTURES BASKETBALL LEAGUE · U18 · APR 2027', CY), ('IT COMPETES', "WITH NIKE'S OWN EYBL CIRCUIT", VI),
         ('NIKE: WITHDRAW', 'GET OUT OF THE FBL', GOLD), ('KD: NO', 'HE REFUSED', WH), ('TERMINATED', 'DEC 21, 2026 · EFFECTIVE IMMEDIATELY', RED)]
SCN = {'scen1': [1.6, 5.0, None, None, None], 'scen2': [-1, -1, 0.3, 1.6, 4.2]}
def scenario(im, d, t, key='scen1'):
    SCN_T = [x if x is not None else 1e9 for x in SCN[key]]
    header(im, d, t, '// HOW IT HAPPENED', 'KD vs NIKE: THE CHAIN', src='SOURCE: NBC SPORTS / SI (ESPN) / CNBC')
    for i, ((a, b, c), t0) in enumerate(zip(STEPS, SCN_T)):
        u = 1.0 if t0 < 0 else ease((t - t0) / .45)
        y = 228 + i * 128
        if i and t > t0 - .3:
            k = clamp((t - t0 + .3) / .3); d.line([(150, y - 58), (150, y - 58 + int(40 * k))], fill=(60, 110, 140), width=4)
        if u <= 0:
            d.ellipse([132, y + 16, 168, y + 52], outline=(30, 55, 75), width=3); continue
        d.ellipse([132, y + 16, 168, y + 52], fill=c)
        x = 210 + int(40 * (1 - u))
        d.rounded_rectangle([x, y, W - 90, y + 96], 12, fill=(10, 22, 34), outline=c if i == 4 else (40, 90, 120), width=3 if i == 4 else 2)
        (glow_text(im, (x + 28, y + 34), a, F('orb', 40), c, anchor='lm', r=10) if i == 4 else text(d, (x + 28, y + 34), a, F('orb', 36), fill=c, anchor='lm'))
        text(d, (x + 28, y + 72), b, fit(b, 'mono', 24, 720), fill=GREY, anchor='lm')

def paths(im, d, t):
    header(im, d, t, '// SAME LEAGUE, TWO ENDINGS', 'KD vs LEBRON', src='SOURCE: SI (ESPN) / YAHOO (SHAMS CHARANIA)')
    for j, (nm, c) in enumerate([('DURANT', CY), ('LEBRON', GOLD)]):
        u = ease((t - .3) / .4); text(d, (420 + j * 400, 236), nm, F('orb', 40), fill=tuple(int(v * u) for v in c), anchor='mm')
    rows = [('INVESTED IN FBL', 'YES', 'YES'), ('NIKE SAID', 'DROP IT', 'DROP IT'), ('RESPONSE', 'REFUSED', 'EXPECTED TO|DISSOLVE STAKE'),
            ('RESULT', 'TERMINATED', 'KEEPS NIKE|(REPORTED)')]
    for i, (lab, a, b) in enumerate(rows):
        u = ease((t - .8 - i * .75) / .45)
        if u <= 0: continue
        y = 290 + i * 135
        d.line([(80, y), (W - 80, y)], fill=(30, 60, 80), width=1)
        text(d, (90, y + 66), lab, F('mono', 24), fill=GREY, anchor='lm')
        for j, v in enumerate((a, b)):
            cx = 420 + j * 400; col = RED if v == 'TERMINATED' else GOLD if v.startswith('KEEPS') else WH
            ls = v.split('|')
            for k, ln in enumerate(ls):
                yy = y + 66 + (k - (len(ls) - 1) / 2) * 40
                text(d, (cx, yy), ln, fit(ln, 'blk', 40 if len(ls) == 1 else 32, 360), fill=tuple(int(c * u) for c in col), anchor='mm')

if __name__ == '__main__':
    import sys, json
    durs = json.load(open('work/gfx_durs.json')) if os.path.exists('work/gfx_durs.json') else {}
    jobs = {'pollbg': lambda im, d, t: None, 'lifetime': lifetime, 'shoes': shoes, 'scen1': lambda im, d, t: scenario(im, d, t, 'scen1'), 'scen2': lambda im, d, t: scenario(im, d, t, 'scen2'), 'paths': paths}
    for k in (sys.argv[1:] or jobs):
        render(k, durs.get(k, 11.0 if k == 'scenario' else 6.0), jobs[k])
