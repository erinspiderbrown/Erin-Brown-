"""Bolt 9.27: writes plan.json for editor/rank.py. Real Bolt photos (Commons, broll/) + 3D track close-ups (3d/out/, grain added in 3d/graded/).
Photo slots name a preference list of file patterns; the first one on disk is used, so a photo Commons would not serve is swapped for another real Bolt photo.
usage: python3 make_plan.py"""
import json, os, re, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W = json.load(open('work/words_final.json')); TL = json.load(open('work/timeline_parts.json')); DUR = round(TL[-1]['t1'] + 1.7, 2)
B = 'broll/wc_'
CLAP, POINT, HOOD = B + 'Brussels_Memorial_Van_Damme_Usain_Bolt_14697330331.jpg', B + 'Brussels_Memorial_Van_Damme_Usain_Bolt_6175425405.jpg', B + 'Brussels_Memorial_Van_Damme_Usain_Bolt_7957059282.jpg'
ARR, POSE, MOS = B + 'Athletissima_2012_Usain_Bolt_arriv_e.jpg', B + 'Usain_Bolt_Lightning_pose.jpg', B + '2013_World_Championships_in_Athletics_August_10_by_Dmitry.jpg'
FLAG1, FLAG2, BIB = B + 'Flickr_Rega_Photography_Sainsbury_s_Anniversary_Games_1.jpg', B + 'Flickr_Rega_Photography_Sainsbury_s_Anniversary_Games_2.jpg', B + 'Flickr_Rega_Photography_Sainsbury_s_Anniversary_Games_3.jpg'
used = []
G = lambda n: f'3d/graded/{n}.mp4'
def P(t, f, z=None, focus=(.5, .35)):
    assert os.path.exists(f), f; used.append(f); return dict(t=t, src=f, focus=list(focus), **({'z': z} if z else {}))
shots = [
    P(0.0, CLAP, [1.0, 1.09], (.5, .3)), dict(t=2.4, src=G('s01_fly')),
    P(5.0, POSE, [1.0, 1.07], (.5, .4)), dict(t=7.5, src=G('s02_finish')),
    P(10.0, HOOD, [1.06, 1.0], (.55, .3)), dict(t=12.4, src=G('s03_curve')),
    P(15.9, ARR, [1.0, 1.08], (.5, .3)), P(19.6, POINT, [1.08, 1.0], (.5, .3)),
    dict(t=22.2, src=G('s04_curve')), dict(t=28.3, src=G('s05_straight')),
    P(33.0, BIB, [1.0, 1.06], (.5, .2)), P(35.3, MOS, [1.0, 1.08], (.55, .5)),
    dict(t=37.3, src=G('s06_start')), dict(t=40.9, src=G('s07_lanes')), dict(t=43.5, src=G('s08_curve')),
    P(47.6, ARR, [1.18, 1.1], (.45, .15)), P(50.0, FLAG1, [1.0, 1.06], (.5, .4)), P(52.3, POSE, [1.2, 1.1], (.6, .1)), P(54.4, CLAP, [1.15, 1.05], (.5, .25)),
    dict(t=57.6, src=G('s09_finish')), P(60.7, HOOD, [1.0, 1.1], (.45, .35)), P(63.3, POINT, [1.0, 1.08], (.4, .4)), P(65.5, FLAG2, [1.06, 1.0], (.5, .6)),
    dict(t=67.6, src=G('s10_wind')), P(70.2, MOS, [1.25, 1.12], (.52, .45)), dict(t=72.6, src=G('s11_straight')), dict(t=76.7, src=G('s12_finish')),
    P(80.1, CLAP, [1.0, 1.1], (.5, .35)), P(82.9, BIB, [1.15, 1.05], (.55, .15)), P(85.2, ARR, [1.0, 1.06], (.5, .35)),
]
def at(word, after=0):                               # start time of the first caption word matching, after a time
    return next(w['s'] for w in W if w['s'] >= after and w['w'].strip('.,?!').lower() == word.lower())
ST = lambda t, t1, v, l, y=330: dict(t=round(t, 2), dur=round(t1 - t, 2), value=v, label=l, y=y)   # top of frame, clear of faces; 1630 on the pointing shots
stats = [
    ST(at('9.27'), 4.95, '9.27', 'SECOND 100 · BERLIN 2009'),
    ST(at('9.58', 7), 10.0, '9.58', '100 M WORLD RECORD'),
    ST(at('19.19', 15), 19.55, '19.19', '200 M WORLD RECORD · AUG 20, 2009'),
    ST(at('9.58', 20), 22.15, '9.58', '100 M · AUG 16, 2009', 1630),
    ST(at('9.92'), 26.2, '9.92', 'FIRST 100 · OFF THE CURVE'),
    ST(at('9.27', 29), 33.0, '9.27', 'SECOND 100'),
    ST(at('9.58s'), at('19.16') - .05, '9.58 + 9.58', '2 × 100 M RECORD'),
    ST(at('19.16'), 57.55, '19.16', 'TWO 100 M RECORDS'),
    ST(at('19.19', 57), 60.65, '19.19', '200 M RECORD'),
    ST(at('three', 63), 65.45, '+0.03', '19.19 vs 19.16', 1630), ST(65.5, 67.55, '+0.03', '19.19 vs 19.16'),
    ST(at('4.32'), at('4.75') - .05, '4.32', 'FASTEST 50 · 50–100 M'),
    ST(at('4.75'), 77.7, '4.75', 'LAST 50 · 150–200 M'),
    ST(at('19.19', 79), 82.85, '19.19', 'WORLD RECORD SINCE 2009'),
]
lists = []   # no end card: the question is already in the captions
plan = dict(audio='work/audio_final.wav', words=W, duration=DUR, output='out/bolt_927.mp4', accent=[30, 70, 150], cap_y=1400, crf=16, caps=True, cap_size=86, font=dict(path=os.path.abspath('../../editor/assets/fonts/KumbhSans.ttf'), axes=[300, 850], axes_bold=[300, 700]), jobs=3, sfx_level=.09,
            shots=shots, stats=stats, lists=lists, credits=[])
json.dump(plan, open('plan.json', 'w'), indent=1)
print('duration', DUR, '| photos used:', len(set(used)))
