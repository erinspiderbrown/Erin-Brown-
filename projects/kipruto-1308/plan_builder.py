"""Elsingi Kipruto, 13:08.74 at the BU Season Opener (Dec 5, 2026). FUTURE style (editor/future.py).
Facts (NOTES.md): 13:08.74 won the BU Sharon Colyear-Danville Season Opener 5000m, Sat Dec 5 2026 (indoor), PB + Louisville
record, 8th-fastest indoor 5000m in NCAA history (Louisville/FloTrack). 2nd Tayvon Kitchen (BYU) 13:11.15 -> margin 2.41 s.
NCAA DI XC champion, Terre Haute, Nov 21 2026, 28:27.7 course record, won by 3.1 s over Dismus Lokira (Alabama) 28:30.8.
Collegiate indoor record: Nico Young (NAU) 12:57.14, Boston, Jan 26 2024. Born Aug 19 2005 (21)."""
import json, re, os, sys
H = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(f'{H}/work/words_tight.json'))

# --- caption fixes (names, numbers, merged whisper tokens) ---
W = []
for x in R:
    w = x['w']
    if W and (w.startswith('-') or (w.startswith('.') and re.search(r'\d', W[-1]['w']))):
        W[-1] = {'w': W[-1]['w'] + w, 's': W[-1]['s'], 'e': x['e']}; continue
    W.append(dict(x))
FIX = {'twenty-one-year-old': '21-year-old', 'Elsinga': 'Elsingi', 'Kiprudo': 'Kipruto', 'applied': 'at', 'building': 'BU,',
       '13.08': '13:08', '13.30s,': '13:30s,', '13.40s': '13:40s', '5k.': '5K.'}
for x in W: x['w'] = FIX.get(x['w'], x['w'])
json.dump(W, open(f'{H}/words_final.json', 'w'))
TOK = [re.sub(r"[^a-z0-9.':\-]", '', x['w'].lower()).rstrip('.,') for x in W]

def at(phrase, n=1):
    p = phrase.lower().split(); k = 0
    for i in range(len(TOK) - len(p) + 1):
        if all(TOK[i + j] == p[j] for j in range(len(p))):
            k += 1
            if k == n: return round(W[i]['s'] - 0.05, 2)
    sys.exit(f'not found: {phrase}')

END = round(W[-1]['e'] + 3.4, 2)
B, K = 'broll/', 'work/'
TF, XC, XR = 'broll/tfcover.jpg', 'broll/xc_ncaa.png', 'broll/xc_reg.png'
CLIP, P1, P2, P3, P4 = K + 'clip_up.mp4', K + 'p1_full.jpg', K + 'p2_up.jpg', B + 'p3.jpg', B + 'p4.jpg'
S = lambda t, src, fx=.5, fy=.4, trans='scan', **k: {'t': round(t, 2), 'src': src, 'ss': k.pop('ss', 0), 'focus': [fx, fy], 'trans': trans, **k}

shots = [
    S(0.0, P1, .45, .35, 'cut', full=True),                                   # owner photo: Kipruto racing at BU (clock 12:40)
    S(at('of louisville'), TF, .45, .3, 'scan'),                              # Louisville photo, NCAA indoor 2026
    S(at('season opener'), CLIP, .5, .5, 'pixel', ss=0.5),                    # owner clip: after the 13:08.74
    S(at('now he just'), P4, .5, .3, 'holo'),                                 # TSR / BU graphic 13:08.74
    S(at('fresh off'), TF, .42, .25, 'scan'),                                  # Louisville: NCAA champion 28:27.7
    S(at('i know guys'), XC, .86, .4, 'pixel'),
    S(at('and they be shining'), P2, .5, .3, 'holo', full=True),              # owner photo: with the NCAA XC trophy
    S(at('but to come'), XR, .12, .3, 'scan'),
    S(at('and winning cross-country'), CLIP, .5, .5, 'cut', ss=6.5),
    S(at('really not even'), XC, .86, .4, 'pixel'),
    S(at('show up win'), CLIP, .5, .5, 'holo', ss=0.3),
    S(at('come to this race'), CLIP, .5, .5, 'scan', ss=6.0),                          # owner screenshot: results top 4
    S(at('the sky is'), P1, .45, .35, 'pixel', full=True),
    S(at('kenya on top'), P3, .5, 0.0, 'cut'),
    S(at('we got a'), P4, .5, .3, 'holo'),
    S(at('and i can\'t'), CLIP, .5, .5, 'scan', ss=2.5),
    S(at('and moroccans'), P2, .5, .3, 'pixel', full=True),
    S(at('really dominate') - 0.6, TF, .45, .3, 'holo'),
]
stats = [
    {'t': at('ran the number') + 0.5, 'dur': 3.4, 'value': '13:08.74', 'label': '8TH FASTEST NCAA INDOOR 5000M EVER',
     'sub': 'BU SEASON OPENER · DEC 5, 2026 · LOUISVILLE RECORD'},
    {'t': at('fresh off') + 0.6, 'dur': 3.2, 'value': '28:27.7', 'label': 'NCAA XC CHAMPION · NOV 21',
     'sub': 'TERRE HAUTE · COURSE RECORD'},
    {'t': at('show up win') + 0.4, 'dur': 2.8, 'value': '3.1 S', 'label': 'NCAA XC WINNING MARGIN',
     'sub': '2. DISMUS LOKIRA (ALABAMA) 28:30.8'},
    {'t': at('come to this race') + 0.4, 'dur': 2.4, 'value': '2.41 S', 'label': 'WINNING MARGIN AT BU',
     'sub': '2. TAYVON KITCHEN (BYU) 13:11.15'},
    {'t': at('the sky is') + 0.3, 'dur': 1.8, 'value': '12:57.14', 'label': 'NCAA INDOOR RECORD',
     'sub': 'NICO YOUNG · NAU · BOSTON 2024'},
]
cr = 'PHOTO: LOUISVILLE ATHLETICS'
shot_t = [s['t'] for s in shots] + [END]
credits = [{'t0': a['t'], 't1': shot_t[i + 1], 'text': cr} for i, a in enumerate(shots) if a['src'] in (TF, XC, XR)]
emph = ['elsingi', 'kipruto', 'louisville', 'ncaa', '8', 'eight', '13:08', '5k', 'nationals', 'indoor', 'favorite',
        'comfortable', 'sky', 'kenya', 'african', 'champion', 'dominate', '21-year-old']
plan = {'face': 'work/face_final.mov', 'words': 'words_final.json', 'duration': END, 'emph': emph, 'shots': shots,
        'stats': stats, 'credits': credits, 'poll': {'t': at('really dominate') + 0.8, 'question': 'NCAA RECORD|NEXT?', 'options': ['YES', 'NO']},
        'output': 'out/kipruto_future.mp4'}
json.dump(plan, open(f'{H}/plan.json', 'w'), indent=1)
for a, b in zip(shot_t, shot_t[1:]):
    if b - a < 1.5 or b - a > 7: print('GAP', a, b, round(b - a, 1))
print(len(shots), 'shots', sum(1 for s in shots if s.get('full')), 'full; END', END)
