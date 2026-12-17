"""Writes plan.json for editor/future.py (Connor Burns defends Patrick Henner). Run from this folder.
A-roll = work/face_tight.mov (voice: one static +4.9 dB boost to -14 LUFS plus peak limiter, then tightened).
The owner's Instagram screenshots of minors' accounts are NOT shown; gfx/ev*.mp4 recreate only the text."""
import json
D = '../new-dec16b/'
B = lambda n: D + f'br/{n}'
G = lambda n: f'gfx/{n}.mp4'
WM, MW, LB = B('dm_worldxc2023_men_senior.mp4'), B('dm_ncaa_xc_preview_mw.mp4'), B('dm_ncaa_xc_2017_lobos.mp4')
VE, DH, SC = B('dm_instagram_logo_veuer.mp4'), B('dm_instagram_logo_deccan.mp4'), B('dm_social_media_scroll.mp4')
W2, W6 = B('wc_paris1500_final_02.jpg'), B('wc_paris1500_final_06.jpg')
USC, KES = D + 'raw/photo1.jpg', D + 'raw/photo3.jpg'
CB1, CB2 = 'raw/photo2.png', 'raw/photo3.jpg'          # Connor Burns (owner-supplied)
DHC = {'crop': [0, 0, 1920, 830]}
MWC = {'crop': [0, 150, 1920, 790]}
NG = {'nograde': True}
S = [  # (t, src, ss, extra)
    (0.0, CB1, 0, {'full': True, 'crop': [0, 250, 1206, 2144]}), (2.6, G('record'), 0, NG), (8.9, CB2, 0, {}),
    (11.6, SC, 2.0, {}), (12.2, G('article'), 0, NG), (18.1, G('henner'), 0, NG), (22.1, KES, 0, {}), (24.4, W6, 0, {}),
    (26.4, USC, 0, {}), (28.4, VE, 4.0, {}), (32.0, G('ev1'), 0, NG), (39.0, G('uga'), 0, NG), (45.0, CB1, 0, {'crop': [0, 250, 1206, 1800]}),
    (47.6, G('connor'), 0, NG), (56.4, MW, 35.0, MWC), (61.6, B('dm_worldxc2023_women_senior.mp4'), 20.0, {}), (65.8, SC, 6.0, {}), (69.6, DH, 41.0, DHC),
    (73.6, VE, 14.0, {}), (76.4, G('ev2'), 0, NG), (82.9, G('ev3'), 0, NG), (87.9, USC, 0, {}), (90.7, WM, 22.0, {}),
    (93.0, CB2, 0, {}),
]
TR = ['scan', 'holo', 'pixel', 'cut']
shots = []
for i, (t, src, ss, ex) in enumerate(S):
    d = dict(t=t, src=src, trans=TR[i % 4] if i else 'cut', **ex)
    if src.endswith('.mp4') and not src.startswith('gfx'): d['ss'] = ss
    shots.append(d)
CR = {B(k.split('/')[-1]): v for k, v in json.load(open(D + 'credits_map.json')).items() if k.startswith('br/')}
CR[USC] = 'PHOTO: USC ATHLETICS'
END = 97.9
credits = []
for i, s in enumerate(shots):
    if s['src'] in CR:
        t1 = shots[i + 1]['t'] if i + 1 < len(shots) else END
        credits.append(dict(t0=s['t'] + .1, t1=t1 - .1, text=CR[s['src']]))
stats = [dict(t=22.3, dur=2.0, value='JUNE 2021', label='HOBBS KESSLER TURNS PRO', sub='SIGNED WITH ADIDAS AS A HIGH SCHOOL SENIOR'),
         dict(t=24.5, dur=1.8, value='3:29.45', label='HOBBS KESSLER · 1500M PB', sub='5TH · PARIS 2024 OLYMPIC FINAL')]
emph = ['lex', 'young', 'connor', 'burns', 'georgia', 'times', 'minors', 'recruiting', '13', '12', '15', '2008', 'dancers', 'defend', 'crazy', 'cte']
plan = dict(face='work/face_tight.mov', words='work/words_final.json', duration=END, emph=emph, shots=shots, top_over=[],
            stats=stats, credits=credits, poll=dict(t=93.2, question='WAS CONNOR|WRONG?', options=['YES', 'NO']),
            output='out/burns_henner_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1, ensure_ascii=False)
print('plan.json:', len(shots), 'shots,', len(credits), 'credits')
