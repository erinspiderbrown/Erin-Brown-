"""MANUAL style (owner, Dec 31, 2026): the look of the videos he used to cut by hand (reference: tiktok.com/@erinspiderbrown/video/7699342145890651422).
Talking head on top, real footage below, an exact 50/50 hard split; full-screen footage for stretches. Long holds, plain cuts,
an occasional dotted (halftone) wipe into full-screen. Three-word all-caps captions, white with a black outline, the word being
spoken turns yellow. NOTHING else on screen: no credits, stats, labels, cards, 3D, brackets or grade.

usage: python3 editor/manual.py plan.json [t0 t1]        (t0 t1: render only that range, for a quick check)
plan: face      1080x960 talking-head video; its audio is the voice
      words     json [{w,s,e}] on the face timeline;  duration  seconds;  output  path
      shots     [{t, src, ss=0, full=false, focus=[.5,.5], trans=auto|'cut'|'dots'|'whip'|'zoom'|'flash'|'burn'|'glitch'|'swipe', pan=0, crop=[x,y,w,h]}]
                real footage or photos; src 1080+ wide for the split. crop: pre-crop the source (drop burned-in captions/logos)
                trans left out = auto-picked movie-style transition (owner, Dec 31, 2026: "high quality transitions, movie style
                transitions, sound effects that's not too repetitive, and transition noises"), never the same one twice in a row:
                into full-screen zoom/whip/burn/dots, out of it whip/flash/zoom/glitch, full->full whip/glitch/burn,
                split->split every other swap a bottom-half 'swipe' (the face never moves), the rest plain cuts
                pan: slow drift for a photo (fraction of its size over the shot), default 0 = held still like his
      cap_full_y  caption height on full-screen shots (default: same as the split); lower it when graphics fill the middle
      breaks    [word index, ...]  force a new caption at these words (optional)
      sfx       transition noises (default true): a sound matched to each transition, quiet under the voice, never the same file
                twice in a row, least-recently-used first, at least sfx_gap (default 1.6 s) apart; plain cuts are silent
      auto_trans  false = only the transitions written in the plan (default true)
"""
import sys, os, json, re, subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, SEAM = 1080, 1920, 30, 960
CAP_Y, SIZE, PITCH = 892, 86, 82            # centre of the last caption line, just above the split and never touching it (same height on full-screen shots)
YELLOW, WHITE = (255, 240, 0), (255, 255, 255)
IMG = ('.jpg', '.jpeg', '.png', '.webp')
WIPE = 0.6
_f = ImageFont.truetype(os.path.join(HERE, 'assets', 'fonts', 'KumbhSans.ttf'), SIZE)
_f.set_variation_by_axes([300, 850])


def chunks(words, breaks=()):
    """up to three words; a new caption after a sentence/comma end or a pause"""
    out, cur = [], []
    for i, w in enumerate(words):
        if cur and (len(cur) == 3 or i in breaks or w['s'] - cur[-1]['e'] > .45 or re.search(r'[.?!,]$', cur[-1]['w'])): out.append(cur); cur = []
        cur.append(w)
    if cur: out.append(cur)
    for k, c in enumerate(out):
        nxt = out[k + 1][0]['s'] if k + 1 < len(out) else 1e9
        yield dict(words=[re.sub(r'[.,?!]+$', '', w['w']).upper() for w in c], s=[w['s'] for w in c], t0=c[0]['s'], t1=min(nxt, c[-1]['e'] + .6))


