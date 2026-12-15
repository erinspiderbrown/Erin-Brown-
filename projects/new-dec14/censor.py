"""Blacks out the word 'rape' on every headline/article image (owner: censor it so TikTok doesn't flag the video).
Each box gets a black bar with 'R*PE' in white. Boxes: research.md (article PNGs, DOM coords) and shot1 (measured)."""
import os
from PIL import Image, ImageDraw, ImageFont
FONT = '/home/user/Erin-Brown-/editor/assets/fonts/Montserrat-Black.ttf'
BOXES = {
    'raw/shot1.jpg': [(966, 110, 186, 84)],
    'br/article_tmz.png': [(24, 914, 316, 172), (873, 517, 59, 36), (710, 2532, 68, 46), (1301, 2622, 68, 46)],
    'br/article_bbc.png': [(328, 608, 159, 88), (1274, 2145, 74, 42)],
    'br/article_yahoo_independent.png': [(449, 612, 163, 90), (1323, 139, 26, 34), (553, 173, 32, 34), (145, 1777, 73, 42)],
}
os.makedirs('br/cens', exist_ok=True)
for src, boxes in BOXES.items():
    im = Image.open(src).convert('RGB'); d = ImageDraw.Draw(im)
    for x, y, w, h in boxes:
        p = max(4, h // 10)
        d.rounded_rectangle([x - p, y - p, x + w + p, y + h + p], radius=p, fill=(0, 0, 0))
        s = int(h * .72)
        while s > 8 and ImageFont.truetype(FONT, s).getlength('R*PE') > w + p: s -= 1
        d.text((x + w / 2, y + h / 2), 'R*PE', font=ImageFont.truetype(FONT, s), fill=(255, 255, 255), anchor='mm')
    out = 'br/cens/' + os.path.splitext(os.path.basename(src))[0] + '.jpg'
    im.save(out, quality=95); print(out, im.size)
