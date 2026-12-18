"""Write plan.json for editor/future.py (Patrick Henner). usage: python3 make_plan.py
Minors' photos/handles never appear (cards hide them); Maddox (the recruit) stays anonymous."""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
END = 129.4
O, P, C = 'broll/own/', 'broll/photos/', 'broll/cards/'
HU, HA, SL = O + 'head_usc.jpg', O + 'head_asu.jpg', O + 'sideline.jpg'
STAFF, CEM, CCM, CFO, REP = C + 'usc_staff.png', C + 'card_email.png', C + 'card_comment.png', C + 'card_follow.png', C + 'card_report.png'
KL, KR = P + 'kessler_paris2024_1500final_lineup.jpg', P + 'kessler_paris2024_1500final_race.jpg'
PALM, ASUC, GT = P + 'asu_palm_walk_vertical.jpg', P + 'asu_tempe_campus.jpg', P + 'georgetown_healy_hall.jpg'
F = dict
S = [
    F(t=0.0, src=HU, full=True, focus=[.5, .4], trans='cut'),
    F(t=3.7, src=SL, focus=[.75, .35], trans='scan'),
    F(t=9.3, src=HA, full=True, focus=[.5, .4], trans='holo'),
    F(t=12.3, src=SL, focus=[.8, .25], trans='cut'),
    F(t=15.9, src=GT, focus=[.5, .5], trans='pixel'),
    F(t=17.6, src=STAFF, focus=[.5, .35], trans='cut'),
    F(t=19.0, src=PALM, full=True, focus=[.5, .5], trans='scan'),
    F(t=22.2, src=SL, focus=[.8, .3], trans='cut'),
    F(t=24.9, src=KL, focus=[.5, .5], trans='pixel'),
    F(t=27.6, src=KR, focus=[.5, .5], trans='cut'),
    F(t=31.1, src=HU, focus=[.5, .3], trans='holo'),
    F(t=34.8, src=SL, focus=[.7, .4], trans='cut'),
    F(t=39.9, src=GT, focus=[.3, .5], trans='scan'),
    F(t=45.8, src=CCM, trans='pixel'),
    F(t=52.3, src=CFO, trans='cut'),
    F(t=56.0, src=HA, full=True, focus=[.5, .4], trans='holo'),
    F(t=59.0, src=ASUC, focus=[.5, .5], trans='scan'),
    F(t=66.9, src=CEM, trans='pixel'),
    F(t=74.0, src=PALM, focus=[.5, .6], trans='cut'),
    F(t=78.7, src=STAFF, focus=[.5, .3], trans='scan'),
    F(t=83.5, src=SL, focus=[.75, .35], trans='cut'),
    F(t=86.7, src=CEM, trans='pixel'),
    F(t=95.7, src=HU, full=True, focus=[.5, .4], trans='holo'),
    F(t=96.8, src=REP, trans='pixel'),
    F(t=101.0, src=SL, focus=[.8, .3], trans='scan'),
    F(t=105.5, src=HA, focus=[.5, .3], trans='cut'),
    F(t=111.4, src=PALM, focus=[.5, .3], trans='pixel'),
    F(t=117.5, src=REP, trans='cut'),
    F(t=122.9, src=STAFF, focus=[.5, .3], trans='scan'),
]
assert all(S[i]['t'] < S[i + 1]['t'] for i in range(len(S) - 1))
K = 'PHOTO: DAIEUXETDAILLEURS · WIKIMEDIA COMMONS · CC BY 4.0'
CRED = {KL: K, KR: K, PALM: 'PHOTO: DADEROT · WIKIMEDIA COMMONS · CC0', ASUC: 'PHOTO: DADEROT · WIKIMEDIA COMMONS · CC0',
        GT: 'PHOTO: NATE LEE · WIKIMEDIA COMMONS · PUBLIC DOMAIN'}
credits = []
for k, s in enumerate(S):
    t1 = S[k + 1]['t'] if k + 1 < len(S) else END
    c = CRED.get(s['src'])
    if c:
        if credits and credits[-1]['text'] == c and abs(credits[-1]['t1'] - s['t']) < .01: credits[-1]['t1'] = round(t1, 2)
        else: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=c))
stats = [
    F(t=13.0, dur=2.8, value='2022–23', label='UGA HEAD CROSS COUNTRY COACH', sub='AFTER ASU · USC · GEORGETOWN · JMU'),
    F(t=25.4, dur=3.0, value='4:48.79', label='HOBBS KESSLER · 2000 M WORLD RECORD', sub='COACHED BY HENNER SINCE AUG 2023'),
    F(t=35.6, dur=3.4, value='JUNE 2023', label='RESIGNED FROM UGA WITHIN DAYS', sub='HE SAYS HE RETIRED · NOT FIRED'),
    F(t=40.2, dur=3.6, value='NO ANNOUNCEMENT', label='HIS UGA EXIT WAS NEVER MADE PUBLIC', sub='UGA DENIES MISHANDLING IT'),
    F(t=59.3, dur=3.6, value='66', label="PATRICK HENNER'S AGE", sub='COACHING SINCE THE 1980s'),
    F(t=97.4, dur=3.4, value='ALLEGED', label='ASKED FRESHMEN FOR SHIRTLESS PICS', sub='UGA RUNNERS TO THE ATHLETIC · HE DENIES IT'),
    F(t=118.2, dur=4.2, value='NO CHARGES', label='GBI + POLICE: NOTHING CRIMINAL', sub='UGA: ALLEGATIONS UNSUBSTANTIATED'),
]
emph = ['boys', 'pictures', 'henner', 'georgia.', 'georgetown.', 'usc.', 'arizona', 'kessler', 'booted', 'quiet', 'dm', '2008',
        '2009', '60', 'email', 'height', 'weight', 'pictures', 'never', 'overthinking']
plan = dict(face='work/face.mov', words='work/words.json', duration=END, punches=[], emph=emph, shots=S, stats=stats, credits=credits,
            poll=dict(t=125.9, question='COACH ASKING FOR PICS:|RED FLAG OR OVERTHINKING?', options=['RED FLAG', 'OVERTHINKING']),
            output='out/henner_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(S), 'shots', len(credits), 'credits')
