"""b3d/out PNG frames (every 2nd frame rendered) -> 3d/<name>.mp4 at 30 fps, with a soft highlight glow and fine grain. usage: python3 clips3d.py name N"""
import sys, os, subprocess, numpy as np
from PIL import Image, ImageFilter
n, N = sys.argv[1], int(sys.argv[2]); os.makedirs('3d', exist_ok=True); W, H = 1080, 1920
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '13', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'3d/{n}.mp4'], stdin=subprocess.PIPE)
G = [np.random.default_rng(i).normal(0, 2.6, (H, W, 1)).astype(np.float32) for i in range(6)]
def load(f):
    q = f'b3d/out/{n}/{f:04d}.png'
    if not os.path.exists(q): return None
    im = Image.open(q).convert('RGB'); s = im.resize((W // 4, H // 4), Image.BILINEAR); a = np.asarray(s, np.float32); a = a * np.clip((a.max(2, keepdims=True) - 150) / 90, 0, 1)
    g = sum(np.asarray(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)).resize((W, H), Image.BILINEAR), np.float32) * k for r, k in ((5, .45), (22, .55)))
    b = np.asarray(im, np.float32); return 255 - (255 - b) * (255 - np.clip(g, 0, 255)) / 255
A = load(1); B = A; pair = None
for f in range(1, N + 1):
    if f % 2: 
        x = load(f); A = x if x is not None else A; o = A
    else:
        x = load(f + 1) if n == 'street' else None; o = A if x is None else (A + x) / 2      # street: slow dolly, average the in-between; track: stop-motion twos
    p.stdin.write((o + G[f // 2 % 6]).clip(0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print('3d', n, N)
