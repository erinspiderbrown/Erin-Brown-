"""FUTURE-style graphics for the Seth Clevenger / Shelby Houlihan video.
Facts: USADA v. Seth Clevenger, New Era ADR Case No. 26080717, Final Award (src/clevenger_decision.pdf, paragraph numbers
given on screen); Houlihan quotes from transcripts of CITIUS MAG (fT-7HUb6ENE) and FloTrack (HccqofUCqSc).
Usage: python3 gfx.py [name ...] -> gfx/<name>.mp4  (split cards 1080x960, full-screen 1080x1920)"""
import os, re, sys, math, html, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import importlib.util
_sp = importlib.util.spec_from_file_location('gfxbase', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'new-dec16b', 'gfx.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
F, ease, clamp, text, glow_text, fit, fade = G.F, G.ease, G.clamp, G.text, G.glow_text, G.fit, G.fade
CY, VI, WH, RED, GOLD, GREY = G.CY, G.VI, G.WH, G.RED, G.GOLD, G.GREY

W, FPS = 1080, 30
GREEN = (80, 240, 150)
CASE = 'USADA v. SETH CLEVENGER · NEW ERA ADR NO. 26080717'

# ---------- PDF word boxes ----------
PAGES = {}
def page_words(p):
    if p not in PAGES:
        src = open('work/doc/bbox.html').read()
        pages = re.findall(r'<page[^>]*>(.*?)</page>', src, re.S)
        ws = re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', pages[p - 1])
        PAGES[p] = [(float(a), float(b), float(c), float(d), html.unescape(w)) for a, b, c, d, w in ws]
    return PAGES[p]

def norm(s): return re.sub(r'[^a-z0-9]', '', s.lower())

def find(p, phrase):
    """word boxes (pt) of the first run of words matching phrase on page p"""
    ws = page_words(p); tg = [norm(x) for x in phrase.split() if norm(x)]
    nw = [norm(w[4]) for w in ws]
    for i in range(len(ws)):
        j, k = i, 0
        while k < len(tg) and j < len(ws):
            if not nw[j]: j += 1; continue
            if nw[j] != tg[k]: break
            j += 1; k += 1
        if k == len(tg): return ws[i:j]
    raise SystemExit(f'phrase not found p{p}: {phrase}')

def lines(boxes):
    """merge word boxes into one rect per text line"""
    out = []
    for b in boxes:
        if out and abs(out[-1][1] - b[1]) < 3: out[-1] = [out[-1][0], min(out[-1][1], b[1]), b[2], max(out[-1][3], b[3])]
        else: out.append(list(b[:4]))
    return out

DPI = 400 / 72
PAGE_IM = {}
def page_im(p):
    if p not in PAGE_IM: PAGE_IM[p] = Image.open(f'work/doc/p{p}-{p}.png').convert('RGB')
    return PAGE_IM[p]

# ---------- renderer ----------
def bg(t, H):
    a = np.zeros((H, W, 3), np.float32)
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    a[..., 0] = 4 + 8 * y; a[..., 1] = 7 + 12 * y; a[..., 2] = 16 + 22 * y
    g = np.exp(-((x - .5) ** 2 / .2 + (y - .4) ** 2 / .15)) * 20
    a[..., 1] += g * .6; a[..., 2] += g
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    off = int(t * 10) % 60
    for gx in range(-60 + off, W, 60): d.line([(gx, 0), (gx, H)], fill=(13, 24, 38))
    for gy in range(0, H, 60): d.line([(0, gy), (W, gy)], fill=(13, 24, 38))
    return im

def brackets(d, H, a=1.0):
    c = fade(CY, a); L = 40
    for (x, y, sx, sy) in [(26, 26, 1, 1), (W - 26, 26, -1, 1), (26, H - 26, 1, -1), (W - 26, H - 26, -1, -1)]:
        d.line([(x, y), (x + sx * L, y)], fill=c, width=3); d.line([(x, y), (x, y + sy * L)], fill=c, width=3)

def render(name, dur, H, draw):
    os.makedirs('gfx', exist_ok=True); out = f'gfx/{name}.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                          '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out], stdin=subprocess.PIPE)
    for i in range(int(round(dur * FPS))):
        t = i / FPS; im = bg(t, H); d = ImageDraw.Draw(im); brackets(d, H, ease(t / .4)); draw(im, d, t)
        p.stdin.write(im.convert('RGB').tobytes())
    p.stdin.close(); p.wait(); print('wrote', out)

