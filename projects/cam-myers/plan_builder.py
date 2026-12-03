"""Cam Myers racing again in December (~1:13). First video in the v2 cinematic style for this chat (owner chose it, 1 Dec 2026):
FX shots (editor/cinefx.py via fx.json) and full-screen photos for the big beats, a split whenever we're on his face, cine
captions, no stickers (only checked-fact cards and the end poll), no B-roll colour grade (hard rule after Whelpton).
Facts (NOTES.md): b. 9 Jun 2006 (20). 2026: Paris DL 1500 1st 3:28.00 (Oceanian rec, 28 Jun); Pre Bowerman Mile 1st 3:46.06
(4 Jul); Commonwealth Games mile silver 3:55.26 (1 Aug); DL Final Brussels 1500 1st 3:30.14 (4 Sep); last race Ultimate
Championship Budapest 1500 2nd 3:29.68 (13 Sep). Zatopek:10 Fri 11 Dec 2026, Lakeside Stadium, Melbourne (his event unconfirmed).
Worlds Beijing Sep 2027; LA Olympics 2028."""
import json, re, os, sys, subprocess
H = os.path.dirname(os.path.abspath(__file__))
SP = '/tmp/claude-0/-home-user-Erin-Brown-/44aa0cd6-8023-5301-82fa-277e8bea228e/scratchpad/cam17'
W = json.load(open(f'{H}/words_final.json'))
TOK = [re.sub(r"[^a-z0-9.'\-*:]", '', x['w'].lower()).rstrip('.,?').strip("'") for x in W]
B = lambda n: f'{H}/broll/{n}'
FXD = f'{SP}/fx'; os.makedirs(FXD, exist_ok=True)

def at(phrase, n=1):
    p = [re.sub(r"[^a-z0-9.'\-*:]", '', q).rstrip('.,?').strip("'") for q in phrase.lower().split()]; k = 0
    for i in range(len(TOK) - len(p) + 1):
        if all(TOK[i + j] == p[j] for j in range(len(p))):
            k += 1
            if k == n: return round(W[i]['s'], 2)
    sys.exit(f'not found: {phrase}')

END = round(W[-1]['e'] + 1.6, 2)
full = lambda t, src, fx=0.5, fy=0.4, **k: {'type': 'full', 'start': round(t, 2), 'broll': {'src': src, 'ss': k.pop('ss', 0), 'focus': [fx, fy], **({'nograde': True} if k.pop('ng', False) else {})}, **k}
split = lambda t, src, fx=0.5, fy=0.4, **k: {'type': 'split', 'start': round(t, 2), 'broll': {'src': src, 'ss': k.pop('ss', 0), 'focus': [fx, fy]}, **k}
M = lambda kind, t, dur, **k: {'type': 'motion', 'kind': kind, 't': round(t, 2), 'dur': dur, **k}

POSTER, BRU1, BRU2, CWG, FLAG = (B(f'p{i}_hd.jpg') for i in range(1, 6))   # owner's photos (upscaled from ~1206 px)

t_this, t_he, t_show, t_did, t_but, t_yeah, t_cam, t_said, t_so, t_what, t_maybe, t_world, t_inj, t_plan = (
    at('this is probably'), at('he had take'), at("he'll show up"), at('he did really well'), at('but i feel'), at("yeah, it's like"),
    at('cameron myers decided'), at('he said, you know'), at("so he's about"), at('what kind of'), at('maybe my boy'),
    at('world championships next'), at('probably being injured'), at('so maybe his plan'))

fx = []
def FX(name, dur, **spec):
    out = f'{FXD}/{name}.mp4'; fx.append({'out': out, 'dur': round(dur + 0.3, 2), **spec}); return out

