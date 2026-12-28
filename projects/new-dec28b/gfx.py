"""PHONE-style cards for the Gout Gout birthday video (house style, Dec 23, 2026). Helpers from ../pcsa/gfx.py.
Facts: broll/facts.md (Wikipedia: Gout Gout; 2026 Bislett Games). usage: python3 gfx.py [name ...] -> gfx/<name>.mp4"""
import importlib.util, os, sys
from PIL import Image, ImageDraw
sp = importlib.util.spec_from_file_location('pg', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pcsa', 'gfx.py'))
g = importlib.util.module_from_spec(sp)
_cwd = os.getcwd(); os.chdir(os.path.dirname(sp.origin)); sp.loader.exec_module(g); os.chdir(_cwd)
W, F, ease, back, clamp, mix, fitf = g.W, g.F, g.ease, g.back, g.clamp, g.mix, g.fitf
INK, GREY, PAPER, AMBER, RED, BLUE, SYS = g.INK, g.GREY, g.PAPER, g.AMBER, g.RED, g.BLUE, g.SYS
PHOTO = 'broll/photos/gout_c.jpg'   # owner-supplied photo, only ever shown blurred behind cards

def bday(t):   # iOS Calendar, December 2026, the 29th circled
    H = 1920; im = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(im); g.status_bar(d)
    d.text((56, 110), '\u2039 2026', font=F('sb', 38), fill=RED); d.text((56, 170), 'December', font=F('blk', 92), fill=INK)
    for i, dn in enumerate('SMTWTFS'): d.text((100 + i * 147, 320), dn, font=F('sb', 30), fill=GREY, anchor='ma')
    for day in range(1, 32):
        idx = day + 1; r_, c_ = divmod(idx, 7); x = 100 + c_ * 147; y = 385 + r_ * 104   # Dec 1, 2026 = Tuesday
        if day == 29 and t > .5:
            u = back((t - .5) / .3); rr = 42 * u
            d.ellipse([x - rr, y + 24 - rr, x + rr, y + 24 + rr], fill=RED); d.text((x, y + 24), '29', font=F('sb', 42), fill=(255, 255, 255), anchor='mm')
        else: d.text((x, y + 24), str(day), font=F('md', 40), fill=INK, anchor='mm')
    for i, (t0, a, b, col) in enumerate([(1.0, 'Tue, Dec 29', 'Gout Gout turns 19', RED), (1.6, 'Born', '29 Dec 2007 \u00b7 Ipswich, Queensland', BLUE)]):
        v = ease((t - t0) / .35)
        if v <= 0: continue
        y = 1020 + i * 116
        d.rounded_rectangle([56, y, W - 56, y + 100], 20, fill=mix((255, 255, 255), SYS, v))
        d.rectangle([56, y + 16, 64, y + 84], fill=mix((255, 255, 255), col, v))
        d.text((92, y + 50), a, font=F('sb', 32), fill=mix((255, 255, 255), GREY, v), anchor='lm')
        d.text((330, y + 50), b, font=fitf(b, 'xb', 40, W - 420), fill=mix((255, 255, 255), INK, v), anchor='lm')
    d.text((W - 56, 1290), 'Source: World Athletics / Wikipedia', font=F('md', 24), fill=GREY, anchor='ra')
    return im

def card_rows(title, sub, rows, src, t_step=.5, t0=.3, bx=300, hi=None):
    BG = g.photo_bg(PHOTO, W, 1920, (.55, .35), blur=30, dark=.45)
    def draw(t):
        im = BG.copy(); g.status_bar(ImageDraw.Draw(im), True)
        rh = 112; cw = 960; ch = 190 + len(rows) * rh + 70
        card = Image.new('RGB', (cw, ch), (255, 255, 255)); d = ImageDraw.Draw(card)
        d.text((48, 44), sub, font=fitf(sub, 'b', 28, cw - 96), fill=GREY); d.text((48, 86), title, font=fitf(title, 'blk', 58, cw - 96), fill=INK)
        for i, (a, b, col) in enumerate(rows):
            v = ease((t - t0 - i * t_step) / .35)
            if v <= 0: continue
            y = 180 + i * rh; bgc = (255, 236, 236) if i == hi else SYS
            d.rounded_rectangle([40, y, cw - 40, y + 96], 18, fill=mix((255, 255, 255), bgc, v))
            d.rectangle([40, y + 16, 48, y + 80], fill=mix((255, 255, 255), col, v))
            d.text((74, y + 48), a, font=F('sb', 30), fill=mix((255, 255, 255), GREY, v), anchor='lm')
            d.text((bx, y + 48), b, font=fitf(b, 'xb', 36, cw - bx - 40), fill=mix((255, 255, 255), INK, v), anchor='lm')
        d.text((cw - 40, ch - 46), src, font=F('md', 22), fill=GREY, anchor='ra')
        card = g.rounded(card, 44); s = .92 + .08 * back(t / .45)
        c2 = card.resize((int(cw * s), int(ch * s)), Image.LANCZOS)
        g.shadowed(im, c2, ((W - c2.width) // 2, 220 + (ch - c2.height) // 2), a=120)
        return im
    return draw

SEASON = [('Apr 12 \u00b7 Sydney', '200m 19.67 \u00b7 U20 world record', RED), ('Jun 10 \u00b7 Oslo', '200m 20.60 \u00b7 6th, DL debut', BLUE),
          ('Jun 16 \u00b7 Ostrava', '150m 14.96 \u00b7 3rd', BLUE), ('After that', 'Hamstring \u00b7 missed World U20s', GREY)]
OSLO = [('1', 'Letsile Tebogo (BOT)  19.84', AMBER), ('2', 'Sinesipho Dambile (RSA)  20.12', GREY), ('3', 'Jereem Richards (TTO)  20.50', GREY),
        ('6', 'Gout Gout (AUS)  20.60', RED)]
JOBS = {'bday': (2.9, 1920, bday),
        'season': (3.4, 1920, card_rows('Gout Gout \u00b7 2026', 'AUSTRALIA \u00b7 SPRINTS', SEASON, 'Source: World Athletics / Wikipedia', bx=330)),
        'oslo': (2.9, 1920, card_rows('Oslo Diamond League', 'MEN\u2019S 200M \u00b7 10 JUNE 2026 \u00b7 WIND +0.2', OSLO, 'Source: Bislett Games results', t_step=.35, t0=.25, bx=120, hi=3))}
if __name__ == '__main__':
    os.makedirs('gfx', exist_ok=True)
    for n in (sys.argv[1:] or JOBS): g.render(n, *JOBS[n])
