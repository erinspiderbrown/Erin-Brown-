"""Writes plan.json for editor/future.py (Lee Fryer). Run from this folder.
Every headline image is the censored copy in br/cens/ (R*PE bar). The Oxygen clip's audio is never used (future.py uses only the voice)."""
import json
OX, PAR, CLIP = 'br/dm_xbzjdiq.mp4', 'br/dm_x94vozy.mp4', 'raw/clip1.mp4'
STMT = [30, 0, 810, 720]           # Oxygen BWB statement cards: keep the left-aligned quote, drop the watermark
G = lambda n: f'gfx/{n}.mp4'
shots = [
    dict(t=0.0, src=OX, ss=0.5, trans='cut'),
    dict(t=4.6, src=PAR, ss=24.0, trans='scan'),
    dict(t=8.3, src='br/cens/article_tmz.jpg', crop=[0, 400, 1300, 1156], trans='holo'),
    dict(t=11.2, src=OX, ss=8.5, trans='pixel'),
    dict(t=15.4, src='br/commons_cangbr01_bercy_arena.jpg', full=True, focus=[.49, .35], trans='holo'),
    dict(t=19.9, src=CLIP, ss=0.0, trans='cut'),
    dict(t=26.5, src=G('profile'), nograde=True, trans='scan'),
    dict(t=30.9, src=G('charges'), nograde=True, trans='pixel'),
    dict(t=36.9, src=CLIP, ss=7.5, trans='cut'),
    dict(t=40.8, src='br/cens/article_bbc.jpg', crop=[130, 480, 1900, 1689], trans='scan'),
    dict(t=44.2, src=OX, ss=52.2, crop=STMT, trans='holo'),
    dict(t=48.2, src=OX, ss=56.4, crop=STMT, trans='cut'),
    dict(t=52.6, src=G('where'), nograde=True, trans='pixel'),
    dict(t=58.0, src=G('court'), nograde=True, trans='scan'),
    dict(t=63.0, src='br/cens/shot1.jpg', crop=[0, 0, 1206, 1072], trans='holo'),
    dict(t=66.3, src=OX, ss=24.0, trans='pixel'),
]
credits = [
    dict(t0=0.0, t1=4.6, text='VIDEO: OXYGEN TRUE CRIME'),
    dict(t0=4.7, t1=8.3, text='VIDEO: PARALYMPIC GAMES'),
    dict(t0=8.4, t1=11.2, text='TMZ'),
    dict(t0=11.3, t1=15.4, text='VIDEO: OXYGEN TRUE CRIME'),
    dict(t0=15.5, t1=19.9, text='PHOTO: CHABE01 / CC BY-SA 4.0'),
    dict(t0=40.9, t1=44.2, text='BBC NEWS'),
    dict(t0=44.3, t1=52.6, text='VIDEO: OXYGEN TRUE CRIME'),
    dict(t0=63.1, t1=66.3, text='THE SHADE ROOM'),
]
emph = ['european', 'creeps', 'australia', 'paralympian', 'wheelchair', 'lee', 'fryer', 'fries', 'bag', '11', 'charged',
        'unthinkable', 'scooting', 'insane', 'europe', 'hell', 'brain', 'evaluations']
plan = dict(face='work/face_tight.mov', words='work/words_tight.json', duration=70.17, emph=emph, shots=shots, top_over=[],
            stats=[], credits=credits,
            poll=dict(t=66.6, question='WILL YOU FOLLOW|THE TRIAL?', options=['YES', 'NO']),
            output='out/lee_fryer_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1, ensure_ascii=False)
print('plan.json:', len(shots), 'shots')
