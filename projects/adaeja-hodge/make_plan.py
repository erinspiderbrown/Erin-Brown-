"""Adaejah Hodge: 230 lb clean and the prediction. v2 style; split everywhere except 5 full-screen FX/cards.
Owner's clips (720p) upscaled from their originals with the blend method. Face: crop + downscale, vignette only."""
import json
w = json.load(open('work/words_tight.json'))
FIX = {'Adeja': 'Adaejah'}
res = []
for x in w:
    t = x['w']
    if (t.startswith('.') or t.startswith("'")) and res:      # "10 .27" -> 10.27, "Sha 'Carri" -> Sha'Carri
        res[-1] = {**res[-1], 'w': res[-1]['w'] + t, 'e': x['e']}; continue
    res.append({**x, 'w': FIX.get(t, t)})
json.dump(res, open('work/words_final.json', 'w'))
SEG = [  # start, type, src, ss, focus, transition
 (0.0,  'full',  'fx/open_par.mp4',   0,   None,         None),
 (5.4,  'split', 'up/clipA.mp4',      0,   (0.5, 0.5),   'cut'),
 (11.1, 'full',  'fx/clean_card.mp4', 0,   None,         'zoom'),
 (14.1, 'split', 'br/lift_photo.jpg', 0,   (0.5, 0.55),  'cut'),
 (20.3, 'split', 'up/clipA.mp4',      6,   (0.5, 0.5),   None),
 (25.9, 'split', 'br/hodge_sec.jpg',  0,   (0.05, 0.3),  None),
 (31.1, 'split', 'up/clipC.mp4',      0,   (0.5, 0.5),   None),
 (35.4, 'split', 'br/richardson.jpg', 0,   (0.5, 0.3),   'cut'),
 (36.5, 'split', 'br/jefferson.jpg',  0,   (0.78, 0.25), 'cut'),
 (37.9, 'split', 'up/clipC.mp4',      4.3, (0.5, 0.5),   'cut'),
 (42.2, 'full',  'fx/call_card.mp4',  0,   None,         'glitch'),
 (47.5, 'full',  'fx/age_card.mp4',   0,   None,         'whip:left'),
 (51.3, 'split', 'br/pose.jpg',       0,   (0.5, 0.3),   'cut'),
 (53.6, 'split', 'up/clipB.mp4',      0,   (0.5, 0.5),   None),
 (58.5, 'full',  'fx/end_par.mp4',    0,   None,         'zoom'),
]
segs = []
for t, k, src, ss, foc, tr in SEG:
    b = {"src": src, "ss": ss, "focus": list(foc or (0.5, 0.45))}
    if src.startswith('fx/'): b["nograde"] = True
    d = {"type": k, "start": t, "broll": b}
    if tr: d["transition"] = tr
    segs.append(d)
plan = {"workdir": "build", "output": "out/adaejah_hodge.mp4", "words": "work/words_final.json", "voice_ss": 0.0,
        "duration": 61.88, "min_duration": 61,
        "face": {"src": "work/face_tight.mov", "focus": [0.5, 0.5]},
        "face_grade": "vignette=PI/6",
        "broll_grade": "eq=contrast=1.07:saturation=1.06:gamma=0.98,colorbalance=rs=0.03:bs=-0.03:rh=0.03:bh=-0.03,noise=alls=2:allf=t,vignette=PI/5",
        "caption_style": "cine", "caption_accent": "#FFC83D",
        "caption_emph": ["adaejah", "hodge", "10.2", "20.7", "230", "115", "power", "world.", "single", "ratio", "force", "sha'carri",
                         "richardson", "melissa", "jefferson", "technique", "consistent", "10.27", "20.74", "young", "20", "21", "crazy", "before."],
        "flash": False, "zooms": [], "segments": segs, "graphics": []}
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(segs), 'segments;', ' '.join(x['w'] for x in res)[:200])
