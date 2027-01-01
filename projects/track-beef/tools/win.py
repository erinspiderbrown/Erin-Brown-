"""Per-window view of the gate (5 s windows, 2.5 s hop): time sim accent, so weak seconds can be swapped between takes. usage: win.py take ..."""
import sys,json,numpy as np; sys.path.insert(0,'/home/user/erinspiderbrown/youtube-/tools'); import torch; torch.set_num_threads(2); import accent_gate as G
for t in sys.argv[1:]:
    x=G.load(f'voice_yt/raw/{t}.mp3'); r=[]
    for a in range(0,max(1,len(x)-3*16000),40000):
        s=x[a:a+80000]; v=G.accent(s); r.append(f"{a/16000:.1f}:{G.sim(s) if np.isscalar(G.sim(s)) else np.mean(G.sim(s)):.2f}{'' if v[0]=='us' else v[0][:4]+f'{v[1]:.2f}'}")
    print(t,round(len(x)/16000,1),' '.join(r),flush=True)
