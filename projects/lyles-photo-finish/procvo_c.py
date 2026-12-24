"""Lyles photo-finish VO, voice C ("normal energy"): Erin Brown Real, eleven_v4, stab 0.35, sim 0.95, CLAUDE.md tag.
Every picked take PASSES accent_gate.py on its kept span (vo_c/gate_parts.log). v4 repeats are cut in measured silence (safe_point):
each take keeps its best-matching Whisper span (work/spans.json) unless KEEP overrides it. Generated speed kept: no atempo."""
import sys, subprocess, json, os, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
YT = "/home/user/erinspiderbrown/youtube-/tools"; sys.path.insert(0, YT); from safe_cuts import safe_point
S = "vo_c/raw"; SR = 44100
PICK = dict(x.split(':') for x in """1a:1a_t34 1b:1b_t2 1c:1c_t1 2a:2a_t4 2b:2b_t1 2c:2c_t23 3a:3a_t2 3b:3b_t3 3c:3c_t2 3d:3d_t6 3e:3e_t2
4a:4a_t2 4b:4b_t45 4c:4c_t2 4d:4d_t2 5a:5a_t14 5b:5b_t1 6a:6a_t12 6a2:6a2_t52 6b:6b_t1 7a:7a_t2 7b:7b_t4 7c:7c_t2 7d:7d_t2
8a:8a_t1 8b:8b_t41 8c:8c_t1 8d:8d_t11 9a:9a_t1 9b:9b_t1 9c:9c_t1 9d:9d_t2 10a:10a_t2 10b:10b_t2 10c:10c_t2""".split())
KEEP = {"2b": [(0, 7.12)], "3a": [(0, 8.08)], "9a": [(0, 3.62)], "3d": [(0, None)], "3e": [(0, None)], "8a": [(0, 7.6)]}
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