# ---------- document shot ----------
def doc(name, dur, H, page, para, region, marks, kicker, verdict=None, y_doc=None):
    """page region (pt: y0,y1) of the decision on a dark desk, slow push toward the marked lines; marks = [(phrase, t, colour)]"""
    pim = page_im(page)
    x0p, x1p = 60, 552                                          # text column incl. margin (pt)
    y0p, y1p = region
    crop = pim.crop((int(x0p * DPI), int(y0p * DPI), int(x1p * DPI), int(y1p * DPI)))
    rects = [(ln, t0, c) for ph, t0, c in marks for ln in lines(find(page, ph))]
    tw = 1000 if H == 1920 else 960                             # displayed paper width at scale 1
    base = tw / crop.width                                      # < 1: always a downscale of the 400-dpi page
    fy = sum((r[1] + r[3]) / 2 for r, _, _ in rects) / len(rects)   # focus y (pt)
    top = y_doc if y_doc else (300 if H == 1920 else 150)
    def draw(im, d, t):
        z = 1 + .16 * ease(t / dur) ** .8                       # gentle push-in
        s = base * z
        sw, sh = int(crop.width * s), int(crop.height * s)
        paper = crop.resize((sw, sh), Image.LANCZOS)
        hl = Image.new('RGBA', paper.size, (0, 0, 0, 0)); hd = ImageDraw.Draw(hl)
        for (a, b, c2, e), t0, col in rects:
            u = ease((t - t0) / .55)
            if u <= 0: continue
            ax, ay = (a - x0p) * DPI * s, (b - y0p) * DPI * s
            bx, by = (c2 - x0p) * DPI * s, (e - y0p) * DPI * s
            hd.rectangle([ax - 4, ay - 3, ax - 4 + (bx - ax + 8) * u, by + 3], fill=col + (110,))
        paper = Image.alpha_composite(paper.convert('RGBA'), hl).convert('RGB')
        # dim everything but the marked lines once they land
        if any(t >= t0 for _, t0, _ in rects):
            k = clamp((t - min(t0 for _, t0, _ in rects)) / .6) * .35
            dim = Image.new('RGB', paper.size, (0, 0, 0)); m = Image.new('L', paper.size, int(255 * k)); md = ImageDraw.Draw(m)
            for (a, b, c2, e), t0, _ in rects:
                if t >= t0: md.rectangle([0, (b - y0p) * DPI * s - 10, sw, (e - y0p) * DPI * s + 10], fill=0)
            paper = Image.composite(dim, paper, m)
        fyp = (fy - y0p) * DPI * s
        px = (W - sw) // 2
        py = int(top + (fyp * (z - 1) / z) * -1) if False else int(top - (fyp - (fy - y0p) * DPI * base) * 1.0)
        a_in = ease(t / .45)
        sh_ = Image.new('RGBA', (sw + 80, sh + 80), (0, 0, 0, 0)); ImageDraw.Draw(sh_).rectangle([40, 40, sw + 40, sh + 40], fill=(0, 0, 0, 150))
        sh_ = sh_.filter(ImageFilter.GaussianBlur(22))
        im.paste(sh_, (px - 40 + 10, py - 40 + 18 + int(40 * (1 - a_in))), sh_)
        im.paste(paper, (px, py + int(40 * (1 - a_in))))
        # header band
        hb = 0 if H == 1920 else 0
        band = Image.new('RGBA', (W, 150 if H == 1920 else 112), (4, 8, 16, 235)); im.paste(band, (0, hb), band)
        d.line([(0, hb + band.height), (W * ease(t / .7), hb + band.height)], fill=CY, width=2)
        ky = (62 if H == 1920 else 34)
        text(d, (60, hb + ky - 26), kicker, F('mono', 24), fill=fade(CY, ease(t / .4)))
        glow_text(im, (60, hb + ky + 4), CASE, fit(CASE, 'mono', 34, W - 120), WH, r=6)
        if verdict:
            vt, vtxt, vcol = verdict
            u = ease((t - vt) / .35)
            if u > 0:
                f = fit(vtxt, 'blk', 64 if H == 1920 else 50, W - 140)
                vy = (H - 300) if H == 1920 else (H - 92)
                lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
                tw2 = f.getlength(vtxt); bx = (W - tw2) / 2
                ld.rectangle([bx - 26, vy - 46, bx + tw2 + 26, vy + 46], fill=(6, 10, 18, int(225 * u)), outline=vcol + (int(255 * u),), width=3)
                ld.text((W / 2, vy), vtxt, font=f, fill=vcol + (int(255 * u),), anchor='mm')
                im.paste(lay, (0, 0), lay)
    render(name, dur, H, draw)

