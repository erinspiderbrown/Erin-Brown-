# Full-screen FX clips for the European sprinters video (1080x1920, 30 fps, BT.709-tagged).
#                   AAU teammates (52-53, his claim; drawn at 52.5)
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
RED = (232, 35, 30)
# sub-10 counts: Wikipedia "10-second barrier", By country / By continent tables (read Dec 12, 2026; latest row 11 July 2026)
EU = [('GBR', 'GREAT BRITAIN', 14, (-1.6, 52.6)), ('FRA', 'FRANCE', 5, (2.4, 46.7)), ('ITA', 'ITALY', 3, (12.6, 42.8)),
      ('TUR', 'TURKEY', 2, (34.5, 39.2)), ('DEU', 'GERMANY', 1, (10.4, 51.0)), ('NOR', 'NORWAY', 1, (9.0, 61.0))]
USA_N, EUR_N = 83, 26

# ---------------------------------------------------------------- 3D Europe map with sub-10 columns
def europe3d(out='fx/europe3d.mp4', dur=6.6):
    import json
    S = 2; WW, HH = W * S, H * S
    g = json.load(open('data/ne_50m_admin_0_countries.geojson'))
    LON0, LAT0, KX = 14.0, 52.0, math.cos(math.radians(52))
    def ll(lon, lat): return ((lon - LON0) * KX, lat - LAT0)          # degrees-ish plane, y north
    shapes = []
    for f in g['features']:
        pr = f['properties']; a3 = pr['ADM0_A3']
        if not (pr['CONTINENT'] == 'Europe' or a3 in ('TUR', 'CYP', 'GEO', 'ARM', 'AZE', 'MAR', 'DZA', 'TUN', 'LBY', 'EGY', 'SYR', 'IRQ', 'IRN', 'LBN', 'ISR', 'JOR', 'KAZ')): continue
        geom = f['geometry']; polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
        for poly in polys:
            ring = [(lo, la) for lo, la in poly[0] if -25 <= lo <= 45 and 33 <= la <= 72]
            if len(ring) > 3: shapes.append((a3, [ll(lo, la) for lo, la in ring], pr['CONTINENT'] == 'Europe' or a3 == 'TUR'))
    hot = {a3: (name, n, ll(*c)) for a3, name, n, c in EU}
    def proj(x, y, z, yaw, dist, pitch):
        ca, sa = math.cos(yaw), math.sin(yaw); X = x * ca - y * sa; Y = x * sa + y * ca      # rotate map
        # camera south of centre, looking north and down
        zc = Y * math.cos(pitch) - z * math.sin(pitch) + dist; yc = Y * math.sin(pitch) + z * math.cos(pitch)
        f = 1150 * S
        return (WW / 2 + f * X / zc, HH * 0.55 - f * yc / zc, zc)
    p = writer(out, dur)
    for n in range(int(dur * FPS)):
        t = n / FPS; e = ease(t / dur)
        yaw = -0.16 + 0.22 * e; pitch = math.radians(58 - 8 * e); dist = 54 - 6 * e
        c = Image.new('RGB', (WW, HH), (4, 9, 20)); d = ImageDraw.Draw(c, 'RGBA')
        for a3, pts, eu in shapes:
            P = [proj(x, y, 0, yaw, dist, pitch) for x, y in pts]
            if min(q[2] for q in P) < 2: continue
            lit = a3 in hot and t > 0.5 + 0.35 * [h[0] for h in EU].index(a3)
            fill = (30, 90, 140, 255) if lit else ((16, 34, 60, 255) if eu else (9, 18, 32, 255))
            d.polygon([q[:2] for q in P], fill=fill, outline=(70, 170, 220, 200 if eu else 70))
        # columns, far to near
        cols = []
        for i, (a3, name, cnt, c0) in enumerate(EU):
            u = ease((t - 0.5 - 0.35 * i) / 0.9)
            if u <= 0: continue
            cc = ll(*c0); cols.append((proj(*cc, 0, yaw, dist, pitch)[2], i, a3, name, cnt, cc, u))
        cols.sort(key=lambda q: -q[0])
        for _, i, a3, name, cnt, (cx, cy), u in cols:
            h = 0.75 * cnt * u + 0.15; w = 0.8
            corners = [(cx - w, cy - w), (cx + w, cy - w), (cx + w, cy + w), (cx - w, cy + w)]
            base = [proj(x, y, 0, yaw, dist, pitch) for x, y in corners]; top = [proj(x, y, h, yaw, dist, pitch) for x, y in corners]
            col = RED if a3 == 'GBR' else (255, 225, 26)
            faces = []
            for k in range(4):
                j = (k + 1) % 4; q = [base[k], base[j], top[j], top[k]]
                faces.append((sum(v[2] for v in q) / 4, [v[:2] for v in q], 0.55 + 0.15 * (k % 2)))
            faces.sort(key=lambda q: -q[0])
            for _, q, sh in faces: d.polygon(q, fill=tuple(int(v * sh) for v in col) + (255,))
            d.polygon([v[:2] for v in top], fill=col + (255,))
            tx, ty = sum(v[0] for v in top) / 4, min(v[1] for v in top)
            num = str(int(round(cnt * u))) if u < 1 else str(cnt)
            fN = F('a', 64 * S); tw = d.textlength(num, font=fN)
            d.text((tx - tw / 2, ty - 84 * S), num, font=fN, fill=WHITE + (255,), stroke_width=4 * S, stroke_fill=(0, 0, 0, 255))
            fL = F('x', 20 * S); tw = d.textlength(name, font=fL)
            bx, by = sum(v[0] for v in base) / 4, max(v[1] for v in base)
            d.text((bx - tw / 2, by + 8 * S), name, font=fL, fill=WHITE + (int(255 * u),), stroke_width=2 * S, stroke_fill=(0, 0, 0, 255))
        c = c.resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(c, 'RGBA'); a0 = int(255 * ease(t / .4))
        ctext(d, 170, "MEN'S 100 M · UNDER 10.00 · ALL-TIME", F('x', 40), (200, 225, 240), a0)
        ctext(d, 225, 'ALL OF EUROPE', F('b', 72), WHITE, a0, 3)
        shown = sum(cnt * ease((t - 0.5 - 0.35 * i) / 0.9) for i, (_, _, cnt, _) in enumerate(EU))
        ctext(d, 300, str(int(round(shown))) if t < 3.2 else str(EUR_N), F('a', 200), (255, 225, 26), 255, 5)
        ctext(d, 1830, 'WIND-LEGAL · SOURCE: WIKIPEDIA, "10-SECOND BARRIER" (2026)', F('m', 24), (170, 200, 220), int(200 * ease((t - 1) / .5)))
        p.stdin.write(c.tobytes())
    p.stdin.close(); p.wait()

