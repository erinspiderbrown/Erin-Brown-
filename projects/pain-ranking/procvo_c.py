"""Pain ranking VO, voice C ("normal energy"): Erin Brown Real, eleven_v4, stab 0.35, sim 0.95, CLAUDE.md tag.
Every picked take PASSES accent_gate.py on its kept span (vo_c/gate_parts.log). v4 repeats are cut in measured silence (safe_point):
KEEP is the clean span of each take. Generated speed kept: no atempo."""
import sys, subprocess, json, os, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
YT = "/home/user/erinspiderbrown/youtube-/tools"; sys.path.insert(0, YT); from safe_cuts import safe_point
S = "vo_c/raw"; SR = 44100
PICK = dict(x.split(':') for x in """00a:00a_t8 01a:01a_t1 01b:01b_t1 01c:01c_t1 02a:02a_t8 03a:03a_t3 03b:03b_t5 03c:03c_t1 04a:04a_t1 04b:04b_t1 04c:04c_t2 05a:05a_t2 05b:05b_t2 05c:05c_t1
06a:06a_t8 06c:06c_t6 07a:07a_t2 07b:07b_t3 08a:08a_t4 08c:08c_t2 09a:09a_t1 09b:09b_t1 09c:09c_t2 10a:10a_t1 11a:11a_t1 11b:11b_t1 11c:11c_t3 11d:11d_t2 11e:11e_t4 11f:11f_t2 11g:11g_t1""".split())
A = (0, None)
KEEP = {'00a': [(5.45, None)], '01a': [(0, 5.3)], '01b': [A], '01c': [(0, 3.7)], '02a': [A], '03a': [A], '03b': [A], '03c': [(0, 4.1)], '04a': [(0, 5.0)], '04b': [A], '04c': [A],
        '05a': [(0, 6.0)], '05b': [(1.0, None)], '05c': [(0, 3.68), (7.75, None)], '06a': [A], '06c': [A], '07a': [(0, 9.4)], '07b': [A], '08a': [A], '08c': [(0, 11.0)], '09a': [(0, 11.0)], '09b': [A],
        '09c': [(0, None)], '10a': [(3.3, None)], '11a': [A], '11b': [(0, 8.1)], '11c': [(0, 9.8)], '11d': [A], '11e': [A], '11f': [(0, 5.7)], '11g': [(0, 9.95)]}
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
