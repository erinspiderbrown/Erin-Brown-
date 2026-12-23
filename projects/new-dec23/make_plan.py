"""Writes plan.json for editor/phone.py: Oregon / Nick Griggs / Koitatoi Kidali (Dec 23, 2026).
A-roll = work/face.mov: owner's 4K take cropped + downscaled to 1080x960, nothing else; voice untouched except a static
-1.4 dB trim (the take peaked at +0.8 dBFS; -11.8 LUFS before, -13.2 after: louder than -14, so no gain/limiter).
B-roll: owner's photos (br/own, 1206 px+ short side, used as-is), Sportsfile photo of Griggs (5000x3127), TSR graphic, gfx cards."""
import json
G = lambda n: f'gfx2/{n}.mp4'
NG = {'nograde': True}
O = lambda n: f'br/own/{n}.jpg'
S = [
    (0.0,  O('kidali_ineligible'), {'focus': [.5, .45]}),
    (3.4,  O('griggs_signed'), {'focus': [.5, .32]}),
    (7.0,  O('griggs_allam'), {'focus': [.5, .3]}),
    (10.5, G('notes'), NG),
    (15.5, O('griggs_sportsfile'), {'full': True, 'focus': [.19, .5]}),
    (21.5, G('race'), NG),
    (27.0, G('widget'), NG),
    (31.4, O('kidali_signed'), {'focus': [.5, .4]}),
    (36.5, G('stopwatch'), NG),
    (40.5, O('kidali_igpost'), {'focus': [.5, .62]}),
    (44.0, O('kidali_bu'), {'focus': [.6, .33]}),
    (48.5, G('printout'), {'full': True, **NG}),
    (52.8, G('calendar'), NG),
    (59.0, O('kidali_run'), {'focus': [.45, .5]}),
    (63.0, O('kidali_bu'), {'focus': [.6, .62]}),
    (67.5, O('kidali_coach'), {'focus': [.55, .5]}),
    (72.0, O('kidali_ineligible'), {'focus': [.35, .3]}),
    (76.4, O('kidali_igpost'), {'focus': [.5, .85]}),
    (80.9, O('kidali_run'), {'focus': [.75, .5]}),
]
TR = ['cut']
shots = []
for i, (t, src, ex) in enumerate(S):
    d = dict(t=t, src=src, trans='cut', **ex)
    if src.endswith('.mp4'): d['ss'] = 0
    shots.append(d)
END = 83.5
CRED = {'kidali_signed': 'PHOTO: OREGON TRACK & FIELD', 'griggs_allam': 'PHOTO: OREGON XC', 'griggs_signed': 'GRAPHIC: THE STRIDE REPORT',
        'griggs_sportsfile': 'PHOTO: SAM BARNES / SPORTSFILE', 'tsr_kidali': 'GRAPHIC: THE STRIDE REPORT', 'kidali_igpost': 'INSTAGRAM: @OREGONTF'}
credits = []
for i, s in enumerate(shots):
    nxt = shots[i + 1]['t'] if i + 1 < len(shots) else END
    for k, txt in CRED.items():
        if k in s['src']: credits.append(dict(t0=s['t'] + .1, t1=nxt - .1, text=txt))
emph = ['oregon', 'griggs', 'puma', 'ingebrigtsen', 'kerr', 'kenyan', 'olympian', '1:42', 'suspended', 'kenya', 'drug', 'ncaa', 'loopholes']
plan = dict(face='work/face.mov', words='work/words.json', duration=END, emph=emph, shots=shots, top_over=[], stats=[],
            credits=credits, poll=dict(t=81.0, question='SHOULD HIS NCAA|RACES COUNT?', options=['YES', 'NO']),
            output='out/oregon_phone.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1, ensure_ascii=False)
print('plan.json:', len(shots), 'shots,', len(credits), 'credits')
