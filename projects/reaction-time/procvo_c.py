"""Reaction-time VO, voice C ("normal energy"): Erin Brown Real, eleven_v4, stab 0.35, sim 0.95, tag
"[casual Black Texas accent, talkin' to his boy, normal energy, into it, words run together, regular voice, not proper]".
Every picked take PASSES accent_gate.py; v4 repeats are cut in measured silence (safe_point) from Whisper word times.
Generated speed kept: no atempo, no match_rhythm."""
import sys, subprocess, json, os, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
YT = "/home/user/erinspiderbrown/youtube-/tools"; sys.path.insert(0, YT); from safe_cuts import safe_point
S = "vo_c/raw"; SR = 44100
PICK = dict(x.split(':') for x in """1a:1a_t1 1b:1b_t2 2a:2a_t1 2b:2b_t1 2c:2c_t1 3a:3a_t1 3b:3b_t2 3c:3c_t2 4a:4a_t1 4b:4b_t1 4c:4c_t1
5a:5a_t11 5c:5cd_t2 5e:5e6_t4 6b:6b_t2 6c:6c_t2 6d:6d_t1 7b:7b_t12 7c:7c_t12 7d:7d_t2 8a:8a_t1 8b:8b_t2 8c:8c_t1 8d:8d_t1 8e:8e_t2
9a:9a_t1 9b:9b_t1 10a:10a_t1 10b:10b_t1""".split())
KEEP = {"2b": [(0, 6.95)], "5a": [(0, 12.7)], "2c": [(0, 6.3)], "3a": [(0, 6.75)], "4a": [(0, 7.2)], "4c": [(0, 9.7)], "6b": [(0, 9.1)], "6d": [(0, 7.2)],
        "7d": [(0, 8.2)], "8b": [(0, 6.9), (10.8, 14.6)], "8d": [(0, 9.85)], "8e": [(4.15, 14.6)], "9a": [(0, 5.3), (10.6, None)],
        "9b": [(0, 4.75), (9.9, None)], "10b": [(0, 5.3)]}
P = json.load(open("parts_c.json")); assert set(P) == set(PICK), set(P) ^ set(PICK)
os.makedirs("vo_c/parts", exist_ok=True)
for lab, f in PICK.items():
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{S}/{f}.mp3", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32).copy()
    if lab in KEEP:
        segs = []
        for a, b in KEEP[lab]:
            a = 0 if a == 0 else safe_point(x, SR, a, search=0.25); b = len(x) / SR if b is None else safe_point(x, SR, b, search=0.25)
            y = x[int(a * SR):int(b * SR)].copy(); fl = int(.015 * SR); y[:fl] *= np.linspace(0, 1, fl); y[-fl:] *= np.linspace(1, 0, fl); segs.append(y)
            print(lab, "keep", round(a, 2), round(b, 2))
        x = np.concatenate(segs)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "256k", f"vo_c/parts/{lab}.mp3"], input=x.tobytes(), check=True)
json.dump(PICK, open("vo_c/picks.json", "w"), indent=0)
