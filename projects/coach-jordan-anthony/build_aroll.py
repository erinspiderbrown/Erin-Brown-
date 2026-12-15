"""A-roll in the owner's order (Dec 15, 2026):
 owner "Don't you ever go against this shit!" (wizard image below) -> vine boom -> coach "I think you could beat Jordan Anthony"
 -> Netanyahu meme -> owner from "I might tell you a joke..." -> at "like I said in my previous video" the old TikTok
 (Dec 12 export, "6.9, 6.8 on a great day") full-screen -> owner from "He went out there and had a great day" to the end.
Owner audio untouched (take is -13.5 LUFS). Inserts: one static gain to -13.5 LUFS + peak limiter.
Top half during inserts = the insert's own picture (coach / meme, FSRCNN-upscaled from the original); the old video is a
full-screen shot in the plan, so its top half here is just black.
Writes work/aroll.mov (1080x960, 30 fps, PCM), work/words_final.json, work/timeline.json.  usage: python3 build_aroll.py"""
import json, os, re, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
MAIN, COACH, MEME, OLD = 'raw/main.mov', 'raw/dec12.mp4', 'raw/nov19.mov', 'raw/old_jj.mp4'
PIC = {COACH: 'work/up/coach_top.mp4', MEME: 'work/up/meme_top.mp4'}
TARGET = -13.5
BOOM_AT_SRC = 4.58          # just after "shit!" ends (main 4.55)

