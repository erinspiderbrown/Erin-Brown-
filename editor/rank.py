"""RANK style, own look (Dec 28, 2026; owner: the first version "damn near stole his exact editing style, from the font colors, the font").
100% full-screen, a new shot about every 1-1.5 s, constant push/pull, quiet swishes. No split screen anywhere, no upscaling.
Look: upright Inter Display Black, plain white captions that pop in word by word, each number on a race bib, checked numbers in plain white,
the end question on a white card. Never again: Bangers or any slanted comic font, a yellow spoken word, giant yellow "#N" titles.

usage: python3 editor/rank.py plan.json
plan: audio (voice+music wav), words [{w,s,e}], duration, output, accent=[15,92,63] (bib strip colour, change it per video),
  shots  [{t, src, ss=0, focus=[.5,.4], z=[from,to], cap_y}] (cap_y moves the captions for that shot only)      vertical >=1080x1920 video, or photo that covers 1080x1920
  titles [{t, dur, n, name, sub, y=620}]                   race-bib number card over the footage
  stats  [{t, dur, value, label}]                          checked numbers only
  circles[{t, dur, x, y, rx, ry}]                          hand-drawn ring
  bars   [{t, dur, title, rows [[label, value]], hi, src}]    checked data, bars grow in one by one; hi = highlighted row
  lists  [{t, dur, title, rows [[left, right]], times [..], card=false}]  recap list, or card=true for the A/B question; times = when each row lands
  credits[{t0, t1, text}]
  font {path, axes, axes_bold} (optional other face), caps (all-caps captions), cap_size
"""
import sys, os, json, math, re, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS, SR = 1080, 1920, 30, 48000
HERE = os.path.dirname(os.path.abspath(__file__)); FP = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'; FB = FP.replace('Black', 'Bold')
WHT, INK = (255, 255, 255), (18, 18, 20); IMG = ('.jpg', '.jpeg', '.png', '.webp')
ease = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
_c = {}
FONT = {}          # plan 'font': {'path', 'axes', 'axes_bold'} swaps Inter for another face (e.g. the owner's Kumbh Sans)
def F(fp, size):
    if FONT.get('path') and fp in (FP, FB):
        f = ImageFont.truetype(FONT['path'], size)
        if FONT.get('axes'): f.set_variation_by_axes(FONT['axes'] if fp == FP else FONT.get('axes_bold', FONT['axes']))
        return f
    return ImageFont.truetype(fp, size)
