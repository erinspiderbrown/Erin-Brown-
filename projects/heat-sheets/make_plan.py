"""Heat sheets: "if you're up the night before checking heat sheets, you're getting rolled" (~1:11). v2 cinematic.
Talking head only from the owner; B-roll = Commons 2015 Millrose Games (Steven Pisano, CC BY 2.0) + Pexels stock; one fact card (LA 2028)."""
import json
w = json.load(open('work/words_tight.json'))
FIX = {'gears.': 'years.', 'Ain\'t': "ain't", 'to meet': None}
res = []
for x in w:
    t = x['w']
    if t.startswith("'") and res:
        res[-1] = {**res[-1], 'w': res[-1]['w'] + t, 'e': x['e']}; continue
    res.append({**x, 'w': {'gears.': 'years.', 'sitting': 'sending'}.get(t, t)})
for i in range(len(res) - 1):          # "before to meet" -> "before the meet"
    if res[i]['w'] == 'to' and res[i + 1]['w'] == 'meet': res[i]['w'] = 'the'
json.dump(res, open('work/words_final.json', 'w'))
SEG = [  # start, type, src, ss, focus, transition
 (0.0,  'full',  'fx/open_par.mp4',     0,    None,         None),
 (5.2,  'split', 'broll/stad_night.mp4', 6,   (0.5, 0.5),   'cut'),
 (9.2,  'split', 'br/finish_wide.jpg',  0,    (0.5, 0.5),   'cut'),
 (12.9, 'split', 'br/back.jpg',         0,    (0.5, 0.35),  'cut'),
 (16.0, 'full',  'fx/race_ramp.mp4',    0,    None,         'whip:left'),
 (19.6, 'split', 'broll/train.mp4',     2,    (0.5, 0.5),   'cut'),
 (22.3, 'split', 'broll/blocks.mp4',    20,   (0.5, 0.55),  'cut'),
 (26.0, 'split', 'br/duel.jpg',         0,    (0.5, 0.3),   'cut'),
 (29.6, 'split', 'br/chase.jpg',        0,    (0.6, 0.4),   'cut'),
 (34.3, 'full',  'fx/drive_par.mp4',    0,    None,         'zoom'),
 (38.6, 'split', 'br/finish.jpg',       0,    (0.75, 0.4),  'cut'),
 (42.7, 'split', 'broll/prep.mp4',      0.5,  (0.5, 0.45),  'cut'),
 (47.4, 'split', 'broll/train.mp4',     10,   (0.5, 0.5),   'cut'),
 (51.2, 'split', 'broll/blocks.mp4',    60,   (0.5, 0.5),   'cut'),
 (54.0, 'full',  'broll/finishline.mp4', 30,  (0.5, 0.5),   'glitch'),
 (58.3, 'split', 'br/look_up.jpg',      0,    (0.5, 0.25),  'whip:left'),
 (62.0, 'split', 'broll/race.mp4',      0,    (0.5, 0.5),   'cut'),
 (66.4, 'full',  'fx/la_card2.mp4',      0,    None,         'zoom'),
]
segs = []
for t, k, src, ss, foc, tr in SEG:
    b = {"src": src, "ss": ss, "focus": list(foc or (0.5, 0.45))}
    if src.startswith('fx/'): b["nograde"] = True
    d = {"type": k, "start": t, "broll": b}
    if tr: d["transition"] = tr
    segs.append(d)
END = round(res[-1]['e'] + 2.6, 2)
plan = {"workdir": "build", "output": "out/heat_sheets.mp4", "words": "work/words_final.json", "voice_ss": 0.0,
        "duration": END, "min_duration": 61,
        "face": {"src": "work/face_tight.mov", "focus": [0.5, 0.5]},
        "face_grade": "vignette=PI/6",
        "broll_grade": "eq=contrast=1.07:saturation=1.06:gamma=0.98,colorbalance=rs=0.03:bs=-0.03:rh=0.03:bh=-0.03,noise=alls=2:allf=t,vignette=PI/5",
        "caption_style": "cine", "caption_accent": "#FFC83D",
        "caption_emph": ["rolled", "night", "heat", "sheets", "over", "starts", "first", "year", "pr", "self", "coach", "lane", "gg's", "2028"],
        "flash": False, "zooms": [], "segments": segs, "graphics": []}
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(segs), 'segments; END', END)
print(' '.join(x['w'] for x in res))
