"""PHONE-style cards for the "fast kids don't make fast adults" video (house style, Dec 23, 2026).
Helpers come from ../pcsa/gfx.py. Facts: broll/facts.md. usage: python3 gfx.py [name ...] -> gfx/<name>.mp4
No photo backgrounds (sources are 1080p): gradients and paper only. No minors anywhere."""
import importlib.util, math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sp = importlib.util.spec_from_file_location('pg', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pcsa', 'gfx.py'))
g = importlib.util.module_from_spec(sp)
_cwd = os.getcwd(); os.chdir(os.path.dirname(sp.origin)); sp.loader.exec_module(g); os.chdir(_cwd)
W, F, ease, back, clamp, mix, fitf = g.W, g.F, g.ease, g.back, g.clamp, g.mix, g.fitf
INK, GREY, PAPER, LINE, AMBER, RED, GRN, BLUE, SYS = g.INK, g.GREY, g.PAPER, g.LINE, g.AMBER, g.RED, g.GRN, g.BLUE, g.SYS

def grad(H, top, bot):
    yy = np.linspace(0, 1, H)[:, None, None]
    return Image.fromarray(((np.array(top) * (1 - yy) + np.array(bot) * yy) * np.ones((1, W, 1))).astype(np.uint8))

# ---------- 1. The study, as a marked-up printout (full) ----------
STUDY = [('"Only 17% of the male and 21% of the', 'hl:Only 17% of the male and 21% of the'),
         ('female top 50 ranked U18 managed to', 'hl2:female top 50 ranked U18'),
         ('become top 50 ranked senior athletes."', None),
         ('', None),
         ('"...top 50 ranked senior athletes', None),
         ('reached their peak performance later', 'circ:peak performance later'),
         ('compared with the top 50 ranked only', None),
         ('in U18."', None)]
def study_page(t, rings=()):
    lines, LS = STUDY, 80
    pw = 980; ph = 300 + len(lines) * LS + 120; pg = Image.new('RGB', (pw, ph), (247, 245, 239)); d = ImageDraw.Draw(pg)
    d.text((50, 50), 'WORLD-CLASS SPRINTERS\u2019 CAREERS:', font=F('xb', 30), fill=INK)
    d.text((50, 92), 'EARLY SUCCESS DOES NOT GUARANTEE', font=F('xb', 30), fill=INK)
    d.text((50, 134), 'SUCCESS AT ADULT AGE', font=F('xb', 30), fill=INK)
    d.text((50, 186), 'Boccia, Cardinale & Brustio \u00b7 IJSPP, 2021', font=F('md', 26), fill=(100, 100, 105))
    d.text((50, 222), '4,924 sprinters on World Athletics lists, 2000\u20132018', font=F('md', 26), fill=(100, 100, 105))
    d.line([(50, 272), (pw - 50, 272)], fill=INK, width=3)
    fs = 31
    while max(F('mono', fs).getlength(x) for x, _ in lines) > pw - 100: fs -= 1
    f = F('mono', fs); pos = {}
    for i, (s, tag) in enumerate(lines):
        y = 310 + i * LS; d.text((50, y), s, font=f, fill=INK)
        if tag:
            kind, key = tag.split(':'); x0 = 50 + f.getlength(s[:s.index(key)]); pos[kind] = (x0, y, x0 + f.getlength(key), y + 40)
    lay = Image.new('RGBA', pg.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    for j, k in enumerate(('hl', 'hl2')):
        u = ease((t - .9 - j * .7) / .45)
        if u > 0: x0, y0, x1, y1 = pos[k]; ld.rectangle([x0 - 8, y0, x0 - 8 + (x1 - x0 + 16) * u, y1 + 6], fill=(255, 228, 0, 125))
    u = ease((t - 2.4) / .4)
    if u > 0:
        ld.text((50, 310 + 3 * LS - 6), '= about 1 in 5', font=F('b', 36), fill=(215, 30, 30, int(255 * u)))
    u = clamp((t - 4.0) / .6)
    if u > 0:
        x0, y0, x1, y1 = pos['circ']; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 2; rx, ry = (x1 - x0) / 2 + 30, (y1 - y0) / 2 + 26; pts = []
        for j in range(int(90 * u) + 1):
            a = -2.6 + 2 * math.pi * 1.07 * j / 90; wob = 1 + .035 * math.sin(j * .8)
            pts.append((cx + rx * wob * math.cos(a), cy + ry * wob * math.sin(a)))
        if len(pts) > 1: ld.line(pts, fill=(215, 30, 30, 235), width=8, joint='curve')
    for k, key in enumerate(rings):          # cover only: extra marker rings on line 0 (e.g. '17%', '21%')
        s0 = lines[0][0]; x0 = 50 + f.getlength(s0[:s0.index(key)]); x1 = x0 + f.getlength(key)
        cx, cy = (x0 + x1) / 2, 310 + 22; rx, ry = (x1 - x0) / 2 + 26, 42; pts = []
        for j in range(97):
            a = -2.3 - k + 2 * math.pi * 1.08 * j / 90; wob = 1 + .05 * math.sin(j * .7 + k)
            pts.append((cx + rx * wob * math.cos(a), cy + ry * wob * math.sin(a)))
        ld.line(pts, fill=(222, 26, 26, 245), width=11, joint='curve')
    pg = Image.alpha_composite(pg.convert('RGBA'), lay)
    ImageDraw.Draw(pg).text((pw - 50, ph - 56), 'Source: Int J Sports Physiol Perform 16(3), 2021', font=F('md', 22), fill=(120, 120, 125), anchor='ra')
    return pg

def study(t):
    H = 1920; im = grad(H, (58, 60, 66), (24, 25, 29)); g.status_bar(ImageDraw.Draw(im), True)
    pg = study_page(t)
    v = ease(t / .5); pg = pg.rotate(-1.4 + 1.0 * (1 - v), expand=True, resample=Image.BICUBIC)
    g.shadowed(im, pg, ((W - pg.width) // 2, 150 + int(50 * (1 - v))), r=30, off=(10, 26), a=170, rad=4)
    return g.grain(im, 3, int(t * 30))

# ---------- 2. Olympic 100m champions and their ages (full, event-list card) ----------
AGES = [('2000', 'Maurice Greene', 26), ('2004', 'Justin Gatlin', 22), ('2008', 'Usain Bolt', 21), ('2012', 'Usain Bolt', 25),
        ('2016', 'Usain Bolt', 29), ('2021', 'Marcell Jacobs', 26), ('2024', 'Noah Lyles', 27)]
def ages(t):
    H = 1920; im = grad(H, (235, 238, 244), (205, 212, 226)); g.status_bar(ImageDraw.Draw(im))
    rh = 112; cw = 960; ch = 200 + len(AGES) * rh + 80
    card = Image.new('RGB', (cw, ch), (255, 255, 255)); d = ImageDraw.Draw(card)
    d.text((48, 44), 'MEN\u2019S 100M \u00b7 AGE WHEN THEY WON', font=F('b', 28), fill=GREY)
    d.text((48, 86), 'Olympic champions', font=F('blk', 58), fill=INK)
    for i, (yr, who, age) in enumerate(AGES):
        v = ease((t - .4 - i * .42) / .32)
        if v <= 0: continue
        y = 190 + i * rh
        d.rounded_rectangle([40, y, cw - 40, y + 96], 18, fill=mix((255, 255, 255), SYS, v))
        d.rectangle([40, y + 16, 48, y + 80], fill=mix((255, 255, 255), AMBER, v))
        d.text((74, y + 48), yr, font=F('sb', 32), fill=mix((255, 255, 255), GREY, v), anchor='lm')
        d.text((200, y + 48), who, font=F('xb', 38), fill=mix((255, 255, 255), INK, v), anchor='lm')
        d.text((cw - 76, y + 48), f'age {age}', font=F('blk', 40), fill=mix((255, 255, 255), INK, v), anchor='rm')
    d.text((cw - 40, ch - 50), 'Source: World Athletics, Olympics.com', font=F('md', 22), fill=GREY, anchor='ra')
    card = g.rounded(card, 44); s = .92 + .08 * back(t / .45)
    c2 = card.resize((int(cw * s), int(ch * s)), Image.LANCZOS)
    g.shadowed(im, c2, ((W - c2.width) // 2, 170 + (ch - c2.height) // 2), a=70)
    return im

# ---------- 3. Stopwatch app: 9.58 (split) ----------
def stopwatch(t, H=960):
    o = 200 if H > 1000 else 0   # full-screen: shift down, still clear of the caption band (y 1380-1560)
    im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
    v = min(9.58, 9.58 * ease(clamp((t - .3) / 1.6)) if t < 1.9 else 9.58)
    d.text((W // 2, 300 + o), f'00:{v:05.2f}', font=F('dblk', 190), fill=(255, 255, 255), anchor='mm')
    for j, (lab, col) in enumerate((('Lap', (60, 60, 64)), ('Stop', (80, 20, 20)))):
        cx = 220 if j == 0 else W - 220; r = 92
        d.ellipse([cx - r, 560 + o - r, cx + r, 560 + o + r], fill=col)
        d.text((cx, 560 + o), lab, font=F('sb', 36), fill=(255, 255, 255) if j == 0 else (255, 90, 80), anchor='mm')
    u = ease((t - 2.0) / .35)
    if u > 0:
        d.line([(56, 720 + o), (W - 56, 720 + o)], fill=(40, 40, 44), width=2)
        d.text((56, 770 + o), 'Usain Bolt \u00b7 age 22', font=F('sb', 40), fill=mix((0, 0, 0), (255, 255, 255), u), anchor='lm')
        d.text((W - 56, 770 + o), '9.58', font=F('sb', 40), fill=mix((0, 0, 0), (255, 255, 255), u), anchor='rm')
        d.text((56, 840 + o), 'Berlin 2009 \u00b7 still the world record', font=F('md', 32), fill=mix((0, 0, 0), (150, 150, 156), u), anchor='lm')
        d.line([(56, 890 + o), (W - 56, 890 + o)], fill=(40, 40, 44), width=2)
    return im

# ---------- 4. Lock-screen notification: Olympic prize money (full) ----------
def money(t):
    H = 1920; im = grad(H, (36, 52, 92), (12, 16, 30)); d = ImageDraw.Draw(im); g.status_bar(d, True)
    d.text((W // 2, 300), 'Wednesday 10 April 2024', font=F('sb', 40), fill=(225, 230, 240), anchor='mm')
    d.text((W // 2, 450), '10:00', font=F('dblk', 230), fill=(240, 244, 250), anchor='mm')
    def note(y, app, title, body, t0):
        u = back((t - t0) / .45)
        if u <= 0: return
        cw, ch = 980, 250; c = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
        cd.rounded_rectangle([0, 0, cw, ch], 48, fill=(245, 246, 250, 235))
        cd.rounded_rectangle([34, 34, 104, 104], 18, fill=(20, 20, 24)); cd.text((69, 69), 'WA', font=F('blk', 28), fill=(255, 255, 255), anchor='mm')
        cd.text((128, 48), app, font=F('sb', 30), fill=GREY); cd.text((cw - 40, 48), 'now', font=F('md', 28), fill=GREY, anchor='ra')
        cd.text((128, 92), title, font=fitf(title, 'xb', 40, cw - 170), fill=INK)
        cd.text((128, 150), body, font=fitf(body, 'md', 32, cw - 170), fill=(60, 60, 66))
        s = .9 + .1 * u; c2 = c.resize((int(cw * s), int(ch * s)), Image.LANCZOS)
        im.paste(c2, ((W - c2.width) // 2, y + (ch - c2.height) // 2), c2)
    note(700, 'World Athletics', 'Olympic champions get paid', 'US$50,000 for every gold in Paris 2024', .5)
    note(980, 'World Athletics', 'First federation to pay Olympic prize money', 'Silver and bronze promised for LA 2028', 1.6)
    d.text((W - 48, 1300), 'Source: World Athletics, Apr 10 2024', font=F('md', 24), fill=(200, 205, 215), anchor='ra')
    return im

# ---------- 5. Poll (split) ----------
def poll(t):
    H = 960; im = grad(H, (255, 196, 140), (120, 110, 190))
    u = back(t / .45); cw, ch = 860, 520
    card = Image.new('RGB', (cw, ch), (255, 255, 255)); d = ImageDraw.Draw(card)
    d.text((cw // 2, 86), 'Would you rather be', font=F('blk', 54), fill=INK, anchor='mm')
    d.text((cw // 2, 152), 'a fast kid or a fast adult?', font=fitf('a fast kid or a fast adult?', 'blk', 54, cw - 80), fill=INK, anchor='mm')
    for j, s in enumerate(('Fast kid', 'Fast adult')):
        y = 230 + j * 126; d.rounded_rectangle([50, y, cw - 50, y + 100], 50, fill=SYS)
        d.text((cw // 2, y + 50), s, font=F('xb', 44), fill=BLUE if j == 0 else RED, anchor='mm')
    card = g.rounded(card, 40)
    if u > 0: c2 = card.resize((int(cw * u), int(ch * u)), Image.LANCZOS); g.shadowed(im, c2, ((W - c2.width) // 2, 100 + (ch - c2.height) // 2), a=110)
    ImageDraw.Draw(im).text((W // 2, 760), 'Comment below', font=F('xb', 44), fill=(255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    return im

JOBS = {'study': (7.0, 1920, study), 'ages': (6.0, 1920, ages), 'stopwatch': (4.0, 960, stopwatch), 'stopwatch_full': (5.5, 1920, lambda t: stopwatch(t, 1920)),
        'money': (4.6, 1920, money), 'poll': (2.6, 960, poll)}
if __name__ == '__main__':
    os.makedirs('gfx', exist_ok=True)
    for n in (sys.argv[1:] or JOBS): g.render(n, *JOBS[n])
