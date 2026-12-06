"""FUTURE cover: Elsingi Kipruto (owner photo p1, BU opener, 1206x2162) as a glowing card over the blurred Louisville race photo."""
import sys; sys.path.insert(0, '../../editor')
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
import future as F
W = 1080
P = Image.open('broll/p1.jpg').convert('RGB')
card0 = P.crop(tuple(int(v) for v in sys.argv[1:5])) if len(sys.argv) > 4 else P.crop((40, 330, 1206, 1900))
def build(H, cw, y_card, y_t1, y_t2, y_r1, y_r2, out):
    card = card0.resize((cw, int(card0.height * cw / card0.width)), Image.LANCZOS)          # downscale only
    rm = Image.new('L', card.size, 0); ImageDraw.Draw(rm).rounded_rectangle([0, 0, card.width - 1, card.height - 1], 34, fill=255)
    subj = card.convert('RGBA'); subj.putalpha(rm)
    bg = Image.open('broll/tfcover.jpg').convert('RGB'); bg = F.cover(bg, W, H, .45, .5).filter(ImageFilter.GaussianBlur(12))
    c = F.vivid(ImageEnhance.Brightness(bg).enhance(.5)).convert('RGBA')
    x0 = (W - subj.width) // 2
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); g = Image.new('RGBA', subj.size, (61, 242, 255, 255)); g.putalpha(rm.filter(ImageFilter.MaxFilter(15)))
    glow.paste(g, (x0, y_card), g); c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(24))); c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(4)))
    c.alpha_composite(subj, (x0, y_card))
    fade = Image.new('L', (W, H), 0); fd = ImageDraw.Draw(fade)
    for y in range(H - 520, H): fd.line([(0, y), (W, y)], fill=int(235 * (y - (H - 520)) / 520))
    dark = Image.new('RGBA', (W, H), (4, 10, 20, 255)); dark.putalpha(fade); c.alpha_composite(dark)
    def put(L, cx, cy, maxw=1000):
        if L.width > maxw: L = L.resize((maxw, int(L.height * maxw / L.width)), Image.LANCZOS)
        c.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))
    put(F.word_layer('SEASON OPENER', 96, F.PAL[0], False), W / 2, y_t1)
    put(F.word_layer('13:08.74', 170, F.PAL[0], True), W / 2, y_t2)
    d = ImageDraw.Draw(c)
    for txt, y, sz in (('ELSINGI KIPRUTO · LOUISVILLE', y_r1, 44), ('8TH FASTEST NCAA INDOOR 5000M EVER', y_r2, 32)):
        f = F.mono(sz); tw = d.textlength(txt, font=f); d.text(((W - tw) / 2, y), txt, font=f, fill=(220, 248, 255), stroke_width=3, stroke_fill=(0, 0, 0))
    c.convert('RGB').save(out, quality=95)
build(1920, 860, 470, 180, 330, 1690, 1765, 'cover/cover_916.jpg')
build(1440, 640, 400, 110, 250, 1250, 1320, 'cover/cover_34.jpg')
