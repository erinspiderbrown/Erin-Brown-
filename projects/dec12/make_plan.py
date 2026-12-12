import json
LEM, BEI, P400, JAC = 'raw/dm/x32nvbh.mp4', 'raw/dm/x32ry4s.mp4', 'raw/dm/x93j5mu.mp4', 'raw/dm/x83380u.mp4'
WAL, AMZ, TRN, DEAD = 'raw/dm/x7wksgl.mp4', 'raw/dm/x89asn6.mp4', 'raw/dm/x6bmh90.mp4', 'raw/dm/x6132f0.mp4'
BEI_C = [200, 110, 1520, 720]; LOW_C = [0, 0, 1920, 960]; WAL_C = [200, 150, 1200, 560]; TRN_C = [0, 100, 1700, 880]
def s(t, src, trans='cut', ss=0, focus=(.5, .4), crop=None, full=False):
    d = {'t': t, 'src': src, 'ss': ss, 'focus': list(focus), 'trans': trans}
    if crop: d['crop'] = crop
    if full: d['full'] = True
    return d
shots = [
    s(0.0, LEM, 'cut', 8, focus=(.38, .4)),
    s(5.5, BEI, 'pixel', 3, crop=BEI_C),
    s(10.3, P400, 'scan', 20, crop=LOW_C),
    s(15.6, LEM, 'holo', 40, focus=(.38, .4)),
    s(18.9, DEAD, 'cut', 28),
    s(26.2, P400, 'pixel', 60, crop=LOW_C),
    s(30.6, BEI, 'cut', 0.5, crop=BEI_C),
    s(34.1, TRN, 'scan', 75, crop=TRN_C),
    s(36.4, 'fx/rep350.mp4', 'holo', full=True),
    s(42.6, P400, 'cut', 100, crop=LOW_C),
    s(45.0, TRN, 'pixel', 85, crop=TRN_C),
    s(50.6, BEI, 'scan', 20, crop=BEI_C),
    s(55.6, LEM, 'cut', 55, focus=(.38, .4)),
    s(62.0, 'fx/europe3d.mp4', 'holo', full=True),
    s(68.6, JAC, 'cut', 1.0, crop=[480, 40, 1080, 960]),
    s(70.8, 'cover/jacobs_tokyo_finish.jpg', 'pixel', focus=(.55, .35)),
    s(73.4, 'fx/usvseu.mp4', 'pixel', full=True),
    s(77.8, WAL, 'cut', 9, crop=[20, 20, 800, 711]),
    s(80.8, BEI, 'scan', 10, crop=BEI_C),
    s(84.9, P400, 'pixel', 74, crop=LOW_C),
    s(89.7, BEI, 'cut', 24, crop=BEI_C),
    s(93.2, AMZ, 'scan', 16.5),
]
plan = {
    'face': 'work/face_final.mov', 'words': 'work/words_tight.json', 'duration': 96.43, 'output': 'out/european_sprinters.mp4',
    'emph': ['european', 'weakest', 'suck', 'tough.', 'kilos', 'lactic', 'acid.', '350,', 'peak', 'aerobic', 'endurance.', 'pain.',
             'europe', '9.9', '9.9.', 'walmart', '20.2', '20.2,', '30', 'amazon', 'shift.'],
    'shots': shots,
    'stats': [
        {'t': 0.5, 'dur': 4.6, 'value': '26', 'label': 'EUROPEAN MEN EVER UNDER 10.00', 'sub': '100 M · WIND-LEGAL · ALL-TIME'},
        {'t': 69.0, 'dur': 3.6, 'value': '9.80', 'label': 'EUROPEAN RECORD · MARCELL JACOBS', 'sub': 'TOKYO 2021 · OLYMPIC GOLD'},
    ],
    'credits': [
        {'t0': 0.0, 't1': 5.4, 'text': "L'ÉQUIPE · C. LEMAITRE"},
        {'t0': 5.5, 't1': 10.2, 'text': 'BEIJING 2015 · 100M FINAL'},
        {'t0': 10.3, 't1': 15.5, 'text': 'PARIS 2024'},
        {'t0': 15.6, 't1': 18.8, 'text': "L'ÉQUIPE"},
        {'t0': 18.9, 't1': 26.1, 'text': 'STRONGMAN ARCHAEOLOGY'},
        {'t0': 26.2, 't1': 30.5, 'text': 'PARIS 2024'},
        {'t0': 30.6, 't1': 34.0, 'text': 'BEIJING 2015'},
        {'t0': 34.1, 't1': 36.3, 'text': 'JUKIN MEDIA'},
        {'t0': 42.6, 't1': 44.9, 'text': 'PARIS 2024'},
        {'t0': 45.0, 't1': 50.5, 'text': 'JUKIN MEDIA'},
        {'t0': 50.6, 't1': 55.5, 'text': 'BEIJING 2015'},
        {'t0': 55.6, 't1': 61.9, 'text': "L'ÉQUIPE"},
        {'t0': 68.6, 't1': 70.7, 'text': 'TOKYO 2021 · BEIN SPORTS'},
        {'t0': 70.8, 't1': 73.3, 'text': 'PHOTO: WORLD ATHLETICS'},
        {'t0': 77.8, 't1': 80.7, 'text': 'WOCHIT'},
        {'t0': 80.8, 't1': 84.8, 'text': 'BEIJING 2015'},
        {'t0': 84.9, 't1': 89.6, 'text': 'PARIS 2024'},
        {'t0': 89.7, 't1': 93.1, 'text': 'BEIJING 2015'},
        {'t0': 93.2, 't1': 96.4, 'text': 'COMPRADICCIÓN'},
    ],
}
json.dump(plan, open('plan.json', 'w'), indent=1, ensure_ascii=False)
