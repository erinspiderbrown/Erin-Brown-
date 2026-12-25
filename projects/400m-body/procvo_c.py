"""400m-body VO, voice C ("normal energy"): Erin Brown Real, eleven_v4, stab 0.35, sim 0.95, tag
"[casual Black Texas accent, talkin' to his boy, normal energy, into it, words run together, regular voice, not proper]".
Every picked take PASSES accent_gate.py; v4 repeats are cut in measured silence (safe_point) from Whisper word times.
Generated speed kept: no atempo, no match_rhythm."""
import sys, subprocess, json, os, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
YT = "/home/user/erinspiderbrown/youtube-/tools"; sys.path.insert(0, YT); from safe_cuts import safe_point
S = "/tmp/claude-0/s/294193898190/scratchpad/m400/raw"; SR = 44100
PICK = dict(x.split(':') for x in """1a:t21 1b2:t11 1c:t1 2a:t21 2b2:t11 2c:t3 3a:t2 3b:t8 3c:t1 3d:t1 3e:t1 4a:t13 4b:t2 4c:t1 4d:t25
5b:t4 5c:t23 5c2:t12 5d:t2 5e:t5 5f:t1 6a:t7 6b:t7 6c:t2 7a:t4 7b:t1 7c:t2 8a:t1 8b:t2 8c:t11 8d:t23 8e:t2 9a:t13 9b:t2 9c:t2 9d:t2""".split())
KEEP = {"1a": [(4.3, None)], "1b2": [(0, 5.05)], "1c": [(4.45, None)], "2a": [(0, 11.75)], "3d": [(5.1, None)], "3e": [(6.25, None)],
        "4a": [(0, 3.7)], "4b": [(0, 6.62)], "4d": [(0, 2.5), (5.35, 13.3)], "5f": [(3.1, 9.9)], "6a": [(0, 4.55)], "6b": [(5.65, None)],
        "7a": [(0, 5.05)], "7b": [(6.4, None)], "8c": [(3.05, None)], "9c": [(0, 8.1)]}
P = json.load(open("parts_c.json")); assert set(P) == set(PICK), set(P) ^ set(PICK)
for lab, t in PICK.items():
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{S}/{lab}_{t}.mp3", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32).copy()
    if lab in KEEP:
        segs = []
        for a, b in KEEP[lab]:
            a = 0 if a == 0 else safe_point(x, SR, a, search=0.25); b = len(x) / SR if b is None else safe_point(x, SR, b, search=0.25)
            y = x[int(a * SR):int(b * SR)].copy(); f = int(.015 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); segs.append(y)
            print(lab, "keep", round(a, 2), round(b, 2))
        x = np.concatenate(segs)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "256k", f"vo_c/parts/{lab}.mp3"], input=x.tobytes(), check=True)
json.dump({k: f"{k}_{v}" for k, v in PICK.items()}, open("vo_c/picks.json", "w"), indent=0)
