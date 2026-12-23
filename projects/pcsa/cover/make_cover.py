"""Click cover: real Capitol sunset photo (Architect of the Capitol, public domain), huge 20%,
a tilted clipping of the actual bill text with highlights, and a red LOOPHOLE ribbon.
Outputs cover/cover_34.jpg (1080x1440) and cover/cover_916.jpg (1080x1920). Nothing enlarged past 1.0x except the 9:16 sky fill."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
F = '../../editor/assets/fonts/'
def font(n, s): return ImageFont.truetype(F + n, s)

def photo(W, H):
    src = Image.open('cover/src/capitol_aoc.jpg').convert('RGB')  # 2880x1620
    cw = round(1620 * W / H); cx = 1300
    x0 = max(0, min(2880 - cw, cx - cw // 2))
    im = src.crop((x0, 0, x0 + cw, 1620)).resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.25); im = ImageEnhance.Contrast(im).enhance(1.08)
    # dark gradients top and bottom for text
    g = Image.new('L', (1, H))
    for y in range(H):
        t = y / H
        a = 200 * max(0, 1 - t / .36) ** 1.6 + 235 * max(0, (t - .52) / .48) ** 1.3
        g.putpixel((0, y), int(min(235, a)))
    im.paste(Image.new('RGB', (W, H), (0, 0, 0)), (0, 0), g.resize((W, H)))
    return im

def outlined(d, xy, s, f, fill, sw, anchor='mm', shadow=True):
    if shadow: d.text((xy[0] + 8, xy[1] + 10), s, font=f, fill=(0, 0, 0), anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0))
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0))

def clipping():
    doc = Image.open('broll/articles/govinfo_s4668_sec128_text.png').convert('RGB')
    c = doc.crop((400, 400, 1720, 700)).copy()  # (i) ensure that no more than 20 percent ... international student athletes
    d = ImageDraw.Draw(c, 'RGBA')
    d.rectangle((500, 2, 1075, 46), fill=(255, 225, 26, 120))   # no more than 20 percent
    d.rectangle((388, 104, 1135, 148), fill=(255, 225, 26, 120))  # are international student athletes
    pad = 26
    card = Image.new('RGB', (c.width + 2 * pad, c.height + 2 * pad + 54), (255, 255, 255))
    card.paste(c, (pad, pad + 54))
    dd = ImageDraw.Draw(card)
    dd.text((pad, 18), 'S. 4668 · SEC. 128 · PROTECT COLLEGE SPORTS ACT', font=font('IBMPlexMono-Medium.ttf', 30), fill=(160, 20, 16))
    return card

def build(W, H, top, out):
    im = photo(W, H); d = ImageDraw.Draw(im)
    outlined(d, (W / 2, top + 50), 'CONGRESS JUST PASSED A', font('Montserrat-Black.ttf', 62), (255, 255, 255), 6)
    f = font('Anton-Regular.ttf', 300)
    while d.textlength('20% CAP', font=f) > 960: f = font('Anton-Regular.ttf', f.size - 6)
    outlined(d, (W / 2, top + 225), '20% CAP', f, (255, 225, 26), 14)
    f = font('Anton-Regular.ttf', 96); s2 = 'ON INTERNATIONAL ATHLETES'
    while d.textlength(s2, font=f) > 1010: f = font('Anton-Regular.ttf', f.size - 4)
    outlined(d, (W / 2, top + 410), s2, f, (255, 255, 255), 8)
    # bill clipping, tilted, scaled DOWN only
    card = clipping(); sc = 900 / card.width
    card = card.resize((900, round(card.height * sc)), Image.LANCZOS).convert('RGBA').rotate(-3, expand=True, resample=Image.BICUBIC)
    cy = H - (330 if H > 1500 else 300) - card.height
    sh = Image.new('RGBA', card.size, (0, 0, 0, 0)); sh.putalpha(card.split()[3].point(lambda a: a * .7))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    cx = (W - card.width) // 2
    im.paste((0, 0, 0), (cx + 14, cy + 22), sh.split()[3]); im.paste(card, (cx, cy), card)
    # red ribbon
    f = font('Anton-Regular.ttf', 96); s = "BUT THERE'S A LOOPHOLE"
    w = d.textlength(s, font=f); ry = H - (215 if H > 1500 else 190)
    rib = Image.new('RGBA', (int(w + 90), 150), (0, 0, 0, 0)); rd = ImageDraw.Draw(rib)
    rd.rectangle((0, 0, rib.width, 150), fill=(232, 35, 30), outline=(255, 255, 255), width=7)
    rd.text((rib.width / 2, 75), s, font=f, fill=(255, 255, 255), anchor='mm')
    rib = rib.rotate(2, expand=True, resample=Image.BICUBIC)
    im.paste(rib, ((W - rib.width) // 2, ry - rib.height // 2), rib)
    outlined(d, (W - 30, H - 40), 'PHOTO: ARCHITECT OF THE CAPITOL', font('IBMPlexMono-Medium.ttf', 20), (230, 230, 230), 0, anchor='rm', shadow=False)
    im.save(out, quality=95)

build(1080, 1440, 40, 'cover/cover_34.jpg')
build(1080, 1920, 150, 'cover/cover_916.jpg')
print('ok')
