"""Every shot: length, and whether its source is long enough from its in-point."""
import subprocess, os
from tl import DUR
import json, tl, gfx
tl.CARD = lambda n: dict(start=round(gfx.JOBS[n][0], 3), dur=round(gfx.JOBS[n][1], 3))
PL = {'3d/street.mp4': 10, '3d/trials.mp4': 8.5, '3d/relay.mp4': 4.5}
import shots, moves
def L(p):
    if p in PL and not os.path.exists(p): return PL[p]
    if p.startswith('moves/') and not os.path.exists(p): return {'poly': 7, 'poly2': 6, 'usc': 7, 'usc2': 6, 'london': 6, 'flags': 7, 'fire': 7, 'face': 7, 'face2': 13, 'tv1': 8.2, 'tv2': 15.2, 'tv3': 10.2}[p[6:-4]]
    if p.startswith('cards/'): return tl.CARD(p[6:-4])['dur']
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
S = shots.SH
for i, s in enumerate(S):
    d = (S[i + 1][1] if i + 1 < len(S) else DUR) - s[1]; m = L(s[2]) - s[4] - d
    print(f'{s[1]:7.2f} {d:5.2f} {s[2]:26s} ss {s[4]:5.2f}', '' if m > 0 else f'<<< SHORT {m:.2f}', '<<< LONG' if d > 7 and not s[2].startswith(('cards', 'moves/tv')) else '', '<<< BRIEF' if d < 1.2 else '')
print(DUR)
