"""plan.json for editor/future.py: top = work/top.mov (build_top.py), bottom = race footage (720p stays in the split, fit-to-slot only),
full-screen Seedance moments from tl.FULL (1080x1920 native, nograde), credits, end poll.  usage: python3 make_plan.py"""
import json
from tl import T, at, st, en, DUR, K, FULL
F = dict
B = 'broll/'
M, WN, TK = B + 'dm_xawvrxu.mp4', B + 'dm_xawvry6.mp4', B + 'dm_x9qs5sg.mp4'        # Eugene 2026 men's / women's 400 final; Tokyo 2025 women's 400 final
KB, AT, HL = B + 'vid_400m_final_tokyo2025_kebinatshipi.mp4', B + 'vid_mj_400m_atlanta1996_final_4349.mp4', B + 'dm_x93odvc.mp4'
X8, HS, WV = B + 'dm_x8ngul1.mp4', B + 'dm_x2jz9aj.mp4', B + 'img_vanniekerk_brussels2015_vertical.jpg'
CR = [110, 50, 1060, 670]   # Ceylon uploads: logo (top-right) and start-list panel (left) cropped off
CROP = {M: CR, WN: CR, TK: CR, KB: [0, 120, 1280, 600], HL: [0, 0, 1280, 720], HS: [0, 60, 1440, 1020]}
def sh(t, src, ss=0, trans='cut', **k):
    d = F(t=t, src=src, ss=ss, trans=trans, **k)
    if src in CROP and 'crop' not in k and not k.get('full'): d['crop'] = CROP[src]
    return d
fe = lambda i: FULL[i][1]
S = [
    sh(fe(1), M, 200.0, 'holo'),
    sh(T('1c') - .1, WN, 198.0, 'scan'),
    sh(at('inside', 17) - .2, TK, 166.0, 'pixel'),
    sh(at('research', 21) - .3, M, 216.0),
    sh(fe(2), KB, 71.0, 'holo'),
    sh(st('fuel'), TK, 152.0, 'scan'),
    sh(T('2c') - .1, WN, 130.0, 'pixel'),
    sh(T('3a') - .1, M, 176.0, 'holo'),
    sh(T('3b') - .1, AT, 40.0, 'scan'),
    sh(at('flying', 62) - .3, AT, 50.0),
    sh(T('3c') - .1, KB, 80.0, 'pixel'),
    sh(70.0, WN, 176.0),
    sh(T('3d') - .1, TK, 190.0, 'holo'),
    sh(79.0, M, 184.0),
    sh(fe(4), KB, 92.0, 'scan'),
    sh(T('4a') - .1, WN, 184.0, 'pixel'),
    sh(T('4b') - .1, TK, 196.0, 'holo'),
    sh(102.5, M, 194.0),
    sh(fe(5), WN, 200.0, 'scan'),
    sh(T('4d') - .1, KB, 104.0, 'pixel'),
    sh(121.0, TK, 204.0),
    sh(T('5b') - .1, AT, 30.0, 'holo'),
    sh(133.5, AT, 54.0),
    sh(136.6, AT, 62.0),
    sh(T('5c') - .1, WV, 0, 'scan', focus=[.5, .2]),
    sh(T('5c2') - .1, M, 192.0, 'pixel'),
    sh(T('5d') - .1, WV, 0, 'holo', focus=[.5, .55]),
    sh(at('Everybody', 155) - .2, WN, 188.0),
    sh(fe(7), TK, 200.0, 'scan'),
    sh(T('5f') - .1, M, 200.0, 'pixel'),
    sh(175.5, KB, 108.0),
    sh(T('6a') - .1, HL, 182.0, 'holo'),
    sh(T('6b') - .1, WN, 204.0, 'scan'),
    sh(190.0, TK, 225.0),
    sh(T('6c') - .1, M, 264.0, 'pixel'),
    sh(198.6, WN, 214.0),
    sh(fe(8), WN, 232.0, 'holo'),
    sh(T('7a') - .1, TK, 150.0, 'scan'),
    sh(T('7b') - .1, TK, 196.0, 'pixel'),
    sh(219.4, M, 196.0),
    sh(T('7c') - .1, KB, 84.0, 'holo'),
    sh(228.6, TK, 206.0),
    sh(fe(9), X8, 28.0, 'scan', focus=[.5, .5]),
    sh(243.0, HL, 186.0),
    sh(T('8c') - .1, WN, 200.0, 'pixel'),
    sh(T('8d') - .1, TK, 272.0, 'holo'),
    sh(at('laid', 255) - .2, HS, 66.0, focus=[.4, .5]),
    sh(at('throwing', 257) - .2, M, 264.0),
    sh(at('first', 259) - .2, WN, 232.0, 'scan'),
    sh(fe(10), K('s9_jog'), 2.4, 'pixel', crop=[0, 480, 1080, 960], nograde=True),
    sh(T('8e') + 6.05, KB, 118.0),
    sh(st('quote'), WV, 0, 'holo', focus=[.5, .35]),
    sh(T('9b') - .1, TK, 200.0, 'scan'),
    sh(fe(12), WN, 196.0, 'pixel'),
    sh(T('9d') - .1, M, 168.0, 'holo'),
    sh(298.0, TK, 206.0),
]
for a, b, src, ss in FULL:      # full-screen takeovers
    S.append(sh(a, src, ss, 'holo' if src.endswith('.jpg') else 'scan', full=True, nograde=not src.endswith('.jpg'), focus=[.5, .3] if src.endswith('.jpg') else [.5, .5]))
S.sort(key=lambda s: s['t'])
for s in S: s['t'] = round(s['t'], 2)
assert all(S[i]['t'] < S[i + 1]['t'] for i in range(len(S) - 1)), [(a['t'], b['t']) for a, b in zip(S, S[1:]) if a['t'] >= b['t']]

CRED = {M: 'VIDEO: WORLD ATHLETICS · EUGENE 2026', WN: 'VIDEO: WORLD ATHLETICS · EUGENE 2026', TK: 'VIDEO: WORLDS 2025 TOKYO', KB: 'VIDEO: WORLDS 2025 TOKYO',
        AT: 'VIDEO: MICHAEL JOHNSON · ATLANTA 1996', HL: 'VIDEO: PARIS 2024', X8: 'VIDEO: WORLDS 2023 BUDAPEST', HS: 'VIDEO: FLOTRACK',
        WV: 'PHOTO: ARIAN ZWEGERS · CC BY 2.0'}
credits = []
for k, s in enumerate(S):
    t1 = S[k + 1]['t'] if k + 1 < len(S) else DUR
    c = CRED.get(s['src'])
    if not c: continue
    if credits and credits[-1]['text'] == c and abs(credits[-1]['t1'] - s['t']) < .01: credits[-1]['t1'] = round(t1, 2)
    else: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=c))

emph = ['bear', '400', '300', '100', 'half', '43.18', '10.12', '11.52', '43.03', '9.8', '40%', 'aerobic', 'lungs', '94%', '190', 'acid', '6.6',
        'ugly', 'slower', 'everybody', 'brain', 'lactate', 'fire', 'shocked', '23%', '14%', 'over', '18', 'jog', 'hate', 'hardest', 'slowest', 'noodles']
plan = dict(face='work/top.mov', words='work/words_final.json', duration=round(DUR, 2), punches=[], emph=emph, shots=S, stats=[], credits=credits,
            poll=dict(t=round(at('comments', 294) - .8, 2), question='HARDEST RACE IN TRACK?', options=['400', '800']),
            output='out/400m_body_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(S), 'shots', len(credits), 'credits', 'dur', DUR)
