"""For every take, find the single contiguous run of Whisper words that best matches the script line (dialect-normalised),
so v4 repeats before/after it can be cut. Prints per part the best takes: ratio, span start/end, and whether the gate passed.
usage: python3 tools/span.py WH.json GATE.txt [GATE2.txt ...]  -> writes work/spans.json"""
import json, re, sys, difflib, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DIA = {'da': 'the', 'dat': 'that', 'dey': 'they', 'den': 'then', 'dis': 'this', 'dem': 'them', 'dere': 'there', "yo'": 'your', 'wit': 'with',
       "wit'": 'with', "'cause": 'cause', 'cuz': 'cause', 'because': 'cause', "'em": 'them', 'em': 'them', 'usain': 'usain'}
NUM = {'0': 'oh', '1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven', '8': 'eight', '9': 'nine'}
def toks(s):
    out = []
    for w in re.sub(r"[,.?!;:]", " ", s.lower().replace('-', ' ')).split():
        w = DIA.get(w, w).strip("'")
        if re.fullmatch(r"[\d]+", w): out += ['#'] * 1   # numbers: compared loosely
        elif re.fullmatch(r"[\d.%,]+", w): out += ['#']
        else: out.append(re.sub(r"in'?$", 'ing', w) if w.endswith("in'") else w)
    return [DIA.get(w, w) for w in out]
def numcollapse(t):   # spelled numbers in the script -> '#'
    NW = set('zero oh one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand point tenth thousandth thousandths hundredths'.split())
    o = []
    for w in t:
        if w in NW or w == '#':
            if not o or o[-1] != '#': o.append('#')
        else: o.append(w)
    return o
wh = json.load(open(sys.argv[1])); P = json.load(open('parts_c.json'))
gate = {}
for g in sys.argv[2:]:
    for l in open(g):
        m = re.match(r'(PASS|FAIL)\s+(\S+)', l)
        if m: gate[m.group(2)] = m.group(1)
res = {}
for f, ws in wh.items():
    k = f.split('_t')[0]
    if k not in P or not ws: continue
    ref = numcollapse(toks(P[k]))
    wt = [(numcollapse(toks(w[0])), w[1], w[2]) for w in ws]
    best = (0, 0, 0)
    for i in range(len(wt)):
        seq = []
        for j in range(i, len(wt)):
            seq = numcollapse(seq + wt[j][0])
            if len(seq) > len(ref) * 1.3: break
            if len(seq) < len(ref) * .7: continue
            r = difflib.SequenceMatcher(None, ref, seq, autojunk=False).ratio()
            if r > best[0] + 1e-9: best = (r, i, j)
    r, i, j = best
    full = numcollapse([x for w in wt for x in w[0]])
    res[f] = dict(part=k, ratio=round(r, 3), a=ws[i][1], b=ws[j][2], whole=round(difflib.SequenceMatcher(None, ref, full, autojunk=False).ratio(), 3),
                  gate=gate.get(f, '?'), text=' '.join(w[0] for w in ws[i:j + 1]))
os.makedirs('work', exist_ok=True); json.dump(res, open('work/spans.json', 'w'), indent=1)
for k in P:
    c = sorted([v | {'f': f} for f, v in res.items() if v['part'] == k], key=lambda v: (v['gate'] != 'PASS', -v['ratio']))
    s = ' | '.join(f"{v['f'].split('_')[1][:-4]} {v['gate'][0]} {v['ratio']:.2f}{'*' if v['whole'] >= .97 else ''} {v['a']:.1f}-{v['b']:.1f}" for v in c)
    ok = any(v['gate'] == 'PASS' and v['ratio'] >= .9 for v in c)
    print(('   ' if ok else '!! ') + k.ljust(4), s)
