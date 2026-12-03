"""Tiaan Whelpton 10.04 (+3.4). v2 style; 5 full-screen cards, split everywhere else (no >3000 px photo of him exists,
so no full-screen photo FX). Owner clips upscaled from the originals (blend 0.6). Face: crop + downscale, vignette only."""
import json
w = json.load(open('work/words_tight.json'))
FIX = {'tion': 'Tiaan', 'Welton': 'Whelpton', '1004': '10.04', 'wylin': 'Rylan', 'win': 'wind', 'me': 'meet',
       'Brody': 'bro,', 'sure': 'for sure', 'being': 'end'}
res = []
for x in w:
    t = x['w']
    if (t.startswith('.') or t.startswith('-')) and res:     # "3 .4" -> 3.4, "six -foot" -> six-foot
        res[-1] = {**res[-1], 'w': res[-1]['w'] + t, 'e': x['e']}; continue
    res.append({**x, 'w': FIX.get(t, t)})
json.dump(res, open('work/words_final.json', 'w'))
SEG = [  # start, type, src, ss, focus, transition
 (0.0,  'full',  'fx/open_card.mp4',   0, None,         None),
 (5.7,  'split', 'br/news_action.jpg', 0, (0.4, 0.3),   'cut'),
 (9.3,  'split', 'br/news_tv.jpg',     0, (0.5, 0.4),   None),
 (13.3, 'split', 'br/group.jpg',       0, (0.25, 0.4),  None),
 (17.4, 'split', 'up/clip1.mp4',       0, (0.5, 0.5),   None),
 (23.7, 'split', 'br/team.jpg',        0, (0.5, 0.45),  None),
 (29.5, 'split', 'up/clip2.mp4',       0, (0.5, 0.5),   None),
 (34.4, 'full',  'fx/race_card.mp4',   0, None,         'zoom'),
 (38.6, 'split', 'br/finish.jpg',      0, (0.4, 0.35),  'cut'),
 (44.7, 'full',  'fx/windy_card.mp4',  0, None,         'glitch'),
 (50.0, 'split', 'up/clip1.mp4',       8, (0.5, 0.5),   'cut'),
 (53.7, 'split', 'br/news_tv.jpg',     0, (0.5, 0.4),   None),
 (58.0, 'split', 'br/group.jpg',       0, (0.6, 0.4),   None),
 (62.7, 'full',  'fx/rylan_card.mp4',  0, None,         'whip:left'),
 (67.4, 'split', 'up/clip1.mp4',       2, (0.5, 0.5),   'cut'),
 (72.3, 'split', 'up/clip2.mp4',       1, (0.5, 0.5),   None),
 (75.8, 'split', 'br/news_action.jpg', 0, (0.4, 0.45),  None),
 (81.5, 'split', 'br/finish.jpg',      0, (0.5, 0.45),  None),
 (87.0, 'full',  'fx/end_card.mp4',    0, None,         'zoom'),
]
segs = []
for t, k, src, ss, foc, tr in SEG:
    b = {"src": src, "ss": ss, "focus": list(foc or (0.5, 0.45))}
    if src.startswith('fx/'): b["nograde"] = True
    d = {"type": k, "start": t, "broll": b}
    if tr: d["transition"] = tr
    segs.append(d)
plan = {"workdir": "build", "output": "out/tiaan_1004.mp4", "words": "work/words_final.json", "voice_ss": 0.0,
        "duration": 89.89, "min_duration": 61,
        "face": {"src": "work/face_tight.mov", "focus": [0.5, 0.5]},
        "face_grade": "vignette=PI/6",
        "broll_grade": "eq=contrast=1.07:saturation=1.06:gamma=0.98,colorbalance=rs=0.03:bs=-0.03:rh=0.03:bh=-0.03,noise=alls=2:allf=t,vignette=PI/5",
        "caption_style": "cine", "caption_accent": "#FFC83D",
        "caption_emph": ["tiaan", "whelpton", "zealand", "disturbing", "allergic", "ten", "10.04", "november", "thanksgiving", "3.4",
                         "wind", "10", "5.7", "rylan", "60", "meters.", "form", "speed", "big", "sub", "10.0", "never"],
        "flash": False, "zooms": [], "segments": segs, "graphics": []}
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(segs), 'segments;', ' '.join(x['w'] for x in res)[:260])