def text(s, size, col, stroke=None, fp=FP):
    k = (s, size, col, stroke, fp)
    if k in _c: return _c[k]
    st = stroke or max(3, size // 24); f = F(fp, size); b = f.getbbox(s, stroke_width=st); v = f.getbbox('ÁHgp', stroke_width=st); b = (b[0], v[1], b[2], v[3]); p = 26      # same height for every word, so they share one baseline
    L = Image.new('RGBA', (b[2] - b[0] + 2 * p, b[3] - b[1] + 2 * p)); o = (p - b[0], p - b[1])
    ImageDraw.Draw(L).text((o[0], o[1] + 5), s, font=f, fill=(0, 0, 0, 210), stroke_width=st + 2, stroke_fill=(0, 0, 0, 210))
    L = L.filter(ImageFilter.GaussianBlur(8)); ImageDraw.Draw(L).text(o, s, font=f, fill=col + (255,), stroke_width=st, stroke_fill=(0, 0, 0, 255))
    _c[k] = L; return L
def plain(d, xy, s, size, col, fp=FP, maxw=None, anchor='mm'):       # flat print, no outline: ink on a bib or card
    f = F(fp, size)
    while maxw and f.getlength(s) > maxw: size -= 2; f = F(fp, size)
    d.text(xy, s, font=f, fill=col, anchor=anchor)
def bib(n, name, sub, acc):
    k = ('bib', n, name, sub, acc)
    if k in _c: return _c[k]
    w, h, p = 820, 640, 50; B = Image.new('RGB', (w, h), (247, 246, 242)); d = ImageDraw.Draw(B)
    d.rectangle((0, 0, w, 118), fill=acc); plain(d, (w / 2, 60), 'DUMBEST WAYS TO LOSE' if not sub else sub, 40, WHT, FB, w - 170)
    plain(d, (w / 2, 312), str(n), 340, INK); d.rectangle((0, 488, w, 494), fill=acc); plain(d, (w / 2, 566), name, 74, INK, FP, w - 90)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); g = np.random.default_rng(len(name) + int(n)); f = np.zeros((h, w), np.float32)
    for _ in range(7):                                            # soft creases, like paper that has been run in
        a = g.uniform(0, np.pi); q = xx * np.cos(a) + yy * np.sin(a) - g.uniform(100, 700); f += g.uniform(-1, 1) * q / (1 + (q / 26) ** 2) / 13
    f += g.normal(0, .35, (h, w)); B = Image.fromarray(np.clip(np.asarray(B, np.float32) * (1 + .055 * f[..., None]), 0, 255).astype(np.uint8))
    m = Image.new('L', (w * 2, h * 2)); q = ImageDraw.Draw(m); q.rounded_rectangle((0, 0, 2 * w - 1, 2 * h - 1), 36, fill=255)
    for x in (34, w - 34):
        for y in (34, h - 34): q.ellipse((2 * x - 18, 2 * y - 18, 2 * x + 18, 2 * y + 18), fill=0)
    m = m.resize((w, h), Image.LANCZOS); L = Image.new('RGBA', (w + 2 * p, h + 2 * p)); sh = Image.new('L', L.size); sh.paste(m, (p, p + 16)); sh = sh.filter(ImageFilter.GaussianBlur(20)).point(lambda v: int(v * .6))
    L.putalpha(sh); L.paste(B, (p, p), m); d = ImageDraw.Draw(L)
    for x, s in ((p + 34, 1), (p + w - 34, -1)):                   # safety pins through the top holes
        d.line((x - 24 * s, p + 14, x + 30 * s, p + 46), fill=(120, 124, 130, 255), width=9); d.line((x - 24 * s, p + 13, x + 30 * s, p + 45), fill=(222, 226, 230, 255), width=4); d.ellipse((x + 30 * s - 9, p + 37, x + 30 * s + 9, p + 55), outline=(200, 204, 210, 255), width=4)
    _c[k] = L; return L
def put(c, L, cx, cy, sc=1.0, maxw=960):
    sc = min(sc, sc * maxw / L.width) if L.width > maxw else sc
    if abs(sc - 1) > .005: L = L.resize((max(1, int(L.width * sc)), max(1, int(L.height * sc))), Image.BILINEAR)
    c.paste(L, (int(cx - L.width / 2), int(cy - L.height / 2)), L)
