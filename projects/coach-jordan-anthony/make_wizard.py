"""Bottom-half clip for the opening: the owner's wizard image, WHOLE image visible (contained, not cropped), 1080x960,
with a short soft flash on the vine boom. usage: python3 make_wizard.py <boom_t> <dur>"""
import sys, subprocess
from PIL import Image, ImageFilter, ImageEnhance
boom, dur = float(sys.argv[1]), float(sys.argv[2])
W, H, FPS = 1080, 960, 30
im = Image.open('raw/src/Photo Aug 21 2026, 8 11 20 PM.jpg').convert('RGB')
s = min(W / im.width, H / im.height); fg = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
bg = im.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30)); bg = ImageEnhance.Brightness(bg).enhance(.6)
bg.paste(fg, ((W - fg.width) // 2, (H - fg.height) // 2)); base = bg
print('image', im.size, '->', fg.size)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709',
                      '-color_primaries', 'bt709', '-color_trc', 'bt709', 'work/wizard.mp4'], stdin=subprocess.PIPE)
for i in range(int(dur * FPS) + 2):
    t = i / FPS; a = max(0, 1 - abs(t - boom - .03) / .12) * .45
    fr = Image.blend(base, Image.new('RGB', (W, H), (255, 255, 255)), a) if a > 0 else base
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
