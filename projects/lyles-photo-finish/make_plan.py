"""plan.json for editor/phone.py (PHONE style) from shots.py: full-screen cards and photos (downscale only), splits for the 1080p
news footage, hard cuts (phone.py adds the punch-settle). usage: python3 make_plan.py"""
import json
from tl import T, at, DUR
from shots import SH
S, TOP = [], {}
for i, s in enumerate(SH):
    if s[0] == 'F':
        d = dict(t=round(s[1], 2), src=s[2], ss=s[4] if len(s) > 4 else 0, trans='cut', full=True)
        if s[2].startswith('cards/'): d['nograde'] = True
        else: d['focus'] = list(s[3])
    else:
        src, ss, ex = s[3]
        d = dict(t=round(s[1], 2), src=src, ss=ss, trans='cut', **ex)
        if s[2]: TOP[d['t']] = s[2][0]
    S.append(d)

MAN, PHOTO = {}, {}
for ln in open('broll/MANIFEST.md'):
    f = [x.strip() for x in ln.split('|')]
    if len(f) > 9 and f[1].startswith('dm_'): MAN['broll/' + f[1]] = 'Video: ' + f[7].split('(')[0].strip()
    if len(f) > 9 and f[1].startswith('wc_'):
        if f[8] in ('CC0', 'Public domain'): PHOTO['broll/' + f[1]] = 'Photo: ' + f[7] + ' (public domain)' if f[8] != 'CC0' else 'Photo: ' + f[7] + ' · CC0'
        else: PHOTO['broll/' + f[1]] = f'Photo: {f[7]} / Wikimedia · {f[8]}'
cred = lambda src: MAN.get(src) or PHOTO.get(src)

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

emph = ['Lyles', 'thousandths', 'lost', 'Kishane', 'Thompson', 'big', 'dog', '30', 'champion', 'inches', 'loss', '8', '10', 'never', '9.784', '9.789',
        '9.79', '9.81', '9.91', 'slowest', '0.178', '0.108', '40', 'last', '50', '7th', '65', '90', 'dipped', 'patient', 'foot', 'first', 'torso',
        'chest', 'rule', '40,000', 'frame', 'photo', 'centimeters', 'phone', '11', 'lean', 'skill', 'timing', 'lucky', 'tie', 'Tokyo', 'Barshim',
        'Tamberi', '2.37', 'golds', 'Rio', 'Phelps', 'separated', '2012', 'Felix', 'Tarmoh', '11.068', 'thousandth', 'three', 'coin', 'run-off',
        'London', 'mess', 'No', 'camera', 'silver', 'bronze', 'Seville', '9.75', 'gold', 'respect', 'pride', 'best', 'pressure', 'Ralph', 'Mann']
plan = dict(face='work/top.mov', words='work/words_final.json', duration=round(DUR, 2), punches=[], emph=emph, shots=S, stats=[], credits=credits,
            poll=dict(t=round(at('comments.', T('10c')) + .5, 2), question='PARIS: TIE OR FAIR WIN?', options=['SHOULD BE A TIE', 'NOAH WON IT FAIR']),
            output='out/lyles_photo_finish_phone.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
full = sum((S[k + 1]['t'] if k + 1 < len(S) else DUR) - s['t'] for k, s in enumerate(S) if s.get('full'))
print(len(S), 'shots', len(credits), 'credits', 'dur', round(DUR, 2), f'full-screen {full / DUR:.0%}')
for cr in credits: print(cr)
