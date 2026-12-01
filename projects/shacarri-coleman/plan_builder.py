"""Sha'Carri Richardson & Christian Coleman reportedly leaving Star Athletics (~1:31). Jane format, with the 25 Nov 2026 rule:
no slam/keyword that repeats the captions; big text only for checked facts (boards, data, pin, poll, podcast badge).
Facts (NOTES.md): move is a REPORT (X post 26 Nov 2026, EssentiallySports: unconfirmed). Coleman joined Dennis Mitchell / Star
Athletics July 2024 (prev. coach Tim Hall: Tennessee, Kentucky). Coleman 2019 world champ 9.76 (Doha); 2025 DL final Zurich 1st 9.97;
2026 SB 9.90. Sha'Carri: Carter HS (Dallas) -> LSU 2019 (NCAA 10.75) -> pro with Mitchell 2019; 2023 world champ 10.65; Paris 2024
silver 10.87; 2026 US champion 10.77; Athlos London 18 Sep 2026 1st 10.80 (meet record). Worlds Beijing Sep 2027; LA Olympics Jul 2028."""
import json, re, os, sys
H = os.path.dirname(os.path.abspath(__file__))
SP = '/tmp/claude-0/-home-user-Erin-Brown-/44aa0cd6-8023-5301-82fa-277e8bea228e/scratchpad/shacarri16'
W = json.load(open(f'{H}/words_final.json'))
TOK = [re.sub(r"[^a-z0-9.'\-*:]", '', x['w'].lower()).rstrip('.,?').strip("'") for x in W]
B = lambda n: f'{H}/broll/{n}'

def at(phrase, n=1):
    p = [re.sub(r"[^a-z0-9.'\-*:]", '', q).rstrip('.,?').strip("'") for q in phrase.lower().split()]; k = 0
    for i in range(len(TOK) - len(p) + 1):
        if all(TOK[i + j] == p[j] for j in range(len(p))):
            k += 1
            if k == n: return round(W[i]['s'], 2)
    sys.exit(f'not found: {phrase}')

END = round(W[-1]['e'] + 1.8, 2)
full = lambda t, src, fx=0.5, fy=0.4, **k: {'type': 'full', 'start': round(t, 2), 'broll': {'src': src, 'ss': k.pop('ss', 0), 'focus': [fx, fy]}, **k}
split = lambda t, src, fx=0.5, fy=0.4, **k: {'type': 'split', 'start': round(t, 2), 'broll': {'src': src, 'ss': k.pop('ss', 0), 'focus': [fx, fy]}, **k}
M = lambda kind, t, dur, **k: {'type': 'motion', 'kind': kind, 't': round(t, 2), 'dur': dur, **k}
D = lambda kind, t, dur, **k: {'type': 'data', 'kind': kind, 't': round(t, 2), 'dur': dur, **k}

SHA, COLE, FLOWERS = B('p1.jpg'), B('p2.jpg'), B('p3.jpg')
INT = B('interview.mov')                       # their 1080p sit-down interview (B-roll inside it too)
RACE, RACE2, FINISH = B('athlosA_hd.mp4'), B('athlosB_hd.mp4'), B('athlosF_hd.mp4')   # Athlos London 2026, upscaled from 720p

t_star, t_less, t_this, t_only, t_since = at('star athletics'), at('we less than'), at('this is christian'), at('he only been'), at("but since he's")
t_guest = next(x['s'] for x in W if x.get('guest')); t_seen = at("we've seen christian")
t_south, t_kent, t_hall, t_did, t_came, t_first, t_better = (at('when he was at'), at('i think it was'), at('carolina coach hall'), at('and then he did'),
    at('came to star'), at('the first year'), at('did a little bit'))
t_never, t_carter, t_fresh, t_dallas, t_melissa, t_comp, t_know, t_next, t_change, t_dolo = (at("but we ain't"), at('from carter'), at('fresh out of'),
    at('so her moving'), at('and melissa them'), at('they got high'), at("know how what"), at('these next two'), at('is this change'), at('is that good'))

