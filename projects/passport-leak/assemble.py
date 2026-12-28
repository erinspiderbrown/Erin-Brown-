"""Passport leak: voice timeline (voice-C clone parts, vo_c/parts), caption words, music-bed mix.
Outputs work/voice.wav, work/timeline.json, work/words_final.json, work/audio_final.wav.   usage: python3 assemble.py [--no-tx]"""
import json, subprocess, re, sys, os, difflib, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR = 44100
import parts_yt
LABS = list(parts_yt.V); SUB = {k: list(v) for k, v in parts_yt.P.items()}
SEC = ['A', 'BC', 'D', 'E', 'F', 'GH', 'IJK', 'L', 'MN', 'OQ', 'R', 'S']      # chapters: 0.55 s inside, 0.95 s between (YouTube recipe)
sec = lambda l: next(i for i, a in enumerate(SEC) if l in a)

def load(src, af=None):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vn'] + (['-af', af] if af else []) + ['-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
def lufs(x):
    p = subprocess.run(['ffmpeg', '-v', 'info', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], input=x.tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', p)[-1])
def trim(x):                             # YouTube assemble_vo.py: onset -0.10 s, last sound +0.30 s at a -50 dB floor, 30 ms in, 120 ms squared out
    x = np.concatenate([x, np.zeros(int(.4 * SR), np.float32)]); e = np.sqrt(np.convolve(x ** 2, np.ones(441) / 441, mode='same')); on = np.where(e > 0.003)[0]
    y = x[max(0, on[0] - int(.10 * SR)):min(len(x), on[-1] + int(.30 * SR))].copy(); fi, fo = int(.03 * SR), int(.12 * SR); y[:fi] *= np.linspace(0, 1, fi); y[-fo:] *= np.linspace(1, 0, fo) ** 2
    return y

out, tl, t = [np.zeros(int(.1 * SR), np.float32)], [], 0.1
for i, lab in enumerate(LABS):
    x = trim(load(f'voice_yt/parts/{lab}.mp3', 'loudnorm=I=-16:TP=-1.5'))
    tl.append(dict(i=i, lab=lab, t0=round(t, 3), t1=round(t + len(x) / SR, 3))); out.append(x); t += len(x) / SR
    gap = (0.55 if sec(LABS[i + 1]) == sec(lab) else 0.95) if i + 1 < len(LABS) else 7.0   # 7 s: end poll
    out.append(np.zeros(int(gap * SR), np.float32)); t += gap
voice = np.concatenate(out) * 10 ** (2 / 20)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'alimiter=limit=0.89:attack=3:release=60:level=disabled', '-c:a', 'pcm_f32le', 'work/voice.wav'], input=voice.tobytes(), check=True)
json.dump(tl, open('work/timeline_parts.json', 'w'), indent=1)
DUR = len(voice) / SR; print(f'voice {DUR:.2f}s')

if '--no-tx' not in sys.argv:
    from faster_whisper import WhisperModel
    m = WhisperModel('medium.en', device='cpu', compute_type='int8'); raw = []
    ONLY = next((a[7:].split(',') for a in sys.argv if a.startswith('--only=')), None)      # re-transcribe only these parts; shift the rest
    if ONLY: OLD = json.load(open('work/words_raw.json')); OT = json.load(open('work/timeline_old.json'))
    for p in tl:
        if ONLY and p['lab'] not in ONLY:
            d = p['t0'] - OT[p['i']]['t0']; raw.append([dict(w=w['w'], s=round(w['s'] + d, 3), e=round(w['e'] + d, 3)) for w in OLD[p['i']]]); continue
        x = voice[int(p['t0'] * SR):int(p['t1'] * SR)]
        a = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-ar', '16000', '-f', 'f32le', '-'], input=x.tobytes(), capture_output=True).stdout
        segs, _ = m.transcribe(np.frombuffer(a, np.float32), word_timestamps=True, language='en', beam_size=5)
        raw.append([dict(w=w.word.strip(), s=round(w.start + p['t0'], 3), e=round(w.end + p['t0'], 3)) for s in segs for w in s.words])
        print(p['lab'], ' '.join(w['w'] for w in raw[-1]), flush=True)
    json.dump(raw, open('work/words_raw.json', 'w'))
raw = json.load(open('work/words_raw.json'))
if '--tx-only' in sys.argv: sys.exit()
CAPS = json.load(open('captions.json')); CAP = {k: ' '.join(CAPS[l] for l in v) for k, v in SUB.items()}
def nz(w):
    w = w.lower().replace("’", "'").strip(".,?!'\"")
    if re.fullmatch(r"[\d.,%]+", w): w = w.replace(',', '').replace('%', '').lstrip('0').replace('.', '')
    return {'da': 'the', "'cause": 'cause', 'cuz': 'cause'}.get(w, w)
