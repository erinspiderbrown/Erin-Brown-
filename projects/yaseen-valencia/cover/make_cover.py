"""FUTURE cover: Yaseen Abdalla (Arkansas Athletics race photo, 2500x1964, downscaled only) as a glowing card over the
blurred Valencia finish (Valencia Noticias frame). Neutral copy: result + gap (owner: no glazing). Run from the project dir."""
import sys; sys.path.insert(0, '../../editor')
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
import future as F
W = 1080
card0 = Image.open('broll/ark/Yaseen-Abdalla-NC24-late-2.jpg').convert('RGB').crop((960, 70, 1580, 1010))
def build(H, cw, y_card, y_t1, y_t2, y_r1, y_r2, out):
    assert cw <= card0.width
    card = card0.resize((cw, int(card0.height * cw / card0.width)), Image.LANCZOS)
    rm = Image.new('L', card.size, 0); ImageDraw.Draw(rm).rounded_rectangle([0, 0, card.width - 1, card.height - 1], 34, fill=255)
    subj = card.convert('RGBA'); subj.putalpha(rm)
    bg = F.cover(Image.open('work/cover_bg.png').convert('RGB'), W, H, .5, .45).filter(ImageFilter.GaussianBlur(14))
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
    put(F.word_layer('VALENCIA · 2ND', 96, F.PAL[0], False), W / 2, y_t1)
    put(F.word_layer('2:03:30', 170, F.PAL[0], True), W / 2, y_t2)
    d = ImageDraw.Draw(c)
    for txt, y, sz in (('YASEEN ABDALLA · SUDAN RECORD', y_r1, 44), ('19 S BEHIND DERIBA (2:03:11)', y_r2, 34)):
        f = F.mono(sz); tw = d.textlength(txt, font=f); d.text(((W - tw) / 2, y), txt, font=f, fill=(220, 248, 255), stroke_width=3, stroke_fill=(0, 0, 0))
    c.convert('RGB').save(out, quality=95)
build(1920, 620, 470, 170, 320, 1700, 1775, 'cover/cover_916.jpg')
build(1440, 480, 370, 110, 250, 1250, 1320, 'cover/cover_34.jpg')
