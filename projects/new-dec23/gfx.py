"""FUTURE-style cards for the Oregon / Nick Griggs / Koitatoi Kidali video.
Facts (see NOTES.md): Irish Times (Oct 18 2026) for Griggs; Marathon Handbook + The Stride Report (Dec 2026), quoting the
ADAK public register, for Kidali; LetsRun (Jul 2024) for Ingebrigtsen's 3:26.73.
Usage: python3 gfx.py [name ...] -> gfx/<name>.mp4  (split 1080x960, full 1080x1920)"""
import os, sys
import importlib.util
from PIL import Image, ImageDraw
_sp = importlib.util.spec_from_file_location('hgfx', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'houlihan', 'gfx.py'))
H_ = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H_)
F, ease, clamp, text, glow_text, fit, fade = H_.F, H_.ease, H_.clamp, H_.text, H_.glow_text, H_.fit, H_.fade
CY, WH, RED, GOLD, GREY, GREEN = H_.CY, H_.WH, H_.RED, H_.GOLD, H_.GREY, H_.GREEN
render, rowcard = H_.render, H_.rowcard
W = 1080

def head(im, d, t, y, kicker, title, size=54):
    u = ease(t / .5)
    text(d, (70, y), kicker, F('mono', 26), fill=fade(CY, u))
    glow_text(im, (70 + int(-40 * (1 - u)), y + 36), title, fit(title, 'orb', size, W - 140), WH, r=10)
    d.line([(70, y + 116), (70 + int((W - 140) * ease(t / .8)), y + 116)], fill=CY, width=2)

