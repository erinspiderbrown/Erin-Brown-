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
        d = dict(t=round(s[1], 2), src=s[2], ss=s[4] if len(s) > 4 else 0, trans=tr, full=True)
        if s[2].startswith(('3d/', 'cards/')): d['nograde'] = True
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
CARDSRC = {'cards/koch_a.mp4': 'wc_koch_erfurt1984.jpg', 'cards/koch_b.mp4': 'wc_koch_gohr_feb1985.jpg', 'cards/koch_c.mp4': 'wc_koch_1980.jpg',
           'cards/koch_d.mp4': 'wc_koch_gladisch_1983.jpg', 'cards/krato.mp4': 'wc_kratochvilova_2010.jpg'}
for k, v in CARDSRC.items(): PHOTO[k] = PHOTO.get('broll/' + v, '').replace('PHOTO: ', 'PHOTO: BUNDESARCHIV / ' if 'koch' in k else 'PHOTO: ').replace(' / WIKIMEDIA', '')
cred = lambda src: MAN.get(src) or PHOTO.get(src)

credits = []
for k, s in enumerate(S):
    t1 = S[k + 1]['t'] if k + 1 < len(S) else DUR
    txt = ' + '.join(dict.fromkeys(x for x in (cred(TOP.get(s['t'])), cred(s['src'])) if x)).replace(' + VIDEO: ', ' · ')
    if len(txt) > 54: txt = cred(s['src']) or txt   # too long for one line: keep the bottom source (photo licence credit)
    if not txt: continue
    if credits and credits[-1]['text'] == txt and abs(credits[-1]['t1'] - s['t']) < .01: credits[-1]['t1'] = round(t1, 2)
    else: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=txt))

emph = ['1983', '43', 'touched', 'greatest', 'Kratochvílová', '1:53.28', 'oldest', 'first', '48', 'Koch', '47.60', '1985', '1986', '1987', '1988',
        'Eastern', 'coincidence', '46', 'boys', 'Berlin', 'secret', '150', 'government', 'Oral-Turinabol', 'teenagers', '1997', 'letter', 'stronger',
        'convicted', 'real', 'never', 'Czechoslovakia', 'clean', 'paperwork', 'fake', '2017', '2005', 'samples', 'half', 'Radcliffe', 'cowardly',
        'collateral', 'shelved', 'Tokyo', 'McLaughlin-Levrone', '47.78', 'rain', 'Paulino', '47.98', 'Werro', '1:53.70', '0.42', '0.18', 'ghosts',
        'dirty', 'different', 'same', 'nothing', 'clock', 'prove', 'Erase']
plan = dict(face='work/top.mov', words='work/words_final.json', duration=round(DUR, 2), punches=[], emph=emph, shots=S, stats=[], credits=credits,
            poll=dict(t=round(T('10a') + .3, 2), question='ERASE THE 80s RECORDS?', options=['YES, ERASE THEM', 'NO, KEEP THEM']),
            output='out/erase_records_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(S), 'shots', len(credits), 'credits', 'dur', round(DUR, 2))
for cr in credits: print(cr)
