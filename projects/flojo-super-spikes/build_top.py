"""Build the 1080x960 top-half track for future.py (no talking head on this video): the 3D scenes in their cue windows and,
in between, sharp Flo-Jo agency photos from the 1080-wide Brut vertical (unscaled 1080x960 window, Brut logo removed with delogo,
burned-in captions kept below the window), Commons photos (downscaled only) and 1920x1080 footage (downscaled only).
720p footage is NOT used up here; it goes in the bottom half (make_plan.py). Muxed with work/audio_final.wav.
usage: python3 build_top.py"""
import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B = 'broll/'
C = json.load(open('3d/cues.json')); st = lambda n: C[n]['start']; en = lambda n: C[n]['start'] + C[n]['dur']
TL = {p['lab']: p for p in json.load(open('work/timeline.json'))}
T = lambda lab: TL[lab]['t0']
W = json.load(open('work/words_final.json'))
def at(word, after):
    return next(x['s'] for x in W if x['s'] >= after and word.lower() in (x['w'] or '').lower())
DUR = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'work/audio_final.wav'], capture_output=True, text=True).stdout)
P = lambda n: B + 'img_' + n + '.jpg'
BR = B + 'vid_flojo_brut_records_vertical.mp4'
D3 = lambda n: '3d/out/' + n + '.mp4'
# Brut Flo-Jo photo runs (source s): 7-14.9 Seoul 569 finish/running, 11-13.9 purple, 41-49.8 trials purple, 51-56.9 celebration/arms up,
# 69-80.9 Seoul 569 (crouch, running, smile, flag), 106-109.9 nails+medals / smile, 110-118.9 hood / purple run, 248-251.9 smile, 273-277 pink
BRUT = ('brut',)
SEG = [
    (0.0, BR, 42.0, BRUT),
    (T('1a2') - .1, BR, 7.0, BRUT),
    (st('records'), D3('records'), 0, ('3d',)),
    (en('records'), BR, 110.0, BRUT),
    (en('records') + 3.9, BR, 46.0, BRUT),
    (T('2a') - .1, BR, 11.0, BRUT),
    (T('2a') + 3.8, BR, 248.0, BRUT),
    (at('nails', 30) - .9, BR, 106.0, BRUT),
    (at('wearin', 34) - 1.0, BR, 273.5, BRUT),
    (T('2b') - .1, P('flojo_brisco_1984trials'), 0, ('img', .6, .4, 1)),
    (st('jump100'), D3('jump100'), 0, ('3d',)),
    (en('jump100'), BR, 69.0, BRUT),
    (T('3a2') - .1, P('seoul_olympicstadium_opening1984'), 0, ('img', .5, .55, -1)),
    (T('3b') - .1, BR, 76.9, BRUT),
    (T('3b') + 3.9, P('seoul_olympicstadium'), 0, ('img', .5, .5, 1)),
    (st('jump200'), D3('jump200'), 0, ('3d',)),
    (st('wind'), D3('wind'), 0, ('3d',)),
    (en('wind'), BR, 108.0, BRUT),
    (en('wind') + 3.9, BR, 51.0, BRUT),
    (en('wind') + 9.8, BR, 114.0, BRUT),
    (T('5a') - .1, P('flojo_reagan_ovaloffice1988'), 0, ('img', .8, .3, -1)),
    (T('5b') - .1, P('flojo_portrait1988_small'), 0, ('raw', .5, .15)),
    (T('5c') - .1, P('flojo_plaque_missionviejo'), 0, ('img', .12, .3, 1)),
    (T('6a') - .1, P('spikes_nike'), 0, ('img', .55, .5, 1)),
    (at('carbon', 165) + .4, B + 'vid_fraserpryce_eugene2022_100m.mp4', 7.0, ('land', .5)),
    (st('list100'), D3('list100'), 0, ('3d',)),
    (st('list200'), D3('list200'), 0, ('3d',)),
    (en('list200'), P('shericka_jackson_lausanne_vertical'), 0, ('img', .5, .12, 1)),
    (at('Melissa', 200) - .3, P('jeffersonwooden_zurich2026_vertical'), 0, ('img', .5, .12, -1)),
    (st('studies'), D3('studies'), 0, ('3d',)),
    (st('proj'), D3('proj'), 0, ('3d',)),
    (st('legal'), D3('legal'), 0, ('3d',)),
    (st('worst'), D3('worst'), 0, ('3d',)),
    (en('worst'), BR, 41.0, BRUT),
    (T('9b2') - .1, BR, 55.0, BRUT),
    (T('9b2') + 1.9, BR, 7.0, BRUT),
    (T('9c') - .1, B + 'vid_gabbythomas_time_how_she_won.mp4', 5.0, ('land', 0)),
    (T('9c') + 5.2, B + 'vid_gabbythomas_time_how_she_won.mp4', 24.0, ('land', 0)),
    (T('10a') - .1, P('100m_women_final_budapest2023'), 0, ('img', .3, .5, 1)),
    (at('1988', 290) - .3, BR, 77.0, BRUT),
    (T('10a2') - .1, D3('records'), 2.0, ('3d',)),
    (T('10b') - .1, D3('proj'), 0, ('3d',)),
    (T('10c') - .1, P('aljoyner_plaque_missionviejo'), 0, ('img', .12, .3, 1)),
    (at('Well', 318) - .2, BR, 248.0, BRUT),
    (T('11') - .1, BR, 273.0, BRUT),
    (T('11') + 3.8, BR, 41.5, BRUT),
]


def vf(mode, d):
    if mode[0] == '3d': return 'scale=1080:960'
    if mode[0] == 'brut':   # 1080-wide Brut vertical: fixed 1080x960 window above its captions, never scaled; logo removed
        return 'crop=1080:960:0:100,delogo=x=760:y=160:w=270:h=150'
    if mode[0] == 'raw':    # photo between 1080 and ~1200 wide: plain 1080x960 crop, no scaling
        return f"crop=1080:960:(iw-1080)*{mode[1]}:(ih-960)*{mode[2]}"
    if mode[0] == 'land':   # 1920x1080 video: 1215x1080 slice downscaled to 1080x960
        return f"crop=1215:1080:(iw-1215)*{mode[1]}:0,scale=1080:960:flags=lanczos"
    if mode[0] == 'img':    # photo: downscale to cover 1200x1067, then a slow horizontal drift of a 1080x960 window
        fx, fy, dr = mode[1:]; a, b = (0, 1) if dr > 0 else (1, 0)
        return (f"scale=1200:1067:force_original_aspect_ratio=increase:flags=lanczos,crop=1200:1067:(iw-1200)*{fx}:(ih-1067)*{fy},"
                f"crop=1080:960:'120*({a}+({b}-{a})*min(t/{d:.2f}\\,1))':53")


if __name__ == '__main__':
    os.makedirs('work/top', exist_ok=True)
    assert all(SEG[i][0] < SEG[i + 1][0] for i in range(len(SEG) - 1)), [(a[0], b[0]) for a, b in zip(SEG, SEG[1:]) if a[0] >= b[0]]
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
        parts.append(out); print(k, f'{t0:7.2f}-{t1:7.2f} {d:5.2f}', src, ss, f'{got:.2f}')
    open('work/top/list.txt', 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/top/list.txt', '-i', 'work/audio_final.wav',
                    '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-r', '30', '-c:a', 'pcm_s24le',
                    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-t', f'{DUR:.3f}', 'work/top.mov'], check=True)
    print('top', DUR)
