"""Writes plan.json (FUTURE style, editor/future.py) + work/gfx_durs.json for the Camryn Dailey 7.09 video.
Beat times are on the owner's ORIGINAL take (raw/main.mov), mapped onto the trimmed A-roll (work/timeline.json)."""
import json
T = json.load(open('work/timeline.json'))['timeline']
DUR = T[-1]['t1']
def M(x):
    for s in T:
        if s['a'] <= x <= s['b']: return round(x - s['a'] + s['t0'], 2)
    for s in T:
        if s['a'] - .5 <= x <= s['b'] + .5: return round(min(max(x, s['a']), s['b']) - s['a'] + s['t0'], 2)
    raise ValueError(x)
CLIP = 'work/up/clip_709_x2.mp4'    # owner's 720p clip, FSRCNN x2 from the original (1440x2560); bottom half only
RACE, PAIR, FACE, CLOSE = [0, 700, 1440, 1280], [0, 500, 1440, 1280], [0, 600, 1440, 1280], [0, 800, 1440, 1280]
G = lambda n: f'gfx/{n}.mp4'
shots = [
    dict(t=0.0, src=CLIP, ss=4.2, crop=RACE, trans='cut'),
    dict(t=M(6.7), src='raw/tg_graphic.jpg', crop=[0, 0, 1080, 960], trans='scan'),
    dict(t=M(10.5), src='raw/pr_finish.jpg', focus=[.5, .3], trans='pixel'),
    dict(t=M(15.4), src=G('prog'), nograde=True, trans='holo'),
    dict(t=M(20.8), src=CLIP, ss=14.0, crop=FACE, trans='scan'),
    dict(t=M(24.9), src=CLIP, ss=5.0, crop=RACE, trans='cut'),
    dict(t=M(26.6), src='raw/nb_finish.jpg', full=True, focus=[.45, .45], trans='pixel'),
    dict(t=M(33.0), src=G('me'), nograde=True, trans='holo'),
    dict(t=M(42.8), src=CLIP, ss=9.0, crop=PAIR, trans='scan'),
    dict(t=M(48.2), src='raw/pr_finish.jpg', focus=[.5, .55], trans='pixel'),
    dict(t=M(53.3), src=CLIP, ss=19.0, crop=CLOSE, trans='holo'),
    dict(t=M(57.6), src=G('u20'), nograde=True, trans='scan'),
    dict(t=M(65.6), src='raw/tg_graphic.jpg', crop=[0, 0, 1080, 960], trans='pixel'),
    dict(t=M(70.3), src=G('worlds'), nograde=True, trans='holo'),
    dict(t=M(75.6), src=G('pollbg'), nograde=True, trans='scan'),
]
durs = {}
for i, s in enumerate(shots):
    if s['src'].startswith('gfx/'):
        durs[s['src'][4:-4]] = round((shots[i + 1]['t'] if i + 1 < len(shots) else DUR) - s['t'] + .4, 2)
credits = [
    dict(t0=M(6.8), t1=M(10.4), text='GRAPHIC: TRACK GAZETTE'),
    dict(t0=M(65.7), t1=M(70.2), text='GRAPHIC: TRACK GAZETTE'),
]
stats = []   # the clip's own caption already states the 7.09 + record
emph = ['camryn', 'dailey.', 'ridiculous', '7.0', 'error', 'wind-', 'aided', 'really', 'power', '45', '20.7', '7.06', 'neck-and-neck',
        'freshman', '8th', 'insane', 'insane.', '6.9', 'julien', 'alfred', 'worlds', 'ninth', '14', 'under-20']
plan = dict(face='work/aroll.mov', words='work/words_final.json', duration=round(DUR, 2), emph=emph, shots=shots, top_over=[],
            stats=stats, credits=credits,
            poll=dict(t=M(75.6), question='SUB-7 BEFORE|SHE GRADUATES?', options=['YES', 'NO']),
            output='out/camryn_dailey_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1, ensure_ascii=False)
json.dump(durs, open('work/gfx_durs.json', 'w'))
print('dur', DUR, durs)
for s in shots: print(s['t'], s['src'], s.get('ss', ''))