segs = [
    full(0.0, FX('open', t_this, effect='parallax', photo=FLAG, text='CAM MYERS', sub='20 · AUSTRALIA', fx=0.5, fy=0.2, ty=0.12, size=210,
                 subj_scale=0.84, cy=0.75, sy=0.94), ng=True, transition='cut'),
    split(t_this - 0.05, BRU1, 0.62, 0.35),
    split(t_he - 0.05, CWG, 0.5, 0.3),
    split(t_show - 0.05, BRU2, 0.55, 0.3),
    full(t_did - 0.05, FX('season', t_but - t_did, effect='result_card', bg_src=BRU2, bg_t=0, event='2026 SEASON', meet='DIAMOND LEAGUE · PRE CLASSIC',
         rows=[['1', 'PARIS DL · 1500M', 'JUN 28 · OCEANIAN RECORD', '3:28.00', None],
               ['1', 'PRE CLASSIC · MILE', 'JUL 4 · EUGENE', '3:46.06', None],
               ['1', 'DL FINAL · 1500M', 'SEP 4 · BRUSSELS', '3:30.14', None]], hi=2, t_rows=0.4), ng=True, transition='whip:left'),
    split(t_but - 0.05, BRU1, 0.4, 0.35),
    full(t_yeah - 0.05, FX('cwg', t_cam - t_yeah, effect='parallax', photo=CWG, text='SILVER', sub='COMMONWEALTH GAMES MILE · 3:55.26',
         fx=0.5, fy=0.25, ty=0.13, size=240, subj_scale=0.86, cy=0.75, sy=0.94), ng=True, transition='zoom'),
    full(t_cam - 0.05, FX('last', t_said - t_cam, effect='result_card', bg_src=BRU1, bg_t=0, event='LAST RACE: SEP 13', meet='ULTIMATE CHAMPIONSHIP · BUDAPEST',
         rows=[['2', 'CAM MYERS · 1500M', 'BEHIND JOSH KERR (3:29.35)', '3:29.68', None]], hi=0, t_rows=0.4), ng=True, transition='cut'),
    split(t_said - 0.05, FLAG, 0.5, 0.3),
    {'type': 'full', 'start': round(t_so - 0.05, 2), 'transition': 'glitch', 'broll': {'src': POSTER, 'ss': 0, 'fit': 'frame', 'crop': [2566, 2566, 0, 300],
     'top': {'src': FLAG, 'focus': [0.5, 0.25]}, 'bottom': {'src': BRU2, 'focus': [0.5, 0.6]}}},
    full(t_what - 0.05, FX('zatopek', t_maybe - t_what, effect='title_card', bg_src=BRU2, bg_t=0, title='DECEMBER 11', sub='ZÁTOPEK:10 · MELBOURNE',
         size=210, ty=0.42), ng=True, transition='cut'),
    split(t_maybe - 0.05, CWG, 0.5, 0.35),
    full(t_world - 0.05, FX('la28', t_inj - t_world, effect='title_card', bg_src=FLAG, bg_t=0, title='LA 2028', sub='AFTER WORLDS · BEIJING SEP 2027',
         size=240, ty=0.42), ng=True, transition='whip:up'),
    split(t_inj - 0.05, BRU1, 0.62, 0.35),
    split(t_plan - 0.05, FLAG, 0.5, 0.3),
]
gfx = [M('poll', t_plan + 0.2, END - t_plan - 0.2, question='RACING IN DECEMBER: SMART OR A MISTAKE?', options=['SMART', 'MISTAKE'])]
emph = ['CAM', 'MYERS', 'CAMERON', 'AUSTRALIA', 'MARCH', 'APRIL', 'DECEMBER', '2028', 'PERIODIZATION']
segs.sort(key=lambda s: s['start'])
json.dump(fx, open(f'{H}/fx.json', 'w'), indent=1)
os.makedirs(f'{SP}/out', exist_ok=True)
plan = {'workdir': f'{SP}/build', 'output': f'{SP}/out/cam_v1.mp4', 'words': f'{H}/words_final.json', 'voice_ss': 0.0,
        'duration': END, 'face': {'src': f'{H}/work/face_tight.mov', 'focus': [0.5, 0.5]}, 'segments': segs, 'zooms': [],
        'graphics': gfx, 'caption_style': 'cine', 'caption_emph': emph, 'caption_accent': '#FFC83D', 'flash': False}
json.dump(plan, open(f'{H}/plan.json', 'w'), indent=1)
for a, b in zip(segs, segs[1:] + [{'start': END}]):
    if b['start'] - a['start'] < 1.5 or b['start'] - a['start'] > 9: print('GAP', a['start'], b['start'], round(b['start'] - a['start'], 1))
print(f"{len(segs)} segments, {sum(1 for s in segs if s['type']=='full')} full, {len(fx)} FX shots; END {END}")
