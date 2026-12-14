"""LA28 Coliseum TikTok (5+ min): voice timeline from the voice-C clone parts (vo/*.mp3, all PASS accent_gate), caption
words, and the music-bed mix.  Outputs work/voice.wav, work/timeline.json, work/words_final.json, work/audio_final.wav.
Gaps: 0.55 s inside a section, 0.95 s between sections (YouTube-chat voice-C recipe).
usage: python3 assemble.py [--no-tx]"""
import json, subprocess, re, sys, os, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR = 44100
LABELS = "1a 1b 2a 2b 3a 3b 3c 3d 4a 4b 4c 5a 5b 6a 6b 6c 7a 7b 8a 8b 8c 8d 9a 9b 10a 10b 10c 11a 11b 11c 11d 12a".split()
HOLD = {'1b': 0.3, '3d': 0.3, '6c': 0.4, '10b': 0.3}      # a little extra air after big beats


def load(src):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                        capture_output=True).stdout, np.float32).copy()


def lufs(x):
    p = subprocess.run(['ffmpeg', '-v', 'info', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'],
                       input=x.tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', p)[-1])


sec = lambda l: re.match(r'\d+', l).group(0)
out, tl, t = [np.zeros(int(.25 * SR), np.float32)], [], 0.25
for i, lab in enumerate(LABELS):
    x = load(f'vo/{lab}.mp3'); x = x * 10 ** ((-16.0 - lufs(x)) / 20)       # one static gain per part
    tl.append(dict(i=i, label=lab, t0=round(t, 3), t1=round(t + len(x) / SR, 3)))
    out.append(x); t += len(x) / SR
    if i == len(LABELS) - 1: gap = 3.2                                        # room for the end poll
    else: gap = (0.95 if sec(LABELS[i + 1]) != sec(lab) else 0.55) + HOLD.get(lab, 0)
    out.append(np.zeros(int(gap * SR), np.float32)); t += gap
voice = np.concatenate(out)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_f32le', 'work/voice.wav'], input=voice.tobytes())
json.dump(tl, open('work/timeline.json', 'w'), indent=1)
DUR = len(voice) / SR
print(f'voice {DUR:.2f}s')

# ---------- captions ----------
if '--no-tx' not in sys.argv:
    from faster_whisper import WhisperModel
    m = WhisperModel('medium.en', device='cpu', compute_type='int8')
    raw = []
    for p in tl:
        x = voice[int(p['t0'] * SR):int(p['t1'] * SR)]
        a = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-ar', '16000', '-f', 'f32le', '-'],
                           input=x.tobytes(), capture_output=True).stdout
        segs, _ = m.transcribe(np.frombuffer(a, np.float32), word_timestamps=True, language='en', condition_on_previous_text=False)
        raw.append([dict(w=w.word.strip(), s=round(w.start + p['t0'], 3), e=round(w.end + p['t0'], 3)) for s in segs for w in s.words])
        print(p['label'], ' '.join(w['w'] for w in raw[-1]), flush=True)
    json.dump(raw, open('work/words_raw.json', 'w'))
raw = json.load(open('work/words_raw.json'))
FIX = {'Colosseum': 'Coliseum', 'Colosseum,': 'Coliseum,', 'Colosseum.': 'Coliseum.', 'goals': 'golds', 'goals.': 'golds.',
       'Dedrickson': 'Didrikson', 'Didrickson': 'Didrikson', 'L': 'L.A.', 'La': 'LA', 'Sofi.': 'SoFi.', 'sofi.': 'SoFi.'}
# per-part fixes (lowercase key, trailing punctuation kept): names, checked times, mishears
PFIX = {'2b': {'plays': 'place'}, '3a': {'224': '2:24:52.', '-52.': None},
        '3c': {'999': '9.99', '1980': '19.80', '854': '8.54', '37': '37.83', '83': None},
        '4a': {"it's": 'its', 'would': None}, '8a': {'in': ('and', 'area')}, '8d': {'100th': '100'},
        '9a': {'$68': '68,000', ',000': None}, '10b': {'37': '37.58.', '-58.': None},
        '11c': {'sides': 'side'}, '6b': {'still': 'Steel'}, '11d': {'100th': '100', 'about': 'up', 'to': ('out the', 'up'), 'flow.': 'floor.'}}
for k, seg in enumerate(raw):
    fx = PFIX.get(LABELS[k], {}); keep = []
    for w in seg:
        key = w['w'].lower().rstrip(',.?')
        if key in fx or w['w'].lower() in fx:
            rep = fx.get(w['w'].lower(), fx.get(key))
            if rep is None:
                if keep: keep[-1]['e'] = w['e']
                continue
            if isinstance(rep, tuple):           # (replacement, required previous word)
                if not (keep and keep[-1]['w'].lower().rstrip(',.') == rep[1]): keep.append(w); continue
                rep = rep[0]
            tail = '' if rep[-1:] in '.,?' else w['w'][len(w['w'].rstrip(',.?')):]
            w = dict(w, w=rep + tail)
        keep.append(w)
    raw[k] = keep
words = []
for seg in raw:
    for w in seg:
        if words and re.match(r'^(\.\d|-\d|,\d|%)', w['w']) and w['s'] - words[-1]['e'] < 0.6 and words[-1]['w'][-1:].isdigit():
            words[-1]['w'] += w['w'].replace('-', '.') if w['w'].startswith('-') else w['w']; words[-1]['e'] = w['e']; continue   # "9 .99" -> "9.99"
        if w['w'].startswith('-') and words and w['s'] - words[-1]['e'] < 0.3 and words[-1]['w'][-1:].isalpha():
            words[-1]['w'] += w['w']; words[-1]['e'] = w['e']; continue          # "warm -up" -> "warm-up"
        if w['w'] == '.A.' and words and words[-1]['w'] in ('L', 'L.A.'): words[-1]['w'] = 'L.A.'; words[-1]['e'] = w['e']; continue
        w = dict(w); w['w'] = FIX.get(w['w'], w['w'])
        if w['w'].lower().startswith('colosseum'): w['w'] = 'Coliseum' + w['w'][9:]
        if w['w'] in ('la', 'La'): w['w'] = 'LA'
        if w['w'].lower().rstrip(',.') == 'goals': w['w'] = 'golds' + w['w'][5:]
        words.append(w)
json.dump(words, open('work/words_final.json', 'w'), indent=0)
print(len(words), 'words')

# ---------- music beds (the owner's own score, ElevenLabs Music, from the YouTube repo via bolt-super-spikes) ----------
T = {p['label']: p for p in tl}
cues = [('music/M1.mp3', 0, T['2a']['t0']), ('music/M2.mp3', T['2a']['t0'], T['4a']['t0']), ('music/M3.mp3', T['4a']['t0'], T['6a']['t0']),
        ('music/M4.mp3', T['6a']['t0'], T['8a']['t0']), ('music/M5.mp3', T['8a']['t0'], T['10a']['t0']), ('music/M6.mp3', T['10a']['t0'], T['11a']['t0']),
        ('music/M7.mp3', T['11a']['t0'], DUR)]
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
g = -14.0 - I('work/audio_mix.wav')     # one static gain to -14 LUFS, true-peak limiter
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'work/audio_mix.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.89:attack=3:release=60:level=disabled',
                '-ar', '48000', '-c:a', 'pcm_s24le', 'work/audio_final.wav'])
print('mix', subprocess.run(['ffmpeg', '-i', 'work/audio_final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Summary:')[-1])
