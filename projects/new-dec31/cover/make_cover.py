"""Cover in the owner's Nov 18 style: one sharp real photo of Athing Mu fills the frame; one red-ringed inset with a speech-bubble
tail (her training while pregnant, from her own Dec 2026 video). No text. -> exports/thumbnails/athing_mu_back_thumb_916.jpg + 3:4"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
W, H, RED = 1080, 1920, (232, 35, 30)
src = Image.open('broll/ph/indoor2019.jpg').convert('RGB')                 # 3840x4035, 2019 USATF Indoors
cw = int(src.height * W / H); bg = src.crop((0, 0, cw, src.height)).resize((W, H), Image.LANCZOS)   # downscaled 0.48x: sharp
bg = ImageEnhance.Brightness(bg).enhance(1.04); bg = ImageEnhance.Color(bg).enhance(1.08)
ins = Image.open('cover/inset_src.png').convert('RGB')                    # 960x720 frame of her own video
cx, cy, r = 720, 330, 250                                                 # inset centre/radius (top-right, over background)
side = 600; ix, iy = 300, 40                                              # square crop around her (no enlargement: 600 -> 500)
sq = ins.crop((ix, iy, ix + side, iy + side)).resize((2 * r, 2 * r), Image.LANCZOS)
m = Image.new('L', (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
# shadow, tail, ring
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
d.ellipse((cx - r - 14, cy - r + 6, cx + r + 22, cy + r + 34), fill=(0, 0, 0, 150)); sh = sh.filter(ImageFilter.GaussianBlur(22))
bg.paste(sh, (0, 0), sh)
d = ImageDraw.Draw(bg)
d.polygon([(cx - 150, cy + 170), (cx - 40, cy + 230), (420, 520)], fill=RED)   # tail toward her head (~(330,520))
d.ellipse((cx - r - 16, cy - r - 16, cx + r + 16, cy + r + 16), fill=RED)
bg.paste(sq, (cx - r, cy - r), m)
a = np.asarray(bg).astype(np.float32); a += np.random.default_rng(1).normal(0, 3.5, a.shape[:2])[..., None]
bg = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
os.makedirs('../../exports/thumbnails', exist_ok=True)
bg.save('../../exports/thumbnails/athing_mu_back_thumb_916.jpg', quality=94)
bg.crop((0, 220, 1080, 1660)).save('../../exports/thumbnails/athing_mu_back_thumb.jpg', quality=94)
print('ok')
