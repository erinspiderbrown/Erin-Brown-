"""Write plan.json for editor/future.py (Puripol Boonson / Danish Iftikhar). usage: python3 make_plan.py"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
END = 76.9
B = 'broll/'
G1 = 'work/r3d/ghost100_full.mp4'
RACE, FLAGS = 'src/race_clip.mov', 'src/photo_flags.jpg'
PHO, P200 = B + 'commons_puripol_sea2025/puripol_boonson_2025.jpg', B + 'commons_louis_sea2025_200/marc_brian_louis_2025.jpg'
SEA, CQ, WUG, ACH = B + 'dm_x9vk4qe/x9vk4qe_seagames100_segment.mp4', B + 'dm_x9jlpuq/x9jlpuq.mp4', B + 'dm_x9nfe0e/x9nfe0e.mp4', B + 'dm_x9kd4u2/x9kd4u2.mp4'
DAN, SUK = B + 'dm_xauhtdi/xauhtdi.mp4', B + 'dm_xay8xgm/xay8xgm.mp4'
CR = {SEA: [0, 0, 1920, 830], CQ: [0, 110, 1920, 850], ACH: [0, 60, 1280, 560], DAN: [0, 0, 1920, 770], SUK: [0, 0, 1280, 513]}
F = dict
S = [
    F(t=0.0, src=PHO, full=True, crop=[1150, 0, 1537, 2732], focus=[.5, .5], trans='cut'),
    F(t=4.2, src=FLAGS, crop=[0, 250, 1380, 902], focus=[0, .5], trans='scan'),
    F(t=7.4, src=RACE, ss=0.5, focus=[.5, .55], trans='cut'),
    F(t=12.3, src=SEA, ss=42.0, trans='pixel'),
    F(t=15.4, src=P200, full=True, crop=[2400, 300, 1440, 2560], focus=[.5, .5], trans='holo'),
    F(t=22.8, src=WUG, ss=28.0, trans='scan'),
    F(t=27.6, src=SEA, ss=27.0, trans='cut'),
    F(t=31.4, src=SEA, ss=105.0, trans='pixel'),
    F(t=35.2, src=CQ, ss=50.0, trans='cut'),
    F(t=40.0, src=G1, ss=0.0, full=True, nograde=True, trans='holo'),
    F(t=52.5, src=SUK, ss=102.0, trans='scan'),
    F(t=56.6, src=DAN, ss=46.0, trans='cut'),
    F(t=60.4, src=ACH, ss=2.0, trans='pixel'),
    F(t=64.6, src=WUG, ss=46.0, trans='cut'),
    F(t=69.4, src=PHO, crop=[700, 0, 2440, 2732], focus=[.5, .3], trans='holo'),
    F(t=72.9, src=SEA, ss=79.0, trans='cut'),
]
for s in S:
    if s['src'] in CR and 'crop' not in s: s['crop'] = CR[s['src']]
assert all(S[i]['t'] < S[i + 1]['t'] for i in range(len(S) - 1))
CRED = {G1: 'MODELLED · NOT RACE DATA', RACE: 'ASEAN UNIVERSITY GAMES 2026', FLAGS: 'ASEAN UNIVERSITY GAMES 2026',
        PHO: 'PHOTO: CHENSIYUAN · WIKIMEDIA COMMONS · CC BY-SA 4.0', P200: 'PHOTO: CHENSIYUAN · WIKIMEDIA COMMONS · CC BY-SA 4.0',
        SEA: 'VIDEO: NATIONTV 22 VIA DAILYMOTION', CQ: 'VIDEO: KAPOOK.COM VIA DAILYMOTION', WUG: 'VIDEO: FISU FEED · KAPOOK.COM VIA DAILYMOTION',
        ACH: 'VIDEO: STN · TNEWS VIA DAILYMOTION', DAN: 'VIDEO: STADIUM ASTRO VIA DAILYMOTION', SUK: 'VIDEO: STADIUM ASTRO VIA DAILYMOTION'}
credits = []
for k, s in enumerate(S):
    t1 = S[k + 1]['t'] if k + 1 < len(S) else END
    c = CRED.get(s['src'])
    if c:
        if credits and credits[-1]['text'] == c and abs(credits[-1]['t1'] - s['t']) < .01: credits[-1]['t1'] = round(t1, 2)
        else: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=c))
stats = [
    F(t=1.5, dur=2.6, value='9.90', label='PURIPOL BOONSON · 100 M', sub='ASIAN GAMES GOLD · SEP 25, 2026'),
    F(t=7.6, dur=3.6, value='≈80 DAYS', label='BETWEEN THE TWO FINALS', sub='SEP 25 → DEC 13–15, 2026'),
    F(t=17.6, dur=2.5, value='2 GOLDS', label='ASIAN GAMES · 100 M + 200 M', sub='AICHI-NAGOYA 2026'),
    F(t=22.2, dur=3.4, value='19.88', label='TIES THE ASIAN RECORD', sub='XIE ZHENYE · 19.88 · 2019'),
    F(t=31.6, dur=2.8, value='3×', label='SUB-10 AT THE ASIAN GAMES', sub='9.95 · 9.91 · 9.90'),
    F(t=56.8, dur=3.2, value='10.18', label='DANISH IFTIKHAR · 100 M PB', sub='MALAYSIA · WORLD U20 FINALIST 2026'),
]
emph = ['nine', '10.3', '45', 'days', 'insane', 'boonson', 'thailand', 'asian', 'games', '200', '19.88', 'top-end', 'nines', 'today',
        'malaysia', '10.36', 'second', 'disappeared', 'injuries.', 'concerned', 'coaches', 'deal.', 'worried']
plan = dict(face='work/face.mov', words='work/words.json', duration=END, punches=[], emph=emph, shots=S, stats=stats, credits=credits,
            poll=dict(t=73.1, question='PURIPOL 10.36:|OFF-SEASON OR CONCERN?', options=['OFF-SEASON', 'CONCERN']),
            output='out/puripol_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(S), 'shots', len(credits), 'credits')
