"""Comment cards for the comment-reading segment: anonymised TikTok-style comments pop in on the bottom half (1080x960)
exactly when the owner reads each one in his 2025 TikTok. Commenter names/avatars are never shown (grey avatar, blurred bar).
Text = what he read on camera. python3 comment_cards.py -> broll/cards/comments.mp4"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = '/home/user/Erin-Brown-/editor/assets/fonts/'
W, H, FPS, DUR = 1080, 960, 30, 15.2
CARDS = [(0.86, 'he look awfully dark for an Australian'), (3.28, "he looks like he's burnt to a crisp"),
         (5.68, "he's not Australian"), (8.34, 'who names their kid Gout Gout')]
os.makedirs('broll/cards', exist_ok=True)
src = 'broll/dm/x9bgf0q.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '10', '-i', src, '-frames:v', '1', 'work/cards_bg.png'], check=True)
bg = Image.open('work/cards_bg.png').convert('RGB').crop((560, 0, 1360, 711)).resize((W, H), Image.LANCZOS)
bg = bg.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * .38))
tf, hf, uf = ImageFont.truetype(F + 'Montserrat-ExtraBold.ttf', 44), ImageFont.truetype(F + 'IBMPlexMono-Medium.ttf', 24), ImageFont.truetype(F + 'IBMPlexMono-Medium.ttf', 22)
def card(text):
    c = Image.new('RGBA', (900, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, 899, 149), 26, fill=(255, 255, 255, 245))
    d.ellipse((28, 30, 108, 110), fill=(170, 178, 186))
    d.rounded_rectangle((132, 30, 330, 52), 11, fill=(205, 210, 216))   # blurred-out username
    sz = 44
    while ImageFont.truetype(F + 'Montserrat-ExtraBold.ttf', sz).getlength(text) > 735: sz -= 1
    d.text((132, 68), text, font=ImageFont.truetype(F + 'Montserrat-ExtraBold.ttf', sz), fill=(18, 22, 28))
    d.text((775, 26), 'comment', font=uf, fill=(150, 156, 164))
    return c
CI = [card(t) for _, t in CARDS]
def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def back(x): x = min(1, max(0, x)); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
                      'broll/cards/comments.mp4'], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)):
    t = i / FPS; im = bg.copy(); d = ImageDraw.Draw(im)
    d.text((60, 50), '// COMMENTS UNDER A GOUT GOUT POST', font=hf, fill=(61, 242, 255))
    d.text((60, 84), 'as read on camera · names hidden', font=uf, fill=(160, 200, 215))
    for k, ((t0, _), ci) in enumerate(zip(CARDS, CI)):
        u = (t - t0) / .35
        if u <= 0: continue
        s = max(.01, back(u)); y = 150 + k * 185; a = ease(u * 1.5)
        cc = ci.resize((max(1, int(900 * s)), max(1, int(150 * s))), Image.LANCZOS)
        if a < 1: cc.putalpha(cc.getchannel('A').point(lambda v: int(v * a)))
        im.paste(cc, (90 + (900 - cc.width) // 2, y + (150 - cc.height) // 2), cc)
        if u < 1.2:   # red flag tick on arrival
            d.rectangle((60, y + 20, 70, y + 130), fill=(232, 35, 30))
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait(); print('ok')
