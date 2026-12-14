"""LA28 women's 100m (voice C long-form): build the voice timeline from the gated VO parts, caption words,
and the music-bed mix.  Outputs work/voice.wav, work/timeline.json, work/words_final.json, work/audio_final.wav.
usage: python3 assemble.py [--no-tx]"""
import json, subprocess, re, sys, os, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR = 44100
PARTS = list(json.load(open('parts.json')))                 # order = script order
sec = lambda l: int(re.match(r'\d+', l).group())
HOLD = {'1b': 0.5, '2b': 0.4, '7b2': 0.6, '8c': 0.4, '13b': 3.0}   # extra air after big lines


def load(src):
    cmd = ['ffmpeg', '-v', 'error', '-i', src, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).copy()


def lufs(x):
    p = subprocess.run(['ffmpeg', '-v', 'info', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'],
                       input=x.tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', p)[-1])


def trim(x, th=10 ** (-45 / 20)):
    a = np.abs(x); idx = np.where(a > th)[0]
    if not len(idx): return x
    s, e = max(0, idx[0] - int(.03 * SR)), min(len(x), idx[-1] + int(.08 * SR))
    return x[s:e]


out, tl, t = [np.zeros(int(.3 * SR), np.float32)], [], 0.3
for i, lab in enumerate(PARTS):
    x = trim(load(f'vo/{lab}.mp3'))
    x = x * 10 ** ((-16.0 - lufs(x)) / 20)                 # one static gain per part (no compression)
    tl.append(dict(i=i, label=lab, sec=sec(lab), t0=round(t, 3), t1=round(t + len(x) / SR, 3)))
    out.append(x); t += len(x) / SR
    nxt = PARTS[i + 1] if i + 1 < len(PARTS) else None
    gap = (0.55 if nxt and sec(nxt) == sec(lab) else 0.95) + HOLD.get(lab, 0)
    out.append(np.zeros(int(gap * SR), np.float32)); t += gap
voice = np.concatenate(out)
os.makedirs('work', exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_f32le', 'work/voice.wav'], input=voice.tobytes())
json.dump(tl, open('work/timeline.json', 'w'), indent=1)
DUR = len(voice) / SR
print(f'voice {DUR:.2f}s ({DUR/60:.2f} min)')

# ---------- captions ----------
if '--no-tx' not in sys.argv:
    from faster_whisper import WhisperModel
    m = WhisperModel('medium.en', device='cpu', compute_type='int8')
    raw = []
    for p in tl:
        x = voice[int(p['t0'] * SR):int(p['t1'] * SR)]
        a = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-ar', '16000', '-f', 'f32le', '-'],
                           input=x.tobytes(), capture_output=True).stdout
        segs, _ = m.transcribe(np.frombuffer(a, np.float32), word_timestamps=True, language='en')
        raw.append([dict(w=w.word.strip(), s=round(w.start + p['t0'], 3), e=round(w.end + p['t0'], 3)) for s in segs for w in s.words])
        print(p['label'], ' '.join(w['w'] for w in raw[-1]), flush=True)
    json.dump(raw, open('work/words_raw.json', 'w'))
raw = json.load(open('work/words_raw.json'))
FIX = json.load(open('captions_fix.json')) if os.path.exists('captions_fix.json') else {}
words = []
for seg in raw:
    for w in seg:
        if words and re.match(r'^(\.\d|%|-)', w['w']) and w['s'] - words[-1]['e'] < 0.6 and words[-1]['w'][-1:].isdigit():
            words[-1]['w'] += w['w']; words[-1]['e'] = w['e']; continue
        w = dict(w); w['w'] = FIX.get(w['w'], w['w']); words.append(w)
# glue split tokens: "L .A." "Jefferson -Wooden" "Sha 'Carri" "11 o 'clock" "LA -28"
g = []
for w in words:
    if g and re.match(r"^(-[A-Za-z0-9]|'[A-Za-z]|\.[A-Z])", w['w']) and w['s'] - g[-1]['e'] < 0.5:
        g[-1]['w'] += w['w']; g[-1]['e'] = w['e']; continue
    g.append(w)
words = g
# sequence fixes (checked against parts.json script + research.md); each source run -> replacement tokens
SEQ = [("L.A.", "LA"), ("301 day", "Three 100s in one day,"), ("and aint", "And ain't"), ("mess", "Mess"), ("every single time.", "Every single time."), ("Cause", "'Cause"), ("300s", "three 100s"), ("750", "7:50"), ("920.", "9:20."),
       ("7.45", "7:45"), ("11 o'clock", "11 o'clock"), ("8.40", "8:40"), ("10.45.", "10:45."),
       ("Julianne Alfrie,", "Julien Alfred,"), ("Julian Alfred,", "Julien Alfred,"), ("meats", "meets"),
       ("1072", "10.72"), ("Jefferson-Wooden", "Jefferson-Wooden"), ("1061", "10.61"), ("1061,", "10.61,"), ("1062", "10.62"),
       ("Silva", "silver"), ("Thompson-Hara", "Thompson-Herah"), ("1097,", "10.97,"), ("LA-28", "LA28"),
       ("the world record steel flow joe 1049 from 1988", "The world record? Still Flo-Jo, 10.49, from 1988."),
       ("i ain't saying", "I ain't saying"), ("in la but", "in LA. But"), ("people i don't know man", "people, I don't know, man.")]
for src, rep in SEQ:
    a, b = src.split(), rep.split(); i = 0
    while i <= len(words) - len(a):
        if [w['w'] for w in words[i:i + len(a)]] == a:
            s0, e0 = words[i]['s'], words[i + len(a) - 1]['e']; d = (e0 - s0) / len(b)
            words[i:i + len(a)] = [dict(w=x, s=round(s0 + k * d, 3), e=round(s0 + (k + 1) * d, 3)) for k, x in enumerate(b)]
            i += len(b)
        else: i += 1
json.dump(words, open('work/words_final.json', 'w'), indent=0)
print(len(words), 'words')

# ---------- music beds (owner's ElevenLabs score) ----------
first = {}
for p in tl: first.setdefault(p['sec'], p['t0'])
B = lambda s: first[s]
cues = [('music/M1.mp3', 0, B(3)), ('music/M2.mp3', B(3), B(5)), ('music/M3.mp3', B(5), B(7)),
        ('music/M4.mp3', B(7), B(9)), ('music/M5.mp3', B(9), B(11)), ('music/M6.mp3', B(11), DUR)]
music = np.zeros(len(voice) + SR, np.float32)
for k, (f, a, b) in enumerate(cues):
    a0, b1 = max(0, a - 0.6), min(DUR, b + 0.6); x = load(f)
    n = int((b1 - a0) * SR)
    if len(x) < n: x = np.tile(x, n // len(x) + 1)
    x = x[:n] * 10 ** ((-30.0 - lufs(x[:min(n, 60 * SR)])) / 20)
    fi, fo = int(1.2 * SR), int((3.0 if k == len(cues) - 1 else 1.2) * SR)
    x[:fi] *= np.linspace(0, 1, fi); x[-fo:] *= np.linspace(1, 0, fo)
    music[int(a0 * SR):int(a0 * SR) + n] += x
music = music[:len(voice)]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', 'work/music.wav'], input=music.tobytes())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'work/music.wav', '-i', 'work/voice.wav', '-filter_complex',
                '[1]asplit=2[v][k];[0][k]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=500[m];[v][m]amix=inputs=2:normalize=0,aformat=channel_layouts=stereo[o]',
                '-map', '[o]', '-ar', '48000', 'work/audio_mix.wav'])
def I(f): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
g = -14.0 - I('work/audio_mix.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'work/audio_mix.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.89:attack=3:release=60:level=disabled', '-ar', '48000', '-c:a', 'pcm_s24le', 'work/audio_final.wav'])
print('mix', subprocess.run(['ffmpeg', '-i', 'work/audio_final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Summary:')[-1])
