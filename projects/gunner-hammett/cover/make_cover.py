"""FUTURE cover: Gunner Hammett (owner photo 3, Brooks PR finish, above the MileSplit overlay) as a glowing card over the blurred
VB-opener photo (owner photo 1). Downscale only.  usage (from projects/gunner-hammett): python3 cover/make_cover.py"""
import sys; sys.path.insert(0, '../../editor')
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
import future as F
W = 1080
card0 = Image.open('src/photo3.jpg').convert('RGB').crop((0, 0, 1206, 840))
def build(H, cw, y_card, y_t1, y_t2, y_r1, y_r2, out):
    card = card0.resize((cw, int(card0.height * cw / card0.width)), Image.LANCZOS)
    rm = Image.new('L', card.size, 0); ImageDraw.Draw(rm).rounded_rectangle([0, 0, card.width - 1, card.height - 1], 34, fill=255)
    subj = card.convert('RGBA'); subj.putalpha(rm)
    bg = Image.open('src/photo1.jpg').convert('RGB').crop((0, 640, 1206, 1290))
    bg = F.cover(bg, W, H, .5, .5).filter(ImageFilter.GaussianBlur(16))
    c = F.vivid(ImageEnhance.Brightness(bg).enhance(.45)).convert('RGBA')
    x0 = (W - subj.width) // 2
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); g = Image.new('RGBA', subj.size, (61, 242, 255, 255)); g.putalpha(rm.filter(ImageFilter.MaxFilter(15)))
    glow.paste(g, (x0, y_card), g); c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(24))); c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(4)))
    c.alpha_composite(subj, (x0, y_card))
    def put(L, cx, cy, maxw=1000):
        if L.width > maxw: L = L.resize((maxw, int(L.height * maxw / L.width)), Image.LANCZOS)
        c.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))
    put(F.word_layer('AGE 14 · 500 M', 96, F.PAL[0], False), W / 2, y_t1)
    put(F.word_layer('1:04.97', 180, F.PAL[0], True), W / 2, y_t2)
    d = ImageDraw.Draw(c)
    for txt, y, sz in (('GUNNER HAMMETT · BRUTON HS', y_r1, 46), ('#1 US FRESHMAN · DEC 12, 2026', y_r2, 34)):
        f = F.mono(sz); tw = d.textlength(txt, font=f); d.text(((W - tw) / 2, y), txt, font=f, fill=(220, 248, 255), stroke_width=3, stroke_fill=(0, 0, 0))
    c.convert('RGB').save(out, quality=95)
build(1920, 1000, 700, 330, 500, 1500, 1580, 'cover/cover_916.jpg')
build(1440, 900, 420, 110, 260, 1110, 1185, 'cover/cover_34.jpg')
