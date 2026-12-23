"""Article / bill-text cards for the bottom half (1080x960): real screenshots on a dark panel, key lines marked in yellow."""
import os
from PIL import Image, ImageDraw, ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A, O = 'broll/articles/', 'broll/cards/'
W, H = 1080, 960
def bg():
    im = Image.new('RGB', (W, H), (8, 14, 24)); d = ImageDraw.Draw(im)
    for r in range(900, 0, -6):
        c = int(26 * (1 - r / 900)); d.ellipse((W / 2 - r * 1.2, H / 2 - r, W / 2 + r * 1.2, H / 2 + r), fill=(8 + c // 2, 14 + c, 24 + c * 2))
    for x in range(0, W, 60): d.line((x, 0, x, H), fill=(18, 34, 48))
    for y in range(0, H, 60): d.line((0, y, W, y), fill=(18, 34, 48))
    return im
def card(name, src, crop=None, marks=(), box=(980, 820), tilt=-1.2):
    s = Image.open(A + src).convert('RGB')
    if crop: s = s.crop(crop)
    if marks:
        ov = Image.new('RGBA', s.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for m in marks:
            x0, y0, x1, y1 = [v - (crop[i % 2] if crop else 0) for i, v in enumerate(m)]
            d.rectangle((x0, y0, x1, y1), fill=(255, 225, 26, 95))
        s = Image.alpha_composite(s.convert('RGBA'), ov).convert('RGB')
    k = min(box[0] / s.width, box[1] / s.height, 1.0)   # never enlarge past native
    s = s.resize((round(s.width * k), round(s.height * k)), Image.LANCZOS)
    b = 6; c = Image.new('RGBA', (s.width + 2 * b, s.height + 2 * b), (255, 255, 255, 255)); c.paste(s, (b, b))
    c = c.rotate(tilt, expand=True, resample=Image.BICUBIC)
    sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 200), mask=c.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(18))
    im = bg().convert('RGBA'); x, y = (W - c.width) // 2, (H - c.height) // 2
    im.alpha_composite(sh, (x + 12, y + 18)); im.alpha_composite(c, (x, y))
    im.convert('RGB').save(O + name + '.png'); print(name, s.size)
card('fos', 'frontofficesports_senate_passes.png', crop=(0, 120, 1440, 786))
card('nbc', 'nbcnews_passed_congress.png')
card('time', 'time_unnecessary_mess.png')
card('canrun', 'canadianrunning_20pct_cap.png')
card('fox', 'foxsports_heads_to_white_house.png', box=(900, 840))
card('roll', 'senate_rollcall_333_with_masthead.png', crop=(660, 360, 2133, 1342), marks=[(845, 1108, 1035, 1218)])
card('bill_cap', 'govinfo_s4668_sec128_text.png', crop=(0, 0, 1767, 690), marks=[(440, 405, 1767, 560)])
card('bill_def', 'govinfo_s4668_sec128_text.png', crop=(380, 1780, 1767, 2450), marks=[(600, 1990, 1767, 2050), (600, 2195, 1767, 2440)])
card('bill_date', 'govinfo_s4668_sec128_text.png', crop=(0, 2740, 1767, 2944), marks=[(0, 2800, 1767, 2900)])
bg().save(O + 'blank.png')
