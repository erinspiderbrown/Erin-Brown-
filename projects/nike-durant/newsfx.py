"""Animated news-article clips for the Nike / Kevin Durant video (Dec 23, 2026). The clippings are real screenshots of the
articles (art/*.png, captured with Playwright at 2.5x from SI, Yahoo Sports and NBC Sports, Dec 23, 2026); a yellow highlighter
sweeps the key phrases (rects in art/*.json). Split clips are 1080x960, 'breaking' is a full-screen 1080x1920.
usage: python3 newsfx.py [names]  -> gfx/<name>.mp4   (durations from work/gfx_durs.json)"""
import os, sys, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD = '/home/user/Erin-Brown-/editor/assets/fonts'
FPS = 30
def F(n, s): return ImageFont.truetype(os.path.join(FD, {'mono': 'IBMPlexMono-Medium.ttf', 'blk': 'Montserrat-Black.ttf'}[n]), s)
def ease(u): u = min(max(u, 0), 1); return 1 - (1 - u) ** 3
YEL = np.array([255, 225, 26], np.float32) / 255

def load(n):
    im = Image.open(f'art/{n}.png').convert('RGB'); js = json.load(open(f'art/{n}.json')) if os.path.exists(f'art/{n}.json') else {'hl': []}
    return im, js['hl']

def backdrop(src, W, H):
    b = Image.open(f'art/{src}.png').convert('RGB')
    s = max(W / b.width, H / b.height) * 1.15; b = b.resize((int(b.width * s), int(b.height * s)))
    b = b.filter(ImageFilter.GaussianBlur(26))
    a = np.asarray(b, np.float32) * .28 + np.array([4, 8, 20]) * .72
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

# job: size, backdrop page, cards [(clip, tag, t_in, [hl start times per phrase], crop_h or None)], banner
JOBS = {
 'breaking': dict(size=(1080, 1920), bg='a3', banner='BREAKING · DEC 21, 2026', cards=[
     ('nbc_head', 'NBC SPORTS · DEC 21, 2026', 0.1, [0.55], None),
     ('si_h1', 'SPORTS ILLUSTRATED · DEC 21, 2026', 0.6, [], None),
     ('si_sub', None, 0.75, [1.2], None)]),
 'n_violate': dict(size=(1080, 960), bg='a1', cards=[('si_violate', 'SPORTS ILLUSTRATED (CITING ESPN)', 0.1, [0.7, 1.6, 2.3], None)]),
 'n_jv': dict(size=(1080, 960), bg='a2', cards=[('y_jv', 'YAHOO SPORTS (CITING FRONT OFFICE SPORTS)', 0.1, [0.7, 1.5], None)]),
 'n_spiro': dict(size=(1080, 960), bg='a2', cards=[('y_head', 'YAHOO SPORTS · DEC 22, 2026', 0.1, [0.8], None),
                                                  ('y_spiro', None, 0.9, [1.8, 2.6], None)]),
 'n_lebron': dict(size=(1080, 960), bg='a1', cards=[('si_lebron', 'SPORTS ILLUSTRATED (CITING ESPN)', 0.1, [0.5, 1.0], None),
                                                   ('y_lebron', 'YAHOO SPORTS (CITING SHAMS CHARANIA)', 1.4, [1.9, 2.4], None)]),
}