# ---------- cards ----------
def rowcard(name, dur, H, kicker, title, rows, src):
    """rows: (t, left, right, colour)"""
    def draw(im, d, t):
        y0 = 80 if H == 960 else 360
        u = ease(t / .5)
        text(d, (70, y0), kicker, F('mono', 26), fill=fade(CY, u))
        glow_text(im, (70 + int(-40 * (1 - u)), y0 + 36), title, fit(title, 'orb', 52, W - 140), WH, r=10)
        d.line([(70, y0 + 112), (70 + int((W - 140) * ease(t / .8)), y0 + 112)], fill=CY, width=2)
        y = y0 + 160
        for (t0, left, right, col) in rows:
            v = ease((t - t0) / .4)
            if v > 0:
                x = 70 + int(60 * (1 - v))
                text(d, (x, y), left, fit(left, 'mono', 28, W - 140), fill=fade(GREY, v))
                glow_text(im, (x, y + 38), right, fit(right, 'blk', 60, W - 140), fade(col, v), r=8)
            y += 150 if H == 960 else 190
        text(d, (W - 70, H - 64), src, F('mono', 20), fill=GREY, anchor='ra')
    render(name, dur, H, draw)

def wave(d, cx, cy, t, col, n=28, wpx=12, amp=60):
    for i in range(n):
        h = 6 + amp * abs(math.sin(t * 7.3 + i * .9) * math.sin(t * 3.1 + i * .37))
        x = cx - n * wpx // 2 + i * wpx
        d.rounded_rectangle([x, cy - h / 2, x + wpx - 4, cy + h / 2], 3, fill=col)

