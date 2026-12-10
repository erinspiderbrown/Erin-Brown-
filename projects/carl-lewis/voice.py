"""House voice path (build.py): trim the take to -24 LUFS (adeclip if it peaks near 0), the approved polish chain,
then one static gain to -14 LUFS with a limiter only if the take was quieter than -14. Usage: voice.py in.mov out.wav"""
import re, subprocess, sys
src, out = sys.argv[1:3]
POLISH = 'highpass=f=60,afftdn=nr=8:nf=-48:tn=1,deesser=i=0.35:m=0.5:f=0.5,acompressor=threshold=-22dB:ratio=2:attack=8:release=160:makeup=1.5'
def meas(af):
    m = subprocess.run(['ffmpeg', '-hide_banner', '-i', src, '-vn', '-af', af + ',ebur128=peak=sample', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m)[-1]), float(re.findall(r'Peak:\s+(-?[\d.inf]+) dBFS', m)[-1])
i0, p0 = meas('anull')
pre = (['adeclip=window=55:overlap=75:arorder=8:threshold=10'] if p0 > -0.3 else []) + [f'volume={-24 - i0:.2f}dB']
ch = ','.join(pre) + ',' + POLISH
i1, _ = meas(ch)
g = -14 - i1; lim = 'alimiter=limit=0.84:attack=5:release=50:level=false'
for _ in range(3):
    lo, pk = meas(f'{ch},volume={g:.2f}dB,{lim}')
    if abs(-14 - lo) < 0.15: break
    g += -14 - lo
print(f'voice input {i0:.1f} LUFS peak {p0:+.1f} -> volume before polish; out {lo:.1f} LUFS peak {pk:+.1f}')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vn', '-af', f'{ch},volume={g:.2f}dB,{lim}', '-ar', '48000', '-c:a', 'pcm_s24le', out], check=True)
