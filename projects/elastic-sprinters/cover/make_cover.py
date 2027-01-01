"""FUTURE cover: Wayde van Niekerk (Arian Zwegers, CC BY 2.0, 3456x5184) as a glowing card over the blurred
2018 USA Indoors photo (jenaragon94, CC BY 2.0). Plain white Montserrat type, cyan glow on the card only."""
import sys; sys.path.insert(0, '../../editor')
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageOps
import future as F
W = 1080
P = ImageOps.exif_transpose(Image.open('br/wayde_brussels.jpg')).convert('RGB')
card0 = P.crop((560, 700, 3456, 4300))
def build(H, cw, y_card, y_k, y_t, y_r1, y_r2, out):
    card = card0.resize((cw, int(card0.height * cw / card0.width)), Image.LANCZOS)   # downscale only
    rm = Image.new('L', card.size, 0); ImageDraw.Draw(rm).rounded_rectangle([0, 0, card.width - 1, card.height - 1], 34, fill=255)
    subj = card.convert('RGBA'); subj.putalpha(rm)
    bg = ImageOps.exif_transpose(Image.open('br/usa_indoor_2018.jpg')).convert('RGB'); bg = F.cover(bg, W, H, .5, .5).filter(ImageFilter.GaussianBlur(10))
    c = F.vivid(ImageEnhance.Brightness(bg).enhance(.45)).convert('RGBA')
    x0 = (W - subj.width) // 2
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); g = Image.new('RGBA', subj.size, (61, 242, 255, 255)); g.putalpha(rm.filter(ImageFilter.MaxFilter(15)))
    glow.paste(g, (x0, y_card), g); c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(24))); c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(4)))
    c.alpha_composite(subj, (x0, y_card))
    fade = Image.new('L', (W, H), 0); fd = ImageDraw.Draw(fade)
    for y in range(H - 520, H): fd.line([(0, y), (W, y)], fill=int(235 * (y - (H - 520)) / 520))
    dark = Image.new('RGBA', (W, H), (4, 10, 20, 255)); dark.putalpha(fade); c.alpha_composite(dark)
    def put(L, cx, cy, maxw=980):
        if L.width > maxw: L = L.resize((maxw, int(L.height * maxw / L.width)), Image.LANCZOS)
        c.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))
    put(F.word_layer('ELASTIC, NOT BUFF', 78), W / 2, y_k)
    put(F.word_layer('154 LB', 190), W / 2, y_t)
    d = ImageDraw.Draw(c)
    for txt, y, sz in (('WAYDE VAN NIEKERK · 400M WORLD RECORD 43.03', y_r1, 34), ('FIRST MAN SUB-10 · SUB-20 · SUB-44', y_r2, 30)):
        f = F.mono(sz); tw = d.textlength(txt, font=f); d.text(((W - tw) / 2, y), txt, font=f, fill=(225, 248, 255), stroke_width=3, stroke_fill=(0, 0, 0))
    c.convert('RGB').save(out, quality=95)
build(1920, 900, 430, 150, 300, 1580, 1645, 'cover/cover_916.jpg')
build(1440, 640, 330, 85, 205, 1150, 1210, 'cover/cover_34.jpg')
