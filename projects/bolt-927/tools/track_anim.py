"""Top-down 200 m animation: lane 5 from the start of the bend to the finish, race clock and checked splits
(Bolt 19.19, Berlin 2009: 50 m 5.60, 100 m 9.92, 150 m 14.44, 200 m 19.19 -> second 100 = 9.27; IAAF biomechanics report).
usage: python3 track_anim.py OUT.mp4   (1080x1920, 30 fps; the run plays at 2x, the clock shows real race time)"""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30; FP = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
S = 10.0                                   # px per metre
R0, LW, NL = 36.5, 1.22, 8                 # inner bend radius, lane width, lanes
cx, cy = W / 2, 505                        # top bend centre
STR = 84.39                                 # straight (m): a 200 is 115.61 m of bend + 84.39 m of straight in every lane
cy2 = cy + STR * S                          # bottom bend centre
def lane_r(l): return R0 + (l - 1) * LW + 0.3   # running line
R5 = lane_r(5); bend_len = 200 - STR; PHI0 = np.pi - bend_len / R5     # lane 5 starts part-way round the bend (stagger)
# geometry: bend is the top half circle, runners go counter-clockwise: start at the right end of the bend, over the top, down the left straight
def pos(d):
    if d <= bend_len:
        a = PHI0 + d / R5; return cx + R5 * S * np.cos(a), cy - R5 * S * np.sin(a)
    return cx - R5 * S, cy + (d - bend_len) * S
SPL = [(0, 0), (50, 5.60), (100, 9.92), (150, 14.44), (200, 19.19)]
def dist(t):                                # race time -> metres, piecewise linear between the real 50 m splits
    for (d0, t0), (d1, t1) in zip(SPL, SPL[1:]):
        if t <= t1: return d0 + (d1 - d0) * (t - t0) / (t1 - t0)
    return 200
# static track
rng = np.random.default_rng(7)
base = np.zeros((H, W, 3), np.float32) + np.array([38, 92, 52], np.float32)        # infield grass
g = rng.normal(0, 1, (H // 4, W // 4)).astype(np.float32); g = np.asarray(Image.fromarray(((g + 3) * 40).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 120 - 1
base *= (1 + .06 * g[..., None])
for i in range(0, H, 90): base[i:i + 45] *= 1.05                                    # mowing stripes
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def band(r_in, r_out):                     # mask of the track surface between radii (bend + left/right straights down to the bottom)
    dx, dy = xx - cx, yy - cy; rr = np.hypot(dx, dy) / S
    top = (dy <= 0) & (rr >= r_in) & (rr <= r_out)
    side = (dy > 0) & (yy <= cy2) & (np.abs(dx) / S >= r_in) & (np.abs(dx) / S <= r_out)
    r2 = np.hypot(dx, yy - cy2) / S; bot = (yy > cy2) & (r2 >= r_in) & (r2 <= r_out)
    return top | side | bot
trk = band(R0, R0 + NL * LW + .5)
tart = np.array([172, 58, 44], np.float32) * (1 + .09 * rng.normal(0, 1, (H, W, 1)).astype(np.float32))
base[trk] = tart[trk]
img = Image.fromarray(base.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(img)
for l in range(NL + 1):                    # lane lines
    r = (R0 + l * LW) * S; d.arc((cx - r, cy - r, cx + r, cy + r), 180, 360, fill=(246, 246, 240), width=3); d.arc((cx - r, cy2 - r, cx + r, cy2 + r), 0, 180, fill=(246, 246, 240), width=3)
    for sx in (-1, 1): d.line((cx + sx * r, cy, cx + sx * r, cy2), fill=(246, 246, 240), width=3)
fy = pos(200)[1]; d.line((cx - (R0 + NL * LW) * S, fy, cx - R0 * S, fy), fill=(255, 255, 255), width=8)      # finish line
sx0, sy0 = pos(0); d.line((cx + (R0 + 4 * LW) * S, sy0, cx + (R0 + 5 * LW) * S, sy0), fill=(255, 255, 255), width=6)
img = img.filter(ImageFilter.GaussianBlur(.6))
def txt(c, s, size, xy, anchor='mm', col=(255, 255, 255)):
    f = ImageFont.truetype(FP, size); L = Image.new('RGBA', c.size); q = ImageDraw.Draw(L)
    q.text((xy[0], xy[1] + 6), s, font=f, fill=(0, 0, 0, 170), anchor=anchor, stroke_width=size // 16 + 3, stroke_fill=(0, 0, 0, 170)); L = L.filter(ImageFilter.GaussianBlur(7))
    ImageDraw.Draw(L).text(xy, s, font=f, fill=col + (255,), anchor=anchor, stroke_width=max(3, size // 24), stroke_fill=(0, 0, 0, 255)); c.alpha_composite(L)
SPEED, HOLD = 2.0, 2.2; N = int((19.19 / SPEED + HOLD) * FPS)
pts = [pos(x) for x in np.linspace(0, 200, 800)]
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', sys.argv[1]], stdin=subprocess.PIPE)
for k in range(N):
    t = min(19.19, k / FPS * SPEED); m = dist(t); c = img.convert('RGBA'); q = ImageDraw.Draw(c)
    done = [pts[i] for i in range(len(pts)) if i / (len(pts) - 1) * 200 <= m]
    if len(done) > 1:
        bd = [x for j, x in enumerate(done) if j / (len(pts) - 1) * 200 <= 100]; st = [x for j, x in enumerate(done) if j / (len(pts) - 1) * 200 >= 100]
        if len(bd) > 1: q.line(bd, fill=(255, 255, 255, 150), width=10, joint='curve')
        if len(st) > 1: q.line(st, fill=(255, 255, 255, 255), width=16, joint='curve')
    x, y = pos(m); gl = Image.new('RGBA', c.size); ImageDraw.Draw(gl).ellipse((x - 34, y - 34, x + 34, y + 34), fill=(255, 255, 255, 140)); c.alpha_composite(gl.filter(ImageFilter.GaussianBlur(14)))
    q.ellipse((x - 15, y - 15, x + 15, y + 15), fill=(255, 255, 255, 255), outline=(20, 20, 20, 255), width=4)
    for dd, tt in SPL[1:]:
        if t >= tt:
            px, py = pos(dd); a = min(1, (t - tt) / .5)
            vx, vy = cx - px, (cy if py < cy else py) - py; n = max(1e-6, np.hypot(vx, vy)); lx, ly = px + vx / n * 150, py + vy / n * 150
            q.line((px + vx / n * 30, py + vy / n * 30, px + vx / n * 80, py + vy / n * 80), fill=(255, 255, 255, 255), width=5)
            txt(c, ('100 M  ' if dd == 100 else f'{dd} M  ') + f'{tt:.2f}', 54 if dd != 200 else 64, (lx + 20, ly - (60 if dd == 200 else 0)), 'lm')
    txt(c, f'{t:05.2f}', 170, (W / 2 + 40, 640))                    # race clock in the infield
    if t >= 19.19:
        txt(c, 'SECOND 100', 60, (W / 2 + 40, 1010)); txt(c, '9.27', 130, (W / 2 + 40, 1125))
    c = c.convert('RGB'); p.stdin.write(c.tobytes())
p.stdin.close(); p.wait(); print('frames', N)
