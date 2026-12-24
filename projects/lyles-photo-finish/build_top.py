"""1080x960 top-half track for future.py (no talking head). Only the split shots in shots.py show it: each gets a 1920x1080 clip,
cropped natively to 1080x960 (no scaling). Full-screen shots cover it. usage: python3 build_top.py"""
import subprocess, os
from tl import DUR
from shots import SH, JK
SEG = [(s[1], s[2][0], s[2][1], ("raw", s[2][2], 0)) for s in SH if s[0] == "S" and s[2]]
if SEG[0][0] > 0: SEG = [(0.0, JK, 5.0, ('raw', .5, 0))] + SEG


SUBS = {'dm_x93ihxe.mp4', 'dm_x839zpg.mp4', 'dm_x93im3y.mp4'}


def vf(mode, d):
    if mode[0] == '3d': return 'scale=1080:960'
    if mode[0] == 'seed': return f'crop=1080:960:0:{mode[1]}'                       # 1080x1920 Seedance clip: native crop
    if mode[0] == 'raw': return f"crop=1080:960:(iw-1080)*{mode[1]}:(ih-960)*{mode[2]}"   # 1920x1080: native crop
    if mode[0] == 'land': return f"crop=1215:1080:(iw-1215)*{mode[1]}:0,scale=1080:960:flags=lanczos"   # downscale only


if __name__ == '__main__':
    os.makedirs('work/top', exist_ok=True)
    assert all(SEG[i][0] < SEG[i + 1][0] for i in range(len(SEG) - 1)), [(a[0], b[0]) for a, b in zip(SEG, SEG[1:]) if a[0] >= b[0]]
    parts = []
    for k, (t0, src, ss, mode) in enumerate(SEG):
        t1 = SEG[k + 1][0] if k + 1 < len(SEG) else DUR
        d = t1 - t0; out = f'work/top/{k:02d}.mp4'
        flt = vf(mode, d)
        if os.path.basename(src) in SUBS:   # burned-in French subtitles: soft blurred dark band where our captions sit
            flt += ',split[a][b];[b]crop=1080:170:0:790,boxblur=22:2,eq=brightness=-0.22[s];[a][s]overlay=0:790'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', src, '-t', f'{d:.3f}', '-an', '-filter_complex', flt + ',fps=30,setsar=1,format=yuv420p',
                        '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], check=True)
        got = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout)
        if got < d - .05:   # source too short: hold its last frame
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', f'tpad=stop_mode=clone:stop_duration={d - got + .1:.3f}', '-t', f'{d:.3f}',
                            '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', out + '.tmp.mp4'], check=True); os.replace(out + '.tmp.mp4', out)
        parts.append(out); print(k, f'{t0:7.2f}-{t1:7.2f} {d:5.2f}', src, ss, f'{got:.2f}', '(HELD)' if got < d - .05 else '')
    open('work/top/list.txt', 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/top/list.txt', '-i', 'work/audio_final.wav',
                    '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-r', '30', '-c:a', 'pcm_s24le',
                    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-t', f'{DUR:.3f}', 'work/top.mov'], check=True)
    print('top', DUR)