# ---------------------------------------------------------------- USA vs Europe bars
def usvseu(out='fx/usvseu.mp4', dur=4.4):
    bg = vignette(backdrop('work/frames/race.png', 24, 0.72))
    rows = [('USA', USA_N, WHITE), ('ALL OF EUROPE', EUR_N, (255, 225, 26))]
    p = writer(out, dur); base = 1260; maxh = 700; bw = 300; gap = 120; x0 = (W - (2 * bw + gap)) // 2
    for n in range(int(dur * FPS)):
        t = n / FPS; c = bg.copy(); d = ImageDraw.Draw(c, 'RGBA'); a0 = int(255 * ease(t / .35))
        ctext(d, 200, "MEN UNDER 10.00 IN THE 100 M", F('x', 44), (200, 225, 240), a0)
        ctext(d, 255, 'ALL-TIME, WIND-LEGAL', F('b', 66), WHITE, a0, 3)
        d.line([(x0 - 30, base), (W - x0 + 30, base)], fill=(255, 255, 255, int(a0 * .5)), width=3)
        for i, (lab, v, col) in enumerate(rows):
            u = ease((t - .35 - i * .2) / 1.0); h = maxh * v / USA_N * u; x = x0 + i * (bw + gap)
            if u <= 0: continue
            d.rectangle([x, base - h, x + bw, base], fill=col + (235,))
            num = str(int(round(v * u))); f = F('a', 120); tw = d.textlength(num, font=f)
            d.text((x + bw / 2 - tw / 2, base - h - 150), num, font=f, fill=WHITE + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))
            f2 = fit(d, lab, 'b', 46, bw + 80); tw = d.textlength(lab, font=f2)
            d.text((x + bw / 2 - tw / 2, base + 24), lab, font=f2, fill=WHITE + (255,), stroke_width=2, stroke_fill=(0, 0, 0, 255))
        ctext(d, 1830, 'SOURCE: WIKIPEDIA, "10-SECOND BARRIER" (2026)', F('m', 24), (170, 200, 220), int(200 * ease((t - 1) / .5)))
        p.stdin.write(c.tobytes())
    p.stdin.close(); p.wait()

