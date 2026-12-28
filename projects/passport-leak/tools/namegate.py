"""Accent check at every NAME (owner, Dec 28, 2026: names must never switch out of his own accent).
Classifies a 2.4 s window centred on each name in a take and prints P(us) and the top class. usage: namegate.py take ..."""
import sys, json, re, os, numpy as np, torch
sys.path.insert(0, '/home/user/erinspiderbrown/youtube-/tools'); torch.set_num_threads(2)
import accent_gate as G
W = json.load(open('work/wh.json'))
NAME = re.compile(r"^(mo|fara|sif|has+a|ja[ck]o?b|ing[ea]r?b|asb|az|kip|sala|alber|lam|lom|dia|deac|jack|zell|kipp|hen|lil|sho|show|evan|yeag|jag|galen|rup|henr|norw|kenya|osl)", re.I)
lab = list(G.acc.hparams.label_encoder.ind2lab.values()); us = lab.index('us')
def p(s):
    with torch.no_grad(): o = G.acc.classify_batch(torch.tensor(s.copy()).unsqueeze(0))
    v = o[0][0].numpy(); r = np.delete(v, us); k = [l for l in lab if l != 'us'][int(r.argmax())]
    return float(v[us] - r.max()), 'us' if v[us] >= r.max() else k   # margin over the best non-US class
for t in sys.argv[1:]:
    x = G.load(f'vo_c/raw/{t}.mp3'); w = W[t + '.mp3']; i = 0; out = []
    while i < len(w):
        if NAME.match(w[i][0].strip()):
            j = i
            while j + 1 < len(w) and NAME.match(w[j + 1][0].strip()): j += 1
            c = (w[i][1] + w[j][2]) / 2; h = max(1.2, (w[j][2] - w[i][1]) / 2 + .3); a = max(0, c - h); s = x[int(a * 16000):int((c + h) * 16000)]
            u, l = p(s); out.append(f"{' '.join(q[0].strip() for q in w[i:j+1])} {u:+.2f}{'' if l == 'us' else ' !' + l} sim{G.sim(s):.2f}"); i = j
        i += 1
    base = []
    print(t, '|', ' ; '.join(out), flush=True)
