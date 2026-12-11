"""Bolt super-spikes TikTok: build the voice timeline (clone VO parts + owner's TikTok soundbites), caption words,
and the music-bed mix.  Outputs work/voice.wav, work/timeline.json, work/words_final.json, work/audio_mix.wav.
usage: python3 assemble.py [--no-tx]"""
import json, subprocess, random, re, sys, os, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR = 44100
PIECES = [('vo', 'vo/s01_p0_b.mp3'), ('bite', 'sb/test30.mp4', 0.0, 5.1), ('vo', 'vo/s02_p1x_b.mp3'), ('vo', 'vo/s03_p1z_a.mp3'),
          ('vo', 'vo/s04_p2_a.mp3'), ('vo', 'vo/s05_p3_b.mp3'), ('vo', 'vo/s06_p4x_a.mp3'), ('vo', 'vo/s07_p4y_a.mp3'),
          ('vo', 'vo/s08_p5_b.mp3'), ('bite', 'sb/rylan.mp4', 18.2, 24.75), ('vo', 'vo/s09_p6_a.mp3'),
          ('vo', 'vo/s10_p6j_b.mp3'), ('vo', 'vo/s11_p6k_b.mp3'), ('vo', 'vo/s12_p6l_b.mp3'), ('vo', 'vo/s13_p7_a.mp3')]
# extra air after a piece (s) -- lets a sim / big moment breathe
HOLD = {0: 0.6, 8: 0.3, 10: 2.2, 13: 0.4}


def load(src, ss=None, to=None):
    cmd = ['ffmpeg', '-v', 'error'] + (['-ss', str(ss), '-to', str(to)] if ss is not None else []) + ['-i', src, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).copy()


def lufs(x):
    p = subprocess.run(['ffmpeg', '-v', 'info', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'],
                       input=x.tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', p)[-1])


rng = random.Random(11)
out, tl, t = [], [], 0.25
out.append(np.zeros(int(.25 * SR), np.float32))
for i, pc in enumerate(PIECES):
    x = load(pc[1]) if pc[0] == 'vo' else load(pc[1], pc[2], pc[3])
    if pc[0] == 'bite':
        n = int(.04 * SR); x[:n] *= np.linspace(0, 1, n); x[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))
    g = 10 ** ((-14.0 - lufs(x)) / 20); x = x * g          # one static gain per piece to -14 LUFS (no compression)
    tl.append(dict(i=i, kind=pc[0], src=pc[1], t0=round(t, 3), t1=round(t + len(x) / SR, 3), **({'ss': pc[2], 'to': pc[3]} if pc[0] == 'bite' else {})))
    out.append(x); t += len(x) / SR
    gap = (0.45 if (pc[0] == 'bite' or (i + 1 < len(PIECES) and PIECES[i + 1][0] == 'bite')) else rng.uniform(0.55, 0.95)) + HOLD.get(i, 0)
    if i == len(PIECES) - 1: gap = 3.0          # room for the end poll
    out.append(np.zeros(int(gap * SR), np.float32)); t += gap
voice = np.concatenate(out)
# static -14 gain per piece (above), then a transparent true-peak limiter so the boosted peaks don't clip
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'alimiter=limit=0.84:attack=3:release=60:level=disabled', '-c:a', 'pcm_f32le', 'work/voice.wav'], input=voice.tobytes())
json.dump(tl, open('work/timeline.json', 'w'), indent=1)
DUR = len(voice) / SR
print(f'voice {DUR:.2f}s')
for p in tl: print(p['i'], p['kind'], p['t0'], p['t1'], p['src'])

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
        print(p['i'], ' '.join(w['w'] for w in raw[-1]), flush=True)
    json.dump(raw, open('work/words_raw.json', 'w'))
