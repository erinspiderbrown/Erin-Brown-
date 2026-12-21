"""9:16 cover: Dailey (top) vs Doggett (bottom), each with her time, hook across the middle."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
F = '../../editor/assets/fonts/'
W, H = 1080, 1920
top = Image.open('broll/dailey/tg_graphic.jpg').convert('RGB').crop((0, 0, 1080, 960))
bot = Image.open('src/photo2.jpg').convert('RGB').crop((63, 0, 1143, 960))
bg = Image.new('RGB', (W, H)); bg.paste(ImageEnhance.Color(top).enhance(1.08), (0, 0)); bg.paste(ImageEnhance.Color(bot).enhance(1.08), (0, 960))
d = ImageDraw.Draw(bg)
def txt(s, x, y, size, fill, font='Montserrat-Black.ttf', anchor='mm'):
    f = ImageFont.truetype(F + font, size)
    d.text((x, y), s, font=f, fill=fill, anchor=anchor, stroke_width=max(6, size // 14), stroke_fill=(0, 0, 0))
def badge(s, x, y, col):
    f = ImageFont.truetype(F + 'Montserrat-Black.ttf', 120); w = d.textlength(s, font=f)
    d.rounded_rectangle((x - w / 2 - 30, y - 80, x + w / 2 + 30, y + 80), 18, fill=col, outline=(255, 255, 255), width=8)
    d.text((x, y), s, font=f, fill=(255, 255, 255), anchor='mm')
badge('7.09', 820, 780, (232, 35, 30))
badge('7.23', 820, 1760, (232, 35, 30))
d.rectangle((0, 880, W, 1040), fill=(0, 0, 0))
txt('FASTEST IN AMERICA', W / 2, 935, 92, (255, 225, 26))
txt('AT 15 YEARS OLD', W / 2, 1005, 54, (255, 255, 255))
bg.save('cover/cover_916.jpg', quality=95)
bg.crop((0, 240, W, 1680)).save('cover/cover_34.jpg', quality=95)
print('ok')
