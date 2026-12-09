"""Cut dead air out of a talking-head take and remap word timings to match.
usage: python3 tighten.py <face.mov> <words.json> <out_face.mov> <out_words.json> [noise_db=-38] [min_pause=0.35] [pad=0.12]
Keeps `pad` seconds of breath on each side of every pause, adds 15 ms audio fades at each joint."""
import json, re, subprocess, sys
src, wj, out_v, out_w = sys.argv[1:5]
noise = sys.argv[5] if len(sys.argv) > 5 else '-38'
mind = float(sys.argv[6]) if len(sys.argv) > 6 else 0.35
PAD = float(sys.argv[7]) if len(sys.argv) > 7 else 0.12
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                           capture_output=True, text=True).stdout)
log = subprocess.run(['ffmpeg', '-i', src, '-af', f'silencedetect=noise={noise}dB:d={mind}', '-f', 'null', '-'],
                     capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
FR = 30.0   # snap every cut to the 30 fps frame grid so each piece's audio and video lengths match (no lip-sync drift)
cuts = [(round((a + PAD) * FR) / FR, round((b - PAD) * FR) / FR) for a, b in zip(st, en) if b - a - 2 * PAD > 0.08]
ranges, s = [], 0.0
for a, b in cuts: ranges.append((s, a)); s = b
ranges.append((s, int(dur * FR) / FR))
def remap(t):
    acc = 0
    for a, b in ranges:
        if t < a: return acc
        if t <= b: return acc + t - a
        acc += b - a
    return acc
W = json.load(open(wj))
for w in W: w['s'], w['e'] = round(remap(w['s']), 3), round(remap(w['e']), 3)
json.dump(W, open(out_w, 'w'))
# Low-memory cut (Dec 2026: a 5-min take ran out of memory as one big trim/concat graph, and per-piece encodes drifted
# ~0.2 s out of sync): one streaming pass with select/aselect over the frame-aligned ranges keeps audio and video exact.
# The joints sit inside pauses (pad of breath on each side), so no fades are needed.
expr = '+'.join(f'between(t,{a:.4f},{b - 0.0005:.4f})' for a, b in ranges)
r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src,
                    '-vf', f"select='{expr}',setpts=N/FRAME_RATE/TB", '-af', f"aselect='{expr}',asetpts=N/SR/TB",
                    '-c:v', 'libx264', '-crf', '10', '-preset', 'fast', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                    '-colorspace', 'bt709', '-c:a', 'pcm_s24le', out_v], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr[-2000:])
new = sum(b - a for a, b in ranges)
print(f'{dur:.2f}s -> {new:.2f}s ({len(cuts)} pauses cut)')
if new < 61: print('WARNING: under 61 s, too short for the 1:01 TikTok minimum')
