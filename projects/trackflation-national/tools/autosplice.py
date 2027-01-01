"""Best 1-3 piece splice (cuts only at sentence ends) that PASSES the accent gate, from all takes of a part. usage: autosplice.py LABEL [skip,takes]"""
import sys,json,re,itertools,subprocess,difflib,numpy as np
sys.path.insert(0,'/home/user/erinspiderbrown/youtube-/tools'); import torch; torch.set_num_threads(1); import accent_gate as G
L=sys.argv[1]; skip=(sys.argv[2].split(',') if len(sys.argv)>2 else []); W=json.load(open('work/wh.json')); CAP=json.load(open('captions.json'))[L]
nz=lambda w:re.sub(r'[^a-z]','',w.lower()); S=re.split(r'(?<=[.?!]) ',CAP); ends=np.cumsum([len(s.split()) for s in S]); D=[nz(w) for w in CAP.split()]
T={}
for k,w in W.items():
    if not re.fullmatch(L+r'_t\d+\.mp3',k) or k[:-4] in skip: continue
    f=[nz(x[0]) for x in w]; m={}
    for b in difflib.SequenceMatcher(None,D,f,autojunk=False).get_matching_blocks():
        for i in range(b.size): m[b.a+i]=b.b+i
    cut=[]
    for e in ends[:-1]:                 # gap between last matched word before the sentence end and first after it
        a=next((m[i] for i in range(e-1,max(-1,e-3),-1) if i in m),None); c=next((m[i] for i in range(e,min(len(D),e+2)) if i in m),None)
        cut.append(None if a is None or c is None or c-a>3 else (w[a][2]+w[c][1])/2)
    x=G.load(f'voice_yt/raw/{k}'); sc=[(t,G.sim(x[int(t*16000):int((t+4)*16000)])) for t in np.arange(0,len(x)/16000-4,1.)]
    T[k[:-4]]=(cut,len(x)/16000,sc)
def piece(t,a,b): return [s for u,s in T[t][2] if u>=a-.6 and u+4<=b+.6]
C=[]; n=len(S)
for r in (0,1,2):
    for cs in itertools.combinations(range(n-1),r):
        for ts in itertools.product(T,repeat=r+1):
            if any(a==b for a,b in zip(ts,ts[1:])): continue
            P=[]; ok=1
            for j,t in enumerate(ts):
                a=0 if j==0 else T[t][0][cs[j-1]]; b=T[t][1] if j==r else T[t][0][cs[j]]
                if a is None or b is None or b-a<2: ok=0; break
                P.append((t,round(a,2),None if j==r else round(b,2)))
            if not ok: continue
            v=[s for (t,a,b) in P for s in piece(t,a,b or 99)]
            if v: C.append((min(v)-.004*r,np.mean(v),P))
C.sort(key=lambda c:-c[0]); hits=0
for mn,me,P in C[:14]:
    subprocess.run([sys.executable,'tools/splice.py',f'{L}_{hits}']+[f"{t}:{a}:{b or ''}" for t,a,b in P],capture_output=True)
    print(round(mn,3),round(me,3),P,flush=True); hits+=G.gate(f'work/sp/{L}_{hits}.mp3')
    if hits>=2: break
