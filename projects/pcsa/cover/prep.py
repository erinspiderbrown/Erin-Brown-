"""Grade the Capitol photo (warm highlights, teal shadows, vignette) and cut matching dome layers for 3:4 and 9:16."""
import os
import numpy as np
from PIL import Image, ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = Image.open('src/capitol_aoc.jpg').convert('RGB')
cut = Image.open('dome_cut.png')                       # crop of src at x=700
full_a = Image.new('L', src.size, 0); full_a.paste(cut.split()[3], (700, 0))
a = np.asarray(full_a).astype(np.float32) / 255; a[a < .5] = 0; full_a = Image.fromarray((np.clip(a * 1.2, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))

def grade(im):
    x = np.asarray(im).astype(np.float32) / 255
    l = x.mean(2, keepdims=True)
    sh = (1 - l) ** 2; hi = l ** 2
    x = x + sh * np.array([-.04, .02, .06]) + hi * np.array([.06, .02, -.05])
    x = (x - .5) * 1.12 + .5
    g = x.mean(2, keepdims=True); x = g + (x - g) * 1.18
    return Image.fromarray((np.clip(x, 0, 1) * 255).astype(np.uint8))

def out(box, size, name):
    p = grade(src.crop(box)).resize(size, Image.LANCZOS)
    m = full_a.crop(box).resize(size, Image.LANCZOS)
    p.save(f'bg_{name}.jpg', quality=96)
    d = p.convert('RGBA'); d.putalpha(m); d.save(f'dome_{name}.png')
out((731, 120, 1831, 1587), (1080, 1440), '34')       # 0.98x
# 9:16: same framing scale for the sharp middle; blurred backdrop fills the rest
p = grade(src.crop((731, 0, 1831, 1620))).resize((1080, 1590), Image.LANCZOS)
bg = p.resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))
bg.paste(p, (0, 200)); bg.save('bg_916.jpg', quality=96)
m = full_a.crop((731, 0, 1831, 1620)).resize((1080, 1590), Image.LANCZOS)
dm = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = p.convert('RGBA'); d.putalpha(m); dm.paste(d, (0, 200)); dm.save('dome_916.png')
print('ok')
# v4 (editorial) also writes muted bgm_*.jpg / domem_*.png: see the inline grade step in the session; cover.html uses those.
