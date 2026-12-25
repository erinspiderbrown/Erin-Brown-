"""PHONE-style cards for the Lyles photo-finish video (house style Dec 23, 2026): real-looking phone screens and paper,
Inter type, small grey "Source:" line, checked facts only (research.md). All 1080x1920 so they can go full-screen; nothing
sits in the caption band (y 1360-1580). Cue times come from the voice timeline, so each card lands on the spoken word.
usage: python3 gfx.py [name ...] -> cards/<name>.mp4 (+ cards/<name>.json with its start time on the video timeline)"""
import os, sys, math, json, subprocess, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
os.chdir(os.path.dirname(os.path.abspath(__file__)))

W, H, FPS = 1080, 1920, 30
IF = '/usr/share/fonts/opentype/inter/'
_f = {}
def F(w, s):
    k = (w, s)
    if k not in _f: _f[k] = ImageFont.truetype(IF + {'blk': 'Inter-Black.otf', 'xb': 'Inter-ExtraBold.otf', 'b': 'Inter-Bold.otf', 'sb': 'Inter-SemiBold.otf',
                                                     'md': 'Inter-Medium.otf', 'th': 'Inter-Thin.otf', 'lt': 'Inter-Light.otf', 'dblk': 'InterDisplay-Black.otf'}[w], s)
    return _f[k]
def ease(u): u = min(max(u, 0), 1); return 1 - (1 - u) ** 3
def back(u): u = min(max(u, 0), 1); c = 1.7; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def clamp(u): return min(max(u, 0), 1)
def mix(a, b, u): u = clamp(u); return tuple(int(x + (y - x) * u) for x, y in zip(a, b))
def fitf(s, w, size, maxw):
    while size > 12 and F(w, size).getlength(s) > maxw: size -= 2
    return F(w, size)

INK, GREY, PAPER = (20, 20, 22), (142, 142, 147), (250, 249, 246)
YEL, RED, GRN, BLUE = (227, 167, 47), (255, 59, 48), (52, 199, 89), (0, 122, 255)
CAP0, CAP1 = 1360, 1580          # caption band on full-screen shots: keep clear

TL = {p['lab']: p for p in json.load(open('work/timeline.json'))}
WD = json.load(open('work/words_final.json'))
norm = lambda s: re.sub(r"[^a-z0-9.]", '', s.lower()).strip('.')
def at(lab, word, nth=0):
    p = TL[lab]; hits = [w['s'] for w in WD if p['t0'] - .05 <= w['s'] <= p['t1'] + .05 and norm(w['w']) == norm(word)]
    assert len(hits) > nth, (lab, word); return hits[nth]

def grain(im, amt=4, seed=0):
    a = np.asarray(im, np.int16) + np.random.default_rng(seed).integers(-amt, amt + 1, (im.height, im.width, 1))
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
_bg = {}
def photo_bg(path, focus=(.5, .4), blur=0, dark=0.0):
    k = (path, focus, blur, dark)
    if k not in _bg:
        im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
        s = max(W / im.width, H / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
        x, y = int((im.width - W) * focus[0]), int((im.height - H) * focus[1]); im = im.crop((x, y, x + W, y + H))
        if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
        if dark: im = Image.blend(im, Image.new('RGB', im.size, (0, 0, 0)), dark)
        _bg[k] = im
    return _bg[k].copy()
def shadowed(base, card, xy, r=28, off=(0, 18), a=110):
    sh = Image.new('RGBA', (card.width + 4 * r, card.height + 4 * r), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([2 * r, 2 * r, 2 * r + card.width, 2 * r + card.height], 36, fill=(0, 0, 0, a))
    sh = sh.filter(ImageFilter.GaussianBlur(r)); base.paste(sh, (xy[0] - 2 * r + off[0], xy[1] - 2 * r + off[1]), sh)
    base.paste(card, xy, card if card.mode == 'RGBA' else None)
def rounded(im, rad):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], rad, fill=255)
    out = im.convert('RGBA'); out.putalpha(m); return out
def source(d, s, light=True):
    d.text((W - 44, H - 64), s, font=F('md', 24), fill=GREY if light else (205, 205, 210), anchor='ra')
def status(d, dark=False):
    c = (255, 255, 255) if dark else INK
    d.text((74, 44), '9:41', font=F('sb', 36), fill=c)
    for i in range(4): d.rounded_rectangle([W - 210 + i * 16, 66 - i * 6, W - 200 + i * 16, 78], 2, fill=c)
    d.rounded_rectangle([W - 132, 52, W - 72, 80], 8, outline=c, width=3); d.rectangle([W - 126, 58, W - 90, 74], fill=c)

