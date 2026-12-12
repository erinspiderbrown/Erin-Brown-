"""A-roll for the Africa / sprint-genetics video (Dec 2026): 1080x960 top half + the voice track, as one file.
Segments: 7News report, the owner's take (Neanderthal / "road ass" lines cut), ElevenLabs science narration (Erin Brown 2026,
eleven_v4, voice_chain original), Veuer (Epstein), the owner's 2025 comment-reading TikTok, Gout Gout's 200 m record call, plus two scientists (Ashley, Ojiambo) for the other side.
Every source is loudness-matched to -14 LUFS; the owner's take goes through the house polish chain first (voice.py).
No upscaling: crops are native or plain fit-to-slot scaling only.  python3 build_aroll.py  -> work/face_final.mov, work/segs.json"""
import json, os, re, subprocess
W = 'work/seg'; os.makedirs(W, exist_ok=True)
MAIN = 'raw/files/Video Dec 12 2026, 8 53 43 AM.mov'
NEWS = 'raw/files/Video Dec 12 2026, 8 38 52 AM.mp4'
VEU, GOUT, TT = 'broll/dm/x4ovc0o.mp4', 'broll/dm/x9agycy.mp4', 'broll/tt/7495817363477007659.mp4'
VO = 'broll/vo/'
ASH, OJI = 'broll/sci/x38wuit.mp4', 'broll/sci/x4ok94t.mp4'   # WIRED/SI (Dr. Euan Ashley, Stanford), USA TODAY Sports (Dr. Robert Ojiambo, Moi Univ.)
VF = {
    'main': 'crop=2430:2160:665:0,scale=1080:960:flags=lanczos',
    'news': 'crop=810:720:235:0,scale=1080:960:flags=lanczos',
    'wide': 'crop=1215:1080:352:0,scale=1080:960:flags=lanczos',
    'tt': 'crop=1080:960:0:760',
    'ash': 'crop=1215:1080:150:0,scale=1080:960:flags=lanczos',
    'oji': 'crop=968:860:20:0,scale=1080:960:flags=lanczos',   # keeps clear of the burned-in quote (right) and FACTOR banner (bottom)
}
# name, kind, src, in, out, video-filter key (None = dark card), gap after (s)
SEGS = [
    ('n1', 'news', NEWS, 0.0, 12.6, 'news', 0),
    ('m1', 'main', MAIN, 17.40, 47.95, 'main', 0),
    ('n2', 'news', NEWS, 17.85, 39.0, 'news', 0),
    ('n3', 'news', NEWS, 55.8, 70.85, 'news', 0),
    ('m2', 'main', MAIN, 48.10, 63.75, 'main', .3),
    ('v1', 'vo', VO + 's1.mp3', 0.0, 29.39, None, .5),
    ('v2', 'vo', VO + 's2.mp3', 0.0, 23.41, None, .5),
    ('v3', 'vo', VO + 's3.mp3', 0.0, 9.3, None, 3.2),
    # 'both sides' from real scientists instead of AI narration (owner, Dec 12: use the AI voice as little as possible)
    ('sa', 'ext', ASH, 11.55, 26.98, 'ash', .25),
    ('so1', 'ext', OJI, 114.8, 122.42, 'oji', 0),
    ('so2', 'ext', OJI, 141.55, 142.42, 'oji', .3),
    ('ve', 'ext', VEU, 28.85, 60.3, 'wide', .2),
    ('m3', 'main', MAIN, 72.45, 84.42, 'main', 0),
    ('m4', 'main', MAIN, 104.75, 121.5, 'main', .3),
    ('tt', 'ext', TT, 84.62, 136.05, 'tt', .2),
    ('g1', 'ext', GOUT, 16.5, 28.7, 'wide', 0),
    ('n4', 'news', NEWS, 101.3, 105.95, 'news', 0),
    ('tail', 'news', NEWS, 105.95, 108.0, 'news', 0),   # muted, poll sits here
]
def run(a): subprocess.run(a, check=True)
def lufs(path, ss=None, to=None):
    a = ['ffmpeg', '-hide_banner'] + (['-ss', str(ss), '-to', str(to)] if ss is not None else []) + ['-i', path, '-vn', '-ac', '1', '-af', 'ebur128', '-f', 'null', '-']
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(a, capture_output=True, text=True).stderr)[-1])
if not os.path.exists('work/main_voice.wav'):
    run(['python3', 'voice.py', MAIN, 'work/main_voice.wav'])
LIM = 'alimiter=limit=0.89:attack=5:release=50:level=false'
parts = []; t = 0.0; out = []
for name, kind, src, a, b, vk, gap in SEGS:
    d = round(b - a, 3); D = round(d + gap, 3); v = f'{W}/{name}.mov'
    if kind == 'main': asrc, ass = 'work/main_voice.wav', a
    else: asrc, ass = src, a
    if name == 'tail': af = ['-af', 'volume=0']
    elif kind == 'main': af = ['-af', 'anull']
    else:
        g = -14 - lufs(src, a, b); af = ['-af', f'volume={g:.2f}dB,{LIM}']
    vin = ['-ss', str(a), '-t', str(d), '-i', src] if vk else ['-f', 'lavfi', '-t', str(d), '-i', 'color=c=0x02060b:s=1080x960:r=30']
    vf = (VF[vk] + ',' if vk else '') + f'fps=30,tpad=stop_mode=clone:stop_duration={gap + .1},trim=duration={D},setsar=1,format=yuv420p'
    afl = af[1] + f',apad=whole_dur={D},atrim=duration={D},aresample=48000'
    run(['ffmpeg', '-v', 'error', '-y'] + vin + ['-ss', str(ass), '-t', str(d), '-i', asrc,
         '-filter_complex', f'[0:v]{vf}[v];[1:a]{afl}[a]', '-map', '[v]', '-map', '[a]',
         '-c:v', 'libx264', '-crf', '10', '-preset', 'medium', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
         '-c:a', 'pcm_s24le', '-ar', '48000', '-ac', '1', v])
    if kind != 'main' and name != 'tail':
        err = -14 - lufs(v)
        if abs(err) > .3:
            os.rename(v, v + '.tmp.mov'); g2 = err
            run(['ffmpeg', '-v', 'error', '-y', '-i', v + '.tmp.mov', '-c:v', 'copy', '-af', f'volume={g2:.2f}dB,{LIM}', '-c:a', 'pcm_s24le', v]); os.remove(v + '.tmp.mov')
    out.append(dict(name=name, kind=kind, src=src, t0=round(t, 3), t1=round(t + D, 3), src_in=a, src_out=b))
    parts.append(v); t += D
with open(f'{W}/list.txt', 'w') as f: f.writelines(f"file '{os.path.basename(p)}'\n" for p in parts)
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{W}/list.txt', '-c', 'copy', 'work/face_final.mov'])
json.dump(out, open('work/segs.json', 'w'), indent=1)
for s in out: print(f"{s['name']:5s} {s['t0']:7.2f} -> {s['t1']:7.2f}")
print('total', round(t, 2), 'LUFS', lufs('work/face_final.mov'))
