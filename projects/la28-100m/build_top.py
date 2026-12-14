"""Build the 1080x960 top-half track (3D scenes + 1080p+ footage) on the voice timeline, muxed with work/audio_final.wav.
future.py takes it as the 'face' input.  Downscale only: 1080p landscape -> crop 1215x1080 -> 1080x960; never enlarged.
usage: python3 build_top.py"""
import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = {p['label']: p for p in json.load(open('work/timeline.json'))}
S = lambda l: TL[l]['t0']
DUR = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'work/audio_final.wav'], capture_output=True, text=True).stdout)
D3 = 'work/3d/'
ALF, MJW, PTV, RTR, SZU, ESS, ETH, ETHI, SOFI, SCW, VOG, PAR, LAS, SOFV = (f'br/dm_{x}.mp4' for x in
    ['x93gljq', 'x9qkyq2', 'x9mzcbc', 'x9kwbw8', 'x8nm8my', 'x9z9r5k', 'x834vt5', 'x832r5x', 'x87v6rs', 'x8negvd', 'x91t052', 'x93rrjc', 'x95l6vi', 'x9pg3ik'])
# (t0, src, ss, mode)  mode: ('3d',) | ('land', focus_x) | ('vert', focus_y)
SEG = [
    (0.0, D3 + 'col_s1.mp4', 0.0, ('3d',)),
    (S('2a') - .05, D3 + 'tl_s2.mp4', 0.0, ('3d',)),
    (S('3a') - .05, D3 + 'calendar.mp4', 0.0, ('3d',)),
    (S('4a') - .05, D3 + 'rounds.mp4', 0.0, ('3d',)),
    (S('5a') - .05, D3 + 'swap.mp4', 0.0, ('3d',)),
    (S('6a') - .05, D3 + 'clock.mp4', 0.0, ('3d',)),
    # sec 7: visibility -> real races
    (S('7a') - .05, SCW, 15.0, ('land', .5)),
    (S('7a') + 4.6, VOG, 300.0, ('land', .5)),
    (S('7b2') - .05, SZU, 4.0, ('land', .55)),
    # sec 8: the pushback
    (S('8a') - .05, 'br/par_up.mp4', 26.0, ('fit',)),
    (S('8a') + 5.6, RTR, 72.0, ('land', .5)),
    (S('8b') - .05, D3 + 'rounds.mp4', 5.6, ('3d',)),
    (S('8b2') - .05, SCW, 9.0, ('land', .5)),
    (S('8b2') + 3.0, VOG, 70.0, ('land', .5)),
    (S('8b3') - .05, SCW, 15.5, ('land', .5)),
    (S('8c') - .05, RTR, 121.0, ('land', .55)),
    (S('8c') + 8.0, VOG, 0.5, ('land', .5)),
    # sec 9: a real champion
    (S('9a') - .05, SCW, 36.0, ('land', .5)),
    (S('9a') + 6.0, ETH, 1.0, ('land', .62)),
    (S('9b') - .05, VOG, 302.0, ('land', .5)),
    (S('9b') + 5.0, SCW, 18.0, ('land', .5)),
    # sec 10: contenders board
    (S('10a') - .05, D3 + 'board.mp4', 0.0, ('3d',)),
    # sec 11: the Coliseum
    (S('11a') - .05, D3 + 'col_s1.mp4', 0.0, ('3d',)),
    (S('11a2') - .05, D3 + 'col_s1.mp4', 8.0, ('3d',)),
    # sec 12: 1928 -> 2028, the record
    (S('12a') - .05, D3 + 'tl_s12.mp4', 0.0, ('3d',)),
    (S('12b') - .05, ETH, 1.0, ('land', .62)),
    (S('12b') + 6.0, SCW, 39.0, ('land', .5)),
    # sec 13: ending
    (S('13a') - .05, D3 + 'col_s13.mp4', 0.0, ('3d',)),
]


def vf(mode):
    if mode[0] == '3d': return 'scale=1080:960'
    if mode[0] == 'land': return f"crop=1215:1080:(iw-1215)*{mode[1]}:0,scale=1080:960:flags=lanczos"
    if mode[0] == 'fit': return 'scale=1080:960:flags=lanczos'
    if mode[0] == 'vert': return f"crop=1080:960:0:(ih-960)*{mode[1]}"


os.makedirs('work/top', exist_ok=True)
parts = []
for k, (t0, src, ss, mode) in enumerate(SEG):
    t1 = SEG[k + 1][0] if k + 1 < len(SEG) else DUR
    d = t1 - t0; out = f'work/top/{k:02d}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', src, '-t', f'{d:.3f}', '-an',
                    '-vf', vf(mode) + ',fps=30,setsar=1,format=yuv420p', '-c:v', 'libx264', '-crf', '12', '-preset', 'fast',
                    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], check=True)
    got = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout)
    if got < d - .05:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', f'tpad=stop_mode=clone:stop_duration={d - got + .1:.3f}', '-t', f'{d:.3f}',
                        '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', out + '.tmp.mp4'], check=True); os.replace(out + '.tmp.mp4', out)
    parts.append(out); print(k, f'{t0:7.2f}-{t1:7.2f}', src, ss, f'{got:.2f}/{d:.2f}')
open('work/top/list.txt', 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/top/list.txt', '-i', 'work/audio_final.wav',
                '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-r', '30', '-c:a', 'pcm_s24le',
                '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-t', f'{DUR:.3f}', 'work/top.mov'], check=True)
print('top', DUR)
