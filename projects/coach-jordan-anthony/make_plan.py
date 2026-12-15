"""Writes plan.json (FUTURE style, editor/future.py) + work/gfx_durs.json for the coach / Jordan Anthony follow-up.
Beat times are given on the owner's ORIGINAL take (raw/main.mov) and mapped onto the A-roll timeline (work/timeline.json)."""
import json
T = json.load(open('work/timeline.json'))['timeline']
DUR = T[-1]['t1']
def M(x):
    for s in T:
        if s['kind'] == 'face' and s['a'] <= x <= s['b']: return round(x - s['a'] + s['t0'], 2)
    for s in T:
        if s['kind'] == 'face' and s['src'] == 'raw/main.mov' and s['a'] - .3 <= x <= s['b'] + .05:
            return round(min(max(x, s['a']), s['b']) - s['a'] + s['t0'], 2)
    raise ValueError(x)
INS = {s['src']: s for s in T if s['kind'] != 'face'}
LE = 'br/dm_xa2txv8.mp4'     # L'Equipe photo slideshow, Torun 2026 (1920x1080); crops avoid its logo + French caption
FLAG, MOUTH, SIDE, OVER = [600, 0, 720, 640], [880, 120, 720, 640], [600, 130, 720, 640], [560, 130, 720, 640]
BRO = 'br/dm_x6qtb1v.mp4'    # HYPEBEAST Bromell feature
COACH = 'work/up/coach_top.mp4'   # the coach clip, FSRCNN-upscaled from the original 720p (bottom half only)
G = lambda n: f'gfx/{n}.mp4'
old = INS['raw/old_jj.mp4']
shots = [
    dict(t=0.0, src='work/wizard.mp4', nograde=True, trans='cut'),
    dict(t=INS['raw/dec12.mp4']['t0'], src=LE, ss=4.5, crop=FLAG, trans='cut'),
    dict(t=INS['raw/nov19.mov']['t0'], src=COACH, ss=8.7, trans='cut'),
    dict(t=M(5.2), src=LE, ss=23.0, crop=OVER, trans='scan'),
    dict(t=M(9.9), src=COACH, ss=0.0, trans='pixel'),
    dict(t=M(27.2), src=G('ja2026'), nograde=True, trans='holo'),
    dict(t=M(31.9), src=LE, ss=17.0, crop=SIDE, trans='scan'),
    dict(t=M(38.8), src=G('sixfour'), nograde=True, trans='pixel'),
    dict(t=M(44.0), src=COACH, ss=8.6, trans='holo'),
    dict(t=M(53.3), src=LE, ss=12.8, crop=MOUTH, trans='scan'),
    dict(t=old['t0'], src='raw/old_jj.mp4', ss=old['a'], full=True, nograde=True, trans='cut', sfx=False),
    dict(t=old['t1'], src=G('milesplit'), nograde=True, trans='cut'),
    dict(t=M(67.8), src=LE, ss=25.5, crop=OVER, trans='pixel'),
    dict(t=M(74.6), src=G('h2h'), nograde=True, trans='holo'),
    dict(t=M(78.7), src=G('usatf'), nograde=True, trans='scan'),
    dict(t=M(83.6), src=G('tyson'), nograde=True, trans='pixel'),
    dict(t=M(89.1), src=BRO, ss=82.6, bcrop=[220, 40, 720, 640], trans='holo'),
    dict(t=M(93.7), src=LE, ss=1.2, crop=FLAG, trans='scan'),
    dict(t=M(99.0), src=LE, ss=17.5, crop=SIDE, trans='pixel'),
    dict(t=M(103.6), src=G('matchup'), nograde=True, trans='holo'),
    dict(t=round(M(107.5), 2), src=G('pollbg'), nograde=True, trans='scan'),
]
top_over = []   # coach + meme already fill the top half of the A-roll
durs = {}
for i, s in enumerate(shots):
    if s['src'].startswith('gfx/'):
        durs[s['src'][4:-4]] = round((shots[i + 1]['t'] if i + 1 < len(shots) else DUR) - s['t'] + .4, 2)
credits = [
    dict(t0=shots[1]['t'], t1=shots[2]['t'], text="PHOTO: L'ÉQUIPE"),
    dict(t0=old['t0'] + .1, t1=old['t1'], text='FROM MY LAST VIDEO'),
    dict(t0=M(5.3), t1=M(9.8), text="PHOTO: L'ÉQUIPE"),
    dict(t0=M(32.0), t1=M(38.7), text="PHOTO: L'ÉQUIPE"),
    dict(t0=M(53.4), t1=old['t0'], text="PHOTO: L'ÉQUIPE"),
    dict(t0=M(67.9), t1=M(74.5), text="PHOTO: L'ÉQUIPE"),
    dict(t0=M(89.2), t1=M(93.6), text='VIDEO: HYPEBEAST'),
    dict(t0=M(93.8), t1=M(103.5), text="PHOTOS: L'ÉQUIPE"),
]
emph = ['jordan', 'anthony', 'netanyahu', 'joke', 'lie', 'champion', '6.9,', '6.9', '6.8', '6.8.', '6.4', '6.5.', '6.43.', '6.7,',
        'bromell', 'noah', 'arkansas', 'trembling', 'boots.', 'lost', 'bottom', 'line.', 'nonsense', 'previous']
plan = dict(face='work/aroll.mov', words='work/words_final.json', duration=round(DUR, 2), emph=emph, shots=shots, top_over=top_over,
            stats=[], credits=credits, nocap=[[old['t0'] - .02, old['t1']]],
            poll=dict(t=round(M(107.5), 2), question='WHO WINS|THE 60?', options=['JORDAN ANTHONY', 'J JOHNSON JR']),
            output='out/coach_jordan_anthony_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1, ensure_ascii=False)
json.dump(durs, open('work/gfx_durs.json', 'w'))
print('plan.json:', len(shots), 'shots; dur', DUR); print(durs)
for s in shots: print(s['t'], s['src'], s.get('ss', ''))
