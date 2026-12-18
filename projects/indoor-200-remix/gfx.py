"""FUTURE-style indoor 200 "models" for the indoor-200 remix. Usage: python3 gfx.py [card ...] -> gfx/*.mp4
Split cards are 1080x960 (bottom half); FULL cards are 1080x1920 (full-screen, content kept above the caption band).
Ovals are schematic (not to scale): an indoor lap drawn as two 60 m turns and two 40 m straights, an outdoor lap as
115.6 m turns and 84.4 m straights. The only metre mark printed is the owner's own drive length (~45 m) and the
35/40/50 m he names. Checked facts: 20.68 indoor PB (World Athletics: Albuquerque, Feb 14 2025),
20.79 (TFRRS: The Podium, Spokane, Dec 9 2023); indoor 200 m is run in lanes all the way (World Athletics rules)."""
import sys, math
sys.path.insert(0, '../new-dec16b')
import gfx as G
from gfx import F, ease, clamp, text, glow_text, fit, fade, CY, VI, WH, RED, GOLD, GREY
from PIL import Image, ImageDraw

W = 1080
TRACK, LANE = (34, 40, 78), (70, 84, 140)
LIME = (182, 255, 90)
PH = [('DRIVE', CY), ('CHILL', VI), ('RE-ACCELERATE', GOLD), ('HOME', RED)]


class Oval:
    """Stadium track. m = metres from the start (= finish line, end of the home straight), run counter-clockwise."""
    def __init__(s, cx, cy, r, straight=40.0, bend=60.0):
        s.cx, s.cy, s.r, s.st, s.bd = cx, cy, r, straight, bend
        s.L = straight / bend * math.pi * r          # straight length in px, proportional to the turns
        s.lap = 2 * (straight + bend)

    def pt(s, m, off=0.0):
        m %= s.lap; r = s.r + off; hx = s.L / 2
        if m < s.bd:                                 # turn 1 (right side, going up)
            a = math.pi / 2 - math.pi * m / s.bd
            return s.cx + hx + r * math.cos(a), s.cy + r * math.sin(a)
        m -= s.bd
        if m < s.st: return s.cx + hx - s.L * m / s.st, s.cy - r         # back straight (top, right -> left)
        m -= s.st
        if m < s.bd:                                 # turn 2 (left side, going down)
            a = -math.pi / 2 - math.pi * m / s.bd
            return s.cx - hx + r * math.cos(a), s.cy + r * math.sin(a)
        m -= s.bd
        return s.cx - hx + s.L * m / s.st, s.cy + r                       # home straight (bottom, left -> right)

    def path(s, m0, m1, off=0.0):
        n = max(2, int(abs(m1 - m0) * 2) + 1)
        return [s.pt(m0 + (m1 - m0) * i / (n - 1), off) for i in range(n)]

    def band(s, d, m0, m1, w, c):
        d.polygon(s.path(m0, m1, -w / 2) + s.path(m0, m1, w / 2)[::-1], fill=c)

    def base(s, d, w=46):
        s.band(d, 0, s.lap * .5, w, TRACK); s.band(d, s.lap * .5, s.lap, w, TRACK)
        for off in (-w / 2, w / 2): d.line(s.path(0, s.lap + .5, off), fill=LANE, width=2)
        a, b = s.pt(0, -w / 2), s.pt(0, w / 2)
        d.line([a, b], fill=WH, width=4)                                  # start / finish line

    def zone(s, d, m0, m1, c, u=1.0, w=30):
        if u <= 0 or m1 <= m0: return
        s.band(d, m0, m0 + (m1 - m0) * clamp(u), w, c)

    def dot(s, im, m, c=WH, rad=13):
        x, y = s.pt(m)
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([x - rad, y - rad, x + rad, y + rad], fill=c + (255,))
        from PIL import ImageFilter
        gl = lay.filter(ImageFilter.GaussianBlur(10)); im.paste(gl, (0, 0), gl); im.paste(lay, (0, 0), lay)

    def tick(s, d, m, c, label, u, side=1, f=None):
        if u <= 0: return
        a, b = s.pt(m, -34), s.pt(m, 34)
        d.line([a, b], fill=fade(c, u), width=5)
        x, y = s.pt(m, 70 * side)
        text(d, (x, y), label, f or F('mono', 26), fill=fade(c, u), anchor='mm')