def quote(name, dur, who, src, q, when):
    """podcast/interview badge: mic + live waveform, speaker, outlet, verbatim quote typed in (1080x960)"""
    H = 960
    words = q.split()
    def draw(im, d, t):
        u = ease(t / .45)
        # badge
        bx, by = 70, 80
        d.rounded_rectangle([bx, by, bx + 92, by + 92], 46, outline=fade(RED, u), width=4)
        d.rounded_rectangle([bx + 34, by + 18, bx + 58, by + 56], 12, fill=fade(WH, u))
        d.arc([bx + 24, by + 34, bx + 68, by + 68], 0, 180, fill=fade(WH, u), width=4)
        d.line([(bx + 46, by + 68), (bx + 46, by + 78)], fill=fade(WH, u), width=4)
        if int(t * 2) % 2 == 0: d.ellipse([bx + 112, by + 12, bx + 128, by + 28], fill=RED)
        text(d, (bx + 140, by + 6), src, F('mono', 26), fill=fade(CY, u))
        glow_text(im, (bx + 112 + int(-30 * (1 - u)), by + 38), who, fit(who, 'orb', 46, W - 260), WH, r=8)
        wave(d, W // 2, 262, t, fade(VI, u), n=40, wpx=20, amp=54)
        # quote, word by word
        n = int(len(words) * clamp((t - .5) / max(1.2, dur * .45))) if t > .5 else 0
        f = F('blk', 76); x, y, lw = 120, 400, W - 190
        line = []; ls = []
        for w in words:
            tst = ' '.join(line + [w])
            if f.getlength(tst) > lw and line: ls.append(line); line = [w]
            else: line.append(w)
        ls.append(line)
        
        k = 0
        text(d, (40, 380), '“', F('blk', 150), fill=fade(RED, u))
        for ln in ls:
            xx = x
            for w in ln:
                if k < n: glow_text(im, (xx, y), w, f, WH, r=4)
                xx += f.getlength(w + ' '); k += 1
            y += int(f.size * 1.22)
        text(d, (70, H - 110), when, F('mono', 24), fill=GREY)
        text(d, (W - 70, H - 64), 'VERBATIM · ' + src, F('mono', 20), fill=GREY, anchor='ra')
    render(name, dur, H, draw)

def photo_card(im, path, box, crop=None):
    p = Image.open(path).convert('RGB')
    if crop: p = p.crop(crop)
    x0, y0, x1, y1 = box; bw, bh = x1 - x0, y1 - y0
    r = max(bw / p.width, bh / p.height)
    q = p.resize((int(p.width * r), int(p.height * r)), Image.LANCZOS)
    ox, oy = (q.width - bw) // 2, (q.height - bh) // 2
    im.paste(q.crop((ox, oy, ox + bw, oy + bh)), (x0, y0))

def casefile(im, d, t):      # full-screen hook 0 -> 6.3
    H = 1920
    u = ease(t / .6)
    text(d, (70, 150), 'CASE FILE · USADA · DEC 2026', F('mono', 30), fill=fade(CY, u))
    glow_text(im, (70 + int(-50 * (1 - u)), 196), 'SETH CLEVENGER', fit('SETH CLEVENGER', 'orb', 84, W - 140), WH, r=12)
    text(d, (70, 316), 'FORMER IOWA STATE · ROWAN UNIVERSITY', F('mono', 28), fill=GREY)
    # photo (2000x1125 source, shown at ~0.47x: downscale only)
    v = ease((t - .3) / .6)
    ph = Image.new('RGB', (940, 760)); photo_card(ph, 'br/cand/rowan_MTF031326_OFnWC.jpg', (0, 0, 940, 760), crop=(150, 0, 1300, 1000))
    zz = 1 + .05 * t / 6.3
    ph2 = ph.resize((int(940 * zz), int(760 * zz)), Image.LANCZOS).crop((0, 0, 940, 760))
    m = Image.new('L', (940, 760), int(255 * v)); im.paste(ph2, (70, 370 + int(40 * (1 - v))), m)
    d.rectangle([70, 370, 1010, 1130], outline=fade(CY, v), width=2)
    # stamp
    s = ease((t - 2.3) / .25)
    if s > 0:
        lay = Image.new('RGBA', (900, 260), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([10, 10, 890, 250], 18, outline=RED + (255,), width=10)
        ld.text((450, 130), 'BANNED: EPO', font=F('blk', 112), fill=RED + (255,), anchor='mm')
        sc = (1.6 - .6 * s) * .92; lay = lay.resize((int(900 * sc), int(260 * sc)), Image.LANCZOS).rotate(-7, expand=True, resample=Image.BICUBIC)
        a = lay.split()[3].point(lambda x: int(x * s)); im.paste(lay, ((W - lay.width) // 2, 960 - lay.height // 2), a)
    for i, (tt, a_, b_) in enumerate([(3.4, 'PROVISIONAL SUSPENSION', 'MAY 7, 2026'), (4.2, 'ELIGIBLE AGAIN', 'MAY 7, 2030')]):
        v2 = ease((t - tt) / .4)
        if v2 > 0:
            y = 1170 + i * 120
            text(d, (70 + int(50 * (1 - v2)), y), a_, F('mono', 28), fill=fade(GREY, v2))
            glow_text(im, (70 + int(50 * (1 - v2)), y + 36), b_, F('blk', 60), fade(WH if i == 0 else GOLD, v2), r=8)
    text(d, (W - 70, H - 90), 'SOURCE: FINAL AWARD ¶¶75, 118-119', F('mono', 22), fill=GREY, anchor='ra')

def ruling(im, d, t):        # full-screen 77.8 -> 82.1
    H = 1920
    u = ease(t / .5)
    text(d, (70, 330), 'THE ARBITRATOR RULED', F('mono', 30), fill=fade(CY, u))
    glow_text(im, (70 + int(-40 * (1 - u)), 372), 'THREE CHARGES', F('orb', 70), WH, r=10)
    d.line([(70, 480), (70 + int((W - 140) * ease(t / .8)), 480)], fill=CY, width=2)
    rows = [(.45, 'USE OF EPO', 'NOT PROVEN', GREEN, '¶106'), (1.15, 'POSSESSION', 'FOUND', RED, '¶104'), (1.85, 'ATTEMPTED USE', 'FOUND', RED, '¶109')]
    for i, (tt, a_, b_, c_, p_) in enumerate(rows):
        v = ease((t - tt) / .35)
        if v <= 0: continue
        y = 520 + i * 230; x = 70 + int(60 * (1 - v))
        d.rounded_rectangle([x, y, x + W - 140, y + 210], 20, outline=fade(c_, v), width=3, fill=(8, 14, 24))
        text(d, (x + 40, y + 34), a_ + '  ' + p_, F('mono', 32), fill=fade(GREY, v))
        glow_text(im, (x + 40, y + 84), b_, F('blk', 92), fade(c_, v), r=10)
    v = ease((t - 2.6) / .4)
    if v > 0:
        glow_text(im, (W // 2, 1270), 'BAN: 4 YEARS → MAY 7, 2030', fit('BAN: 4 YEARS → MAY 7, 2030', 'blk', 66, W - 140), fade(GOLD, v), anchor='mm', r=10)
        text(d, (W // 2, 1345), 'NO ADVERSE TEST RESULT (¶105)', F('mono', 32), fill=fade(WH, v), anchor='mm')
    text(d, (W - 70, H - 90), 'SOURCE: FINAL AWARD, CASE NO. 26080717', F('mono', 22), fill=GREY, anchor='ra')

def shelby(im, d, t):        # split 27.8 -> 33.8
    H = 960
    u = ease(t / .5)
    text(d, (70, 80), 'THE OTHER CASE', F('mono', 26), fill=fade(CY, u))
    glow_text(im, (70 + int(-40 * (1 - u)), 116), 'SHELBY HOULIHAN', fit('SHELBY HOULIHAN', 'orb', 56, W - 140), WH, r=10)
    d.line([(70, 196), (70 + int((W - 140) * ease(t / .8)), 196)], fill=CY, width=2)
    rows = [(.5, 'SUBSTANCE', 'NANDROLONE', RED), (1.3, 'OUT-OF-COMPETITION TEST', 'DEC 2020', WH), (2.1, 'CAS DISMISSED HER APPEAL', '4-YEAR BAN · JUNE 2021', GOLD)]
    for i, (tt, a_, b_, c_) in enumerate(rows):
        v = ease((t - tt) / .4)
        if v > 0:
            y = 236 + i * 165; x = 70 + int(60 * (1 - v))
            text(d, (x, y), a_, F('mono', 28), fill=fade(GREY, v))
            glow_text(im, (x, y + 40), b_, fit(b_, 'blk', 70, W - 140), fade(c_, v), r=8)
    v = ease((t - 3.0) / .4)
    if v > 0: text(d, (70, 770), 'HER EXPLANATION: A PORK BURRITO FROM A FOOD CART', F('mono', 26), fill=fade(WH, v))
    text(d, (W - 70, H - 64), 'SOURCE: AIU / CAS, JUNE 2021', F('mono', 20), fill=GREY, anchor='ra')

def calls(im, d, t):         # split 69.8 -> 73.7
    H = 960
    u = ease(t / .5)
    text(d, (70, 80), 'PHONE RECORDS · DEC 5, 2025 · ¶61', F('mono', 26), fill=fade(CY, u))
    glow_text(im, (70 + int(-40 * (1 - u)), 116), 'SAME DAY AS THE ORDER', fit('SAME DAY AS THE ORDER', 'orb', 54, W - 140), WH, r=10)
    d.line([(70, 196), (70 + int((W - 140) * ease(t / .8)), 196)], fill=CY, width=2)
    n = min(7, int(clamp((t - .4) / 1.2) * 7.999))
    for i in range(8):
        x, y = 70 + i * 120, 250
        on = i < n or (i == 7 and t > 1.8)
        col = (GREEN if i < 7 else GOLD) if on else (40, 52, 70)
        d.rounded_rectangle([x, y, x + 100, y + 150], 16, outline=col, width=3)
        # handset glyph
        d.arc([x + 26, y + 40, x + 74, y + 108], 120, 240 if i < 7 else 240, fill=col, width=7)
        text(d, (x + 50, y + 124), 'IN' if i < 7 else 'OUT', F('mono', 22), fill=col, anchor='mm')
    v = ease((t - .6) / .4)
    if v > 0: glow_text(im, (70, 440), f'{n} INCOMING FROM KIPYEGO' + (' · 1 OUTGOING' if t > 1.8 else ''), fit('7 INCOMING FROM KIPYEGO · 1 OUTGOING', 'blk', 52, W - 140), fade(WH, v), r=6)
    v = ease((t - 2.2) / .4)
    if v > 0:
        d.rounded_rectangle([70, 560, W - 70, 760], 16, outline=fade(GOLD, v), width=3)
        text(d, (100, 588), 'KIPYEGO FLATLY DENIES ANY ROLE (¶114)', F('mono', 28), fill=fade(GOLD, v))
        text(d, (100, 640), 'He testified the calls were about', F('xb', 40), fill=fade(WH, v))
        text(d, (100, 690), 'online gambling.', F('xb', 40), fill=fade(WH, v))
    text(d, (W - 70, H - 64), 'SOURCE: FINAL AWARD ¶¶61, 77, 114', F('mono', 20), fill=GREY, anchor='ra')

def negtests(im, d, t):      # split 11.5 -> 15.9
    pass

JOBS = {
    'casefile': lambda: render('casefile', 6.3, 1920, casefile),
    'neg': lambda: rowcard('neg', 4.4, 960, 'DRUG TESTS ON RECORD · ¶58 · ¶70', 'BOTH NEGATIVE',
                           [(.4, 'OCT 28, 2025 · USADA TEST AT IOWA STATE', 'NEGATIVE', GREEN),
                            (1.3, 'FEB 16, 2026 · QUEST BLOODWORK', 'NEGATIVE', GREEN),
                            (2.2, 'USADA FINAL AWARD ¶105', 'NO ADVERSE TEST RESULT', WH)], 'SOURCE: ' + CASE),
    'doc105': lambda: doc('doc105', 5.3, 1920, 17, '105', (430, 770),
                          [('There is little evidence, beyond inference, that Respondent actually used EPO.', .7, GOLD),
                           ('There is no adverse test result.', 1.9, GOLD)], 'FINAL AWARD · ¶105', verdict=(3.0, 'USE OF EPO: NOT PROVEN (¶106)', GREEN)),
    'shelby': lambda: render('shelby', 6.0, 960, shelby),
    'flanagan': lambda: quote('flanagan', 4.6, 'SHALANE FLANAGAN', 'CITIUS MAG', 'I know Shelby did not cheat and would never.', 'BOWERMAN TC COACH · STATEMENT, JUNE 2021'),
    'centro': lambda: quote('centro', 5.0, 'MATTHEW CENTROWITZ', 'FLOTRACK', 'There is no doubt in my mind that she is clean.', 'OLYMPIC 1500 M CHAMPION · JUNE 2021'),
    'doc61': lambda: doc('doc61', 5.7, 960, 10, '61', (560, 790),
                         [('an online purchase of EPO', .5, GOLD), ('was made in Respondent’s name', 1.2, GOLD)], 'FINAL AWARD · ¶61 · DEC 5, 2025'),
    'doc80': lambda: doc('doc80', 8.9, 1920, 12, '80', (420, 760),
                         [('USADA interviewed him for a third time.', .5, CY),
                          ('only because Kipyego pressured him into doing so', 2.6, GOLD),
                          ('the EPO had been purchased for Kipyego’s use alone.', 4.4, GOLD)], 'HIS TESTIMONY TO USADA · AUG 13, 2026 · ¶80',
                         verdict=(6.4, 'KIPYEGO DENIES IT (¶77)', GOLD)),
    'doc114': lambda: doc('doc114', 4.9, 960, 20, '114', (95, 320),
                          [('Respondent contends Kipyego instructed him on how to purchase the EPO and how it should be delivered.', .4, GOLD),
                           ('Kipyego flatly denies', 2.6, RED)], 'FINAL AWARD · ¶114'),
    'calls': lambda: render('calls', 3.9, 960, calls),
    'ruling': lambda: render('ruling', 4.3, 1920, ruling),
}

if __name__ == '__main__':
    for n in (sys.argv[1:] or list(JOBS)): JOBS[n]()
