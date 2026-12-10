# Full-screen FX clips for the Batten 4x4 video (1080x1920, 30 fps, BT.709-tagged).
#   fx/engage.mp4   Instagram post engagement chart (numbers from the owner's screenshot of @marlinsxctf's post)
#   fx/track3d.mp4  3D indoor 200 m track, 8 laps (4 legs x 2) with a clock to 3:26.50 (#7 all-time, official graphic)
#   fx/compare.mp4  400 m race: him at 49 (10th grade AAU, his claim) vs Batten's average leg (3:26.50 / 4 = 51.6) vs his
#                   AAU teammates (52-53, his claim; drawn at 52.5)
#   fx/history.mp4  program history: 10th season in 2014 (VWU Athletics, May 24, 2014)
# usage: python3 make_fx.py [name ...]
import sys, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W, H, FPS = 1080, 1920, 30
FD = '/home/user/Erin-Brown-/editor/assets/fonts/'
BLUE = (75, 163, 199); NAVY = (8, 18, 38); WHITE = (255, 255, 255); GOLD = (255, 200, 61)
def F(n, s): return ImageFont.truetype(FD + {'b': 'Montserrat-Black.ttf', 'x': 'Montserrat-ExtraBold.ttf', 'a': 'Anton-Regular.ttf', 'm': 'IBMPlexMono-Medium.ttf'}[n], s)
def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def clamp(x): return min(1, max(0, x))

def writer(path, dur):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                             '-t', str(dur), '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709',
                             '-color_trc', 'bt709', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)

def backdrop(src, blur=30, dark=0.62, fy=0.5):
    im = Image.open(src).convert('RGB'); k = max(W / im.width, H / im.height)
    im = im.resize((math.ceil(im.width * k), math.ceil(im.height * k)), Image.LANCZOS)
    x0 = (im.width - W) // 2; y0 = int((im.height - H) * fy); im = im.crop((x0, y0, x0 + W, y0 + H)).filter(ImageFilter.GaussianBlur(blur))
    return Image.blend(im, Image.new('RGB', (W, H), NAVY), dark)

def vignette(im, s=0.55):
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    for i in range(60): d.rectangle([i * 6, i * 9, W - i * 6, H - i * 9], outline=int(255 * s * (1 - i / 60)))
    im.paste((0, 0, 0), (0, 0), m.filter(ImageFilter.GaussianBlur(60))); return im

def ctext(d, y, s, f, fill=WHITE, a=255, stroke=0):
    tw = d.textlength(s, font=f); d.text(((W - tw) / 2, y), s, font=f, fill=fill + (a,), stroke_width=stroke, stroke_fill=(0, 0, 0, a))

def fit(d, s, font_name, size, maxw):
    while size > 20 and d.textlength(s, font=F(font_name, size)) > maxw: size -= 2
    return F(font_name, size)

# ---------------------------------------------------------------- engagement chart
def engage(out='fx/engage.mp4', dur=6.2):
    bg = vignette(backdrop('raw/ph/owner_4.png', 26, 0.70, 0.3))
    rows = [('LIKES', 530, WHITE), ('COMMENTS', 35, WHITE), ('REPOSTS', 59, WHITE), ('SHARES', 2036, BLUE)]
    p = writer(out, dur); top = 1180; maxh = 720; bw = 170; gap = 62; x0 = (W - (4 * bw + 3 * gap)) // 2
    for n in range(int(dur * FPS)):
        t = n / FPS; c = bg.copy(); d = ImageDraw.Draw(c, 'RGBA'); a0 = int(255 * ease(t / .35))
        ctext(d, 200, '@MARLINSXCTF · INSTAGRAM', F('m', 34), (200, 225, 240), a0)
        ctext(d, 250, "MEN'S TOP 10 PERFORMANCES", F('b', 62), WHITE, a0, 3)
        d.line([(x0, top), (W - x0, top)], fill=(255, 255, 255, int(a0 * .5)), width=3)
        for i, (lab, v, col) in enumerate(rows):
            u = ease((t - .4 - i * .18) / .9); h = maxh * v / 2036 * u; x = x0 + i * (bw + gap)
            if u <= 0: continue
            if col == BLUE:
                g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).rectangle([x - 6, top - h - 6, x + bw + 6, top], fill=BLUE + (150,))
                c.paste(g.filter(ImageFilter.GaussianBlur(22)), (0, 0), g.filter(ImageFilter.GaussianBlur(22))); d = ImageDraw.Draw(c, 'RGBA')
            d.rectangle([x, top - h, x + bw, top], fill=col + (235,))
            num = f'{int(round(v * u)):,}'; f = fit(d, num, 'a', 74, bw + 40); tw = d.textlength(num, font=f)
            d.text((x + bw / 2 - tw / 2, top - h - 92), num, font=f, fill=WHITE + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 255))
            f2 = fit(d, lab, 'x', 30, bw + 50); tw = d.textlength(lab, font=f2)
            d.text((x + bw / 2 - tw / 2, top + 22), lab, font=f2, fill=WHITE + (255,))
        u = ease((t - 2.6) / .5)
        if u > 0:   # likes + comments vs shares
            a = int(255 * u)
            ctext(d, 1280, 'LIKES + COMMENTS = 565', F('x', 46), WHITE, a, 2)
            ctext(d, 1340, 'SHARES = 2,036  (3.6×)', F('b', 58), BLUE, a, 3)
        p.stdin.write(c.tobytes())
    p.stdin.close(); p.wait()

