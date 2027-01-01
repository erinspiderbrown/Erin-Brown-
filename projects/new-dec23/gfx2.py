"""PHONE-style cards (Dec 23, 2026 rework: owner said the FUTURE cards "look Claude asf"). Each card looks like something
on a phone or a real object (Notes, a track, a widget, Stopwatch, a printout with marker, Calendar), not a HUD.
Facts as in NOTES.md (Irish Times Oct 18 2026; Marathon Handbook / The Stride Report Dec 2026 quoting the ADAK register;
LetsRun Jul 2024 for Ingebrigtsen 3:26.73). Usage: python3 gfx2.py [name ...] -> gfx2/<name>.mp4"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

W, FPS = 1080, 30
IF = '/usr/share/fonts/opentype/inter/'
_f = {}
def F(w, s):
    k = (w, s)
    if k not in _f: _f[k] = ImageFont.truetype(IF + {'blk': 'Inter-Black.otf', 'xb': 'Inter-ExtraBold.otf', 'sb': 'Inter-SemiBold.otf',
                                                     'md': 'Inter-Medium.otf', 'lt': 'Inter-Light.otf', 'th': 'Inter-Thin.otf',
                                                     'dblk': 'InterDisplay-Black.otf'}[w], s)
    return _f[k]
def ease(u): u = min(max(u, 0), 1); return 1 - (1 - u) ** 3
def back(u): u = min(max(u, 0), 1); c = 1.7; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def clamp(u): return min(max(u, 0), 1)
def mix(a, b, u): return tuple(int(x + (y - x) * u) for x, y in zip(a, b))
def fitf(s, w, size, maxw):
    while size > 12 and F(w, size).getlength(s) > maxw: size -= 2
    return F(w, size)

INK, GREYT, PAPER = (20, 20, 22), (142, 142, 147), (250, 249, 246)
YEL, RED, GRN = (227, 167, 47), (255, 59, 48), (52, 199, 89)

def grain(im, amt=6, seed=0):
    a = np.asarray(im, np.int16) + np.random.default_rng(seed).integers(-amt, amt + 1, (im.height, im.width, 1))
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def render(name, dur, H, draw):
    os.makedirs('gfx2', exist_ok=True); out = f'gfx2/{name}.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                          '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out], stdin=subprocess.PIPE)
    for i in range(int(round(dur * FPS))):
        im = draw(i / FPS); p.stdin.write(im.convert('RGB').tobytes())
    p.stdin.close(); p.wait(); print('wrote', out)

def photo_bg(path, w, h, focus=(.5, .4), blur=0, dark=0.0):
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    s = max(w / im.width, h / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x, y = int((im.width - w) * focus[0]), int((im.height - h) * focus[1]); im = im.crop((x, y, x + w, y + h))
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if dark: im = Image.blend(im, Image.new('RGB', im.size, (0, 0, 0)), dark)
    return im

def shadowed(base, card, xy, r=28, off=(0, 18), a=110):
    sh = Image.new('RGBA', (card.width + 4 * r, card.height + 4 * r), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([2 * r, 2 * r, 2 * r + card.width, 2 * r + card.height], 36, fill=(0, 0, 0, a))
    sh = sh.filter(ImageFilter.GaussianBlur(r))
    base.paste(sh, (xy[0] - 2 * r + off[0], xy[1] - 2 * r + off[1]), sh)
    base.paste(card, xy, card if card.mode == 'RGBA' else None)

def rounded(im, rad):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], rad, fill=255)
    out = im.convert('RGBA'); out.putalpha(m); return out

# ---------------- 1. Notes app: Nick Griggs ----------------
def notes(t):
    H = 960; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    d.text((48, 52), '‹ Notes', font=F('sb', 40), fill=YEL)
    d.text((W - 48, 52), 'Done', font=F('sb', 40), fill=YEL, anchor='ra')
    d.text((W // 2, 140), 'October 2026', font=F('md', 28), fill=GREYT, anchor='ma')
    lines = [('Nick Griggs', F('blk', 70), INK), ('Ireland · Puma pro since 2022', F('md', 42), INK),
             ('1500m   3:35.04', F('sb', 50), INK), ('3000m   7:32.79', F('sb', 50), INK), ('5000m   13:05.75', F('sb', 50), INK),
             ('all three = Irish U23 records', F('md', 36), GREYT)]
    total = sum(len(s) for s, _, _ in lines); n = int(total * clamp((t - .15) / 2.6))
    y = 200; k = 0; cur = None
    for s, f, c in lines:
        vis = s[:max(0, min(len(s), n - k))]; k += len(s)
        if vis: d.text((70, y), vis, font=f, fill=c)
        if 0 < len(vis) < len(s) or (len(vis) == len(s) and k == n): cur = (70 + f.getlength(vis) + 6, y, f.size)
        y += int(f.size * 1.55) + (10 if f.size >= 70 else 0)
    if cur is None and n >= total: cur = (70 + lines[-1][1].getlength(lines[-1][0]) + 6, y - int(36 * 1.55), 36)
    if cur and int(t * 2.2) % 2 == 0: d.rectangle([cur[0], cur[1] + 4, cur[0] + 4, cur[1] + cur[2] * 1.15], fill=YEL)
    d.text((W - 48, H - 50), 'Source: The Irish Times', font=F('md', 22), fill=GREYT, anchor='ra')
    return im

# ---------------- 2. Track: 1500 m PBs ----------------
TRACK = None
def track_bg(H):
    global TRACK
    if TRACK is None:
        rng = np.random.default_rng(3)
        a = np.zeros((H, W, 3), np.float32) + np.array([176, 70, 48], np.float32)
        a += rng.normal(0, 9, (H, W, 1)); a = a.clip(0, 255)
        im = Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)); d = ImageDraw.Draw(im)
        for y in (330, 520, 710): d.line([(0, y), (W, y)], fill=(245, 240, 232), width=6)
        fx = W - 120
        for i in range(0, 380, 38):
            for j in range(2): d.rectangle([fx + j * 19, 330 + i + (19 if j else 0), fx + j * 19 + 19, 330 + i + (19 if j else 0) + 19], fill=(245, 240, 232))
        TRACK = im
    return TRACK.copy()

def race(t):
    H = 960; im = track_bg(H); d = ImageDraw.Draw(im)
    T = 215.04 * clamp((t - .3) / 3.4)          # race clock (s), compressed
    x0, x1 = 70, W - 130
    for lane, (name, pb, col) in enumerate([('Jakob Ingebrigtsen', 206.73, (255, 205, 60)), ('Nick Griggs', 215.04, (255, 255, 255))]):
        yc = 425 + lane * 190; frac = min(1, T / pb); x = x0 + (x1 - x0) * frac
        d.line([(x0, yc), (x, yc)], fill=mix((176, 70, 48), col, .45), width=10)
        d.ellipse([x - 26, yc - 26, x + 26, yc + 26], fill=col, outline=(20, 20, 20), width=4)
        f = F('xb', 34); tw = f.getlength(name)
        lx = min(max(x - tw / 2, 40), W - tw - 40)
        d.rounded_rectangle([lx - 16, yc - 92, lx + tw + 16, yc - 40], 14, fill=(18, 18, 20))
        d.text((lx, yc - 86), name, font=f, fill=(255, 255, 255))
        if T >= pb:
            m, s = divmod(pb, 60); u = ease((t - .3 - 3.4 * pb / 215.04) / .3)
            d.text((x1 - 40, yc + 34), f'{int(m)}:{s:05.2f}', font=F('blk', 56), fill=mix((176, 70, 48), col, u), anchor='ra')
    m, s = divmod(T, 60)
    d.rounded_rectangle([50, 46, 470, 176], 24, fill=(18, 18, 20))
    d.text((80, 62), f'{int(m)}:{s:05.2f}', font=F('blk', 92), fill=(255, 255, 255))
    d.text((500, 66), '1500m', font=F('blk', 58), fill=(255, 255, 255))
    d.text((500, 130), 'personal bests', font=F('sb', 34), fill=(255, 235, 225))
    u = ease((t - 4.0) / .35)
    if u > 0:
        s_ = '8.31 seconds slower'; f = F('blk', 64); tw = f.getlength(s_)
        d.rounded_rectangle([W / 2 - tw / 2 - 30, 800, W / 2 + tw / 2 + 30, 900], 26, fill=(255, 255, 255))
        d.text((W / 2, 850), s_, font=f, fill=mix((255, 255, 255), (200, 30, 30), u), anchor='mm')
    return grain(im, 4, int(t * 30))

# ---------------- 3. Widget: eligibility ----------------
BGG = None
def widget(t):
    global BGG
    H = 960
    if BGG is None: BGG = photo_bg('br/own/griggs_allam.jpg', W, H, (.5, .3), blur=26, dark=.35)
    im = BGG.copy()
    u = back((t - .1) / .5); cw, ch = 900, 640
    card = Image.new('RGB', (cw, ch), (255, 255, 255)); d = ImageDraw.Draw(card)
    d.text((56, 48), 'NCAA ELIGIBILITY', font=F('xb', 30), fill=GREYT)
    n = 3 if t > .9 else max(0, int(clamp((t - .3) / .6) * 3.99))
    d.text((48, 82), str(n), font=F('dblk', 300), fill=INK)
    d.text((300, 170), 'years left', font=F('blk', 70), fill=INK)
    d.text((300, 258), 'at Oregon', font=F('sb', 50), fill=GREYT)
    v = ease((t - 1.3) / .4)
    if v > 0:
        d.line([(56, 440), (cw - 56, 440)], fill=(230, 230, 232), width=3)
        d.text((56, 470), 'Takes him through the LA 2028 Olympics', font=fitf('Takes him through the LA 2028 Olympics', 'sb', 40, cw - 112), fill=mix((255, 255, 255), INK, v))
        d.text((56, 540), 'New rule: 5 years from when you first enroll', font=fitf('New rule: 5 years from when you first enroll', 'md', 32, cw - 112), fill=mix((255, 255, 255), GREYT, v))
    card = rounded(card, 48)
    if u > 0:
        sc = .85 + .15 * u; c2 = card.resize((int(cw * sc), int(ch * sc)), Image.LANCZOS)
        shadowed(im, c2, ((W - c2.width) // 2, (H - c2.height) // 2 - 10))
    ImageDraw.Draw(im).text((W - 40, H - 48), 'Photo: Oregon XC · Source: The Irish Times', font=F('md', 22), fill=(235, 235, 235), anchor='ra')
    return im

# ---------------- 4. Stopwatch: 1:42.66 ----------------
def stopwatch(t):
    H = 960; im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
    run = clamp((t - .25) / 1.5); T = 102.66 * ease(run) ** .9 if run < 1 else 102.66
    m, s = divmod(T, 60)
    d.text((W // 2, 250), f'{int(m):02d}:{s:05.2f}', font=F('th', 190), fill=(255, 255, 255), anchor='mm')
    stopped = run >= 1
    for cx, lab, fill, tc in ((210, 'Lap' if not stopped else 'Reset', (51, 51, 51), (255, 255, 255)),
                              (W - 210, 'Stop' if not stopped else 'Start', (58, 18, 16) if not stopped else (14, 48, 22), RED if not stopped else GRN)):
        d.ellipse([cx - 92, 380, cx + 92, 564], fill=fill); d.ellipse([cx - 82, 390, cx + 82, 554], outline=(0, 0, 0), width=4)
        d.text((cx, 472), lab, font=F('md', 40), fill=tc, anchor='mm')
    v = ease((t - 1.9) / .4)
    if v > 0:
        for i, (a, b) in enumerate([('800m PB · Koitatoi Kidali', '1:42.66'), ('Kenyan Olympic Trials, Nairobi', 'June 2024')]):
            y = 640 + i * 96
            d.line([(60, y), (W - 60, y)], fill=(40, 40, 42), width=2)
            d.text((60, y + 26), a, font=F('md', 40), fill=mix((0, 0, 0), (255, 255, 255), v))
            d.text((W - 60, y + 26), b, font=F('md', 40), fill=mix((0, 0, 0), (255, 255, 255) if i else GRN, v), anchor='ra')
        d.line([(60, 832), (W - 60, 832)], fill=(40, 40, 42), width=2)
    d.text((W - 48, H - 50), 'Source: Marathon Handbook · The Stride Report', font=F('md', 22), fill=(110, 110, 115), anchor='ra')
    return im

# ---------------- 5. Printout + marker: the ADAK listing (full screen) ----------------
BGA = None
def printout(t):
    global BGA
    H = 1920
    if BGA is None: BGA = photo_bg('br/own/kidali_bu.jpg', W, H, (.62, .3), blur=18, dark=.5)
    im = BGA.copy()
    pw, ph = 940, 1000
    pg = Image.new('RGB', (pw, ph), (247, 245, 239)); d = ImageDraw.Draw(pg)
    d.text((60, 60), 'ANTI-DOPING AGENCY OF KENYA', font=F('xb', 34), fill=INK)
    d.text((60, 108), 'Sanctioned athletes (public register, as reported)', font=F('md', 28), fill=(90, 90, 95))
    d.line([(60, 168), (pw - 60, 168)], fill=INK, width=3)
    rows = [('Athlete', 'KOITATOI KIDALI'), ('Sport', 'Athletics'), ('Violation', 'Presence of a prohibited'), ('', 'substance: S1.1 AAS'),
            ('Ban', '4 years'), ('From', '24 April 2025'), ('To', '23 April 2029')]
    hl = {}
    for i, (a, b) in enumerate(rows):
        y = 210 + i * 96
        d.text((60, y), a, font=F('md', 34), fill=(110, 110, 115))
        d.text((300, y), b, font=F('sb', 40), fill=INK); hl[b] = (300, y, 300 + F('sb', 40).getlength(b), y + 50)
        if a and i: d.line([(60, y - 22), (pw - 60, y - 22)], fill=(220, 218, 210), width=2)
    # yellow highlighter on the dates
    lay = Image.new('RGBA', pg.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    for k, key in enumerate(['24 April 2025', '23 April 2029']):
        u = ease((t - 1.0 - k * .45) / .4)
        if u > 0:
            x0, y0, x1, y1 = hl[key]; ld.rectangle([x0 - 10, y0 + 2, x0 - 10 + (x1 - x0 + 20) * u, y1 + 6], fill=(255, 230, 0, 120))
    # red marker loop around S1.1 AAS
    u = clamp((t - 2.1) / .5)
    if u > 0:
        x0, y0, x1, y1 = hl['substance: S1.1 AAS']; xs = x0 + F('sb', 40).getlength('substance: ')
        cx, cy = (xs + x1) / 2, (y0 + y1) / 2 + 4; rx, ry = (x1 - xs) / 2 + 26, 44; pts = []
        for j in range(int(80 * u) + 1):
            a = -2.6 + 2 * math.pi * 1.08 * j / 80; wob = 1 + .04 * math.sin(j * .9)
            pts.append((cx + rx * wob * math.cos(a), cy + ry * wob * math.sin(a)))
        if len(pts) > 1: ld.line(pts, fill=(220, 30, 30, 235), width=9, joint='curve')
    pg = Image.alpha_composite(pg.convert('RGBA'), lay)
    d2 = ImageDraw.Draw(pg); d2.text((pw - 60, ph - 60), 'via Marathon Handbook · The Stride Report', font=F('md', 22), fill=(120, 120, 125), anchor='ra')
    v = ease(t / .5)
    pg = pg.rotate(-2.2 + 1.2 * (1 - v), expand=True, resample=Image.BICUBIC)
    shadowed(im, pg, ((W - pg.width) // 2, 300 + int(60 * (1 - v))), r=30, off=(10, 26), a=160)
    return grain(im, 3, int(t * 30))

# ---------------- 6. Calendar: races inside the ban dates ----------------
def calendar(t):
    H = 960; im = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
    slide = ease((t - 2.4) / .5)            # month view -> event list
    ox = int(-W * slide)
    # month view, April 2025 (1 April 2025 = Tuesday)
    d.text((ox + 56, 40), '‹ 2025', font=F('sb', 36), fill=RED)
    d.text((ox + 56, 92), 'April', font=F('blk', 76), fill=INK)
    for i, dn in enumerate('SMTWTFS'): d.text((ox + 100 + i * 140, 210), dn, font=F('sb', 28), fill=GREYT, anchor='ma')
    for day in range(1, 31):
        idx = day + 1; r_, c_ = divmod(idx, 7); x = ox + 100 + c_ * 140; y = 270 + r_ * 112
        if day == 24 and t > .6:
            u = back((t - .6) / .3); rr = 40 * u
            d.ellipse([x - rr, y + 22 - rr, x + rr, y + 22 + rr], fill=RED)
            d.text((x, y + 22), '24', font=F('sb', 40), fill=(255, 255, 255), anchor='mm')
        else: d.text((x, y + 22), str(day), font=F('md', 40), fill=INK, anchor='mm')
    u = ease((t - 1.0) / .35)
    if u > 0:
        s_ = 'Apr 24: ban period starts'; f = F('xb', 38); tw = f.getlength(s_)
        d.rounded_rectangle([ox + W / 2 - tw / 2 - 26, 790, ox + W / 2 + tw / 2 + 26, 860], 18, fill=mix((255, 255, 255), RED, u))
        d.text((ox + W / 2, 825), s_, font=f, fill=(255, 255, 255), anchor='mm')
    # event list
    bx = ox + W
    d.text((bx + 56, 40), '‹ April', font=F('sb', 36), fill=RED)
    d.text((bx + 56, 92), 'His Oregon races', font=F('blk', 66), fill=INK)
    d.text((bx + 56, 176), 'inside the ban dates', font=F('sb', 40), fill=GREYT)
    ev = [(2.9, 'APR 26, 2025', 'Penn Relays 4x800', 'School record · 7:14.10', (0, 122, 255)),
          (3.6, 'JUNE 2025', 'NCAA 800m final, Hayward Field', '9th · 1:52.10', (255, 149, 0))]
    for i, (t0, date, ttl, sub, col) in enumerate(ev):
        v = ease((t - t0) / .35)
        if v <= 0: continue
        y = 270 + i * 210 + int(30 * (1 - v))
        d.rounded_rectangle([bx + 56, y, bx + W - 56, y + 180], 22, fill=mix((255, 255, 255), (242, 242, 247), v))
        d.rectangle([bx + 56, y + 20, bx + 66, y + 160], fill=mix((255, 255, 255), col, v))
        d.text((bx + 96, y + 22), date, font=F('sb', 26), fill=mix((255, 255, 255), GREYT, v))
        d.text((bx + 96, y + 58), ttl, font=fitf(ttl, 'xb', 44, W - 200), fill=mix((255, 255, 255), INK, v))
        d.text((bx + 96, y + 118), sub, font=F('sb', 38), fill=mix((255, 255, 255), col, v))
    v = ease((t - 4.4) / .4)
    if v > 0: d.text((bx + 56, 735), "ADAK doesn't say when he was told of the ban.", font=fitf("ADAK doesn't say when he was told of the ban.", 'md', 34, W - 112), fill=mix((255, 255, 255), INK, v))
    d.text((W - 48, H - 50), 'Source: Marathon Handbook · The Stride Report', font=F('md', 22), fill=GREYT, anchor='ra')
    return im

JOBS = {'notes': (5.0, 960, notes), 'race': (5.5, 960, race), 'widget': (4.4, 960, widget), 'stopwatch': (4.0, 960, stopwatch),
        'printout': (4.3, 1920, printout), 'calendar': (6.2, 960, calendar)}
if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS): render(n, *JOBS[n])
