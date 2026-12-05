import json, os
DR = 'raw/yt/drake.mp4'; CH = 'raw/yt/champs.mp4'; DU = 'raw/yt/dual.mp4'; LOT = 'raw/yt/lot.mp4'
BW = 'raw/ph/bus_windsor.jpg'; BC = 'raw/ph/bus_crusaders.jpg'
CH_CROP = [1215, 1080, 700, 0]          # keeps the finish clock, drops the channel logo
fx = [
    dict(fx='result_card', out='fx/prelims.mp4', dur=4.9, bg_src=DR, bg_t=66, event='DISTRICT 400', meet='PRELIMS · HIS FRESHMAN YEAR',
         rows=[["", "THE GUY", "RUNS IN THE 40s", "47", ""], ["", "HIM", "YOUNGEST IN THE FINAL", "52", ""]], hi=1, t_rows=0.3),
    dict(fx='result_card', out='fx/final.mp4', dur=5.0, bg_src=CH, bg_t=186, event='THE FINAL', meet='THE RACE HE HID FROM',
         rows=[["1", "THE WINNER", "HIS FIRST EVER 46", "46", ""], ["", "LAST PLACE", "AS HE REMEMBERS IT", "49", ""]], hi=0, t_rows=0.4),
    dict(fx='progression', out='fx/his400.mp4', dur=5.7, bg_src=DU, bg_t=70, title='HIS 400',
         cols=[{'head': 'DISTRICT', 't': 0.3, 'rows': [['400M', '52']]}, {'head': 'SUMMER', 't': 1.6, 'rows': [['400M', '49']], 'hi': True}]),
]
json.dump(fx, open('fx.json', 'w'), indent=1, ensure_ascii=False)


def sp(start, src, ss, focus=(0.5, 0.5), crop=None, tr='cut'):
    b = {'src': src, 'ss': ss, 'focus': list(focus)}
    if crop: b['crop'] = crop
    return {'type': 'split', 'start': start, 'broll': b, 'transition': tr}


def full(start, src, tr, focus=(0.5, 0.5), nograde=True):
    b = {'src': src, 'ss': 0, 'focus': list(focus)}
    if nograde: b['nograde'] = True
    return {'type': 'full', 'start': start, 'broll': b, 'transition': tr}


DOLLAR = 'raw/ph/twenty.jpg'
segs = [
    sp(0.0, DR, 44),
    full(3.1, BW, 'whip:left', (0.6, 0.5), nograde=False),
    sp(7.1, DR, 33, tr='whip:down'),
    sp(11.6, DU, 62),
    sp(15.3, DU, 72, (0.4, 0.5)),
    sp(17.0, DR, 12),
    sp(20.5, DR, 60),
    sp(22.7, CH, 150, crop=CH_CROP),
    sp(26.8, DU, 68, (0.5, 0.5)),
    sp(30.6, DR, 66),
    full(34.1, 'fx/prelims.mp4', 'zoom'),
    sp(39.0, CH, 160, crop=CH_CROP, tr='whip:right'),
    sp(42.4, DR, 85),
    sp(45.3, DU, 2, (0.6, 0.5)),
    sp(49.0, DR, 92),
    full(53.0, 'raw/ph/lactic.jpg', 'whip:left', (0.4, 0.5), nograde=False),
    sp(57.9, CH, 176, crop=CH_CROP, tr='whip:right'),
    full(62.5, BC, 'spin', (0.3, 0.5), nograde=False),
    sp(66.9, DU, 56, (0.3, 0.5), tr='whip:down'),
    sp(72.1, DR, 104),
    sp(75.2, LOT, 0),
    (full(80.3, DOLLAR, 'glitch', nograde=False) if os.path.exists(DOLLAR) else sp(80.3, LOT, 4)),
    sp(82.3, DR, 44, tr=('whip:right' if os.path.exists(DOLLAR) else 'cut')),
    sp(85.2, DR, 50),
    sp(87.3, DR, 63),
    sp(90.1, DU, 30),
    sp(92.0, DR, 72),
    sp(96.6, CH, 165, crop=CH_CROP),
    sp(100.3, CH, 184, crop=CH_CROP),
    full(103.8, 'fx/final.mp4', 'whip:up'),
    sp(108.8, DU, 70, tr='whip:down'),
    full(111.0, 'fx/his400.mp4', 'zoom'),
    sp(116.7, DR, 66, tr='glitch'),
    sp(119.8, CH, 155, crop=CH_CROP),
    sp(122.8, DU, 75),
    sp(127.3, DR, 110),
    sp(131.4, DR, 115),
    sp(134.4, CH, 140, crop=CH_CROP),
]
plan = {'workdir': 'work/build', 'output': 'out/hid_behind_bus.mp4', 'words': 'work/words_tight.json', 'voice_ss': 0.0,
        'duration': 136.73, 'min_duration': 61, 'face': {'src': 'work/face_tight.mov', 'focus': [0.5, 0.5]},
        'face_grade': 'vignette=PI/6',
        'broll_grade': 'eq=contrast=1.07:saturation=1.06:gamma=0.98,colorbalance=rs=0.03:bs=-0.03:rh=0.03:bh=-0.03,noise=alls=2:allf=t,vignette=PI/5',
        'caption_style': 'cine', 'caption_accent': '#FFC83D',
        'caption_emph': ['scared', 'rolled', 'bus', 'restroom', 'belt', '400.', 'district', 'youngest', '52', 'slowest', '40s.', '47',
                         '47.', 'finals?', 'hurt', 'lactic', '46', 'hell', 'no', 'parking', 'coach', 'restrooms', '$20', 'gun', 'f*ck',
                         'head', '49', '49,', 'last', 'summer.', 'belt,', 'step', 'stepped', 'hid,', 'scared,', 'heat', 'sheets,', 'flinched.'],
        'flash': False, 'meme_sfx': [['impact_quick_zoom', 103.8, 0.22, 0.9]],
        'segments': segs,
        'zooms': [[36.6, 38.2, 1.1], [61.2, 62.4, 1.12], [88.6, 89.9, 1.1], [97.3, 98.9, 1.1], [131.4, 134.0, 1.1]],
        'graphics': []}
json.dump(plan, open('plan.json', 'w'), indent=1, ensure_ascii=False)
