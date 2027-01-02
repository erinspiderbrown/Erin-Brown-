"""Animated data cards for the Bolt 9.27 video, 1080x1920 30 fps, on a close-up of red track lanes.
Checked facts only (Berlin 2009, IAAF biomechanics report): 100 WR 9.58 (16 Aug 2009), 200 WR 19.19 (20 Aug 2009, wind -0.3),
50 m sections 5.60 / 4.32 / 4.52 / 4.75, 100 m split 9.92, second 100 9.27.  Content stays out of the caption band y 1330-1480.
usage: python3 cards.py OUTDIR [name ...]"""
import sys, os, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30; FP = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'; FB = '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
YEL = (255, 225, 26); WHT = (255, 255, 255)
def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def back(x): x = min(1, max(0, x)); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
rng = np.random.default_rng(3)
def bg():                                           # lanes running top to bottom, slightly angled, dark vignette
    a = np.zeros((H + 400, W + 400, 3), np.float32) + np.array([168, 56, 42], np.float32); a *= 1 + .10 * rng.normal(0, 1, a.shape[:2] + (1,)).astype(np.float32)
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for x in range(-40, W + 440, 300): d.rectangle((x, 0, x + 14, H + 400), fill=(240, 240, 232))
    im = im.rotate(8, Image.BICUBIC).crop((200, 200, 200 + W, 200 + H)).filter(ImageFilter.GaussianBlur(1.2))
    v = np.asarray(im, np.float32); yy, xx = np.mgrid[0:H, 0:W]; r = np.hypot((xx - W / 2) / W, (yy - H / 2) / H)
    return Image.fromarray((v * (0.42 - .5 * r[..., None] ** 2).clip(.12, 1)).clip(0, 255).astype(np.uint8))
