"""Shared timing for shots.py, build_top.py and make_plan.py: word lookups, 3D scene windows, duration."""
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
