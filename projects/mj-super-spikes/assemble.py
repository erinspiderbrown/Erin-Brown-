"""MJ super-spikes TikTok: voice timeline (voice-C clone parts, vo_c/parts), caption words, music-bed mix.
Outputs work/voice.wav, work/timeline.json, work/words_final.json, work/audio_final.wav.   usage: python3 assemble.py [--no-tx]"""
import json, subprocess, re, sys, os, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR = 44100
LABS = list(json.load(open('parts_c.json')))
sec = lambda l: re.match(r'\d+', l).group()
HOLD = {'1d': 0.3, '2c2': 0.3, '3b': 0.4, '6b': 0.3, '7c': 0.4, '8c': 0.3, '9c': 0.5}   # air after big lines

def load(src):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
def lufs(x):
    p = subprocess.run(['ffmpeg', '-v', 'info', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], input=x.tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', p)[-1])
def trim(x):
    e = np.sqrt(np.convolve(x ** 2, np.ones(441) / 441, mode='same')); on = np.where(e > 0.01)[0]
    return x[max(0, on[0] - int(.06 * SR)):min(len(x), on[-1] + int(.12 * SR))]

out, tl, t = [np.zeros(int(.25 * SR), np.float32)], [], 0.25
for i, lab in enumerate(LABS):
    x = trim(load(f'vo_c/parts/{lab}.mp3')); x = x * 10 ** ((-14.0 - lufs(x)) / 20)
    tl.append(dict(i=i, lab=lab, t0=round(t, 3), t1=round(t + len(x) / SR, 3))); out.append(x); t += len(x) / SR
    if i + 1 < len(LABS): gap = (0.55 if sec(LABS[i + 1]) == sec(lab) else 0.95) + HOLD.get(lab, 0)
    else: gap = 4.0                     # room for the end poll
    out.append(np.zeros(int(gap * SR), np.float32)); t += gap
voice = np.concatenate(out)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'alimiter=limit=0.84:attack=3:release=60:level=disabled', '-c:a', 'pcm_f32le', 'work/voice.wav'], input=voice.tobytes(), check=True)
json.dump(tl, open('work/timeline.json', 'w'), indent=1)
DUR = len(voice) / SR; print(f'voice {DUR:.2f}s')
for p in tl: print(p['lab'], p['t0'], p['t1'])

if '--no-tx' not in sys.argv:
    from faster_whisper import WhisperModel
    m = WhisperModel('medium.en', device='cpu', compute_type='int8'); raw = []
    for p in tl:
        x = voice[int(p['t0'] * SR):int(p['t1'] * SR)]
        a = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-ar', '16000', '-f', 'f32le', '-'], input=x.tobytes(), capture_output=True).stdout
        segs, _ = m.transcribe(np.frombuffer(a, np.float32), word_timestamps=True, language='en', beam_size=5)
        raw.append([dict(w=w.word.strip(), s=round(w.start + p['t0'], 3), e=round(w.end + p['t0'], 3)) for s in segs for w in s.words])
        print(p['lab'], ' '.join(w['w'] for w in raw[-1]), flush=True)
    json.dump(raw, open('work/words_raw.json', 'w'))
raw = json.load(open('work/words_raw.json'))
TIMES = {'1932': '19.32', '1931': '19.31', '1966': '19.66', '1930': '19.30', '1922': '19.22', '1914': '19.14', '1919': '19.19', '920': '9.20',
         '4318': '43.18', '4349': '43.49', '3085': '30.85', '1152': '11.52', '2122': '21.22', '4303': '43.03', '4338': '43.38', '4339': '43.39'}
def fix(w):
    m = re.match(r'^(.*?)([\d.\-]*\d)([.,?!]*)$', w)
    if m:
        k = m.group(2).replace('-', '').replace('.', '')
        if k in TIMES: return m.group(1) + TIMES[k] + m.group(3)
    return {'hundreds': 'hundredths', 'Wade': 'Wayde', 'Van': 'van', 'Nieker,': 'Niekerk,', 'VanNiekerk,': 'van Niekerk,', '100th.': 'hundredth.'}.get(w, w)
words = []
for seg in raw:
    for w in seg:
        if words and re.match(r'^(\.\d|%|-\d)', w['w']) and w['s'] - words[-1]['e'] < 0.6 and words[-1]['w'][-1:].isdigit():
            words[-1]['w'] = fix((words[-1]['w'] + w['w']).replace('-', '.')); words[-1]['e'] = w['e']; continue
        w = dict(w); w['w'] = fix(w['w']); words.append(w)
lw = lambda i: words[i]['w'].lower().strip('.,?!')
PAIR = {('by', '100'): (None, 'a hundredth.'), ('by', '200'): (None, 'two hundredths.'), ('42', 'nine'): ('42.9', ''), ('after', '200'): ('at the', None),
        ('reynolds', 'world'): ("Reynolds'", None)}
for i in range(len(words) - 1):
    k = (lw(i), lw(i + 1))
    if k in PAIR:
        a, b = PAIR[k]
        if a: words[i]['w'] = a
        if b is not None: words[i + 1]['w'] = b
    if lw(i + 1) == 'something' and re.match(r'^4[23]\.\d$', lw(i)): words[i + 1]['w'] = 'something,' if words[i + 1]['w'].endswith(',') else words[i + 1]['w']
REPL = {'hundreds,': 'hundredths,', 'bolts': "Bolt's", "Superspike's": 'super spikes', 'wade': 'Wayde', 'nieker.': 'Niekerk,', 'Prime': 'prime'}
for w in words: w['w'] = REPL.get(w['w'], w['w'])
words[0]['w'] = 'Prime'
for i in range(len(words) - 1):   # whisper doubled "but" at the start of part 10
    if lw(i) == 'but' and lw(i + 1) == 'but': words[i]['w'] = None
words = [w for w in words if w['w']]
json.dump(words, open('work/words_final.json', 'w'), indent=0)
print(len(words), 'words:', ' '.join(w['w'] for w in words))

T = {p['lab']: p for p in tl}
cues = [('music/A.mp3', 0, T['3a']['t0']), ('music/B.mp3', T['3a']['t0'], T['7a']['t0']), ('music/M3.mp3', T['7a']['t0'], T['9a']['t0']), ('music/M4.mp3', T['9a']['t0'], DUR)]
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
