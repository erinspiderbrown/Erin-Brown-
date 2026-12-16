"""Writes plan.json for editor/future.py (Patrick Henner / UGA story). Run from this folder.
A-roll = work/face_final.mov (take with the unsourced LSU / A&M section cut out at the owner's request, then tightened)."""
import json
B = lambda n: f'br/{n}'
P = lambda i, e='jpg': f'raw/photo{i}.{e}'
G = lambda n: f'gfx/{n}.mp4'
WW, WM, MW, LB = B('dm_worldxc2023_women_senior.mp4'), B('dm_worldxc2023_men_senior.mp4'), B('dm_ncaa_xc_preview_mw.mp4'), B('dm_ncaa_xc_2017_lobos.mp4')
VE, DH, SC = B('dm_instagram_logo_veuer.mp4'), B('dm_instagram_logo_deccan.mp4'), B('dm_social_media_scroll.mp4')
W2, W5, W6 = B('wc_paris1500_final_02.jpg'), B('wc_paris1500_final_05.jpg'), B('wc_paris1500_final_06.jpg')
USC, ASU, KES, CAP, GTWN, UGAQ, POD = P(1), P(2, 'webp'), P(3), P(4, 'webp'), P(5, 'png'), P(6, 'png'), P(7)
DHC = {'crop': [0, 0, 1920, 830]}          # drop the burned-in caption band
MWC = {'crop': [0, 150, 1920, 790]}        # drop the race clock bug / lower thirds
S = [  # (t, src, ss, extra)
    (0.0, WW, 6.0, {'full': True}), (4.0, MW, 35.0, MWC), (8.0, USC, 0, {}), (11.7, G('career'), 0, {'nograde': True}),
    (21.7, UGAQ, 0, {}), (24.5, VE, 4.0, {}), (28.3, SC, 0.0, {'full': True}), (33.0, DH, 41.0, DHC), (37.5, VE, 12.0, {}),
    (42.0, SC, 5.0, {}), (46.5, DH, 45.5, DHC), (51.0, CAP, 0, {}), (55.5, VE, 20.0, {}), (60.5, MW, 50.0, MWC),
    (66.5, ASU, 0, {}), (72.5, DH, 48.0, DHC), (77.5, G('timeline'), 0, {'nograde': True}), (86.5, USC, 0, {}),
    (92.0, CAP, 0, {}), (99.5, KES, 0, {}), (104.2, W6, 0, {}), (108.6, W2, 0, {}), (112.0, POD, 0, {}),
    (116.5, LB, 13.0, {}), (120.2, G('uga'), 0, {'nograde': True}), (129.2, WM, 22.0, {'full': True}), (134.5, CAP, 0, {}),
    (138.5, GTWN, 0, {}), (143.0, MW, 70.0, MWC), (148.0, WW, 40.0, {'full': True}), (153.5, SC, 8.0, {}), (158.5, ASU, 0, {}),
    (163.5, DH, 42.0, DHC), (168.0, WM, 34.0, {}), (173.0, VE, 26.0, {}), (177.0, USC, 0, {}),
]
TR = ['scan', 'holo', 'pixel', 'cut']
shots = []
for i, (t, src, ss, ex) in enumerate(S):
    d = dict(t=t, src=src, trans=TR[i % 4] if i else 'cut', **ex)
    if src.endswith('.mp4') and not src.startswith('gfx'): d['ss'] = ss
    shots.append(d)
CR = json.load(open('credits_map.json'))
END = 181.85
credits = []
for i, s in enumerate(shots):
    if s['src'] in CR:
        t1 = shots[i + 1]['t'] if i + 1 < len(shots) else END
        credits.append(dict(t0=s['t'] + .1, t1=t1 - .1, text=CR[s['src']]))
stats = [dict(t=67.3, dur=4.6, value='9', label='SCREENSHOTS', sub='SENT TO UGA CAMPUS POLICE · THE ATHLETIC'),
         dict(t=104.4, dur=4.0, value='3:29.45', label='HOBBS KESSLER · 1500M PB', sub='5TH · PARIS 2024 OLYMPIC FINAL')]
emph = ['georgia', 'henner', 'kessler', 'instagram', 'screenshots', 'retire', 'quietly', 'underage', 'dm', 'ncaa', 'sec',
        '2022', '2023', '2025', 'georgetown', 'usc', 'madison', 'publicly', 'reason']
plan = dict(face='work/face_final.mov', words='work/words_final.json', duration=END, emph=emph, shots=shots, top_over=[],
            stats=stats, credits=credits, poll=dict(t=177.0, question='SHOULD SCHOOLS|GO PUBLIC?', options=['YES', 'NO']),
            output='out/henner_georgia_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1, ensure_ascii=False)
print('plan.json:', len(shots), 'shots,', len(credits), 'credits')
