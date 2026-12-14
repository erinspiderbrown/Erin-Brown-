"""Build the 1080x960 top-half track (holo3d renders, real footage and photos) on the voice timeline, muxed with
work/audio_final.wav. future.py takes it as the 'face' input (no talking head in this video).
Downscale only: 16:9 >=1080p -> crop 1215x1080 -> 1080x960; 720p sources are never used up here; photos are cropped from
the full-resolution file with a slow push (the crop window never drops below 1080x960 source pixels). Never enlarged.
usage: python3 build_top.py"""
import json, subprocess, os
from top_segs import SEG
os.chdir(os.path.dirname(os.path.abspath(__file__)))
DUR = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'work/audio_final.wav'],
                           capture_output=True, text=True).stdout)


def probe(src):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src],
                       capture_output=True, text=True).stdout.strip().split(',')
    return int(o[0]), int(o[1])


def vf(src, mode, d):
    if mode[0] == '3d': return 'scale=1080:960'
    if mode[0] == '3dfull':   # a full-screen render sitting under a full-screen shot: just take its middle
        return 'crop=1080:960:0:480'
    if mode[0] == 'land':     # >=1080p landscape: 9:8 window (x focus), downscale to 1080x960
        w, h = probe(src); cw = int(h * 1080 / 960) // 2 * 2
        return f"crop={cw}:{h}:(iw-{cw})*{mode[1]}:0,scale=1080:960:flags=lanczos"
    if mode[0] == 'photo':    # (photo, fx, fy, z0, z1): crop window shrinks from z0 to z1 of the 9:8 cover box, centred on (fx, fy)
        w, h = probe(src); fx, fy = mode[1], mode[2]; z0, z1 = mode[3], mode[4]
        bw, bh = (w, w * 960 / 1080) if w / h < 1080 / 960 else (h * 1080 / 960, h)     # largest 9:8 box
        assert bw * min(z0, z1) >= 1080, f'{src}: crop would enlarge ({bw * min(z0, z1):.0f} px wide)'
        n = max(1, int(round(d * 30)))   # ffmpeg crop sizes are fixed at init, so the push is a zoompan over the 9:8 box (downscale only)
        zz = f"1/({z0}+({z1}-{z0})*min(1\\,on/{n}))"
        return (f"crop={int(bw)}:{int(bh)}:({w}-{int(bw)})*{fx}:({h}-{int(bh)})*{fy},"
                f"zoompan=z='{zz}':x='(iw-iw/zoom)*{fx}':y='(ih-ih/zoom)*{fy}':d=1:s=1080x960:fps=30")
    raise ValueError(mode)


os.makedirs('work/top', exist_ok=True)
parts = []
for k, (t0, src, ss, mode) in enumerate(SEG):
    t1 = SEG[k + 1][0] if k + 1 < len(SEG) else DUR
    d = t1 - t0; out = f'work/top/{k:02d}.mp4'
    img = src.lower().endswith(('.jpg', '.jpeg', '.png'))
    inp = (['-loop', '1', '-framerate', '30', '-i', src] if img else ['-ss', f'{ss:.3f}', '-i', src])
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + inp + ['-t', f'{d:.3f}', '-an',
                    '-vf', vf(src, mode, d) + ',fps=30,setsar=1,format=yuv420p', '-c:v', 'libx264', '-crf', '12', '-preset', 'fast',
                    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], check=True)
    got = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout)
    if got < d - .05:   # source too short: hold its last frame
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', f'tpad=stop_mode=clone:stop_duration={d - got + .1:.3f}', '-t', f'{d:.3f}',
                        '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', out + '.tmp.mp4'], check=True); os.replace(out + '.tmp.mp4', out)
    parts.append(out); print(k, f'{t0:7.2f}-{t1:7.2f}', src, ss, f'{got:.2f}', flush=True)
open('work/top/list.txt', 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/top/list.txt', '-i', 'work/audio_final.wav',
                '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-r', '30', '-c:a', 'pcm_s24le',
                '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-t', f'{DUR:.3f}', 'work/top.mov'], check=True)
print('top', DUR)
