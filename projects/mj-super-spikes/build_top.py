"""Build the 1080x960 top-half track for future.py (no talking head on this video): the 3D scenes in their cue windows,
sharp photos (downscaled only) and the 1080-wide Barcelona '92 photo (no scaling) in between. Muxed with work/audio_final.wav.
SD race footage (960x720) is NOT used up here; it goes in the bottom half (make_plan.py).
usage: python3 build_top.py"""
import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B = 'broll/'
C = json.load(open('3d/cues.json')); st = lambda n: C[n]['start']
TL = {p['lab']: p for p in json.load(open('work/timeline.json'))}
W = json.load(open('work/words_final.json'))
def at(word, after):
    return next(x['s'] for x in W if x['s'] >= after and word.lower() in x['w'].lower())
DUR = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'work/audio_final.wav'], capture_output=True, text=True).stdout)
P = lambda n: B + 'img_' + n + '.jpg'
SL = B + 'vid_mj_photo_slideshow_vertical.mp4'
# (t0, src, ss, mode)  modes: ('3d',)  ('img', fx, fy, drift)  ('vert', y0, y1)  1080-wide video, window pans y0->y1 (no scaling)  ('land', fx)
SEG = [
    (0.0, P('mj_laureus2024_portrait'), 0, ('img', .5, .25, 1)),
    (at('Bolt', 0) - .2, P('bolt_2011'), 0, ('img', .5, .35, -1)),
    (at('under', 0) - .4, P('mj_laureus2024_portrait2'), 0, ('img', .5, .22, 1)),
    (st('record'), '3d/out/record.mp4', 0, ('3d',)),
    (st('record') + C['record']['dur'], SL, 2.0, ('vert', 120, 420)),
    (st('wr200'), '3d/out/wr200.mp4', 0, ('3d',)),
    (st('seville'), '3d/out/seville.mp4', 0, ('3d',)),
    (st('span'), '3d/out/span.mp4', 0, ('3d',)),
    (st('span') + C['span']['dur'], P('kebinatshipi_tokyo2025'), 0, ('img', .5, .45, -1)),
    (st('studies'), '3d/out/studies.mp4', 0, ('3d',)),
    (st('proj200'), '3d/out/proj200.mp4', 0, ('3d',)),
    (st('studies400'), '3d/out/studies400.mp4', 0, ('3d',)),
    (st('list400'), '3d/out/list400.mp4', 0, ('3d',)),
    (st('proj400'), '3d/out/proj400.mp4', 0, ('3d',)),
    (st('proj400') + C['proj400']['dur'], P('mj_laureus2024_portrait'), 0, ('img', .5, .3, -1)),
    (at('Bolt', 284) - .3, P('bolt_2011'), 0, ('img', .45, .35, 1)),
    (at('Michael', 290) - .3, SL, 20.0, ('vert', 420, 160)),
    (TL['9b']['t0'] - .1, P('kebinatshipi_tokyo2025'), 0, ('img', .55, .45, 1)),
    (TL['9c']['t0'] - .1, '3d/out/proj200.mp4', 21.0, ('3d',)),
    (at('400', 309) - .4, '3d/out/proj400.mp4', 19.0, ('3d',)),
    (TL['10']['t0'] - .1, P('mj_laureus2024_redcarpet'), 0, ('img', .5, .2, 1)),
]


def vf(mode, d):
    if mode[0] == '3d': return 'scale=1080:960'
    if mode[0] == 'land': return f"crop=1215:1080:(iw-1215)*{mode[1]}:0,scale=1080:960:flags=lanczos"
    if mode[0] == 'vert':   # 1080-wide source: crop a 1080x960 window panning from y0 to y1, never scaled
        y0, y1 = mode[1], mode[2]; return f"crop=1080:960:0:'{y0}+({y1}-{y0})*min(t/{d:.2f}\\,1)'"
    if mode[0] == 'img':    # photo (>=1867 px each side): downscale to cover 1200x1067, then a slow horizontal drift of a 1080x960 window
        fx, fy, dr = mode[1:]; a, b = (0, 1) if dr > 0 else (1, 0)
        return (f"scale=1200:1067:force_original_aspect_ratio=increase:flags=lanczos,crop=1200:1067:(iw-1200)*{fx}:(ih-1067)*{fy},"
                f"crop=1080:960:'120*({a}+({b}-{a})*min(t/{d:.2f}\\,1))':53")


os.makedirs('work/top', exist_ok=True)
assert all(SEG[i][0] < SEG[i + 1][0] for i in range(len(SEG) - 1)), [s[0] for s in SEG]
parts = []
for k, (t0, src, ss, mode) in enumerate(SEG):
    t1 = SEG[k + 1][0] if k + 1 < len(SEG) else DUR
    d = t1 - t0; out = f'work/top/{k:02d}.mp4'
    inp = ['-loop', '1', '-framerate', '30', '-t', f'{d:.3f}', '-i', src] if src.endswith('.jpg') else ['-ss', f'{ss:.3f}', '-i', src, '-t', f'{d:.3f}']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-an', '-vf', vf(mode, d) + ',fps=30,setsar=1,format=yuv420p', '-c:v', 'libx264', '-crf', '12',
                    '-preset', 'fast', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], check=True)
    got = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout)
    if got < d - .05:   # source too short: hold its last frame
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', f'tpad=stop_mode=clone:stop_duration={d - got + .1:.3f}', '-t', f'{d:.3f}',
                        '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', out + '.tmp.mp4'], check=True); os.replace(out + '.tmp.mp4', out)
    parts.append(out); print(k, f'{t0:7.2f}-{t1:7.2f}', src, ss, f'{got:.2f}')
open('work/top/list.txt', 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/top/list.txt', '-i', 'work/audio_final.wav',
                '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-r', '30', '-c:a', 'pcm_s24le',
                '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-t', f'{DUR:.3f}', 'work/top.mov'], check=True)
print('top', DUR)
