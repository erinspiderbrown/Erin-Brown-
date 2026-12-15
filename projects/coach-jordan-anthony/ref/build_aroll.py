"""Build the A-roll in the owner's order (Dec 12, 2026):
 coach "I think you could be Jordan Anthony." -> Netanyahu meme -> owner (Helen Keller hook) -> back to the coach clip
 (peak year / football / 70% / "meet this weekend") -> owner -> coach "USATF indoors" line before "like he said" -> owner to the end.
Top half during the inserts is a still of the owner (replaced by Jordan Anthony footage via top_over in plan.json).
Owner audio is untouched (take is -13.5 LUFS, above -14). Inserts get one static gain to -13.5 LUFS plus a peak limiter.
Writes work/aroll.mov (1080x960, 30 fps, PCM), work/words_final.json, work/timeline.json.
usage: python3 build_aroll.py"""
import json, os, re, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FACE, CLIP, MEME = 'work/face_tight.mov', 'raw/clip_jj.mp4', 'raw/meme_netanyahu.mov'
TARGET = -13.5
# (kind, src, in, out)
SEG = [('ins', CLIP, 0.00, 1.40),
       ('ins', MEME, 0.00, 4.66),
       ('face', FACE, 0.00, 15.02),
       ('ins', CLIP, 1.75, 33.45),
       ('face', FACE, 15.02, 76.70),
       ('ins', CLIP, 37.55, 43.15),
       ('face', FACE, 76.70, 87.20)]

def lufs(src, a, b):
    r = subprocess.run(['ffmpeg', '-nostats', '-ss', str(a), '-t', str(b - a), '-i', src, '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])

os.makedirs('work/seg', exist_ok=True)
VF = 'fps=30,setsar=1,format=yuv420p'
parts, tl, t = [], [], 0.0
for k, (kind, src, a, b) in enumerate(SEG):
    d = b - a; out = f'work/seg/{k:02d}.mov'
    if kind == 'face':
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', src, '-t', f'{d:.3f}', '-vf', VF,
               '-af', 'aresample=48000,aformat=channel_layouts=mono']
    else:
        g = TARGET - lufs(src, a, b)
        # top half during an insert: a still of the owner (covered by top_over footage in the plan)
        still_t = 0.0 if k < 2 else max(0, [s for s in SEG[:k] if s[0] == 'face'][-1][3] - 0.05)
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{still_t:.3f}', '-i', FACE, '-ss', f'{a:.3f}', '-t', f'{d:.3f}', '-i', src,
               '-filter_complex', f'[0:v]trim=end_frame=1,loop=loop=-1:size=1,trim=duration={d:.3f},{VF}[v];'
               f'[1:a]aresample=48000,aformat=channel_layouts=mono,volume={g:.2f}dB,alimiter=limit=0.89:level=false,apad,atrim=duration={d:.3f}[a]',
               '-map', '[v]', '-map', '[a]', '-t', f'{d:.3f}']
        print(f'{k} insert gain {g:+.1f} dB')
    subprocess.run(cmd + ['-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-colorspace', 'bt709', '-color_primaries', 'bt709',
                          '-color_trc', 'bt709', '-c:a', 'pcm_s16le', out], check=True)
    parts.append(out); tl.append(dict(i=k, kind=kind, src=src, a=a, b=b, t0=round(t, 3), t1=round(t + d, 3))); t += d
with open('work/seg/list.txt', 'w') as f:
    for p in parts: f.write(f"file '{os.path.basename(p)}'\n")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/seg/list.txt', '-c', 'copy', 'work/aroll.mov'], check=True)
json.dump(tl, open('work/timeline.json', 'w'), indent=1)

# ---- captions: owner words (tightened timeline) + insert words, on the new timeline
own = json.load(open('work/words_tight.json'))
clip = json.load(open('work/tx_clip.json'))
meme = json.load(open('work/tx_meme.json'))['raw/meme_netanyahu.mov']
src_words = {FACE: own, CLIP: clip, MEME: meme}
words = []
for s in tl:
    for w in src_words[s['src']]:
        if s['a'] - 0.02 <= w['s'] < s['b'] - 0.05:
            words.append(dict(w=w['w'], s=round(w['s'] - s['a'] + s['t0'], 3), e=round(min(w['e'], s['b']) - s['a'] + s['t0'], 3)))
FIX = {'their': 'them', 'blonde': 'blind', 'jail': 'JJ', 'bromell': 'Bromell', '664': '6.64', '651': '6.51', '68': '6.8',
       '-26': None, '2025': '2025-26', 'Uh': None, 'Jay': 'JJ', 'fours': '6.4s'}
out = []
for i, w in enumerate(words):
    x = w['w']; core = x.strip('.,?!')
    if core in FIX:
        if FIX[core] is None: continue
        x = x.replace(core, FIX[core])
    out.append(dict(w=x, s=w['s'], e=w['e']))
# number phrases spoken as words: "six four" -> 6.4, "six nine six eight" -> 6.9 6.8
j, res = 0, []
num = {'six': '6', 'nine': '9', 'eight': '8', 'four': '4'}
while j < len(out):
    a = out[j]['w'].lower().strip('.,'); b = out[j + 1]['w'].lower().strip('.,') if j + 1 < len(out) else ''
    if a == 'six' and b in ('four', 'nine', 'eight', '6.4s'):
        v = '6.4s' if b == '6.4s' else f"6.{num[b]}"
        res.append(dict(w=v + ('.' if out[j + 1]['w'].endswith('.') else ''), s=out[j]['s'], e=out[j + 1]['e'])); j += 2; continue
    res.append(out[j]); j += 1
# JJ Johnson joins, Jordan Anthony's worst day
for k, w in enumerate(res):
    if w['w'] == 'on' and k + 1 < len(res) and res[k + 1]['w'] == 'Jordan' and res[k + 2]['w'] == 'Anthony' and res[k + 3]['w'] == 'worst':
        res[k + 2] = dict(res[k + 2], w="Anthony's")
json.dump(res, open('work/words_final.json', 'w'), indent=0)
print('dur', round(t, 2), 'words', len(res))
print(' '.join(w['w'] for w in res))
