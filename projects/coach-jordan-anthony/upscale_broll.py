"""AI-upscale (FSRCNN x2, blend 0.6, from the ORIGINAL) the cropped windows of 1080p/720p B-roll that the split enlarges ~1.5x.
Reads the shots in plan.json that have a 'crop' or come from br/dm_x6qtb1v.mp4, writes work/up/b_<n>.mp4 and rewrites those
shots to use them (ss=0, no crop). usage: python3 upscale_broll.py"""
import json, os, subprocess
from concurrent.futures import ThreadPoolExecutor
P = json.load(open('plan.json')); shots = sorted(P['shots'], key=lambda s: s['t'])
jobs = []
for i, s in enumerate(shots):
    if s.get('full') or not (s.get('crop') or s['src'].endswith('dm_x6qtb1v.mp4')): continue
    t1 = shots[i + 1]['t'] if i + 1 < len(shots) else P['duration']
    d = round(t1 - s['t'] + 0.8, 2)
    x, y, w, h = s.get('crop') or s.pop('bcrop')
    piece, out = f'work/up/p_{i}.mkv', f'work/up/b_{i}.mp4'
    jobs.append((i, s, piece, out, d, (x, y, w, h)))
def run(j):
    i, s, piece, out, d, (x, y, w, h) = j
    if not os.path.exists(out):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(s.get('ss', 0)), '-i', s['src'], '-t', str(d), '-vf', f'crop={w}:{h}:{x}:{y}',
                        '-an', '-c:v', 'libx264', '-crf', '0', '-preset', 'veryfast', piece], check=True)
        subprocess.run(['python3', '../../editor/upscale_fsrcnn.py', piece, out], check=True, capture_output=True)
    return i
with ThreadPoolExecutor(3) as ex: done = list(ex.map(run, jobs))
for i, s, piece, out, d, c in jobs:
    s['src_orig'] = s['src']; s['src'] = out; s['ss'] = 0; s.pop('crop', None)
P['shots'] = shots
json.dump(P, open('plan.json', 'w'), indent=1, ensure_ascii=False)
print('upscaled', len(jobs), 'windows')
