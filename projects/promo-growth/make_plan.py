"""Channel growth video: words, 3D shot list (timed to his words) and the manual.py plan. python3 make_plan.py [shots]"""
import json, sys
DUR = 62.3
# (start, scene, full, T0 offset into the scene, transition)
S = [(0, 'wall', 0, 0, 'cut'), (4.3, 'logos', 1, 0, 'zoom'), (7.55, 'ring', 0, 0, 'whip'), (9.55, 'phone', 1, 0, 'burn'), (12.6, 'bars', 0, 0, 'flash'), (15.15, 'cash', 0, 0, 'swipe'),
     (17.9, 'channel', 1, 0, 'whipl'), (21.2, 'route', 0, 0, 'glitch'), (25.0, 'grid', 0, 0, 'swipe'), (27.9, 'comments', 0, 0, 'cut'), (30.45, 'track', 1, 0, 'zoom'), (35.0, 'track', 0, 4.8, 'flash'),
     (37.5, 'y2027', 1, 0, 'whip'), (40.95, 'million', 0, 0, 'glitch'), (43.3, 'money', 1, 0, 'dots'), (47.0, 'comments', 0, 2.6, 'whipl'), (51.9, 'growth', 1, 0, 'burn'), (57.1, 'shine', 1, 0, 'zoom'), (60.65, 'handles', 0, 0, 'whip')]
if len(sys.argv) > 1:
    for k, (t, n, f, o, _) in enumerate(S):
        e = S[k + 1][0] if k + 1 < len(S) else DUR
        print(n, o, 1920 if f else 960, round(e - t + .8, 2), f'{k:02d}_{n}')
    sys.exit()
w = json.load(open('words_raw.json')); ed = {9: ('TikTok', 10), 21: ('OG', 21), 22: ('TikTok', 23), 33: ('it', 33), 34: ('would', 34), 39: ('working', 39), 40: ('well', 40), 49: ('Ima', 49), 50: ('leave', 50), 51: ('it', 51), 56: ('finishing', 56), 61: ('TikTok', 62),
     69: ('sh*t', 69), 73: ("y'all", 74), 79: ("y'all", 80), 89: ('too', 89), 101: ("y'all", 102), 141: ('sh*t', 141), 143: ("y'all", 144), 152: ("y'all", 153), 163: ('the', 163)}
out, i = [], 0
while i < len(w):
    a = w[i]; n, j = ed.get(i, (a['w'], i)); out.append(dict(w=n, s=a['s'], e=max(a['e'], w[j]['e'], a['s'] + .08))); i = j + 1
for a, b in zip(out, out[1:]): b['s'] = max(b['s'], a['s'] + .04)
json.dump(out, open('words_final.json', 'w'))
P = '/home/user/Erin-Brown-/projects/promo-growth/'
json.dump(dict(face=P + 'work/face.mov', words=P + 'words_final.json', duration=DUR, output=P + 'work/master.mp4', cap_full_y=1540, sfx_gap=1.4,
     shots=[dict(t=t, src=P + f'3d/out/{k:02d}_{n}.mp4', full=bool(f), trans=tr) for k, (t, n, f, o, tr) in enumerate(S)]), open('plan.json', 'w'), indent=1)
