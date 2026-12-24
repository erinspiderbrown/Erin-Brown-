"""PHONE style (Dec 23, 2026): FUTURE layout without the HUD look. Ungraded B-roll (no scanlines, no corner
brackets), hard cuts with a short punch-settle on the new B-roll, a soft air swish only into/out of full-screen,
mixed-case white Inter captions that pop in, small plain credits. Cards are made per project (phone-UI style).
FUTURE doc follows: (sci-fi HUD, Dec 2026 test): same layout/plan keys as vivid.py. Electric-blue glow, decoding captions,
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
    return im    # PHONE: sources as-is, no grade / scanlines
    global _SL
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(.9)).enhance(1.06)
    a = np.asarray(im, np.float32); lum = a.mean(2, keepdims=True) / 255
    a = a * np.array([.95, 1.0, 1.04]) + (1 - lum) * np.array([-3, 2, 8])            # teal-blue shadows, cool highs
    if _SL is None or _SL.shape[:2] != a.shape[:2]:
        _SL = np.ones(a.shape[:2] + (1,), np.float32); _SL[::4] = .965                    # fine scanlines
    return Image.fromarray(np.clip(a * _SL, 0, 255).astype(np.uint8))


def cover(im, w, h, fx=.5, fy=.4):
    s = max(w / im.width, h / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy); return im.crop((x, y, x + w, y + h))


class Stream:
    """sequential frame reader, cover-cropped to w x h, starting at ss"""
    def __init__(s, src, ss, w, h, focus=(.5, .4), grade=True, vf_pre=None):
        s.w, s.h, s.grade = w, h, grade; fx, fy = focus
        vf = ((vf_pre + ',') if vf_pre else '') + (f"fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase:in_color_matrix=bt709:in_range=tv,"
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
    BH = prev.size[1]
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
def word_layer(s, size, shadow=None, grad=False):
    """Plain white word (owner, Dec 5, 2026: "just make it regular white words that's popping up versus the futuristic
    colors and it glitching ... that's doing too much"): Montserrat Black, white fill, thin black outline, soft dark
    drop shadow for legibility. No coloured glow, no gradient fill, no decode/glitch. shadow/grad are ignored."""
    key = (s, size)
    if key in _cache: return _cache[key]
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf', size); bb = f.getbbox(s); w, h = bb[2] + 40, bb[3] + 40
    L = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    sh = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((20, 22), s, font=f, fill=(0, 0, 0, 150), stroke_width=4, stroke_fill=(0, 0, 0, 150))
    L.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(L).text((20, 18), s, font=f, fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
    _cache[key] = L; return L

def decoding(s, age, seed):
    """decode/glitch effect removed (owner, Dec 5, 2026): words appear as-is"""
    return s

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
        ws = [(SWEAR.sub(lambda m: m.group(0)[0] + '*' * (len(m.group(0)) - 1), x['w']), x['s'],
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
        hh = H if s.get('full') else BH
        if src.lower().endswith(IMG):
            key = (src, hh, tuple(s.get('focus', (.5, .4))), tuple(s.get('crop') or ()))
            if key not in photos:
                im0 = Image.open(src).convert('RGB')
                if s.get('crop'): x_, y_, w_, h_ = s['crop']; im0 = im0.crop((x_, y_, x_ + w_, y_ + h_))   # pre-crop photos too (native pixels)
                photos[key] = vivid(cover(im0, W, hh, *s.get('focus', (.5, .4))))
            im = photos[key]; z = 1 + .07 * min(1, max(0, (t - s['t']) / max(.1, t1 - s['t'])))
            cw, ch = int(W / z), int(hh / z)
            return im.crop(((W - cw) // 2, (hh - ch) // 2, (W - cw) // 2 + cw, (hh - ch) // 2 + ch)).resize((W, hh), Image.BILINEAR)
        if k not in streams:
            if s.get('crop'):   # pre-crop [x,y,w,h] of the source (e.g. drop burned-in captions) before cover-scaling
                x_, y_, w_, h_ = s['crop']; streams[k] = Stream(src, s.get('ss', 0), W, hh, (.5, .5), grade=not s.get('nograde'), vf_pre=f'crop={w_}:{h_}:{x_}:{y_}')
            else: streams[k] = Stream(src, s.get('ss', 0), W, hh, s.get('focus', (.5, .4)), grade=not s.get('nograde'))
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
        if not force and t - last[0] < 4.0: return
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
    def ping(seed):       # glassy FM ping
        n = int(.5 * SR); tt = np.arange(n) / SR; f = 1100 + 220 * (seed % 4)
        return np.sin(2 * math.pi * f * tt + 2.5 * np.sin(2 * math.pi * f * 1.41 * tt) * np.exp(-tt * 12)) * np.exp(-tt * 7) * .2
    def air(seed):        # short filtered air swish
        n = int(.35 * SR); x = np.random.default_rng(seed + 50).normal(0, 1, n); out = np.zeros(n); y = 0
        fc = 900 + 2400 * np.sin(np.linspace(0, math.pi, n))
        for k in range(n): a = min(.99, 2 * math.pi * fc[k] / SR); y += a * (x[k] - y); out[k] = y
        return out * env(n, .08, .2) * .32
    def pulse(seed):      # soft low pulse
        n = int(.4 * SR); tt = np.arange(n) / SR; return np.sin(2 * math.pi * (95 - 40 * tt) * tt) * np.exp(-tt * 9) * .35
    POOL = [sweep, chirp, holo, ping, air, pulse]
    PREF = {'scan': (sweep, air), 'slice': (sweep, air), 'pixel': (chirp, ping), 'glitch': (chirp, ping), 'holo': (holo, ping), 'streak': (holo, pulse)}
    SFX = PREF
    def pop(seed):        # stat / poll: soft digital blip
        n = int(.12 * SR); tt = np.arange(n) / SR; return np.sin(2 * math.pi * (1500 + 300 * (seed % 3)) * tt) * np.exp(-tt * 30) * .25
    rng_s = random.Random(11); prev_fn = None; used = 0
    for i, s in enumerate(shots[1:], 1):
        tr = s.get('trans', 'cut')
        if s.get('sfx') is False or not (s.get('full') or shots[i - 1].get('full')): continue   # PHONE: only into/out of full-screen
        if s['t'] - .2 - last[0] >= 4.0: place(air(i), s['t'] - .2, .5 + .2 * rng_s.random())
        continue
        if used % 3 == 2 and not s.get('full'): used += 1; continue          # every third transition stays silent
        opts = [f for f in PREF[tr] if f is not prev_fn] or list(PREF[tr])
        fn = rng_s.choice(opts)
        if s['t'] - .2 - last[0] >= 4.0:
            place(fn(i), s['t'] - .2, .55 + .35 * rng_s.random()); prev_fn = fn
        used += 1

    os.makedirs('build', exist_ok=True)
    with wave.open('build/sfx.wav', 'w') as wv:
        wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())

    out = P['output']; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-i', P['face'], '-i', 'build/sfx.wav',
                            '-filter_complex', f"[2:a]volume={P.get('sfx_gain', .55)}[s];[1:a]aresample=48000[v];[v][s]amix=inputs=2:duration=first:normalize=0[a]",
                            '-map', '0:v', '-map', '[a]', '-t', str(DUR), '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium',
                            '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    cuts = [(s['t'], s.get('trans', 'cut'), k) for k, s in enumerate(shots) if k]
    fsmall = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf', 34)
    for i in range(N):
        t = i / FPS; c = Image.new('RGB', (W, H))
        fr = face.next()
        ov = next((o for o in tops if o['t0'] <= t < o['t1']), None)
        if ov:
            if ov['st'] is None: ov['st'] = Stream(ov['src'], ov.get('ss', 0), W, SEAM, ov.get('focus', (.5, .5)), grade=not ov.get('nograde'), vf_pre=('crop={2}:{3}:{0}:{1}'.format(*ov['crop']) if ov.get('crop') else None))
            fr = ov['st'].next()
        else:
            pz = 0
            for kt in []:   # punch-ins disabled: owner wants the talking head untouched except the vignette (Dec 5, 2026)
                if kt <= t < kt + .5: pz = .06 * (1 - (t - kt) / .5)
            if pz:
                cw, ch = int(W / (1 + pz)), int(SEAM / (1 + pz)); sx = int(math.sin(t * 90) * 6 * pz / .06)
                fr = fr.crop(((W - cw) // 2 + sx, (SEAM - ch) // 2, (W - cw) // 2 + cw + sx, (SEAM - ch) // 2 + ch)).resize((W, SEAM), Image.BILINEAR)
            fr = Image.fromarray((np.asarray(fr) * VIG).astype(np.uint8))
        FACE_FR = fr
        memo = {}
        def get(j):
            if j not in memo:
                fr_ = shot_frame(j, t); age_ = t - shots[j]['t']
                if 0 <= age_ < .24:     # punch-settle on the new shot (B-roll only; the face never moves)
                    z_ = 1 + .07 * (1 - ease(age_ / .24)); w_, h_ = fr_.size; cw_, ch_ = int(w_ / z_), int(h_ / z_)
                    fr_ = fr_.crop(((w_ - cw_) // 2, (h_ - ch_) // 2, (w_ - cw_) // 2 + cw_, (h_ - ch_) // 2 + ch_)).resize((w_, h_), Image.BILINEAR)
                memo[j] = fr_
            return memo[j]
        def hud(cv, top):
            return   # PHONE: no HUD brackets
            d_ = ImageDraw.Draw(cv, 'RGBA'); cy_ = (61, 242, 255, 140); L_ = 28
            for (x0, y0, sx_, sy_) in ((22, top + 22, 1, 1), (W - 22, top + 22, -1, 1), (22, H - 22, 1, -1), (W - 22, H - 22, -1, -1)):
                d_.line([(x0, y0), (x0 + sx_ * L_, y0)], fill=cy_, width=2); d_.line([(x0, y0), (x0, y0 + sy_ * L_)], fill=cy_, width=2)
        def compose(j):
            cv = Image.new('RGB', (W, H))
            if shots[j].get('full'): cv.paste(get(j), (0, 0)); hud(cv, 0)
            else: cv.paste(FACE_FR, (0, 0)); cv.paste(get(j), (0, SEAM)); hud(cv, SEAM)
            return cv
        k = max(j for j, s in enumerate(shots) if s['t'] <= t) if t >= shots[0]['t'] else 0
        c = None
        for ct, kind, j in cuts:
            u = (t - ct + .18) / .42
            if 0 <= u <= 1 and kind != 'cut':
                if shots[j].get('full') or shots[j - 1].get('full'): c = transition(kind, u, compose(j - 1), compose(j), t)
                else:
                    c = Image.new('RGB', (W, H)); c.paste(FACE_FR, (0, 0)); c.paste(transition(kind, u, get(j - 1), get(j), t), (0, SEAM)); hud(c, SEAM)
        if c is None: c = compose(k)
        FULL = bool(shots[k].get('full'))
        d = ImageDraw.Draw(c, 'RGBA')
        # captions: lower part of the talking head, never crossing the split
        for p0, p1, ws, col in PHR:
            if not p0 <= t < p1: continue
            layers = []
            for w, wt, em in ws:
                if t < wt: continue
                age = t - wt
                # plain white pop-in; smaller on full-screen shots so lines stay inside the frame (owner, Dec 5, 2026)
                L = word_layer(w, (60 if em else 52) if FULL else (68 if em else 58))
                if age < .12:
                    sc = .7 + .3 * back_out(age / .12); L = L.resize((max(1, int(L.width * sc)), max(1, int(L.height * sc))), Image.LANCZOS)
                layers.append(L)
            if layers:
                tw = sum(l.width for l in layers) + 4 * (len(layers) - 1)
                MAXW = W - 160      # keep clear of the frame edges and TikTok's side buttons
                if tw > MAXW:
                    s_ = MAXW / tw; layers = [l.resize((max(1, int(l.width * s_)), max(1, int(l.height * s_))), Image.LANCZOS) for l in layers]; tw = MAXW
                x = (W - tw) // 2
                for l in layers:
                    c.paste(l, (int(x), int(1480 - l.height / 2) if FULL else int(min(SEAM - 120 - l.height / 2, SEAM - 24 - l.height))), l); x += l.width + 4
            break
        # stat pops on the B-roll half
        for st in P.get('stats', []):
            if st['t'] <= t < st['t'] + st['dur']:
                age = t - st['t']; out_a = min(1, (st['t'] + st['dur'] - t) / .25); sc = back_out(age / .22)
                L = word_layer(decoding(st['value'], age, 3) if age < .3 else st['value'], 170, PAL[0], True)
                if out_a < 1: L = L.copy(); L.putalpha(L.getchannel('A').point(lambda v: int(v * out_a)))
                SB = 380 if FULL else SEAM + 330   # full: higher, clear of the captions; split: low on the B-roll, off faces
                if L.width > W - 60: L = L.resize((W - 60, int(L.height * (W - 60) / L.width)), Image.LANCZOS)
                c.paste(L, ((W - L.width) // 2, SB + 300 - L.height // 2), L)
                for j, (txt, sz, yy_) in enumerate(((st.get('label', ''), 54, 470), (st.get('sub', ''), 36, 545))):
                    if not txt: continue
                    a = int(255 * min(1, max(0, (age - .2 - j * .12) / .2)) * out_a); f = mono(sz - 6); tw = d.textlength(txt, font=f)
                    d.text(((W - tw) / 2, SB + yy_), txt, font=f, fill=(255, 255, 255, a), stroke_width=6, stroke_fill=(0, 0, 0, a))
        for cr in P.get('credits', []):
            if cr['t0'] <= t < cr['t1']:
                u = ease((t - cr['t0']) / .35); s_ = cr['text']; cf = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 24); tw = d.textlength(s_, font=cf)
                cx_, cy_ = W - 48 - tw, (60 if FULL else SEAM + 60)     # top-right of the B-roll, clear of stats and source labels
                d.text((cx_, cy_), s_, font=cf, fill=(255, 255, 255, int(215 * u)), stroke_width=2, stroke_fill=(0, 0, 0, int(160 * u)))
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
                L = word_layer(opt, 110, col, False); fit = min(1, 440 / L.width)   # each option fits its half (~440 px) so long words never overlap
                L = L.resize((max(1, int(L.width * s2 * fit)), max(1, int(L.height * s2 * fit))))
                c.paste(L, (int(W * (.27 + .46 * j) - L.width / 2), SEAM + 470 - L.height // 2), L)
            tw = d.textlength('COMMENT BELOW', font=fsmall); d.text(((W - tw) / 2, SEAM + 640), 'COMMENT BELOW', font=fsmall, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
        enc.stdin.write(c.tobytes())
    enc.stdin.close(); enc.wait()
    print('wrote', out)


if __name__ == '__main__':
    main(sys.argv[1])
