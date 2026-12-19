"""Futuristic cover: Anthony Ellis (family photo via owner, photo2 3072x2304) cut out over the blurred 2026 Philly race photo, cyan glow type."""
import sys; sys.path.insert(0, '../../editor')
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
from scipy import ndimage
import future as F
W, H = 1080, 1920
P = Image.open('br/photo2.jpg').convert('RGB')                       # 3072x2304
card = P.crop((760, 0, 2420, 2100))                                     # him only (no bystanders), native pixels
cw = 860; card = card.resize((cw, int(card.height * cw / card.width)), Image.LANCZOS)   # downscale only
rm = Image.new('L', card.size, 0); ImageDraw.Draw(rm).rounded_rectangle([0, 0, card.width - 1, card.height - 1], 34, fill=255)
subj = card.convert('RGBA'); subj.putalpha(rm); msk = rm; s = cw / 1660
def build(H, y_card, y_t1, y_t2, y_r1, y_r2, out):
    bg = Image.open('br/philly_half.jpg').convert('RGB'); bg = F.cover(bg, W, H, .62, .5).filter(ImageFilter.GaussianBlur(10))
    bg = F.vivid(ImageEnhance.Brightness(bg).enhance(.55))
    c = bg.convert('RGBA')
    x0 = (W - subj.width) // 2; y0 = y_card
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); g = Image.new('RGBA', subj.size, (61, 242, 255, 255)); g.putalpha(msk.filter(ImageFilter.MaxFilter(15)))
    glow.paste(g, (x0, y0), g); c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(24))); c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(4)))
    c.alpha_composite(subj, (x0, y0))
    fade = Image.new('L', (W, H), 0); fd = ImageDraw.Draw(fade)
    for y in range(H - 520, H): fd.line([(0, y), (W, y)], fill=int(235 * (y - (H - 520)) / 520))
    dark = Image.new('RGBA', (W, H), (4, 10, 20, 255)); dark.putalpha(fade); c.alpha_composite(dark)
    def put(L, cx, cy, maxw=1000):
        if L.width > maxw: L = L.resize((maxw, int(L.height * maxw / L.width)), Image.LANCZOS)
        c.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))
    put(F.word_layer('BAN THE', 120, F.PAL[0], False), W / 2, y_t1)
    put(F.word_layer('MARATHON?', 150, F.PAL[0], True), W / 2, y_t2)
    d = ImageDraw.Draw(c)
    for txt, y, sz in (('R.I.P. ANTHONY ELLIS · 25', y_r1, 44), ('PHILADELPHIA MARATHON · NOV 22, 2026', y_r2, 32)):
        f = F.mono(sz); tw = d.textlength(txt, font=f); d.text(((W - tw) / 2, y), txt, font=f, fill=(220, 248, 255), stroke_width=3, stroke_fill=(0, 0, 0))
    c.convert('RGB').save(out, quality=95)

build(1920, 500, 200, 350, 1700, 1770, 'cover/cover_916.jpg')
subj = subj.resize((700, int(subj.height * 700 / subj.width)), Image.LANCZOS); msk = msk.resize(subj.size)
build(1440, 330, 95, 220, 1250, 1320, 'cover/cover_34.jpg')