def render(name, dur):
    J = JOBS[name]; W, H = J['size']; bgi = backdrop(J['bg'], W, H)
    cw = 980 if H == 960 else 1000
    cards = []
    for n, tag, tin, hts, ch in J['cards']:
        im, hl = load(n); s = cw / im.width
        if ch: im = im.crop((0, 0, im.width, ch))
        cards.append(dict(im=im, hl=hl, s=s, tag=tag, tin=tin, hts=hts, h=int(im.height * s) + (54 if tag else 0)))
    gap = 26; total = sum(c['h'] for c in cards) + gap * (len(cards) - 1) + (120 if J.get('banner') else 0)
    top = 230 if H > 1000 else (H - total) // 2
    y = top + (120 if J.get('banner') else 0)
    for c in cards: c['y'] = y; y += c['h'] + gap
    os.makedirs('gfx', exist_ok=True)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                          '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', f'gfx/{name}.mp4'], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        t = i / FPS
        drift = int(t * 6); fr = bgi.crop((drift, drift, drift + W, drift + H)); d = ImageDraw.Draw(fr)
        if J.get('banner'):
            u = ease(t / .4); bw = int(W * u)
            d.rectangle([0, top - 10, bw, top + 86], fill=(232, 35, 30))
            if u > .6: d.text((48, top + 38), J['banner'], font=F('blk', 52), fill='white', anchor='lm')
        push = 1 + .025 * t / max(dur, 1)
        for c in cards:
            u = ease((t - c['tin']) / .45)
            if u <= 0: continue
            a = np.asarray(c['im'], np.float32) / 255
            for hts, rects in zip(c['hts'], c['hl']):   # highlighter, multiply under the ink
                k = ease((t - hts) / .55)
                if k <= 0: continue
                tot = sum(r[2] for r in rects); done = k * tot
                for (x, yy, w, h) in rects:
                    ww = max(0, min(w, done)); done -= w
                    if ww <= 0: break
                    y0, y1 = int(yy + h * .08), int(yy + h * .95); x0, x1 = int(x - 4), int(x + ww + 4)
                    a[max(0, y0):y1, max(0, x0):x1] *= YEL
            card = Image.fromarray((a * 255).astype(np.uint8))
            s = c['s'] * push; cimg = card.resize((int(card.width * s), int(card.height * s)), Image.LANCZOS)
            x = (W - cimg.width) // 2; yy = c['y'] + (54 if c['tag'] else 0) + int(40 * (1 - u))
            sh = Image.new('RGBA', (cimg.width + 60, cimg.height + 60), (0, 0, 0, 0))
            ImageDraw.Draw(sh).rounded_rectangle([30, 36, 30 + cimg.width, 36 + cimg.height], 18, fill=(0, 0, 0, int(160 * u)))
            sh = sh.filter(ImageFilter.GaussianBlur(14)); fr.paste(sh, (x - 30, yy - 30), sh)
            m = Image.new('L', cimg.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cimg.width - 1, cimg.height - 1], 14, fill=int(255 * u))
            fr.paste(cimg, (x, yy), m)
            if c['tag']:
                f = F('mono', 26); tw = f.getlength(c['tag'])
                d = ImageDraw.Draw(fr); d.rounded_rectangle([x, c['y'] + int(40 * (1 - u)), x + tw + 36, c['y'] + 42 + int(40 * (1 - u))], 10, fill=(61, 242, 255))
                d.text((x + 18, c['y'] + 21 + int(40 * (1 - u))), c['tag'], font=f, fill=(4, 12, 24), anchor='lm')
        p.stdin.write(fr.convert('RGB').tobytes())
    p.stdin.close(); p.wait(); print('wrote', name)

SCROLL = {'s_statement': 'raw/art_kd_statement.jpg', 's_marketcap': 'raw/art_marketcap.jpg', 's_felix': 'raw/art_felix.jpg'}
TAGS = {'s_statement': "KD'S STATEMENT · VIA BOARDROOM", 's_marketcap': 'NKE STOCK · VIA BLACK MILLIONAIRES', 's_felix': 'NIKE vs ALLYSON FELIX'}
def render_scroll(name, dur):
    """Owner-supplied screenshots: the whole image (downscaled, never enlarged) scrolls top to bottom over a blur of itself."""
    W, H = 1080, 960; src = Image.open(SCROLL[name]).convert('RGB')
    cw = min(1000, src.width); card = src.resize((cw, int(src.height * cw / src.width)), Image.LANCZOS)
    b = src.resize((W, int(src.height * W / src.width))).filter(ImageFilter.GaussianBlur(30))
    b = Image.fromarray((np.asarray(b.crop((0, 0, W, H)) if b.height >= H else b.resize((W, H)), np.float32) * .35).astype(np.uint8))
    m = Image.new('L', card.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, card.width - 1, card.height - 1], 16, fill=255)
    sh = Image.new('RGBA', (card.width + 80, card.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([40, 48, 40 + card.width, 48 + card.height], 18, fill=(0, 0, 0, 170)); sh = sh.filter(ImageFilter.GaussianBlur(16))
    TOP = 92; y0, y1 = TOP + 10, H - 30 - card.height; x = (W - cw) // 2
    tf = F('mono', 28); tag = TAGS[name]
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                          '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', f'gfx/{name}.mp4'], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        u = min(max((i / FPS - .5) / max(dur - 1.2, .5), 0), 1); u = u * u * (3 - 2 * u)
        y = int(y0 + (y1 - y0) * u) if y1 < y0 else (H - card.height) // 2
        lay = b.copy(); lay.paste(sh, (x - 40, y - 40), sh); lay.paste(card, (x, y), m)
        fr = b.copy(); fr.paste(lay.crop((0, TOP, W, H)), (0, TOP))
        d = ImageDraw.Draw(fr); tw = tf.getlength(tag)
        d.rounded_rectangle([x, 26, x + tw + 40, 74], 10, fill=(61, 242, 255)); d.text((x + 20, 50), tag, font=tf, fill=(4, 12, 24), anchor='lm')
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait(); print('wrote', name)

if __name__ == '__main__':
    durs = json.load(open('work/gfx_durs.json')) if os.path.exists('work/gfx_durs.json') else {}
    for k in (sys.argv[1:] or list(JOBS) + list(SCROLL)):
        (render_scroll if k in SCROLL else render)(k, durs.get(k, 6.0))
