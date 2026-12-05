"""FUTURE style (sci-fi HUD, Dec 2026 test): same layout/plan keys as vivid.py. Electric-blue glow, decoding captions,
cool grade with scanlines, HUD corner brackets, scan / pixel / holo transitions, synth SFX.
Original VIVID doc follows.
 (owner, Dec 2026): full-width talking head on the top half, B-roll on the bottom half, an exact 50/50 split
with a hard edge (no band, no line). Box-free pop captions on the lower part of the talking head (never crossing the split),
with a colour-shifting hard shadow; key words bigger with a pink->orange->yellow fill. Saturated B-roll. Rotating transitions
(colour slice / RGB glitch zoom / light streak) with synthesized SFX. Stat pops (big gradient number, no box) on the B-roll half.
Face untouched except the vignette (house rule).

usage: python3 editor/vivid.py plan.json
plan keys:
  face        1080x960 talking-head video (A-roll incl. any inserts), 30 fps; its audio is the voice
  words       [{w,s,e}] caption words on the A-roll timeline;  emph: [lowercase key words]
  duration    seconds
  shots       [{t, src, ss=0, focus=[.5,.4], trans='slice'|'glitch'|'streak'|'cut'}]  bottom-half B-roll (image or video)
  top_over    [{t0, t1, src, ss=0, focus}]  replace the TOP half (e.g. a guest/announcer insert shows the race there)
  punches     [t, ...]  quick punch-in + settle shake on the face
  stats       [{t, dur, value, label, sub}]  big number pop on the bottom half (checked facts only)
  credits     [{t0, t1, text}]  small source credit with a gradient underline
  poll        {t, question, options:[a,b]}
  output      path;  sfx_gain (default 0.55)
"""
import sys, os, json, math, re, random, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
FONTD = os.path.join(HERE, 'assets', 'fonts')
W, H, FPS, SEAM = 1080, 1920, 30, 960
BH = H - SEAM
PAL = [(61, 242, 255), (122, 92, 255), (61, 242, 255), (160, 220, 255), (122, 92, 255)]   # electric cyan, ultraviolet, ice
GRAD = [(255, 255, 255), (160, 240, 255), (61, 242, 255)]   # chrome -> ice -> cyan
IMG = ('.jpg', '.jpeg', '.png', '.webp')
SWEAR = re.compile(r"\b(fuck\w*|shit\w*|bitch\w*|ass|asses|motherfuck\w*)\b", re.I)


_fc = {}
def font(size, weight='Black'):
    k = (size, weight)
    if k not in _fc:
        p = os.path.join(FONTD, 'Orbitron.ttf')
        if not os.path.exists(p): sys.exit('missing font: editor/assets/fonts/Orbitron.ttf (google/fonts ofl/orbitron)')
        f = ImageFont.truetype(p, size); f.set_variation_by_name(weight); _fc[k] = f
    return _fc[k]
def mono(size): return ImageFont.truetype(os.path.join(FONTD, 'IBMPlexMono-Medium.ttf'), size)


def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def back_out(x): x = min(1, max(0, x)); c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
_SL = None
def vivid(im):
    global _SL
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(.72)).enhance(1.12)
    a = np.asarray(im, np.float32); lum = a.mean(2, keepdims=True) / 255
    a = a * np.array([.88, .98, 1.08]) + (1 - lum) * np.array([-6, 4, 18])            # teal-blue shadows, cool highs
    if _SL is None or _SL.shape[:2] != a.shape[:2]:
        _SL = np.ones(a.shape[:2] + (1,), np.float32); _SL[::4] = .9                    # fine scanlines
    return Image.fromarray(np.clip(a * _SL, 0, 255).astype(np.uint8))


def cover(im, w, h, fx=.5, fy=.4):
    s = max(w / im.width, h / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy); return im.crop((x, y, x + w, y + h))


class Stream:
    """sequential frame reader, cover-cropped to w x h, starting at ss"""
    def __init__(s, src, ss, w, h, focus=(.5, .4), grade=True):
        s.w, s.h, s.grade = w, h, grade; fx, fy = focus
        vf = (f"fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase,"
              f"crop={w}:{h}:(iw-{w})*{fx}:(ih-{h})*{fy}")
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', src, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                               stdout=subprocess.PIPE)
        s.last = None
    def next(s):
        b = s.p.stdout.read(s.w * s.h * 3)
        if len(b) == s.w * s.h * 3:
            im = Image.frombytes('RGB', (s.w, s.h), b); s.last = vivid(im) if s.grade else im
        return s.last
    def close(s): s.p.stdout.close(); s.p.kill()