segs = [
    full(0.0, SHA, 0.5, 0.3, hit=True),
    split(t_star - 0.05, COLE, 0.5, 0.3),
    split(t_less - 0.05, FLOWERS, 0.6, 0.3),
    full(t_this - 0.05, COLE, 0.5, 0.25, hit=True),
    split(t_only - 0.05, INT, 0.62, 0.4, ss=35.3),
    split(t_since - 0.05, INT, 0.3, 0.45, ss=1.0),
    split(t_guest, INT, 0.45, 0.4, ss=44.0),
    split(t_guest + 4.6, SHA, 0.5, 0.35),
    split(t_seen - 0.05, COLE, 0.5, 0.35),
    split(t_kent - 0.05, INT, 0.62, 0.4, ss=36.2),
    split(t_did - 0.05, COLE, 0.5, 0.25),
    split(t_first - 0.05, INT, 0.3, 0.45, ss=2.5),
    full(t_never - 0.05, FLOWERS, 0.6, 0.35, hit=True),
    split(t_carter - 0.05, SHA, 0.5, 0.3),
    split(t_fresh - 0.05, FINISH, 0.5, 0.45),
    split(t_dallas - 0.05, INT, 0.3, 0.4, ss=58.0),
    split(t_melissa - 0.05, RACE2, 0.55, 0.4),
    split(t_comp + 1.2, INT, 0.55, 0.35, ss=40.0),
    split(t_know - 0.05, FLOWERS, 0.55, 0.45),
    full(t_next - 0.05, SHA, 0.5, 0.35),
    split(t_change - 0.05, RACE, 0.6, 0.45),
]
gfx = [
    M('board', 0.4, t_less - 0.5, title='REPORTED: LEAVING STAR ATHLETICS',
      rows=[{'event': "SHA'CARRI · SINCE", 'value': '2019'}, {'event': 'COLEMAN · SINCE', 'value': '2024'}], times=[0.4, 1.2]),
    M('board', t_less, t_this - t_less - 0.1, title='NEXT TWO YEARS',
      rows=[{'event': 'WORLDS · BEIJING', 'value': 'SEP 2027'}, {'event': 'OLYMPICS · LA', 'value': 'JUL 2028'}], times=[0.3, 1.0]),
    M('board', t_only, t_guest - t_only - 0.3, title='COLEMAN AT STAR ATHLETICS',
      rows=[{'event': 'JOINED', 'value': 'JUL 2024'}, {'event': 'TIME THERE', 'value': '2 YRS 4 MO'}], times=[0.3, 1.1]),
    M('podcast', t_guest + 0.3, 3.4, text="SHA'CARRI RICHARDSON", tag='ON TRAINING WITH COLEMAN'),
    M('board', t_south, t_did - t_south - 0.2, title="COLEMAN'S COACHES",
      rows=[{'event': 'TIM HALL · TENN./KY.', 'value': 'TO 2024'}, {'event': 'DENNIS MITCHELL', 'value': '2024–26'}], times=[0.4, t_hall - t_south + 0.6]),
    D('counter', t_did + 0.4, round(t_first - t_did - 0.5, 2), value='9.76', unit='SEC', label='Coleman · 2019 world champion', sub='Doha 100m'),
    M('board', t_first, t_never - t_first - 0.2, title='COLEMAN AT STAR',
      rows=[{'event': '2025 · DL FINAL', 'value': '1ST'}, {'event': '2026 · SEASON BEST', 'value': '9.90'}], times=[0.3, t_better - t_first + 0.3]),
    M('board', t_carter, t_dallas - t_carter - 0.2, title="SHA'CARRI'S PATH",
      rows=[{'event': 'CARTER HIGH SCHOOL', 'value': 'DALLAS'}, {'event': 'LSU · NCAA CHAMP', 'value': '10.75'},
            {'event': 'STAR ATHLETICS', 'value': '2019'}], times=[0.2, at('to lsu') - t_carter + 0.2, at('star athletics fresh') - t_carter + 0.2]),
    M('pin', t_dallas + 0.4, 3.4, text='DALLAS, TX', sub='REPORTED NIKE GROUP · NOT CONFIRMED'),
    M('board', t_melissa - 0.3, t_know - t_melissa - 0.2, title='ATHLOS LONDON · SEP 2026',
      rows=[{'event': '1ST · MEET RECORD', 'value': '10.80'}], times=[0.4]),
    M('board', t_next, t_change - t_next - 0.1, title="SHA'CARRI · BIG STAGES",
      rows=[{'event': '2023 WORLDS · GOLD', 'value': '10.65'}, {'event': 'PARIS 2024 · SILVER', 'value': '10.87'},
            {'event': '2026 US CHAMPION', 'value': '10.77'}], times=[0.3, 1.0, 1.7]),
    M('poll', t_change, END - t_change, question="IS THE MOVE GOOD FOR SHA'CARRI?", options=['YES', 'NO']),
]
zooms = [[t_never - 0.1, t_never + 1.4, 1.1], [t_know - 0.1, t_know + 1.4, 1.08], [t_dolo - 0.1, t_dolo + 1.3, 1.12]]
segs.sort(key=lambda s: s['start']); gfx.sort(key=lambda g: g['t'])
os.makedirs(f'{SP}/out', exist_ok=True)
plan = {'workdir': f'{SP}/build', 'output': f'{SP}/out/shacarri_v1.mp4', 'words': f'{H}/words_final.json', 'voice_ss': 0.0,
        'duration': END, 'face': {'src': f'{H}/work/aroll.mov', 'focus': [0.5, 0.5]}, 'segments': segs, 'zooms': zooms, 'graphics': gfx}
json.dump(plan, open(f'{H}/plan.json', 'w'), indent=1)
for a, b in zip(segs, segs[1:] + [{'start': END}]):
    if b['start'] - a['start'] < 1.5 or b['start'] - a['start'] > 9: print('GAP', a['start'], b['start'], round(b['start'] - a['start'], 1))
for a, b in zip(gfx, gfx[1:]):
    if b['t'] < a['t'] + a['dur'] - 0.1: print('OVERLAP', a.get('text', a.get('title', a.get('label'))), '|', b.get('text', b.get('title', b.get('label'))))
print(f"{len(segs)} segments, {sum(1 for s in segs if s['type']=='full')} full; {len(gfx)} graphics; END {END}")
