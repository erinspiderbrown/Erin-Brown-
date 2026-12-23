"""FSRCNN-upscale (x2, blend 0.6, from the ORIGINAL) the cropped 720p HYPEBEAST windows ('bcrop' shots) that the split enlarges
1.33x. Writes work/up/b_<n>.mp4 and rewrites those shots in plan.json. usage: python3 upscale_broll.py"""
import json, os, subprocess
P = json.load(open('plan.json')); shots = sorted(P['shots'], key=lambda s: s['t'])
for i, s in enumerate(shots):
    if 'bcrop' not in s: continue
    t1 = shots[i + 1]['t'] if i + 1 < len(shots) else P['duration']
    d = round(t1 - s['t'] + 0.8, 2); x, y, w, h = s.pop('bcrop')
    piece, out = f'work/up/p_{i}.mkv', f'work/up/b_{i}.mp4'
    if not os.path.exists(out):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(s.get('ss', 0)), '-i', s['src'], '-t', str(d), '-vf', f'crop={w}:{h}:{x}:{y}',
                        '-an', '-c:v', 'libx264', '-crf', '0', '-preset', 'veryfast', piece], check=True)
        subprocess.run(['python3', '../../editor/upscale_fsrcnn.py', piece, out], check=True, capture_output=True)
    s['src_orig'] = s['src']; s['src'] = out; s['ss'] = 0
P['shots'] = shots
json.dump(P, open('plan.json', 'w'), indent=1, ensure_ascii=False)
print('done')
