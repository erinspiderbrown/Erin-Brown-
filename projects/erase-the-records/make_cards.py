"""Archive cards (1080x1920) for photos far below 1080p: the print sits at its NATIVE pixel size (never enlarged) on a dark card
with a name line, then a still mp4 (used as a nograde full-screen shot, so future.py adds no push/zoom). usage: python3 make_cards.py"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F = '/home/user/Erin-Brown-/editor/assets/fonts/Montserrat-Black.ttf'; M = '3d/IBMPlexMono-Medium.ttf'
CARDS = {
 'koch_a': (['wc_koch_erfurt1984'], 'MARITA KOCH', 'EAST GERMANY · 1984'),
 'koch_b': (['wc_koch_gohr_feb1985'], 'MARITA KOCH', 'EAST GERMANY · 1985'),
 'koch_d': (['wc_koch_gladisch_1983'], 'MARITA KOCH', 'EAST GERMANY · 1983'),
 'koch_c': (['wc_koch_1980'], 'MARITA KOCH', '1980'),
 'krato': (['wc_kratochvilova_2010'], 'JARMILA KRATOCHVÍLOVÁ', 'CZECHOSLOVAKIA · PHOTO 2010'),
}
def card(name, files, title, sub):
    W, H = 1080, 1920; bg = Image.new('RGB', (W, H), (6, 8, 13)); d = ImageDraw.Draw(bg)
    for r in range(900, 0, -6):   # soft radial glow
        c = int(6 + 18 * (1 - r / 900)); d.ellipse([W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r], fill=(c, c + 2, c + 8))
    ims = [Image.open(f'broll/{f}.jpg').convert('RGB') for f in files]
    gap = 14; tw = sum(i.width for i in ims) + gap * (len(ims) - 1); th = max(i.height for i in ims)
    assert tw <= W - 20, (name, tw)
    x, y = (W - tw) // 2, (H - th) // 2 + 40
    sh = Image.new('L', (W, H), 0); ds = ImageDraw.Draw(sh)
    for i in ims: ds.rectangle([x - 6, y - 6 + 18, x + i.width + 6, y + i.height + 6 + 18], fill=200); x += i.width + gap
    bg.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(24)))
    x = (W - tw) // 2
    for i in ims:
        d.rectangle([x - 6, y - 6, x + i.width + 5, y + i.height + 5], fill=(235, 235, 230)); bg.paste(i, (x, y)); x += i.width + gap
    f1 = ImageFont.truetype(F, 78); f2 = ImageFont.truetype(M, 34)
    for txt, f, yy, col in [(title, f1, y - 170, (255, 255, 255)), (sub, f2, y - 70, (141, 154, 176))]:
        s = f.size
        while d.textlength(txt, font=f) > 960: s -= 4; f = ImageFont.truetype(f.path, s)
        d.text((W / 2, yy), txt, font=f, fill=col, anchor='mm')
    d.text((W / 2, y + th + 70), 'ARCHIVE PHOTO · SHOWN AT ORIGINAL SIZE', font=ImageFont.truetype(M, 28), fill=(95, 109, 132), anchor='mm')
    bg.save(f'cards/{name}.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', f'cards/{name}.png', '-t', '14', '-r', '30', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p',
                    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'cards/{name}.mp4'], check=True)
for k, v in CARDS.items(): card(k, *v); print(k)
