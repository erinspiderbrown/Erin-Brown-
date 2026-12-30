"""Whisper every raw take -> work/wh.json {file: [[word, s, e], ...]}, skipping files already done."""
import json, os, glob, subprocess, numpy as np, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=2)
out = json.load(open('work/wh.json')) if os.path.exists('work/wh.json') else {}
for f in (sys.argv[1:] or sorted(glob.glob('voice_yt/raw/*.mp3'))):
    b = os.path.basename(f)
    if b in out: continue
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    segs, _ = m.transcribe(a, word_timestamps=True, language='en', beam_size=5)
    out[b] = [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for s in segs for w in s.words]
    json.dump(out, open('work/wh.json', 'w')); print(b, ' '.join(w[0] for w in out[b]), flush=True)
