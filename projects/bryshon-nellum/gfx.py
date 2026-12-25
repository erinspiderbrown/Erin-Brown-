"""PHONE-style cards for the Nellum documentary: lock screen, printed result sheets with highlighter / red marker, stopwatch, calendar.
Checked facts only (NOTES.md). 1080x1920; nothing in the caption band (y 1360-1580).
usage: python3 gfx.py [name ...] | --still name t"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import os, sys, math, json, subprocess, re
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

# ---------------- paper helpers ----------------
def desk_bg():
    k = 'desk'
    if k not in _bg:
        r = np.random.default_rng(3); a = np.zeros((H, W, 3), np.float32) + (58, 40, 28); g = r.normal(0, 1, (1, W, 1)); g = np.convolve(g[0, :, 0], np.ones(7) / 7, 'same')[None, :, None]
        a += g * 16 + r.normal(0, 2.0, (H, W, 1)); yy, xx = np.mgrid[0:H, 0:W]; v = 1.15 - .75 * np.sqrt(((xx - 420) / 1100) ** 2 + ((yy - 560) / 1500) ** 2); a *= v[..., None]
        _bg[k] = Image.fromarray(a.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    return _bg[k].copy()
SHEET = (960, 1130)
def sheet():
    im = Image.new('RGB', SHEET, (247, 245, 238)); return grain(im, 3, 5)
def hilite(im, box, u, col=(255, 236, 60)):
    if u <= 0: return
    x0, y0, x1, y1 = box; x1 = x0 + (x1 - x0) * ease(u); L = Image.new('RGB', im.size, (255, 255, 255)); d = ImageDraw.Draw(L)
    d.polygon([(x0 - 6, y0 + 7), (x1, y0), (x1 + 7, y1 - 5), (x0, y1 + 3)], fill=col); from PIL import ImageChops
    im.paste(ImageChops.multiply(im, L))
def marker(im, c, rx, ry, u, col=(206, 24, 28), w=9):
    if u <= 0: return
    d = ImageDraw.Draw(im); n = int(90 * clamp(u)); p = [(c[0] + rx * (1 + .03 * math.sin(3 * a) + .0009 * i) * math.cos(a), c[1] + ry * (1 + .05 * math.cos(2 * a) + .0011 * i) * math.sin(a)) for i in range(n + 1) for a in [-2.2 + i / 90 * 6.75]]
    if len(p) > 1: d.line(p, fill=col, width=w, joint='curve'); [d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=col) for x, y in (p[0], p[-1])]
def lay(paper, t, rot=-1.6, y=190):
    b = desk_bg(); z = 1.0; P = paper.convert('RGBA'); P = ImageOps.expand(P, 40, (0, 0, 0, 0)).rotate(rot + .12 * t / 5, Image.BICUBIC, expand=True)
    a = P.getchannel('A'); sh = Image.new('RGBA', P.size, (0, 0, 0, 0)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * .6)))
    x = (W - P.width) // 2; b.paste(sh, (x + 10, y + 24), sh); b.paste(P, (x, y), P); return b
def results(rows, title, sub, src, hits, circ=None):
    """printed result sheet. hits: [(row, cue)] yellow highlighter; circ: (row, cue) red circle on the time"""
    def f(t, c):
        im = sheet(); d = ImageDraw.Draw(im); d.text((60, 56), title, font=fitf(title, 'xb', 54, 840), fill=INK); d.text((60, 126), sub, font=F('md', 32), fill=(96, 96, 100)); d.line([(60, 186), (900, 186)], fill=INK, width=4)
        rh = min(118, 780 // len(rows))
        for i, (pl, nm, tm) in enumerate(rows):
            y = 214 + i * rh; d.text((66, y + 18), pl, font=F('sb', 46), fill=(96, 96, 100)); d.text((150, y + 18), nm, font=fitf(nm, 'sb', 48, 530), fill=INK); d.text((896, y + 14), tm, font=F('b', 54), fill=INK, anchor='ra'); d.line([(60, y + rh - 4), (900, y + rh - 4)], fill=(214, 211, 202), width=2)
        for r, k in hits: hilite(im, (56, 214 + r * rh + 10, 904, 214 + r * rh + 82), (t - c[k]) / .4)
        if circ: marker(im, (808, 214 + circ[0] * rh + 46), 132, 52, (t - c[circ[1]]) / .45)
        ImageDraw.Draw(im).text((60, SHEET[1] - 62), 'Source: ' + src, font=F('md', 25), fill=(120, 120, 124)); return lay(im, t, -1.6 if len(rows) % 2 else 1.3)
    return f
state07 = results([('1', 'Bryshon Nellum', '20.43'), ('2', 'Jahvid Best', '20.65')], 'California State Meet 2007', "Boys' 200 m, final", 'LA Times', [(0, 'rec'), (1, 'best')], None)
def state(t, c):
    im = sheet(); d = ImageDraw.Draw(im); d.text((60, 56), 'California State Meet', font=F('xb', 60), fill=INK); d.text((60, 134), 'Bryshon Nellum, Long Beach Poly', font=F('md', 34), fill=(96, 96, 100)); d.line([(60, 194), (900, 194)], fill=INK, width=4)
    for i, (yr, k) in enumerate((('2006', 'prev'), ('2007', 'y07'))):
        y = 226 + i * 176; d.text((66, y + 34), yr, font=F('b', 60), fill=INK)
        for j, ev in enumerate(('200 m', '400 m')): d.text((300 + j * 310, y + 22), ev, font=F('sb', 44), fill=(96, 96, 100)); d.text((300 + j * 310, y + 76), 'Champion', font=F('b', 50), fill=INK)
        d.line([(60, y + 160), (900, y + 160)], fill=(214, 211, 202), width=2)
    hilite(im, (56, 236 + 176, 904, 372 + 176), (t - c['y07']) / .45); hilite(im, (56, 236, 904, 372), (t - c['prev']) / .45); d = ImageDraw.Draw(im)
    v = clamp((t - c['two']) / .3)
    if v:
        col = lambda k: mix((247, 245, 238), k, v); d.text((60, 640), "2007 boys' 200 m final", font=F('b', 42), fill=col(INK))
        for i, (p, n, m) in enumerate((('1', 'Bryshon Nellum', '20.43'), ('2', 'Jahvid Best', '20.65'))): y = 716 + i * 98; d.text((66, y), p, font=F('sb', 46), fill=col((96, 96, 100))); d.text((150, y), n, font=F('sb', 48), fill=col(INK)); d.text((896, y - 4), m, font=F('b', 54), fill=col(INK), anchor='ra')
    marker(im, (808, 744), 128, 50, (t - c['two'] - .25) / .45); u = clamp((t - c['rec']) / .3)
    if u: ImageDraw.Draw(im).text((60, 930), 'Old meet record: Quincy Watts, 1987', font=F('sb', 40), fill=mix((247, 245, 238), (190, 24, 28), u))
    hilite(im, (56, 804, 904, 874), (t - c['best']) / .4); ImageDraw.Draw(im).text((60, SHEET[1] - 62), 'Source: LA Times', font=F('md', 25), fill=(120, 120, 124)); return lay(im, t, -1.4)
trials = results([('1', 'LaShawn Merritt', '44.12'), ('2', 'Tony McQuay', '44.49'), ('3', 'Bryshon Nellum', '44.80'), ('4', 'Josh Mance', '44.88'), ('5', 'Manteo Mitchell', '44.96'), ('6', 'Jeremy Wariner', '45.24')],
                 '2012 US Olympic Trials', "Men's 400 m, final · June 24, 2012", 'USATF results', [(2, 'n'), (3, 'j'), (5, 'w')], (2, 'n'))
heat = results([('=', 'Bahamas', '2:58.87'), ('=', 'United States', '2:58.87')], "London 2012 · 4x400 m", 'Heat 1 of the relay', 'Olympedia', [(1, 'n')], None)
def relay(t, c):
    im = sheet(); d = ImageDraw.Draw(im); d.text((60, 56), 'London 2012 · 4x400 m relay', font=F('xb', 54), fill=INK); d.line([(60, 146), (900, 146)], fill=INK, width=4)
    d.text((60, 176), 'Heat', font=F('b', 44), fill=(96, 96, 100))
    for i, (n, m) in enumerate((('United States', '2:58.87'), ('Bahamas', '2:58.87'))): y = 244 + i * 96; d.text((66, y), n, font=F('sb', 50), fill=INK); d.text((896, y - 4), m, font=F('b', 56), fill=INK, anchor='ra')
    d.text((66, 446), 'Nellum, last leg', font=F('md', 42), fill=(96, 96, 100)); d.text((896, 440), '44.37', font=F('b', 50), fill=(190, 24, 28), anchor='ra'); d.line([(60, 530), (900, 530)], fill=INK, width=3)
    hilite(im, (56, 434, 904, 500), (t - c['n']) / .4); hilite(im, (640, 240, 904, 410), (t - c['same']) / .4); d = ImageDraw.Draw(im); v = clamp((t - c['fin']) / .3); col = lambda k: mix((247, 245, 238), k, v)
    if v:
        d.text((60, 562), 'Final', font=F('b', 44), fill=col((96, 96, 100)))
        for i, (p, n, m) in enumerate((('1', 'Bahamas', '2:56.72'), ('2', 'United States', '2:57.05'))): y = 632 + i * 96; d.text((66, y), p, font=F('sb', 46), fill=col((96, 96, 100))); d.text((140, y), n, font=F('sb', 50), fill=col(INK)); d.text((896, y - 4), m, font=F('b', 56), fill=col(INK), anchor='ra')
        d.text((66, 836), 'Nellum, first leg', font=F('md', 42), fill=col((96, 96, 100))); d.text((896, 830), '45.2', font=F('b', 50), fill=col((190, 24, 28)), anchor='ra')
    hilite(im, (56, 722, 904, 796), (t - c['sil']) / .4, (222, 224, 230)); ImageDraw.Draw(im).text((60, SHEET[1] - 62), 'Source: Olympedia', font=F('md', 25), fill=(120, 120, 124)); return lay(im, t, 1.2)

def lock(t, c):
    im = photo_bg('work/lock_bg.png', dark=.35); d = ImageDraw.Draw(im); w = (255, 255, 255); d.text((W // 2, 300), 'Friday, October 31', font=F('sb', 50), fill=w, anchor='mm'); d.text((W // 2, 470), '2:00', font=F('sb', 270), fill=w, anchor='mm')
    for x in (150, W - 150): d.ellipse([x - 56, 1700, x + 56, 1812], fill=(38, 40, 46))
    d.rounded_rectangle([130, 1733, 170, 1779], 8, outline=w, width=5); d.rounded_rectangle([W - 176, 1735, W - 124, 1777], 9, outline=w, width=5); d.ellipse([W - 160, 1746, W - 140, 1766], outline=w, width=4)
    d.rounded_rectangle([W // 2 - 170, 1880, W // 2 + 170, 1890], 5, fill=w); return im
def watch(t, c):
    im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im); status(d, True); T = 45.18 * ease(clamp((t - .1) / 1.3)); d.text((W // 2, 380), f'00:{T:05.2f}', font=F('th', 210), fill=(255, 255, 255), anchor='mm')
    for cx, lab, fill, tc in ((210, 'Reset', (51, 51, 51), (255, 255, 255)), (W - 210, 'Start', (14, 48, 22), GRN)): d.ellipse([cx - 92, 540, cx + 92, 724], fill=fill); d.ellipse([cx - 82, 550, cx + 82, 714], outline=(0, 0, 0), width=4); d.text((cx, 632), lab, font=F('md', 40), fill=tc, anchor='mm')
    for i, (a, b, m, k, col) in enumerate((('Age 18', 'high school, 2007', '45.38', 'old', (255, 255, 255)), ('Age 22', 'April 2012', '45.18', 'new', GRN))):
        v = ease((t - c[k]) / .3)
        if v <= 0: continue
        y = 830 + i * 170; g = lambda q: mix((0, 0, 0), q, v); d.line([(60, y), (W - 60, y)], fill=(44, 44, 46), width=2); d.text((60, y + 30), a, font=F('sb', 54), fill=g((255, 255, 255))); d.text((60, y + 98), b, font=F('md', 36), fill=g(GREY)); d.text((W - 60, y + 42), m, font=F('sb', 76), fill=g(col), anchor='ra')
    d.line([(60, 1170), (W - 60, 1170)], fill=(44, 44, 46), width=2); source(d, 'Source: AP, World Athletics', light=False); return im
import calendar
def cal(t, c):
    im = Image.new('RGB', (W, H), (255, 255, 255)); n = 34; u = clamp((t - .3) / c['span']); u = u * u * (3 - 2 * u); pos = u * n; rowh = 1010; d = ImageDraw.Draw(im)
    for k in range(int(pos) - 1, int(pos) + 3):
        if k < 0 or k > n: continue
        m0 = 9 + k; yr, mo = 2008 + m0 // 12, m0 % 12 + 1; y = 250 + int((k - pos) * rowh)
        if y > H or y < -rowh: continue
        d.text((60, y), f'{calendar.month_name[mo]} {yr}', font=F('b', 68), fill=INK)
        for r, wk in enumerate(calendar.Calendar(6).monthdayscalendar(yr, mo)):
            for j, dd in enumerate(wk):
                if not dd: continue
                x = 110 + j * 143; yy = y + 160 + r * 135; hot = (k == 0 and dd == 31)
                if hot: d.ellipse([x - 48, yy - 48, x + 48, yy + 48], fill=RED)
                d.text((x, yy), str(dd), font=F('sb' if hot else 'md', 50), fill=(255, 255, 255) if hot else (GREY if j in (0, 6) else INK), anchor='mm')
    d.rectangle([0, 0, W, 212], fill=(255, 255, 255)); d.line([(0, 212), (W, 212)], fill=(226, 226, 230), width=2); status(d); d.text((48, 126), '‹ Calendar', font=F('md', 46), fill=RED)
    g = Image.new('L', (1, H), 0); [g.putpixel((0, y), int(255 * clamp((y - 1290) / 90))) for y in range(H)]; im.paste((255, 255, 255), (0, 0), g.resize((W, H))); return im
def after(t, c):
    im = Image.new('RGB', (W, H), (242, 242, 247)); d = ImageDraw.Draw(im); status(d); d.text((60, 130), 'After the Olympics', font=F('b', 72), fill=INK)
    for i, (yr, a, b, k) in enumerate((('2013', 'NCAA 400 m champion', '44.73 for USC', 'n'), ('2015', 'World champion', '4x400 m relay, Beijing', 'w'))):
        v = ease((t - c[k]) / .35)
        if v <= 0: continue
        y = 290 + i * 400 + int(40 * (1 - v)); d.rounded_rectangle([50, y, W - 50, y + 350], 44, fill=(255, 255, 255)); d.text((100, y + 44), yr, font=F('b', 46), fill=RED); d.text((100, y + 122), a, font=F('b', 68), fill=INK); d.text((100, y + 226), b, font=F('md', 48), fill=GREY)
    source(d, 'Source: USTFCCCA, World Athletics'); return im

def J(start, dur, f, cues): return (start, dur, f, {k: v - start for k, v in cues.items()})
TT = lambda l: TL[l]['t0']; EE = lambda l: TL[l]['t1']
JOBS = {
 'state':  J(TT('2b') - .15, EE('2c') - TT('2b') + 1.2, state, dict(y07=at('2b', '2007') + .2, prev=at('2b', 'already'), two=at('2c', '20.43'), rec=at('2c', 'record'), best=at('2c', 'Jahvid'))),
 'lock':   J(at('3a', "It's") - .15, 4.5, lock, {}),
 'cal':    J(TT('5e') - .15, 9.5, cal, dict(span=TT('5e') + 6.5)),
 'watch':  J(TT('7b') - .1, EE('7b') - TT('7b') + 1.2, watch, dict(new=at('7b', '45.18'), old=at('7b', 'faster'))),
 'trials': J(at('8c', '44.80,') - .5, at('8d', 'less') - at('8c', '44.80,') + 1.2, trials, dict(n=at('8c', '44.80,'), j=at('8c', 'teammate'), w=at('8d', 'Wariner'))),
 'relay':  J(TT('9c') - .1, EE('9d') - TT('9c') + 1.6, relay, dict(n=at('9c', '44.3'), same=at('9c', 'Same'), fin=at('9d', 'Next'), sil=at('9d', 'silver'))),
 'after':  J(TT('11a') - .1, EE('11a') - TT('11a') + 1.2, after, dict(n=at('11a', 'NCAA'), w=at('11a', '2015'))),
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
