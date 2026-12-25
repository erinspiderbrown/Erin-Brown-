"""plan.json for editor/future.py: top = work/top.mov (build_top.py), bottom = race footage (720p stays in the split, fit-to-slot only),
full-screen Seedance moments from tl.FULL (1080x1920 native, nograde), credits, end poll.  usage: python3 make_plan.py"""
import json
from tl import T, E, at, st, en, DUR, K, FULL
F = dict
B = 'broll/'
DG, BE, TK = B + 'dm_x326yq8.mp4', B + 'dm_x7utlue.mp4', B + 'dm_x9qp54u.mp4'   # Daegu 2011 final (ARD, 720p); Berlin 2009 final (IAAF, 720p); Tokyo 2025 final (Ceylon, 720p)
PA, BJ, SI = B + 'dm_x93jkb4.mp4', B + 'dm_x32ry4s.mp4', B + 'dm_x8cjnlk.mp4'   # Paris 2024 final (Claro, 1080p); Beijing 2015 final (1080p); SI on Devon Allen (1080p)
CROP = {DG: [0, 150, 1280, 570], BE: [0, 70, 1160, 650], TK: [110, 50, 1060, 670], PA: [0, 60, 1720, 900], BJ: [0, 70, 1820, 1010], SI: [0, 0, 1920, 820]}
def sh(t, src, ss=0, trans='cut', **k):
    d = F(t=t, src=src, ss=ss, trans=trans, **k)
    if src in CROP and 'crop' not in k and not k.get('full'): d['crop'] = CROP[src]
    return d
fe = lambda i: FULL[i][1]
dev = at('Devon', T('5c'))
S = [
    sh(fe(0), DG, 2.0, 'holo', focus=[.5, .5]),           # Daegu line-up
    sh(T('1b') - .1, TK, 160.0, 'scan'),                   # set position
    sh(fe(1), BE, 290.0, 'pixel'),
    sh(18.5, TK, 252.0),
    sh(T('2a') - .1, DG, 0.0, 'holo'),
    sh(28.5, DG, 16.0),                                     # Bolt in the set position
    sh(T('2b') - .1, DG, 27.0, 'scan', focus=[.45, .5]),   # the false start
    sh(at('He', T('2b') + 1.5) - .1, DG, 38.0),            # shirt off
    sh(T('2c') - .1, DG, 70.0, 'pixel'),                   # the restart without him
    sh(at('Yohan', T('2c')) - .1, DG, 110.0, 'holo'),      # Blake wins
    sh(fe(2), TK, 208.0, 'scan'),                           # starter
    sh(T('3b') - .1, TK, 240.0, 'pixel'),
    sh(60.5, BE, 304.0),
    sh(T('3c') - .1, BE, 288.0, 'holo'),
    sh(st('rules') , DG, 76.0, 'scan'),
    sh(80.5, TK, 272.0, 'pixel'),
    sh(T('4b') - .1, BE, 496.0, 'holo'),
    sh(88.0, TK, 160.0),
    sh(fe(3), DG, 84.0, 'scan'),
    sh(st('christie'), BE, 300.0, 'pixel'),
    sh(108.0, TK, 288.0),
    sh(T('5c') - .1, BE, 320.0, 'holo'),
    sh(121.0, TK, 434.0),
    sh(dev - .1, SI, 7.0, 'scan', focus=[.45, .4]),        # Devon Allen, head down
    sh(dev + 3.5, SI, 17.0, focus=[.5, .5]),               # hurdles start photo
    sh(st('dqs'), SI, 12.0, 'pixel', focus=[.5, .4]),
    sh(st('dqs') + 4.5, SI, 9.0, focus=[.4, .4]),
    sh(fe(4), BE, 248.0, 'holo'),
    sh(T('6b') + 4.5, TK, 256.0),
    sh(st('lab'), BE, 296.0, 'scan'),
    sh(165.0, TK, 264.0),
    sh(T('6d') - .1, PA, 0.5, 'pixel'),
    sh(st('raise'), TK, 288.0, 'holo'),
    sh(187.0, BE, 322.0),
    sh(st('beijing'), PA, 4.0, 'scan'),
    sh(200.5, TK, 292.0),
    sh(T('7d') - .1, BE, 312.0, 'pixel'),
    sh(210.5, DG, 90.0),
    sh(fe(5), BE, 318.0, 'holo'),                           # Berlin 2009: the 9.58
    sh(at('Tyson', T('8b')) - .1, BE, 400.0),              # Tyson Gay
    sh(at('quicker', T('8b')) + .4, BE, 466.0, 'scan'),  # WR clock
    sh(st('paris'), PA, 0.0, 'pixel'),                      # Paris 2024 start
    sh(at('Fred', T('8c')) - .1, PA, 78.0),
    sh(T('8d') - .1, PA, 90.0, 'holo'),                     # photo finish
    sh(at('Noah', T('8d') + 3) - .1, PA, 42.0),            # Lyles
    sh(st('share'), TK, 290.0, 'scan'),
    sh(259.5, BE, 498.0),
    sh(st('margin'), PA, 92.0, 'pixel'),
    sh(271.0, PA, 36.0),
    sh(fe(6), TK, 434.0, 'holo'),
    sh(T('10a') - .1, SI, 7.0, 'scan', focus=[.45, .4]),
    sh(291.0, SI, 22.0, focus=[.5, .4]),
    sh(T('10b') - .1, DG, 120.0, 'pixel'),
    sh(302.5, PA, 46.0),
]
for a, b, src, ss in FULL:      # full-screen takeovers
    S.append(sh(a, src, ss, 'scan', full=True, nograde=True, focus=[.5, .5]))