def silences(src, noise=-38, d=0.35):
    log = subprocess.run(['ffmpeg', '-i', src, '-af', f'silencedetect=noise={noise}dB:d={d}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return list(zip([float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)], [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]))

MAINW = json.load(open('work/w_main.json'))
def tight(a, b, pad=0.12):
    """keep-ranges of main inside [a,b] with long pauses trimmed to `pad` each side"""
    out, s = [], a
    for x, y in silences(MAIN):
        x2, y2 = x + pad, y - pad
        if y2 - x2 < 0.08 or x2 <= a or y2 >= b: continue
        if any(x2 - 0.05 < w['s'] < y2 for w in MAINW): continue      # never cut through a quiet word
        out.append((s, x2)); s = y2
    out.append((s, b)); return out

SEG = [('face', MAIN, 1.15, 5.15)]
SEG += [('ins', COACH, 0.00, 1.55), ('ins', MEME, 0.00, 4.66)]
SEG += [('face', MAIN, a, b) for a, b in tight(5.20, 55.95)]
SEG += [('full', OLD, 95.35, 100.78)]
SEG += [('face', MAIN, a, b) for a, b in tight(59.45, 110.75)]

def lufs(src, a, b):
    r = subprocess.run(['ffmpeg', '-nostats', '-ss', str(a), '-t', str(b - a), '-i', src, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])

os.makedirs('work/seg', exist_ok=True)
VF = 'fps=30,setsar=1,format=yuv420p'
AF = 'aresample=48000,aformat=channel_layouts=mono'
parts, tl, t = [], [], 0.0
for k, (kind, src, a, b) in enumerate(SEG):
    d = b - a; out = f'work/seg/{kind}_{os.path.basename(src)}_{a:.3f}_{b:.3f}.mov'
    if kind == 'face':   # crop + downscale only (4K landscape -> 1080x960), BT.709 in and out
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', src, '-t', f'{d:.3f}',
               '-vf', f'crop=2430:2160:705:0,scale=1080:960:flags=lanczos:in_color_matrix=bt709:out_color_matrix=bt709,{VF}',
               '-af', f'{AF},afade=t=in:d=0.015,afade=t=out:st={d - 0.015:.3f}:d=0.015']
    else:
        g = TARGET - lufs(src, a, b)
        vin = ['-f', 'lavfi', '-i', f'color=black:s=1080x960:r=30:d={d:.3f}'] if kind == 'full' else ['-ss', f'{a:.3f}', '-i', PIC[src]]
        vf = "null" if kind == "full" else ("crop=iw:ih-8:0:8," if src == MEME else "") + "scale=1080:960:flags=lanczos"
        cmd = ['ffmpeg', '-v', 'error', '-y'] + vin + ['-ss', f'{a:.3f}', '-t', f'{d:.3f}', '-i', src,
               '-filter_complex', f'[0:v]{vf},{VF},trim=duration={d:.3f}[v];'
               f'[1:a]{AF},volume={g:.2f}dB,alimiter=limit=0.89:level=false,apad,atrim=duration={d:.3f},afade=t=in:d=0.015,afade=t=out:st={d - 0.015:.3f}:d=0.015[a]',
               '-map', '[v]', '-map', '[a]', '-t', f'{d:.3f}']
        print(f'{k} {kind} {src} gain {g:+.1f} dB')
    if not os.path.exists(out) or os.path.getsize(out) < 1000: subprocess.run(cmd + ['-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-colorspace', 'bt709', '-color_primaries', 'bt709',
                          '-color_trc', 'bt709', '-c:a', 'pcm_s16le', out], check=True)
    parts.append(out); tl.append(dict(i=k, kind=kind, src=src, a=a, b=b, t0=round(t, 3), t1=round(t + d, 3))); t += d
with open('work/seg/list.txt', 'w') as f:
    for p in parts: f.write(f"file '{os.path.basename(p)}'\n")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/seg/list.txt', '-c', 'copy', 'work/aroll_dry.mov'], check=True)
# vine boom right after "shit!" (owner asked for it); the voice itself is not touched, the boom is only added on top
boom = BOOM_AT_SRC - SEG[0][2]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'work/aroll_dry.mov', '-i', 'sfx/vine_boom.wav', '-filter_complex',
                f'[1:a]aresample=48000,aformat=channel_layouts=mono,atrim=duration=2.2,afade=t=out:st=1.3:d=0.9,volume=0.85,adelay={int(boom * 1000)},apad[b];'
                f'[0:a][b]amix=inputs=2:duration=first:normalize=0[a]',
                '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'pcm_s16le', 'work/aroll.mov'], check=True)
json.dump(dict(timeline=tl, boom=round(boom, 3)), open('work/timeline.json', 'w'), indent=1)

# ---- captions (owner + coach + meme; none during the old video, which has its own burned-in captions)
src_words = {MAIN: json.load(open('work/w_main.json')), COACH: json.load(open('work/w_dec12.json')), MEME: json.load(open('work/w_nov19.json'))}
words = []
for s in tl:
    if s['kind'] == 'full': continue
    for w in src_words[s['src']]:
        if s['a'] - 0.05 <= w['s'] < s['b'] - 0.04:
            words.append(dict(w=w['w'], s=round(max(w['s'], s['a']) - s['a'] + s['t0'], 3), e=round(min(w['e'], s['b']) - s['a'] + s['t0'], 3)))
# transcription fixes (checked against the audio)
out = []
for i, w in enumerate(words):
    x = w['w']
    if x == 'be' and i + 1 < len(words) and words[i + 1]['w'] == 'Jordan': x = 'beat'
    out.append(dict(w, w=x))
words = out
# "6 -9 -6 -8" / "6 -43" style tokens -> 6.9 6.8 / 6.43; "Bro Mel" -> Bromell; "USAs" -> USAs
res, j = [], 0
while j < len(words):
    a = words[j]['w']
    if a == '6' and j + 1 < len(words) and re.fullmatch(r'-\d+[.,]?', words[j + 1]['w']):
        nb = words[j + 1]['w']; tail = nb[-1] if nb[-1] in '.,' else ''
        res.append(dict(w=f"6.{nb.strip('-.,')}{tail}", s=words[j]['s'], e=words[j + 1]['e'])); j += 2; continue
    if re.fullmatch(r'-\d+[.,]?', a) and res:      # "-6 -8" continuation: "6.9 -6 -8" -> the "-6" belongs to the next number
        pass
    if a == 'Bro' and j + 1 < len(words) and words[j + 1]['w'].startswith('Mel'):
        res.append(dict(w='Bromell' + words[j + 1]['w'][3:], s=words[j]['s'], e=words[j + 1]['e'])); j += 2; continue
    res.append(words[j]); j += 1
# a second pass for "-6 -8" pairs left over after "6 -9" ("6.9 -6 -8" -> "6.9, 6.8")
fin, j = [], 0
while j < len(res):
    a = res[j]['w']
    if re.fullmatch(r'-6', a) and j + 1 < len(res) and re.fullmatch(r'-\d+[.,]?', res[j + 1]['w']):
        nb = res[j + 1]['w']; tail = nb[-1] if nb[-1] in '.,' else ''
        if fin and not fin[-1]['w'].endswith(','): fin[-1] = dict(fin[-1], w=fin[-1]['w'] + ',')
        fin.append(dict(w=f"6.{nb.strip('-.,')}{tail}", s=res[j]['s'], e=res[j + 1]['e'])); j += 2; continue
    fin.append(res[j]); j += 1
json.dump(fin, open('work/words_final.json', 'w'), indent=0)
print('dur', round(t, 2), 'boom at', round(boom, 2), 'words', len(fin))
for s in tl: print(s)
print(' '.join(w['w'] for w in fin))
