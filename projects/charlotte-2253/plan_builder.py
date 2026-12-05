"""Charlotte Ehioghae, 22.53 at 15 (~1:29). v2 cinematic style: fact cards for the big beats, a split whenever we're on
his face, cine captions, no stickers except the end poll, no colour grade.
Facts (NOTES.md): 2026 Australian All Schools, WA Athletics Stadium, Perth, Fri 4 Dec 2026, U16 girls 200m: 22.53 (+1.7).
Australian U20 record (Raelene Boyle 22.74, Mexico City 1968). 8th on the Australian all-time list (Hewitt 22.52 7th;
Torrie Lewis 22.56, Tokyo 2025). Born 22 Nov 2011. Day-1 100m winds: U18 boys +2.5 (Lubenda 10.11), U18 girls +1.9 (Taber 11.41).
Brisbane Apr 2026 Aus Junior Champs U16 200m: 23.07 (+0.3). Aus record: Gainsford-Taylor 22.23 (1997). 7th fastest U18 ever (world)."""
import json, re, os, sys
H = os.path.dirname(os.path.abspath(__file__))
SP = '/tmp/claude-0/s/582112885979/scratchpad/new19'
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

END = round(W[-1]['e'] + 3.0, 2)
full = lambda t, src, fx=0.5, fy=0.4, **k: {'type': 'full', 'start': round(t, 2), 'broll': {'src': src, 'ss': k.pop('ss', 0), 'focus': [fx, fy], **({'nograde': True} if k.pop('ng', False) else {})}, **k}
split = lambda t, src, fx=0.5, fy=0.4, **k: {'type': 'split', 'start': round(t, 2), 'broll': {'src': src, 'ss': k.pop('ss', 0), 'focus': [fx, fy], **({'nograde': True} if k.pop('ng', False) else {})}, **k}
M = lambda kind, t, dur, **k: {'type': 'motion', 'kind': kind, 't': round(t, 2), 'dur': dur, **k}

CLIP = f'{H}/raw/clip1.mp4'                     # owner's broadcast clip (vertical, soft: split only)
FINISH, RACE = B('p1.jpg'), B('race_ia_hd.jpg')  # owner's finish photo (Brisbane); Inside Athletics photo of the 22.53

fx = []
def FX(name, dur, **spec):
    out = f'{FXD}/{name}.mp4'; fx.append({'out': out, 'dur': round(dur + 0.3, 2), **spec}); return out

t_fast, t_mind, t_gout, t_got, t_look, t_but, t_earlier, t_know, t_can, t_tell, t_went, t_not, t_faster, t_run, t_girl, t_hey, t_hope, t_might, t_bl = (
    at('ran the fastest'), at('now mind you'), at('just like gout'), at('she got a what'), at('if you look at'),
    at('but she actually'), at('she ran a 200 earlier'), at('now i know'), at('can she actually'), at('i can tell'),
    at('and she went out'), at('and not even just'), at("she's faster than"), at('and she run about'), at('so if you got'),
    at('hey, man'), at('i just hope'), at('and she might'), at('bottom line', 2))

