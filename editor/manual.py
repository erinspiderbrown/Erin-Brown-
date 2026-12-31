"""MANUAL style (owner, Dec 31, 2026): the look of the videos he used to cut by hand (reference: tiktok.com/@erinspiderbrown/video/7699342145890651422).
Talking head on top, real footage below, an exact 50/50 hard split; full-screen footage for stretches. Long holds, plain cuts,
an occasional dotted (halftone) wipe into full-screen. Three-word all-caps captions, white with a black outline, the word being
spoken turns yellow. NOTHING else on screen: no credits, stats, labels, cards, 3D, brackets or grade.

usage: python3 editor/manual.py plan.json [t0 t1]        (t0 t1: render only that range, for a quick check)
plan: face      1080x960 talking-head video; its audio is the voice
      words     json [{w,s,e}] on the face timeline;  duration  seconds;  output  path
      shots     [{t, src, ss=0, full=false, focus=[.5,.5], trans='cut'|'dots', pan=0}]   real footage or photos; src 1080+ wide for the split
                pan: slow drift for a photo (fraction of its size over the shot), default 0 = held still like his
      breaks    [word index, ...]  force a new caption at these words (optional)
      sfx       quiet swish on 'dots' wipes (default true)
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
    def __init__(s, src, ss, w, h, focus=(.5, .5)):
        s.w, s.h, s.last = w, h, None
        vf = f'fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos:out_color_matrix=bt709,crop={w}:{h}:(iw-{w})*{focus[0]}:(ih-{h})*{focus[1]}'
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', src, '-an', '-vf', vf + ',scale=in_color_matrix=bt709,format=bgr24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=10 ** 8); s.src = src
    def read(s):
        b = s.p.stdout.read(s.w * s.h * 3)
        if len(b) == s.w * s.h * 3: s.last = np.frombuffer(b, np.uint8).reshape(s.h, s.w, 3)
        elif not getattr(s, 'ended', 0): s.ended = 1; print('WARNING: clip ran out, holding last frame:', s.src, flush=True)
        return s.last
    def close(s): s.p.stdout.close(); s.p.kill(); s.p.wait()


class Photo:
    def __init__(s, src, w, h, focus, pan, n):
        im = cv2.imread(src); s.im, s.w, s.h, s.f, s.pan, s.n, s.i = im, w, h, focus, pan, n, 0; ih, iw = im.shape[:2]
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
            live[k] = Photo(s['src'], W, h, fo, s.get('pan', 0), starts[k + 1] - starts[k]) if s['src'].lower().endswith(IMG) else Clip(s['src'], s.get('ss', 0) + off, W, h, fo)
            if isinstance(live[k], Photo): live[k].i = i - starts[k]
        v = live[k].read()
        return v if s.get('full') else np.concatenate([fc, v])
    for i in range(f0, f1):
        fc = face.read(); k = max(j for j in range(len(shots)) if starts[j] <= i)
        n = round(WIPE * FPS); a = i - starts[k]
        if shots[k].get('trans') == 'dots' and k and a < n: c = dots(frame(k - 1, i), frame(k, i), (a + 1) / n)     # the old shot keeps playing under the wipe
        else:
            c = frame(k, i)
            for j in [j for j in live if j < k]: live.pop(j).close()
        c = c.copy(); t = T(i) + .5 / FPS
        for cp in caps:
            if cp['t0'] <= t < cp['t1']:
                rgb, al = caption(cp['words'], max(j for j, s in enumerate(cp['s']) if s <= t)); y = CAP_Y - 210
                r = c[y:y + 420]; r[:] = (r * (1 - al) + rgb * al).astype(np.uint8); break
        enc.stdin.write(c.tobytes())
    enc.stdin.close(); enc.wait(); face.close(); [v.close() for v in live.values()]


def voice(P, tmp):
    """house rule: the voice is untouched; only a minimal static trim if it peaks at 0 dBFS, or one static boost if quieter than -14 LUFS"""
    log = subprocess.run(['ffmpeg', '-i', P['face'], '-vn', '-af', 'aresample=48000,aformat=channel_layouts=stereo,ebur128=peak=sample', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', log)[-1]); pk = float(re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', log)[-1])
    g = -14 - I if I < -14 else min(0, -.5 - pk); lim = ',alimiter=limit=0.944:level=disabled' if I < -14 and pk + g > -.5 else ''
    print(f'voice: {I} LUFS, peak {pk} dBFS -> gain {g:+.2f} dB{" + limiter" if lim else ""}')
    hits = [s['t'] for s in P['shots'] if s.get('trans') == 'dots'] if P.get('sfx', True) else []
    sw = os.path.join(HERE, 'assets', 'sfx', 'air_short_wind.wav'); cmd = ['ffmpeg', '-v', 'error', '-y', '-i', P['face']]
    if hits and not os.path.exists(sw): print('NOTE: swish sound missing, wipes will be silent (run editor/setup.sh to get it)'); hits = []
    fl = f'[0:a]aresample=48000,volume={g:.3f}dB{lim},aformat=channel_layouts=stereo[v];'; mix = '[v]'
    for j, t in enumerate(hits):
        cmd += ['-i', sw]; ms = int(max(0, t - .1) * 1000); fl += f'[{j + 1}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:1.0,afade=t=out:st=0.6:d=0.4,volume=0.2,adelay={ms}|{ms}[s{j}];'; mix += f'[s{j}]'
    fl += f'{mix}amix=inputs={len(hits) + 1}:normalize=0:duration=first[a]' if hits else '[v]anull[a]'
    subprocess.run(cmd + ['-filter_complex', fl, '-map', '[a]', '-t', str(P['duration']), '-c:a', 'pcm_s16le', tmp + '/a.wav'], check=True)


def main(pp, rng=None):
    P = json.load(open(pp)); os.chdir(os.path.dirname(os.path.abspath(pp))); P['shots'].sort(key=lambda s: s['t'])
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


if __name__ == '__main__': main(sys.argv[1], [float(x) for x in sys.argv[2:4]] if len(sys.argv) > 3 else None)