# ---------------------------------------------------------------- 3D track
def oval(r_off, n=480):
    """200 m indoor oval (lane-1 line): two 35 m straights and two turns, radius (200-70)/(2*pi). Returns (x, y) in metres."""
    L, R = 35.0, (200 - 70) / (2 * math.pi) + r_off; per = 2 * L + 2 * math.pi * R; pts = []
    for i in range(n):
        s = per * i / n
        if s < L: pts.append((-L / 2 + s, -R))
        elif s < L + math.pi * R: a = -math.pi / 2 + (s - L) / R; pts.append((L / 2 + R * math.cos(a), R * math.sin(a)))
        elif s < 2 * L + math.pi * R: pts.append((L / 2 - (s - L - math.pi * R), R))
        else: a = math.pi / 2 + (s - 2 * L - math.pi * R) / R; pts.append((-L / 2 + R * math.cos(a), R * math.sin(a)))
    return pts

def at_dist(m, r_off=0.5):
    L, R = 35.0, (200 - 70) / (2 * math.pi) + r_off; per = 2 * L + 2 * math.pi * R; s = (m % 200) / 200 * per
    if s < L: return (-L / 2 + s, -R)
    if s < L + math.pi * R: a = -math.pi / 2 + (s - L) / R; return (L / 2 + R * math.cos(a), R * math.sin(a))
    if s < 2 * L + math.pi * R: return (L / 2 - (s - L - math.pi * R), R)
    a = math.pi / 2 + (s - 2 * L - math.pi * R) / R; return (-L / 2 + R * math.cos(a), R * math.sin(a))

