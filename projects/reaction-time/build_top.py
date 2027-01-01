"""1080x960 top-half track for future.py (no talking head): the 3D data scenes in their cue windows and, between them,
1920x1080 race footage (unscaled 1080x960 crops) and unscaled 1080x960 crops of the 1080x1920 Seedance clips. 720p footage is not used up here (bottom half only). The full-screen moments (tl.FULL) cover this track.
usage: python3 build_top.py"""
import subprocess, os
from tl import T, at, st, en, DUR, K, FULL
P, BJ = 'broll/dm_x93jkb4.mp4', 'broll/dm_x32ry4s.mp4'   # Paris 2024 men's 100 final (Claro Sports; logo top-right, ticker below y=960: raw crops at x .3, y 0 miss both); Beijing 2015 100 final
D3 = lambda n: '3d/out/' + n + '.mp4'
fe = lambda i: FULL[i][1]
PR = ('raw', .3, 0)
SEG = [
    (fe(0), P, 0.5, PR),
    (T('1b') - .1, BJ, 2.0, ('raw', .3, 0)),
    (fe(1), P, 78.0, PR),
    (T('2a') - .1, K('n1_falsestart'), 0.0, ('seed', 560)),
    (T('2a') + 3.8, BJ, 12.0, ('raw', .3, 0)),
    (T('2b') - .1, K('n1_falsestart'), 1.2, ('seed', 520)),
    (T('2b') + 2.6, BJ, 16.0, ('raw', .3, 0)),
    (T('2c') - .1, BJ, 6.0, ('raw', .3, 0)),
    (fe(2), K('n2_signal'), 1.2, ('seed', 900)),
    (T('3b') - .1, P, 1.5, PR),
    (st('line'), D3('line'), 0, ('3d',)),
    (st('rules'), D3('rules'), 0, ('3d',)),
    (en('rules'), P, 80.0, PR),
    (st('christie'), D3('christie'), 0, ('3d',)),
    (T('5c') - .1, K('s3_blocks'), 0.0, ('seed', 560)),
    (T('5c') + 5.8, K('n1_falsestart'), 0.0, ('seed', 560)),
    (T('5c') + 9.75, P, 30.0, PR),
    (at('Devon', T('5c')) - .2, BJ, 3.0, ('raw', .3, 0)),
    (st('dqs'), D3('dqs'), 0, ('3d',)),
    (T('6b') - .1, K('s6_brain'), 1.0, ('seed', 520)),
    (T('6b') + 4.8, P, 84.0, PR),
    (st('lab'), D3('lab'), 0, ('3d',)),
    (T('6d') - .1, BJ, 9.0, ('raw', .3, 0)),
    (st('raise'), D3('raise'), 0, ('3d',)),
    (st('beijing'), D3('beijing'), 0, ('3d',)),
    (T('7d') - .1, K('n2_signal'), 0.0, ('seed', 700)),
    (T('7d') + 3.9, BJ, 18.0, ('raw', .3, 0)),
    (fe(5), D3('berlin'), 0, ('3d',)),
    (st('paris'), D3('paris'), 0, ('3d',)),
    (st('share'), D3('share'), 0, ('3d',)),
    (st('margin'), D3('margin'), 0, ('3d',)),
    (fe(6), P, 100.0, PR),
    (T('10a') - .1, K('s3_blocks'), 0.0, ('seed', 560)),
    (T('10a') + 5.8, BJ, 20.0, ('raw', .3, 0)),
    (T('10b') - .1, P, 42.0, PR),
]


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
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', src, '-t', f'{d:.3f}', '-an', '-vf', vf(mode, d) + ',fps=30,setsar=1,format=yuv420p',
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
