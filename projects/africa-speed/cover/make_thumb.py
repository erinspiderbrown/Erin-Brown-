"""Vertical thumbnail in the owner's YouTube style: one real sharp photo (Gout Gout, Bislett Games 2026, CC BY-SA 4.0, Ssu / Commons),
background softly blurred behind him, warm natural colour, a bold slanted condensed hook with black outline + shadow, key word red.
No cut-out outlines, no glow, no AI. Run from the project dir: python3 cover/make_thumb.py"""
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont, ImageChops
from rembg import remove, new_session
F = '/home/user/Erin-Brown-/editor/assets/fonts/'
src = Image.open('photos/gg_int_3840.jpg').convert('RGB')
def look(im):
    im = ImageEnhance.Brightness(im).enhance(1.06); im = ImageEnhance.Contrast(im).enhance(1.06)
    im = ImageEnhance.Color(im).enhance(1.10)
    r, g, b = im.split(); r = r.point(lambda v: min(255, int(v * 1.03))); b = b.point(lambda v: int(v * .97))
    return Image.merge('RGB', (r, g, b))
def photo(box, size, bgblur=14, erode=False):
    im = src.crop(box)
    m = remove(im, session=new_session('u2net_human_seg'), only_mask=True).convert('L')
    # keep only him: the person whose mask covers the crop centre column
    m = m.point(lambda v: 255 if v > 140 else 0)
    if erode: m = m.filter(ImageFilter.MinFilter(3))
    m = m.filter(ImageFilter.GaussianBlur(3))
    bg = im.filter(ImageFilter.GaussianBlur(bgblur))
    out = Image.composite(im, bg, m)
    return look(out.resize(size, Image.LANCZOS)), m.resize(size)
def hook(lines, W, maxw):
    """lines: [[(word, colour), ...], ...] -> RGBA layer, Anton, slanted, black outline + soft shadow"""
    rows = []
    for ln in lines:
        sz = 260
        while True:
            f = ImageFont.truetype(F + 'Anton-Regular.ttf', sz)
            tw = sum(f.getlength(w + ' ') for w, _ in ln) - f.getlength(' ')
            if tw <= maxw or sz < 80: break
            sz -= 6
        rows.append((ln, f, tw, sz))
    H = sum(int(s * 1.12) for *_, s in rows) + 80
    L = Image.new('RGBA', (W + 200, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); y = 30
    for ln, f, tw, sz in rows:
        x = (W + 200 - tw) / 2
        for w, col in ln:
            d.text((x, y), w, font=f, fill=col, stroke_width=max(8, sz // 22), stroke_fill=(0, 0, 0)); x += f.getlength(w + ' ')
        y += int(sz * 1.12)
    L = L.transform(L.size, Image.AFFINE, (1, .2, -.2 * L.height / 2, 0, 1, 0), Image.BICUBIC)   # italic slant
    sh = Image.new('RGBA', L.size, (0, 0, 0, 0)); sh.putalpha(L.getchannel('A').filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * .8)))
    out = Image.new('RGBA', (L.width + 30, L.height + 30), (0, 0, 0, 0)); out.alpha_composite(sh, (14, 18)); out.alpha_composite(L, (0, 0))
    return out
W_, R_ = (255, 255, 255), (232, 35, 30)
TXT = [[('IS', W_), ('IT', W_), ('IN', W_), ('THE', W_)], [('GENES?', R_)]]
def build(box, size, ty, out, maxw):
    c, _ = photo(box, size); c = c.convert('RGBA')
    # light top shade so the white type reads over the crowd (natural, not a black bar)
    sh = Image.new('L', size, 0); d = ImageDraw.Draw(sh)
    for y in range(int(size[1] * .32)): d.line([(0, y), (size[0], y)], fill=int(120 * (1 - y / (size[1] * .32))))
    dark = Image.new('RGBA', size, (0, 0, 0, 255)); dark.putalpha(sh); c.alpha_composite(dark)
    T = hook(TXT, size[0], maxw); c.alpha_composite(T, ((size[0] - T.width) // 2, ty))
    c.convert('RGB').save(out, quality=95); print('wrote', out, size)
build((1014, 0, 2634, 2880), (1080, 1920), -10, 'cover/thumb_916.jpg', 840)          # 9:16 (1620x2880 crop, downscaled)
build((1014, 0, 2634, 2160), (1080, 1440), -20, 'cover/thumb_34.jpg', 700)       # 3:4: top 3/4 of the same framing
# 16:9 YouTube thumbnail (long-form upload): wider crop, hook on the left over the softened crowd, him on the right
def build_wide(box, size, out):
    c, _ = photo(box, size, 8, True); c = c.convert('RGBA')
    sh = Image.new('L', size, 0); d = ImageDraw.Draw(sh)
    for x in range(int(size[0] * .55)): d.line([(x, 0), (x, size[1])], fill=int(110 * (1 - x / (size[0] * .55))))
    dark = Image.new('RGBA', size, (0, 0, 0, 255)); dark.putalpha(sh); c.alpha_composite(dark)
    T = hook([[('IS', W_), ('IT', W_)], [('IN', W_), ('THE', W_)], [('GENES?', R_)]], int(size[0] * .4), int(size[0] * .36))
    c.alpha_composite(T, (-40, (size[1] - T.height) // 2)); c.convert('RGB').save(out, quality=95); print('wrote', out, size)
if __name__ == '__main__':
    build_wide((0, 300, 2700, 1819), (1920, 1080), 'cover/thumb_169.jpg')
