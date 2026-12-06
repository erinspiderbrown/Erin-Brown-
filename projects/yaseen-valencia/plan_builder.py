"""Yaseen Abdalla, 2nd at Valencia 2026 in 2:03:30 (Sudan NR). FUTURE style, no talking head:
'face' = work/hud.mov (the race-data HUD on the top half, carrying narration + music). Full-screen shots use only
the sharp WIDE vertical 1080x1920 finish shots (Valencia Noticias); its zoomed close-ups and the 720x1280 Instagram
reels stay in the split at native/fit size (no upscaling). Facts: NOTES.md."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(f'{H}/words_final.json'))
TOK = [re.sub(r"[^a-z0-9.':\-]", '', x['w'].lower()).rstrip('.,?') for x in W]

def at(phrase, n=1):
    p = phrase.lower().split(); k = 0
    for i in range(len(TOK) - len(p) + 1):
        if all(TOK[i + j] == p[j] for j in range(len(p))):
            k += 1
            if k == n: return round(W[i]['s'] - 0.05, 2)
    sys.exit(f'not found: {phrase}')

END = round(W[-1]['e'] + 3.4, 2)
VN, LQ = 'broll/news/vn_deriba.mp4', 'broll/news/lequipe.mp4'
R1, R2 = 'broll/ig/ig_reel_1.mp4', 'broll/ig/ig_reel_2.mp4'
HEAD, XC = 'broll/ark/Yaseen-Abdalla-web-MTR-2024-25.jpg', 'broll/ark/Yaseen-Abdalla-NC24-late-2.jpg'
LQ_START, LQ_FLAG, LQ_ARMS = [380, 60, 810, 720], [755, 20, 810, 720], [560, 20, 810, 720]
S = lambda t, src, fx=.5, fy=.4, trans='cut', **k: {'t': round(t, 2), 'src': src, 'ss': k.pop('ss', 0), 'focus': [fx, fy], 'trans': trans, **k}

shots = [
    # --- the open reads the result (owner, Dec 6): finish-line footage, full screen
    S(0.0, VN, .5, .3, 'cut', ss=19.5, full=True),                 # finish clock 2:03:0x, Deriba down the straight
    S(at('second'), VN, .5, .3, 'scan', ss=41.6, full=True),        # Abdalla down the straight, clock 2:03:27 -> crossing
    S(at('third'), VN, .5, .3, 'scan', ss=53.6, full=True),         # Melak, clock 2:03:39
    S(at("yaseen's"), R2, .5, .52, 'holo'),                         # Abdalla alone in the rain (owner's reel)
    # --- who he is
    S(at('yaseen 25'), HEAD, .5, .18, 'pixel'),                     # Arkansas roster photo
    S(at('ran college'), XC, .55, .15, 'scan'),                    # NCAA XC 2024, Arkansas singlet
    S(at('then he chose'), R1, .5, .62, 'holo'),                   # Valencia, confetti stretch (owner's reel)
    S(at('paris'), R2, .5, .52, 'cut', ss=5.5),
    S(at('tokyo'), VN, .5, .42, 'pixel', ss=37.4),                 # close-up, split only
    S(at('then october'), R2, .5, .52, 'scan', ss=10.0),
    S(at('six weeks'), VN, .5, .3, 'holo', ss=42.8, full=True),    # wide: clock 2:03:29 as he crosses
    S(at('2:11 to'), VN, .5, .45, 'cut', ss=46.2),
    # --- the race
    S(at('now the race'), LQ, ss=0.4, trans='scan', crop=LQ_START),
    S(at("that's slow"), VN, .5, .35, 'pixel', ss=7.6),             # rain over the City of Arts and Sciences
    S(at('30k'), R1, .5, .62, 'holo', ss=1.0),
    S(at('tesfaye deriba', 2), VN, .5, .3, 'cut', ss=10.2),
    S(at('by 35k'), VN, .5, .2, 'scan', ss=0.2),                    # Deriba, tight
    S(at('yaseen eight'), R2, .5, .52, 'pixel', ss=2.5),           # eight seconds back, alone
    S(at('then deriba'), VN, .5, .3, 'holo', ss=15.2, full=True),  # wide finish area: Deriba arriving
    S(at('he win'), VN, .5, .3, 'cut', ss=23.4, full=True),        # crossing, clock 2:03:1x
    S(at('but them'), R2, .5, .52, 'scan', ss=7.0),
    S(at('6:14'), VN, .5, .42, 'pixel', ss=38.0),
    S(at("yaseen's second"), VN, .5, .3, 'holo', ss=43.4, full=True),
    S(at('melak third'), VN, .5, .3, 'cut', ss=55.2, full=True),
    # --- keep it real
    S(at("now let's"), LQ, ss=9.6, trans='scan', crop=LQ_FLAG),    # Deriba with the flag
    S(at('no course'), VN, .5, .35, 'pixel', ss=30.5),             # Deriba celebrating
    S(at('and that sudanese'), R2, .5, .52, 'holo', ss=12.0),
    S(at('the american'), VN, .5, .45, 'cut', ss=46.0),
    S(at('yaseen ran'), XC, .55, .15, 'scan'),
    S(at('so what'), R1, .5, .62, 'pixel', ss=2.0),
    S(at('fast day') - 1.2, VN, .5, .3, 'holo', ss=66.6),          # Deriba, flag (end card under the poll)
]
CR = {VN: 'VIDEO: VALENCIA NOTICIAS', LQ: "VIDEO: L'ÉQUIPE", R1: 'VIDEO: INSTAGRAM', R2: 'VIDEO: INSTAGRAM',
      HEAD: 'PHOTO: ARKANSAS ATHLETICS', XC: 'PHOTO: ARKANSAS ATHLETICS'}
shot_t = [s['t'] for s in shots] + [END]
credits = [{'t0': a['t'], 't1': shot_t[i + 1], 'text': CR[a['src']]} for i, a in enumerate(shots)]
emph = ['deriba', 'abdalla', 'melak', 'yaseen', 'sudan', 'sudanese', '2:03:11', '2:03:30', '2:03:40', '2:11:41', '59:12',
        '1:01:36', '14:23', '6:14', '6:35', '2:01:48', '2:04:43', '19', 'record', 'valencia']
plan = {'face': 'work/hud.mov', 'words': 'words_final.json', 'duration': END, 'emph': emph, 'shots': shots,
        'stats': [], 'credits': credits, 'sfx_gain': .45,
        'poll': {'t': at('let me know'), 'question': 'MAJORS THREAT|OR A FAST DAY?', 'options': ['THREAT', 'FAST DAY']},
        'output': 'out/yaseen_valencia_future.mp4'}
json.dump(plan, open(f'{H}/plan.json', 'w'), indent=1)
for a, b in zip(shot_t, shot_t[1:]):
    if b - a < 1.5 or b - a > 7: print('GAP', a, b, round(b - a, 1))
print(len(shots), 'shots', sum(1 for s in shots if s.get('full')), 'full; END', END)
