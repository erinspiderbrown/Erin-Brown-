"""Top-half race HUD for the Yaseen Abdalla / Valencia 2026 video (no talking head: ElevenLabs narration).
Renders work/hud.mov (1080x960, 30 fps) with the mixed narration+music as its audio; future.py uses it as the 'face' track.
Every number here is checked (NOTES.md). Keeps y > 730 clear for the captions.
usage: python3 hud.py"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

H_ = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(H_, '..', '..', 'editor', 'assets', 'fonts')
W, H, FPS = 1080, 960, 30
CY, WH, DIM = (61, 242, 255), (255, 255, 255), (170, 190, 210)
W_ = json.load(open(f'{H_}/words_final.json'))
DUR = round(W_[-1]['e'] + 3.4, 2)

_f = {}
def F(name, size, var=None):
    k = (name, size, var)
    if k not in _f:
        f = ImageFont.truetype(os.path.join(FD, name), size)
        if var: f.set_variation_by_name(var)
        _f[k] = f
    return _f[k]
orb = lambda s, v='Black': F('Orbitron.ttf', s, v)
mont = lambda s: F('Montserrat-Black.ttf', s)
mono = lambda s: F('IBMPlexMono-Medium.ttf', s)

def at(word, n=1):
    k = 0
    for x in W_:
        if x['w'].lower().strip('.,?') == word.lower().strip('.,?'):
            k += 1
            if k == n: return x['s']
    raise SystemExit('not found ' + word)

def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def fade(t, t0, d=.35): return ease((t - t0) / d)

# ---------- static background (navy, faint grid, scanlines)
yy, xx = np.mgrid[0:H, 0:W]
BG = np.zeros((H, W, 3), np.float32)
BG[:] = np.array([6, 11, 24], np.float32)
BG += (1 - yy[..., None] / H) * np.array([4, 10, 22], np.float32)
r = np.sqrt(((xx - W * .5) / W) ** 2 + ((yy - H * .35) / H) ** 2)[..., None]
BG += np.clip(.5 - r, 0, 1) * np.array([10, 40, 70], np.float32)
BG[::4] *= .93

def background(t):
    im = Image.fromarray(np.clip(BG, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, 'RGBA'); off = int(t * 12) % 60
    for x in range(-60 + off, W, 60): d.line([(x, 0), (x, H)], fill=CY + (12,), width=1)
    for y in range(-60 + off, H, 60): d.line([(0, y), (W, y)], fill=CY + (12,), width=1)
    return im

def glow_text(im, xy, s, font, fill=WH, a=1.0, glow=CY, anchor='la', spacing=0):
    if a <= 0: return
    L = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text(xy, s, font=font, fill=glow + (int(150 * a),), anchor=anchor)
    L = L.filter(ImageFilter.GaussianBlur(14))
    ImageDraw.Draw(L).text(xy, s, font=font, fill=fill + (int(255 * a),), anchor=anchor, stroke_width=2, stroke_fill=(0, 0, 0, int(200 * a)))
    im.alpha_composite(L)

def text(im, xy, s, font, fill=WH, a=1.0, anchor='la'):
    if a <= 0: return
    ImageDraw.Draw(im).text(xy, s, font=font, fill=fill + (int(255 * a),), anchor=anchor, stroke_width=3, stroke_fill=(0, 0, 0, int(180 * a)))

def tag(im, s, a=1.0):
    """small section label, top-left"""
    d = ImageDraw.Draw(im); f = mono(28)
    d.rectangle([60, 56, 66, 88], fill=CY + (int(255 * a),))
    d.text((80, 54), s, font=f, fill=CY + (int(255 * a),))

def sudan_flag(w, h):
    """red / white / black bands with a green hoist triangle"""
    fl = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(fl)
    d.rectangle([0, 0, w, h // 3], fill=(210, 16, 52)); d.rectangle([0, h // 3, w, 2 * h // 3], fill=(255, 255, 255))
    d.rectangle([0, 2 * h // 3, w, h], fill=(0, 0, 0)); d.polygon([(0, 0), (int(w * .38), h // 2), (0, h)], fill=(0, 114, 41))
    return fl
FLAG = sudan_flag(150, 75)

def rowbar(im, y, a, hi=False, h=64):
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([60, y, W - 60, y + h], fill=(61, 242, 255, int((38 if hi else 14) * a)))
    if hi: d.rectangle([60, y, 67, y + h], fill=CY + (int(255 * a),))

# ---------- scenes
T = dict(s2=at('it\'s'), s3=at('first'), s4=at('paris'), s5=at('now'), s6=at('now', 2))

def scene_title(im, t):
    tag(im, 'VALENCIA · SPAIN', fade(t, 0))
    u = fade(t, .2, .6)
    glow_text(im, (W // 2, 300), 'VALENCIA', orb(128), a=u, anchor='mm')
    text(im, (W // 2, 410), 'MARATHON  ·  42.195 KM', mono(44), DIM, fade(t, .6), 'mm')
    text(im, (W // 2, 470), 'SUN 6 DEC 2026', mono(44), CY, fade(t, 1.0), 'mm')
    d = ImageDraw.Draw(im, 'RGBA'); x1 = 140 + (W - 280) * ease((t - .3) / 1.6)
    d.line([(140, 530), (x1, 530)], fill=CY + (200,), width=3)

def scene_name(im, t):
    t0 = T['s2']; tag(im, 'RESULT · 2ND PLACE', fade(t, t0))
    u = fade(t, at('yaseen'), .4)
    fl = FLAG.copy(); fl.putalpha(fl.getchannel('A').point(lambda v: int(v * u)))
    im.alpha_composite(fl, (W // 2 - 75, 150))
    glow_text(im, (W // 2, 320), 'YASEEN ABDALLA', mont(96), a=u, anchor='mm')
    text(im, (W // 2, 395), 'SUDAN  ·  AGE 25', mono(40), DIM, fade(t, at('sudan,')), 'mm')
    u3 = fade(t, at('2:03:30,'), .3)
    glow_text(im, (W // 2, 530), '2:03:30', orb(150), a=u3, anchor='mm')
    text(im, (W // 2, 640), 'SUDANESE NATIONAL RECORD', mono(36), CY, fade(t, at('sudanese')), 'mm')

def scene_profile(im, t):
    t0 = T['s3']; tag(im, 'WHO HE IS', fade(t, t0))
    im.alpha_composite(FLAG, (W - 60 - 150, 50)) if t > t0 + .2 else None
    glow_text(im, (80, 130), 'YASEEN ABDALLA', mont(74), a=fade(t, t0 + .1))
    rows = [(at('yaseen', 2), 'BORN', '13 AUG 2001  (25)'), (at('his'), 'PARENTS', 'FROM SUDAN'),
            (at('came', 2), 'HOMETOWN', 'LANHAM, MARYLAND, USA'), (at('ran'), 'COLLEGE', 'TEXAS → TENNESSEE → ARKANSAS'),
            (at('chose'), 'REPRESENTS', 'SUDAN')]
    for i, (tt, k, v) in enumerate(rows):
        a = fade(t, tt); y = 250 + i * 86
        if a <= 0: continue
        rowbar(im, y, a, k == 'REPRESENTS')
        text(im, (90, y + 32), k, mono(28), CY, a, 'lm'); text(im, (330, y + 32), v, mont(36), WH, a, 'lm')

def scene_log(im, t):
    t0 = T['s4']; tag(im, 'MARATHON LOG', fade(t, t0))
    rows = [(at('paris'), 'PARIS 2024 · OLYMPICS', '2:11:41', '33RD', False),
            (at('tokyo'), 'TOKYO 2025 · WORLDS', '2:13:32', '21ST', False),
            (at('then', 2), 'VALENCIA HALF · OCT 2026', '59:12', 'NR', False),
            (at('six'), 'VALENCIA · DEC 2026', '2:03:30', '2ND · NR', True)]
    for i, (tt, ev, v, pl, hi) in enumerate(rows):
        a = fade(t, tt); y = 120 + i * 96
        if a <= 0: continue
        rowbar(im, y, a, hi, 78)
        text(im, (90, y + 39), ev, mono(30), WH if hi else DIM, a, 'lm')
        (glow_text if hi else text)(im, (790, y + 39), v, orb(46) if hi else orb(40, 'Bold'), a=a, anchor='rm')
        text(im, (W - 90, y + 39), pl, mono(30), CY, a, 'rm')
    ta = at("that's")
    if ta <= t < at('six'):
        a = fade(t, ta) * min(1, (at('six') - t) / .3)
        text(im, (W // 2, 545), 'US HALF RECORD 59:17 · C. MANTZ', mono(32), WH, a, 'mm')
        text(im, (W // 2, 595), 'HIS 59:12 IS 5 S FASTER · NOT ELIGIBLE (SUDAN)', mono(28), CY, a, 'mm')
    tm = at('eight')
    if t >= tm:
        a = fade(t, tm, .3)
        glow_text(im, (W // 2, 575), '−8:11', orb(120), a=a, anchor='mm')
        text(im, (W // 2, 665), 'MARATHON PB  2:11:41 → 2:03:30', mono(32), DIM, fade(t, tm + .3), 'mm')

KM = [0, 10, 21.1, 30, 35, 40, 42.195]
def track(im, t, km_from, km_to, t_from):
    """progress bar with checkpoint ticks and a glowing marker"""
    d = ImageDraw.Draw(im, 'RGBA'); x0, x1, y = 90, W - 90, 250
    d.line([(x0, y), (x1, y)], fill=(255, 255, 255, 60), width=6)
    km = km_from + (km_to - km_from) * ease((t - t_from) / 1.2)
    xm = x0 + (x1 - x0) * km / 42.195
    d.line([(x0, y), (xm, y)], fill=CY + (230,), width=6)
    for k in KM:
        x = x0 + (x1 - x0) * k / 42.195; d.line([(x, y - 14), (x, y + 14)], fill=(255, 255, 255, 120), width=2)
        lab = {0: '0', 21.1: 'HALF', 42.195: 'FIN'}.get(k, f'{k:g}K')
        d.text((x, y + 30), lab, font=mono(22), fill=(200, 220, 240, 160), anchor='mt')
    g = Image.new('RGBA', im.size); ImageDraw.Draw(g).ellipse([xm - 22, y - 22, xm + 22, y + 22], fill=CY + (200,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(10))); d.ellipse([xm - 10, y - 10, xm + 10, y + 10], fill=WH)

def scene_race(im, t):
    cps = [(T['s5'], 0, 'START', '', [], ''),
           (at('halfway'), 21.1, 'HALF · 21.1 KM', '1:01:36', [], ''),
           (at('30k,'), 30, '30 KM · PACERS OUT', '1:27:51',
            [('DERIBA', 'ETH', 'PACK', 0), ('MELAK', 'ETH', 'PACK', 0), ('MULU', '', 'PACK', 0), ('ABDALLA', 'SUD', 'PACK', 1)], ''),
           (at('by'), 35, '35 KM', '1:42:37',
            [('DERIBA', 'ETH', '1:42:37', 0), ('MELAK', 'ETH', '1:42:37', 0), ('ABDALLA', 'SUD', '+0:08', 1)], ''),
           (at('then', 3), 40, '40 KM', '1:57:00',
            [('DERIBA', 'ETH', '1:57:00', 0), ('MELAK', 'ETH', '+0:05', 0), ('ABDALLA', 'SUD', '+0:16', 1)], 'DERIBA 35–40 KM: 14:23'),
           (at('but', 3), 42.195, 'LAST 2.2 KM · SPLIT', '',
            [('DERIBA', 'ETH', '6:11', 0), ('ABDALLA', 'SUD', '6:14', 1), ('MELAK', 'ETH', '6:35', 0)], 'FROM OFFICIAL 40 KM AND FINISH TIMES'),
           (at("yaseen's"), 42.195, 'FINISH · 42.195 KM', '',
            [('1  DERIBA', 'ETH', '2:03:11', 0), ('2  ABDALLA', 'SUD', '2:03:30', 1), ('3  MELAK', 'ETH', '2:03:40', 0)], 'DERIBA PB · ABDALLA SUDAN NR')]
    i = max(j for j, c in enumerate(cps) if c[0] <= t)
    tt, km, title, clock, rows, note = cps[i]
    tag(im, 'THE RACE · ' + title, fade(t, tt))
    track(im, t, cps[i - 1][1] if i else 0, km, tt)
    if clock: glow_text(im, (W // 2, 140), clock, orb(84), a=fade(t, tt), anchor='mm')
    for j, (n, c, v, hi) in enumerate(rows):
        a = fade(t, tt + .15 + j * .12); y = 330 + j * 78
        rowbar(im, y, a, hi, 66)
        text(im, (95, y + 33), n, mont(38), WH if hi else DIM, a, 'lm')
        text(im, (560, y + 33), c, mono(28), CY if hi else DIM, a, 'lm')
        (glow_text if hi else text)(im, (W - 95, y + 33), v, orb(40, 'Bold'), a=a, anchor='rm')
    if i == 1 and t >= at('42'):
        text(im, (W // 2, 360), '+42 S VS COURSE-RECORD PACE', mono(36), CY, fade(t, at('42')), 'mm')
    if note: text(im, (W // 2, 330 + len(rows) * 78 + 30), note, mono(28), CY, fade(t, tt + .6), 'mm')

def scene_real(im, t):
    t0 = T['s6']; tag(im, 'KEEP IT REAL', fade(t, t0))
    rows = [(at('19'), 'GAP TO WINNER', '+19 S', False),
            (at('no', 1), 'COURSE RECORD (STANDS)', '2:01:48', False),
            (at('broke,'), 'OLD SUDAN NR (HIS OWN)', '2:11:41', False),
            (at('american', 2), 'US RECORD · C. MANTZ', '2:04:43', False),
            (at('ran', 2), 'ABDALLA · NOT US-ELIGIBLE', '2:03:30', True)]
    for i, (tt, k, v, hi) in enumerate(rows):
        a = fade(t, tt); y = 120 + i * 92
        if a <= 0: continue
        rowbar(im, y, a, hi, 76)
        text(im, (90, y + 38), k, mono(30), WH if hi else DIM, a, 'lm')
        (glow_text if hi else text)(im, (W - 90, y + 38), v, orb(44, 'Bold'), a=a, anchor='rm')
    tl = at('lemma\'s')
    if t >= tl: text(im, (W // 2, 120 + 5 * 92 + 40), 'COURSE RECORD: SISAY LEMMA · 2023', mono(28), CY, fade(t, tl), 'mm')

SCENES = [(0, scene_title), (T['s2'] - .1, scene_name), (T['s3'] - .1, scene_profile), (T['s4'] - .1, scene_log),
          (T['s5'] - .1, scene_race), (T['s6'] - .1, scene_real)]

def frame(t):
    im = background(t).convert('RGBA')
    k = max(j for j, s in enumerate(SCENES) if s[0] <= t); t0, fn = SCENES[k]
    L = Image.new('RGBA', (W, H)); fn(L, t)
    u = ease((t - t0) / .3) if k else 1
    if u < 1:   # scan-in: reveal the new scene from the top with a cyan line
        y = int(H * u); m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rectangle([0, 0, W, y], fill=255)
        L.putalpha(Image.composite(L.getchannel('A'), Image.new('L', (W, H), 0), m))
        ImageDraw.Draw(im).line([(0, y), (W, y)], fill=CY + (255,), width=3)
    im.alpha_composite(L)
    return im.convert('RGB')

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:      # preview frames: python3 hud.py 5 15 30 ...
        for s in sys.argv[1:]: frame(float(s)).save(f'{H_}/work/hud_{s}.png')
        raise SystemExit
    audio = f'{H_}/work/mix.wav'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '10', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                          '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                          '-c:a', 'pcm_s24le', '-t', str(DUR), f'{H_}/work/hud.mov'], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('wrote work/hud.mov', DUR)
