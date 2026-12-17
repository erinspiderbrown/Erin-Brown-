"""FUTURE-style cards for the Connor Burns / Patrick Henner video (1080x960). Reuses the helpers from ../new-dec16b/gfx.py.
Facts: MileSplit/USATF/LetsRun (5000m HS record), The Athletic Dec 16 2026, UGA statement via FOX 5 Atlanta, T&FN (Kessler pro 2021).
The Instagram cards are text recreations of the owner's screenshots: every photo and every minor's username is left out."""
import sys, os
sys.path.insert(0, '../new-dec16b')
from gfx import *            # W, H, F, fit, text, glow_text, header, rows, render, ease, fade, colours, TOP
from PIL import Image, ImageDraw, ImageFont

EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def fire(n, size):
    im = Image.new('RGBA', (136 * n, 128), (0, 0, 0, 0))
    for i in range(n): ImageDraw.Draw(im).text((136 * i, 0), '\U0001F525', font=EMO, embedded_color=True)
    return im.resize((int(im.width * size / 128), size), Image.LANCZOS)

def record(im, d, t):
    header(im, d, t, '// 5000M  ·  U.S. HIGH SCHOOL NATIONAL RECORD', 'THE RECORD', src='SOURCES: MILESPLIT · USATF · LETSRUN')
    rows(im, d, t, [('MAY 6, 2023  ·  CONNOR BURNS (MO)', '13:37.30  NEW RECORD', CY),
                    ('MAY 26, 2023  ·  LEX YOUNG (CA)', '13:34.96  BROKE IT', GOLD),
                    ('BURNS\' RECORD LASTED', '20 DAYS', RED)], t0=.5, step=1.1, y0=240, gap=150, big=50)

def article(im, d, t):
    header(im, d, t, '// THE ATHLETIC  ·  THE NEW YORK TIMES', 'THE ARTICLE', src='THE ATHLETIC · DEC 16, 2026')
    u = ease((t - .5) / .5)
    lines = ['"HOW GEORGIA HANDLED', 'A COACH\'S ONLINE ACTIVITY', 'WITH MINORS: \'THIS WILL', 'NEVER GO PUBLIC\'"']
    for i, s in enumerate(lines):
        ui = ease((t - .5 - i * .25) / .4)
        if ui > 0: text(d, (90 + int(40 * (1 - ui)), 240 + i * 74), s, fit(lines[1], 'blk', 58, W - 180), fill=fade(WH, ui))
    if t > 1.8:
        u2 = ease((t - 1.8) / .5)
        text(d, (90, 560), 'DEC 16, 2026  ·  BY CARSON KESSLER', F('mono', 30), fill=fade(GOLD, u2))
        d.rectangle([90, 630, 96, 720], fill=fade(RED, u2))
        text(d, (118, 630), 'THE COACH', F('mono', 26), fill=fade(GREY, u2))
        text(d, (118, 664), 'PATRICK HENNER', F('blk', 50), fill=fade(WH, u2))

HP = Image.open('../new-dec16b/raw/photo1.jpg').convert('RGB')
def henner(im, d, t):
    header(im, d, t, '// THE COACH', 'PATRICK HENNER', src='PHOTO: USC ATHLETICS  ·  SOURCES: GEORGIA ATHLETICS · USATF · RUNBLOGRUN')
    u = ease((t - .3) / .6)
    ph = HP.resize((372, int(372 * HP.height / HP.width)), Image.LANCZOS).crop((0, 0, 372, 512))
    if u > 0:
        x = 640 + int(60 * (1 - u))
        d.rectangle([x - 4, 226, x + 376, 742], outline=fade(CY, u), width=3)
        im.paste(Image.blend(Image.new('RGB', ph.size), ph, u), (x, 230))
    for i, (k, v, c) in enumerate([('2022-2023', 'GEORGIA HEAD', CY), ('', 'XC COACH', CY), ('COACHES', 'HOBBS KESSLER', GOLD), ('COACHING SINCE', 'THE 1980s', CY)]):
        a = ease((t - .6 - min(i, 1 if i < 2 else i - 1) * .7) / .4)
        if a <= 0: continue
        y = [240, 290, 430, 580][i]
        if k: d.rectangle([90, y, 96, y + 84 + (50 if i == 0 else 0)], fill=fade(c, a)); text(d, (118, y + 2), k, F('mono', 26), fill=fade(GREY, a))
        text(d, (118, y + 32 if k else y + 32), v, F('blk', 44), fill=fade(WH, a))

def uga(im, d, t):
    header(im, d, t, "// WHAT THE ARTICLES SAY  ·  DEC 16, 2026", 'THE OTHER SIDE', src='SOURCES: THE ATHLETIC · UGA STATEMENT via FOX 5 ATLANTA')
    rows(im, d, t, [('JUNE 2023', 'RUNNERS REPORT HIS INSTAGRAM', RED), ('DAYS LATER', 'HE LEAVES GEORGIA', GOLD),
                    ('UGA POLICE', 'NO GROUNDS FOR A CRIMINAL CASE', CY), ('HENNER', 'NOT CHARGED. "I DID RETIRE"', CY)],
         t0=.5, step=.8, y0=220, gap=128, big=40)

def panel(d, y0, y1, a):
    d.rounded_rectangle([70, y0, W - 70, y1], radius=26, fill=fade((24, 28, 36), a), outline=fade((60, 70, 86), a), width=2)

