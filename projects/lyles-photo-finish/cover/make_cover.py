"""Lyles photo-finish cover: the Paris profile photo cut at a red finish line; right of the line, one pixel column of the photo is
stretched sideways, the way a line-scan photo-finish camera draws an image. A two-line question in the owner's style (white over
warm yellow, heavy italic sans, soft shadow). Native pixels only (downscaled, never enlarged).
-> exports/thumbnails/lyles_photo_finish_thumb.jpg, _3x4.jpg, _16x9.jpg"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf'
WHITE, YEL, RED = (255, 255, 255), (255, 204, 46), (232, 35, 30)
src = ImageOps.exif_transpose(Image.open('../broll/wc_lyles_paris2024_c.jpg')).convert('RGB')


def grade(im):
    im = ImageEnhance.Contrast(im).enhance(1.18)
    im = ImageEnhance.Brightness(im).enhance(.82)
    return ImageEnhance.Color(im).enhance(.92)


def vignette(cv, k=.42):
    W, H = cv.size
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    d.ellipse([-W * .1, -H * .05, W * .95, H * .9], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(min(W, H) / 4))
    return Image.composite(cv, ImageEnhance.Brightness(cv).enhance(k), m)


def slitscan(W, H, nose_x, cut_x, scale=None, yfrac=.5):
    """photo scaled to height H, nose placed at canvas x = nose_x; right of cut_x: one column, stretched"""
    s = scale or H / src.height
    ph = grade(src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS))
    ox = round(nose_x - .83 * ph.width)                        # the nose tip sits at 0.83 of the photo's width
    cv = Image.new('RGB', (W, H)); cv.paste(ph, (min(0, ox), round((H - ph.height) * yfrac)))
    col = cv.crop((cut_x - 1, 0, cut_x, H)).resize((W - cut_x, H), Image.NEAREST)
    cv.paste(col, (cut_x, 0))
    # a touch of motion falloff, like a real line-scan strip: slightly darker away from the line
    shade = Image.linear_gradient('L').rotate(90).resize((W - cut_x, H))
    cv.paste(Image.composite(cv.crop((cut_x, 0, W, H)), ImageEnhance.Brightness(cv.crop((cut_x, 0, W, H))).enhance(.5), ImageOps.invert(shade)), (cut_x, 0))
    d = ImageDraw.Draw(cv)
    d.rectangle([cut_x - 2, 0, cut_x + 1, H], fill=RED)        # the finish line (OMEGA's red hairline)
    return cv


def text(cv, lines, x, y, size, anchor_right=True):
    """two lines, heavy italic, soft shadow; lines = [(text, colour)]"""
    f = ImageFont.truetype(FONT, size)
    sh = Image.new('RGBA', cv.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    top = Image.new('RGBA', cv.size, (0, 0, 0, 0)); dt = ImageDraw.Draw(top)
    lh = int(size * .98)
    for i, (t, c) in enumerate(lines):
        a = 'ra' if anchor_right else 'la'
        ds.text((x + 6, y + i * lh + 10), t, font=f, fill=(0, 0, 0, 170), anchor=a)
        dt.text((x, y + i * lh), t, font=f, fill=c, anchor=a)
    sh = sh.filter(ImageFilter.GaussianBlur(size / 9))
    out = Image.alpha_composite(cv.convert('RGBA'), sh); return Image.alpha_composite(out, top).convert('RGB')


LINES = [('WHO', WHITE), ('WON?', YEL)]

# 9:16
W, H = 1080, 1920
cv = vignette(slitscan(W, H, nose_x=612, cut_x=596))
cv = text(cv, LINES, W - 40, 1180, 182)
os.makedirs('../../../exports/thumbnails', exist_ok=True)
cv.save('../../../exports/thumbnails/lyles_photo_finish_thumb.jpg', quality=94)
cv.crop((0, 240, 1080, 1680)).save('../../../exports/thumbnails/lyles_photo_finish_thumb_3x4.jpg', quality=94)

# 16:9 for YouTube (photo at 1920 tall would be enlarged: use 1080-tall canvas = downscale)
W2, H2 = 1920, 1080
cv2 = vignette(slitscan(W2, H2, nose_x=820, cut_x=806, scale=1500 / src.height, yfrac=.08))
cv2 = text(cv2, LINES, W2 - 90, 330, 250)
cv2.save('../../../exports/thumbnails/lyles_photo_finish_thumb_16x9.jpg', quality=94)
print('ok')
