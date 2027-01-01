"""Shared timing for shots.py, build_top.py and make_plan.py: word lookups, card windows, duration."""
import json, os, subprocess, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = {p['lab']: p for p in json.load(open('work/timeline.json'))}
T = lambda lab: TL[lab]['t0']
E = lambda lab: TL[lab]['t1']
W = json.load(open('work/words_final.json'))
norm = lambda s: re.sub(r"[^a-z0-9.,']", '', s.lower()).strip(".,?!'")
def at(word, after):
    return next(x['s'] for x in W if x['s'] >= after - .05 and norm(word) == norm(x['w']))
CARD = lambda n: json.load(open(f'cards/{n}.json'))
DUR = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'work/audio_final.wav'], capture_output=True, text=True).stdout)
