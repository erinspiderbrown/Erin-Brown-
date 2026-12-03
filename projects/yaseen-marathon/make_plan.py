import json
D = 'raw/yt/dream.mp4'; L = 'raw/yt/london.mp4'; P = 'raw/yt/paris.mp4'
fx = [
    dict(fx='result_card', out='fx/valencia.mp4', dur=4.0, bg_src=D, bg_t=124, event='VALENCIA', meet='MARATHON · SUNDAY, DEC 6',
         rows=[["", "YASEEN ABDALLA", "SUDAN · BIB 97 · PERSONAL BEST", "2:11:41", ""]], hi=0, t_rows=0.5,
         note="HIS TARGET: U.S. RECORD 2:04:43"),
    dict(fx='result_card', out='fx/hismarathons.mp4', dur=6.5, bg_src=P, bg_t=12, event='HIS MARATHONS', meet='OFFICIAL RESULTS',
         rows=[["", "PARIS 2024", "OLYMPIC GAMES · 33RD", "2:11:41", ""], ["", "TOKYO 2025", "WORLD CHAMPS · 21ST", "2:13:32", ""]], hi=0, t_rows=0.4),
    dict(fx='result_card', out='fx/treadmill.mp4', dur=3.8, bg_src=D, bg_t=46, event='TREADMILL', meet='ONE SESSION',
         rows=[["", "23.5 MILES", "37.85 KM", "1:45:09", ""]], hi=0, t_rows=0.4),
    dict(fx='result_card', out='fx/london.mp4', dur=6.2, bg_src=L, bg_t=6, event='LONDON 2026', meet='MARATHON · APRIL 26',
         rows=[["1", "SABASTIAN SAWE", "KENYA · WORLD RECORD", "1:59:30", ""], ["2", "YOMIF KEJELCHA", "ETHIOPIA · DEBUT", "1:59:41", ""]], hi=0, t_rows=0.6),
    dict(fx='result_card', out='fx/withdrawn.mp4', dur=4.2, bg_src=L, bg_t=114, event='VALENCIA', meet='WITHDRAWN · NOV 13 · INJURY',
         rows=[["", "YOMIF KEJELCHA", "ONLY SUB-2 MAN IN THE FIELD", "OUT", ""]], hi=0, t_rows=0.5),
    dict(fx='result_card', out='fx/halfwr.mp4', dur=4.9, bg_src=L, bg_t=120, event='HALF MARATHON', meet='WORLD RECORD · AUG 23, 2026',
         rows=[["", "YOMIF KEJELCHA", "ETHIOPIA · BUENOS AIRES", "56:51", ""]], hi=0, t_rows=0.4),
    dict(fx='result_card', out='fx/targets.mp4', dur=2.9, bg_src=D, bg_t=128, event='THE GAP', meet='WORLD & AFRICAN RECORD vs HIS PB',
         rows=[["", "SABASTIAN SAWE", "WR · LONDON 2026", "1:59:30", ""], ["", "YASEEN ABDALLA", "PB · PARIS 2024", "2:11:41", ""]], hi=1, t_rows=0.3),
]
json.dump(fx, open('fx.json', 'w'), indent=1, ensure_ascii=False)


def sp(start, src, ss, focus=(0.5, 0.5), crop=None, tr='cut'):
    b = {'src': src, 'ss': ss, 'focus': list(focus)}
    if crop: b['crop'] = crop
    return {'type': 'split', 'start': start, 'broll': b, 'transition': tr}


def full(start, src, tr):
    return {'type': 'full', 'start': start, 'broll': {'src': src, 'ss': 0, 'focus': [0.5, 0.5], 'nograde': True}, 'transition': tr}


segs = [
    sp(0.0, D, 1.0, (0.4, 0.5)),
    full(3.6, 'fx/valencia.mp4', 'whip:left'),
    sp(7.6, P, 12, tr='whip:down'),
    full(9.9, 'fx/hismarathons.mp4', 'zoom'),
    sp(16.4, D, 124, crop=[1215, 1080, 348, 0], tr='glitch'),
    sp(17.9, D, 40, (0.6, 0.5)),
    sp(21.0, D, 50, (0.35, 0.5)),
    full(24.1, 'fx/treadmill.mp4', 'whip:up'),
    sp(27.9, D, 20, (0.4, 0.5), tr='whip:right'),
    sp(30.8, D, 85, (0.4, 0.5)),
    sp(35.3, D, 93, (0.4, 0.5)),
    sp(38.9, P, 18),
    sp(41.7, L, 8),
    full(45.9, 'fx/london.mp4', 'zoom'),
    sp(52.1, D, 46, (0.55, 0.5), tr='whip:down'),
    sp(55.6, L, 114, (0.6, 0.5)),
    sp(59.0, L, 120, (0.45, 0.5)),
    full(61.2, 'fx/withdrawn.mp4', 'glitch'),
    full(65.4, 'fx/halfwr.mp4', 'whip:left'),
    sp(70.3, P, 36, tr='whip:right'),
    sp(73.3, D, 103),
    sp(77.0, D, 128, crop=[1215, 1080, 372, 0]),
    full(79.1, 'fx/targets.mp4', 'spin'),
    sp(82.0, P, 27, tr='glitch'),
    sp(85.2, D, 30, (0.6, 0.5)),
]
plan = {'workdir': 'work/build', 'output': 'out/yaseen_marathon.mp4', 'words': 'work/words_tight.json', 'voice_ss': 0.0,
        'duration': 87.27, 'min_duration': 61, 'face': {'src': 'work/face_tight.mov', 'focus': [0.5, 0.5]},
        'face_grade': 'vignette=PI/6',
        'broll_grade': 'eq=contrast=1.07:saturation=1.06:gamma=0.98,colorbalance=rs=0.03:bs=-0.03:rh=0.03:bh=-0.03,noise=alls=2:allf=t,vignette=PI/5',
        'caption_style': 'cine', 'caption_accent': '#FFC83D',
        'caption_emph': ['Sudan', 'Yaseen', 'Abdalla', 'marathon', 'Olympics', '30th', '40th', 'Tokyo', 'treadmills', 'older', 'debut',
                         'count.', 'Africans', 'world', 'record.', '1:59s', '2:01s', 'Kejelcha', 'second', '1:59', 'pulled', '57s', 'shine',
                         'Africa', 'African', 'record', '10?', 'comments.'],
        'flash': False, 'meme_sfx': [['impact_quick_zoom', 79.1, 0.22, 0.9]],
        'segments': segs,
        'zooms': [[52.8, 55.2, 1.1], [37.6, 38.9, 1.1], [74.1, 76.4, 1.1], [82.0, 84.4, 1.12]],
        'graphics': []}
json.dump(plan, open('plan.json', 'w'), indent=1, ensure_ascii=False)
