"""plan.json for editor/phone.py (PHONE style) from shots.py: full-screen cards and photos (downscale only), splits for the 1080p
news footage, hard cuts (phone.py adds the punch-settle). usage: python3 make_plan.py"""
import json
from tl import T, E, at, DUR
from shots import SH
S, TOP = [], {}
for i, s in enumerate(SH):
    if s[0] == 'F':
        d = dict(t=round(s[1], 2), src=s[2], ss=s[4] if len(s) > 4 else 0, trans='cut', full=True)
        if not s[2].startswith('broll/'): d['nograde'] = True
        else: d['focus'] = list(s[3])
    else:
        src, ss, ex = s[3]
        d = dict(t=round(s[1], 2), src=src, ss=ss, trans='cut', **ex)
        if s[2]: TOP[d['t']] = s[2][0]
    S.append(d)

# soft air swish only at chapter changes: every shot here is full-screen, so the default rule would hit almost every cut
for lab in S: lab['sfx'] = False
for c in ('2a', '3a', '5a', '7a', '9a', '10a'): min(S, key=lambda s: abs(s['t'] - T(c)))['sfx'] = True

CR = {'moves/tv': 'NBC Los Angeles', 'moves/face': 'Photo: USATF', 'moves/poly': 'Photo: Getty via FOX Sports', 'moves/usc': 'Photo: Getty via FOX Sports', 'moves/london': 'Photo: Getty via CBS News',
      'moves/flags': 'Photo: Getty via CBS News', 'moves/fire': 'Photo: Getty via CBS News', '3d/street': 'Recreation', '3d/': 'Miniature, real finish times'}
cred = lambda src: next((v for k, v in CR.items() if src.startswith(k)), None)

credits = []; topsrc = None
for k, s in enumerate(S):
    t1 = S[k + 1]['t'] if k + 1 < len(S) else DUR
    if s['t'] in TOP: topsrc = TOP[s['t']]
    parts = [cred(s['src'])] if s.get('full') else [cred(topsrc), cred(s['src'])]
    txt = ' · '.join(dict.fromkeys(x for x in parts if x)).replace(' · Video: ', ' · ')
    if len(txt) > 60: txt = cred(s['src']) or txt
    if not txt: continue
    if credits and credits[-1]['text'] == txt and abs(credits[-1]['t1'] - s['t']) < .01: credits[-1]['t1'] = round(t1, 2)
    else: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=txt))

emph = ['Halloween', '2008', 'shotgun', '3', 'legs', '400', 'Olympics', 'Bryshon', 'Nellum', 'problem', '2007', '20.43', 'Jahvid', 'Best', 'Yohan', 'Blake', 'hamstring', 'wrong', 'person', 'hopped', '19', 'breathing', 'alive', 'eyes', 'courtroom', 'closing',
        'run', 'again', 'walk', 'gone', 'skip', 'metal', 'nerves', 'hurt', 'crying', 'showing', 'baby', '2011', '15', 'court', 'why', 'answer', '2012', 'pain', '45.18', '18', '5', 'Trials', 'top', 'London', 'Wariner',
        'Mance', '44.80', 'Third', 'Sixth', 'crazier', 'Manteo', 'Mitchell', 'breaks', 'finished', 'both', '44.3', 'Bahamas', 'silver', 'medal', 'flag', 'Michael', 'Phelps', 'kid', 'NCAA', '2015', 'world', 'champion', 'fast', 'real']
plan = dict(face='work/top.mov', words='work/words_final.json', duration=round(DUR, 2), punches=[], emph=emph, shots=S, stats=[], credits=credits,
            poll=dict(t=round(E('11b') + .35, 2), question='DID WE EVER SEE|THE REAL NELLUM?', options=['WE DID', 'NEVER DID']),
            output='out/bryshon_nellum_phone.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
full = sum((S[k + 1]['t'] if k + 1 < len(S) else DUR) - s['t'] for k, s in enumerate(S) if s.get('full'))
print(len(S), 'shots', len(credits), 'credits', 'dur', round(DUR, 2), f'full-screen {full / DUR:.0%}')
for cr in credits: print(cr)
