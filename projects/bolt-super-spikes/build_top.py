"""Build the 1080x960 top-half track (3D sims, 1080p+ footage, the owner's own face for his two soundbites) on the voice
timeline, muxed with work/audio_final.wav.  future.py takes it as the 'face' input.
Downscale only: 1080p landscape -> crop 1215x1080 -> 1080x960; vertical 1080x1920 -> crop.  Never enlarged.
usage: python3 build_top.py"""
import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NT = '../new-talk/br/'
TL = {p['i']: p for p in json.load(open('work/timeline.json'))}
DUR = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'work/audio_final.wav'], capture_output=True, text=True).stdout)
B1, B2 = TL[1], TL[9]         # test30 bite, rylan bite
# (t0, src, ss, mode)  mode: 'land' (16:9 >=1080p, focus x), 'vert' (1080x1920, crop y), 'face' (owner's export: face area, pad top), '3d'
SEG = [
    (0.0, NT + 'vid_bolt_958_berlin.mp4', 14.0, ('land', .5)),
    (10.6, NT + 'vid_bolt_958_berlin.mp4', 36.2, ('land', .45)),
    (14.4, 'br/vid_puma_bolt_train_ad_clean.mp4', 3.6, ('land', .55)),
    (18.2, 'br/vid_puma_bolt_train_ad_clean.mp4', 4.2, ('land', .5)),
    (20.6, 'br/vid_puma_bolt_train_ad_clean.mp4', 5.0, ('land', .35)),
    (24.6, 'br/vid_puma_bolt_train_ad_clean.mp4', 8.0, ('land', .5)),
    (27.6, '3d/projection.mp4', 34.0, ('3d',)),
    (B1['t0'] - .05, 'sb/test30.mp4', 0.0, ('face',)),
    (B1['t1'] + .2, '3d/spike.mp4', 0.0, ('3d',)),
    (57.4, 'br/vid_puma_bolt_train_ad_clean.mp4', 9.3, ('land', .5)),
    (60.6, NT + 'vid_bolt_958_berlin.mp4', 21.0, ('land', .5)),
    (66.2, 'br/vid_puma_bolt_gowild_vertical.mp4', 8.4, ('vert', .15)),
    (70.2, '3d/spike.mp4', 5.0, ('3d',)),
    (TL[4]['t0'] - .1, '3d/splits.mp4', 0.0, ('3d',)),
    (TL[5]['t0'] - .1, '3d/studies.mp4', 0.0, ('3d',)),
    (TL[6]['t0'] - .1, '3d/projection.mp4', 0.0, ('3d',)),
    (TL[8]['t0'] - .1, '3d/depth.mp4', 0.0, ('3d',)),
    (B2['t0'] - .05, 'sb/rylan.mp4', B2['ss'], ('face',)),
    (B2['t1'] + .2, '3d/ghost.mp4', 0.0, ('vert', .2)),        # hidden under the full-screen ghost race
    (TL[11]['t0'] - .1, '3d/leg.mp4', 0.0, ('3d',)),
    (TL[11]['t0'] + 32.4, 'br/vid_puma_bolt_train_ad_clean.mp4', 18.0, ('land', .6)),
    (TL[11]['t0'] + 37.4, 'br/vid_puma_bolt_train_ad_clean.mp4', 20.0, ('land', .6)),
    (TL[11]['t0'] + 40.4, 'br/vid_puma_bolt_gowild_vertical.mp4', 5.0, ('vert', .12)),
    (TL[14]['t0'] - .1, NT + 'vid_bolt_958_berlin.mp4', 14.0, ('land', .5)),
    (TL[14]['t0'] + 10.0, 'br/vid_puma_bolt_gowild_vertical.mp4', 8.6, ('vert', .15)),
    (TL[14]['t0'] + 14.0, 'br/vid_puma_bolt_gowild_vertical.mp4', 7.0, ('vert', .05)),
    (TL[14]['t0'] + 18.0, NT + 'vid_bolt_958_berlin.mp4', 36.2, ('land', .45)),
]


def vf(mode):
    if mode[0] == '3d': return 'scale=1080:960'
    if mode[0] == 'land':     # 1920x1080 -> 1215x1080 window -> 1080x960 (downscale)
        return f"crop=1215:1080:(iw-1215)*{mode[1]}:0,scale=1080:960:flags=lanczos"
    if mode[0] == 'vert':     # 1080x1920 -> 1080x960 window
        return f"crop=1080:960:0:(ih-960)*{mode[1]}"
    if mode[0] == 'face':     # owner's split export: face area 0..900 (burned old captions start ~930), pad 60 px of his dark backdrop on top
        return "crop=1080:900:0:0,pad=1080:960:0:60:color=0x141414"


os.makedirs('work/top', exist_ok=True)
parts = []
for k, (t0, src, ss, mode) in enumerate(SEG):
    t1 = SEG[k + 1][0] if k + 1 < len(SEG) else DUR
    d = t1 - t0; out = f'work/top/{k:02d}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', src, '-t', f'{d:.3f}', '-an',
                    '-vf', vf(mode) + ',fps=30,setsar=1,format=yuv420p', '-c:v', 'libx264', '-crf', '12', '-preset', 'fast',
                    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], check=True)
    got = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout)
    if got < d - .05:   # source too short: freeze its last frame for the rest
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', f'tpad=stop_mode=clone:stop_duration={d - got + .1:.3f}', '-t', f'{d:.3f}',
                        '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', out + '.tmp.mp4'], check=True); os.replace(out + '.tmp.mp4', out)
    parts.append(out); print(k, f'{t0:7.2f}-{t1:7.2f}', src, ss, f'{got:.2f}')
open('work/top/list.txt', 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/top/list.txt', '-i', 'work/audio_final.wav',
                '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-r', '30', '-c:a', 'pcm_s24le',
                '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-t', f'{DUR:.3f}', 'work/top.mov'], check=True)
print('top', DUR)
