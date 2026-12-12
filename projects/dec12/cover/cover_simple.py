# Simple cover (owner, Dec 12: "higher quality, not a screen grab, simple, doesn't look AI"):
# one real World Athletics photo (Tokyo 2021 100 m final: Jacobs wins, Kerley 2nd), full-bleed, downscaled only,
# light natural grade, one short line of checked numbers on the track.
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
W, H = 1080, 1440
F = '/home/user/Erin-Brown-/editor/assets/fonts/'
src = Image.open('jacobs_tokyo_finish.jpg').convert('RGB')          # 2723x1985
ch = src.height; cw = round(ch * W / H); x0 = 615                    # 1489x1985 source crop -> downscale 0.73
im = src.crop((x0, 0, x0 + cw, ch)).resize((W, H), Image.LANCZOS)
im = ImageEnhance.Contrast(im).enhance(1.06); im = ImageEnhance.Color(im).enhance(1.05)
# soft dark gradient at the bottom only, for the text
g = Image.new('L', (1, H), 0)
for y in range(H):
    t = max(0, (y - H * 0.70) / (H * 0.30)); g.putpixel((0, y), int(200 * t ** 1.4))
im.paste((0, 0, 0), (0, 0), g.resize((W, H)))
d = ImageDraw.Draw(im)
big = ImageFont.truetype(F + 'Montserrat-Black.ttf', 150)
small = ImageFont.truetype(F + 'Montserrat-Black.ttf', 38)
def txt(xy, s, f, fill, anchor):
    sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).text(xy, s, font=f, fill=255, anchor=anchor)
    im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * .6)))
    d.text(xy, s, font=f, fill=fill, anchor=anchor)
cx = W // 2
# "USA 83  ·  EUROPE 26" as numbers with tiny labels
txt((cx - 230, 1318), '83', big, (255, 255, 255), 'ms')
txt((cx + 230, 1318), '26', big, (255, 255, 255), 'ms')
txt((cx, 1280), 'VS', small, (255, 255, 255), 'ms')
txt((cx - 230, 1368), 'USA', small, (230, 230, 230), 'ms')
txt((cx + 230, 1368), 'ALL OF EUROPE', small, (230, 230, 230), 'ms')
txt((cx, 1416), 'MEN UNDER 10.00 IN THE 100 M · ALL-TIME', ImageFont.truetype(F + 'Montserrat-Black.ttf', 24), (200, 200, 200), 'ms')
out = '../../../exports/thumbnails/european_sprinters_thumb'
im.save(out + '_3x4.jpg', quality=95)
# 9:16: same photo, blurred + darkened behind, 3:4 image feathered in at top/bottom
bgw = round(src.height * 1080 / 1920); bx = x0 + cw // 2 - bgw // 2
bg = src.crop((bx, 0, bx + bgw, src.height)).resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
bg = Image.blend(bg, Image.new('RGB', bg.size, (0, 0, 0)), 0.55)
bg.paste((0, 0, 0), (0, 1560, 1080, 1920), Image.new('L', (1080, 360), 60))
a = Image.new('L', (1, H), 255)
for y in range(H):
    a.putpixel((0, y), int(255 * min(1, y / 90, (H - 1 - y) / 24)))
bg.paste(im, (0, 240), a.resize((W, H)))
bg.save(out + '.jpg', quality=95)
