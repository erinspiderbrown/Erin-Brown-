"""Scene windows + cue times for the 3D data scenes -> 3d/cues.json (erase the records)."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = {p['lab']: p for p in json.load(open('work/timeline.json'))}
W = json.load(open('work/words_final.json'))
norm = lambda s: re.sub(r'[^a-z0-9.]', '', s.lower()).strip('.')
def word(lab, text, nth=0):
    p = TL[lab]; hits = [w for w in W if p['t0'] - .05 <= w['s'] <= p['t1'] + .05 and norm(w['w']) == norm(text)]
    assert len(hits) > nth, (lab, text, [w['w'] for w in W if p['t0'] <= w['s'] <= p['t1']]); return hits[nth]['s']
SC = {
 'oldest': ('1a', '1a', {'t': ('1a', '1983.')}, ('1a', '1983.', .7)),
 'helsinki': ('2b', '2b', {'a': ('2b', 'won'), 'b': ('2b', '48')}),
 'list80s': ('2c', '2d', {'r1': ('2c', 'only'), 'r2': ('2c', '47.60'), 'r3': ('2d', '1986.'), 'r4': ('2d', '1987.'), 'r5': ('2d', '1988.')}),
 'files': ('4b', '4b', {'t': ('4b', '150')}),
 'plan': ('6b', '6c', {'a': ('6b', '2005'), 'b': ('6c', 'half')}),
 'tokyo': ('7a', '7a', {'a': ('7a', 'Tokyo,'), 'b': ('7a', '47.78')}),
 'ghost400': ('7b', '7b', {'go': ('7b', '0.18')}),
 'werro': ('7d', '7d', {'a': ('7d', '1:53.70'), 'b': ('7d', '0.42')}),
 'ghost800': ('7e', '7e', {'go': ('7e', 'These')}),
}
out = {}
for k, (a, b, cs, *ov) in SC.items():
    t0 = (word(*ov[0][:2]) - ov[0][2]) if ov else TL[a]['t0'] - .1; t1 = TL[b]['t1'] + .5
    cu = {c: round(word(*v) - t0, 3) for c, v in cs.items()}
    if k == 'ghost400': cu['go'] = round(max(.4, cu['go'] - 40 / 8.0), 3)     # leader reaches the line on "0.18"
    if k == 'ghost800': cu['go'] = .5
    out[k] = dict(start=round(t0, 3), dur=round(t1 - t0, 3), cues=cu)
json.dump(out, open('3d/cues.json', 'w'), indent=1)
for k, v in out.items(): print(k, v['start'], v['dur'], v['cues'])