def rgb_split(im, dx):
    r, g, b = im.split(); return Image.merge('RGB', (ImageChops.offset(r, dx, 0), g, ImageChops.offset(b, -dx, 0)))


def transition(kind, u, prev, nxt, t):
    if kind in ('slice', 'scan'):        # bright scan line sweeps down, the next shot is written in behind it
        y = int(ease(u) * (BH + 60)) - 30; img = prev.copy(); img.paste(nxt.crop((0, 0, W, max(0, y))), (0, 0))
        gl = Image.new('RGB', (W, BH)); d = ImageDraw.Draw(gl)
        for wd, col in ((90, (20, 90, 140)), (28, (61, 242, 255)), (6, (255, 255, 255))): d.rectangle([0, y - wd / 2, W, y + wd / 2], fill=col)
        return ImageChops.screen(img, gl.filter(ImageFilter.GaussianBlur(10)))
    if kind in ('glitch', 'pixel'):      # pixel dissolve: blocks flip to the next shot, mosaic at the peak
        a = math.sin(u * math.pi); bs = max(1, int(6 + 34 * a))
        rng = np.random.default_rng(7); order = rng.random(((BH + 47) // 48, (W + 47) // 48))
        m = (order < u).repeat(48, 0).repeat(48, 1)[:BH, :W]
        mix = np.where(m[..., None], np.asarray(nxt), np.asarray(prev)); im = Image.fromarray(mix.astype(np.uint8))
        return im.resize((W // bs, BH // bs), Image.NEAREST).resize((W, BH), Image.NEAREST) if bs > 8 else im
    if kind in ('streak', 'holo'):       # hologram flicker: RGB split, line jitter, brightness flicker
        a = math.sin(u * math.pi); src = prev if u < .5 else nxt
        im = rgb_split(src, int(18 * a)); arr = np.asarray(im).copy(); rng = random.Random(int(t * 60))
        for _ in range(int(14 * a)):
            y0 = rng.randrange(0, BH - 6); arr[y0:y0 + 4] = np.roll(arr[y0:y0 + 4], rng.randrange(-60, 60), axis=1)
        im = Image.fromarray(arr)
        if rng.random() < .5 * a: im = ImageEnhance.Brightness(im).enhance(1.6)
        return Image.blend(im, Image.new('RGB', im.size, (61, 242, 255)), .18 * a)
    return nxt if u >= .5 else prev


_cache = {}
GLYPHS = '01<>/\\|#*+=-_ABCDEFHKLMNPRSTXZ'
def word_layer(s, size, shadow, grad):
    key = (s, size, shadow, grad)
    if key in _cache: return _cache[key]
    f = font(size); bb = f.getbbox(s); w, h = bb[2] + 60, bb[3] + 60
    L = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    glow = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(glow).text((30, 26), s, font=f, fill=shadow + (255,), stroke_width=6, stroke_fill=shadow + (255,))
    g1 = glow.filter(ImageFilter.GaussianBlur(16)); L.alpha_composite(g1); L.alpha_composite(g1); L.alpha_composite(glow.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(L); d.text((30, 26), s, font=f, fill=(4, 10, 20, 255), stroke_width=5, stroke_fill=(4, 10, 20, 255))
    if grad:
        g = Image.new('RGBA', L.size); gd = ImageDraw.Draw(g)
        for y in range(h):
            v = y / h; c0, c1 = (GRAD[0], GRAD[1]) if v < .5 else (GRAD[1], GRAD[2]); k = (v % .5) * 2
            gd.line([(0, y), (w, y)], fill=tuple(int(c0[i] + (c1[i] - c0[i]) * k) for i in range(3)) + (255,))
        m = Image.new('L', L.size, 0); ImageDraw.Draw(m).text((30, 26), s, font=f, fill=255); L.paste(g, (0, 0), m)
    else: d.text((30, 26), s, font=f, fill=(240, 252, 255, 255))
    _cache[key] = L; return L

def decoding(s, age, seed):
    """characters resolve left to right out of random glyphs over ~0.18 s"""
    n = len(s); done = int(n * min(1, age / .18)); r = random.Random(seed + int(age * 40))
    return ''.join(ch if (i < done or not ch.strip()) else r.choice(GLYPHS) for i, ch in enumerate(s))

def phrases(words, emph):
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(w); nxt = words[i + 1] if i + 1 < len(words) else None
        brk = (len(cur) >= 3 or re.search(r'[.,?!]$', w['w']) or nxt is None or nxt['s'] - w['e'] > .45
               or sum(len(x['w']) for x in cur) > 16)
        if brk: out.append(cur); cur = []
    res = []
    for k, ph in enumerate(out):
        end = out[k + 1][0]['s'] if k + 1 < len(out) else ph[-1]['e'] + .6
        ws = [(SWEAR.sub(lambda m: m.group(0)[0] + '*' * (len(m.group(0)) - 1), x['w']).upper(), x['s'],
               re.sub(r"[^a-z0-9.']", '', x['w'].lower()).strip('.') in emph) for x in ph]
        res.append((ph[0]['s'], min(end, ph[-1]['e'] + 1.2), ws, PAL[k % len(PAL)]))
    return res


def main(pp):
    P = json.load(open(pp)); os.chdir(os.path.dirname(os.path.abspath(pp)))
    DUR = P['duration']; N = int(DUR * FPS)
    emph = {e.lower() for e in P.get('emph', [])}
    PHR = phrases(json.load(open(P['words'])), emph)
    shots = sorted(P['shots'], key=lambda s: s['t'])
    face = Stream(P['face'], 0, W, SEAM, (.5, .5), grade=False)
    yy, xx = np.mgrid[0:SEAM, 0:W]; r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - SEAM / 2) / (SEAM / 2)) ** 2)
    VIG = np.clip(1 - .35 * np.clip(r - .55, 0, 1) ** 1.5, 0, 1)[..., None]
    photos, streams = {}, {}
    def shot_frame(k, t):
        s = shots[k]; src = s['src']; t1 = shots[k + 1]['t'] if k + 1 < len(shots) else DUR
        if src.lower().endswith(IMG):
            if src not in photos: photos[src] = vivid(cover(Image.open(src).convert('RGB'), W, BH, *s.get('focus', (.5, .4))))
            im = photos[src]; z = 1 + .07 * min(1, max(0, (t - s['t']) / max(.1, t1 - s['t'])))
            cw, ch = int(W / z), int(BH / z)
            return im.crop(((W - cw) // 2, (BH - ch) // 2, (W - cw) // 2 + cw, (BH - ch) // 2 + ch)).resize((W, BH), Image.BILINEAR)
        if k not in streams: streams[k] = Stream(src, s.get('ss', 0), W, BH, s.get('focus', (.5, .4)))
        st = streams[k]
        if t >= s['t'] or st.last is None: return st.next()
        return st.last
    tops = [dict(o) for o in P.get('top_over', [])]
    for o in tops: o['st'] = None

    # ---- SFX plan (synthesized), spaced >= 2.5 s
    SR = 48000; mix = np.zeros((int((DUR + 1) * SR), 2)); last = [-9]
    def env(n, a, rl):
        e = np.ones(n); ai, ri = max(1, int(a * SR)), max(1, int(rl * SR)); e[:ai] = np.linspace(0, 1, ai); e[-ri:] *= np.linspace(1, 0, ri); return e
    def whoosh(seed):
        n = int(.45 * SR); x = np.random.default_rng(seed).normal(0, 1, n); out = np.zeros(n); y = 0
        fc = np.linspace(300, 4200, n) * np.hanning(n * 2)[n:] + 200
        for k in range(n): a = min(.99, 2 * math.pi * fc[k] / SR); y += a * (x[k] - y); out[k] = y
        return out * env(n, .12, .25) * .5
    def zap(seed):
        n = int(.32 * SR); tt = np.arange(n) / SR; f = 1800 * np.exp(-tt * 9) + 120
        s = np.sign(np.sin(2 * math.pi * np.cumsum(f) / SR)) * .35 + np.random.default_rng(seed).normal(0, .25, n)
        return np.round(s * 6) / 6 * env(n, .005, .2) * .38
    def shimmer(seed):
        n = int(.6 * SR); tt = np.arange(n) / SR; base = 2637 * (1 + .03 * (seed % 5))
        s = sum(np.sin(2 * math.pi * base * m * tt + p) for m, p in ((1, 0), (1.19, 1), (1.5, 2), (2, 3)))
        return s / 4 * np.exp(-tt * 5) * env(n, .03, .3) * .3
    def pop(seed):
        n = int(.09 * SR); tt = np.arange(n) / SR; return np.sin(2 * math.pi * ((900 + 60 * (seed % 4)) - 5000 * tt) * tt) * np.exp(-tt * 45) * .32
    def place(sig, t, gain=1.0, force=False):
        if not force and t - last[0] < 2.5: return
        last[0] = t; i = int(max(0, t) * SR); s = sig * gain; mix[i:i + len(s), 0] += s; mix[i:i + len(s), 1] += s
    def sweep(seed):      # scan: rising sine sweep with a soft tail
        n = int(.5 * SR); tt = np.arange(n) / SR; f = 300 + 2600 * (tt / tt[-1]) ** 2
        return np.sin(2 * math.pi * np.cumsum(f) / SR) * env(n, .05, .3) * .22
    def chirp(seed):      # pixel: fast data arpeggio
        n = int(.36 * SR); tt = np.arange(n) / SR; notes = [1320, 1760, 2637, 1975, 2349, 3136]
        f = np.array([notes[(int(x * 40) + seed) % len(notes)] for x in tt])
        return np.sign(np.sin(2 * math.pi * np.cumsum(f) / SR)) * env(n, .005, .12) * .09
    def holo(seed):       # holo: detuned shimmer pad
        n = int(.6 * SR); tt = np.arange(n) / SR
        s = sum(np.sin(2 * math.pi * f * tt) for f in (880, 886, 1320, 1327)) / 4
        return s * np.exp(-tt * 4) * env(n, .04, .3) * .28
    SFX = {'slice': sweep, 'scan': sweep, 'glitch': chirp, 'pixel': chirp, 'streak': holo, 'holo': holo}
    def pop(seed):        # stat / poll: soft digital blip
        n = int(.12 * SR); tt = np.arange(n) / SR; return np.sin(2 * math.pi * (1500 + 300 * (seed % 3)) * tt) * np.exp(-tt * 30) * .25
    for i, s in enumerate(shots[1:], 1):
        if s.get('trans', 'cut') in SFX: place(SFX[s['trans']](i), s['t'] - .2, .9)
    for i, st in enumerate(P.get('stats', [])): place(pop(i), st['t'], .8)
    if P.get('poll'): place(pop(9), P['poll']['t'], .8)
    os.makedirs('build', exist_ok=True)
    with wave.open('build/sfx.wav', 'w') as wv:
        wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())

    out = P['output']; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-i', P['face'], '-i', 'build/sfx.wav',
                            '-filter_complex', f"[2:a]volume={P.get('sfx_gain', .55)}[s];[1:a]aresample=48000[v];[v][s]amix=inputs=2:duration=first:normalize=0[a]",
                            '-map', '0:v', '-map', '[a]', '-t', str(DUR), '-c:v', 'libx264', '-crf', '12', '-preset', 'medium',
                            '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    cuts = [(s['t'], s.get('trans', 'cut'), k) for k, s in enumerate(shots) if k]
    fsmall = font(34)
    for i in range(N):
        t = i / FPS; c = Image.new('RGB', (W, H))
        fr = face.next()
        ov = next((o for o in tops if o['t0'] <= t < o['t1']), None)
        if ov:
            if ov['st'] is None: ov['st'] = Stream(ov['src'], ov.get('ss', 0), W, SEAM, ov.get('focus', (.5, .5)))
            fr = ov['st'].next()
        else:
            pz = 0
            for kt in P.get('punches', []):
                if kt <= t < kt + .5: pz = .06 * (1 - (t - kt) / .5)
            if pz:
                cw, ch = int(W / (1 + pz)), int(SEAM / (1 + pz)); sx = int(math.sin(t * 90) * 6 * pz / .06)
                fr = fr.crop(((W - cw) // 2 + sx, (SEAM - ch) // 2, (W - cw) // 2 + cw + sx, (SEAM - ch) // 2 + ch)).resize((W, SEAM), Image.BILINEAR)
            fr = Image.fromarray((np.asarray(fr) * VIG).astype(np.uint8))
        c.paste(fr, (0, 0))
        memo = {}
        def get(j):
            if j not in memo: memo[j] = shot_frame(j, t)
            return memo[j]
        k = max(j for j, s in enumerate(shots) if s['t'] <= t) if t >= shots[0]['t'] else 0
        bot = get(k)
        for ct, kind, j in cuts:
            u = (t - ct + .18) / .42
            if 0 <= u <= 1 and kind != 'cut': bot = transition(kind, u, get(j - 1), get(j), t)
        c.paste(bot, (0, SEAM))
        d = ImageDraw.Draw(c, 'RGBA')
        # HUD: corner brackets on the B-roll panel + a tiny live timecode (no line on the split)
        cy_ = (61, 242, 255, 210); L_ = 46
        for (x0, y0, sx_, sy_) in ((24, SEAM + 24, 1, 1), (W - 24, SEAM + 24, -1, 1), (24, H - 24, 1, -1), (W - 24, H - 24, -1, -1)):
            d.line([(x0, y0), (x0 + sx_ * L_, y0)], fill=cy_, width=4); d.line([(x0, y0), (x0, y0 + sy_ * L_)], fill=cy_, width=4)
        d.text((W - 300, SEAM + 40), f'REC  {int(t // 60):02d}:{t % 60:05.2f}', font=mono(26), fill=(61, 242, 255, 200))
        if int(t * 2) % 2 == 0: d.ellipse([W - 322, SEAM + 50, W - 308, SEAM + 64], fill=(61, 242, 255, 230))
        # captions: lower part of the talking head, never crossing the split
        for p0, p1, ws, col in PHR:
            if not p0 <= t < p1: continue
            layers = []
            for w, wt, em in ws:
                if t < wt: continue
                age = t - wt; txt = decoding(w, age, hash(w) & 255) if age < .18 else w
                L = word_layer(txt, 78 if em else 62, col, em)
                if age < .08: L = L.copy(); L.putalpha(L.getchannel('A').point(lambda v: int(v * age / .08)))
                layers.append(L)
            if layers:
                tw = sum(l.width for l in layers) + 6 * (len(layers) - 1)
                if tw > W - 40:
                    s_ = (W - 40) / tw; layers = [l.resize((max(1, int(l.width * s_)), max(1, int(l.height * s_)))) for l in layers]; tw = W - 40
                x = (W - tw) // 2
                for l in layers:
                    c.paste(l, (int(x), int(min(SEAM - 120 - l.height / 2, SEAM - 24 - l.height))), l); x += l.width + 6
            break
        # stat pops on the B-roll half
        for st in P.get('stats', []):
            if st['t'] <= t < st['t'] + st['dur']:
                age = t - st['t']; out_a = min(1, (st['t'] + st['dur'] - t) / .25); sc = back_out(age / .22)
                L = word_layer(decoding(st['value'], age, 3) if age < .3 else st['value'], 170, PAL[0], True)
                if out_a < 1: L.putalpha(L.getchannel('A').point(lambda v: int(v * out_a)))
                c.paste(L, ((W - L.width) // 2, SEAM + 300 - L.height // 2), L)
                for j, (txt, sz, yy_) in enumerate(((st.get('label', ''), 54, 470), (st.get('sub', ''), 36, 545))):
                    if not txt: continue
                    a = int(255 * min(1, max(0, (age - .2 - j * .12) / .2)) * out_a); f = mono(sz - 6); tw = d.textlength(txt, font=f)
                    d.text(((W - tw) / 2, SEAM + yy_), txt, font=f, fill=(255, 255, 255, a), stroke_width=6, stroke_fill=(0, 0, 0, a))
        for cr in P.get('credits', []):
            if cr['t0'] <= t < cr['t1']:
                u = ease((t - cr['t0']) / .35); s_ = cr['text']; tw = d.textlength(s_, font=fsmall)
                d.text((48, 1820), s_, font=fsmall, fill=(255, 255, 255, int(255 * u)), stroke_width=4, stroke_fill=(0, 0, 0, int(200 * u)))
                for x in range(int(tw * u)):
                    q = x / max(1, tw); d.line([(48 + x, 1872), (48 + x, 1880)], fill=tuple(int(PAL[1][j] + (PAL[0][j] - PAL[1][j]) * q) for j in range(3)))
        pl = P.get('poll')
        if pl and t >= pl['t']:
            age = t - pl['t']; sc = back_out(age / .25)
            lines = pl['question'].split('|')
            for li, ln in enumerate(lines):          # '|' splits the question into lines
                q = word_layer(ln, 84, PAL[0], False); q = q.resize((max(1, int(q.width * sc)), max(1, int(q.height * sc))))
                if q.width > W - 60: q = q.resize((W - 60, int(q.height * (W - 60) / q.width)))
                c.paste(q, ((W - q.width) // 2, int(SEAM + 230 - (len(lines) - 1) * 55 + li * 110 - q.height / 2)), q)
            for j, (opt, col) in enumerate(zip(pl['options'], (PAL[2], PAL[1]))):
                s2 = back_out((age - .25 - j * .12) / .22)
                if s2 <= .05: continue
                L = word_layer(opt, 110, col, False); L = L.resize((max(1, int(L.width * s2)), max(1, int(L.height * s2))))
                c.paste(L, (int(W * (.27 + .46 * j) - L.width / 2), SEAM + 470 - L.height // 2), L)
            tw = d.textlength('COMMENT BELOW', font=fsmall); d.text(((W - tw) / 2, SEAM + 640), 'COMMENT BELOW', font=fsmall, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
        enc.stdin.write(c.tobytes())
    enc.stdin.close(); enc.wait()
    print('wrote', out)


if __name__ == '__main__':
    main(sys.argv[1])
