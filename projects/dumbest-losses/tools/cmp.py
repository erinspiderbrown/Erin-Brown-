"""Compare each take's Whisper words with the script; prints only the differences and the length."""
import json,re,difflib,parts_yt as P
C=P.C; W=json.load(open('work/wh.json')); nz=lambda w:re.sub(r"[^a-z0-9]","",w.lower()).rstrip('g') if w.lower().endswith(('ing',"in'")) else re.sub(r"[^a-z0-9]","",w.lower())
S={'gon':'gonna'}
for f in sorted(W):
    a=[S.get(nz(w),nz(w)) for l in P.P[f[0]] for w in C[l].split()]; b=[nz(w[0]) for w in W[f]]; o=[]
    for t,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if t!='equal': o.append(f"{' '.join(a[i:j]) or '-'}>{' '.join(b[k:l]) or '-'}@{W[f][min(k,len(b)-1)][1]:.0f}")
    print(f[:-4],round(W[f][-1][2],1),' | '.join(o))
