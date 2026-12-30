"""Find the cleanest stretch of audio for each sentence chunk across all takes. usage: sentpick.py label=take,take,... ; prints each chunk's sim windows + accent."""
import sys,json,re,glob,os,difflib,numpy as np,torch
sys.path.insert(0,'/home/user/erinspiderbrown/youtube-/tools'); torch.set_num_threads(3)
import accent_gate as G
W=json.load(open('work/wh.json')); CAP=json.load(open('captions.json'))
nz=lambda s:[w for w in re.sub(r"[^a-z0-9 ]","",s.lower().replace("-"," ")).split()]
for arg in sys.argv[1:]:
    l,tk=arg.split('='); ts=[t for p in tk.split(',') for t in sorted(k[:-4] for k in W if re.fullmatch(p+r'_t\d+\.mp3',k))]
    S=re.split(r'(?<=[.?!]) ',CAP[l]); print('##',l)
    for s in S:
        q=nz(s); print(' >',s)
        for t in ts:
            w=[(nz(a[0]) or [''])+[a] for a in W[t+'.mp3']]; f=[x[0] for x in w]; n=len(q); best=[]
            for i in range(len(f)):
                r=difflib.SequenceMatcher(None,q,f[i:i+n],autojunk=False).ratio()
                if r>.6: best.append((r,i))
            used=[]
            for r,i in sorted(best,reverse=True):
                if any(abs(i-u)<n for u in used): continue
                used.append(i); a=w[i][-1][1]; b=w[min(len(w)-1,i+n-1)][-1][2]
                x=G.load(f'voice_yt/raw/{t}.mp3'); m=(a+b)/2; h=max(2,(b-a)/2); lo=max(0,min(m-h,len(x)/16000-2*h)); y=x[int(lo*16000):int((lo+2*h)*16000)]
                ss=[G.sim(z) for _,z in G.windows(y,4.0,1.0)] or [0]; print(f'   {t} {a:.2f}-{b:.2f} r{r:.2f} sim {np.mean(ss):.3f}/{min(ss):.3f} {" ".join("%s%.2f"%G.accent(y) for _ in [0])}',flush=True)
