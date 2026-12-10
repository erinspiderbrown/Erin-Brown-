import json
XA = 'raw/dm/xajyiba.mp4'; ZU = 'raw/dm/x7tsdlu.mp4'; DR = '../new-dec05/raw/yt/drake.mp4'
XA_C = [600, 180, 1395, 1240]; ZU_C = [600, 60, 900, 800]; DR_C = [300, 100, 1012, 900]   # drop watermarks / score boxes
P1, P2, P3, P4 = 'raw/ph/owner_1.jpg', 'raw/ph/owner_2.jpg', 'raw/ph/owner_3.jpg', 'raw/ph/owner_4.png'
def s(t, src, trans='cut', ss=0, focus=(.5, .4), crop=None, full=False):
    d = {'t': t, 'src': src, 'ss': ss, 'focus': list(focus), 'trans': trans}
    if crop: d['crop'] = crop
    if full: d['full'] = True
    return d
shots = [
    s(0.0, 'raw/ph/batten_meet_curry.jpg', 'cut', focus=(.56, .4)),
    s(3.8, P2, 'pixel', focus=(.5, .35)),
    s(7.3, P4, 'holo', focus=(.5, .25), full=True),
    s(15.6, 'fx/engage.mp4', 'scan', full=True),
    s(21.8, XA, 'pixel', 30, crop=XA_C),
    s(25.6, DR, 'cut', 34, crop=DR_C),
    s(28.3, P1, 'holo', focus=(.5, .4)),
    s(36.9, P3, 'scan', focus=(.5, .3)),
    s(40.9, ZU, 'cut', 4, crop=ZU_C),
    s(44.7, P2, 'pixel', focus=(.5, .35)),
    s(46.3, 'fx/track3d.mp4', 'holo', full=True),
    s(52.9, ZU, 'scan', 84, crop=ZU_C),
    s(56.3, DR, 'cut', 22.6, crop=DR_C),
    s(58.3, DR, 'pixel', 40, crop=DR_C),
    s(62.0, 'fx/compare.mp4', 'holo', full=True),
    s(67.2, ZU, 'scan', 20, crop=ZU_C),
    s(71.9, XA, 'cut', 112, crop=XA_C),
    s(73.8, 'fx/history.mp4', 'pixel', full=True),
    s(77.7, P3, 'scan', focus=(.5, .3)),
]
plan = {
    'face': 'work/face_final.mov', 'words': 'work/words_tight.json', 'duration': 79.42, 'output': 'out/batten_4x4.mp4',
    'emph': ['batten', 'instagram', 'shares', '22.9', '200', '4x4', '7', '3:26', '49', "52's", "53's", "51's", 'college', 'months', 'ago?', 'crazy'],
    'shots': shots,
    'stats': [
        {'t': 0.5, 'dur': 3.1, 'value': 'D-III', 'label': 'BATTEN UNIVERSITY · VIRGINIA BEACH', 'sub': 'FORMERLY VIRGINIA WESLEYAN'},
    ],
    'credits': [
        {'t0': 0.0, 't1': 3.7, 'text': 'PHOTO: BATTEN ATHLETICS'},
        {'t0': 3.8, 't1': 7.2, 'text': 'GRAPHIC: @MARLINSXCTF'},
        {'t0': 7.3, 't1': 15.5, 'text': '@MARLINSXCTF · INSTAGRAM'},
        {'t0': 21.8, 't1': 25.5, 'text': 'ERFURT INDOOR 2025'},
        {'t0': 25.6, 't1': 28.2, 'text': 'DRAKE RELAYS · RUNNERSPACE'},
        {'t0': 28.3, 't1': 33.4, 'text': 'GRAPHIC: @MARLINSXCTF'},
        {'t0': 40.9, 't1': 44.6, 'text': 'EUROPEAN CHAMPS 2014 · 4×400'},
        {'t0': 52.9, 't1': 56.2, 'text': 'EUROPEAN CHAMPS 2014 · 4×400'},
        {'t0': 56.3, 't1': 61.9, 'text': 'DRAKE RELAYS · RUNNERSPACE'},
        {'t0': 67.2, 't1': 71.8, 'text': 'EUROPEAN CHAMPS 2014 · 4×400'},
        {'t0': 71.9, 't1': 73.7, 'text': 'ERFURT INDOOR 2025'},
    ],
}
json.dump(plan, open('plan.json', 'w'), indent=1, ensure_ascii=False)
