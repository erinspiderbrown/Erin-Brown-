"""FUTURE cover: Carl Lewis (Army Golden Knights photo, public domain, cropped to him only) as a glowing card
over the blurred AT&T Stadium photo, cyan glow type. Run from the project dir."""
import sys; sys.path.insert(0, '../../editor')
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
import future as F
W = 1080
P = Image.open('broll/img/knights.jpg').convert('RGB')      # 3200x2133
card0 = P.crop((470, 120, 1440, 2133))                       # Lewis only
def build(H, cw, y_card, y_t1, y_t2, y_r1, y_r2, out):
    card = card0.resize((cw, int(card0.height * cw / card0.width)), Image.LANCZOS)
    rm = Image.new('L', card.size, 0); ImageDraw.Draw(rm).rounded_rectangle([0, 0, card.width - 1, card.height - 1], 34, fill=255)
    subj = card.convert('RGBA'); subj.putalpha(rm)
    bg = Image.open('broll/img/att_inside.jpg').convert('RGB'); bg = F.cover(bg, W, H, .5, .5).filter(ImageFilter.GaussianBlur(10))
    bg = F.vivid(ImageEnhance.Brightness(bg).enhance(.5)); c = bg.convert('RGBA')
    x0 = (W - subj.width) // 2
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); g = Image.new('RGBA', subj.size, (61, 242, 255, 255)); g.putalpha(rm.filter(ImageFilter.MaxFilter(15)))
    glow.paste(g, (x0, y_card), g); c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(24))); c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(4)))
    c.alpha_composite(subj, (x0, y_card))
    fade = Image.new('L', (W, H), 0); fd = ImageDraw.Draw(fade)
    for y in range(H - 560, H): fd.line([(0, y), (W, y)], fill=int(240 * (y - (H - 560)) / 560))
    for y in range(0, 420): fd.line([(0, y), (W, y)], fill=int(200 * (1 - y / 420)))
    dark = Image.new('RGBA', (W, H), (4, 10, 20, 255)); dark.putalpha(fade); c.alpha_composite(dark)
    def put(L, cy, maxw=1000):
        if L.width > maxw: L = L.resize((maxw, int(L.height * maxw / L.width)), Image.LANCZOS)
        c.alpha_composite(L, (int((W - L.width) / 2), int(cy - L.height / 2)))
    put(F.word_layer('DRAFTED BY THE', 104), y_t1)
    put(F.word_layer('COWBOYS & BULLS', 128), y_t2)
    d = ImageDraw.Draw(c)
    for txt, y, sz in (('CARL LEWIS · 1984 · NEVER PLAYED', y_r1, 46), ('9 OLYMPIC GOLDS', y_r2, 40)):
        f = F.mono(sz); tw = d.textlength(txt, font=f); d.text(((W - tw) / 2, y), txt, font=f, fill=(220, 248, 255), stroke_width=4, stroke_fill=(0, 0, 0))
    c.convert('RGB').save(out, quality=95)
build(1920, 760, 470, 190, 330, 1660, 1740, 'cover/cover_916.jpg')
build(1440, 600, 330, 105, 225, 1235, 1310, 'cover/cover_34.jpg')
