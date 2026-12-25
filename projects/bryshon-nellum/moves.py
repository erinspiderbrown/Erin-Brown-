"""Slow camera moves on the desk stills, his portrait and the TV shot -> moves/<name>.mp4 (1080x1920, 30 fps). Nothing is ever enlarged:
stills are 1242x2208 (crop window >= 1080 wide), the portrait moves between 0.90x and 1.0x native, the interview stays <= native 736 px.
usage: python3 moves.py [name ...]"""
import sys, os, subprocess, json, numpy as np
from PIL import Image, ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__))); W, H, FPS = 1080, 1920, 30
sm = lambda u: u * u * (3 - 2 * u)
G = [np.random.default_rng(i).normal(0, 2.2, (H, W, 1)).astype(np.float32) for i in range(6)]
def enc(name, dur, fn, audio=None):
    os.makedirs('moves', exist_ok=True)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p',
                          '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'moves/{name}.mp4'], stdin=subprocess.PIPE)
    n = int(dur * FPS)
    for i in range(n): p.stdin.write((np.asarray(fn(i / (n - 1), i), np.float32) + G[(i // 2) % 6]).clip(0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); print('moves', name, dur, flush=True)
def window(im, cx, cy, w): h = w * H / W; x = min(max(cx - w / 2, 0), im.width - w); y = min(max(cy - h / 2, 0), im.height - h); return im.resize((W, H), Image.BICUBIC, (x, y, x + w, y + h))
def push(still, a, b):
    im = Image.open(f'b3d/out/{still}/0001.png').convert('RGB')
    return lambda u, i: window(im, *[p + (q - p) * u for p, q in zip(a, b)])
def portrait(z0, z1, dx=0):
    im = Image.open('photos/usatf2017.jpg').convert('RGB'); top = np.asarray(im)[:6].mean(0, keepdims=True); up = 900
    cv = Image.new('RGB', (im.width, im.height + up)); cv.paste(Image.fromarray(np.repeat(top, up, 0).astype(np.uint8)).filter(ImageFilter.GaussianBlur(20)), (0, 0)); cv.paste(im, (0, up)); cx = 940
    def f(u, i):
        z = z0 + (z1 - z0) * sm(u); w, h = W / z, H / z; x = cx + dx * u - w / 2; y = cv.height - h; return cv.resize((W, H), Image.LANCZOS, (x, y, x + w, y + h))
    return f
SCR = (0, 0, 0, 0)
def tv(ss, dur):
    im = Image.open('b3d/out/tv/0001.png').convert('RGB'); box = json.load(open('work/tv_screen.json')); x0, y0, x1, y1 = [round(v) for v in (box[0] * im.width, (1 - box[1]) * im.height, box[2] * im.width, (1 - box[3]) * im.height)]
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', 'broll/nbcla.mp4', '-t', str(dur + .2), '-vf', f'fps=30,scale={x1 - x0}:{y1 - y0}:in_color_matrix=bt601:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    F = np.frombuffer(r, np.uint8).reshape(-1, y1 - y0, x1 - x0, 3)
    def f(u, i):
        b = im.copy(); v = Image.fromarray(F[min(i, len(F) - 1)]); b.paste(v, (x0, y0)); g = Image.new('RGB', (W // 4, H // 4)); k = im.width / (W // 4); g.paste(v.resize((int((x1 - x0) / k), int((y1 - y0) / k))), (int(x0 / k), int(y0 / k))); g = g.filter(ImageFilter.GaussianBlur(26)).resize(b.size, Image.BILINEAR)
        A, B = np.asarray(b, np.float32), np.asarray(g, np.float32) * .55; b = Image.fromarray((255 - (255 - A) * (255 - B) / 255).astype(np.uint8)); b.paste(v, (x0, y0)); return window(b, im.width / 2, (y0 + y1) / 2 + 300 - 60 * u, 1242 - 162 * u)
    return f
JOBS = {'poly': lambda: (7, push('poly', (621, 1104, 1242), (690, 1010, 1085))), 'poly2': lambda: (6, push('poly', (750, 1000, 1085), (590, 1180, 1200))), 'usc': lambda: (7, push('usc', (621, 1200, 1242), (640, 1090, 1085))), 'usc2': lambda: (6, push('usc', (700, 1060, 1085), (580, 1130, 1160))),
        'london': lambda: (6, push('london', (621, 1104, 1242), (600, 1080, 1090))), 'flags': lambda: (7, push('flags', (621, 1104, 1242), (640, 1100, 1085))), 'fire': lambda: (7, push('fire', (640, 1100, 1085), (621, 1104, 1242))),
        'face': lambda: (7, portrait(.90, 1.0)), 'face2': lambda: (13, portrait(1.0, .90)), 'tv1': lambda: (8.2, tv(30.0, 8.2)), 'tv2': lambda: (15.2, tv(91.0, 15.2)), 'tv3': lambda: (10.2, tv(123.0, 10.2))}
if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS): enc(n, *JOBS[n]())
