"""Voice-match only (fast): 4 s windows every 1 s, as the gate measures it. usage: simw.py file ..."""
import sys; sys.path.insert(0,'/home/user/erinspiderbrown/youtube-/tools'); import torch; torch.set_num_threads(1); import accent_gate as G
for f in sys.argv[1:]: print(f.split('/')[-1],' '.join(f"{t:.0f}:{G.sim(s)*100:.0f}" for t,s in G.windows(G.load(f),4,1)),flush=True)
