"""Erase-the-records VO, voice C ("normal energy"): Erin Brown Real, eleven_v4, stab 0.35, sim 0.95, same tag as CLAUDE.md.
Every picked take PASSES accent_gate.py. v4 repeats are cut in measured silence (safe_point): each take keeps the best-matching
Whisper span (work/spans.json, tools/span.py) unless KEEP overrides it. Generated speed kept: no atempo, no match_rhythm."""
import sys, subprocess, json, os, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
YT = "/home/user/erinspiderbrown/youtube-/tools"; sys.path.insert(0, YT); from safe_cuts import safe_point
S = "vo_c/raw"; SR = 44100
PICK = dict(x.split(':') for x in """1a:1a_t1 1b:1b_t2 2a:2a_t3 2b:2b_t2 2c:2c_t1 2d:2d_t3 2e:2e_t1 3a:3a_t7 4a:4a_t2 4b:4b_t6 4c:4c_t1
4d:4d_t2 4e:4e_t1 5a:5a_t4 5b:5b_t1 5c:5c_t2 5d:5d_t1 6a:6a_t1 6b:6b_t1 6c:6c_t1 6d:6d_t5 6e:6e_t1 7a:7a_t1 7b:7b_t4 7c:7c_t2
7d:7d_t1 7e:7e_t2 8a:8a_t11 8b:8b_t11 9a:9a_t12 9b:9b_t11 9c:9c_t16 9d:9d_t12 10a:10a_t1""".split())
KEEP = {"8a": [(0, 7.7)], "8b": [(0, None)], "9a": [(0, None)], "9b": [(0, 6.7)], "9c": [(0, 7.95)], "9d": [(0, None)], "1a": [(4.1, None)], "6d": [(0, 6.6), (12.45, None)], "2a": [(0, 8.75)], "5b": [(0, None)], "6e": [(3.7, 11.0)]}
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
