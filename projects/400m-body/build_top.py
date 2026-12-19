"""1080x960 top-half track for future.py (no talking head): the 3D data scenes in their cue windows and, between them,
1920x1080 race footage (unscaled 1080x960 crops or a 1215x1080 slice downscaled) and unscaled 1080x960 crops of the 1080x1920
Seedance clips. 720p footage is not used up here (bottom half only). The full-screen moments (tl.FULL) cover this track.
usage: python3 build_top.py"""
import subprocess, os
from tl import T, at, st, en, DUR, K, FULL
X8, HS = 'broll/dm_x8ngul1.mp4', 'broll/dm_x2jz9aj.mp4'   # Budapest 2023 men's 400 final; Armory HS 400: only 0:56-1:20 used (no LiveLeak mark or FLO bar there); left crops miss the TUXBOARD mark
D3 = lambda n: '3d/out/' + n + '.mp4'
fe = lambda i: FULL[i][1]
SEG = [
    (0.0, X8, 18.0, ('land', .5)),
    (T('1c') - .1, HS, 56.0, ('raw', .05, 1)),
    (at('inside', 17) - .2, K('s5_heartlungs'), 1.4, ('seed', 520)),
    (at('research', 21) - .3, X8, 4.0, ('land', .5)),
    (fe(2), X8, 1.0, ('land', .5)),
    (st('fuel'), D3('fuel'), 0, ('3d',)),
    (en('fuel'), X8, 7.0, ('land', .5)),
    (st('mj1'), D3('mj1'), 0, ('3d',)),
    (st('energy'), D3('energy'), 0, ('3d',)),
    (st('vitals'), D3('vitals'), 0, ('3d',)),
    (en('vitals'), X8, 12.0, ('land', .5)),
    (T('4b') - .1, K('s8_collapse'), 0.6, ('seed', 560)),
    (T('4b') + 5.2, X8, 9.0, ('land', .5)),
    (st('ph'), D3('ph'), 0, ('3d',)),
    (en('ph'), X8, 17.0, ('land', .5)),
    (at('bear', 120) - .3, K('test1_bear_hook'), 2.6, ('seed', 420)),
    (st('mj2'), D3('mj2'), 0, ('3d',)),
    (st('wvn'), D3('wvn'), 0, ('3d',)),
    (en('wvn'), X8, 20.0, ('land', .5)),
    (T('5f') - .1, K('s5_heartlungs'), 3.5, ('seed', 520)),
    (T('5f') + 2.4, X8, 14.0, ('land', .5)),
    (T('6a') - .1, HS, 76.0, ('raw', .05, 1)),
    (T('6b') - .1, K('test2_muscle_fuel'), .3, ('seed', 480)),
    (T('6b') + 5.6, X8, 22.0, ('land', .5)),
    (T('6c') - .1, HS, 68.0, ('raw', .05, 1)),
    (fe(8), X8, 25.0, ('land', .5)),
    (T('7a') - .1, X8, 2.0, ('land', .5)),
    (st('fatigue'), D3('fatigue'), 0, ('3d',)),
    (en('fatigue'), X8, 28.0, ('land', .5)),
    (st('lactate'), D3('lactate'), 0, ('3d',)),
    (st('recovery'), D3('recovery'), 0, ('3d',)),
    (en('recovery'), X8, 24.0, ('land', .5)),
    (st('quote'), D3('quote'), 0, ('3d',)),
    (en('quote'), X8, 20.0, ('land', .5)),
    (fe(12), HS, 64.0, ('raw', .05, 1)),
    (T('9d') - .1, X8, 0.0, ('land', .5)),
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
