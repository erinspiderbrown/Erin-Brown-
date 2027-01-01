"""December indoor openers: "if you peaked for this December meet, your season is over" (~1:04).
Owner's talking head (4K, gently tightened to stay over 61 s), his Dec indoor 200 clip (RunnerSpace, 444x782 -> FSRCNN 2x blend,
split only), two indoor clips (540p / 720p -> 2x, split), two photos (split), Pexels vertical stock for full-screen."""
import json, re, os, sys
H = os.path.dirname(os.path.abspath(__file__))
SP = '/tmp/claude-0/-home-user-Erin-Brown-/353a917a-eedc-5fa9-9c7e-7d1a29f0affb/scratchpad'
W0 = json.load(open(f'{H}/work/words_tight.json')); W = []
for x in W0:                                   # join "y" + "'all," split by the transcriber
    if W and x['w'].startswith("'all"): W[-1] = {'w': W[-1]['w'] + x['w'], 's': W[-1]['s'], 'e': x['e']}
    else: W.append(dict(x))
json.dump(W, open(f'{H}/work/words_final.json', 'w'), indent=0)
TOK = [re.sub(r"[^a-z0-9.:'\-*]", '', x['w'].lower()).rstrip('.,?').strip("'") for x in W]
R = lambda n: f'{H}/raw/{n}.jpg'
B = lambda n: f'{H}/broll/{n}.mp4'
U = lambda n: f'{H}/work/{n}_up.mp4'


def at(phrase, n=1):
    p = [re.sub(r"[^a-z0-9.:'\-*]", '', q).rstrip('.,?').strip("'") for q in phrase.lower().split()]; k = 0
    for i in range(len(TOK) - len(p) + 1):
        if all(TOK[i + j] == p[j] for j in range(len(p))):
            k += 1
            if k == n: return round(W[i]['s'], 2)
    sys.exit(f'not found: {phrase}')


END = round(W[-1]['e'] + 3.0, 2)
full = lambda t, src, ss=0, fx=0.5, fy=0.4, **k: {'type': 'full', 'start': round(t, 2), 'broll': {'src': src, 'ss': ss, 'focus': [fx, fy]}, **k}
split = lambda t, src, ss=0, fx=0.5, fy=0.4, **k: {'type': 'split', 'start': round(t, 2), 'broll': {'src': src, 'ss': ss, 'focus': [fx, fy]}, **k}
M = lambda kind, t, dur, **k: {'type': 'motion', 'kind': kind, 't': round(t, 2), 'dur': dur, **k}
D = lambda kind, t, dur, **k: {'type': 'data', 'kind': kind, 't': round(t, 2), 'dur': dur, **k}

t_now, t_if, t_season, t_might, t_even, t_because, t_iknow, t_and, t_so, t_finna, t_or, t_skip, t_only, t_itis, t_and2, t_yall, t_but, t_revisit = (
    at('now let me'), at('if your ass'), at('your season is over'), at('you might go'), at('but even if'), at('because as a guy'),
    at('i know what'), at("and it's just"), at('so a lot'), at('finna peak'), at("or y'all been"), at('been skipping'), at('only showing up'),
    at('it is over'), at('and we all'), at("y'all know some"), at('but just know'), at('and we will'))

segs = [
    full(0.0, B('train'), 2.0, 0.5, 0.5, hit=True),                      # indoor track
    split(t_now - 0.05, U('clipB'), 2.0, 0.5, 0.5),
    full(t_season - 0.05, B('prep'), 0.5, 0.5, 0.45, hit=True),          # "your season is over"
    split(t_might - 0.05, R('photo1'), 0, 0.5, 0.35),
    split(t_even - 0.05, U('clipC'), 4.0, 0.5, 0.5),
    split(t_because - 0.05, U('clipA'), 7.0, 0.5, 0.5),                  # owner's December 200 win
    split(t_and - 0.05, U('clipA'), 22.0, 0.5, 0.5),
    full(t_so - 0.05, B('train'), 9.0, 0.5, 0.5),
    split(t_or - 0.05, B('tie'), 0.3, 0.5, 0.5),                         # spikes on
    split(t_skip - 0.05, B('blocks'), 30.0, 0.5, 0.55),
    split(t_only - 0.05, R('photo2'), 0, 0.72, 0.45),                    # block start
    full(t_itis - 0.05, B('blocks'), 60.0, 0.5, 0.5),
    split(t_yall - 0.05, U('clipC'), 12.0, 0.5, 0.5),
    split(t_but - 0.05, U('clipB'), 12.0, 0.5, 0.5),
    split(t_revisit - 0.05, U('clipA'), 26.0, 0.5, 0.5),
]

