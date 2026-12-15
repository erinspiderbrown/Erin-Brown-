"""Write plan.json for editor/future.py (Gunner Hammett). usage: python3 make_plan.py"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
END = 86.75
R5, G8 = 'work/r3d/race500_full.mp4', 'work/r3d/ghost800_full.mp4'
MEET, P1, P3 = 'src/meet_clip.mp4', 'src/photo1.jpg', 'src/photo3.jpg'
B, V = 'broll/photos/', 'broll/video/'
FLO, JO = V + 'x93sdpe/x93sdpe.mp4', V + 'x656dpi/x656dpi.mp4'
F = dict
S = [
    F(t=0.0, src=R5, ss=10.4, full=True, nograde=True, trans='cut'),
    F(t=4.4, src=B + 'lutkenhaus_fans_selfie.jpg', focus=[.6, .45], trans='scan'),
    F(t=8.5, src=P3, crop=[0, 0, 1206, 840], focus=[.5, .4], trans='cut'),
    F(t=12.4, src=MEET, ss=16.0, focus=[.5, .5], trans='pixel'),
    F(t=18.2, src=MEET, ss=44.0, focus=[.5, .5], trans='cut'),
    F(t=21.4, src=P1, crop=[0, 80, 1206, 1072], focus=[.5, .4], trans='holo'),
    F(t=24.0, src=R5, ss=0.0, full=True, nograde=True, trans='scan'),
    F(t=40.0, src=FLO, ss=16.0, crop=[0, 80, 1920, 1000], trans='pixel'),
    F(t=41.4, src=FLO, ss=18.0, crop=[0, 80, 1920, 1000], trans='cut'),
    F(t=43.4, src=MEET, ss=20.0, focus=[.5, .5], trans='holo'),
    F(t=46.4, src=P3, crop=[0, 60, 1206, 760], focus=[.5, .4], trans='cut'),
    F(t=50.5, src=MEET, ss=46.0, focus=[.5, .5], trans='scan'),
    F(t=55.5, src=MEET, ss=24.0, focus=[.5, .5], trans='cut'),
    F(t=59.0, src=MEET, ss=50.0, focus=[.5, .5], trans='pixel'),
    F(t=63.8, src=B + 'miller_trials2021.jpg', focus=[.55, .5], trans='holo'),
    F(t=66.6, src=G8, ss=3.0, full=True, nograde=True, trans='scan'),
    F(t=75.0, src=JO, ss=100.0, trans='pixel'),
    F(t=78.0, src=FLO, ss=47.0, crop=[0, 80, 1920, 1000], trans='cut'),
    F(t=82.8, src=P3, crop=[0, 0, 1206, 840], focus=[.5, .4], trans='holo'),
]
assert all(S[i]['t'] < S[i + 1]['t'] for i in range(len(S) - 1))
MOD = 'MODELLED · NOT RACE DATA'
CRED = {R5: MOD, G8: MOD, MEET: 'VIDEO: VIRGINIA BEACH SPORTS CENTER · DEC 2026',
        P1: 'PHOTO: VIA RUNNNSPHERE', P3: 'PHOTO: VIA MILESPLIT',
        B + 'lutkenhaus_fans_selfie.jpg': 'PHOTO: SSU · WIKIMEDIA COMMONS · CC BY-SA 4.0',
        B + 'miller_trials2021.jpg': 'PHOTO: JENARAGON94 · WIKIMEDIA COMMONS · CC BY 2.0',
        FLO: 'VIDEO: FLOTRACK VIA DAILYMOTION', JO: 'VIDEO: FLOTRACK VIA DAILYMOTION'}
credits = []
for k, s in enumerate(S):
    t1 = S[k + 1]['t'] if k + 1 < len(S) else END
    c = CRED.get(s['src'])
    if c:
        if credits and credits[-1]['text'] == c and abs(credits[-1]['t1'] - s['t']) < .01: credits[-1]['t1'] = round(t1, 2)
        else: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=c))
stats = [
    F(t=5.8, dur=2.6, value='1:53.59', label='LUTKENHAUS · 8TH GRADE · 800 M', sub='NIKE OUTDOOR NATIONALS · 2023'),
    F(t=9.2, dur=3.0, value='1:54.45', label='HAMMETT · 8TH GRADE · 800 M', sub='NB NATIONALS · JUNE 2026'),
    F(t=15.4, dur=2.7, value='1ST', label='VIRGINIA BEACH HS OPENER · 500 M', sub='DEC 12, 2026 · VIRGINIA BEACH SPORTS CENTER'),
    F(t=40.1, dur=3.0, value='1:00.22', label='Q. WILSON · 500 M HS RECORD', sub='FEB 28, 2026 · HIS SENIOR YEAR'),
    F(t=46.6, dur=3.2, value='2:00.69', label='HAMMETT · AGE 12 · 800 M', sub='NB NATIONALS · JUNE 2024'),
    F(t=55.7, dur=3.0, value='1:23.98', label='600 M · AGE-13 WORLD BEST', sub='VA SHOWCASE · JAN 2026'),
    F(t=60.2, dur=2.8, value='50.14', label='HAMMETT · 400 M PB', sub='NB NATIONALS · JUNE 2026'),
    F(t=79.6, dur=3.0, value='1:42.19', label='B. MILLER · 800 M PB', sub='LONDON DL · JULY 2026 · 2025 BEST 1:43.14'),
]
emph = ['gunner', 'hammett', 'specimen', 'lutkenhaus', '1:54', '500', '1:05,', '1:04.', '14', '1:04.97', '1:04.94.', 'quincy', 'wilson',
        "quincy's", 'ceilings', 'speed.', 'strength.', 'unstoppable', 'miller', '1:49', 'stagnant', 'crazy', '1:42', '1:41', 'limit']
plan = dict(face='work/face.mov', words='work/words.json', duration=END, punches=[], emph=emph, shots=S, stats=stats, credits=credits,
            poll=dict(t=83.4, question='GUNNER HAMMETT:|NEXT B. MILLER?', options=['YES', 'NAH']),
            output='out/gunner_hammett_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(S), 'shots', len(credits), 'credits')
