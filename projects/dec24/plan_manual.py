"""Same take as plan.json, re-cut in the MANUAL style: real footage only, no 3D, stats, labels or credits on screen."""
import json
S = lambda t, src, **k: dict(t=t, src=src, **k)
shots = [
    S(0.0, 'ph/flo_npr1.jpg', focus=[.5, .32]), S(1.95, 'v2/src/boltwr.mp4', ss=.75), S(4.68, 'v2/src/keni1.mp4'), S(8.4, 'v2/src/k_sixth.mp4'),
    S(11.75, 'v2/src/keni2.mp4', ss=1), S(14.95, 'v2/src/keni3.mp4', ss=.55), S(17.0, 'v2/src/keni4.mp4', ss=.25), S(18.75, 'v2/src/race2.mp4'),
    S(26.05, 'ph/safp08a.jpg', full=True, focus=[.33, .4], trans='dots'), S(28.9, 'ph/safp08b.jpg', focus=[.42, .4]), S(30.95, 'ph/flo_npr2.jpg', full=True, focus=[.55, .3]),
    S(33.7, 'v2/src/boltrun.mp4', ss=.3), S(35.65, 'ph/wvn_si.jpg', full=True, focus=[.52, .2], trans='dots'), S(37.35, 'v2/src/boltdrone.mp4'),
    S(40.3, 'v2/src/asafa1.mp4'), S(43.05, 'v2/src/athens2.mp4', ss=.2), S(50.1, 'v2/src/asafa2.mp4', ss=.53), S(53.35, 'v2/src/asafa4.mp4'), S(57.7, 'v2/src/endrace2.mp4'),
]
json.dump(dict(auto_trans=False,face='work/aroll.mov', words='work/words_final.json', duration=64.12, breaks=[130], shots=shots, output='out/gold_vs_record_manual.mp4'), open('plan_manual.json', 'w'), indent=1)
