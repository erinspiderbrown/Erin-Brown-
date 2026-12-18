"""plan.json for editor/future.py from shots.py: mostly full-screen photos (downscale only) and 1080x1920 data scenes (nograde),
splits for the news clips (720p stays in the bottom half, fit-to-slot only). usage: python3 make_plan.py"""
import json, os
from tl import T, at, DUR
from shots import SH, c
TRANS = ['scan', 'pixel', 'holo', 'cut']
S, TOP = [], {}
for i, s in enumerate(SH):
    tr = 'cut' if i == 0 else TRANS[i % 4]
    if s[0] == 'F':
        d = dict(t=round(s[1], 2), src=s[2], ss=0, trans=tr, full=True)
        if s[2].startswith('3d/'): d['nograde'] = True
        else: d['focus'] = list(s[3])
    else:
        src, ss, ex = s[3]
        d = dict(t=round(s[1], 2), src=src, ss=ss, trans=tr, **ex); TOP[d['t']] = s[2][0]
    S.append(d)

MAN, PHOTO = {}, {}   # source -> small on-screen credit
for ln in open('broll/MANIFEST.md'):
    if ln.startswith('| `broll/dm_'):
        f = ln.split('|'); MAN[f[1].strip(' `')] = 'VIDEO: ' + f[-4].strip().upper().replace('(', '').replace(')', '')
for ln in open('CREDITS.md'):
    f = [x.strip() for x in ln.split('|')]
    if len(f) > 4 and f[1].startswith('wc_') and f[3] not in ('CC0', 'Public domain', 'PD'):
        au = f[2].split(' from ')[0]
        PHOTO['broll/' + f[1]] = f'PHOTO: {au} / WIKIMEDIA · {f[3]}'.upper()
cred = lambda src: MAN.get(src) or PHOTO.get(src)

credits = []
for k, s in enumerate(S):
    t1 = S[k + 1]['t'] if k + 1 < len(S) else DUR
    txt = ' + '.join(dict.fromkeys(x for x in (cred(TOP.get(s['t'])), cred(s['src'])) if x)).replace(' + VIDEO: ', ' · ')
    if len(txt) > 54: txt = cred(s['src']) or txt   # too long for one line: keep the bottom source (photo licence credit)
    if not txt: continue
    if credits and credits[-1]['text'] == txt and abs(credits[-1]['t1'] - s['t']) < .01: credits[-1]['t1'] = round(t1, 2)
    else: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=txt))

emph = ['Kenya', '50', 'altitude', 'genes', 'school', 'wrong', 'sprinter', '46', 'marathon', '26', 'steeplechase', '1968', '2016', '11', 'boycotted',
        '32', '18', 'Kalenjin', '13%', '400', '3', 'Nandi', 'Iten', '8,000', 'Champions', 'blood', 'same', '13', 'genetics', 'gene', 'economy', 'oxygen',
        'calves', 'proven', 'legs', '10', '81%', '22%', 'coach', '62', '47', 'carbs', 'Ugali', 'money', '$150,000', '70', 'hunger', 'Colm', "O'Connell",
        '1976', '17', 'Morocco', 'Cheptegei', 'Sawe', '1:59:30', '1:59:41', 'Kiptum', '2:00:35', '24', 'women', 'Kipyegon', 'Chebet', 'doping', '100',
        'Chepngetich', 'three', 'magic', 'system', 'comments']
plan = dict(face='work/top.mov', words='work/words_final.json', duration=round(DUR, 2), punches=[], emph=emph, shots=S, stats=[], credits=credits,
            poll=dict(t=round(at('comments', T('11c')) - .6, 2), question='BIGGEST REASON?', options=['THE MILES AS KIDS', 'THE MONEY']),
            output='out/kenya_distance_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(S), 'shots', len(credits), 'credits', 'dur', round(DUR, 2))
for cr in credits: print(cr)
