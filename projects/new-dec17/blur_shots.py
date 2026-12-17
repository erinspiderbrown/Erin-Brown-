"""Safe versions of the owner's Instagram screenshots (photo4-10): everything gets a medium blur (you can tell what the
# make the safe/photoN_c.jpg slots: 1206x1300 window (y: 4=520, 5=1240, 6=1130 padded, 7=600, 8=520, 9=990, 10=1170) scaled to 960 high on the screenshot background colour.
photo is, no detail); every other text line gets a heavy blur (minors' usernames, bios, other people's comments);
only lines that show @coachhenner's activity, plus the age evidence ("Born in 2008", "13 yo"), stay sharp.
Usage: python3 blur_shots.py  ->  safe/photoN.jpg"""
import re, pytesseract
from PIL import Image, ImageFilter, ImageEnhance
KEEP = re.compile(r'coachhenner|born in 20', re.I)
for i in range(4, 11):
    src = Image.open(f'raw/photo{i}.jpg').convert('RGB')
    out = ImageEnhance.Brightness(src.filter(ImageFilter.GaussianBlur(34))).enhance(.85)
    d = pytesseract.image_to_data(src, output_type=pytesseract.Output.DICT)
    lines = {}
    for k, t in enumerate(d['text']):
        if t.strip() and float(d['conf'][k]) >= 0:
            lines.setdefault((d['block_num'][k], d['par_num'][k], d['line_num'][k]), []).append(k)
    for ks in lines.values():
        txt = ' '.join(d['text'][k] for k in ks)
        x0 = min(d['left'][k] for k in ks); y0 = min(d['top'][k] for k in ks)
        x1 = max(d['left'][k] + d['width'][k] for k in ks); y1 = max(d['top'][k] + d['height'][k] for k in ks)
        keep = KEEP.search(txt)
        m = re.search(r'\b13\b', txt) if 'yo' in txt else None          # "13 yo" in a post caption: keep just those words
        if m:
            ks2 = [k for k in ks if d['text'][k] in ('13', 'yo')]
            x0 = min(d['left'][k] for k in ks2); x1 = max(d['left'][k] + d['width'][k] for k in ks2); keep = True
        box = (max(x0 - 10, 0), max(y0 - 10, 0), min(x1 + 10, src.width), min(y1 + 12, src.height))
        if keep:
            if 'coachhenner' in txt and ('Followed' in txt or 'Liked' in txt or txt.lower().startswith('coachhenner')):
                box = (max(x0 - 90, 0), box[1], box[2], box[3]) if not txt.lower().startswith('coachhenner') else box
            out.paste(src.crop(box), box[:2])
        else:
            pad = (max(x0 - 16, 0), max(y0 - 16, 0), min(x1 + 16, src.width), min(y1 + 18, src.height))
            out.paste(out.crop(pad).filter(ImageFilter.GaussianBlur(26)), pad[:2])
    out.save(f'safe/photo{i}.jpg', quality=94); print('safe/photo%d.jpg' % i)
