"""Shared timing for build_top.py and make_plan.py: word lookups and the full-screen Seedance moments (each <= its clip length)."""
import json, os, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = {p['lab']: p for p in json.load(open('work/timeline.json'))}
T = lambda lab: TL[lab]['t0']
E = lambda lab: TL[lab]['t1']
W = json.load(open('work/words_final.json'))
def at(word, after):
    return next(x['s'] for x in W if x['s'] >= after and word.lower() == x['w'].lower().strip(".,?!'"))
C = json.load(open('3d/cues.json')); st = lambda n: C[n]['start']; en = lambda n: C[n]['start'] + C[n]['dur']
DUR = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'work/audio_final.wav'], capture_output=True, text=True).stdout)
K = lambda n: 'clips/' + n + '.mp4'
LEN = {'n1_falsestart': 4.04, 'n2_signal': 4.04, 's3_blocks': 6.04, 's6_brain': 6.04, 's7_nerves': 6.04}
react = at('react', T('1b')) - .25
real = at('So', T('5e') + 6) - .2
FULL = [  # (t0, t1, src, ss)
    (0.0, 3.95, K('n1_falsestart'), 0.0),
    (react, react + 4.0, K('n2_signal'), 0.0),
    (T('3a') - .1, T('3a') + 4.4, K('s3_blocks'), 0.0),
    (at('one', T('4c')) - .35, at('one', T('4c')) + 2.35, K('n1_falsestart'), 1.3),
    (real, real + 5.6, K('s6_brain'), 0.0),
    (T('8a') - .1, T('8b') - .1, K('s7_nerves'), 0.0),
    (T('9b') - .1, T('9b') + 3.5, K('n2_signal'), 0.4),
]
for a, b, s, ss in FULL:
    assert b > a and b - a + ss <= LEN[s.split('/')[1][:-4]] + .02, (a, b, s, ss)
if __name__ == '__main__':
    for f in FULL: print(f'{f[0]:7.2f} {f[1]:7.2f} {f[1]-f[0]:4.2f}', f[2], f[3])