def gap(im, d, t):          # split: 1500 m PBs
    H = 960
    head(im, d, t, 80, '1500 M PERSONAL BESTS', 'THE GAP')
    rows = [(.5, 'JAKOB INGEBRIGTSEN', 206.73, '3:26.73', GOLD), (1.3, 'NICK GRIGGS', 215.04, '3:35.04', WH)]
    for i, (t0, who, sec, lab, col) in enumerate(rows):
        v = ease((t - t0) / .7)
        if v <= 0: continue
        y = 270 + i * 190
        text(d, (70, y), who, F('mono', 30), fill=fade(GREY, min(1, v * 2)))
        L = int((W - 420) * (sec - 180) / 40 * v)
        d.rounded_rectangle([70, y + 48, 70 + max(L, 8), y + 118], 10, fill=fade(col, .85))
        glow_text(im, (70 + L + 24, y + 50), lab, F('blk', 60), fade(col, min(1, v * 1.5)), r=8)
    v = ease((t - 2.4) / .4)
    if v > 0: glow_text(im, (W // 2, 740), '8.31 SECONDS APART', fit('8.31 SECONDS APART', 'blk', 64, W - 140), fade(RED, v), anchor='mm', r=10)
    text(d, (W - 70, H - 64), 'SOURCE: WORLD ATHLETICS · IRISH TIMES', F('mono', 20), fill=GREY, anchor='ra')

def pb(im, d, t):           # split: Kidali 800 PB counter
    H = 960
    head(im, d, t, 80, 'KOITATOI KIDALI · KENYA', '800 M PERSONAL BEST')
    u = clamp((t - .3) / 1.3); val = 60 + 42.66 * ease(u)
    m, s = divmod(val, 60)
    glow_text(im, (W // 2, 420), f'{int(m)}:{s:05.2f}', F('blk', 210), GOLD if u >= 1 else WH, anchor='mm', r=16)
    v = ease((t - 1.7) / .4)
    if v > 0:
        text(d, (W // 2, 590), 'KENYAN OLYMPIC TRIALS · NAIROBI · JUNE 2024', fit('KENYAN OLYMPIC TRIALS · NAIROBI · JUNE 2024', 'mono', 32, W - 140), fill=fade(WH, v), anchor='mm')
        text(d, (W // 2, 650), 'THEN: PARIS 2024 OLYMPICS → OREGON, FALL 2024', fit('THEN: PARIS 2024 OLYMPICS → OREGON, FALL 2024', 'mono', 30, W - 140), fill=fade(GREY, v), anchor='mm')
    text(d, (W - 70, H - 64), 'SOURCE: MARATHON HANDBOOK · THE STRIDE REPORT', F('mono', 20), fill=GREY, anchor='ra')

def adak(im, d, t):         # full-screen register card
    H = 1920
    head(im, d, t, 300, 'ANTI-DOPING AGENCY OF KENYA · PUBLIC REGISTER', 'SANCTIONED', 70)
    rows = [(.4, 'ATHLETE', 'KOITATOI KIDALI', WH), (1.0, 'VIOLATION', 'S1.1 ANABOLIC STEROID', RED),
            (1.6, 'INELIGIBLE', 'APR 24, 2025 → APR 23, 2029', GOLD)]
    for i, (t0, a, b, c) in enumerate(rows):
        v = ease((t - t0) / .4)
        if v <= 0: continue
        y = 490 + i * 190; x = 70 + int(60 * (1 - v))
        d.rounded_rectangle([x, y, x + W - 140, y + 168], 18, outline=fade(c, v), width=3, fill=(8, 14, 24))
        text(d, (x + 36, y + 24), a, F('mono', 30), fill=fade(GREY, v))
        glow_text(im, (x + 36, y + 68), b, fit(b, 'blk', 66, W - 220), fade(c, v), r=8)
    s = ease((t - 2.3) / .25)
    if s > 0:
        lay = Image.new('RGBA', (760, 230), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([10, 10, 750, 220], 18, outline=RED + (255,), width=10)
        ld.text((380, 115), '4-YEAR BAN', font=F('blk', 104), fill=RED + (255,), anchor='mm')
        sc = (1.5 - .5 * s) * .9; lay = lay.resize((int(760 * sc), int(230 * sc)), Image.LANCZOS).rotate(-6, expand=True, resample=Image.BICUBIC)
        a = lay.split()[3].point(lambda x: int(x * s)); im.paste(lay, ((W - lay.width) // 2, 1200 - lay.height // 2), a)
    text(d, (W - 70, H - 90), 'VIA MARATHON HANDBOOK · THE STRIDE REPORT', F('mono', 22), fill=GREY, anchor='ra')

def window(im, d, t):       # split: Oregon races inside the ban dates
    H = 960
    head(im, d, t, 70, 'HIS OREGON RACES, SPRING 2025', 'INSIDE THE BAN DATES', 50)
    rows = [(.4, 'APR 24, 2025', 'BAN PERIOD STARTS', RED),
            (1.2, 'PENN RELAYS · 4x800', 'SCHOOL RECORD 7:14.10', WH),
            (2.0, 'NCAA 800 M FINAL · HAYWARD FIELD', '9TH · 1:52.10', GOLD)]
    for i, (t0, a, b, c) in enumerate(rows):
        v = ease((t - t0) / .4)
        if v <= 0: continue
        y = 225 + i * 150; x = 110 + int(50 * (1 - v))
        d.ellipse([70, y + 30, 90, y + 50], fill=fade(c, v))
        if i: d.line([(80, y - 95), (80, y + 30)], fill=fade(CY, v), width=2)
        text(d, (x, y), a, fit(a, 'mono', 28, W - 180), fill=fade(GREY, v))
        glow_text(im, (x, y + 38), b, fit(b, 'blk', 58, W - 180), fade(c, v), r=8)
    v = ease((t - 3.0) / .4)
    if v > 0: text(d, (70, 715), 'ADAK DOES NOT SAY WHEN HE WAS TOLD OF THE BAN', fit('ADAK DOES NOT SAY WHEN HE WAS TOLD OF THE BAN', 'mono', 28, W - 140), fill=fade(WH, v))
    text(d, (W - 70, H - 64), 'SOURCE: MARATHON HANDBOOK · THE STRIDE REPORT', F('mono', 20), fill=GREY, anchor='ra')

SRC_IT = 'SOURCE: THE IRISH TIMES, OCT 18 2026'
JOBS = {
    'griggs': lambda: rowcard('griggs', 5.0, 960, 'NICK GRIGGS · IRELAND · PUMA PRO SINCE 2022', 'IRISH U23 RECORDS',
                              [(.4, '1500 M', '3:35.04', WH), (1.1, '3000 M', '7:32.79', WH), (1.8, '5000 M', '13:05.75', GOLD)], SRC_IT),
    'gap': lambda: render('gap', 5.5, 960, gap),
    'clock': lambda: rowcard('clock', 4.4, 960, 'NEW NCAA ELIGIBILITY RULE', 'THE 5-YEAR CLOCK',
                             [(.4, 'STARTS WHEN YOU FIRST ENROLL IN COLLEGE', '5 YEARS TO COMPETE', WH),
                              (1.3, 'GRIGGS AT OREGON', '3 YEARS LEFT', GOLD),
                              (2.2, 'THAT TAKES HIM THROUGH', 'LA 2028 OLYMPICS', CY)], SRC_IT),
    'pb': lambda: render('pb', 4.0, 960, pb),
    'adak': lambda: render('adak', 4.3, 1920, adak),
    'window': lambda: render('window', 6.2, 960, window),
}
if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS): JOBS[n]()