# ---------------------------------------------------------------- 3D 350 m rep on an outdoor 400 m track
def oval400(r_off, n=480):
    L, R = 84.39, 36.5 + r_off; per = 2 * L + 2 * math.pi * R; pts = []
    for i in range(n): pts.append(at400(per * i / n, L, R))
    return pts
def at400(s, L=84.39, R=37.0):
    per = 2 * L + 2 * math.pi * R; s %= per
    if s < L: return (-L / 2 + s, -R)
    if s < L + math.pi * R: a = -math.pi / 2 + (s - L) / R; return (L / 2 + R * math.cos(a), R * math.sin(a))
    if s < 2 * L + math.pi * R: return (L / 2 - (s - L - math.pi * R), R)
    a = math.pi / 2 + (s - 2 * L - math.pi * R) / R; return (-L / 2 + R * math.cos(a), R * math.sin(a))

def rep350(out='fx/rep350.mp4', dur=6.2):
    S = 2; WW, HH = W * S, H * S
    inner, outer = oval400(0, 420), oval400(9.8, 420); lanes = [oval400(1.22 * k, 420) for k in range(1, 8)]
    PER = 2 * 84.39 + 2 * math.pi * 37.0; FIN = 84.39   # finish line at the end of the home straight
    def proj(x, y, z, cam_a, cam_r, cam_h):
        cx, cy = cam_r * math.cos(cam_a), cam_r * math.sin(cam_a)
        fx, fy = -cx, -cy; fl = math.hypot(fx, fy); fx, fy = fx / fl, fy / fl; rx, ry = -fy, fx
        dx, dy, dz = x - cx, y - cy, z - cam_h; pitch = math.atan2(cam_h, cam_r)
        zc = dx * fx + dy * fy; xc = dx * rx + dy * ry
        zf = zc * math.cos(pitch) - dz * math.sin(pitch); yf = zc * math.sin(pitch) + dz * math.cos(pitch)
        f = 1000 * S; return (WW / 2 + f * xc / zf, HH * 0.50 - f * yf / zf, zf)
    p = writer(out, dur); RACE = (0.8, 5.0)
    for n in range(int(dur * FPS)):
        t = n / FPS; e = ease(t / dur); cam_a = 4.2 - 0.5 * e; cam_r = 185 - 15 * e; cam_h = 74 - 6 * e
        c = Image.new('RGB', (WW, HH), (4, 9, 20)); d = ImageDraw.Draw(c, 'RGBA')
        for gx in range(-150, 151, 15):
            for p1, p2 in ((proj(gx, -150, 0, cam_a, cam_r, cam_h), proj(gx, 150, 0, cam_a, cam_r, cam_h)),
                           (proj(-150, gx, 0, cam_a, cam_r, cam_h), proj(150, gx, 0, cam_a, cam_r, cam_h))):
                if p1[2] > 1 and p2[2] > 1: d.line([p1[:2], p2[:2]], fill=(40, 90, 130, 60), width=2 * S)
        quads = []
        for i in range(len(inner)):
            j = (i + 1) % len(inner); P = [proj(*inner[i], 0, cam_a, cam_r, cam_h), proj(*inner[j], 0, cam_a, cam_r, cam_h),
                                           proj(*outer[j], 0, cam_a, cam_r, cam_h), proj(*outer[i], 0, cam_a, cam_r, cam_h)]
            if min(q[2] for q in P) > 1: quads.append((sum(q[2] for q in P) / 4, [q[:2] for q in P]))
        quads.sort(key=lambda q: -q[0])
        for z, P in quads:
            k = clamp(1.3 - z / 330); d.polygon(P, fill=(int(150 * k + 30), int(52 * k + 12), int(44 * k + 12), 255))
        for ln in [inner, outer] + lanes:
            pts = [proj(x, y, 0, cam_a, cam_r, cam_h) for x, y in ln]
            d.line([q[:2] for q in pts] + [pts[0][:2]], fill=(255, 255, 255, 140), width=2 * S)
        d.polygon([proj(x * .985, y * .985, 0, cam_a, cam_r, cam_h)[:2] for x, y in oval400(-0.5, 200)], fill=(14, 52, 40, 255))
        # 350 m: start 50 m into the lap (on the back straight side), finish at the finish line
        u = clamp((t - RACE[0]) / (RACE[1] - RACE[0])); m = 350 * (u ** 1.15)
        s0 = FIN + 50 * PER / 400
        def at(mm): return at400(s0 + mm * PER / 400)
        N = int(m / 2)
        for k in range(N):
            a1, a2 = proj(*at(k * 2), 0.3, cam_a, cam_r, cam_h), proj(*at(k * 2 + 2), 0.3, cam_a, cam_r, cam_h)
            q = (k * 2) / 350; col = (int(80 + 175 * q), int(220 - 180 * q), int(255 - 225 * q))
            d.line([a1[:2], a2[:2]], fill=col + (230,), width=8 * S)
        sx, sy, _ = proj(*at(0), 0.3, cam_a, cam_r, cam_h); d.ellipse([sx - 8 * S, sy - 8 * S, sx + 8 * S, sy + 8 * S], fill=(255, 255, 255, 200))
        hx, hy, _ = proj(*at(m), 0.6, cam_a, cam_r, cam_h); r = 15 * S; q = m / 350
        col = (int(80 + 175 * q), int(220 - 180 * q), int(255 - 225 * q))
        glow = Image.new('L', (WW, HH), 0); ImageDraw.Draw(glow).ellipse([hx - r * 3, hy - r * 3, hx + r * 3, hy + r * 3], fill=210)
        c.paste(col, (0, 0), glow.filter(ImageFilter.GaussianBlur(14 * S))); d = ImageDraw.Draw(c, 'RGBA')
        d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=WHITE + (255,))
        c = c.resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(c, 'RGBA'); a0 = int(255 * ease(t / .4))
        ctext(d, 190, 'THE REP THEY SKIP', F('x', 44), (200, 225, 240), a0)
        ctext(d, 250, '350 M · ALL OUT', F('b', 70), WHITE, a0, 3)
        ctext(d, 340, f'{int(m)} M', F('a', 170), col, 255, 4)
        ctext(d, 540, 'SPEED ENDURANCE = LACTIC ACID', F('m', 30), (200, 225, 240), int(255 * ease((t - 2.5) / .5)))
        p.stdin.write(c.tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    todo = sys.argv[1:] or ['europe3d', 'usvseu', 'rep350']
    for name in todo: globals()[name](); print('ok', name)