class Shot:
    def __init__(s, d):
        s.d, s.p, s.last = d, None, None; fx, fy = d.get('focus', (.5, .4))
        if d['src'].lower().endswith(IMG):
            im = Image.open(d['src']).convert('RGB'); k = max(W / im.width, H / im.height)
            if k > 1.01: sys.exit(f"too small for full-screen: {d['src']} {im.size}")
            w, h = int(im.width * k + .999), int(im.height * k + .999); im = im.resize((w, h), Image.LANCZOS)
            x, y = int((w - W) * fx), int((h - H) * fy); s.last = im.crop((x, y, x + W, y + H))
        else:
            q = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', d['src']], capture_output=True, text=True).stdout.strip().split(',')
            if int(q[0]) < W or int(q[1]) < H: sys.exit(f"too small for full-screen: {d['src']} {q}")
            s.p = subprocess.Popen(['ffmpeg', '-v', 'fatal', '-ss', str(d.get('ss', 0)), '-i', d['src'], '-vf', f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:in_color_matrix=bt709,crop={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    def next(s):
        if s.p:
            b = s.p.stdout.read(W * H * 3)
            if len(b) == W * H * 3: s.last = Image.frombytes('RGB', (W, H), b)
            elif s.last is None: sys.exit('no frames: ' + s.d['src'])
        return s.last
    def close(s):
        if s.p: s.p.stdout.close(); s.p.kill(); s.p.wait()
def zoom(im, z):
    if z <= 1.002: return im.copy()      # a copy: text is pasted onto the result, and the still is reused
    cw, ch = W / z, H / z; return im.transform((W, H), Image.AFFINE, (1 / z, 0, (W - cw) / 2, 0, 1 / z, (H - ch) / 2), Image.BICUBIC)
def zblur(im, a):
    s = im.resize((W // 2, H // 2)); acc = np.zeros((H // 2, W // 2, 3), np.float32)
    for i in range(7):
        z = 1 + a * i / 6; cw, ch = s.width / z, s.height / z
        acc += np.asarray(s.transform(s.size, Image.AFFINE, (1 / z, 0, (s.width - cw) / 2, 0, 1 / z, (s.height - ch) / 2), Image.BILINEAR), np.float32)
    return Image.fromarray((acc / 7).astype(np.uint8)).resize((W, H), Image.BILINEAR)
def qcard(c, b, t):                                                # the end question on a white card, answers land one by one
    a = t - b['t']; n = len(b['rows']); w, st = 900, 190; h = 210 + n * st; y0 = b.get('y', 470) + int(700 * (1 - ease(a / .25)))
    s = Image.new('L', (W, H)); ImageDraw.Draw(s).rounded_rectangle((90, y0 + 14, 90 + w, y0 + h + 14), 44, fill=150); s = s.filter(ImageFilter.GaussianBlur(24)); c.paste((0, 0, 0), (0, 0), s)
    d = ImageDraw.Draw(c); d.rounded_rectangle((90, y0, 90 + w, y0 + h), 44, fill=(255, 255, 255)); plain(d, (140, y0 + 100), b['title'], 78, INK, maxw=w - 100, anchor='lm')
    for q, (l, v) in enumerate(b['rows']):
        if t < b['times'][q]: continue
        k = ease((t - b['times'][q]) / .2); y = y0 + 265 + q * st; x = 140 + int(60 * (1 - k)); d.rounded_rectangle((x, y - 78, 90 + w - 50, y + 78), 30, fill=(238, 239, 241))
        d.ellipse((x + 24, y - 50, x + 124, y + 50), fill=INK); plain(d, (x + 74, y), l, 60, WHT); plain(d, (x + 156, y), v, 50, INK, FB, 560, 'lm')
def phrases(ws):
    out, cur = [], []
    for i, w in enumerate(ws):
        cur.append(w); n = ws[i + 1] if i + 1 < len(ws) else None
        if len(cur) == 3 or re.search(r'[.,?!]$', w['w']) or not n or n['s'] - w['e'] > .35 or len(' '.join(x['w'] for x in cur)) > 13: out.append(cur); cur = []
    return out
def swish(seed, n=.32):
    n = int(n * SR); x = np.random.default_rng(seed).normal(0, 1, n); S = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    x = np.fft.irfft(S * np.exp(-((np.log(f + 1) - np.log(1500 + 500 * (seed % 3))) / .7) ** 2), n); return x / np.abs(x).max() * np.hanning(n) ** 1.5
def main(pp, seg=None):
    P = json.load(open(pp)); os.chdir(os.path.dirname(os.path.abspath(pp))); FONT.update(P.get('font', {})); D = P['duration']; sh = P['shots']; PH = phrases(P['words'])
    sfx = np.zeros(int((D + 1) * SR)); last = -9; lv = P.get('sfx_level', .10); snd = []
    T = [x['t'] for x in P.get('titles', [])]
    for i, s in enumerate(sh[1:], 1):          # title cards always; other cuts only when 3 s have passed
        big = any(abs(s['t'] - t) < .15 for t in T)
        if big or (s['t'] - last >= 3 and all(abs(s['t'] - t) > 2 for t in T)):
            x = swish(i) * lv * (1.4 if big else 1); a = max(0, int((s['t'] - .16) * SR)); sfx[a:a + len(x)] += x; last = s['t']; snd.append(round(s['t'], 2))
    if seg: return frames(P, PH, T, *seg)
    os.makedirs('work', exist_ok=True)
    with wave.open('work/sfx.wav', 'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(sfx, -1, 1) * 32767).astype('<i2').tobytes())
    print('SFX:', snd); os.makedirs(os.path.dirname(P['output']) or '.', exist_ok=True)
    # split at shot boundaries, render the pieces at the same time, join, then add sound
    n = P.get('jobs', 3); ed = [0] + sorted({min((x['t'] for x in sh[1:]), key=lambda t: abs(t - D * j / n)) for j in range(1, n)}) + [D]
    ps = [subprocess.Popen([sys.executable, os.path.abspath(__file__), os.path.basename(pp), str(ed[j]), str(ed[j + 1]), f'work/seg{j}.mp4']) for j in range(len(ed) - 1)]
    if any([p.wait() for p in ps]): sys.exit('a segment failed')
    open('work/segs.txt', 'w').write(''.join(f"file 'seg{j}.mp4'\n" for j in range(len(ps))))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', 'work/segs.txt', '-i', P['audio'], '-i', 'work/sfx.wav', '-filter_complex', '[1:a]aresample=48000,aformat=channel_layouts=stereo[v];[2:a]aformat=channel_layouts=stereo[s];[v][s]amix=inputs=2:duration=first:normalize=0[a]', '-map', '0:v', '-map', '[a]', '-t', str(D), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', P['output']], check=True)
    for j in range(len(ps)): os.remove(f'work/seg{j}.mp4')
    print('wrote', P['output'])
def frames(P, PH, T, a0, a1, out):
    D, sh = P['duration'], P['shots']
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-c:v', 'libx264', '-crf', str(P.get('crf', 16)), '-preset', 'fast', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    k = max(j for j, x in enumerate(sh) if x['t'] <= a0 + 1e-6); S = Shot(sh[k])
    for i in range(math.ceil(a0 * FPS - 1e-6), math.ceil(a1 * FPS - 1e-6)):
        t = i / FPS
        while k + 1 < len(sh) and sh[k + 1]['t'] <= t + 1e-6: S.close(); k += 1; S = Shot(sh[k])
        s = sh[k]; e = sh[k + 1]['t'] if k + 1 < len(sh) else D; u = (t - s['t']) / max(.1, e - s['t']); z0, z1 = s.get('z', (1.0, 1.07) if k % 2 else (1.07, 1.0))
        z = z0 + (z1 - z0) * u; age = t - s['t']; z *= 1 + .06 * (1 - ease(age / .2)); c = zoom(S.next(), z)
        nt = next((x for x in T if -.12 <= t - x < .14), None)
        if nt is not None: c = zblur(c, .5 * (1 - abs(t - nt) / .14))
        ti = next((x for x in P.get('titles', []) if x['t'] <= t < x['t'] + x['dur']), None)
        if ti:
            a = t - ti['t']; out_ = ease((ti['t'] + ti['dur'] - t) / .16); c = Image.blend(c, Image.new('RGB', (W, H)), .30 * out_)
            L = bib(ti['n'], ti['name'], ti.get('sub'), tuple(P.get('accent', (15, 92, 63)))); drop = ease(a / .22)       # drops in, swings, settles, flies up
            L = L.rotate(-3 + 13 * math.exp(-3.6 * a) * math.cos(11 * a), Image.BICUBIC, expand=True); put(c, L, W / 2, ti.get('y', 620) - 900 * (1 - drop) - 1100 * (1 - out_), 1.0, 1200)
        st = next((x for x in P.get('stats', []) if x['t'] <= t < x['t'] + x['dur']), None)
        if st:
            a = t - st['t']; y = st.get('y', 1090); put(c, text(st['value'], st.get('size', 190), WHT), W / 2, y, 1.3 - .3 * ease(a / .15)); put(c, text(st['label'], 50, WHT, fp=FB), W / 2, y + st.get('size', 190) * .38 + 56, 1)
        for o in P.get('circles', []):
            if o['t'] <= t < o['t'] + o['dur']:
                g = Image.new('RGBA', (W, H)); n = int(80 * ease((t - o['t']) / .35)); pts = [(o['x'] + o['rx'] * (1 + .04 * j / 80) * math.cos(-2 + j / 80 * 6.9), o['y'] + o['ry'] * (1 + .05 * j / 80) * math.sin(-2 + j / 80 * 6.9)) for j in range(n + 1)]
                if n: ImageDraw.Draw(g).line(pts, fill=(255, 255, 255, 255), width=12, joint='curve'); c.paste(g, (0, 0), g)
        for b in P.get('bars', []) + P.get('lists', []):
            if not b['t'] <= t < b['t'] + b['dur']: continue
            if b.get('card'): qcard(c, b, t); continue
            c = Image.blend(c, Image.new('RGB', (W, H)), .62); n = len(b['rows']); y0 = b.get('y', 330); st = min(b.get('step', 105), 900 // n); put(c, text(b['title'], 92, WHT), W / 2, y0 - b.get('ty', 85), 1)
            for q, (l, v) in enumerate(b['rows']):
                a = t - (b['times'][q] if 'times' in b else b['t'] + .12 * q)
                if a < 0: continue
                y = y0 + 45 + q * st; hi = q == b.get('hi'); sz = int(st * .74); co = WHT
                if 'src' in b:
                    x1 = 300 + (W - 300 - 190) * v / max(r[1] for r in b['rows']) * ease(a / .5); ImageDraw.Draw(c).rounded_rectangle((300, y - st * .33, x1, y + st * .33), 10, fill=tuple(P.get('accent', (15, 92, 63))) if hi else (225, 225, 225))
                    L = text(l, sz, co); c.paste(L, (int(290 - L.width + 20), int(y - L.height / 2)), L); L = text(f'{v + 1e-6:.1f}', sz, co); c.paste(L, (int(x1 - 10), int(y - L.height / 2)), L)
                else:
                    L = text(l, sz, WHT); c.paste(L, (int(b.get('x', 250) - L.width / 2), int(y - L.height / 2)), L); L = text(v, sz, co); c.paste(L, (b.get('x', 250) + 90, int(y - L.height / 2)), L)
            if 'src' in b: put(c, text(b['src'], 36, WHT, 3), W / 2, y0 + 45 + n * st + 10, 1)
        for j, p in enumerate(PH):
            end = min(p[-1]['e'] + .3, PH[j + 1][0]['s'] if j + 1 < len(PH) else 1e9)
            if p[0]['s'] <= t < end:
                Ls = [text((lambda x: x.upper() if P.get('caps') else x)(re.sub(r'[.,?!]$', '', w['w']) if P.get('caps') else re.sub(r'[.,]$', '', w['w'])), P.get('cap_size', 88), WHT) for w in p]; gap = -34; tw = sum(l.width for l in Ls) + gap * (len(Ls) - 1); cs = min(1, 960 / tw); x = W / 2 - tw * cs / 2
                for w, l in zip(p, Ls):                            # every word waits for its own time, then pops in where it will stay
                    if w['s'] <= t + .02: put(c, l, x + l.width * cs / 2, s.get('cap_y', P.get('cap_y', 1400)), cs * (.78 + .22 * ease((t + .02 - w['s']) / .11)))
                    x += (l.width + gap) * cs
                break
        for cr in P.get('credits', []):
            if cr['t0'] <= t < cr['t1']: L = text(cr['text'], 30, WHT, 2, FB); c.paste(L, (36, cr.get('y', 112)), L)
        enc.stdin.write(c.tobytes())
    S.close(); enc.stdin.close(); sys.exit(enc.wait())
if __name__ == '__main__': main(sys.argv[1], (float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]) if len(sys.argv) > 2 else None)
