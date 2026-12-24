"""Cover: Shelly-Ann Fraser-Pryce (Beijing 2008, Getty via NBC Sports, 2709x1761, downscaled) in front of the 3D gold medal; panel: Keni Harrison
beside the 'NEW WR 12.20' clock (Sky Sports, 2048x1152). Wordless. Writes exports/thumbnails/gold_vs_record_thumb.jpg (9:16) + _3x4.jpg"""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
os.chdir(os.path.dirname(os.path.abspath(__file__))); W, H = 1080, 1440
src = Image.open('../ph/safp08a.jpg').convert('RGB'); cut = Image.open('src/saf_cut.png')
a = np.asarray(cut.getchannel('A'), np.float32) / 255; a = np.clip((a - .35) / .55, 0, 1)
hh, ww = a.shape; yy, xx = np.mgrid[0:hh, 0:ww]           # drop the badly cut flag: everything right of the raised arm
kill = (xx > 1722) & (yy > 440) | (xx > 1785) | ((yy > 940) & (xx > 1300)) | ((yy < 440) & (xx > 1700) & (yy > 300) & (xx > 1712)) | ((yy < 185) & (xx < 160))
kill |= (xx > 1535) & (yy < 640); a[kill] = 0
hero = src.copy(); hero = ImageEnhance.Contrast(ImageEnhance.Color(hero).enhance(1.12)).enhance(1.06); hero.putalpha(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1)))
hero = hero.crop((0, 0, 1800, 1761)); S = .70; hero = hero.resize((int(1800 * S), int(1761 * S)), Image.LANCZOS)
bg = ImageOps.fit(Image.open('../ph/keni_sky.jpg').convert('RGB'), (W, H), centering=(.2, .3)).filter(ImageFilter.GaussianBlur(30))
bg = Image.blend(ImageEnhance.Brightness(bg).enhance(.42), Image.new('RGB', (W, H), (60, 34, 4)), .35)
y, x = np.mgrid[0:H, 0:W]; glow = np.clip(1 - np.hypot((x - 540) / 720, (y - 520) / 760), 0, 1)[..., None] ** 1.3
bg = Image.fromarray(np.clip(np.asarray(bg, np.float32) + glow * np.array([210, 140, 30]), 0, 255).astype(np.uint8))
md = Image.open(os.environ.get('MEDAL', '../3d/fr/cover/0060.png')).convert('RGB'); m = np.asarray(md, np.float32)
al = np.clip((m.max(2) - 6) / 16, 0, 1); al = Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(1))
md = ImageEnhance.Brightness(md).enhance(1.28).convert('RGBA'); md.putalpha(al)
mw = 1400; md = md.resize((mw, int(mw * md.height / md.width)), Image.LANCZOS); bg = bg.convert('RGBA'); bg.alpha_composite(md, (max(0, 0), 0), ((mw - W) // 2, int(os.environ.get('MY', 330))))
def shadow(im, r, op, dx=0, dy=0):
    s = Image.new('RGBA', (W, H)); t = Image.new('RGBA', im.size, (0, 0, 0, 255)); t.putalpha(im.getchannel('A').point(lambda v: int(v * op))); s.alpha_composite(t.crop((max(0, -dx), 0, im.width, im.height)), (max(0, dx), max(0, dy))); return s.filter(ImageFilter.GaussianBlur(r))
L = Image.new('RGBA', (W, H)); hx, hy = -20, H - hero.height - 40
L.alpha_composite(hero.crop((-hx, 0, min(hero.width, W - hx), H - hy)), (0, hy))
L.paste((0, 0, 0, 0), (0, 1330, W, H))      # hidden behind the panel
rim = L.getchannel('A').filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(1)); R = Image.new('RGBA', (W, H), (255, 255, 255, 255)); R.putalpha(rim)
bg.alpha_composite(shadow(L, 28, .75, 0, 14)); bg.alpha_composite(R); bg.alpha_composite(L)
k = Image.open('../ph/keni_sky.jpg').convert('RGB').crop((455, 215, 1920, 1120)); kw, kh = 760, int(760 * 905 / 1465)      # Keni + the 12.20 clock, downscaled
k = ImageEnhance.Contrast(ImageEnhance.Color(k).enhance(1.12)).enhance(1.05).resize((kw, kh), Image.LANCZOS)
def rr(w, h, r):
    q = Image.new('L', (w * 3, h * 3), 0); ImageDraw.Draw(q).rounded_rectangle([0, 0, w * 3 - 1, h * 3 - 1], r * 3, fill=255); return q.resize((w, h), Image.LANCZOS)
P = Image.new('RGBA', (kw + 40, kh + 40), (255, 255, 255, 255)); P.putalpha(rr(kw + 40, kh + 40, 44)); g = Image.new('RGBA', (kw + 26, kh + 26), (255, 190, 30, 255)); g.putalpha(rr(kw + 26, kh + 26, 38)); P.alpha_composite(g, (7, 7))
k.putalpha(rr(kw, kh, 28)); P.alpha_composite(k, (20, 20)); P = P.rotate(2.5, resample=Image.BICUBIC, expand=True)
B = Image.new('RGBA', (W, H)); B.alpha_composite(P, (W - P.width - 14, H - P.height - 26)); bg.alpha_composite(shadow(B, 26, .85, 0, 0)); bg.alpha_composite(B)
c = bg.convert('RGB'); T = '../../../exports/thumbnails/gold_vs_record_thumb'
c.save(T + '_3x4.jpg', quality=95)
tall = ImageEnhance.Brightness(ImageOps.fit(c, (1080, 1920)).filter(ImageFilter.GaussianBlur(45))).enhance(.5); mm = np.ones((H, W), np.float32); r = np.linspace(0, 1, 90)[:, None]; mm[:90] *= r; mm[-90:] *= r[::-1]
tall.paste(c, (0, 240), Image.fromarray((mm * 255).astype(np.uint8))); tall.save(T + '.jpg', quality=95)
