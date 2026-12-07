"""Marcelo Mantecon wins NXN 2026 on a dive (owner's talking head, Dec 7 2026). FUTURE style (editor/future.py).
Facts (NOTES.md): Nike Cross Nationals, Glendoveer, Portland, Sat Dec 5 2026. 1. Marcelo Mantecon (Belen Jesuit FL / Miami Havana,
SR) 14:32.3, 2. Abdinasir 'Abdi' Hassan (Northfield CO, JR) 14:32.3 (+0.018 s), 3. Jack McGovern (Rockhurst MO, JR) 14:40.0.
Old meet record 14:44.5 (Aaron Sahlman, Newbury Park, 2022); the top 5 all broke it. Hassan led at 3K (8:51.8) and 4K (11:46.3).
Mantecon 4th in 2025; first boy to run NXN 5 times (NXN broadcast)."""
import json, re, os, sys
H = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(f'{H}/work/words_tight.json'))
W = []
for x in R:
    if W and x['w'].startswith("'") and W[-1]['w'].lower() == 'y':
        W[-1] = {'w': "y'all", 's': W[-1]['s'], 'e': x['e']}; continue
    W.append(dict(x))
FIX = {'Mantican': 'Mantecon', 'dies': 'dives', 'best': 'his best'}
for i, x in enumerate(W):
    if x['w'] == 'best' and W[i - 1]['w'] != 'is': continue
    x['w'] = FIX.get(x['w'], x['w'])
for i, x in enumerate(W):                                  # "this is his best finish" -> drop the doubled "is"
    if x['w'] == 'his best' : W[i - 1]['w'] = 'is'; x['w'] = 'his best'
json.dump(W, open(f'{H}/words_final.json', 'w'))
TOK = [re.sub(r"[^a-z0-9.':\-]", '', x['w'].lower()).rstrip('.,?') for x in W]

def at(phrase, n=1):
    p = phrase.lower().split(); k = 0
    for i in range(len(TOK) - len(p) + 1):
        if all(TOK[i + j] == p[j] for j in range(len(p))):
            k += 1
            if k == n: return round(W[i]['s'] - 0.05, 2)
    sys.exit(f'not found: {phrase}')