segs = [
    split(0.0, FX('open', t_fast, effect='freeze_pop', src=CLIP, t=45.0, title='EHIOGHAE', sub='15 · WESTERN AUSTRALIA',
                  fx=0.5, fy=0.3, ty=0.30, title_size=210, sy=0.88, frame=[1080, 960], largest=True), ng=True, transition='cut'),
    full(t_fast - 0.05, FX('record', t_mind - t_fast, effect='result_card', bg_src=RACE, bg_t=0, event='AUSTRALIAN U20 RECORD',
         meet='ALL SCHOOLS · PERTH · DEC 4, 2026', rows=[['', 'RAELENE BOYLE', 'MEXICO CITY 1968 · AGE 17', '22.74', None],
                                                         ['', 'C. EHIOGHAE', 'U16 200M · AGE 15', '22.53', '+1.7']],
         hi=1, t_rows=0.4), ng=True, transition='whip:left'),
    split(t_mind - 0.05, CLIP, 0.5, 0.45, ss=9.0),
    split(t_gout - 0.05, CLIP, 0.5, 0.5, ss=22.0),
    split(t_got - 0.05, CLIP, 0.5, 0.55, ss=33.0),
    full(t_look - 0.05, FX('winds', at('but somehow these') - t_look, effect='result_card', bg_src=CLIP, bg_t=12, event='DAY 1 · 100M WINDS',
         meet='ALL SCHOOLS · PERTH · DEC 4', rows=[['', 'U18 BOYS 100M', 'LUBENDA 10.11 · AIDED', '+2.5', None],
                                                  ['', 'U18 GIRLS 100M', 'TABER 11.41 · LEGAL', '+1.9', None]],
         hi=0, t_rows=0.5), ng=True, transition='zoom'),
    split(at('but somehow these') - 0.05, CLIP, 0.5, 0.5, ss=26.0),
    split(t_but - 0.05, FINISH, 0.5, 0.3),
    full(t_earlier - 0.05, FX('brisbane', t_know - t_earlier, effect='result_card', bg_src=FINISH, bg_t=0, event='HER LAST 200 TITLE',
         meet='AUS JUNIOR CHAMPS · BRISBANE · APR 2026', rows=[['1', 'C. EHIOGHAE', 'U16 200M · AGE 14', '23.07', '+0.3 · LEGAL']],
         hi=0, t_rows=0.4), ng=True, transition='cut'),
    split(t_know - 0.05, RACE, 0.45, 0.3),
    split(t_can - 0.05, CLIP, 0.5, 0.5, ss=6.0),
    split(t_tell - 0.05, CLIP, 0.5, 0.35, ss=66.0),
    split(t_went - 0.05, CLIP, 0.5, 0.35, ss=39.0),
    split(t_not - 0.05, FINISH, 0.5, 0.3),
    full(t_faster - 0.05, FX('alltime', t_run - t_faster, effect='result_card', bg_src=RACE, bg_t=0, event='AUSTRALIA ALL-TIME',
         meet='WOMEN · 200M · SENIORS INCLUDED', rows=[['7', 'LAUREN HEWITT', '2000', '22.52', None],
                                                      ['8', 'C. EHIOGHAE', '2026 · AGE 15', '22.53', None],
                                                      ['9', 'TORRIE LEWIS', 'TOKYO 2025 · PB', '22.56', None]],
         hi=1, t_rows=0.5), ng=True, transition='whip:up'),
    split(t_run - 0.05, CLIP, 0.5, 0.5, ss=51.0),
    full(t_girl - 0.05, FX('u18', t_hey - t_girl, effect='title_card', bg_src=CLIP, bg_t=69, title='22.53', sub='7TH FASTEST U18 EVER · WORLD',
         size=260, ty=0.42), ng=True, transition='cut'),
    split(t_hey - 0.05, CLIP, 0.5, 0.35, ss=69.0),
    split(t_hope - 0.05, CLIP, 0.5, 0.35, ss=0.3),
    full(t_might - 0.05, FX('ausrec', t_bl - t_might, effect='title_card', bg_src=RACE, bg_t=0, title='22.23',
         sub='AUSTRALIAN RECORD · GAINSFORD-TAYLOR 1997', size=260, ty=0.42), ng=True, transition='zoom'),
    split(t_bl - 0.05, RACE, 0.45, 0.3),
]
gfx = [M('poll', t_bl + 0.3, END - t_bl - 0.3, question='WILL SHE BREAK 22.23?', options=['YES', 'NO'])]
emph = ['EHIOGHAE', 'AUSTRALIA', 'AUSTRALIAN', '22.5', '1.7', 'LEGAL', '23', 'TORRIE', 'LEWIS', '15', '20.7', 'SENIORS']
segs.sort(key=lambda s: s['start'])
json.dump(fx, open(f'{H}/fx.json', 'w'), indent=1)
os.makedirs(f'{SP}/out', exist_ok=True)
plan = {'workdir': f'{SP}/build', 'output': f'{SP}/out/charlotte2253_v1.mp4', 'words': f'{H}/words_final.json', 'voice_ss': 0.0,
        'duration': END, 'face': {'src': f'{H}/work/face_tight.mov', 'focus': [0.5, 0.5]}, 'segments': segs, 'zooms': [],
        'graphics': gfx, 'caption_style': 'cine', 'caption_emph': emph, 'caption_accent': '#FFC83D', 'flash': False}
json.dump(plan, open(f'{H}/plan.json', 'w'), indent=1)
for a, b in zip(segs, segs[1:] + [{'start': END}]):
    if b['start'] - a['start'] < 1.5 or b['start'] - a['start'] > 9: print('GAP', a['start'], b['start'], round(b['start'] - a['start'], 1))
print(f"{len(segs)} segments, {sum(1 for s in segs if s['type']=='full')} full, {len(fx)} FX shots; END {END}")
