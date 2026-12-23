"""A-roll for the Nike / Kevin Durant video (Dec 23, 2026): the owner's talking head (raw/main.mov, 4K, -13.2 LUFS, peak +0.7 dBTP: audio untouched),
crop + downscale only to 1080x960 (BT.709), long pauses trimmed (never through a word).
Writes work/aroll.mov, work/words_final.json, work/timeline.json.  usage: python3 build_aroll.py"""
import json, os, re, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
MAIN = 'raw/main.mov'
MAINW = json.load(open('work/w_main.json'))

def silences(src, noise=-38, d=0.35):
    log = subprocess.run(['ffmpeg', '-i', src, '-af', f'silencedetect=noise={noise}dB:d={d}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return list(zip([float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)], [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]))

def tight(a, b, pad=0.14):
    out, s = [], a
    for x, y in silences(MAIN):
        x2, y2 = x + pad, y - pad
        if y2 - x2 < 0.08 or x2 <= a or y2 >= b: continue
        if any(x2 - 0.05 < w['s'] < y2 for w in MAINW): continue
        out.append((s, x2)); s = y2
    out.append((s, b)); return out

SEG = tight(0.0, 86.75)
os.makedirs('work/seg', exist_ok=True)
parts, tl, t = [], [], 0.0
for k, (a, b) in enumerate(SEG):
    d = b - a; out = f'work/seg/face_{a:.3f}_{b:.3f}.mov'
    if not os.path.exists(out):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', MAIN, '-t', f'{d:.3f}',
                        '-vf', 'crop=2430:2160:810:0,scale=1080:960:flags=lanczos:in_color_matrix=bt709:out_color_matrix=bt709,fps=30,setsar=1,format=yuv420p',
                        '-af', f'aresample=48000,aformat=channel_layouts=mono,afade=t=in:d=0.015,afade=t=out:st={d - 0.015:.3f}:d=0.015',
                        '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                        '-c:a', 'pcm_s16le', out], check=True)
    parts.append(out); tl.append(dict(i=k, kind='face', src=MAIN, a=round(a, 3), b=round(b, 3), t0=round(t, 3), t1=round(t + d, 3))); t += d
with open('work/seg/list.txt', 'w') as f:
    for p in parts: f.write(f"file '{os.path.basename(p)}'\n")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/seg/list.txt', '-c', 'copy', 'work/aroll.mov'], check=True)
json.dump(dict(timeline=tl), open('work/timeline.json', 'w'), indent=1)

words = []
for s in tl:
    for w in MAINW:
        if s['a'] - 0.05 <= w['s'] < s['b'] - 0.04:
            words.append(dict(w=w['w'], s=round(max(w['s'], s['a']) - s['a'] + s['t0'], 3), e=round(min(w['e'], s['b']) - s['a'] + s['t0'], 3)))
# transcription fixes (checked against the audio)
fin = []
for i, w in enumerate(words):
    x = w['w']
    if x == 'Post' and i + 1 < len(words) and words[i + 1]['w'] == 'collegiate':
        fin.append(dict(w, w='Post-collegiate', e=words[i + 1]['e'])); continue
    if x == 'collegiate' and fin and fin[-1]['w'] == 'Post-collegiate': continue
    if x == '-ass' and fin: fin[-1] = dict(fin[-1], w=fin[-1]['w'] + '-ass', e=w['e']); continue
    if x == 'different': x = 'finna'
    fin.append(dict(w, w=x))
json.dump(fin, open('work/words_final.json', 'w'), indent=0)
print('dur', round(t, 2), 'segs', len(tl), 'words', len(fin))
print(' '.join(w['w'] for w in fin))
