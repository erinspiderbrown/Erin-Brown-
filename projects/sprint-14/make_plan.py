"""Write plan.json for editor/future.py (Doggett 7.23 / Dailey 7.09). usage: python3 make_plan.py"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
END = 70.3
CLIP, TROPHY, MEL = 'src/clip1.mp4', 'src/photo1.jpg', 'src/photo2.jpg'
NB, TG, GHOST = 'broll/dailey/nb_finish.jpg', 'broll/dailey/tg_graphic.jpg', 'work/r3d/ghost60_full.mp4'
RACE = [0, 100, 720, 640]        # drops the burned-in "7.23 SEASON OPENER" caption
MELC = [0, 0, 1206, 1050]        # drops the burned-in headline
TGC = [0, 0, 1080, 860]          # drops the graphic's burned-in 7.09 text (our stat carries it)
F = dict
S = [
    F(t=0.0, src=NB, full=True, focus=[.5, .45], trans='cut'),
    F(t=3.8, src=MEL, crop=MELC, focus=[.5, .35], trans='scan'),
    F(t=7.7, src=TROPHY, focus=[.5, .3], trans='pixel'),
    F(t=11.8, src=CLIP, ss=0.0, crop=RACE, focus=[.5, .5], trans='holo'),
    F(t=16.1, src=TG, crop=TGC, focus=[.5, .3], trans='scan'),
    F(t=19.0, src=NB, focus=[.5, .3], trans='holo'),
    F(t=25.1, src=GHOST, full=True, nograde=True, trans='pixel'),
    F(t=34.1, src=CLIP, ss=4.0, crop=RACE, focus=[.5, .5], trans='scan'),
    F(t=40.0, src=TROPHY, focus=[.5, .55], trans='cut'),
    F(t=42.5, src=MEL, crop=MELC, focus=[.5, .5], trans='holo'),
    F(t=50.3, src=CLIP, ss=1.0, crop=RACE, focus=[.5, .5], trans='pixel'),
    F(t=54.9, src=TROPHY, focus=[.5, .4], trans='scan'),
    F(t=61.5, src=CLIP, ss=2.5, crop=RACE, focus=[.5, .5], trans='cut'),
    F(t=64.3, src=TG, crop=TGC, focus=[.5, .3], trans='holo'),
    F(t=67.3, src=CLIP, ss=0.3, crop=RACE, focus=[.5, .5], trans='pixel'),
]
assert all(S[i]['t'] < S[i + 1]['t'] for i in range(len(S) - 1))
CRED = {MEL: 'PHOTO: @MEL.LUVS.TRACK', TG: 'GRAPHIC: TRACK GAZETTE', GHOST: 'MODELLED · NOT RACE DATA'}
credits = []
for k, s in enumerate(S):
    t1 = S[k + 1]['t'] if k + 1 < len(S) else END
    c = CRED.get(s['src'])
    if c and s['src'] != GHOST: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=c))
stats = [
    F(t=12.6, dur=3.2, value='7.23', label='MELANIE DOGGETT · SEASON OPENER', sub='GALLERIA GAMES · BIRMINGHAM · DEC 19'),
    F(t=21.2, dur=3.6, value='7.09', label='U.S. HIGH SCHOOL RECORD', sub='TEXAS INDOOR SHOWCASE · OLD MARK 7.13'),
    F(t=35.0, dur=4.0, value='#1 & #3', label='U18 ALL-TIME 60M LIST', sub='DAILEY 7.09 · RAYE 7.13 · DOGGETT 7.17'),
    F(t=44.0, dur=4.4, value='11.01 · 22.48', label="DOGGETT'S 2026 100M / 200M", sub='22.48 WON NIKE OUTDOOR NATIONALS'),
    F(t=56.4, dur=4.4, value='7.17', label='DOGGETT AT AGE 13 · STILL HER PR', sub='MILLROSE GAMES · FEB 2025'),
    F(t=64.6, dur=2.5, value='7.07', label='WORLD U20 INDOOR RECORD', sub='DAILEY IS 0.02 OFF IT'),
]
emph = ['crazy', 'doggett', '7.23', 'dailey', '7.09', 'dog', '22s', '13', 'limit']
plan = dict(face='work/face.mov', words='work/words.json', duration=END, punches=[], emph=emph, shots=S, stats=stats, credits=credits,
            poll=dict(t=67.6, question='HOW FAST CAN THEY GO?|SUB-7 BEFORE THEY GRADUATE?', options=['YES', 'NO']),
            output='out/doggett_dailey_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(S), 'shots')