def track3d(out='fx/track3d.mp4', dur=6.6):
    S = 2; WW, HH = W * S, H * S
    inner, outer = oval(0, 360), oval(6, 360); lanes = [oval(k, 360) for k in range(1, 6)]
    legc = [(255, 255, 255), BLUE, GOLD, (255, 110, 90)]
    def proj(x, y, z, cam_a, cam_r, cam_h):
        cx, cy = cam_r * math.cos(cam_a), cam_r * math.sin(cam_a)
        fx, fy = -cx, -cy; fl = math.hypot(fx, fy); fx, fy = fx / fl, fy / fl          # forward (horizontal)
        rx, ry = -fy, fx                                                                  # right
        dx, dy, dz = x - cx, y - cy, z - cam_h
        pitch = math.atan2(cam_h, cam_r)                                                  # look down at the centre
        zc = dx * fx + dy * fy; xc = dx * rx + dy * ry
        zf = zc * math.cos(pitch) - dz * math.sin(pitch); yf = zc * math.sin(pitch) + dz * math.cos(pitch)
        f = 900 * S
        return (WW / 2 + f * xc / zf, HH * 0.50 - f * yf / zf, zf)
    p = writer(out, dur); RACE = (0.9, 5.2); TOTAL = 206.5
    for n in range(int(dur * FPS)):
        t = n / FPS; cam_a = 3.55 - 0.55 * ease(t / dur); cam_r = 78 - 10 * ease(t / dur); cam_h = 30 - 4 * ease(t / dur)
        c = Image.new('RGB', (WW, HH), (4, 9, 20)); d = ImageDraw.Draw(c, 'RGBA')
        # floor grid
        for g in range(-60, 61, 6):
            a1 = proj(g, -60, 0, cam_a, cam_r, cam_h); a2 = proj(g, 60, 0, cam_a, cam_r, cam_h)
            b1 = proj(-60, g, 0, cam_a, cam_r, cam_h); b2 = proj(60, g, 0, cam_a, cam_r, cam_h)
            for p1, p2 in ((a1, a2), (b1, b2)):
                if p1[2] > 1 and p2[2] > 1: d.line([p1[:2], p2[:2]], fill=(40, 90, 130, 70), width=2 * S)
        # track surface as depth-sorted quads
        quads = []
        for i in range(len(inner)):
            j = (i + 1) % len(inner); P = [proj(*inner[i], 0, cam_a, cam_r, cam_h), proj(*inner[j], 0, cam_a, cam_r, cam_h),
                                           proj(*outer[j], 0, cam_a, cam_r, cam_h), proj(*outer[i], 0, cam_a, cam_r, cam_h)]
            if min(q[2] for q in P) > 1: quads.append((sum(q[2] for q in P) / 4, [q[:2] for q in P]))
        quads.sort(key=lambda q: -q[0])
        for z, P in quads:
            k = clamp(1.25 - z / 120); d.polygon(P, fill=(int(150 * k + 30), int(52 * k + 12), int(44 * k + 12), 255))
        for ln in [inner, outer] + lanes:
            pts = [proj(x, y, 0, cam_a, cam_r, cam_h) for x, y in ln]
            d.line([q[:2] for q in pts] + [pts[0][:2]], fill=(255, 255, 255, 150), width=2 * S)
        # infield
        inf = [proj(x * .97, y * .97, 0, cam_a, cam_r, cam_h)[:2] for x, y in oval(-0.6, 180)]
        d.polygon(inf, fill=(12, 40, 70, 255))
        # runner: 800 m per leg, 4 legs
        u = clamp((t - RACE[0]) / (RACE[1] - RACE[0])); m = 800 * 4 * u; leg = min(3, int(m // 800)); col = legc[leg]
        trail = [proj(*at_dist(m - k * 1.5), 0.3, cam_a, cam_r, cam_h) for k in range(0, 26)]
        for k in range(len(trail) - 1, 0, -1):
            d.line([trail[k][:2], trail[k - 1][:2]], fill=col + (int(230 * (1 - k / 26)),), width=int(10 * S * (1 - k / 30)))
        hx, hy, hz = proj(*at_dist(m), 0.6, cam_a, cam_r, cam_h); r = 16 * S
        glow = Image.new('L', (WW, HH), 0); ImageDraw.Draw(glow).ellipse([hx - r * 3, hy - r * 3, hx + r * 3, hy + r * 3], fill=200)
        c.paste(col, (0, 0), glow.filter(ImageFilter.GaussianBlur(14 * S))); d = ImageDraw.Draw(c, 'RGBA')
        d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=WHITE + (255,))
        c = c.resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(c, 'RGBA')
        a0 = int(255 * ease(t / .4))
        ctext(d, 190, "BATTEN · MEN'S INDOOR 4×400", F('x', 46), (200, 225, 240), a0)
        ctext(d, 250, '#7 ALL-TIME IN SCHOOL HISTORY', F('b', 58), WHITE, a0, 3)
        sec = TOTAL * u; clock = f'{int(sec // 60)}:{sec % 60:05.2f}'
        ctext(d, 330, clock, F('a', 170), WHITE, 255, 4)
        for k in range(4):
            done = m >= 800 * (k + 1) or (u >= 1); act = leg == k and u < 1
            x = 140 + k * 215; a = 255 if (done or act) else 90
            d.rounded_rectangle([x, 520, x + 180, 600], 14, outline=legc[k] + (a,), width=4, fill=legc[k] + (60 if act else 0,))
            s = f'LEG {k + 1}'; tw = d.textlength(s, font=F('x', 34)); d.text((x + 90 - tw / 2, 540), s, font=F('x', 34), fill=WHITE + (a,))
        ctext(d, 620, '2 LAPS EACH · 200 M INDOOR TRACK', F('m', 30), (200, 225, 240), a0)
        p.stdin.write(c.tobytes())
    p.stdin.close(); p.wait()

# ---------------------------------------------------------------- 400 m race comparison
def compare(out='fx/compare.mp4', dur=5.2):
    bg = vignette(backdrop('work/frames/indoor.png', 22, 0.72))
    rows = [('HIM · 10TH GRADE AAU', 49.0, '49.0', GOLD), ('BATTEN 4×4 · AVG LEG', 206.5 / 4, '51.6', BLUE), ('HIS AAU TEAMMATES', 52.5, '52–53', WHITE)]
    p = writer(out, dur); R0, SCALE = 0.7, 3.4 / 53.0      # race starts at 0.7 s, 53 s of race shown in 3.4 s
    x0, x1 = 90, 990
    for n in range(int(dur * FPS)):
        t = n / FPS; c = bg.copy(); d = ImageDraw.Draw(c, 'RGBA'); a0 = int(255 * ease(t / .35))
        ctext(d, 330, '400 M · ONE LAP EACH', F('m', 34), (200, 225, 240), a0)
        ctext(d, 380, 'WHO WINS THE LEG?', F('b', 74), WHITE, a0, 3)
        rt = max(0, (t - R0) / SCALE)
        ctext(d, 520, f'{min(rt, 53.0):04.1f}', F('a', 120), WHITE, a0, 3)
        for i, (lab, tm, shown, col) in enumerate(rows):
            y = 800 + i * 290; frac = clamp(rt / tm); x = x0 + (x1 - x0) * frac
            d.text((x0, y - 70), lab, font=F('x', 40), fill=WHITE + (a0,), stroke_width=2, stroke_fill=(0, 0, 0, a0))
            d.rounded_rectangle([x0, y, x1, y + 28], 14, fill=(255, 255, 255, int(a0 * .18)))
            d.rounded_rectangle([x0, y, max(x0 + 28, x), y + 28], 14, fill=col + (a0,))
            if frac >= 1:
                u = ease((rt - tm) * SCALE / .25); s = shown
                tw = d.textlength(s, font=F('a', 84)); d.text((x1 - tw, y + 44), s, font=F('a', 84), fill=col + (int(255 * u),), stroke_width=3, stroke_fill=(0, 0, 0, int(255 * u)))
        if t > 4.3:
            ctext(d, 1700, '3:26.50 ÷ 4 = 51.6 PER LEG', F('m', 34), (200, 225, 240), int(255 * ease((t - 4.3) / .3)))
        p.stdin.write(c.tobytes())
    p.stdin.close(); p.wait()

# ---------------------------------------------------------------- program history
def history(out='fx/history.mp4', dur=3.9):
    bg = vignette(backdrop('raw/ph/owner_2.jpg', 26, 0.74, 0.2))
    p = writer(out, dur)
    for n in range(int(dur * FPS)):
        t = n / FPS; c = bg.copy(); d = ImageDraw.Draw(c, 'RGBA'); a0 = int(255 * ease(t / .3))
        ctext(d, 520, 'VIRGINIA WESLEYAN (NOW BATTEN)', F('x', 42), (200, 225, 240), a0)
        ctext(d, 580, 'TRACK & FIELD', F('b', 76), WHITE, a0, 3)
        u = ease((t - .35) / .5); yr = int(2004 + 10 * u)
        ctext(d, 760, str(yr), F('a', 300), WHITE, int(255 * clamp((t - .35) / .2)), 5)
        u2 = ease((t - 1.0) / .4)
        ctext(d, 1110, '10TH SEASON', F('b', 96), BLUE, int(255 * u2), 4)
        u3 = ease((t - 1.7) / .4)
        ctext(d, 1260, 'PROGRAM STARTED ≈2005', F('x', 50), WHITE, int(255 * u3), 2)
        ctext(d, 1700, 'SOURCE: VWU ATHLETICS, MAY 24, 2014', F('m', 28), (200, 225, 240), int(200 * u3))
        p.stdin.write(c.tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    todo = sys.argv[1:] or ['engage', 'track3d', 'compare', 'history']
    for name in todo: globals()[name](); print('ok', name)