_cc = {}
def caption(ws, on):
    key = (tuple(ws), on)
    if key in _cc: return _cc[key]
    sp = _f.getlength(' ') + 6; lines, cur, x = [], [], 0
    for i, w in enumerate(ws):
        l = _f.getlength(w)
        if cur and x + l > 900: lines.append((cur, x - sp)); cur, x = [], 0
        cur.append((i, w, x)); x += l + sp
    lines.append((cur, x - sp))
    im = Image.new('RGBA', (W, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pos = [((W - lw) / 2 + x, 210 + (k - len(lines) + 1) * PITCH, i, w) for k, (ln, lw) in enumerate(lines) for i, w, x in ln]
    for x, y, i, w in pos:
        for o in range(6): d.text((x + o, y + o), w, font=_f, anchor='lm', fill=(0, 0, 0), stroke_width=8, stroke_fill=(0, 0, 0))
    for x, y, i, w in pos: d.text((x, y), w, font=_f, anchor='lm', fill=YELLOW if i == on else WHITE)
    a = np.asarray(im).astype(np.float32); _cc[key] = (a[..., :3][..., ::-1], a[..., 3:] / 255)
    return _cc[key]


class Clip:
    def __init__(s, src, ss, w, h, focus=(.5, .5), crop=None):
        s.w, s.h, s.last, s.vf = w, h, None, None
        vf = (f'crop={crop[2]}:{crop[3]}:{crop[0]}:{crop[1]},' if crop else '') + f'fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos:out_color_matrix=bt709,crop={w}:{h}:(iw-{w})*{focus[0]}:(ih-{h})*{focus[1]}'
        s.vf = vf
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', src, '-an', '-vf', vf + ',scale=in_color_matrix=bt709,format=bgr24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=10 ** 8); s.src = src
    def tail(s):
        """last frame of the source: used when a part of the render opens a clip that has already ended (outgoing shot under a transition)"""
        r = subprocess.run(['ffmpeg', '-v', 'error', '-sseof', '-0.6', '-i', s.src, '-an', '-vf', s.vf + ',scale=in_color_matrix=bt709,format=bgr24', '-f', 'rawvideo', '-'], capture_output=True).stdout
        n = s.w * s.h * 3
        if len(r) < n: raise RuntimeError(f'no frames could be read from {s.src}')
        return np.frombuffer(r[(len(r) // n - 1) * n:][:n], np.uint8).reshape(s.h, s.w, 3)
    def read(s):
        b = s.p.stdout.read(s.w * s.h * 3)
        if len(b) == s.w * s.h * 3: s.last = np.frombuffer(b, np.uint8).reshape(s.h, s.w, 3)
        elif not getattr(s, 'ended', 0): s.ended = 1; print('WARNING: clip ran out, holding last frame:', s.src, flush=True)
        if s.last is None: s.last = s.tail()
        return s.last
    def close(s): s.p.stdout.close(); s.p.kill(); s.p.wait()


class Photo:
    def __init__(s, src, w, h, focus, pan, n, crop=None):
        im = cv2.imread(src)
        if crop: im = im[crop[1]:crop[1] + crop[3], crop[0]:crop[0] + crop[2]]
        s.im, s.w, s.h, s.f, s.pan, s.n, s.i = im, w, h, focus, pan, n, 0; ih, iw = im.shape[:2]
        s.k = max(w / iw, h / ih)
        if s.k > 1.02: print(f'WARNING: {src} is enlarged {s.k:.2f}x')
        s.still = s.make(0) if not pan else None
    def make(s, u):
        ih, iw = s.im.shape[:2]; k = s.k * (1 + s.pan * u); x = (iw * k - s.w) * s.f[0]; y = (ih * k - s.h) * s.f[1]
        if k < .6: 
            r = cv2.resize(s.im, None, fx=k * 1.6, fy=k * 1.6, interpolation=cv2.INTER_AREA); q = 1 / 1.6
        else: r, q = s.im, k
        return cv2.warpAffine(r, np.float32([[q, 0, -x], [0, q, -y]]), (s.w, s.h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    def read(s):
        if s.still is not None: return s.still
        r = s.make(min(1, s.i / s.n)); s.i += 1; return r
    def close(s): pass


_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_diag = (_xx * .55 + _yy) / (W * .55 + H)                              # sweep from the top-left corner
_c = 14; _r = np.hypot((_xx + _yy) / 1.414 % _c - _c / 2, (_xx - _yy) / 1.414 % _c - _c / 2) / (_c * .72)   # dot screen at 45 degrees
def dots(a, b, u):
    """halftone wipe: the next shot arrives as a black-and-white dot print sweeping in from the corner, then turns to full colour"""
    front = u * 1.75 - _diag                                          # >0: print has arrived; >.45: full colour
    g = cv2.cvtColor(b, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    pr = np.where(_r < np.clip(g * 1.25, 0, 1), 255, 0).astype(np.uint8)[..., None].repeat(3, 2)
    m1 = (_r < np.clip(front / .22, 0, 1.05))[..., None]; m2 = np.clip((front - .38) / .16, 0, 1)[..., None]
    x = np.where(m1, pr, a).astype(np.float32)
    return (x * (1 - m2) + b * m2).astype(np.uint8)


# ---- movie-style transitions (owner, Dec 31, 2026). a = outgoing frame, b = incoming, u = 0..1 progress ----
DUR = dict(dots=.6, whip=.32, swipe=.3, zoom=.42, flash=.36, burn=.7, glitch=.3)
ease = lambda u: u * u * (3 - 2 * u)
def _mblur(x, k, axis=1):
    k = int(k) | 1
    return x if k < 3 else cv2.blur(x, (k, 1) if axis else (1, k))
def whip(a, b, u, d=1):
    """whip-pan: both shots slide with a motion-blur streak that peaks at the cut, so each shot is sharp at its ends"""
    h, w = a.shape[:2]; o = int(w * ease(u)); c = np.empty_like(a)
    if d > 0: c[:, :w - o] = a[:, o:]; c[:, w - o:] = b[:, :o]
    else: c[:, o:] = a[:, :w - o]; c[:, :o] = b[:, w - o:]
    return _mblur(c, 150 * np.sin(np.pi * u) ** 2)
def _scale(x, k):
    h, w = x.shape[:2]
    if k >= 1:
        r = cv2.resize(x, None, fx=k, fy=k, interpolation=cv2.INTER_LINEAR); y0, x0 = (r.shape[0] - h) // 2, (r.shape[1] - w) // 2
        return r[y0:y0 + h, x0:x0 + w]
    return cv2.warpAffine(x, np.float32([[k, 0, w * (1 - k) / 2], [0, k, h * (1 - k) / 2]]), (w, h), borderMode=cv2.BORDER_REFLECT)
def _zblur(x, amt):
    """cheap radial zoom blur: average of a few slightly enlarged copies"""
    if amt < .01: return x
    acc = x.astype(np.float32)
    for j in (1, 2, 3): acc += _scale(x, 1 + amt * j / 3)
    return (acc / 4).astype(np.uint8)
def zoom(a, b, u):
    """zoom-through: punch into the old shot, land out of the new one, with radial blur and a soft light pop at the cut"""
    if u < .5: v = ease(u * 2); f = _zblur(_scale(a, 1 + .55 * v), .12 * v)
    else: v = ease((1 - u) * 2); f = _zblur(_scale(b, 1 + .45 * v), .1 * v)
    g = max(0, 1 - abs(u - .5) * 5) * .35
    return cv2.addWeighted(f, 1, np.full_like(f, 255), g, 0) if g > 0 else f
def flash(a, b, u):
    """camera flash: a fast white-hot exposure bloom between the shots"""
    x = a if u < .35 else b; g = np.exp(-((u - .35) / .13) ** 2)
    return cv2.addWeighted(x, 1 - .25 * g, np.full_like(x, 255), .95 * g, 0)
_leak = {}
def burn(a, b, u):
    """film burn / light leak: a warm orange flare sweeps across and the new shot comes up out of it"""
    h, w = a.shape[:2]
    if (h, w) not in _leak:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); _leak[(h, w)] = (xx / w * .8 + yy / h * .35)
    p = _leak[(h, w)]; front = u * 1.9 - .3
    m = np.clip(1 - np.abs(p - front) / .38, 0, 1) ** 1.6
    base = (a.astype(np.float32) * (1 - ease(np.clip((u - .3) / .4, 0, 1))) + b.astype(np.float32) * ease(np.clip((u - .3) / .4, 0, 1)))
    col = np.float32([40, 140, 255]) * m[..., None] * 1.15 + np.float32([200, 230, 255]) * (m[..., None] ** 4) * .9
    return np.clip(base + col, 0, 255).astype(np.uint8)
_rng = np.random.default_rng(7)
def glitch(a, b, u):
    """digital glitch: RGB split and sliced offsets for a few frames, then the new shot"""
    x = (a if u < .5 else b).copy(); h, w = x.shape[:2]; amt = np.sin(np.pi * u)
    sh = int(26 * amt); x[..., 2] = np.roll(x[..., 2], sh, 1); x[..., 0] = np.roll(x[..., 0], -sh, 1)
    for _ in range(int(9 * amt)):
        y = int(_rng.integers(0, h - 40)); hh = int(_rng.integers(8, 60)); x[y:y + hh] = np.roll(x[y:y + hh], int(_rng.integers(-90, 90)), 1)
    return x
def swipe(a, b, u): return whip(a, b, u, 1)
FX = dict(dots=dots, whip=lambda a, b, u: whip(a, b, u, 1), whipl=lambda a, b, u: whip(a, b, u, -1), swipe=swipe, zoom=zoom, flash=flash, burn=burn, glitch=glitch)

SFX = dict(                                                           # transition noises, picked so no file repeats back to back
    whip=['whoosh_cine_fast', 'whoosh_fast_trans', 'whoosh_fast_sweep', 'air_fast_sweeping', 'whoosh_cine_fast2'],
    whipl=['whoosh_cine_fast', 'whoosh_fast_trans', 'whoosh_fast_sweep', 'air_fast_sweeping', 'whoosh_cine_fast2'],
    swipe=['whoosh_small_sweep', 'air_flying_swoosh', 'whoosh_air_sweep', 'air_wind_passing'],
    zoom=['air_zoom_vacuum', 'whoosh_speeding', 'whoosh_flying_fast'],
    flash=['click_camera_shutter', 'whoosh_quick_accent'],
    burn=['air_cine_wind', 'air_windy_swoosh', 'whoosh_air_sweep'],
    glitch=['whoosh_fast_trans2', 'tick_scifi'],
    dots=['air_short_wind', 'air_flying_swoosh'])
LEVEL = dict(whip=.26, whipl=.26, swipe=.16, zoom=.26, flash=.22, burn=.2, glitch=.18, dots=.22)


def pick_transitions(shots, auto=True):
    """fill in a movie-style transition for every shot whose plan leaves trans out; never the same kind twice in a row"""
    last, nsplit, used = None, 0, {}
    for k, s in enumerate(shots):
        if k == 0: s.setdefault('trans', 'cut'); continue
        if 'trans' in s or not auto:
            s.setdefault('trans', 'cut'); last = s['trans'] if s['trans'] != 'cut' else last; continue
        pf, nf = bool(shots[k - 1].get('full')), bool(s.get('full'))
        if not pf and not nf:
            nsplit += 1; s['trans'] = 'swipe' if nsplit % 2 else 'cut'; continue
        opts = ['zoom', 'whip', 'burn', 'whipl'] if nf and not pf else ['whip', 'flash', 'zoom', 'glitch'] if pf and not nf else ['whipl', 'glitch', 'burn', 'flash']
        opts = [o for o in opts if o.rstrip('l') != (last or '').rstrip('l')] or opts
        s['trans'] = min(opts, key=lambda o: (used.get(o.rstrip('l'), 0), opts.index(o))); last = s['trans']; used[last.rstrip('l')] = used.get(last.rstrip('l'), 0) + 1


def render(P, caps, f0, f1, out):
    shots, dur = P['shots'], P['duration']; T = lambda i: i / FPS
    face = Clip(P['face'], f0 / FPS, W, SEAM); live = {}
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
        '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-video_track_timescale', '15360', out], stdin=subprocess.PIPE)
    starts = [round(s['t'] * FPS) for s in shots] + [round(dur * FPS)]
    def frame(k, i):
        s = shots[k]; h = H if s.get('full') else SEAM
        if k not in live:
            off = (i - starts[k]) / FPS; fo = s.get('focus', (.5, .5))
            live[k] = Photo(s['src'], W, h, fo, s.get('pan', 0), starts[k + 1] - starts[k], s.get('crop')) if s['src'].lower().endswith(IMG) else Clip(s['src'], s.get('ss', 0) + off, W, h, fo, s.get('crop'))
            if isinstance(live[k], Photo): live[k].i = i - starts[k]
        v = live[k].read()
        return v if s.get('full') else np.concatenate([fc, v])
    for i in range(f0, f1):
        fc = face.read(); k = max(j for j in range(len(shots)) if starts[j] <= i)
        tr = shots[k].get('trans', 'cut'); n = round(DUR.get(tr, 0) * FPS); a = i - starts[k]
        if tr in FX and k and a < n:                                    # the old shot keeps playing under the transition
            A, B = frame(k - 1, i), frame(k, i)
            if not shots[k - 1].get('full') and not shots[k].get('full') and tr != 'dots':    # split -> split: only the bottom moves, his face never does
                c = np.concatenate([B[:SEAM], FX[tr](A[SEAM:], B[SEAM:], (a + 1) / n)])
            else: c = FX[tr](A, B, (a + 1) / n)
        else:
            c = frame(k, i)
            for j in [j for j in live if j < k]: live.pop(j).close()
        c = c.copy(); t = T(i) + .5 / FPS
        for cp in caps:
            if cp['t0'] <= t < cp['t1']:
                rgb, al = caption(cp['words'], max(j for j, s in enumerate(cp['s']) if s <= t)); y = (P.get('cap_full_y', CAP_Y) if shots[k].get('full') and a >= n / 2 or tr in FX and k and a < n / 2 and shots[k - 1].get('full') else CAP_Y) - 210
                r = c[y:y + 420]; r[:] = (r * (1 - al) + rgb * al).astype(np.uint8); break
        enc.stdin.write(c.tobytes())
    enc.stdin.close(); enc.wait(); face.close(); [v.close() for v in live.values()]


def voice(P, tmp):
    """house rule: the voice is untouched; only a minimal static trim if it peaks at 0 dBFS, or one static boost if quieter than -14 LUFS"""
    log = subprocess.run(['ffmpeg', '-i', P['face'], '-vn', '-af', 'aresample=48000,aformat=channel_layouts=stereo,ebur128=peak=sample', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', log)[-1]); pk = float(re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', log)[-1])
    g = -14 - I if I < -14 else min(0, -.5 - pk); lim = ',alimiter=limit=0.944:level=disabled' if I < -14 and pk + g > -.5 else ''
    print(f'voice: {I} LUFS, peak {pk} dBFS -> gain {g:+.2f} dB{" + limiter" if lim else ""}')
    hits = []
    if P.get('sfx', True):
        used, lastt, lastf = {}, -9, None
        for s in P['shots']:
            tr = s.get('trans', 'cut')
            if tr not in SFX or s['t'] - lastt < P.get('sfx_gap', 1.6): continue
            c = [f for f in SFX[tr] if f != lastf and os.path.exists(os.path.join(HERE, 'assets', 'sfx', f + '.wav'))]
            if not c: continue
            f = min(c, key=lambda f: used.get(f, -1)); used[f] = s['t']; lastt, lastf = s['t'], f
            lead = DUR.get(tr, .3) * .5 - .12 if tr != 'flash' else DUR['flash'] * .3 - .02
            hits.append((max(0, s['t'] + lead), f, LEVEL[tr] * (1 + .12 * ((len(hits) % 3) - 1))))
        print('SFX:', ', '.join(f'{t:.1f}s {f}' for t, f, _ in hits) or 'none')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', P['face']]
    fl = f'[0:a]aresample=48000,volume={g:.3f}dB{lim},aformat=channel_layouts=stereo[v];'; mix = '[v]'
    for j, (t, f, lv) in enumerate(hits):
        cmd += ['-i', os.path.join(HERE, 'assets', 'sfx', f + '.wav')]; ms = int(t * 1000); r = 1 + .04 * ((j % 3) - 1)
        fl += f'[{j + 1}:a]aresample=48000,aformat=channel_layouts=stereo,asetrate={round(48000 * r)},aresample=48000,atrim=0:1.2,afade=t=out:st=0.8:d=0.4,volume={lv:.3f},adelay={ms}|{ms}[s{j}];'; mix += f'[s{j}]'
    fl += f'{mix}amix=inputs={len(hits) + 1}:normalize=0:duration=first[a]' if hits else '[v]anull[a]'
    subprocess.run(cmd + ['-filter_complex', fl, '-map', '[a]', '-t', str(P['duration']), '-c:a', 'pcm_s16le', tmp + '/a.wav'], check=True)


def main(pp, rng=None):
    P = json.load(open(pp)); os.chdir(os.path.dirname(os.path.abspath(pp))); P['shots'].sort(key=lambda s: s['t']); pick_transitions(P['shots'], P.get('auto_trans', True))
    caps = list(chunks(json.load(open(P['words'])), P.get('breaks', ()))); out = P['output']; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    tmp = 'work/manual_parts'; os.makedirs(tmp, exist_ok=True)
    a, b = [round(x * FPS) for x in rng] if rng else (0, round(P['duration'] * FPS))
    n = min(4, os.cpu_count() or 1); cut = [a + (b - a) * i // n for i in range(n + 1)]
    ps = []
    for i in range(n):
        pid = os.fork()
        if pid == 0:
            cv2.setNumThreads(1)
            try: render(P, caps, cut[i], cut[i + 1], f'{tmp}/{i}.mp4'); os._exit(0)
            except BaseException as e: print('part', i, repr(e), flush=True); os._exit(1)
        ps.append(pid)
    if any(os.waitpid(p, 0)[1] for p in ps): sys.exit('render failed')
    open(tmp + '/l.txt', 'w').write(''.join(f"file '{i}.mp4'\n" for i in range(n)))
    if rng: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', tmp + '/l.txt', '-c', 'copy', out], check=True); return print('wrote', out)
    voice(P, tmp)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', tmp + '/l.txt', '-i', tmp + '/a.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out], check=True)
    fs = sum((P['shots'] + [dict(t=P['duration'])])[k + 1]['t'] - s['t'] for k, s in enumerate(P['shots']) if s.get('full'))
    print(f"wrote {out}: {P['duration']:.1f} s, {len(P['shots'])} shots, full-screen {fs / P['duration']:.0%}")
    print('transitions:', ' '.join(f"{s['t']:.1f}:{s['trans']}" for s in P['shots'][1:]))


if __name__ == '__main__': main(sys.argv[1], [float(x) for x in sys.argv[2:4]] if len(sys.argv) > 3 else None)
