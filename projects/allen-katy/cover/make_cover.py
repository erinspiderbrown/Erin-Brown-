"""9:16 cover: Allen trophy celebration, the 42-7 FINAL strip as a tilted card, bold two-line hook."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F = '../../editor/assets/fonts/'
W, H = 1080, 1920
bg = Image.open('src/photo1.jpg').convert('RGB')
s = max(W / bg.width, H / bg.height); bg = bg.resize((round(bg.width * s), round(bg.height * s)), Image.LANCZOS)
x = (bg.width - W) // 2; bg = bg.crop((x, 0, x + W, H))
bg = ImageEnhance.Color(bg).enhance(1.1)
# dark bottom gradient for text
g = Image.new('L', (1, H)); [g.putpixel((0, y), int(max(0, (y - 900) / (H - 900)) ** 1.3 * 235)) for y in range(H)]
bg = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), bg, g.resize((W, H)))
# score strip card from the final graphic
p2 = Image.open('src/photo2.jpg').convert('RGB'); strip = p2.crop((0, 1095, 1080, 1350))
strip = strip.resize((900, int(strip.height * 900 / 1080)), Image.LANCZOS)
card = Image.new('RGB', (strip.width + 24, strip.height + 24), (255, 255, 255)); card.paste(strip, (12, 12))
card = card.convert('RGBA').rotate(-4, expand=True, resample=Image.BICUBIC)
sh = Image.new('RGBA', card.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), mask=card.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(14))
cx, cy = (W - card.width) // 2, 1165
bg.paste(sh, (cx + 10, cy + 16), sh); bg.paste(card, (cx, cy), card)
d = ImageDraw.Draw(bg)
def line(txt, y, size, fill):
    f = ImageFont.truetype(F + 'Montserrat-Black.ttf', size)
    while d.textlength(txt, font=f) > 1000: size -= 4; f = ImageFont.truetype(F + 'Montserrat-Black.ttf', size)
    w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=8, stroke_fill=(0, 0, 0))
    return y + size
y = line('HOUSTON IS', 1480, 140, (255, 255, 255))
y = line('IN SHAMBLES', y + 6, 160, (232, 35, 30))
d.rounded_rectangle((170, y + 40, 910, y + 58), 9, fill=(232, 35, 30))
bg.save('cover/cover_916.jpg', quality=95)
print('ok')
