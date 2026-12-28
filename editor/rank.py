"""RANK style (Dec 27, 2026; owner: "I like his style of editing", after the @finnontrack study).
100% full-screen, a new shot about every 1-1.5 s, #N title cards, slanted comic captions with the spoken word in yellow,
constant push/pull on every shot, whip-zoom into each title, quiet swishes. No split screen anywhere, no upscaling.

usage: python3 editor/rank.py plan.json
plan: audio (voice+music wav), words [{w,s,e}], duration, output,
  shots  [{t, src, ss=0, focus=[.5,.4], z=[from,to]}]      vertical >=1080x1920 video, or photo that covers 1080x1920
  titles [{t, dur, n, name, sub}]                          #N card over the footage
  stats  [{t, dur, value, label}]                          checked numbers only
  circles[{t, dur, x, y, rx, ry}]                          hand-drawn ring
  bars   [{t, dur, title, rows [[label, value]], hi, src}]    checked data, bars grow in one by one; hi = highlighted row
  lists  [{t, dur, title, rows [[left, right]], times [..]}]  recap list or A/B/C question; times = when each row lands
  credits[{t0, t1, text}]
"""
import sys, os, json, math, re, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS, SR = 1080, 1920, 30, 48000
HERE = os.path.dirname(os.path.abspath(__file__)); FP = os.path.join(HERE, 'assets/fonts/Bangers-Regular.ttf')
YEL, WHT = (255, 214, 10), (255, 255, 255); IMG = ('.jpg', '.jpeg', '.png', '.webp')
ease = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
_c = {}
def text(s, size, col, stroke=None):
    k = (s, size, col)
    if k in _c: return _c[k]
    st = stroke or max(5, size // 11); f = ImageFont.truetype(FP, size); b = f.getbbox(s, stroke_width=st); p = 26
    L = Image.new('RGBA', (b[2] - b[0] + 2 * p, b[3] - b[1] + 2 * p)); o = (p - b[0], p - b[1])
    ImageDraw.Draw(L).text((o[0] + 5, o[1] + 9), s, font=f, fill=(0, 0, 0, 200), stroke_width=st, stroke_fill=(0, 0, 0, 200))
    L = L.filter(ImageFilter.GaussianBlur(5)); ImageDraw.Draw(L).text(o, s, font=f, fill=col + (255,), stroke_width=st, stroke_fill=(0, 0, 0, 255))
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
            if k > 1: sys.exit(f"too small for full-screen: {d['src']} {im.size}")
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
    P = json.load(open(pp)); os.chdir(os.path.dirname(os.path.abspath(pp))); D = P['duration']; sh = P['shots']; PH = phrases(P['words'])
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
            c = Image.blend(c, Image.new('RGB', (W, H)), .32); a = t - ti['t']; pop = 1.35 - .35 * ease(a / .16)
            y = ti.get('y', 420); put(c, text('#' + str(ti['n']), 360, YEL), W / 2, y, pop); put(c, text(ti['name'], 180, WHT), W / 2, y + 250, pop)
            if ti.get('sub') and a > .25: put(c, text(ti['sub'], 78, YEL), W / 2, y + 390, 1)
        st = next((x for x in P.get('stats', []) if x['t'] <= t < x['t'] + x['dur']), None)
        if st:
            a = t - st['t']; y = st.get('y', 1090); put(c, text(st['value'], 270, YEL), W / 2, y, 1.3 - .3 * ease(a / .15)); put(c, text(st['label'], 72, WHT), W / 2, y + 165, 1)
        for o in P.get('circles', []):
            if o['t'] <= t < o['t'] + o['dur']:
                g = Image.new('RGBA', (W, H)); n = int(80 * ease((t - o['t']) / .35)); pts = [(o['x'] + o['rx'] * (1 + .04 * j / 80) * math.cos(-2 + j / 80 * 6.9), o['y'] + o['ry'] * (1 + .05 * j / 80) * math.sin(-2 + j / 80 * 6.9)) for j in range(n + 1)]
                if n: ImageDraw.Draw(g).line(pts, fill=(235, 25, 25, 255), width=15, joint='curve'); c.paste(g, (0, 0), g)
        for b in P.get('bars', []) + P.get('lists', []):
            if not b['t'] <= t < b['t'] + b['dur']: continue
            c = Image.blend(c, Image.new('RGB', (W, H)), .62); n = len(b['rows']); y0 = b.get('y', 330); st = min(b.get('step', 105), 900 // n); put(c, text(b['title'], 92, WHT), W / 2, y0 - b.get('ty', 85), 1)
            for q, (l, v) in enumerate(b['rows']):
                a = t - (b['times'][q] if 'times' in b else b['t'] + .12 * q)
                if a < 0: continue
                y = y0 + 45 + q * st; hi = q == b.get('hi'); sz = int(st * .74); co = YEL if hi else WHT
                if 'src' in b:
                    x1 = 300 + (W - 300 - 190) * v / max(r[1] for r in b['rows']) * ease(a / .5); ImageDraw.Draw(c).rounded_rectangle((300, y - st * .33, x1, y + st * .33), 10, fill=(226, 32, 28) if hi else (235, 235, 235))
                    L = text(l, sz, co); c.paste(L, (int(290 - L.width + 20), int(y - L.height / 2)), L); L = text(f'{v + 1e-6:.1f}', sz, co); c.paste(L, (int(x1 - 10), int(y - L.height / 2)), L)
                else:
                    L = text(l, sz, YEL); c.paste(L, (int(b.get('x', 250) - L.width / 2), int(y - L.height / 2)), L); L = text(v, sz, co); c.paste(L, (b.get('x', 250) + 90, int(y - L.height / 2)), L)
            if 'src' in b: put(c, text(b['src'], 36, WHT, 3), W / 2, y0 + 45 + n * st + 10, 1)
        for j, p in enumerate(PH):
            end = min(p[-1]['e'] + .3, PH[j + 1][0]['s'] if j + 1 < len(PH) else 1e9)
            if p[0]['s'] <= t < end:
                act = max(q for q, w in enumerate(p) if w['s'] <= t); Ls = [text(re.sub(r'[.,]$', '', w['w']).upper(), 104, YEL if q == act else WHT) for q, w in enumerate(p)]
                gap = -40; tw = sum(l.width for l in Ls) + gap * (len(Ls) - 1); m = Image.new('RGBA', (tw, max(l.height for l in Ls))); x = 0
                for l in Ls: m.alpha_composite(l, (x, m.height - l.height)); x += l.width + gap
                put(c, m, W / 2, 1400, .82 + .18 * ease((t - p[0]['s']) / .1), 940); break
        for cr in P.get('credits', []):
            if cr['t0'] <= t < cr['t1']: L = text(cr['text'], 34, WHT, 3); c.paste(L, (36, 150), L)
        enc.stdin.write(c.tobytes())
    S.close(); enc.stdin.close(); sys.exit(enc.wait())
if __name__ == '__main__': main(sys.argv[1], (float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]) if len(sys.argv) > 2 else None)