BG = bg()
def T(s, size, col=WHT, f=FP):
    fo = ImageFont.truetype(f, size); b = fo.getbbox(s, stroke_width=size // 20 + 2); L = Image.new('RGBA', (b[2] - b[0] + 60, b[3] - b[1] + 70))
    sh = Image.new('RGBA', L.size); ImageDraw.Draw(sh).text((30 - b[0], 40 - b[1]), s, font=fo, fill=(0, 0, 0, 190), stroke_width=size // 20 + 2, stroke_fill=(0, 0, 0, 190)); L.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(L).text((30 - b[0], 30 - b[1]), s, font=fo, fill=col + (255,), stroke_width=max(3, size // 30), stroke_fill=(0, 0, 0, 255)); return L
def put(c, L, x, y, s=1.0, a=1.0, anchor='c'):
    if s <= .01 or a <= .01: return
    if s != 1: L = L.resize((max(1, int(L.width * s)), max(1, int(L.height * s))), Image.BICUBIC)
    if a < 1: L = L.copy(); L.putalpha(L.getchannel('A').point(lambda v: int(v * a)))
    px = x - L.width // 2 if anchor == 'c' else x if anchor == 'l' else x - L.width
    c.alpha_composite(L, (int(px), int(y - L.height // 2)))
def render(name, dur, draw, out):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-pix_fmt', 'yuv420p',
                          '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', os.path.join(out, name + '.mp4')], stdin=subprocess.PIPE)
    for k in range(int(dur * FPS)):
        t = k / FPS; z = 1.0 + .03 * t / dur; c = BG.resize((int(W * z), int(H * z)), Image.BICUBIC).crop((int(W * (z - 1) / 2), int(H * (z - 1) / 2), int(W * (z - 1) / 2) + W, int(H * (z - 1) / 2) + H)).convert('RGBA')
        draw(c, t); p.stdin.write(c.convert('RGB').tobytes())
    p.stdin.close(); p.wait(); print(name, dur)
def bar(c, x0, y0, x1, y1, col, a=1):
    L = Image.new('RGBA', c.size); ImageDraw.Draw(L).rounded_rectangle((x0, y0, x1, y1), 14, fill=col + (int(255 * a),)); c.alpha_composite(L)
# ---------------------------------------------------------------- cards
def eq(c, t):        # 9.58 + 9.58 = 19.16 ... vs 19.19
    put(c, T('9.58', 190), 540, 360, back((t - .0) / .35)); put(c, T('+  9.58', 190), 480, 590, back((t - .9) / .35))
    if t > 1.7: bar(c, 180, 720, 180 + 720 * ease((t - 1.7) / .3), 734, WHT)
    if t > 2.0: v = 19.16 if t > 2.6 else 9.58 * 2 * ease((t - 2.0) / .6); put(c, T(f'{v:.2f}', 210, YEL), 540, 860, back((t - 2.0) / .3))
    if t > 3.4: put(c, T('2 x 100 WR', 56, WHT, FB), 540, 1010, ease((t - 3.4) / .3), ease((t - 3.4) / .3))
    if t > 4.6: put(c, T('200 WR  19.19', 112), 540, 1210, back((t - 4.6) / .35))
    if t > 5.4: put(c, T('+0.03', 120, YEL), 540, 1640, back((t - 5.4) / .35))
def halves(c, t):    # 9.92 then 9.27
    put(c, T('FIRST 100', 70, WHT, FB), 540, 300, ease(t / .3), ease(t / .3)); put(c, T('9.92', 230), 540, 470, back(t / .35))
    if t > 1.8: put(c, T('SECOND 100', 70, WHT, FB), 540, 860, ease((t - 1.8) / .3), ease((t - 1.8) / .3)); put(c, T('9.27', 260, YEL), 540, 1060, back((t - 1.9) / .35))
    if t > 3.8: put(c, T('-0.65', 110, WHT), 540, 1640, back((t - 3.8) / .35))
SPL = [('0-50', 5.60), ('50-100', 4.32), ('100-150', 4.52), ('150-200', 4.75)]
def splits(c, t):    # 50 m sections, fastest and last highlighted
    put(c, T('EVERY 50 METERS', 74), 540, 230, ease(t / .3), ease(t / .3)); x0, x1 = 360, 1000
    for i, (l, v) in enumerate(SPL):
        a = t - .35 - .35 * i
        if a < 0: continue
        y = 420 + i * 215; hi = (i == 1 and t > 2.4) or (i == 3 and t > 3.4); w = (v - 3.4) / (5.6 - 3.4) * (x1 - x0)
        bar(c, x0, y - 52, x0 + w * ease(a / .5), y + 52, YEL if hi else (235, 235, 235), .95)
        put(c, T(l, 60, WHT, FB), x0 - 24, y, 1, 1, 'r'); put(c, T(f'{v:.2f}', 70), x0 + w * ease(a / .5) - 14, y, 1, ease(a / .5), 'r')
    if t > 2.4 and t < 3.4: put(c, T('fastest 50: 4.32', 64, YEL), 540, 1250, back((t - 2.4) / .3))
    if t > 3.4: put(c, T('last 50: 4.75', 64, YEL), 540, 1250, back((t - 3.4) / .3))
    if t > 4.2: put(c, T('+0.43', 110), 540, 1640, back((t - 4.2) / .35))
def wind(c, t):      # headwind -0.3
    put(c, T('WIND', 90, WHT, FB), 540, 420, ease(t / .3), ease(t / .3)); put(c, T('-0.3 m/s', 200, YEL), 540, 640, back((t - .2) / .35))
    for j in range(5):                                  # streaks blowing against the runner (right to left)
        y = 1010 + j * 48; ph = (t * 1.6 + j * .37) % 1; x = 1100 - ph * 1300
        L = Image.new('RGBA', c.size); ImageDraw.Draw(L).line((x, y, x + 260, y), fill=(255, 255, 255, int(200 * math.sin(math.pi * ph))), width=9); c.alpha_composite(L.filter(ImageFilter.GaussianBlur(2)))
def dates(c, t):     # 100 then 200, four days apart
    put(c, T('BERLIN 2009', 80, WHT, FB), 540, 250, ease(t / .3), ease(t / .3))
    put(c, T('AUG 16', 70, WHT, FB), 540, 450, ease((t - .3) / .3), ease((t - .3) / .3)); put(c, T('100  9.58', 170), 540, 600, back((t - .4) / .35))
    if t > 1.3: put(c, T('AUG 20', 70, WHT, FB), 540, 850, ease((t - 1.3) / .3), ease((t - 1.3) / .3)); put(c, T('200  19.19', 170, YEL), 540, 1000, back((t - 1.4) / .35))
def split927(c, t):  # hook: the number
    put(c, T('100 METERS', 90, WHT, FB), 540, 520, ease(t / .3), ease(t / .3))
    v = 9.27 if t > 1.2 else 12 - 2.73 * ease(t / 1.2); put(c, T(f'{v:.2f}', 330, YEL), 540, 800, back(t / .3))
    if t > 1.6: put(c, T('BERLIN 2009 · 200 M FINAL', 56, WHT, FB), 540, 1050, ease((t - 1.6) / .3), ease((t - 1.6) / .3))
def question(c, t):  # end poll: which one is harder to break
    put(c, T('HARDER TO BREAK?', 86), 540, 330, back(t / .35))
    for i, (s, col) in enumerate([('9.58', WHT), ('19.19', YEL)]):
        a = t - .4 - .3 * i; y = 620 + i * 360
        if a < 0: continue
        L = Image.new('RGBA', c.size); ImageDraw.Draw(L).rounded_rectangle((170, y - 130, 910, y + 130), 40, fill=(0, 0, 0, 150), outline=col + (255,), width=10); c.alpha_composite(L)
        put(c, T(s, 200, col), 540, y, back(a / .35))
CARDS = dict(split927=(split927, 4.0), eq=(eq, 8.0), halves=(halves, 6.0), splits=(splits, 7.0), wind=(wind, 4.0), dates=(dates, 5.0), question=(question, 6.0))
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for n in (sys.argv[2:] or CARDS): f, d = CARDS[n]; render(n, d, f, out)
