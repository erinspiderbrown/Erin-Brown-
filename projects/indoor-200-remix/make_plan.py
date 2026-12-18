"""Writes plan.json for editor/future.py: "How to Run the Indoor 200" (remix of the Break-21 video).
A-roll = work/face.mov: top 935 rows of the posted Break-21 export (exports/break21_200_tiktok.mp4) + 25-row mirror pad,
no scaling; its voice track passes through untouched (-13.2 LUFS). The old full-screen spans (no face in the top half)
are covered by new full-screen shots. B-roll: owner's indoor clips/photos (Dropbox /Indoor 200) + Sun Belt indoor 200 heats."""
import json
MV, MD = 'br/dm_x5n00mv.mp4', 'br/dm_x5n00md.mp4'      # Sun Belt Indoor Champs men's / women's 200 m (1280x720)
CR = {'crop': [0, 0, 1280, 615]}                         # drop the timing bar / lower third
G = lambda n: f'gfx/{n}.mp4'
NG, NS = {'nograde': True}, {'sfx': False}               # NS where the old export already has a whoosh baked into the voice track
S = [
    (0.0,    'raw/mar03.mov', 2.2, {'full': True}),
    (5.25,   'raw/p2.jpg', 0, {'focus': [.5, .55], **NS}),
    (10.1,   MV, 16.0, CR), (15.5, MD, 12.0, CR),
    (20.34,  G('lap'), 0, NG), (25.0, G('four'), 0, NG),
    (33.0,   'raw/mar02.mov', 0.5, {}),
    (36.15,  G('twolaps'), 0, {'full': True, **NG, **NS}),
    (41.65,  MV, 58.0, {**CR, **NS}), (47.0, 'raw/p3.jpg', 0, {'focus': [.5, .3]}), (52.1, MD, 92.0, CR), (57.2, MV, 26.0, CR),
    (63.2,   G('model'), 0, {'full': True, **NG, **NS}),
    (66.4,   G('outin'), 0, {**NG, **NS}),
    (72.75,  'raw/p1.jpg', 0, {'focus': [.45, .5]}),
    (76.6,   G('drive'), 0, NG), (85.4, MV, 66.0, CR), (89.4, G('reacc'), 0, NG),
    (102.3,  MD, 20.0, CR), (105.0, G('marks'), 0, NG), (108.3, G('home'), 0, NG),
    (112.6,  MD, 97.0, CR), (117.8, 'raw/mar02.mov', 3.6, {}),
    (119.45, G('blast'), 0, {'full': True, **NG, **NS}),
    (124.85, 'raw/p2.jpg', 0, {'focus': [.5, .3], **NS}),
]
TR = ['scan', 'holo', 'pixel', 'cut']
shots = []
for i, (t, src, ss, ex) in enumerate(S):
    d = dict(t=t, src=src, trans=TR[i % 4] if i else 'cut', **ex)
    if not src.endswith('.jpg'): d['ss'] = ss
    shots.append(d)
END = 128.96
credits = []
for i, s in enumerate(shots):
    if s['src'] in (MV, MD):
        credits.append(dict(t0=s['t'] + .1, t1=shots[i + 1]['t'] - .1, text='VIDEO: SUN BELT SPORTS · INDOOR CHAMPS 200 M'))
stats = [dict(t=1.2, dur=3.4, value='20.68', label='ERIN BROWN · INDOOR 200 PB', sub='ALBUQUERQUE · FEB 14, 2025')]
emph = ['21', 'sauce', 'strategy', 'modeling', 'execution', '400', 'chill', 'reaccelerate', 'home', '45', 'arms', 'frequency',
        '20-point', 'swimming', 'charlie', 'phases', 'muscle']
plan = dict(face='work/face.mov', words='work/words_old.json', duration=END, emph=emph, shots=shots, top_over=[],
            stats=stats, credits=credits, poll=dict(t=125.3, question="WHAT'S YOUR|INDOOR 200 PR?", options=['SUB 21', '21+']),
            output='out/indoor200_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1, ensure_ascii=False)
print('plan.json:', len(shots), 'shots,', len(credits), 'credits')
