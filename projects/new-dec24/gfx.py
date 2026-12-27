"""PHONE-style cards for the Dwain Chambers doping-honesty video (house style, Dec 23, 2026).
Helpers come from ../pcsa/gfx.py. Facts: broll/facts.md. usage: python3 gfx.py [name ...] -> gfx/<name>.mp4"""
import importlib.util, os, sys
from PIL import Image, ImageDraw
sp = importlib.util.spec_from_file_location('pg', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pcsa', 'gfx.py'))
g = importlib.util.module_from_spec(sp)
_cwd = os.getcwd(); os.chdir(os.path.dirname(sp.origin)); sp.loader.exec_module(g); os.chdir(_cwd)   # pcsa loads its own screenshots at import
W, F, ease, back, clamp, mix, fitf = g.W, g.F, g.ease, g.back, g.clamp, g.mix, g.fitf
INK, GREY, PAPER, LINE, AMBER, RED, GRN, BLUE, SYS = g.INK, g.GREY, g.PAPER, g.LINE, g.AMBER, g.RED, g.GRN, g.BLUE, g.SYS
PHOTO = 'broll/dl/c8.jpg'   # Paul Foot, CC BY-SA 2.0 (Commons)

ART = {'banned': ('irishtimes.com', 'mc_banned.png', None),      # mobile-layout screenshots (iPhone UA)
       'cocktail': ('irishtimes.com', 'mc_cocktail.png', None),
       'conte': ('cyclingnews.com', 'mc_conte.png', None)}
def safari(key, H, scroll=0, sel=(), sel_t=0, scroll_t=(.8, 2.6)):
    dom, fn, crop = ART[key]
    s = Image.open('broll/articles/' + fn).convert('RGB')
    if crop: s = s.crop(crop)
    sc = min(1.0, W / s.width); pg = s.resize((int(s.width * sc), int(s.height * sc)), Image.LANCZOS)
    def draw(t):
        im = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
        top, bot = 110, H - 150; avail = (1360 if H > 1000 else bot) - top   # full-screen: keep the caption band (y 1380-1560) clear
        off = int(min(scroll, max(0, pg.height - avail)) * ease(clamp((t - scroll_t[0]) / scroll_t[1])))
        view = pg.crop((0, off, pg.width, min(pg.height, off + avail))).convert('RGBA')
        if sel and t > sel_t:     # iOS text selection on the key sentence, swept in line by line
            lay = Image.new('RGBA', view.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            for j, (x0, y0, x1, y1) in enumerate(sel):
                u = ease((t - sel_t - j * .35) / .35)
                if u > 0: ld.rectangle([x0 * sc, y0 * sc - off, (x0 + (x1 - x0) * u) * sc, y1 * sc - off], fill=(0, 122, 255, 60))
            view = Image.alpha_composite(view, lay)
        im.paste(view.convert('RGB'), ((W - pg.width) // 2, top))
        d.rectangle([0, 0, W, top - 6], fill=(255, 255, 255)); g.status_bar(d)
        d.rectangle([0, bot, W, H], fill=(249, 249, 249)); d.line([(0, bot), (W, bot)], fill=LINE, width=2)
        d.rounded_rectangle([60, bot + 26, W - 60, bot + 108], 26, fill=(255, 255, 255), outline=LINE, width=2)
        d.text((W // 2, bot + 67), dom, font=F('sb', 34), fill=INK, anchor='mm')
        d.text((96, bot + 67), 'AA', font=F('sb', 30), fill=INK, anchor='lm'); d.text((W - 96, bot + 67), '↻', font=F('sb', 34), fill=INK, anchor='rm')
        return im
    return draw

def card_rows(title, sub, rows, src, H, bg_dark=.5, t_step=.55, t0=.5, bx=300):
    """Calendar/event-list style card: rows of (left, right, colour)."""
    BG = g.photo_bg(PHOTO, W, H, (.5, .35), blur=26, dark=bg_dark)
    def draw(t):
        im = BG.copy(); g.status_bar(ImageDraw.Draw(im), True)
        rh = 112; cw = 960; ch = 190 + len(rows) * rh + 70
        card = Image.new('RGB', (cw, ch), (255, 255, 255)); d = ImageDraw.Draw(card)
        d.text((48, 44), sub, font=F('b', 28), fill=GREY); d.text((48, 86), title, font=fitf(title, 'blk', 58, cw - 96), fill=INK)
        for i, (a, b, col) in enumerate(rows):
            v = ease((t - t0 - i * t_step) / .35)
            if v <= 0: continue
            y = 180 + i * rh
            d.rounded_rectangle([40, y, cw - 40, y + 96], 18, fill=mix((255, 255, 255), SYS, v))
            d.rectangle([40, y + 16, 48, y + 80], fill=mix((255, 255, 255), col, v))
            d.text((74, y + 48), a, font=F('sb', 30), fill=mix((255, 255, 255), GREY, v), anchor='lm')
            d.text((bx, y + 48), b, font=fitf(b, 'xb', 36, cw - bx - 40), fill=mix((255, 255, 255), INK, v), anchor='lm')
        d.text((cw - 40, ch - 46), src, font=F('md', 22), fill=GREY, anchor='ra')
        card = g.rounded(card, 44); s = .92 + .08 * back(t / .45)
        c2 = card.resize((int(cw * s), int(ch * s)), Image.LANCZOS)
        y0 = (180 if H > 1000 else 40) + (ch - c2.height) // 2
        g.shadowed(im, c2, ((W - c2.width) // 2, y0), a=120)
        return im
    return draw

def notes(t, H=1920):
    k = 1 if H > 1000 else 0   # 960 = compact split version
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); g.status_bar(d)
    d.text((48, 110 if k else 70), '‹ Notes', font=F('sb', 38), fill=AMBER); d.text((W - 48, 110 if k else 70), 'Done', font=F('sb', 38), fill=AMBER, anchor='ra')
    d.text((70, 200 if k else 140), 'The program', font=F('blk', 76 if k else 64), fill=INK)
    d.text((70, 300 if k else 222), 'Conte\u2019s letter to UK Sport, 2008', font=F('md', 36), fill=GREY)
    items = ['THG, \u201cthe clear\u201d', 'Testosterone / epitestosterone cream', 'EPO', 'HGH', 'Insulin', 'Modafinil', 'Liothyronine (thyroid hormone)']
    for i, s in enumerate(items):
        u = ease((t - .5 - i * .42) / .3); y = 400 + i * 112 if k else 290 + i * 86
        if u <= 0: continue
        d.ellipse([72, y + 8, 112, y + 48], outline=mix(PAPER, AMBER, u), width=4)
        if t > .5 + i * .42 + .25: d.ellipse([80, y + 16, 104, y + 40], fill=AMBER)
        d.text((136, y + 2), s, font=fitf(s, 'md', 48 if k else 42, W - 200), fill=mix(PAPER, INK, u))
    d.text((W - 48, 1280 if k else 905), 'Source: BBC, via Cyclingnews and The Irish Times', font=F('md', 24), fill=GREY, anchor='ra')
    return im

def poll(t):
    H = 960; im = g.photo_bg(PHOTO, W, H, (.5, .3), blur=26, dark=.3)
    u = back(t / .45); cw, ch = 860, 560
    card = Image.new('RGB', (cw, ch), (255, 255, 255)); d = ImageDraw.Draw(card)
    d.text((cw // 2, 86), 'Should banned athletes', font=F('blk', 52), fill=INK, anchor='mm')
    d.text((cw // 2, 152), 'tell how they did it?', font=F('blk', 52), fill=INK, anchor='mm')
    for j, s in enumerate(('Yes', 'No')):
        y = 230 + j * 130; d.rounded_rectangle([50, y, cw - 50, y + 104], 52, fill=SYS)
        d.text((cw // 2, y + 52), s, font=F('xb', 46), fill=BLUE if j == 0 else RED, anchor='mm')
    card = g.rounded(card, 40)
    if u > 0: c2 = card.resize((int(cw * u), int(ch * u)), Image.LANCZOS); g.shadowed(im, c2, ((W - c2.width) // 2, 90 + (ch - c2.height) // 2), a=120)
    ImageDraw.Draw(im).text((W // 2, 760), 'Comment below', font=F('xb', 44), fill=(255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    return im

CAREER = [('1999 Worlds', '100m bronze', AMBER), ('2000 Olympics', '100m, 4th', GREY), ('2010 World Indoors', '60m gold', AMBER), ('2012 Olympics', '100m semifinal', GREY)]
TIMELINE = [('Aug 2003', 'Positive test for THG', RED), ('Feb 2004', 'Two-year ban', RED), ('Dec 2005', 'Admits 18 months on THG', BLUE),
            ('Jun 2006', '2002 results wiped, incl. Euro 100m gold', RED), ('2009', 'Book: Race Against Me', BLUE)]
JOBS = {'banned': (4.6, 1920, safari('banned', 1920, 0)),
        'cocktail': (7.8, 1920, safari('cocktail', 1920, 0)),
        'conte': (10.0, 1920, safari('conte', 1920, 1600, sel=((50, 2128, 826, 2186), (50, 2204, 887, 2262), (50, 2274, 762, 2332)), sel_t=5.2, scroll_t=(1.2, 3.4))),
        'career': (4.5, 960, card_rows('Dwain Chambers', 'GREAT BRITAIN \u00b7 SPRINTS', CAREER, 'Source: World Athletics', 960, t_step=.5, t0=.3, bx=390)),
        'timeline': (4.6, 1920, card_rows('Dwain Chambers', 'DOPING CASE \u00b7 TIMELINE', TIMELINE, 'Sources: IAAF, The Irish Times, ESPN', 1920, t_step=.5, t0=.3)),
        'program': (4.5, 1920, notes),
        'cocktail960': (6.4, 960, safari('cocktail', 960, 0)),
        'program960': (6.6, 960, lambda t: notes(t, 960)),
        'poll': (2.3, 960, poll)}
if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS): g.render(n, *JOBS[n])
