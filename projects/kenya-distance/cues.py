"""Scene windows + cue times for the 3D data scenes -> 3d/cues.json (Kenya distance)."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = {p['lab']: p for p in json.load(open('work/timeline.json'))}
W = json.load(open('work/words_final.json'))
norm = lambda s: re.sub(r'[^a-z0-9.]', '', s.lower()).strip('.')
def word(lab, text, nth=0):
    p = TL[lab]; hits = [w for w in W if p['t0'] - .05 <= w['s'] <= p['t1'] + .05 and norm(w['w']) == norm(text)]
    assert len(hits) > nth, (lab, text, [w['w'] for w in W if p['t0'] <= w['s'] <= p['t1']]); return hits[nth]['s']
SC = {
 'steeple': ('2a', '2b', {'eleven': ('2a', '11'), 'nine': ('2b', '9')}),
 'xc': ('2c', '2c', {'n': ('2c', '18')}),
 'kalenjin': ('3a', '3b', {'pop': ('3a', '13%'), 'intl': ('3b', '3'), 'nandi': ('3b', 'half')}),
 'blood': ('4a2', '4a2', {'a': ('4a2', 'scientists'), 'b': ('4a2', 'blood')}),
 'altitude': ('4b', '4b', {'t': ('4b', '13')}),
 'school': ('6a', '6a', {'a': ('6a', '81%'), 'b': ('6a', '22%')}),
 'boys': ('6c', '6c', {'a': ('6c', '62'), 'b': ('6c', '47')}),
 'carbs': ('7a', '7a', {'t': ('7a', 'three')}),
 'money': ('7b', '7b', {'a': ('7b', '$150,000'), 'b': ('7b', '70')}),
 'colm': ('8b', '8b', {'t': ('8b', '10')}),
 'london': ('9b', '9b', {'a': ('9b', '1:59:30'), 'b': ('9b', '1:59:41')}),
 'kiptum': ('9c', '9c', {'t': ('9c', '2:00:35')}),
 'women': ('9d', '9d', {'a': ('9d', '1500'), 'b': ('9d', 'Chebet')}),
 'doping': ('10a', '10a', {'t': ('10a', '100')}),
}
out = {}
for k, (a, b, cs) in SC.items():
    t0 = TL[a]['t0'] - .1; t1 = TL[b]['t1'] + .5
    out[k] = dict(start=round(t0, 3), dur=round(t1 - t0, 3), cues={c: round(word(*v) - t0, 3) for c, v in cs.items()})
json.dump(out, open('3d/cues.json', 'w'), indent=1)
for k, v in out.items(): print(k, v['start'], v['dur'], v['cues'])