raw = json.load(open('work/words_raw.json'))
FIX = {'958': '9.58', '951': '9.51', '954': '9.54', '954.': '9.54.', 'Puma,': 'PUMA,', 'Valta': 'Wouter', 'Hückheimer': 'Hoogkamer', 'Pier': 'PeerJ', 'Hülkamer': 'Hoogkamer', 'Hulkamer': 'Hoogkamer', 'Keyshane': 'Kishane', 'Lowes': 'Lyles', 'Allison': 'Alison',
       'soil.': 'sole.', 'Puma': 'PUMA', "Puma's": "PUMA's", 'Puma.': 'PUMA.', 'bolts': 'Bolts'}
words = []
for seg in raw:
    for w in seg:
        if words and re.match(r'^(\.\d|%|-)', w['w']) and w['s'] - words[-1]['e'] < 0.6 and words[-1]['w'][-1:].isdigit():
            words[-1]['w'] += w['w']; words[-1]['e'] = w['e']; continue          # "9 .58" -> "9.58", "0.7 %" -> "0.7%"
        if w['w'] == 'J' and words and words[-1]['w'] == 'PeerJ': words[-1]['e'] = w['e']; continue
        w = dict(w); w['w'] = FIX.get(w['w'], w['w']); words.append(w)
txt = lambda i: words[i]['w'].lower().strip('.,?')
for i in range(len(words) - 3):
    if txt(i) == 'bolt' and txt(i + 1) == 'spike': words[i]['w'] = "Bolt's"
    if txt(i) == 'bolt' and txt(i + 1) == 'and' and txt(i + 2) in ('puma', "puma's", 'super'): words[i + 1]['w'] = 'in'
    if txt(i) == 'model' and txt(i + 1) == 'of' and txt(i + 2) == 'university': words[i + 1]['w'] = 'a'
    if txt(i) == 'more' and txt(i + 1) == 'to' and txt(i + 2) == 'work': words[i + 1]['w'] = 'of the'
    if txt(i) == 'injuries' and txt(i + 1) == 'and' and txt(i + 2) == 'a': words[i + 1]['w'] = 'in'
    if txt(i) == 'on' and txt(i + 1) == 'the' and txt(i + 2) == 'same':     # "on da track, same athletes" (track missed by ASR; audible)
        s, e = words[i + 1]['e'] + .05, words[i + 2]['s'] - .05
        words.insert(i + 2, dict(w='track,', s=round(s, 3), e=round(max(e, s + .2), 3)))
json.dump(words, open('work/words_final.json', 'w'), indent=0)
print(len(words), 'words')

# ---------- music beds (own score, ElevenLabs music, from the YouTube Bolt project) ----------
T = {p['i']: p for p in tl}
cues = [('music/M1.mp3', 0, T[2]['t0']), ('music/M2.mp3', T[2]['t0'], T[4]['t0']), ('music/M3.mp3', T[4]['t0'], T[6]['t0']),
        ('music/M4.mp3', T[6]['t0'], T[8]['t0']), ('music/M5.mp3', T[8]['t0'], T[11]['t0']), ('music/M6.mp3', T[11]['t0'], T[14]['t0']),
        ('music/M7.mp3', T[14]['t0'], DUR)]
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
# duck the bed a little under the voice (sidechain), then sum; voice itself stays untouched
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'work/music.wav', '-i', 'work/voice.wav', '-filter_complex',
                '[1]asplit=2[v][k];[0][k]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=500[m];[v][m]amix=inputs=2:normalize=0,aformat=channel_layouts=stereo[o]',
                '-map', '[o]', '-ar', '48000', 'work/audio_mix.wav'])
def I(f): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
g = -14.0 - I('work/audio_mix.wav')     # one static gain to -14 LUFS, true-peak limiter at -1 dBTP
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'work/audio_mix.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.89:attack=3:release=60:level=disabled', '-ar', '48000', '-c:a', 'pcm_s24le', 'work/audio_final.wav'])
print('mix', subprocess.run(['ffmpeg', '-i', 'work/audio_final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Summary:')[-1])
print('premix', subprocess.run(['ffmpeg', '-i', 'work/audio_mix.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Summary:')[-1])
