"""BV title cards (minors' names) at 3-11, 51-66, 99-113, 153-176 s: never use those ranges.
Writes plan.json for editor/future.py (Norbuck Park porta-potty story). Run from this folder.
A-roll = work/aroll.mov: tightened take (0-378.93) + the owner's guest clip (378.93-397.3) in the top slot."""
import json
B = lambda n: f'br/{n}'
P = lambda i: f'raw/photo{i}.jpg'
G = lambda n: f'gfx/{n}.mp4'
ST, WB, DN, PR = B('dm_porta_tips_storm_man_inside.mp4'), B('dm_porta_wind_blows_over.mp4'), B('dm_porta_flying_denver_park.mp4'), B('dm_portaloo_row_festival.mp4')
DS, IP, BV, BA = B('dm_porta_doorstop.mp4'), B('dm_iphone5_unboxing_mashable.mp4'), B('dm_xc_hs_meet_bluevalley.mp4'), B('dm_xc_world_bathurst_4k.mp4')
FL, DEL, NB = B('dm_xc_footlocker2016_boys.mp4'), B('dm_xc_hs_del_finals.mp4'), B('photo_norbuck_greenhill_relay_2021.jpg')
S = [  # (t, src, ss, extra)
    (0.0, ST, 0.0, {}), (3.5, WB, 3.0, {}), (8.3, P(6), 0, {}), (11.8, P(1), 0, {}), (15.9, BV, 115.0, {}),
    (20.7, P(2), 0, {}), (24.6, P(4), 0, {}), (28.4, P(5), 0, {}), (33.2, P(7), 0, {}),
    (37.3, G('norbuck'), 0, {'nograde': True}), (46.0, BA, 37.0, {'full': True}), (55.9, BV, 130.0, {}),
    (61.9, FL, 458.0, {}), (65.2, BA, 52.0, {'full': True}), (71.6, PR, 0.0, {}), (79.8, BA, 18.0, {}),
    (83.5, G('meet'), 0, {'nograde': True}), (92.9, NB, 0, {}), (97.4, BA, 24.0, {}), (104.4, PR, 4.0, {}),
    (111.7, PR, 6.5, {}), (118.6, PR, 9.5, {}), (124.0, PR, 13.0, {}), (131.1, BV, 185.0, {}),
    (137.4, IP, 58.0, {}), (144.7, IP, 64.0, {}), (151.9, WB, 0.0, {}), (160.7, DN, 7.0, {}),
    (164.8, P(4), 0, {}), (171.7, PR, 5.0, {}), (175.5, ST, 0.0, {}), (184.5, DN, 19.0, {}),
    (189.7, P(6), 0, {}), (193.6, DS, 23.5, {}), (201.9, PR, 15.0, {}), (210.8, P(5), 0, {}),
    (218.3, P(7), 0, {}), (225.5, BV, 140.0, {}), (233.6, PR, 18.0, {}), (239.6, WB, 4.5, {}),
    (244.7, ST, 6.0, {}), (253.2, DN, 2.5, {}), (263.7, ST, 9.5, {}), (269.0, DN, 9.0, {}),
    (275.0, BV, 180.0, {}), (280.8, P(2), 0, {}), (289.4, BV, 205.0, {}), (296.2, PR, 2.0, {}),
    (303.7, PR, 4.5, {}), (307.7, ST, 11.2, {}), (311.0, DN, 30.0, {}), (317.1, BV, 30.0, {}), (322.3, BV, 80.0, {}),
    (332.2, P(1), 0, {}), (339.7, P(6), 0, {}), (345.3, P(4), 0, {}), (351.7, P(5), 0, {}),
    (359.3, PR, 3.0, {}), (366.1, BV, 70.0, {}), (373.0, P(7), 0, {}),
    (378.93, WB, 3.5, {}), (385.0, DN, 9.5, {}), (391.0, ST, 0.5, {}),
]
TR = ['scan', 'holo', 'pixel', 'cut']
shots = []
for i, (t, src, ss, ex) in enumerate(S):
    d = dict(t=t, src=src, trans=TR[i % 4] if i else 'cut', **ex)
    if src.endswith('.mp4') and not src.startswith('gfx'): d['ss'] = ss
    shots.append(d)
CR = {ST: 'VIDEO: VIRALHOG', WB: 'VIDEO: JUKIN MEDIA', DN: 'VIDEO: INSIDE EDITION', PR: 'VIDEO: THE NEWS, PORTSMOUTH',
      DS: 'VIDEO: VIRALHOG', IP: 'VIDEO: MASHABLE', BV: 'VIDEO: BV TIGER NEWS', BA: 'VIDEO: WESTERN ADVOCATE / ACM',
      FL: 'VIDEO: FLOTRACK', DEL: 'VIDEO: NBC PALM SPRINGS', NB: 'PHOTO: PEOPLE NEWSPAPERS (NORBUCK PARK)'}
credits = []
for i, s in enumerate(shots):
    if s['src'] in CR:
        t1 = shots[i + 1]['t'] if i + 1 < len(shots) else 397.3
        credits.append(dict(t0=s['t'] + .1, t1=t1 - .1, text=CR[s['src']]))
emph = ['flipped', 'porta', 'potty', 'norbuck', 'hill', 'monstrous', 'southlake', 'carroll', 'desoto', 'iphone', 'hurricane',
        'earthquake', 'tilt', 'crashed', 'splashed', 'roosevelt', 'statement', 'camera', 'phone', 'shoot', 'example']
plan = dict(face='work/aroll.mov', words='work/words_final.json', duration=397.3, emph=emph, shots=shots, top_over=[],
            stats=[], credits=credits, poll=dict(t=391.0, question='WHAT WOULD|YOU DO?', options=['FIGHT', 'WALK AWAY']),
            output='out/norbuck_porta_potty_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1, ensure_ascii=False)
print('plan.json:', len(shots), 'shots,', len(credits), 'credits')
