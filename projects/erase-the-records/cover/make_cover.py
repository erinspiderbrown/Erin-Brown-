"""Owner-style cover (CLAUDE.md step 8, Dec 18 rule): one full-bleed real photo, two-line question (white + warm yellow,
heavy italic sans, soft shadow) in open space, nothing else. Photo: Werro, Zurich 2026 (CC BY-SA 4.0), downscaled only."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F = '/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf'
src = Image.open('../broll/wc_werro_zurich2026_05_v.jpg').convert('RGB')
L1, L2 = 'THIS RECORD IS 43', 'ERASE IT?'
def text_layer(W, H, s, top):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    f1 = ImageFont.truetype(F, int(108 * s)); f2 = ImageFont.truetype(F, int(150 * s))
    for f, txt in ((f1, L1), (f2, L2)):
        pass
    while d.textlength(L1, font=f1) > W * .88: f1 = ImageFont.truetype(F, f1.size - 2)
    while d.textlength(L2, font=f2) > W * .80: f2 = ImageFont.truetype(F, f2.size - 2)
    y1 = top; y2 = y1 + f1.size * 1.08
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for f, txt, y in ((f1, L1, y1), (f2, L2, y2)):
        ds.text((W / 2 + 6 * s, y + 10 * s), txt, font=f, fill=(0, 0, 0, 170), anchor='mt')
    sh = sh.filter(ImageFilter.GaussianBlur(14 * s))
    d.text((W / 2, y1), L1, font=f1, fill=(255, 255, 255), anchor='mt')
    d.text((W / 2, y2), L2, font=f2, fill=(255, 200, 40), anchor='mt')
    return Image.alpha_composite(sh, lay)
def cover(W, H, out, cx=.5, top_frac=.035, cy=0):
    sw, shh = src.size; r = W / H
    if sw / shh > r: ch = shh; cw = int(ch * r)
    else: cw = sw; ch = int(cw / r)
    x = int(min(max(0, cx * sw - cw / 2), sw - cw)); y = int(min(max(0, cy * (shh - ch)), shh - ch))
    im = src.crop((x, y, x + cw, y + ch)); assert cw >= W and ch >= H, 'would upscale'
    im = im.resize((W, H), Image.LANCZOS).convert('RGBA')
    g = Image.new('L', (W, H), 0); dg = ImageDraw.Draw(g)          # gentle shade behind the words so they read on a busy stadium
    a0 = int(H * (top_frac - .08)); a1 = int(H * (top_frac + .2))
    for yy in range(max(0, a0), min(H, a1)): dg.line([(0, yy), (W, yy)], fill=int(95 * (1 - abs((yy - (a0 + a1) / 2) / ((a1 - a0) / 2))) ** .8))
    im = Image.composite(Image.new('RGBA', (W, H), (0, 0, 0, 255)), im, g)
    im = Image.alpha_composite(im, text_layer(W, H, W / 1080, H * top_frac))
    im.convert('RGB').save(out, quality=95); print(out, im.size)
cover(1080, 1920, '../../../exports/thumbnails/erase_records_thumb.jpg', top_frac=.755)
cover(1080, 1440, '../../../exports/thumbnails/erase_records_thumb_3x4.jpg', cy=.0, top_frac=.80)

def thumb169(out, W=1920, H=1080):
    s2 = Image.open('../broll/wc_werro_zurich2026_07.jpg').convert('RGB'); sw, sh_ = s2.size
    ch = int(sw * H / W); y = 0; im = s2.crop((0, y, sw, y + ch)).resize((W, H), Image.LANCZOS).convert('RGBA')
    g = Image.new('L', (W, H), 0); dg = ImageDraw.Draw(g)
    for yy in range(int(H * .55), H): dg.line([(0, yy), (int(W * .62), yy)], fill=int(120 * ((yy - H * .55) / (H * .45)) ** .8))
    g = g.filter(ImageFilter.GaussianBlur(60)); im = Image.composite(Image.new('RGBA', (W, H), (0, 0, 0, 255)), im, g)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); shl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(shl)
    f1 = ImageFont.truetype(F, 100); f2 = ImageFont.truetype(F, 150); xl = 60
    for f, t, yy, col in ((f1, L1, H - 300, (255, 255, 255)), (f2, L2, H - 190, (255, 200, 40))):
        ds.text((xl + 8, yy + 12), t, font=f, fill=(0, 0, 0, 170), anchor='la'); d.text((xl, yy), t, font=f, fill=col, anchor='la')
    im = Image.alpha_composite(im, shl.filter(ImageFilter.GaussianBlur(16))); im = Image.alpha_composite(im, lay)
    im.convert('RGB').save(out, quality=95); print(out, im.size)
thumb169('../../../exports/thumbnails/erase_records_thumb_16x9.jpg')
