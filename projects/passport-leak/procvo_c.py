"""Passport-leak VO, voice C ("normal energy"): Erin Brown Real, eleven_v4, stab 0.35, sim 0.95, CLAUDE.md tag.
Every picked take PASSES accent_gate.py on its kept span (work/gate*.txt). v4 repeats are cut in measured silence (safe_point):
KEEP is the clean span of each take. Generated speed kept: no atempo."""
import sys, subprocess, json, os, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
YT = "/home/user/erinspiderbrown/youtube-/tools"; sys.path.insert(0, YT); from safe_cuts import safe_point
S = "vo_c/raw"; SR = 44100
PICK = dict(x.split(':') for x in """01:01_t6 02:02_t12 03:03_t6 04:04_t2 05:05_t2 06:06_t13 07:07_t4 08:08_t4 09:09_t15 10:10_t2 11:11_t4 12:12_t3 13:13_t5 14:14_t2 15:15_t1 16:16_t2 17:17_t9 18:18_t1 19:19_t1
20:20_t1 21:21_t2 22:22_t1 23:23_t2 24:24_t3 25:25_t2 26:26_t4 27:27_t1 28:28_t2 29:29_t2""".split())
A = (0, None)
KEEP = {k: [A] for k in PICK}
KEEP.update({'04': [(0, 4.95), (9.7, 14.25)], '14': [(0, 8.7)], '17': [(0, 11.5)], '18': [(3.8, None)], '19': [(0, 6.0)], '21': [(3.7, 12.3)], '22': [(3.95, None)], '23': [(0, 8.3)], '02': [(0, 5.8), (9.95, 17.4)]})
P = json.load(open("parts_c.json")); assert set(P) == set(PICK), set(P) ^ set(PICK)
os.makedirs("vo_c/parts", exist_ok=True)
for lab, f in PICK.items():
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{S}/{f}.mp3", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32).copy()
    dur = len(x) / SR; 
    rng = KEEP[lab]
    segs = []
    for a, b in rng:
        a = 0 if a == 0 else safe_point(x, SR, a, search=0.25); b = dur if b is None else safe_point(x, SR, b, search=0.25)
        y = x[int(a * SR):int(b * SR)].copy(); fl = int(.015 * SR); y[:fl] *= np.linspace(0, 1, fl); y[-fl:] *= np.linspace(1, 0, fl); segs.append(y)
        print(lab, f, "keep", round(a, 2), round(b, 2), "of", round(dur, 2))
    x = np.concatenate(segs)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "256k", f"vo_c/parts/{lab}.mp3"], input=x.tobytes(), check=True)
json.dump(PICK, open("vo_c/picks.json", "w"), indent=0)
