"""Evidence cards (1080x960) from the screenshots the owner was sent.
Minors' photos, names and handles are never shown: only the coach's own comment/follow text and the caption ages."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = 'src/'; O = 'broll/cards/'
F = '../../editor/assets/fonts/'
mono = ImageFont.truetype(F + 'IBMPlexMono-Medium.ttf', 26)
monos = ImageFont.truetype(F + 'IBMPlexMono-Medium.ttf', 22)
BG = (8, 11, 16)
def card(label, foot=None):
    c = Image.new('RGB', (1080, 960), BG); d = ImageDraw.Draw(c)
    d.text((60, 70), label, font=mono, fill=(120, 230, 255))
    d.line((60, 112, 1020, 112), fill=(40, 70, 90), width=2)
    if foot: d.text((60, 880), foot, font=monos, fill=(140, 150, 160))
    return c, d
def hide(im, box, txt='HIDDEN · MINOR'):
    d = ImageDraw.Draw(im); d.rectangle(box, fill=(30, 30, 34))
    d.text((box[0] + 12, (box[1] + box[3]) // 2 - 13), txt, font=monos, fill=(200, 200, 205))
# A: caption "13 yo" + coachhenner comment
a = Image.open(S + 'Photo Dec 17 2026, 3 07 18 PM (2) (1).jpg').convert('RGB')
cap = a.crop((0, 2060, 1206, 2220)); hide(cap, (40, 8, 382, 62))
com = a.crop((0, 2300, 1206, 2365))
c, d = card('// INSTAGRAM · SCREENSHOT SENT TO ERIN', 'account holder hidden · caption says 13 y/o')
y = 250
for im in (cap, com):
    im = im.resize((int(im.width * .86), int(im.height * .86)), Image.LANCZOS); c.paste(im, (20, y)); last = (y, im.height); y += im.height + 60
d.rectangle((26, last[0] - 14, 1050, last[0] + last[1] + 10), outline=(232, 35, 30), width=4)
c.save(O + 'card_comment.png')
# B: "Born in 2008" + "Followed by coachhenner"
b = Image.open(S + 'Photo Dec 17 2026, 3 07 18 PM (1) (1).jpg').convert('RGB')
born = b.crop((0, 905, 700, 975)); fol = b.crop((0, 990, 900, 1100))
c, d = card('// INSTAGRAM · SCREENSHOT SENT TO ERIN', 'profile name + photos hidden')
hide(c, (60, 230, 560, 300), 'PROFILE · HIDDEN · MINOR')
for im, yy in ((born, 340), (fol, 470)):
    im = im.resize((int(im.width * 1.0), int(im.height * 1.0)), Image.LANCZOS); c.paste(im, (10, yy))
d.rectangle((40, 465, 900, 585), outline=(232, 35, 30), width=4)
c.save(O + 'card_follow.png')
# C: recruit email (sender blurred)
e = Image.open(S + 'Photo Dec 17 2026, 2 47 13 PM.png').convert('RGB')
e = e.crop((0, 190, 1179, 1250))
dd = ImageDraw.Draw(e); dd.rectangle((0, 160, 205, 320), fill=(30, 30, 34)); dd.rectangle((205, 160, 360, 248), fill=(30, 30, 34)); dd.text((24, 228), 'NAME HIDDEN', font=monos, fill=(200, 200, 205))
e = e.resize((int(e.width * .69), int(e.height * .69)), Image.LANCZOS)
c, d = card('// EMAIL A RECRUIT SENT · MAY 17, 2022', 'sender hidden · sent to Erin')
c.paste(e, ((1080 - e.width) // 2, 128)); c.save(O + 'card_email.png')
# D: USC staff page (contact details cut off)
u = Image.open(S + 'Photo Dec 16 2026, 9 01 49 AM.png').convert('RGB').crop((40, 640, 1146, 1900))
u.save(O + 'usc_staff.png')
print('ok')
# E: plain report card for stats
c, d = card('// REPORTED BY THE ATHLETIC · DEC 16, 2026')
c.save(O + 'card_report.png')