def notes_head(d, title, date):
    status(d); d.text((48, 110), '‹ Notes', font=F('sb', 40), fill=YEL); d.text((W - 48, 110), 'Done', font=F('sb', 40), fill=YEL, anchor='ra')
    d.text((W // 2, 190), date, font=F('md', 28), fill=GREY, anchor='ma'); d.text((70, 250), title, font=fitf(title, 'blk', 66, W - 140), fill=INK)

# ---------------- results: Paris final, Notes list (2a-2c) ----------------
RES = [('1', 'Noah Lyles', 'USA', '9.79', '.784'), ('2', 'Kishane Thompson', 'JAM', '9.79', '.789'), ('3', 'Fred Kerley', 'USA', '9.81', ''),
       ('4', 'Akani Simbine', 'RSA', '9.82', ''), ('5', 'Marcell Jacobs', 'ITA', '9.85', ''), ('6', 'Letsile Tebogo', 'BOT', '9.86', ''),
       ('7', 'Kenny Bednarek', 'USA', '9.88', ''), ('8', 'Oblique Seville', 'JAM', '9.91', '')]
def results(t, c):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    notes_head(d, "Paris 2024 · Men's 100m final", 'August 4, 2024')
    d.text((70, 340), 'Stade de France · wind +1.0', font=F('md', 36), fill=GREY)
    for i, (pl, nm, cty, tm, th) in enumerate(RES):
        u = ease((t - .2 - i * .12) / .3)
        if u <= 0: continue
        y = 430 + i * 112; col = mix(PAPER, INK, u)
        hi = (i == 7 and t > c['last']) or (i == 2 and t > c['third'] and t < c['last'])
        if hi: d.rounded_rectangle([50, y - 14, W - 50, y + 86], 18, fill=(255, 241, 180))
        d.text((70, y), pl, font=F('b', 46), fill=mix(PAPER, GREY, u))
        d.text((140, y), nm, font=F('sb', 46), fill=col); d.text((140 + F('sb', 46).getlength(nm) + 18, y + 10), cty, font=F('md', 32), fill=mix(PAPER, GREY, u))
        d.text((W - 70, y), tm, font=F('xb', 50), fill=col, anchor='ra')
        if i < 7: d.line([(140, y + 92), (W - 50, y + 92)], fill=(228, 226, 220), width=2)
    v = ease((t - c['under']) / .35)
    if v > 0:                                   # stays above the caption band (y < 1360)
        y = 430 + 8 * 112 - 4
        d.rounded_rectangle([50, y, W - 50, y + 150], 24, fill=mix(PAPER, GRN, v))
        d.text((W // 2, y + 50), '1st to 8th: just 0.12 s', font=F('xb', 52), fill=(255, 255, 255), anchor='mm')
        d.text((W // 2, y + 112), 'smallest ever in an Olympic or World 100m final', font=F('sb', 32), fill=mix(GRN, (255, 255, 255), v), anchor='mm')
    source(d, 'Source: World Athletics · Track & Field News')
    return im

# ---------------- stopwatch: 9.784 v 9.789 (2b) ----------------
def stopwatch(t, c):
    im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im); status(d, True)
    T = 9.789 * ease(clamp((t - .1) / 1.0)) ** .8 if t < c['k'] else 9.789
    shown = min(T, 9.784) if t < c['k'] else 9.789
    d.text((W // 2, 360), f'00:{shown:06.3f}', font=F('th', 170), fill=(255, 255, 255), anchor='mm')
    stopped = t >= c['k']
    for cx, lab, fill, tc in ((210, 'Lap' if not stopped else 'Reset', (51, 51, 51), (255, 255, 255)),
                              (W - 210, 'Stop' if not stopped else 'Start', (58, 18, 16) if not stopped else (14, 48, 22), RED if not stopped else GRN)):
        d.ellipse([cx - 92, 520, cx + 92, 704], fill=fill); d.ellipse([cx - 82, 530, cx + 82, 694], outline=(0, 0, 0), width=4)
        d.text((cx, 612), lab, font=F('md', 40), fill=tc, anchor='mm')
    laps = [('Noah Lyles', '9.784', c['n'], GRN), ('Kishane Thompson', '9.789', c['k'], RED)]
    for i, (nm, tm, t0, col) in enumerate(laps):
        v = ease((t - t0) / .3)
        if v <= 0: continue
        y = 790 + i * 104; d.line([(60, y), (W - 60, y)], fill=(44, 44, 46), width=2)
        d.text((60, y + 28), nm, font=F('md', 44), fill=mix((0, 0, 0), (255, 255, 255), v))
        d.text((W - 60, y + 28), tm, font=F('md', 44), fill=mix((0, 0, 0), col, v), anchor='ra')
    if t > c['k']: d.line([(60, 998), (W - 60, 998)], fill=(44, 44, 46), width=2)
    v = ease((t - c['k'] - .5) / .35)
    if v > 0:
        d.text((W // 2, 1110), 'difference  0.005', font=F('sb', 54), fill=mix((0, 0, 0), (255, 214, 10), v), anchor='mm')
    u = ease((t - c['board']) / .35)
    if u > 0:
        d.rounded_rectangle([90, 1190, W - 90, 1330], 26, fill=mix((0, 0, 0), (28, 28, 30), u))
        d.text((W // 2, 1228), 'Official, rounded up to 0.01', font=F('md', 30), fill=mix((0, 0, 0), GREY, u), anchor='mm')
        d.text((W // 2, 1284), '9.79     9.79', font=F('xb', 58), fill=mix((0, 0, 0), (255, 255, 255), u), anchor='mm')
    source(d, 'Source: World Athletics (thousandths from the photo finish)', light=False)
    return im

# ---------------- reaction: widget list (3a) ----------------
RT = [('Fred Kerley', .108), ('Marcell Jacobs', .114), ('Akani Simbine', .149), ('Kenny Bednarek', .163), ('Oblique Seville', .171),
      ('Kishane Thompson', .176), ('Letsile Tebogo', .178), ('Noah Lyles', .178)]
def reaction(t, c):
    im = photo_bg('broll/wc_stade_paris2024.jpg', (.5, .5), blur=28, dark=.35); d = ImageDraw.Draw(im)
    u = back((t - .05) / .45); cw, ch = 940, 1120
    card = Image.new('RGB', (cw, ch), (255, 255, 255)); dc = ImageDraw.Draw(card)
    dc.text((56, 50), 'REACTION TIME · PARIS 100m FINAL', font=F('xb', 30), fill=GREY)
    dc.text((56, 96), 'Time to push off the blocks', font=F('sb', 40), fill=INK)
    for i, (nm, v) in enumerate(RT):
        y = 190 + i * 104; p = ease((t - .4 - i * .1) / .4)
        lys, ker = nm == 'Noah Lyles', nm == 'Fred Kerley'
        col = RED if (lys and t > c['lyles']) else GRN if (ker and t > c['kerley']) else (200, 200, 205)
        dc.text((56, y), nm, font=F('sb' if (lys or ker) else 'md', 36), fill=INK)
        bx0, bx1 = 420, 420 + int(360 * (v - .08) / .1 * p)
        dc.rounded_rectangle([bx0, y + 6, max(bx0 + 8, bx1), y + 40], 10, fill=col)
        dc.text((cw - 56, y), f'{v:.3f}', font=F('b', 36), fill=INK, anchor='ra')
    for lab, key, colr, y in (('joint slowest', 'lyles', RED, 190 + 7 * 104 + 56), ('fastest', 'kerley', GRN, 190 + 56)):
        v = ease((t - c[key]) / .3)
        if v > 0: dc.text((cw - 56, y), lab, font=F('sb', 28), fill=mix((255, 255, 255), colr, v), anchor='ra')
    card = rounded(card, 48)
    if u > 0:
        sc = .85 + .15 * u; c2 = card.resize((int(cw * sc), int(ch * sc)), Image.LANCZOS)
        shadowed(im, c2, ((W - c2.width) // 2, 170 + (ch - c2.height) // 2))
    source(d, 'Source: World Athletics results · Track & Field News', light=False)
    return im

# ---------------- track: places at 40 / 50 / 90 m / line (3b-3d) ----------------
LANES = {2: 'Bednarek', 3: 'Kerley', 4: 'Thompson', 5: 'Simbine', 6: 'Seville', 7: 'Lyles', 8: 'Tebogo', 9: 'Jacobs'}
# metres behind the leader (illustrative spacing; the ORDER is from LetsRun 40 m, T&FN 50 m / 90 m, and the result)
GAP = {'40': {'Thompson': 0, 'Jacobs': .05, 'Kerley': .15, 'Simbine': .3, 'Tebogo': .4, 'Bednarek': .45, 'Seville': .5, 'Lyles': .62},
       '50': {'Thompson': 0, 'Kerley': .2, 'Jacobs': .27, 'Simbine': .35, 'Tebogo': .45, 'Seville': .5, 'Lyles': .55, 'Bednarek': .65},
       '90': {'Thompson': 0, 'Lyles': .15, 'Kerley': .22, 'Simbine': .32, 'Jacobs': .5, 'Tebogo': .56, 'Bednarek': .7, 'Seville': .95},
       'line': {'Lyles': 0, 'Thompson': .05, 'Kerley': .25, 'Simbine': .36, 'Jacobs': .62, 'Tebogo': .72, 'Bednarek': .9, 'Seville': 1.2}}
LAB = {'40': ('40 m', 'Lyles: 8th, dead last'), '50': ('50 m', 'Lyles: 7th · Thompson leads'), '90': ('90 m', 'Thompson still leads · Lyles 2nd'),
       'line': ('Finish', 'Lyles by 0.005')}
TRK = None
def trackbg():
    global TRK
    if TRK is None:
        rng = np.random.default_rng(3); a = np.zeros((H, W, 3), np.float32) + np.array([176, 70, 48], np.float32)
        a += rng.normal(0, 9, (H, W, 1)); TRK = Image.fromarray(a.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6))
    return TRK.copy()
def track(t, c):
    im = trackbg(); d = ImageDraw.Draw(im)
    ph = ['40', '50', '90', 'line']; ts = [c[p] for p in ph]
    k = max([i for i, x in enumerate(ts) if t >= x - .3] or [0]); u = ease((t - (ts[k] - .3)) / .6)
    a, b = GAP[ph[max(0, k - 1)]], GAP[ph[k]]
    top, lh = 290, 92
    for i in range(9): d.line([(0, top + i * lh), (W, top + i * lh)], fill=(245, 240, 232), width=5)
    lead_x = 900; sc = 480                       # px per metre behind the leader
    if ph[k] == 'line' and u > .3:               # finish line drawn at the leader
        d.line([(lead_x + 34, top), (lead_x + 34, top + 8 * lh)], fill=(255, 255, 255), width=8)
    for j, (ln, nm) in enumerate(sorted(LANES.items())):
        g = a[nm] + (b[nm] - a[nm]) * u; x = lead_x - g * sc; y = top + j * lh + lh // 2
        hl = nm in ('Lyles', 'Thompson'); col = (255, 214, 10) if nm == 'Lyles' else (0, 155, 72) if nm == 'Thompson' else (250, 246, 240)
        d.ellipse([x - 30, y - 30, x + 30, y + 30], fill=col, outline=(20, 20, 20), width=4)
        f = F('xb' if hl else 'sb', 34 if hl else 28); d.text((x - 46, y), nm, font=f, fill=(255, 255, 255), anchor='rm')
        d.text((22, y), str(ln), font=F('sb', 26), fill=(245, 220, 210), anchor='lm')
    t1, t2 = LAB[ph[k]]
    d.rounded_rectangle([50, 1080, W - 50, 1320], 30, fill=(18, 18, 20))
    d.text((90, 1100), t1, font=F('blk', 96), fill=(255, 255, 255))
    d.text((90, 1220), t2, font=fitf(t2, 'sb', 48, W - 180), fill=(255, 214, 10))
    d.rounded_rectangle([50, 120, W - 50, 240], 26, fill=(18, 18, 20))
    d.text((W // 2, 180), 'Paris 100m final · who leads where', font=F('sb', 40), fill=(255, 255, 255), anchor='mm')
    d.text((W - 44, H - 100), 'Order: LetsRun (40 m), Track & Field News (50, 90 m)', font=F('md', 24), fill=(255, 225, 215), anchor='ra')
    d.text((W - 44, H - 64), 'Gaps illustrative, not measured', font=F('md', 24), fill=(255, 225, 215), anchor='ra')
    return grain(im, 4, int(t * 30))

# ---------------- torso: rulebook printout with highlighter + marker (4b) ----------------
def torso(t, c):
    im = photo_bg('broll/wc_finish_kalevan2018.jpg', (.5, .5), blur=18, dark=.45)
    pw, ph = 960, 1060; pg = Image.new('RGB', (pw, ph), (247, 245, 239)); d = ImageDraw.Draw(pg)
    d.text((60, 60), 'WORLD ATHLETICS', font=F('xb', 34), fill=INK); d.text((60, 106), 'Technical Rules · TR 18 The Finish', font=F('md', 30), fill=(90, 90, 95))
    d.line([(60, 166), (pw - 60, 166)], fill=INK, width=3)
    d.text((60, 200), '18.2', font=F('b', 40), fill=INK)
    txt = ['The athletes shall be placed in the order', 'in which any part of their bodies (i.e.', 'torso, as distinguished from the head,',
           'neck, arms, legs, hands or feet) reaches', 'the vertical plane of the nearer edge', 'of the finish line.']
    fy = F('md', 42); pos = {}
    for i, s in enumerate(txt):
        y = 270 + i * 72; d.text((60, y), s, font=fy, fill=INK)
        for key in ('torso,', 'head,', 'neck, arms, legs, hands or feet)'):
            if key in s: xs = 60 + fy.getlength(s[:s.index(key)]); pos[key] = (xs, y, xs + fy.getlength(key), y + 52)
    lay = Image.new('RGBA', pg.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    u = ease((t - c['torso']) / .4)
    if u > 0: x0, y0, x1, y1 = pos['torso,']; ld.rectangle([x0 - 8, y0 + 2, x0 - 8 + (x1 - x0 + 4) * u, y1 + 6], fill=(255, 230, 0, 130))
    for k2, key in enumerate(['head,', 'neck, arms, legs, hands or feet)']):
        u = clamp((t - c['not'] - k2 * .6) / .6)
        if u > 0:
            x0, y0, x1, y1 = pos[key]; x1 -= 18 if key.endswith(',') else 18
            ld.line([(x0, (y0 + y1) / 2 + 6), (x0 + (x1 - x0) * u, (y0 + y1) / 2 + 2)], fill=(220, 30, 30, 235), width=7)
    u = clamp((t - c['chest']) / .5)
    if u > 0:
        x0, y0, x1, y1 = pos['torso,']; cx, cy = (x0 + x1) / 2 - 8, (y0 + y1) / 2 + 4; rx, ry = (x1 - x0) / 2 + 30, 46; pts = []
        for j in range(int(80 * u) + 1):
            a = -2.6 + 2 * math.pi * 1.08 * j / 80; wob = 1 + .04 * math.sin(j * .9); pts.append((cx + rx * wob * math.cos(a), cy + ry * wob * math.sin(a)))
        if len(pts) > 1: ld.line(pts, fill=(220, 30, 30, 235), width=9, joint='curve')
    pg = Image.alpha_composite(pg.convert('RGBA'), lay); d2 = ImageDraw.Draw(pg)
    d2.text((pw - 60, ph - 60), 'Book C2.1 · Technical Rules', font=F('md', 22), fill=(120, 120, 125), anchor='ra')
    v = ease(t / .5); pg = pg.rotate(-1.8 + 1.0 * (1 - v), expand=True, resample=Image.BICUBIC)
    shadowed(im, pg, ((W - pg.width) // 2, 200 + int(60 * (1 - v))), r=30, off=(10, 26), a=160)
    return grain(im, 3, int(t * 30))

# ---------------- camera: widget (4c) ----------------
def camera(t, c):
    im = photo_bg('broll/wc_photofinish_ricoh1964_a.jpg', (.5, .5), blur=26, dark=.4); d = ImageDraw.Draw(im)
    u = back((t - .05) / .45); cw, ch = 920, 940
    card = Image.new('RGB', (cw, ch), (255, 255, 255)); dc = ImageDraw.Draw(card)
    dc.text((56, 50), 'PHOTO-FINISH CAMERA · PARIS 2024', font=F('xb', 30), fill=GREY)
    dc.text((56, 96), "OMEGA Scan'O'Vision Ultimate", font=F('sb', 42), fill=INK)
    n = int(40000 * ease(clamp((t - c['num'] + .3) / .9)))
    dc.text((50, 170), f'{n:,}', font=F('dblk', 220), fill=INK)
    dc.text((56, 430), 'images per second (max)', font=F('sb', 48), fill=INK)
    v = ease((t - c['line']) / .4)
    if v > 0:
        dc.line([(56, 540), (cw - 56, 540)], fill=(230, 230, 232), width=3)
        # one-pixel-wide slit view: the camera only sees the line
        for i in range(40): dc.rectangle([56 + i * 20, 590, 56 + i * 20 + 14, 790], fill=mix((255, 255, 255), (60, 60, 64) if i % 7 else BLUE, v))
        dc.text((56, 820), 'Line-scan camera · aimed along the line', font=F('sb', 40), fill=mix((255, 255, 255), INK, v))
    card = rounded(card, 48)
    if u > 0:
        sc = .85 + .15 * u; c2 = card.resize((int(cw * sc), int(ch * sc)), Image.LANCZOS)
        shadowed(im, c2, ((W - c2.width) // 2, 250 + (ch - c2.height) // 2))
    source(d, 'Source: OMEGA via heise, Axios · rate used in this race not published', light=False)
    return im

# ---------------- inches: estimate (5a-5b) ----------------
def inches(t, c):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    notes_head(d, 'How far is 0.005 seconds?', 'my math · estimate')
    rows = [('Average speed', '100 m ÷ 9.784 s = 10.2 m/s'), ('Top speed', '43.5 km/h = 12.1 m/s'), ('× 0.005 s', '5.1 cm to 6.0 cm')]
    for i, (a, b) in enumerate(rows):
        v = ease((t - .3 - i * .5) / .35)
        if v <= 0: continue
        y = 380 + i * 96; d.text((70, y), a, font=F('md', 40), fill=mix(PAPER, GREY, v)); d.text((W - 70, y), b, font=F('sb', 42), fill=mix(PAPER, INK, v), anchor='ra')
    v = ease((t - c['two']) / .4)
    if v > 0:
        d.rounded_rectangle([50, 690, W - 50, 800], 24, fill=mix(PAPER, (255, 214, 10), v))
        d.text((W // 2, 745), '≈ 2 inches', font=F('blk', 64), fill=INK, anchor='mm')
    # ruler + phone width (a 6.1-inch phone is about 2.8 in wide)
    v = ease((t - c['phone']) / .5)
    ppi = 260; x0, y0 = 120, 900
    d.rectangle([x0 - 20, y0, x0 + 3.2 * ppi + 20, y0 + 90], fill=(240, 222, 160))
    for k in range(0, 33):
        x = x0 + k * ppi / 10; hh = 50 if k % 10 == 0 else 28 if k % 5 == 0 else 16
        d.line([(x, y0), (x, y0 + hh)], fill=INK, width=3 if k % 10 == 0 else 2)
        if k % 10 == 0: d.text((x, y0 + 56), str(k // 10), font=F('sb', 28), fill=INK, anchor='ma')
    u = ease((t - c['two']) / .6)
    d.rectangle([x0, y0 + 110, x0 + 2.2 * ppi * u, y0 + 150], fill=RED)
    d.text((x0, y0 + 166), '0.005 s ≈ 2 inches (5–6 cm)', font=F('sb', 34), fill=mix(PAPER, RED, u))
    if v > 0:
        pw_ = 2.8 * ppi; d.rounded_rectangle([x0, y0 - 40 - 20, x0 + pw_ * v, y0 - 20], 14, outline=mix(PAPER, INK, v), width=5)
        d.text((x0 + 2.8 * ppi + 10, y0 - 40), 'phone', font=F('sb', 30), fill=mix(PAPER, INK, v), anchor='lm') if v > .9 else None
    d.text((70, 1250), 'Estimate: speed × 0.005 s. Not an official figure.', font=F('md', 30), fill=GREY)
    source(d, 'Speeds: World Athletics result, BBC/OMEGA data · phone ≈ 2.8 in wide')
    return im

# ---------------- ties: Notes list (7b-7c) ----------------
def ties(t, c):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    notes_head(d, 'When they shared it', 'ties at the Olympics')
    items = [(c['hj'], 'TOKYO 2020 · HIGH JUMP', 'Mutaz Barshim (QAT)', 'Gianmarco Tamberi (ITA)', 'both 2.37 m · Aug 1, 2021', GRN),
             (c['swim'], 'RIO 2016 · 100m BUTTERFLY', 'Phelps · le Clos · Cseh', '', 'all 51.14 · 3-way silver tie', BLUE)]
    for i, (t0, hd, l1, l2, res, col) in enumerate(items):
        v = ease((t - t0) / .4)
        if v <= 0: continue
        y = 400 + i * 420 + int(30 * (1 - v))
        d.rounded_rectangle([50, y, W - 50, y + 360], 28, fill=mix(PAPER, (255, 255, 255), v))
        d.rectangle([50, y + 30, 62, y + 330], fill=mix(PAPER, col, v))
        d.text((96, y + 34), hd, font=F('xb', 32), fill=mix(PAPER, GREY, v))
        d.text((96, y + 92), l1, font=fitf(l1, 'sb', 50, W - 200), fill=mix(PAPER, INK, v))
        if l2: d.text((96, y + 158), l2, font=F('sb', 50), fill=mix(PAPER, INK, v))
        d.text((96, y + 260), res, font=F('xb', 52), fill=mix(PAPER, col, v))
    source(d, 'Source: World Athletics · Olympedia · AP')
    return im

# ---------------- felix: results printout + what happened (8a-8d) ----------------
def felix(t, c):
    im = photo_bg('broll/wc_felix_2021.jpg', (.5, .35), blur=18, dark=.5)
    pw, ph = 960, 1110; pg = Image.new('RGB', (pw, ph), (247, 245, 239)); d = ImageDraw.Draw(pg)
    d.text((60, 56), "2012 U.S. OLYMPIC TRIALS", font=F('xb', 36), fill=INK)
    d.text((60, 106), "Women's 100m final · June 23, 2012 · Eugene", font=F('md', 30), fill=(90, 90, 95))
    d.line([(60, 160), (pw - 60, 160)], fill=INK, width=3)
    rows = [('3=', 'Allyson Felix', '11.068'), ('3=', 'Jeneba Tarmoh', '11.068')]
    fy = F('sb', 46); pos = {}
    for i, (pl, nm, tm) in enumerate(rows):
        y = 200 + i * 96; d.text((60, y), pl, font=F('b', 46), fill=INK); d.text((170, y), nm, font=fy, fill=INK)
        d.text((pw - 60, y), tm, font=fy, fill=INK, anchor='ra'); pos[i] = (pw - 60 - fy.getlength(tm), y, pw - 60, y + 56)
    lay = Image.new('RGBA', pg.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    for i in range(2):
        u = ease((t - c['same'] - i * .3) / .4)
        if u > 0: x0, y0, x1, y1 = pos[i]; ld.rectangle([x0 - 10, y0 + 2, x0 - 10 + (x1 - x0 + 20) * u, y1 + 6], fill=(255, 230, 0, 130))
    u = clamp((t - c['thou']) / .5)
    if u > 0:
        cx, cy = (pos[0][0] + pos[0][2]) / 2, (pos[0][1] + pos[1][3]) / 2; rx, ry = (pos[0][2] - pos[0][0]) / 2 + 36, 120; pts = []
        for j in range(int(80 * u) + 1):
            a = -2.6 + 2 * math.pi * 1.08 * j / 80; wob = 1 + .03 * math.sin(j * .9); pts.append((cx + rx * wob * math.cos(a), cy + ry * wob * math.sin(a)))
        if len(pts) > 1: ld.line(pts, fill=(220, 30, 30, 235), width=9, joint='curve')
    pg = Image.alpha_composite(pg.convert('RGBA'), lay); d = ImageDraw.Draw(pg)
    d.line([(60, 420), (pw - 60, 420)], fill=(210, 208, 200), width=2)
    ev = [(c['three'], 'Shown 3rd: Tarmoh, then a dead heat on review', INK), (c['rule'], 'USATF had no tiebreak rule on the books', INK),
          (c['runoff'], 'Run-off scheduled for July 2', INK), (c['out'], 'Tarmoh withdraws · Felix runs in London', (200, 30, 30))]
    for i, (t0, s, col) in enumerate(ev):
        v = ease((t - t0) / .35)
        if v <= 0: continue
        y = 460 + i * 130; d.ellipse([60, y + 14, 84, y + 38], fill=mix((247, 245, 239), col, v))
        d.text((110, y), s, font=fitf(s, 'sb', 42, pw - 170), fill=mix((247, 245, 239), col, v))
    d.text((pw - 60, ph - 56), 'Source: CBS Sports · ABC News · CS Monitor', font=F('md', 22), fill=(120, 120, 125), anchor='ra')
    v = ease(t / .5); pg = pg.rotate(1.6 - 1.0 * (1 - v), expand=True, resample=Image.BICUBIC)
    shadowed(im, pg, ((W - pg.width) // 2, 190 + int(60 * (1 - v))), r=30, off=(10, 26), a=160)
    return grain(im, 3, int(t * 30))

# ---------------- worlds25: Notes (10a-10b) ----------------
def worlds25(t, c):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    notes_head(d, "Tokyo 2025 Worlds · Men's 100m", 'September 14, 2025')
    rows = [(c['silver'], '1', 'Oblique Seville', 'JAM', '9.77', (212, 160, 23)), (c['silver'], '2', 'Kishane Thompson', 'JAM', '9.82', (140, 140, 150)),
            (c['bronze'], '3', 'Noah Lyles', 'USA', '9.89', (176, 110, 60))]
    for i, (t0, pl, nm, cty, tm, col) in enumerate(rows):
        v = ease((t - t0 - i * .12) / .35)
        if v <= 0: continue
        y = 400 + i * 130
        if nm == 'Kishane Thompson': d.rounded_rectangle([50, y - 18, W - 50, y + 96], 18, fill=mix(PAPER, (255, 241, 180), v))
        d.ellipse([70, y + 6, 118, y + 54], fill=mix(PAPER, col, v)); d.text((94, y + 30), pl, font=F('b', 30), fill=(255, 255, 255), anchor='mm')
        d.text((150, y), nm, font=F('sb', 50), fill=mix(PAPER, INK, v)); d.text((W - 70, y), tm, font=F('xb', 54), fill=mix(PAPER, INK, v), anchor='ra')
    v = ease((t - c['pb']) / .4)
    if v > 0:
        d.rounded_rectangle([50, 860, W - 50, 1060], 28, fill=mix(PAPER, (18, 18, 20), v))
        d.text((96, 890), 'Kishane Thompson · personal best', font=F('sb', 38), fill=mix((18, 18, 20), (200, 200, 205), v))
        d.text((96, 945), '9.75', font=F('blk', 84), fill=mix((18, 18, 20), (255, 255, 255), v))
        d.text((360, 975), 'Kingston, June 27, 2025', font=F('sb', 38), fill=mix((18, 18, 20), (255, 214, 10), v))
    source(d, 'Source: World Athletics')
    return im

def J(start, dur, f, cues): return (start, dur, f, {k: v - start for k, v in cues.items()})
JOBS = {
 'results':   J(at('2a', 'All') - .3, 30.6, results, dict(under=at('2a', 'under'), third=at('2c', 'third,'), last=at('2c', 'last?'))),
 'stopwatch': J(TL['2b']['t0'] - .2, 8.6, stopwatch, dict(n=at('2b', '9.784.'), k=at('2b', '9.789.'), board=at('2b', 'board'))),
 'reaction':  J(at('3a', 'slowest') - .4, 6.4, reaction, dict(lyles=at('3a', '0.178.'), kerley=at('3a', '0.108.'))),
 'track':     J(TL['3b']['t0'] - .2, TL['3d']['t1'] - TL['3b']['t0'] + 1.2, track, {'40': at('3b', '40'), '50': at('3b', '50'), '90': at('3d', '90.'), 'line': at('3d', 'dipped.')}),
 'torso':     J(TL['4b']['t0'] - .2, 9.6, torso, dict(torso=at('4b', 'torso'), **{'not': at('4b', 'Not')}, chest=at('4b', 'chest.'))),
 'camera':    J(at('4c', 'camera') - .3, 9.6, camera, dict(num=at('4c', '40,000'), line=at('4c', 'stare'))),
 'inches':    J(TL['5a']['t0'] - .2, TL['5b']['t1'] - TL['5a']['t0'] + 1.8, inches, dict(two=at('5a', 'inches.'), phone=at('5b', 'phone.'))),
 'ties':      J(at('7b', 'high') - .3, TL['7c']['t1'] - at('7b', 'high') + 1.0, ties, dict(hj=at('7b', 'Mutaz'), swim=at('7c', 'Rio,'))),
 'felix':     J(at('8a', 'Allyson') - .4, TL['8d']['t1'] - at('8a', 'Allyson') + 1.2, felix,
                dict(same=at('8b', 'time,'), thou=at('8b', 'thousandth.'), three=at('8b', 'three'), rule=at('8c', 'rule'), runoff=at('8d', 'set'), out=at('8d', 'pulled'))),
 'worlds25':  J(at('10a', 'World') - .3, TL['10b']['t1'] - at('10a', 'World') + .8, worlds25,
                dict(silver=at('10a', 'silver'), bronze=at('10a', 'bronze,'), pb=at('10b', '9.75'), gold=at('10b', 'gold.'))),
}

def render(name):
    start, dur, f, cues = JOBS[name]; out = f'cards/{name}.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                          '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out], stdin=subprocess.PIPE)
    for i in range(int(round(dur * FPS))): p.stdin.write(f(i / FPS, cues).convert('RGB').tobytes())
    p.stdin.close(); p.wait()
    json.dump(dict(start=round(start, 3), dur=round(dur, 3)), open(f'cards/{name}.json', 'w'))
    print('wrote', out, round(start, 2), round(dur, 2))

if __name__ == '__main__':
    if sys.argv[1:2] == ['--still']:          # quick check: python3 gfx.py --still name t
        n, tt = sys.argv[2], float(sys.argv[3]); s, d_, f, cu = JOBS[n]; f(tt, cu).convert('RGB').save(f'work/still_{n}.png'); sys.exit()
    for n in (sys.argv[1:] or JOBS): render(n)
