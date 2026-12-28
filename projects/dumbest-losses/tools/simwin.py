"""Voice similarity per phrase of a take (where does it drift?). usage: simwin.py take ..."""
import sys,json,torch; sys.path.insert(0,'/home/user/erinspiderbrown/youtube-/tools'); torch.set_num_threads(2); import accent_gate as G
W=json.load(open('work/wh.json'))
for t in sys.argv[1:]:
    x=G.load(f'voice_yt/raw/{t}.mp3'); w=W[t+'.mp3']; i=0; o=[]
    while i<len(w):
        j=i
        while j+1<len(w) and w[j][2]-w[i][1]<3.6: j+=1
        o.append(f"{G.sim(x[int(w[i][1]*16000):int(w[j][2]*16000)]):.2f} {w[i][1]:.1f} {' '.join(q[0] for q in w[i:j+1])[:60]}"); i=j+1
    print(t,*o,sep='\n  ',flush=True)