gfx = [
    M('keyword', 0.4, 2.4, text='FIRST MEET · DECEMBER'),
    M('keyword', t_if + 0.2, 2.6, text='TRAINED FOR DECEMBER?'),
    M('slam', t_season + 0.2, 1.9, text='SEASON OVER', hi=1, anchor='upper'),
    M('flow', t_might + 0.2, t_because - t_might - 0.4, items=['RUN DECENT', 'RUN CRAZY', "IT'S OVER"],
      times=[0.0, round(t_even - t_might, 2), round(at("it's over", 2) - t_might, 2)]),
    D('counter', t_because + 0.6, 3.6, value='20.79', unit='S', label='Erin Brown · 200m indoor', sub='December · The Podium, Spokane'),
    M('slam', t_and + 0.6, 1.8, text='NO BUSINESS', hi=1, anchor='upper'),
    M('keyword', t_finna, 2.2, text='PEAKING IN DECEMBER?'),
    M('board', t_or, t_itis - t_or + 0.2, title='SIGNS YOUR SEASON IS DONE', rows=[
        {'event': 'SPIKES FOR MONTHS', 'value': '✗'}, {'event': 'SKIPPING ACCELS', 'value': '✗'},
        {'event': 'SKIPPING HARD DAYS', 'value': '✗'}, {'event': 'ONLY BLOCK DAYS', 'value': '✗'}],
      times=[0.6, round(t_skip - t_or + 0.4, 2), round(at('or the hard') - t_or + 0.2, 2), round(t_only - t_or + 0.4, 2)]),
    M('slam', t_itis + 0.3, 1.9, text="IT'S OVER", hi=1, anchor='upper'),
    M('keyword', t_and2 + 0.2, 2.4, text='WE ALL KNOW ONE'),
    M('keyword', t_yall + 0.3, 2.0, text='TAG THEM BELOW'),
    M('keyword', t_but + 0.4, 3.0, text='OVER IN 2 WEEKS'),
    M('poll', t_revisit - 0.2, END - t_revisit + 0.2, question='DID YOU PEAK IN DECEMBER?', options=['YES', 'NO']),
]
zooms = [[t_iknow - 0.1, t_iknow + 1.2, 1.08], [t_and2 - 0.1, t_and2 + 1.2, 1.1]]

segs.sort(key=lambda s: s['start']); gfx.sort(key=lambda g: g['t'])
plan = {'workdir': f'{SP}/dec/build', 'output': f'{SP}/dec/out/dec_v1.mp4', 'words': f'{H}/work/words_final.json', 'voice_ss': 0.0,
        'duration': END, 'face': {'src': f'{H}/work/face_tight.mov', 'focus': [0.5, 0.5]}, 'segments': segs, 'zooms': zooms, 'graphics': gfx}
os.makedirs(f'{SP}/dec/out', exist_ok=True)
json.dump(plan, open(f'{H}/plan.json', 'w'), indent=1)
for a, b in zip(segs, segs[1:] + [{'start': END}]):
    if b['start'] - a['start'] < 1.5 or b['start'] - a['start'] > 9: print('GAP', a['start'], b['start'], round(b['start'] - a['start'], 1))
print(f"{len(segs)} segments, {sum(1 for s in segs if s['type']=='full')} full; {len(gfx)} graphics; END {END}")
