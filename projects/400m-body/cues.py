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
 'fuel': ('2b2', '2c', {'gone': ('2b2', 'half')}),
 'mj1': ('3b', '3b', {'a': ('3b', '43.18'), 'b': ('3b', '10.12.')}),
 'energy': ('3c', '3d', {'aer': ('3c', '40%'), 'over': ('3d', 'over')}),
 'vitals': ('3e', '3e', {'o2': ('3e', '94%'), 'hr': ('3e', '190')}),
 'ph': ('4c', '4c', {'after': ('4c', '6.6.')}),
 'mj2': ('5b', '5b', {'last': ('5b', '11.52.'), 'slower': ('5b', 'slower.')}),
 'wvn': ('5c', '5d', {'b': ('5c2', '9.8'), 'last': ('5c2', '12'), 'slower': ('5d', '2')}),
 'fatigue': ('7b', '7c', {'wc': ('7b', '23%'), 'reg': ('7b', '14%.')}),
 'lactate': ('8b', '8d', {'r100': ('8c', '11.'), 'r400': ('8c', '18.'), 'r800': ('8d', '800,'), 'r1500': ('8d', '1500.')}),
 'recovery': ('8e', '8e', {'jog': ('8e', 'light'), 'sit': ('8e', 'sitting')}),
}
out = {}
for k, (a, b, cs) in SC.items():
    t0 = TL[a]['t0'] - .1; t1 = TL[b]['t1'] + .5
    out[k] = dict(start=round(t0, 3), dur=round(t1 - t0, 3), cues={c: round(word(*v) - t0, 3) for c, v in cs.items()})
q0 = TL['9a']['t1'] - .3; out['quote'] = dict(start=round(q0, 3), dur=round(TL['9b']['t0'] - q0 + .2, 3), cues={})
json.dump(out, open('3d/cues.json', 'w'), indent=1)
for k, v in out.items(): print(k, v['start'], v['dur'], v['cues'])