words = []
for p, seg in zip(tl, raw):
    D = CAP[p['lab']].split(); W = [w for w in seg if w['w']]
    dn, wn = [nz(x) for x in D], [nz(w['w']) for w in W]
    t = [None] * len(D)
    for m in difflib.SequenceMatcher(None, dn, wn, autojunk=False).get_matching_blocks():
        for k in range(m.size): t[m.a + k] = (W[m.b + k]['s'], W[m.b + k]['e'])
    if t[0] is None: t[0] = (W[0]['s'], W[0]['e']) if W else (p['t0'], p['t0'] + .3)
    if t[-1] is None: t[-1] = (max(W[-1]['s'], t[0][1]), W[-1]['e']) if W else (p['t1'] - .3, p['t1'])
    i = 0
    while i < len(D):           # spread unmatched words evenly between their matched neighbours
        if t[i] is None:
            j = i
            while t[j] is None: j += 1
            a0, b0 = t[i - 1][1], t[j][0]; n = j - i
            for k in range(n): t[i + k] = (a0 + (b0 - a0) * k / n, a0 + (b0 - a0) * (k + 1) / n)
            i = j
        i += 1
    for x, (s0, e0) in zip(D, t): words.append(dict(w=x, s=round(s0, 3), e=round(max(e0, s0 + .05), 3)))
    un = sum(1 for k in range(len(D)) if dn[k] not in wn)
    if un > len(D) * .3: print('WARN low match', p['lab'], un, len(D))
json.dump(words, open('work/words_final.json', 'w'), indent=0)
print(len(words), 'words')

# split the voice parts back into the shot labels (01-29) that shots.txt uses
i = 0; TL = []
for k, v in SUB.items():
    for l in v: n = len(CAPS[l].split()); TL.append(dict(lab=l, t0=words[i]['s'], t1=words[i + n - 1]['e'])); i += n
assert i == len(words)
for p in tl: q = [x for x in TL if x['lab'] in SUB[p['lab']]]; q[0]['t0'] = p['t0']; q[-1]['t1'] = p['t1'] - .2
json.dump(TL, open('work/timeline.json', 'w'), indent=1)
for p in TL: print(p['lab'], round(p['t0'], 2), round(p['t1'], 2))
T = {p['lab']: p for p in TL}
cues = [('../bryshon-nellum/music/A.mp3', 0, T['05']['t0']), ('../bryshon-nellum/music/B.mp3', T['05']['t0'], T['12']['t0']), ('../bryshon-nellum/music/M3.mp3', T['12']['t0'], T['19']['t0']), ('../bryshon-nellum/music/M4.mp3', T['19']['t0'], DUR)]
music = np.zeros(len(voice) + SR, np.float32)
for k, (f, a, b) in enumerate(cues):
    a0, b1 = max(0, a - 0.6), min(DUR, b + 0.6); x = load(f); n = int((b1 - a0) * SR)
    if len(x) < n: x = np.concatenate([x, x[::-1]] * (n // (2 * len(x)) + 1))      # ping-pong loop avoids a hard seam
    x = x[:n] * 10 ** ((-30.0 - lufs(x[:min(n, 60 * SR)])) / 20)
    fi, fo = int(1.2 * SR), int((3.0 if k == len(cues) - 1 else 1.2) * SR); x[:fi] *= np.linspace(0, 1, fi); x[-fo:] *= np.linspace(1, 0, fo)
    music[int(a0 * SR):int(a0 * SR) + n] += x
music = music[:len(voice)]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', 'work/music.wav'], input=music.tobytes(), check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'work/music.wav', '-i', 'work/voice.wav', '-filter_complex',
                '[1]asplit=2[v][k];[0][k]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=500[m];[v][m]amix=inputs=2:normalize=0,aformat=channel_layouts=stereo[o]',
                '-map', '[o]', '-ar', '48000', 'work/audio_mix.wav'], check=True)
def I(f): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
g = -14.0 - I('work/audio_mix.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'work/audio_mix.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.89:attack=3:release=60:level=disabled', '-ar', '48000', '-c:a', 'pcm_s24le', 'work/audio_final.wav'], check=True)
print('mix', subprocess.run(['ffmpeg', '-i', 'work/audio_final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Summary:')[-1])