END = round(W[-1]['e'] + 3.4, 2)
DOC, DAD, INT = 'raw/clip_doc.mp4', 'raw/clip_dad.mp4', 'broll/yt/hassan_int.mp4'
DIVE, RACE, POD = 'raw/p_dive.jpg', 'raw/p_race.jpg', 'raw/p_podium.jpg'
INT_HASSAN = [100, 0, 1215, 1080]
S = lambda t, src, fx=.5, fy=.4, trans='scan', **k: {'t': round(t, 2), 'src': src, 'ss': k.pop('ss', 0), 'focus': [fx, fy], 'trans': trans, **k}
shots = [
    S(0.0, DOC, .5, .5, 'cut', ss=50.5),                     # broadcast: the two of them at the line, clock 14:31
    S(at('cheated'), DOC, .5, .5, 'pixel', ss=53.0),         # the dive
    S(at("that's what"), DOC, .5, .5, 'holo', ss=59.0),      # face down on the grass
    S(at("but y'all"), POD, .5, .25, 'scan'),                # podium, trophy up
    S(at("and he's the"), DOC, .5, .3, 'pixel', ss=8.5),     # water over the head
    S(at('he got it done'), DOC, .45, .4, 'holo', ss=0.5),   # close-up, glasses
    S(at('he showed up to'), DOC, .5, .5, 'scan', ss=24.0),  # the field
    S(at('and then he showed'), DOC, .5, .5, 'pixel', ss=29.5),
    S(at('eleventh grade he'), RACE, .45, .22, 'holo'),      # owner photo: Mantecon 344 between Hassan 224 and Van Meerten
    S(at('he got a really'), DOC, .5, .45, 'scan', ss=39.0),
    S(at('and he was winning'), DOC, .5, .45, 'pixel', ss=33.0),
    S(at('then this eleventh'), INT, .5, .3, 'holo', ss=40.0, crop=INT_HASSAN),   # Hassan, post-race
    S(at('he come run'), DOC, .5, .5, 'scan', ss=45.5),      # finish straight, clock
    S(at('and marcelo like'), DOC, 1.0, .4, 'pixel', ss=40.0),
    S(at('so he dives'), DOC, .5, .5, 'cut', ss=52.0),       # the dive again
    S(at('and that was'), DIVE, .55, .35, 'holo'),           # owner photo: the dive at the tape
    S(at('so how could'), DOC, .5, .35, 'scan', ss=72.0),    # hands over face
    S(at('how is this'), DAD, .5, .1, 'pixel', ss=16.0),     # owner clip: hugging his dad (caption cropped off)
    S(at('this is all'), DAD, .5, .1, 'holo', ss=20.0),
    S(at('and he won it'), DOC, .5, .3, 'scan', ss=81.5),    # trophy
    S(at('abdi hassan is'), DOC, .5, .35, 'pixel', ss=66.5), # Hassan close-up
    S(at('he broke the'), INT, .5, .3, 'holo', ss=90.0, crop=INT_HASSAN),
    S(at('but hey shout'), DAD, .5, .1, 'scan', ss=22.5),
]
stats = [
    {'t': at("but y'all") + 0.6, 'dur': 3.0, 'value': '14:32.3', 'label': 'NXN CHAMPION · MEET RECORD', 'sub': 'PORTLAND · DEC 5, 2026'},
    {'t': at('he showed up to') + 0.8, 'dur': 3.2, 'value': '5TH NXN', 'label': 'FIRST BOY TO RUN NXN 5 TIMES', 'sub': 'MIAMI HAVANA · BELEN JESUIT (FL)'},
    {'t': at('fourth place') + 0.2, 'dur': 2.6, 'value': '4TH', 'label': 'NXN 2025 · AS A JUNIOR', 'sub': '2026: 1ST AS A SENIOR'},
    {'t': at('abdi hassan') + 0.4, 'dur': 3.0, 'value': '1ST AT 4K', 'label': 'ABDINASIR HASSAN · JUNIOR', 'sub': 'LED AT 3K (8:51.8) AND 4K (11:46.3)'},
    {'t': at('and that was') + 0.4, 'dur': 2.8, 'value': '0.018 S', 'label': 'PHOTO FINISH · BOTH 14:32.3', 'sub': '3. JACK McGOVERN 14:40.0'},
    {'t': at('he broke the') + 0.3, 'dur': 2.8, 'value': '14:44.5', 'label': 'OLD MEET RECORD · TOP 5 ALL BROKE IT', 'sub': 'AARON SAHLMAN · 2022'},
]
CR = {DOC: 'VIDEO: NXN / NIKE', INT: 'VIDEO: NXN / YOUTUBE'}
shot_t = [s['t'] for s in shots] + [END]
credits = [{'t0': a['t'], 't1': shot_t[i + 1], 'text': CR[a['src']]} for i, a in enumerate(shots) if a['src'] in CR]
emph = ['marcelo', 'mantecon', 'nike', 'nationals', 'cheated', 'disqualified', 'real', 'eighth', 'fourth', 'senior',
        'abdi', 'hassan', 'dives', 'win', 'salute', 'cheating', 'rules', 'junior', 'record']
plan = {'face': 'work/face_final.mov', 'words': 'words_final.json', 'duration': END, 'emph': emph, 'shots': shots,
        'stats': stats, 'credits': credits,
        'poll': {'t': at('but hey shout'), 'question': 'DIVE FOR THE WIN|LEGIT?', 'options': ['YES', 'NO']},
        'output': 'out/nxn_mantecon_future.mp4'}
json.dump(plan, open(f'{H}/plan.json', 'w'), indent=1)
for a, b in zip(shot_t, shot_t[1:]):
    if b - a < 1.5 or b - a > 7: print('GAP', a, b, round(b - a, 1))
print(len(shots), 'shots; END', END)
