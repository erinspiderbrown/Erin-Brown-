"""Shared timing for build_top.py and make_plan.py: word lookups and the full-screen Seedance moments (each <= 6 s, the clip length)."""
import json, os, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = {p['lab']: p for p in json.load(open('work/timeline.json'))}
T = lambda lab: TL[lab]['t0']
W = json.load(open('work/words_final.json'))
def at(word, after):
    return next(x['s'] for x in W if x['s'] >= after and word.lower() in (x['w'] or '').lower())
C = json.load(open('3d/cues.json')); st = lambda n: C[n]['start']; en = lambda n: C[n]['start'] + C[n]['dur']
DUR = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'work/audio_final.wav'], capture_output=True, text=True).stdout)
K = lambda n: 'clips/' + n + '.mp4'
a300 = at('300', 3) - .12
jump = at('jumped', 3)
f7 = at('back', 125) - 1.5
FULL = [  # (t0, t1, src, ss)
    (0.0, a300, K('s8_collapse'), 0.0),
    (a300, min(a300 + 5.9, T('1b2') + 1.9), K('test1_bear_hook'), max(0.0, 1.5 - (jump - a300))),
    (at('gun', 27) - .25, at('gun', 27) + 3.9, K('s3_blocks'), 0.0),
    (at('quick', 33) - .2, T('2b2') - .1, K('s4_engine'), 0.0),
    (T('3e') - .1, at('94', 85) - .45, K('s5_heartlungs'), 0.0),
    (T('4c') - .1, T('4c') + 4.1, K('test2_muscle_fuel'), 1.6),
    (f7, T('5b') - .1, K('test1_bear_hook'), 0.0),
    (at('brain', 160) - .3, at('brain', 160) + 5.5, K('s6_brain'), 0.0),
    (at('One', 200) - .3, T('6c') + 0, K('s7_nerves'), 0.0),
    (T('8a') - .1, T('8b') - .1, K('s8_collapse'), 0.0),
    (T('8e') - .1, at('light', 268) - .1, K('s9_jog'), 0.0),
    (T('9a') - .1, st('quote'), 'broll/img_vanniekerk_brussels2015_vertical.jpg', 0.0),
    (T('9c') - .1, T('9c') + 5.85, K('s10_bearend'), 0.0),
]
FULL[8] = (FULL[8][0], min(FULL[8][0] + 5.9, TL['6c']['t1'] + .5), FULL[8][2], 0.0)
for a, b, s, ss in FULL:
    assert b > a and (s.endswith('.jpg') or b - a + ss <= 6.08), (a, b, s, ss)
if __name__ == '__main__':
    for f in FULL: print(f'{f[0]:7.2f} {f[1]:7.2f} {f[1]-f[0]:4.2f}', f[2], f[3])
