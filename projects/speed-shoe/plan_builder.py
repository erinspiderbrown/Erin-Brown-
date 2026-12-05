"""IShowSpeed's shoe (Balun Speedy 01) hot take (~1:18). v2 cinematic style: FX cards/parallax for the big beats, a split
whenever we're on his face, cine captions, no stickers except the end poll, no B-roll colour grade.
Facts (NOTES.md): Balun = Speed's own brand; Speedy 01 (SPD-01), announced Dec 2, 2026; $59.99; 11 colourways; balun.com
lists all as Coming Soon (release teased 12/7). 63M+ YouTube subscribers (Dec 2026). 10.35 (10.352) 100m in Speed Goes Pro,
Nov 22, 2026, unofficial (movement-started timing); coach Ato Boldon since ~Sep 2025."""
import json, re, os, sys
H = os.path.dirname(os.path.abspath(__file__))
SP = '/tmp/claude-0/s/582112885979/scratchpad/speed18'
W = json.load(open(f'{H}/words_final.json'))
TOK = [re.sub(r"[^a-z0-9.'\-*:$]", '', x['w'].lower()).rstrip('.,?').strip("'") for x in W]
B = lambda n: f'{H}/broll/{n}'
FXD = f'{SP}/fx'; os.makedirs(FXD, exist_ok=True)

def at(phrase, n=1):
    p = [re.sub(r"[^a-z0-9.'\-*:$]", '', q).rstrip('.,?').strip("'") for q in phrase.lower().split()]; k = 0
    for i in range(len(TOK) - len(p) + 1):
        if all(TOK[i + j] == p[j] for j in range(len(p))):
            k += 1
            if k == n: return round(W[i]['s'], 2)
    sys.exit(f'not found: {phrase}')

END = round(W[-1]['e'] + 1.6, 2)
full = lambda t, src, fx=0.5, fy=0.4, **k: {'type': 'full', 'start': round(t, 2), 'broll': {'src': src, 'ss': k.pop('ss', 0), 'focus': [fx, fy], **({'nograde': True} if k.pop('ng', False) else {})}, **k}
split = lambda t, src, fx=0.5, fy=0.4, **k: {'type': 'split', 'start': round(t, 2), 'broll': {'src': src, 'ss': k.pop('ss', 0), 'focus': [fx, fy]}, **k}
M = lambda kind, t, dur, **k: {'type': 'motion', 'kind': kind, 't': round(t, 2), 'dur': dur, **k}

KNEEL, BALL, FLIP, GLOBE, SHEET, FOOT, LAUNCH = (B(f'p{i}_hd.jpg') for i in range(1, 8))   # owner's campaign photos

fx = []
def FX(name, dur, **spec):
    out = f'{FXD}/{name}.mp4'; fx.append({'out': out, 'dur': round(dur + 0.3, 2), **spec}); return out

t_drop, t_look, t_pop, t_univ, t_which, t_so, t_yeezy, t_kid, t_fifty, t_esp, t_track, t_despite, t_yeah, t_they = (
    at('ishowspeed just dropped'), at('i was looking'), at('this is one of'), at("he's universally"), at('in which i make'),
    at("so why wouldn't"), at('i got yeezy'), at('and then you got'), at('for only like'), at('especially them red'),
    at('and also he coming'), at('despite the sport'), at('yeah man we'), at('and they only'))

segs = [
    full(0.0, FX('open', t_drop, effect='parallax', photo=FLIP, text='ISHOWSPEED', sub='SPEEDY 01 · BY BALUN', fx=0.5, fy=0.4,
                 ty=0.13, size=200, subj_scale=0.85, cy=0.62, sy=0.94), ng=True, transition='cut'),
    full(t_drop - 0.05, LAUNCH, 0.5, 0.3, transition='zoom'),
    split(t_look - 0.05, KNEEL, 0.4, 0.4),
    full(t_pop - 0.05, FX('subs', t_univ - t_pop, effect='title_card', bg_src=BALL, bg_t=0, title='63M+', sub='YOUTUBE SUBSCRIBERS',
         size=260, ty=0.42), ng=True, transition='whip:left'),
    split(t_univ - 0.05, BALL, 0.5, 0.45),
    split(t_which - 0.05, GLOBE, 0.45, 0.35),
    split(t_so - 0.05, SHEET, 0.5, 0.5),
    split(t_yeezy - 0.05, FOOT, 0.5, 0.35),
    full(t_kid - 0.05, GLOBE, 0.45, 0.4, transition='glitch'),
    full(t_fifty - 0.05, FX('price', t_esp - t_fifty, effect='title_card', bg_src=SHEET, bg_t=0, title='$59.99', sub='SPEEDY 01 · 11 COLORWAYS',
         size=260, ty=0.42), ng=True, transition='cut'),
    split(t_esp - 0.05, FLIP, 0.5, 0.5),
    full(t_track - 0.05, FX('track', t_despite - t_track, effect='result_card', bg_src=BALL, bg_t=0, event='SPEED ON THE TRACK', meet='COACH ATO BOLDON · SINCE SEP 2025',
         rows=[['', 'SPEED GOES PRO · 100M', 'NOV 22 · UNOFFICIAL · BOLT WATCHING', '10.35', None]], hi=0, t_rows=0.4), ng=True, transition='whip:up'),
    split(t_despite - 0.05, KNEEL, 0.4, 0.35),
    full(t_yeah - 0.05, FX('soon', t_they - t_yeah, effect='title_card', bg_src=LAUNCH, bg_t=0, title='COMING SOON', sub='BALUN.COM · ALL 11 COLORS',
         size=200, ty=0.42), ng=True, transition='zoom'),
    split(t_they - 0.05, LAUNCH, 0.5, 0.3),
]
gfx = [M('poll', t_they + 0.2, END - t_they - 0.2, question='WOULD YOU BUY THE SPEEDY 01?', options=['YES', 'NO'])]
emph = ['ISHOWSPEED', 'YEEZY', 'NIKE', '50', 'RED', 'TRACK', 'FIELD']
segs.sort(key=lambda s: s['start'])
json.dump(fx, open(f'{H}/fx.json', 'w'), indent=1)
os.makedirs(f'{SP}/out', exist_ok=True)
plan = {'workdir': f'{SP}/build', 'output': f'{SP}/out/speedshoe_v1.mp4', 'words': f'{H}/words_final.json', 'voice_ss': 0.0,
        'duration': END, 'face': {'src': f'{H}/work/face_tight.mov', 'focus': [0.5, 0.5]}, 'segments': segs, 'zooms': [],
        'graphics': gfx, 'caption_style': 'cine', 'caption_emph': emph, 'caption_accent': '#FFC83D', 'flash': False}
json.dump(plan, open(f'{H}/plan.json', 'w'), indent=1)
for a, b in zip(segs, segs[1:] + [{'start': END}]):
    if b['start'] - a['start'] < 1.5 or b['start'] - a['start'] > 9: print('GAP', a['start'], b['start'], round(b['start'] - a['start'], 1))
print(f"{len(segs)} segments, {sum(1 for s in segs if s['type']=='full')} full, {len(fx)} FX shots; END {END}")
