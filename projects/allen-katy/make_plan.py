"""Write plan.json for editor/future.py (Allen 42, Katy 7). usage: python3 make_plan.py"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
END = 62.6
P = 'broll/photos/'
C1, C2, C3, C4, C5 = [f'src/clip{i}.mp4' for i in range(1, 6)]
TEAM, FINAL, QB3 = 'src/photo1.jpg', 'src/photo2.jpg', 'src/photo3.jpg'
EXT, INT, CROWD, PANO = P + 'att_stadium_exterior_2020_1.jpg', P + 'att_stadium_interior_2022.jpg', P + 'att_stadium_inside_crowd_dec2025.jpg', P + 'att_stadium_interior_pano_2016.jpg'
EAGLE, HOU = P + 'allen_eagle_stadium_2026.jpg', 'broll/cards/card_houston.png'
F = dict
S = [
    F(t=0.0, src=C2, ss=0.0, full=True, trans='cut'),
    F(t=2.7, src=EXT, full=True, focus=[.5, .5], trans='holo'),
    F(t=6.3, src=INT, focus=[.5, .5], trans='scan'),
    F(t=9.4, src=C1, ss=0.0, focus=[.5, .4], trans='pixel'),
    F(t=13.0, src=QB3, full=True, focus=[.5, .4], trans='holo'),
    F(t=15.4, src=EAGLE, focus=[.5, .5], trans='cut'),
    F(t=17.5, src=C3, ss=1.0, focus=[.5, .5], trans='scan'),
    F(t=20.6, src=FINAL, focus=[.5, .95], trans='pixel'),
    F(t=22.4, src=C3, ss=8.0, focus=[.5, .5], trans='cut'),
    F(t=28.1, src=C5, ss=1.0, focus=[.5, .6], trans='scan'),
    F(t=31.2, src=PANO, focus=[.5, .5], trans='holo'),
    F(t=37.8, src=C4, ss=0.0, focus=[.5, .5], trans='pixel'),
    F(t=44.3, src=CROWD, focus=[.5, .5], trans='cut'),
    F(t=46.9, src=HOU, trans='scan'),
    F(t=52.6, src=TEAM, focus=[.5, .5], trans='holo'),
    F(t=55.5, src=C4, ss=6.0, focus=[.5, .5], trans='cut'),
]
assert all(S[i]['t'] < S[i + 1]['t'] for i in range(len(S) - 1))
CRED = {EXT: 'PHOTO: MICHAEL BARERA · WIKIMEDIA COMMONS · CC BY-SA 4.0', INT: 'PHOTO: WIKIMEDIA COMMONS · PUBLIC DOMAIN',
        CROWD: 'PHOTO: EVANTECH10 · WIKIMEDIA COMMONS · CC BY-SA 4.0', PANO: 'PHOTO: DREW TARVIN · WIKIMEDIA COMMONS · CC BY 2.0',
        EAGLE: 'PHOTO: WIKIMEDIA COMMONS · CC0'}
credits = []
for k, s in enumerate(S):
    t1 = S[k + 1]['t'] if k + 1 < len(S) else END
    c = CRED.get(s['src'])
    if c: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=c))
stats = [
    F(t=10.0, dur=2.8, value='DEC 19', label='UIL 6A DIVISION I STATE FINAL', sub='AT&T STADIUM · ARLINGTON'),
    F(t=23.0, dur=3.6, value='15-0 vs 15-0', label='LAST TWO UNBEATEN IN 6A D-I', sub='ALLEN #1 IN TEXAS · KATY #5 (SI)'),
    F(t=28.6, dur=2.6, value='194 YDS', label="KATY'S TOTAL OFFENSE", sub='SEASON AVG 468.1 · 3 TURNOVERS'),
    F(t=32.4, dur=3.6, value='4 OF 6', label='DECIDED BY 7 OR LESS', sub='DUNCANVILLE vs NORTH SHORE FINALS'),
    F(t=38.4, dur=3.2, value='6TH TITLE', label='ALLEN · 6-0 IN STATE FINALS', sub='FIRST SINCE 2017'),
    F(t=47.2, dur=2.8, value='105 MONTHS', label='EX-TURKEY LEG HUT CO-OWNER', sub='FEDERAL ARSON CONSPIRACY · 2026'),
    F(t=50.4, dur=2.2, value='ARRESTED', label='SAUCE WALKA · FEDERAL CHARGE', sub='NOT CONVICTED · HEARING JAN 5'),
]
emph = ['texas,', 'dallas', 'houston.', 'allen', 'katy.', '42', 'seven.', 'blowout', 'duncanville', 'shore,', 'shambles.', 'feds.', 'dallas']
plan = dict(face='work/face.mov', words='work/words.json', duration=END, punches=[], emph=emph, shots=S, stats=stats, credits=credits,
            poll=dict(t=57.4, question='WHO RUNS TEXAS SPORTS?|DALLAS OR HOUSTON?', options=['DALLAS', 'HOUSTON']),
            output='out/allen_katy_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(S), 'shots')
