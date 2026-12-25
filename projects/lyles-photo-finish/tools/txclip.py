import sys, subprocess, numpy as np, json
from faster_whisper import WhisperModel
m = WhisperModel('medium.en', device='cpu', compute_type='int8'); out = {}
for f in sys.argv[1:]:
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    segs, _ = m.transcribe(a, word_timestamps=True, language='en', beam_size=5, vad_filter=True)
    out[f] = [dict(s=round(s.start, 2), e=round(s.end, 2), t=s.text, w=[[w.word, round(w.start, 2), round(w.end, 2)] for w in s.words]) for s in segs]
    for s in out[f]: print(f.split('/')[-1], s['s'], s['e'], s['t'], flush=True)
json.dump(out, open('work/clip_tx.json', 'w'))
