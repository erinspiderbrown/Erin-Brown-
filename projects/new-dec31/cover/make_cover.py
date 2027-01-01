"""Cover (owner, Jan 1, 2027: "a high quality photo of her with little to no words"): Athing Mu racing in the 2023 Worlds
final (Commons, filip bossuyt, CC BY 2.0), cropped on her and downscaled only. -> exports/thumbnails/athing_mu_back_thumb_916.jpg + 3:4"""
import os
from PIL import Image, ImageEnhance
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
src = Image.open('broll/ph/bud4627.jpg').convert('RGB')                  # 3840x3759
def crop(w_h, x1, y0, h):
    w = int(h * w_h); return src.crop((x1 - w, y0, x1, y0 + h))
def finish(im, size):
    im = im.resize(size, Image.LANCZOS)                                   # downscale only
    im = ImageEnhance.Contrast(im).enhance(1.04); im = ImageEnhance.Color(im).enhance(1.06)
    return ImageEnhance.Sharpness(im).enhance(1.08)
os.makedirs('../../exports/thumbnails', exist_ok=True)
finish(crop(9 / 16, 3830, 600, 2420), (1080, 1920)).save('../../exports/thumbnails/athing_mu_back_thumb_916.jpg', quality=95)
finish(crop(3 / 4, 3835, 640, 1720), (1080, 1440)).save('../../exports/thumbnails/athing_mu_back_thumb.jpg', quality=95)
print('ok')
