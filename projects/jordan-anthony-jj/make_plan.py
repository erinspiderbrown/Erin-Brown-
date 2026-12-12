"""Writes plan.json for editor/future.py (Jordan Anthony vs J Johnson). Run from this folder."""
import json
LE = 'br/dm_xa2txv8.mp4'            # L'Equipe photo slideshow, Torun 2026 (1920x1080); crops avoid its logo + French caption
FLAG, MOUTH, SIDE, OVER = [600, 0, 720, 640], [880, 120, 720, 640], [600, 130, 720, 640], [560, 130, 720, 640]
CLIP, MEME = 'raw/clip_jj.mp4', 'raw/meme_netanyahu.mov'
HK = 'br/commons_helen_keller_1904_profile.jpg'
BRO = 'br/dm_x6qtb1v.mp4'
G = lambda n: f'gfx/{n}.mp4'

shots = [
    dict(t=0.0, src=CLIP, ss=0.0, trans='cut'),
    dict(t=1.4, src=MEME, ss=0.0, trans='cut'),
    dict(t=6.06, src=LE, ss=1.0, crop=FLAG, trans='scan'),
    dict(t=8.2, src=HK, full=True, focus=[.5, .3], trans='holo'),
    dict(t=16.42, src=LE, ss=23.0, crop=OVER, trans='pixel'),
    dict(t=21.08, src=CLIP, ss=1.75, trans='cut'),
    dict(t=52.78, src=LE, ss=12.8, crop=MOUTH, trans='scan'),
    dict(t=53.9, src=G('tape'), nograde=True, trans='holo'),
    dict(t=63.1, src=LE, ss=17.0, crop=SIDE, trans='scan'),
    dict(t=65.9, src=G('seasons'), nograde=True, trans='pixel'),
    dict(t=74.3, src=BRO, ss=100.0, trans='scan'),
    dict(t=78.0, src=G('h2h'), nograde=True, trans='holo'),
    dict(t=89.2, src=G('race'), nograde=True, trans='pixel'),
    dict(t=104.0, src=LE, ss=25.5, crop=OVER, trans='scan'),
    dict(t=107.8, src=LE, ss=1.2, crop=FLAG, trans='holo'),
    dict(t=114.46, src=CLIP, ss=37.55, trans='cut'),
    dict(t=120.06, src='raw/shot_results_2026.jpg', focus=[.5, .45], trans='scan'),
    dict(t=124.5, src=LE, ss=17.5, crop=SIDE, trans='pixel'),
]
top_over = [
    dict(t0=0.0, t1=1.4, src=LE, ss=4.5, crop=FLAG),
    dict(t0=1.4, t1=6.06, src=LE, ss=11.0, crop=MOUTH),
    dict(t0=21.08, t1=30.08, src=G('ja2026'), nograde=True),
    dict(t0=30.08, t1=35.0, src=LE, ss=17.0, crop=SIDE),
    dict(t0=35.0, t1=43.0, src=LE, ss=22.2, crop=OVER),
    dict(t0=43.0, t1=52.78, src=G('jprofile'), nograde=True),
    dict(t0=114.46, t1=120.06, src=G('usatf'), nograde=True),
]
credits = [
    dict(t0=6.06, t1=8.2, text="PHOTO: L'ÉQUIPE"),
    dict(t0=8.4, t1=16.4, text='PHOTO: LIBRARY OF CONGRESS'),
    dict(t0=16.6, t1=21.0, text="PHOTO: L'ÉQUIPE"),
    dict(t0=74.4, t1=78.0, text='VIDEO: HYPEBEAST'),
    dict(t0=104.1, t1=114.4, text="PHOTOS: L'ÉQUIPE"),
    dict(t0=120.1, t1=124.4, text='WORLD ATHLETICS'),
]
emph = ['jordan', 'anthony', 'netanyahu', 'helen', 'keller', 'plane', 'delusion', 'peak', '70%', 'jj', 'johnson', '60',
        'greatest', '6.64', '6.51', 'trayvon', 'bromell', '6.4', 'gap', '6.9', '6.8', 'crash', 'lyles', 'usatf', 'bottom']
plan = dict(face='work/aroll.mov', words='work/words_final.json', duration=130.56, emph=emph, shots=shots, top_over=top_over,
            stats=[], credits=credits,
            poll=dict(t=126.0, question='WHO WINS|THE 60?', options=['JORDAN ANTHONY', 'J JOHNSON']),
            output='out/jordan_anthony_jj_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1, ensure_ascii=False)
print('plan.json:', len(shots), 'shots,', len(top_over), 'top overs')
