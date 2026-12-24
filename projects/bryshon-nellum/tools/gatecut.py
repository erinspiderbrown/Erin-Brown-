"""Cut KEEP ranges from a raw take into work/cut/<take>.wav for gating. usage: gatecut.py take:a-b,a-b ...  (b may be 'end')"""
import sys, subprocess, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.makedirs('work/cut', exist_ok=True)
for arg in sys.argv[1:]:
    t, rs = arg.split(':'); parts = []
    for i, r in enumerate(rs.split(',')):
        a, b = r.split('-'); o = f'work/cut/_{t}_{i}.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', a, *([] if b == 'end' else ['-to', b]), '-i', f'vo_c/raw/{t}.mp3', '-ar', '44100', '-ac', '1', o], check=True); parts.append(o)
    flt = ''.join(f'[{i}]' for i in range(len(parts))) + f'concat=n={len(parts)}:v=0:a=1'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *sum([['-i', p] for p in parts], []), '-filter_complex', flt, f'work/cut/{t}.wav'], check=True)
    for p in parts: os.remove(p)
