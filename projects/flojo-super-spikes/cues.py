"""Scene windows + cue times for the 3D scenes, from work/timeline.json and work/words_final.json -> 3d/cues.json.
Each scene starts at its first part's t0 - 0.1 s; a cue is the start of a spoken word (nth match inside the part), relative to the scene start."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = {p['lab']: p for p in json.load(open('work/timeline.json'))}
W = json.load(open('work/words_final.json'))
norm = lambda s: re.sub(r'[^a-z0-9.]', '', s.lower()).strip('.')
def word(lab, text, nth=0):
    p = TL[lab]; hits = [w for w in W if p['t0'] - .05 <= w['s'] <= p['t1'] + .05 and norm(w['w']) == norm(text)]
    assert len(hits) > nth, (lab, text, [w['w'] for w in W if p['t0'] <= w['s'] <= p['t1']]); return hits[nth]['s']
SC = {
 'records': ('1b', '1b', {'years': ('1b', '38'), 'r100': ('1b', '10.49'), 'r200': ('1b', '21.34'), 'nobody': ('1b', 'Nobody')}),
 'jump100': ('2c', '2c2', {'b96': ('2c', '10.96.'), 'b49': ('2c', '10.49.'), 'half': ('2c2', 'half'), 'tenth': ('2c2', 'tenth')}),
 'jump200': ('3b2', '3c', {'b96': ('3b2', '21.96.'), 'six': ('3b2', 'six'), 'legal': ('3c', 'legal'), 'clean': ('3c', 'clean.')}),
 'wind': ('4a', '4c', {'zero': ('4a', '0.0.'), 'qf2': ('4b', 'zero too'), 'plus5': ('4b', 'plus'), 'triple': ('4b', 'triple'), 'ff': ('4b', 'four, five'),
           'broke': ('4c', 'broke.'), 'phys': ('4c', 'physicist'), 'm72': ('4c', '10.72.')}),
 'list100': ('6b', '6b', {'sub': ('6b', '10.54'), 'eth': ('6b', '10.54', 1), 'closest': ('6b', 'closest')}),
 'list200': ('6c', '6c', {'sj': ('6c', '21.41,'), 'mjw': ('6c', '21.47'), 'ja': ('6c', '21.51.'), 'closing': ('6c', 'closing')}),
 'studies': ('7a', '7b', {'top100': ('7a', 'top'), 'w100': ('7b', "Women's"), 'w200': ('7b', "Women's", 1), 'top20': ('7b', '20'), 'men': ('7b', 'men')}),
 'proj': ('8a', '8b', {'w49': ('8a', '10.49'), 'p40': ('8a', '10.4'), 'p37': ('8a', '10.37.'), 'h34': ('8b', '200, 21.34'), 'p15': ('8b', '21.15.'), 'p09': ('8b', '21.09.')}),
 'legal': ('8c', '8d', {'math': ('8c', 'math.'), 'l61': ('8c', '10.61?'), 'shoes': ('8d', 'shoes'), 'p49': ('8d', '10.49,'), 'own': ('8d', 'own')}),
 'worst': ('9a', '9a', {'m72': ('9a', '10.72,'), 'p60': ('9a', '10.60.'), 'best': ('9a', 'best')}),
}
out = {}
for k, (a, b, cs) in SC.items():
    t0 = TL[a]['t0'] - .1; t1 = TL[b]['t1'] + .5
    out[k] = dict(start=round(t0, 3), dur=round(t1 - t0, 3), cues={c: round(word(*v) - t0, 3) for c, v in cs.items()})
json.dump(out, open('3d/cues.json', 'w'), indent=1)
for k, v in out.items(): print(k, v['start'], v['dur'], v['cues'])
