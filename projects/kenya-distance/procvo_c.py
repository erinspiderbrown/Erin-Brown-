"""Kenya distance VO, voice C ("normal energy"): Erin Brown Real, eleven_v4, stab 0.35, sim 0.95, same tag as CLAUDE.md.
Every picked take PASSES accent_gate.py. v4 repeats are cut in measured silence (safe_point): each take keeps the best-matching
Whisper span (work/spans.json, tools/span.py) unless KEEP overrides it. Generated speed kept: no atempo, no match_rhythm."""
import sys, subprocess, json, os, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
YT = "/home/user/erinspiderbrown/youtube-/tools"; sys.path.insert(0, YT); from safe_cuts import safe_point
S = "vo_c/raw"; SR = 44100
PICK = dict(x.split(':') for x in """1a:1a_t1 1b:1b_t2 2a:2a_t10 2a2:2a2_t10 2b:2b_t3 2c:2c_t6 3a:3a_t4 3b:3b_t2 3c:3c_t2 4a:4a_t8 4a2:4a2_t10
4b:4b_t1 5a:5a_t7 5b:5b_t5 5c:5c_t4 5d:5d_t2 6a:6a_t1 6b:6b_t2 6c:6c_t2 7a:7a_t2 7b:7b_t3 7c:7c_t4 8a:8a_t4 8b:8b_t5
9a:9a_t1 9b:9b_t2 9c:9c_t2 9d:9d_t2 10a:10a_t1 10b:10b_t2 10c:10c_t3 11a:11a_t3 11b:11b_t2 11c:11c_t1""".split())
KEEP = {"2c": [(4.95, None)], "11a": [(0, 7.95), (15.85, None)], "5d": [(3.85, 11.15)], "3b": [(3.35, 13.6)], "7b": [(0, 9.85)], "10b": [(3.85, 11.85)]}
SP = json.load(open("work/spans.json"))
P = json.load(open("parts_c.json")); assert set(P) == set(PICK), set(P) ^ set(PICK)
os.makedirs("vo_c/parts", exist_ok=True)
for lab, f in PICK.items():
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{S}/{f}.mp3", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32).copy()
    dur = len(x) / SR; sp = SP[f + ".mp3"]
    rng = KEEP.get(lab) or [(max(0, sp["a"] - 0.05) if sp["a"] > 0.2 else 0, sp["b"] + 0.3 if sp["b"] + 0.6 < dur else None)]
    segs = []
    for a, b in rng:
        a = 0 if a == 0 else safe_point(x, SR, a, search=0.25); b = dur if b is None else safe_point(x, SR, b, search=0.25)
        y = x[int(a * SR):int(b * SR)].copy(); fl = int(.015 * SR); y[:fl] *= np.linspace(0, 1, fl); y[-fl:] *= np.linspace(1, 0, fl); segs.append(y)
        print(lab, f, "keep", round(a, 2), round(b, 2), "of", round(dur, 2))
    x = np.concatenate(segs)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "256k", f"vo_c/parts/{lab}.mp3"], input=x.tobytes(), check=True)
json.dump(PICK, open("vo_c/picks.json", "w"), indent=0)