def avatar(d, x, y, a, c=(90, 100, 115)):
    d.ellipse([x, y, x + 64, y + 64], fill=fade(c, a))
    d.ellipse([x + 20, y + 12, x + 44, y + 36], fill=fade((40, 44, 52), a)); d.pieslice([x + 10, y + 38, x + 54, y + 78], 180, 360, fill=fade((40, 44, 52), a))

def comment(im, d, t, t0, y, ctx, user, msg, fires=0, likes=None, verified=False):
    a = ease((t - t0) / .45)
    if a <= 0: return
    dy = int(30 * (1 - a)); y += dy
    text(d, (96, y), ctx, F('mono', 24), fill=fade(GREY, a))
    panel(d, y + 38, y + 190, a); avatar(d, 100, y + 68, a, CY if user == 'coachhenner' else (90, 100, 115))
    text(d, (186, y + 62), user, F('xb', 32), fill=fade(WH, a))
    if verified:
        bx = 186 + int(F('xb', 32).getlength(user)) + 12
        d.ellipse([bx, y + 68, bx + 28, y + 96], fill=fade((56, 151, 240), a)); d.line([(bx + 8, y + 82), (bx + 13, y + 88), (bx + 21, y + 76)], fill=fade(WH, a), width=3)
    f = fit(msg, 'xb', 38, W - 330) if fires == 0 else F('xb', 38)
    text(d, (186, y + 108), msg, f, fill=fade(WH, a))
    if fires:
        fi = fire(fires, 40); fx = 186 + int(f.getlength(msg)) + (14 if msg else 0)
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); fi.putalpha(fi.getchannel('A').point(lambda v: int(v * a))); lay.paste(fi, (fx, y + 106)); im.paste(lay, (0, 0), lay)
    if likes: text(d, (W - 110, y + 92), likes, F('mono', 26), fill=fade(GREY, a), anchor='ra')

FOOT = 'RECREATED FROM SCREENSHOTS · PHOTOS AND MINORS\' NAMES REMOVED'
def ev1(im, d, t):
    header(im, d, t, '// @COACHHENNER  ·  INSTAGRAM', 'THE COMMENTS', src=FOOT)
    comment(im, d, t, .6, 220, "ON A 13-YEAR-OLD BOY'S POST", 'coachhenner', 'Follow me so I can message u')
    comment(im, d, t, 2.4, 470, "ON THE SAME BOY'S ACCOUNT", 'coachhenner', 'Follow @coachhenner')

def ev2(im, d, t):
    header(im, d, t, '// @COACHHENNER  ·  INSTAGRAM', 'THE DANCE POSTS', src=FOOT)
    comment(im, d, t, .6, 220, "ON A YOUNG DANCER'S POST  ·  LIKED BY COACHHENNER", 'coachhenner', 'Wow!!', fires=2)
    comment(im, d, t, 2.6, 470, "ON ANOTHER DANCE POST  ·  LIKED BY COACHHENNER", 'coachhenner', '', fires=3)

def ev3(im, d, t):
    header(im, d, t, '// @COACHHENNER  ·  INSTAGRAM', 'WHO HE FOLLOWED', src=FOOT)
    items = [('PROFILE BIO: "BORN IN 2008"', RED), ('A BOY\'S MODELING ACCOUNT', GOLD), ('ANOTHER BOY\'S ACCOUNT', GOLD)]
    for i, (s, c) in enumerate(items):
        a = ease((t - .5 - i * .8) / .4)
        if a <= 0: continue
        y = 230 + i * 160
        panel(d, y, y + 130, a); avatar(d, 100, y + 32, a)
        text(d, (190, y + 26), s, fit(s, 'xb', 36, W - 300), fill=fade(c, a))
        text(d, (190, y + 76), 'Followed by coachhenner', F('mono', 28), fill=fade(WH, a))

def connor(im, d, t):
    header(im, d, t, "// CONNOR BURNS  ·  COMMENT ON THE ATHLETIC'S POST", 'HIS COMMENT', src='SCREENSHOT SUPPLIED BY ERIN BROWN')
    a = ease((t - .5) / .5)
    if a <= 0: return
    panel(d, 230, 560, a); avatar(d, 100, 262, a, GOLD)
    text(d, (186, 258), 'connor_burnsy', F('xb', 34), fill=fade(WH, a))
    bx = 186 + int(F('xb', 34).getlength('connor_burnsy')) + 12
    d.ellipse([bx, 264, bx + 30, 294], fill=fade((56, 151, 240), a)); d.line([(bx + 8, 279), (bx + 13, 286), (bx + 22, 272)], fill=fade(WH, a), width=3)
    for i, s in enumerate(['Breaking news: college coach recruits', 'high school athletes, high school', 'athletes turn out to be minors!']):
        text(d, (186, 320 + i * 58), s, F('xb', 38), fill=fade(WH, a))
    text(d, (W - 110, 270), '22 LIKES', F('mono', 28), fill=fade(GREY, a), anchor='ra')
    if t > 2.5:
        u = ease((t - 2.5) / .5)
        text(d, (96, 610), 'REPLIES UNDER IT:', F('mono', 26), fill=fade(GREY, u))
        text(d, (96, 652), '"classic college coach messaging 13 year old boys"', fit('"classic college coach messaging 13 year old boys"', 'xb', 32, W - 190), fill=fade(GOLD, u))

CARDS = dict(record=(record, 6.5), article=(article, 6.5), henner=(henner, 6.0), uga=(uga, 7.0), ev1=(ev1, 7.5),
             ev2=(ev2, 6.5), ev3=(ev3, 5.0), connor=(connor, 9.0))
if __name__ == '__main__':
    for k in (sys.argv[1:] or CARDS):
        fn, dur = CARDS[k]; render(k, dur, fn)
