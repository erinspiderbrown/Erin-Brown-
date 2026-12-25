"""Scene windows + cue times for the 3D scenes, from work/timeline.json and work/words_final.json -> 3d/cues.json.
Each scene starts at its first part's t0 - 0.1 s; a cue is the start of a spoken word (first match after the part starts), relative to the scene start."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = {p['lab']: p for p in json.load(open('work/timeline.json'))}
W = json.load(open('work/words_final.json'))
norm = lambda s: re.sub(r'[^a-z0-9.]', '', s.lower()).strip('.')
def word(lab, text, nth=0):
    p = TL[lab]; hits = [w for w in W if p['t0'] - .05 <= w['s'] <= p['t1'] + .05 and norm(w['w']) == norm(text)]
    assert len(hits) > nth, (lab, text, [w['w'] for w in W if p['t0'] <= w['s'] <= p['t1']]); return hits[nth]['s']
SC = {   # scene: (first part, last part, {cue: (part, word, nth)})
 'record': ('1c', '1d', {'run': ('1c', '19.32'), 'years': ('1c', '26'), 'lyles': ('1c', 'Lyles'), 'clock32': ('1d', '19.32'), 'flip': ('1d', '19.31'), 'bbc': ('1d', 'BBC')}),
 'wr200': ('2b', '2d', {'twice': ('2b', 'twice'), 'trials': ('2b', '19.66'), 'oly': ('2b', '19.32'), 'third': ('2c', 'third'), 'h34': ('2c', '34'), 'second': ('2c2', 'second'), 'split': ('2c2', '9.20'), 'gold': ('2d', 'gold'), 'ham': ('2d', 'hamstring')}),
 'seville': ('3a', '3b', {'go': ('3a', '1999'), 'wr': ('3a', '43.18'), 'reyn': ('3a', 'Reynolds\''), 'eleven': ('3a', '11'), 's200': ('3b', '21.22'), 's400': ('3b', '11.52'), 'age': ('3b', '31')}),
 'span': ('4a', '4c', {'stood': ('4a', '19.32'), 'twelve': ('4a', '12'), 'bolt': ('4a', '19.30'), 'two': ('4a', 'by'), 'r400': ('4b', '43.49'), 'r300': ('4b', '30.85'), 'speed': ('4c', 'speed'), 'strength': ('4c', 'strength')}),
 'studies': ('5b', '5c', {'top100': ('5b', 'top'), 'men200': ('5c', '200'), 'half': ('5c', 'half'), 'top20': ('5c', '20'), 'one': ('5c', 'one')}),
 'proj200': ('6a', '6c', {'took': ('6a', '19.32'), 'half': ('6a', 'Half'), 'p22': ('6a', '19.22'), 'lyles': ('6a', 'Lyles.'), 'top20': ('6b', 'top'), 'p14': ('6b', '19.14'), 'bolt': ('6b', '19.19'), 'math': ('6c', 'math.')}),
 'studies400': ('7a', '7a2', {'four': ('7a', '400,'), 'diff': ('7a', 'difference.'), 'r200': ('7a2', '200'), 'r100': ('7a2', '100'), 'women': ('7a2', 'women'), 'm400': ('7a2', '400,'), 'nothing': ('7a2', 'nothing')}),
 'list400': ('7b', '8a', {'since': ('7b', '2020.'), 'six': ('7b', 'six'), 'mj': ('7b', '1999.'), 'o38': ('7c', '43.38'), 'k39': ('7c', '43.39'), 'tenths': ('7c', 'tenths'), 'wvn': ('8a', 'Wayde'), 'pre': ('8a', 'before')}),
 'proj400': ('8b', '8c', {'q': ('8b', 'shoes'), 'half': ('8b', 'half'), 'p96': ('8b', '42.9'), 'sub43': ('8b', 'First'), 'nob': ('8c', 'boost,'), 'p18': ('8c', '43.1'), 'fast': ('8c', 'faster'), 'cook': ('8c', 'cooking')}),
}
out = {}
for k, (a, b, cs) in SC.items():
    t0 = TL[a]['t0'] - .1; t1 = TL[b]['t1'] + .5
    out[k] = dict(start=round(t0, 3), dur=round(t1 - t0, 3), cues={c: round(word(*v) - t0, 3) for c, v in cs.items()})
json.dump(out, open('3d/cues.json', 'w'), indent=1)
for k, v in out.items(): print(k, v['start'], v['dur'], v['cues'])
