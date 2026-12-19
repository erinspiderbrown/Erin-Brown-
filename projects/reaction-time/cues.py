"""Scene windows + cue times for the 3D data scenes -> 3d/cues.json (same method as the Flo-Jo video)."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = {p['lab']: p for p in json.load(open('work/timeline.json'))}
W = json.load(open('work/words_final.json'))
norm = lambda s: re.sub(r'[^a-z0-9.]', '', s.lower()).strip('.')
def word(lab, text, nth=0):
    p = TL[lab]; hits = [w for w in W if p['t0'] - .05 <= w['s'] <= p['t1'] + .05 and norm(w['w']) == norm(text)]
    assert len(hits) > nth, (lab, text, [w['w'] for w in W if p['t0'] <= w['s'] <= p['t1']]); return hits[nth]['s']
SC = {
 'line': ('3c', '3c', {'line': ('3c', '0.100,')}),
 'rules': ('4a', '4c', {'a': ('4a', 'Before'), 'b': ('4b', 'From'), 'c': ('4c', 'one', 0)}),
 'christie': ('5a', '5a', {'t': ('5a', '0.086.')}),
 'dqs': ('5e', '5e', {'al': ('5e', '0.099.'), 'one': ('5e', 'One')}),
 'lab': ('6c', '6c', {'five': ('6c', '5'), 'one': ('6c', '1')}),
 'raise': ('7b', '7b', {'men': ('7b', '0.115'), 'women': ('7b', '0.119')}),
 'beijing': ('7c', '7c', {'men': ('7c', '0.166,'), 'women': ('7c', '0.189.')}),
 'berlin': ('8b', '8b', {'bolt': ('8b', '0.146.'), 'gay': ('8b', '0.144.'), 'won': ('8b', 'beat')}),
 'paris': ('8c', '8d', {'slow': ('8c', 'slowest'), 'kerley': ('8c', 'fastest,'), 'won': ('8d', '5')}),
 'share': ('8e', '8e', {'pct': ('8e', '9')}),
 'margin': ('9a', '9a', {'six': ('9a', '6'), 'twelve': ('9a', '12')}),
}
out = {}
for k, (a, b, cs) in SC.items():
    t0 = TL[a]['t0'] - .1; t1 = TL[b]['t1'] + .5
    out[k] = dict(start=round(t0, 3), dur=round(t1 - t0, 3), cues={c: round(word(*v) - t0, 3) for c, v in cs.items()})
json.dump(out, open('3d/cues.json', 'w'), indent=1)
for k, v in out.items(): print(k, v['start'], v['dur'], v['cues'])