S.sort(key=lambda s: s['t'])
for s in S: s['t'] = round(s['t'], 2)
assert all(S[i]['t'] < S[i + 1]['t'] for i in range(len(S) - 1)), [(a['t'], b['t']) for a, b in zip(S, S[1:]) if a['t'] >= b['t']]

CRED = {DG: 'VIDEO: ARD · DAEGU 2011', BE: 'VIDEO: IAAF · BERLIN 2009', TK: 'VIDEO: WORLDS 2025 TOKYO', PA: 'VIDEO: CLARO SPORTS · PARIS 2024',
        BJ: 'VIDEO: WORLDS 2015 BEIJING', SI: 'VIDEO: SPORTS ILLUSTRATED'}
credits = []
for k, s in enumerate(S):
    t1 = S[k + 1]['t'] if k + 1 < len(S) else DUR
    c = CRED.get(s['src'])
    if not c or s.get('full'): continue
    if credits and credits[-1]['text'] == c and abs(credits[-1]['t1'] - s['t']) < .01: credits[-1]['t1'] = round(t1, 2)
    else: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=c))

emph = ['Bolt', 'early', '0.1', 'line', 'Daegu', 'over', '9.92', 'sensors', 'speaker', '0.100', 'strict', '2003', '2010', 'done', 'Christie', '0.086',
        'Drummond', 'hour', 'Devon', '0.099', 'thousandth', 'guessing', 'Finnish', '9', '5', 'cheating', 'higher', '0.115', '0.119', '0.166', '0.189',
        'robbed', 'both', '9.58', '0.146', '0.144', 'Lyles', 'slowest', '0.178', '0.108', '9.784', '9.789', '11%', 'speed', '0.06', '12', 'edge', 'warning']
plan = dict(face='work/top.mov', words='work/words_final.json', duration=round(DUR, 2), punches=[], emph=emph, shots=S, stats=[], credits=credits,
            poll=dict(t=round(at('comments', T('10b')) - .8, 2), question='FALSE START RULE?', options=['ONE AND DONE', 'ONE WARNING']),
            output='out/reaction_time_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(S), 'shots', len(credits), 'credits', 'dur', DUR)
