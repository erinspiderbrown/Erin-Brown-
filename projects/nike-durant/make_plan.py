"""Writes plan.json (FUTURE style) + work/gfx_durs.json for the Nike / Kevin Durant video. Beat times are on the ORIGINAL take
(raw/main.mov), mapped onto the trimmed A-roll (work/timeline.json)."""
import json
T = json.load(open('work/timeline.json'))['timeline']
DUR = T[-1]['t1']
def M(x):
    for s in T:
        if s['a'] <= x <= s['b']: return round(x - s['a'] + s['t0'], 2)
    for s in T:
        if s['a'] - .5 <= x <= s['b'] + .5: return round(min(max(x, s['a']), s['b']) - s['a'] + s['t0'], 2)
    raise ValueError(x)
HY, BU = 'br/dm_x6qtb2y.mp4', 'br/dm_x148htd.mp4'      # HYPEBEAST KD/Nike feature (720p), Basket USA "KD in Paris for Nike" (1080p)
G = lambda n: f'gfx/{n}.mp4'
shots = [
    dict(t=0.0, src='raw/track_king.jpg', focus=[.55, .55], trans='cut'),
    dict(t=M(3.9), src='raw/track_nike.jpg', focus=[.5, .4], trans='scan'),
    dict(t=M(9.1), src=HY, ss=47.0, bcrop=[300, 0, 810, 720], trans='pixel'),
    dict(t=M(14.4), src=HY, ss=69.0, bcrop=[420, 0, 810, 720], trans='holo'),
    dict(t=M(19.0), src=HY, ss=78.1, bcrop=[150, 0, 810, 720], trans='scan'),
    dict(t=M(23.8), src=G('breaking'), full=True, nograde=True, trans='pixel'),
    dict(t=M(26.6), src=G('lifetime'), nograde=True, trans='holo'),
    dict(t=M(31.8), src=BU, ss=184.0, crop=[230, 0, 1215, 1080], trans='scan'),
    dict(t=M(35.6), src=G('shoes'), nograde=True, trans='pixel'),
    dict(t=M(40.1), src=G('scen1'), nograde=True, trans='holo'),
    dict(t=M(47.2), src=G('n_violate'), nograde=True, trans='scan'),
    dict(t=M(52.6), src=G('s_statement'), nograde=True, trans='pixel'),
    dict(t=M(57.8), src=G('scen2'), nograde=True, trans='holo'),
    dict(t=M(63.4), src=G('s_marketcap'), nograde=True, trans='scan'),
    dict(t=M(68.0), src=G('n_spiro'), nograde=True, trans='pixel'),
    dict(t=M(70.6), src=G('paths'), nograde=True, trans='holo'),
    dict(t=M(74.2), src=G('n_lebron'), nograde=True, trans='scan'),
    dict(t=M(77.2), src=G('s_felix'), nograde=True, trans='pixel'),
    dict(t=M(81.6), src='work/up/kd_rockets_x2.mp4', ss=1.0, crop=[0, 500, 1440, 1280], trans='holo'),
    dict(t=round(DUR - 3.2, 2), src=G('pollbg'), nograde=True, trans='scan'),
]
durs = {}
for i, s in enumerate(shots):
    if s['src'].startswith('gfx/'):
        durs[s['src'][4:-4]] = round((shots[i + 1]['t'] if i + 1 < len(shots) else DUR) - s['t'] + .4, 2)
nxt = lambda i: shots[i + 1]['t'] - .1
credits = [dict(t0=shots[i]['t'] + .1, t1=nxt(i), text=c) for i, c in [(2, 'VIDEO: HYPEBEAST'), (3, 'VIDEO: HYPEBEAST'), (4, 'VIDEO: HYPEBEAST'),
           (7, 'VIDEO: BASKET USA')]]
emph = ['stupid', 'endorsements', 'nike', 'kevin', 'durant', 'lifetime', 'hundreds', 'millions', 'youth', 'kids', 'money', 'bread',
        'lebron,', 'lebron', 'bread.', 'leverage', 'kd', 'nike.', 'dropped', 'dropping']
plan = dict(face='work/aroll.mov', words='work/words_final.json', duration=round(DUR, 2), emph=emph, shots=shots, top_over=[],
            stats=[], credits=credits, poll=dict(t=round(DUR - 3.2, 2), question='KD OR LEBRON:|WHO GOT IT RIGHT?', options=['KD', 'LEBRON']),
            output='out/nike_durant_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1, ensure_ascii=False)
json.dump(durs, open('work/gfx_durs.json', 'w'))
print('dur', DUR, durs)