def chip(d, x, y, label, c, u, n=None, size=34):
    if u <= 0: return
    f = F('blk', size); s = (f'{n}  ' if n else '') + label
    w = int(f.getlength(s)) + 44; dx = int(40 * (1 - u))
    d.rounded_rectangle([x + dx, y, x + dx + w, y + size + 30], radius=12, outline=fade(c, u), width=3, fill=fade(tuple(v // 7 for v in c), u))
    text(d, (x + dx + 22, y + 15), s, f, fill=fade(WH, u))
    return w


def legend(d, t, y, times, x0=90, size=30):
    x = x0
    for i, ((lab, c), tt) in enumerate(zip(PH, times)):
        w = chip(d, x, y, lab, c, ease((t - tt) / .35), n=i + 1, size=size)
        x += (w or int(F('blk', size).getlength(f'{i + 1}  {lab}')) + 44) + 16


# ---------------- split cards (1080x960)
def lap(im, d, t):
    G.header(im, d, t, '// THE INDOOR 200 METRES', 'ONE LAP', src='SOURCE: WORLD ATHLETICS RULES  ·  OVAL NOT TO SCALE')
    o = Oval(540, 470, 150); u = ease((t - .3) / .6)
    if u > 0: o.base(d)
    m = 200 * ease((t - .9) / 2.6)
    o.zone(d, 0, m, CY, 1, w=12)
    if t > .9: o.dot(im, m)
    for i, (k, v) in enumerate([('2 TURNS', '+ 2 STRAIGHTS'), ('IN LANES', 'THE WHOLE WAY')]):
        a = ease((t - 1.4 - i * .9) / .4)
        if a <= 0: continue
        x = 90 if i == 0 else W - 90
        text(d, (x, 690), k, F('blk', 46), fill=fade(WH, a), anchor='la' if i == 0 else 'ra')
        text(d, (x, 748), v, F('mono', 28), fill=fade(GREY, a), anchor='la' if i == 0 else 'ra')


def four(im, d, t):   # 25.0 -> 33.0; chips land on accelerate 28.64, chill 29.72, reaccelerate 30.54, home ~32.1
    G.header(im, d, t, '// THE 400 RACE MODEL  ->  THE 200', 'FOUR PHASES', src='OVAL NOT TO SCALE')
    T = [3.64, 4.72, 5.54, 7.0]
    o = Oval(540, 440, 140); u = ease((t - .3) / .6)
    if u > 0: o.base(d)
    Z = [(0, 45), (45, 130), (130, 170), (170, 200)]
    for (m0, m1), (lab, c), tt in zip(Z, PH, T): o.zone(d, m0, m1, c, ease((t - tt) / .45))
    legend(d, t, 690, T, x0=70, size=28)


def outin(im, d, t):
    G.header(im, d, t, '// SAME 200 METRES, DIFFERENT TRACK', 'OUTDOOR vs INDOOR', src='OVALS NOT TO SCALE')
    a = Oval(275, 440, 92, straight=84.4, bend=115.6); b = Oval(805, 440, 100)
    u1, u2 = ease((t - .3) / .5), ease((t - 1.6) / .5)
    if u1 > 0: a.base(d, w=34); a.zone(d, 200, 400, CY, ease((t - .6) / 1.2), w=22)
    if u2 > 0: b.base(d, w=34); b.zone(d, 0, 200, GOLD, ease((t - 1.9) / 1.4), w=22)
    for x, k, v, c, tt in [(275, 'OUTDOOR 200', '1 TURN + 1 STRAIGHT', CY, 1.0), (805, 'INDOOR 200', '2 TURNS + 2 STRAIGHTS', GOLD, 2.6)]:
        a_ = ease((t - tt) / .4)
        if a_ <= 0: continue
        text(d, (x, 640), k, F('blk', 44), fill=fade(WH, a_), anchor='mm')
        text(d, (x, 694), v, F('mono', 26), fill=fade(c, a_), anchor='mm')
    a_ = ease((t - 3.6) / .4)
    if a_ > 0: text(d, (540, 780), 'TIGHTER TURNS  ·  SHORTER STRAIGHTS', F('mono', 28), fill=fade(GREY, a_), anchor='mm')


def drive(im, d, t):  # 76.6 -> 85.4; 35 @77.87, 40 @78.67, 50 @81.55, 45 @84.49
    G.header(im, d, t, '// PHASE 1', 'THE DRIVE', src='OVAL NOT TO SCALE  ·  DISTANCES AS ERIN SAYS THEM')
    o = Oval(540, 480, 160); u = ease((t - .2) / .5)
    if u > 0: o.base(d)
    m = 45 * ease((t - .4) / 7.6)
    o.zone(d, 0, m, CY, 1); o.dot(im, m) if t > .4 else None
    for mm, tt, c, side in [(35, 1.27, GREY, 1), (40, 2.07, GREY, -1), (50, 4.95, GREY, 1)]:
        o.tick(d, mm, c, f'{mm} M', ease((t - tt) / .3) * (.55 if t > 7.9 else 1), side)
    a = ease((t - 7.9) / .3)
    if a > 0:
        o.tick(d, 45, CY, '', a)
        x, y = o.pt(45, -110); text(d, (x - 30, y), '~45 M', F('blk', 52), fill=fade(CY, a), anchor='rm')
    a = ease((t - 4.95) / .4)
    if a > 0: text(d, (90, 770), 'SOME PEOPLE: 50', F('mono', 28), fill=fade(GREY, a))
    a = ease((t - 7.9) / .4)
    if a > 0: text(d, (W - 90, 770), 'ERIN: ABOUT 45', F('blk', 34), fill=fade(CY, a), anchor='ra')


def reacc(im, d, t):  # 89.4 -> 102.3; relay zone 96.05, off the curve 98.57, reaccelerate 100.19
    G.header(im, d, t, '// PHASES 2 + 3', 'CHILL -> RE-ACCELERATE', src='OVAL NOT TO SCALE')
    o = Oval(540, 470, 160); o.base(d)
    o.zone(d, 0, 45, CY, 1)
    o.zone(d, 45, 135, VI, ease((t - .3) / 4.5))
    m = 45 + 90 * ease((t - .3) / 4.5) if t < 6.6 else 135 + 35 * ease((t - 10.8) / 1.6)
    o.dot(im, m)
    a = ease((t - 2.0) / .4)
    if a > 0:
        x, y = o.pt(85, -78); text(d, (x, y), 'CHILL', F('blk', 40), fill=fade(VI, a), anchor='mm')
        text(d, (x, y + 40), 'THE BACK STRAIGHT', F('mono', 22), fill=fade(GREY, a), anchor='mm')
    a = ease((t - 6.65) / .4)
    if a > 0:                                    # where the cue is: outdoors the 4x100 zone, indoors the end of the last turn
        for i in range(0, 30, 4): o.zone(d, 135 + i, 135 + i + 2.4, fade(GOLD, a), 1, w=40)
        text(d, (90, 700), 'OUTDOOR CUE:', F('mono', 26), fill=fade(GREY, a))
        text(d, (330, 694), 'THE 4x100 ZONE OFF THE TURN', F('blk', 32), fill=fade(WH, a))
    a = ease((t - 9.2) / .4)
    if a > 0:
        text(d, (90, 770), 'INDOOR CUE:', F('mono', 26), fill=fade(GREY, a))
        text(d, (330, 764), 'COMING OFF TURN 2', F('blk', 32), fill=fade(GOLD, a))
    o.zone(d, 135, 170, GOLD, ease((t - 10.8) / .5))
    a = ease((t - 10.8) / .4)
    if a > 0: glow_text(im, (540, 540), 'GO AGAIN', F('blk', 52), GOLD, anchor='mm', r=10)


def marks(im, d, t):
    G.header(im, d, t, '// ERIN BROWN  ·  INDOOR 200 M', 'THE RESULTS', src='SOURCES: WORLD ATHLETICS · TFRRS')
    G.rows(im, d, t, [('FEB 14, 2025  ·  ALBUQUERQUE', '20.68  INDOOR PB', GOLD),
                      ('DEC 9, 2023  ·  THE PODIUM, SPOKANE', '20.79', CY)], t0=.3, step=.7, y0=280, gap=190, big=74)


def home(im, d, t):   # 108.3 -> 112.5
    G.header(im, d, t, '// PHASE 4', 'HOME STRAIGHT', src='OVAL NOT TO SCALE')
    o = Oval(540, 470, 160); o.base(d)
    for (m0, m1), (lab, c) in zip([(0, 45), (45, 135), (135, 170)], PH): o.zone(d, m0, m1, c, 1)
    o.zone(d, 170, 200, RED, ease((t - .3) / 2.2)); o.dot(im, 170 + 30 * ease((t - .3) / 2.2))
    a = ease((t - 1.2) / .4)
    if a > 0:
        text(d, (540, 740), 'FRONT-SIDE MECHANICS', F('blk', 50), fill=fade(WH, a), anchor='mm')
        text(d, (540, 796), 'KNEES UP  ·  FEET UNDER YOU  ·  NO REACHING', F('mono', 26), fill=fade(GREY, a), anchor='mm')


# ---------------- full-screen cards (1080x1920); captions use the lower third, keep content above y~1380
def twolaps(im, d, t):  # 36.15 -> 41.65
    G.header(im, d, t, '// SAME FOUR PHASES', 'INDOOR 400 vs 200', src='OVALS NOT TO SCALE')
    for k, (cy, laps, lab, dur) in enumerate([(470, 2, '400 M  =  2 LAPS', 4.6), (1000, 1, '200 M  =  1 LAP', 2.3)]):
        o = Oval(540, cy - 10, 175); o.base(d, w=50)
        tot = 200 * laps; m = tot * ease(clamp((t - .4) / dur) ** 1.0) if t > .4 else 0
        Z = [(0, .2), (.2, .62), (.62, .85), (.85, 1)]
        # colour the trail by phase (second lap of the 400 drawn over the first)
        for (f0, f1), (_, c) in zip(Z, PH):
            a0, a1 = f0 * tot, min(f1 * tot, m)
            if a1 <= a0: continue
            for s0 in range(int(a0), int(a1), 2):
                o.zone(d, s0 % 200, s0 % 200 + 2.5, c, 1, w=24 if laps == 1 else 16 + 10 * (s0 >= 200))
        o.dot(im, m % 200 if m < tot else 0)
        text(d, (540, cy + 250), lab, F('blk', 52), fill=WH, anchor='mm')
    legend(d, t, 1330, [.6, 1.0, 1.4, 1.8], x0=60, size=26)


def model(im, d, t):    # 63.2 -> 66.4
    G.header(im, d, t, '// 1 LAP  ·  4 PHASES', 'THE INDOOR 200 MODEL', src='OVAL NOT TO SCALE')
    o = Oval(540, 700, 225); o.base(d, w=60)
    for (m0, m1), (lab, c), tt in zip([(0, 45), (45, 135), (135, 170), (170, 200)], PH, [.3, .8, 1.3, 1.8]):
        o.zone(d, m0, m1, c, ease((t - tt) / .5), w=38)
    legend(d, t, 1080, [.3, .8, 1.3, 1.8], x0=60, size=26)


def blast(im, d, t):    # 119.45 -> 124.85
    G.header(im, d, t, '// NO PLAN', 'ALL OUT FROM THE GUN', src='ILLUSTRATION  ·  OVAL NOT TO SCALE')
    o = Oval(540, 720, 225); o.base(d, w=60)
    m = 100 * ease((t - .3) / 1.1) if t < 1.4 else 100 + 70 * (1 - math.exp(-(t - 1.4) / 1.6))
    o.zone(d, 0, min(m, 100), RED, 1, w=38)
    if m > 100:
        for s0 in range(100, int(m), 3):
            k = (s0 - 100) / 70; c = tuple(int(RED[i] * (1 - k) + 60 * k) for i in range(3)); o.zone(d, s0, s0 + 3.2, c, 1, w=int(38 - 22 * k))
    o.dot(im, m, RED if m < 100 else (200, 200, 200))
    a = ease((t - .6) / .4)
    if a > 0: text(d, (540, 640), 'MAX', F('blk', 72), fill=fade(RED, a), anchor='mm')
    a = ease((t - 2.6) / .4)
    if a > 0: text(d, (540, 790), 'THEN... ???', F('blk', 64), fill=fade(GREY, a), anchor='mm')


CARDS = dict(lap=(lap, 4.8, 960), four=(four, 8.2, 960), outin=(outin, 6.5, 960), drive=(drive, 9.0, 960),
             reacc=(reacc, 13.1, 960), marks=(marks, 3.5, 960), home=(home, 4.4, 960),
             twolaps=(twolaps, 5.7, 1920), model=(model, 3.4, 1920), blast=(blast, 5.6, 1920))
if __name__ == '__main__':
    for k in (sys.argv[1:] or CARDS):
        fn, dur, h = CARDS[k]; G.H = h; G.render(k, dur, fn)
