"""PHONE-style cards for the Protect College Sports Act video (house style Dec 23, 2026).
Everything looks like a phone screen or a real object. Facts: broll/facts.md (S. 4668 Sec. 128 text on GovInfo,
Senate roll call 333, House roll call 364, LetsRun analysis via Canadian Running). Roster cards are labelled illustrations.
usage: python3 gfx.py [name ...] -> gfx/<name>.mp4"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

W, FPS = 1080, 30
IF = '/usr/share/fonts/opentype/inter/'
MONO = '../../editor/assets/fonts/IBMPlexMono-Medium.ttf'
_f = {}
def F(w, s):
    k = (w, s)
    if k not in _f:
        _f[k] = ImageFont.truetype(MONO if w == 'mono' else IF + {'blk': 'Inter-Black.otf', 'xb': 'Inter-ExtraBold.otf', 'b': 'Inter-Bold.otf', 'sb': 'Inter-SemiBold.otf',
                                  'md': 'Inter-Medium.otf', 'rg': 'Inter-Regular.otf', 'th': 'Inter-Thin.otf', 'dblk': 'InterDisplay-Black.otf'}[w], s)
    return _f[k]
def ease(u): u = min(max(u, 0), 1); return 1 - (1 - u) ** 3
def back(u): u = min(max(u, 0), 1); c = 1.7; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def clamp(u): return min(max(u, 0), 1)
def mix(a, b, u): return tuple(int(x + (y - x) * u) for x, y in zip(a, b))
def fitf(s, w, size, maxw):
    while size > 12 and F(w, size).getlength(s) > maxw: size -= 2
    return F(w, size)

INK, GREY, PAPER, LINE = (20, 20, 22), (142, 142, 147), (250, 249, 246), (229, 229, 234)
AMBER, RED, GRN, BLUE, SYS = (255, 159, 10), (255, 59, 48), (52, 199, 89), (0, 122, 255), (242, 242, 247)

def grain(im, amt=4, seed=0):
    a = np.asarray(im, np.int16) + np.random.default_rng(seed).integers(-amt, amt + 1, (im.height, im.width, 1))
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def render(name, dur, H, draw):
    os.makedirs('gfx', exist_ok=True); out = f'gfx/{name}.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                          '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out], stdin=subprocess.PIPE)
    for i in range(int(round(dur * FPS))):
        p.stdin.write(draw(i / FPS).convert('RGB').tobytes())
    p.stdin.close(); p.wait(); print('wrote', out)

def photo_bg(path, w, h, focus=(.5, .4), blur=0, dark=0.0):
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    s = max(w / im.width, h / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x, y = int((im.width - w) * focus[0]), int((im.height - h) * focus[1]); im = im.crop((x, y, x + w, y + h))
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if dark: im = Image.blend(im, Image.new('RGB', im.size, (0, 0, 0)), dark)
    return im

def shadowed(base, card, xy, r=28, off=(0, 18), a=110, rad=36):
    sh = Image.new('RGBA', (card.width + 4 * r, card.height + 4 * r), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([2 * r, 2 * r, 2 * r + card.width, 2 * r + card.height], rad, fill=(0, 0, 0, a))
    sh = sh.filter(ImageFilter.GaussianBlur(r))
    base.paste(sh, (xy[0] - 2 * r + off[0], xy[1] - 2 * r + off[1]), sh)
    base.paste(card, xy, card if card.mode == 'RGBA' else None)

def rounded(im, rad):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], rad, fill=255)
    out = im.convert('RGBA'); out.putalpha(m); return out

def status_bar(d, dark=False):
    c = (255, 255, 255) if dark else INK
    d.text((70, 26), '9:41', font=F('sb', 34), fill=c)
    x = W - 70; d.rounded_rectangle([x - 62, 32, x - 8, 60], 8, outline=c, width=3); d.rectangle([x - 58, 36, x - 20, 56], fill=c)
    d.rectangle([x - 6, 41, x - 2, 51], fill=c)
    for i in range(4): d.rectangle([x - 130 + i * 14, 56 - 8 - i * 5, x - 121 + i * 14, 58], fill=c)

CAPITOL = 'cover/src/capitol_aoc.jpg'

# ---------- 1. Senate vote (full) ----------
BGV = None
def vote(t):
    global BGV; H = 1920
    if BGV is None: BGV = photo_bg(CAPITOL, W, H, (.42, .3), blur=22, dark=.25)
    im = BGV.copy(); d0 = ImageDraw.Draw(im); status_bar(d0, True)
    cw, ch = 940, 860; card = Image.new('RGB', (cw, ch), (255, 255, 255)); d = ImageDraw.Draw(card)
    d.text((56, 50), 'U.S. SENATE · ROLL CALL VOTE 333', font=F('b', 28), fill=GREY)
    d.text((56, 96), 'Dec 20, 2026 · 1:32 AM', font=F('md', 34), fill=GREY)
    d.text((56, 160), 'Protect College', font=F('blk', 74), fill=INK); d.text((56, 244), 'Sports Act', font=F('blk', 74), fill=INK)
    d.text((56, 338), 'Final passage: Senate accepts the House version', font=fitf('Final passage: Senate accepts the House version', 'md', 34, cw - 112), fill=INK)
    u = ease((t - .5) / 1.6); y = int(71 * u); n = int(27 * u)
    d.text((56, 410), str(y), font=F('dblk', 200), fill=GRN); d.text((56 + F('dblk', 200).getlength(str(max(y, 71))) + 20, 520), 'Yea', font=F('xb', 52), fill=GRN)
    d.text((cw - 56, 410), str(n), font=F('dblk', 200), fill=RED, anchor='ra'); d.text((cw - 56 - F('dblk', 200).getlength('27') - 20, 520), 'Nay', font=F('xb', 52), fill=RED, anchor='ra')
    bx0, bx1, by = 56, cw - 56, 660
    d.rounded_rectangle([bx0, by, bx1, by + 30], 15, fill=SYS)
    tot = 98; xm = bx0 + (bx1 - bx0) * 71 / tot
    d.rounded_rectangle([bx0, by, bx0 + (xm - bx0) * u, by + 30], 15, fill=GRN)
    if u > .02: d.rounded_rectangle([bx1 - (bx1 - xm) * u, by, bx1, by + 30], 15, fill=RED)
    v = ease((t - 2.4) / .4)
    d.text((56, 730), 'Motion agreed to · House passed it 218–205 on Dec 15', font=fitf('Motion agreed to · House passed it 218–205 on Dec 15', 'sb', 32, cw - 112), fill=mix((255, 255, 255), INK, v))
    card = rounded(card, 48); s = .9 + .1 * back(t / .45)
    c2 = card.resize((int(cw * s), int(ch * s)), Image.LANCZOS); shadowed(im, c2, ((W - c2.width) // 2, 330 + (ch - c2.height) // 2), a=140)
    d0.text((W - 48, 1300), 'Source: senate.gov · clerk.house.gov', font=F('md', 24), fill=(240, 240, 240), anchor='ra')
    return grain(im, 3, int(t * 30))

# ---------- 2. Safari article screens ----------
ART = {'fos': ('frontofficesports.com', 'frontofficesports_senate_passes.png', (0, 250, 1500, 786)),
       'canrun': ('runningmagazine.ca', 'canadianrunning_20pct_cap.png', (0, 440, 2160, 873)),
       'time': ('time.com', 'time_unnecessary_mess.png', None),
       'nbc': ('nbcnews.com', 'nbcnews_passed_congress.png', (100, 300, 1760, 873)),
       'fox': ('foxsports.com', 'foxsports_heads_to_white_house.png', None)}
_art = {}
def safari(key, H):
    dom, fn, crop = ART[key]
    if key not in _art:
        s = Image.open('broll/articles/' + fn).convert('RGB')
        if crop: s = s.crop(crop)
        sc = min(1.0, W / s.width); _art[key] = s.resize((int(s.width * sc), int(s.height * sc)), Image.LANCZOS)
    pg = _art[key]
    def draw(t):
        im = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
        top, bot = 96, H - 150
        avail = bot - top
        if pg.height > avail:   # scroll down slowly, stopping before the end
            off = int((pg.height - avail) * ease(clamp((t - .6) / 3.2)) * (.55 if H > 1000 else 1))
        else: off = 0
        if key == 'fox': off = int(300 * ease(clamp((t - .5) / 2.0)))
        y0 = top + max(0, (avail - pg.height) // 3) if pg.height <= avail else top
        im.paste(pg.crop((0, off, pg.width, min(pg.height, off + avail))), ((W - pg.width) // 2, y0))
        d.rectangle([0, 0, W, top - 6], fill=(255, 255, 255)); status_bar(d)
        d.rectangle([0, bot, W, H], fill=(249, 249, 249)); d.line([(0, bot), (W, bot)], fill=LINE, width=2)
        d.rounded_rectangle([60, bot + 26, W - 60, bot + 108], 26, fill=(255, 255, 255), outline=LINE, width=2)
        d.text((W // 2, bot + 67), '🔒 ' if False else dom, font=F('sb', 34), fill=INK, anchor='mm')
        d.text((96, bot + 67), 'AA', font=F('sb', 30), fill=INK, anchor='lm'); d.text((W - 96, bot + 67), '↻', font=F('sb', 34), fill=INK, anchor='rm')
        return im
    return draw

# ---------- 3. Printouts (full) ----------
BILL1 = [("``(30)(A) The institution will, with respect to", None),
         ("each varsity sports team of the institution--", None),
         ("  ``(i) ensure that no more than 20 percent of", 'hl:no more than 20 percent'),
         ("  the student athletes on the official roster", 'circ:official roster'),
         ("  of such varsity sports team are international", None),
         ("  student athletes, or, in the case of such a", None),
         ("  varsity sports team with fewer than 10", None),
         ("  student athletes, no more than 1 international", 'hl2:no more than 1'),
         ("  student athlete is on such roster; and", None)]
BILL2 = [("``(iii) The term `international student", None),
         ("athlete' means a student enrolled at an", None),
         ("institution who is on a varsity sports team", None),
         ("of the institution and who--", None),
         ("  ``(I) is not a United States national or", None),
         ("  an alien lawfully admitted for permanent", 'hl:alien lawfully admitted for permanent'),
         ("  residency ...; or", 'hl2:residency'),
         ("  ``(II) is receiving, or has received, a", None),
         ("  salary, scholarship, or other form of", None),
         ("  financial assistance related to the", None),
         ("  student's athletic participation from an", None),
         ("  Olympic or Paralympic committee of a", 'circ:Olympic or Paralympic committee of a'),
         ("  foreign country.", 'circ2:foreign country')]
BGP = None
def printout(lines, notes, LS=84, top=140):
    def draw(t):
        global BGP; H = 1920
        if BGP is None: BGP = photo_bg(CAPITOL, W, H, (.42, .3), blur=24, dark=.45)
        im = BGP.copy()
        pw = 980; ph = 190 + len(lines) * LS + 110; pg = Image.new('RGB', (pw, ph), (247, 245, 239)); d = ImageDraw.Draw(pg)
        d.text((50, 50), 'S. 4668 — PROTECT COLLEGE SPORTS ACT OF 2026', font=F('xb', 30), fill=INK)
        d.text((50, 96), 'House amendment, Sec. 128 · passed Dec 20, 2026', font=F('md', 26), fill=(100, 100, 105))
        d.line([(50, 146), (pw - 50, 146)], fill=INK, width=3)
        fs = 31
        while max(F('mono', fs).getlength(x) for x, _ in lines) > pw - 100: fs -= 1
        f = F('mono', fs); pos = {}
        for i, (s, tag) in enumerate(lines):
            y = 190 + i * LS; d.text((50, y), s, font=f, fill=INK)
            if tag:
                kind, key = tag.split(':'); x0 = 50 + f.getlength(s[:s.index(key)]); pos[kind] = (x0, y, x0 + f.getlength(key), y + 40)
        lay = Image.new('RGBA', pg.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        hls = [k for k in ('hl', 'hl2') if k in pos]
        for j, k in enumerate(hls):
            u = ease((t - .9 - j * 1.1) / .45)
            if u > 0: x0, y0, x1, y1 = pos[k]; ld.rectangle([x0 - 8, y0, x0 - 8 + (x1 - x0 + 16) * u, y1 + 6], fill=(255, 228, 0, 125))
        cs = [k for k in ('circ', 'circ2') if k in pos]
        if cs:
            x0 = min(pos[k][0] for k in cs); x1 = max(pos[k][2] for k in cs); y0 = min(pos[k][1] for k in cs); y1 = max(pos[k][3] for k in cs)
            u = clamp((t - 2.6) / .6)
            if u > 0:
                cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 2; rx, ry = (x1 - x0) / 2 + 30, (y1 - y0) / 2 + 26; pts = []
                for j in range(int(90 * u) + 1):
                    a = -2.6 + 2 * math.pi * 1.07 * j / 90; wob = 1 + .035 * math.sin(j * .8)
                    pts.append((cx + rx * wob * math.cos(a), cy + ry * wob * math.sin(a)))
                if len(pts) > 1: ld.line(pts, fill=(215, 30, 30, 235), width=8, joint='curve')
        for (txt, anchor_k, dy, t0) in notes:      # red marker margin notes
            u = ease((t - t0) / .4)
            if u > 0 and anchor_k in pos:
                x0, y0, x1, y1 = pos[anchor_k]; fn = F('b', 27)
                ld.text((min(x0, pw - 60 - fn.getlength(txt)), y1 + dy), txt, font=fn, fill=(215, 30, 30, int(255 * u)))
        pg = Image.alpha_composite(pg.convert('RGBA'), lay)
        ImageDraw.Draw(pg).text((pw - 50, ph - 56), 'Source: GovInfo, S. 4668 (119th Congress)', font=F('md', 22), fill=(120, 120, 125), anchor='ra')
        v = ease(t / .5); pg = pg.rotate(-1.6 + 1.0 * (1 - v), expand=True, resample=Image.BICUBIC)
        shadowed(im, pg, ((W - pg.width) // 2, top + int(50 * (1 - v))), r=30, off=(10, 26), a=170, rad=4)
        return grain(im, 3, int(t * 30))
    return draw

# ---------- 4. Roster cards ----------
def person(d, cx, cy, s, col):
    d.ellipse([cx - .32 * s, cy - s, cx + .32 * s, cy - .36 * s], fill=col)
    d.rounded_rectangle([cx - .55 * s, cy - .28 * s, cx + .55 * s, cy + .62 * s], int(.4 * s), fill=col)
DOM, INTL = (174, 180, 190), AMBER
def roster_cap(t):
    H = 960; im = Image.new('RGB', (W, H), SYS); d = ImageDraw.Draw(im)
    card = Image.new('RGB', (980, 860), (255, 255, 255)); c = ImageDraw.Draw(card)
    c.text((50, 40), 'Varsity roster · 20 athletes', font=F('blk', 48), fill=INK)
    c.text((50, 104), 'Illustration of the 20% cap', font=F('md', 30), fill=GREY)
    intl = {2, 8, 11, 17}
    for i in range(20):
        r_, k = divmod(i, 5); cx = 140 + k * 175; cy = 270 + r_ * 130
        u = ease((t - .3 - i * .04) / .3); col = mix((255, 255, 255), INTL if i in intl else DOM, u)
        person(c, cx, cy + 30, 46, col)
    n = 4 if t > 1.6 else int(4 * clamp((t - .6) / 1.0))
    c.text((50, 730), f'{n} / 20 international', font=F('blk', 56), fill=INK)
    c.text((930, 742), '= the 20% cap', font=F('sb', 40), fill=AMBER, anchor='ra')
    # a 5th international tries to join -> red, blocked
    u = ease((t - 2.6) / .6)
    if u > 0:
        x = 1060 - 130 * u; shake = 10 * math.sin(t * 60) * clamp((t - 3.2) / .1) * (1 - clamp((t - 3.6) / .3))
        col = mix(INTL, RED, clamp((t - 3.2) / .2)); person(c, x + shake, 500, 40, col)
    v = ease((t - 3.4) / .35)
    if v > 0:
        s = '#5: over the cap'; fn = F('xb', 32); tw = fn.getlength(s)
        c.rounded_rectangle([930 - tw - 48, 96, 930, 152], 28, fill=mix((255, 255, 255), RED, v))
        c.text((930 - tw / 2 - 24, 124), s, font=fn, fill=(255, 255, 255), anchor='mm')
    card = rounded(card, 44); shadowed(im, card, (50, 50), a=60)
    return im

def roster_loop(t):
    H = 1920; im = Image.new('RGB', (W, H), SYS); d = ImageDraw.Draw(im); status_bar(d)
    card = Image.new('RGB', (980, 1180), (255, 255, 255)); c = ImageDraw.Draw(card)
    c.text((50, 44), 'His prediction', font=F('blk', 60), fill=INK)
    c.text((50, 120), 'Illustration, not a real roster', font=F('md', 30), fill=GREY)
    intl = [2, 8, 11, 17]; conv = {5: 'Refugee → green card', 13: 'Marriage → green card', 19: 'Citizenship'}
    for i in range(20):
        r_, k = divmod(i, 5); cx = 140 + k * 175; cy = 270 + r_ * 160
        if i in intl: col = INTL
        elif i in conv:
            j = sorted(conv).index(i); u = ease((t - 1.6 - j * 1.4) / .5); col = mix(INTL, DOM, u)
        else: col = DOM
        person(c, cx, cy + 30, 44, col)
        if i in conv:
            j = sorted(conv).index(i); v = ease((t - 1.6 - j * 1.4) / .35)
            if v > 0:
                s = conv[i]; fn = F('b', 24); tw = fn.getlength(s); x0 = min(max(cx - tw / 2 - 14, 20), 960 - tw - 28)
                c.rounded_rectangle([x0, cy + 84, x0 + tw + 28, cy + 122], 19, fill=mix((255, 255, 255), INK, v))
                c.text((x0 + 14, cy + 103), s, font=fn, fill=(255, 255, 255), anchor='lm')
    c.line([(50, 930), (930, 930)], fill=LINE, width=3)
    c.text((50, 960), '7 born abroad, 4 count', font=F('blk', 58), fill=INK)
    c.text((50, 1040), 'Green card or citizenship = not counted', font=fitf('Green card or citizenship = not counted', 'sb', 36, 880), fill=AMBER)
    c.text((50, 1096), 'Unless they were ever paid by a foreign Olympic committee', font=fitf('Unless they were ever paid by a foreign Olympic committee', 'md', 30, 880), fill=GREY)
    card = rounded(card, 48); s = .92 + .08 * back(t / .45)
    c2 = card.resize((int(980 * s), int(1180 * s)), Image.LANCZOS); shadowed(im, c2, ((W - c2.width) // 2, 150 + (1180 - c2.height) // 2), a=60)
    return im

# ---------- 5. Widget: 45% (full) ----------
def widget(t):
    H = 1920; yy = np.linspace(0, 1, H)[:, None, None]
    bg = (np.array([255, 196, 140]) * (1 - yy) + np.array([120, 110, 190]) * yy) * np.ones((1, W, 1))
    im = Image.fromarray(bg.astype(np.uint8)); d0 = ImageDraw.Draw(im); status_bar(d0, True)
    cw, ch = 940, 1000; card = Image.new('RGB', (cw, ch), (255, 255, 255)); d = ImageDraw.Draw(card)
    d.text((56, 50), 'NCAA D-I CROSS COUNTRY · 2026', font=F('b', 28), fill=GREY)
    d.text((56, 94), 'Top-5 scorers on the qualifying teams', font=fitf('Top-5 scorers on the qualifying teams', 'sb', 40, cw - 112), fill=INK)
    u = ease((t - .4) / 1.6); cx, cy, R = cw // 2, 470, 250
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=SYS, width=56)
    d.arc([cx - R, cy - R, cx + R, cy + R], -90, -90 + 360 * .45 * u, fill=AMBER, width=56)
    d.text((cx, cy - 20), f'{int(round(45 * u))}%', font=F('dblk', 150), fill=INK, anchor='mm')
    d.text((cx, cy + 90), 'international', font=F('sb', 40), fill=AMBER, anchor='mm')
    v = ease((t - 2.2) / .4)
    d.text((56, 790), '55% were American', font=F('xb', 44), fill=mix((255, 255, 255), INK, v))
    d.text((56, 860), 'Cross country only. Not a track number.', font=F('md', 32), fill=mix((255, 255, 255), GREY, v))
    card = rounded(card, 52); s = .9 + .1 * back(t / .45)
    c2 = card.resize((int(cw * s), int(ch * s)), Image.LANCZOS); shadowed(im, c2, ((W - c2.width) // 2, 230 + (ch - c2.height) // 2), a=90)
    d0.text((W - 48, 1300), 'Source: LetsRun analysis, via Canadian Running', font=F('md', 24), fill=(255, 255, 255), anchor='ra')
    return im

# ---------- 6. Notes: what the bill says (split) ----------
def notes(t):
    H = 960; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    d.text((48, 40), '‹ Notes', font=F('sb', 38), fill=AMBER); d.text((W - 48, 40), 'Done', font=F('sb', 38), fill=AMBER, anchor='ra')
    d.text((70, 120), 'What Sec. 128 says', font=F('blk', 64), fill=INK)
    items = ['Max 20% international, per varsity team', 'Teams under 10: max 1', 'Green card holders don\u2019t count',
             'Paid by a foreign Olympic committee: counts', 'Every varsity sport, every school on federal aid', 'Starts July 1, 2029']
    for i, s in enumerate(items):
        u = ease((t - .5 - i * .9) / .35); y = 240 + i * 100
        if u <= 0: continue
        d.ellipse([72, y + 8, 112, y + 48], outline=mix(PAPER, AMBER, u), width=4)
        if t > .5 + i * .9 + .3: d.ellipse([80, y + 16, 104, y + 40], fill=AMBER)
        d.text((136, y + 2), s, font=fitf(s, 'md', 42, W - 200), fill=mix(PAPER, INK, u))
    d.text((W - 48, H - 46), 'Source: S. 4668 Sec. 128 · GovInfo', font=F('md', 22), fill=GREY, anchor='ra')
    return im

# ---------- 7. Calendar (split) ----------
def calendar(t):
    H = 960; im = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.text((56, 30), '‹ 2029', font=F('sb', 36), fill=RED); d.text((56, 80), 'July', font=F('blk', 76), fill=INK)
    for i, dn in enumerate('SMTWTFS'): d.text((100 + i * 147, 190), dn, font=F('sb', 28), fill=GREY, anchor='ma')
    for day in range(1, 32):
        idx = day - 1; r_, c_ = divmod(idx, 7); x = 100 + c_ * 147; y = 245 + r_ * 92   # July 1, 2029 = Sunday
        if day == 1 and t > .5:
            u = back((t - .5) / .3); rr = 38 * u
            d.ellipse([x - rr, y + 22 - rr, x + rr, y + 22 + rr], fill=RED); d.text((x, y + 22), '1', font=F('sb', 40), fill=(255, 255, 255), anchor='mm')
        else: d.text((x, y + 22), str(day), font=F('md', 38), fill=INK, anchor='mm')
    for i, (t0, a, b, col) in enumerate([(1.1, 'Jul 1, 2029', '20% cap takes effect', RED), (2.0, 'Right now', 'Passed Congress · not signed yet', BLUE)]):
        v = ease((t - t0) / .35)
        if v <= 0: continue
        y = 720 + i * 104
        d.rounded_rectangle([56, y, W - 56, y + 90], 18, fill=mix((255, 255, 255), SYS, v))
        d.rectangle([56, y + 14, 64, y + 76], fill=mix((255, 255, 255), col, v))
        d.text((90, y + 45), a, font=F('sb', 32), fill=mix((255, 255, 255), GREY, v), anchor='lm')
        d.text((330, y + 45), b, font=fitf(b, 'xb', 38, W - 420), fill=mix((255, 255, 255), INK, v), anchor='lm')
    return im

# ---------- 8. Poll sticker (split) ----------
def poll(t):
    H = 960; im = photo_bg(CAPITOL, W, H, (.42, .25), blur=26, dark=.3)
    u = back(t / .45); cw, ch = 820, 520
    card = Image.new('RGB', (cw, ch), (255, 255, 255)); d = ImageDraw.Draw(card)
    d.text((cw // 2, 90), 'Will coaches find', font=F('blk', 60), fill=INK, anchor='mm'); d.text((cw // 2, 166), 'loopholes?', font=F('blk', 60), fill=INK, anchor='mm')
    for j, s in enumerate(('Yes', 'No')):
        y = 240 + j * 120; d.rounded_rectangle([50, y, cw - 50, y + 96], 48, fill=SYS)
        d.text((cw // 2, y + 48), s, font=F('xb', 44), fill=(0, 122, 255) if j == 0 else RED, anchor='mm')
    card = rounded(card, 40)
    if u > 0: c2 = card.resize((int(cw * u), int(ch * u)), Image.LANCZOS); shadowed(im, c2, ((W - c2.width) // 2, 120 + (ch - c2.height) // 2), a=120)
    ImageDraw.Draw(im).text((W // 2, 760), 'Comment below', font=F('xb', 44), fill=(255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    return im

JOBS = {'vote': (5.6, 1920, vote),
        'fos': (5.7, 960, safari('fos', 960)), 'canrun': (4.7, 960, safari('canrun', 960)), 'time': (4.4, 960, safari('time', 960)),
        'nbc': (3.7, 960, safari('nbc', 960)), 'fox': (4.1, 1920, safari('fox', 1920)),
        'widget': (6.1, 1920, widget),
        'bill1': (9.1, 1920, printout(BILL1, [('= the 20% cap', 'hl', 2, 2.0), ('teams under 10', 'hl2', 2, 3.4)])),
        'bill2': (10.0, 1920, printout(BILL2, [('= green card holders', 'hl2', 2, 2.4), ('= still counts, even with a green card', 'circ2', 36, 3.6)], LS=76, top=90)),
        'roster_cap': (8.1, 960, roster_cap), 'roster_loop': (8.7, 1920, roster_loop),
        'notes': (9.6, 960, notes), 'calendar': (5.4, 960, calendar), 'poll': (3.5, 960, poll)}
if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS): render(n, *JOBS[n])
