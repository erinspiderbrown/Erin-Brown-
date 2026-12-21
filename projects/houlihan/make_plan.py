"""Writes plan.json for editor/future.py: Seth Clevenger / Shelby Houlihan.
A-roll = work/face.mov: owner's 4K take cropped + downscaled to 1080x960 (no other processing); voice untouched except a
static -0.5 dB trim (take peaked at 0.0 dBFS; -11.5 LUFS, louder than -14, so no gain/limiter).
B-roll: USADA Final Award pages (gfx/doc*), Rowan Athletics photos, AP photo, FloTrack footage via Dailymotion."""
import json
G = lambda n: f'gfx/{n}.mp4'
NG = {'nograde': True}
FL = {'full': True, **NG}
INT, XC = 'br/dm_x656cdw.mp4', 'br/dm_x656bht.mp4'       # FloTrack: Houlihan USATF 5K interview (1080p), Roy Griak XC 2014 (720p)
S = [
    (0.0,  G('casefile'), 0, FL),
    (6.3,  'br/cand/rowan_ClevengerMOP2026Indoor.png', 0, {'focus': [.68, .45]}),
    (11.5, G('neg'), 0, NG),
    (15.9, G('doc105'), 0, FL),
    (21.2, INT, 8.0, {}),
    (27.8, G('shelby'), 0, NG),
    (33.8, G('flanagan'), 0, NG),
    (38.4, G('centro'), 0, NG),
    (43.4, XC, 41.0, {}),
    (47.0, INT, 120.0, {}),
    (50.3, G('doc61'), 0, NG),
    (56.0, G('doc80'), 0, FL),
    (64.9, G('doc114'), 0, NG),
    (69.8, G('calls'), 0, NG),
    (73.7, 'br/cand/rowan_MTF012326.jpg', 0, {'focus': [.55, .4]}),
    (77.8, G('ruling'), 0, FL),
    (82.1, 'br/cand/rowan_MTF031326_OFnWC.jpg', 0, {'focus': [.25, .4]}),
    (86.6, 'br/cand/nbc.jpg', 0, {'focus': [.45, .45]}),
]
TR = ['scan', 'holo', 'pixel', 'cut']
shots = []
for i, (t, src, ss, ex) in enumerate(S):
    d = dict(t=t, src=src, trans=TR[i % 4] if i else 'cut', **ex)
    if src.endswith('.mp4'): d['ss'] = ss
    shots.append(d)
END = 90.9
CRED = {'rowan': 'PHOTO: ROWAN ATHLETICS', INT: 'VIDEO: FLOTRACK', XC: 'VIDEO: FLOTRACK', 'nbc': 'PHOTO: AP'}
credits = []
for i, s in enumerate(shots):
    nxt = shots[i + 1]['t'] if i + 1 < len(shots) else END
    for k, txt in CRED.items():
        if k in s['src']: credits.append(dict(t0=s['t'] + .1, t1=nxt - .1, text=txt))
emph = ['clevenger', 'innocent', 'blood', 'tests', 'houlihan', 'nandrolone', 'steroids', 'citius', 'mag', 'flotrack', 'epo',
        'usada', 'kipyego', 'devan', 'four']
plan = dict(face='work/face.mov', words='work/words.json', duration=END, emph=emph, shots=shots, top_over=[], stats=[],
            credits=credits, poll=dict(t=86.8, question='IS SETH|INNOCENT?', options=['YES', 'NO']),
            output='out/clevenger_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1, ensure_ascii=False)
print('plan.json:', len(shots), 'shots,', len(credits), 'credits')
