"""Carl Lewis video (Dec 2026): FUTURE plan. B-roll = Brut doc (vertical 1080p, cropped clear of its logo/captions),
1991 Tokyo 9.86 broadcast (960x720), NBC Olympic Moment (720p), The Star interview (720p), Commons photos (full-screen,
>= 2400 px short side) and holo3d renders (medals, leaderboard, draft cards, team values, career file).  python3 plan_builder.py"""
import json, os
R = 'broll/r3d/'; I = 'broll/img/'; DM = 'broll/dm/'
BRUT, TOK, NBC, STAR = DM + 'x9gs6e4.mp4', DM + 'x60s4ft.mp4', DM + 'x85fb7o.mp4', DM + 'x7vkavb.mp4'
def F3(t, n, ss=0, tr='scan'): return dict(t=t, src=R + n + '.mp4', ss=ss, trans=tr, full=True)
def S3(t, n, ss=0, tr='cut'): return dict(t=t, src=R + n + '.mp4', ss=ss, trans=tr)
def PF(t, n, focus=(.5, .4), tr='scan'): return dict(t=t, src=I + n, focus=list(focus), trans=tr, full=True)
def PS(t, n, focus=(.5, .4), tr='cut'): return dict(t=t, src=I + n, focus=list(focus), trans=tr)
def B(t, ss, tr='cut'): return dict(t=t, src=BRUT, ss=ss, crop=[0, 300, 1080, 960], trans=tr)
def TK(t, ss, tr='cut', fx=.5): return dict(t=t, src=TOK, ss=ss, focus=[fx, .45], trans=tr)
def NB(t, ss, tr='cut'): return dict(t=t, src=NBC, ss=ss, crop=[160, 0, 960, 630], trans=tr)
def ST(t, ss, tr='cut'): return dict(t=t, src=STAR, ss=ss, crop=[280, 60, 1000, 660], trans=tr)
HOOK = 'leap84.jpg' if os.path.exists(I + 'leap84.jpg') else None
shots = [
    PF(0.0, 'leap84.jpg', (.5, .35), 'cut') if HOOK else B(0.0, 3.0),
    B(3.4, 3.0, 'holo') if HOOK else B(3.4, 78.0, 'holo'),
    TK(7.7, 30.0, 'pixel'),
    TK(12.4, 58.0, 'cut', .45),
    B(15.2, 61.0, 'holo'),
    B(17.5, 216.0, 'cut'),
    F3(19.7, 'medals_full', 0, 'scan'),
    S3(24.6, 'resume_split', 0, 'pixel'),
    F3(29.1, 'goldbars_full', 0, 'scan'),
    B(36.2, 78.0, 'holo'),
    B(37.4, 114.0, 'cut'),
    NB(42.2, 16.5, 'pixel'),
    B(45.6, 66.0, 'cut'),
    ST(48.1, 45.0, 'holo'),
    B(51.6, 120.0, 'pixel'),
    B(54.8, 122.5, 'cut'),
    ST(56.8, 70.0, 'holo'),
    B(60.4, 114.5, 'pixel'),
    TK(64.0, 141.0, 'cut', .45),
    TK(67.3, 252.0, 'holo', .4),
    TK(73.1, 85.0, 'cut'),
    NB(75.8, 20.0, 'pixel'),
    F3(76.8, 'resume_full', 0, 'scan'),
    PF(79.9, 'knights.jpg', (.27, .4), 'cut'),
    B(83.9, 216.0, 'holo'),
    TK(85.1, 175.0, 'cut', .45),
    TK(89.2, 33.0, 'pixel'),
    TK(90.8, 116.0, 'cut'),
    F3(92.8, 'goldbars_full', 1.5, 'scan'),
    B(99.5, 228.0, 'holo'),
    TK(102.3, 255.0, 'cut', .4),
    PF(104.0, 'trials84.jpg', (.5, .35), 'scan') if os.path.exists(I + 'trials84.jpg') else B(104.0, 84.0, 'pixel'),
    B(107.6, 55.0, 'cut'),
    F3(110.6, 'draft_nfl_full', 0, 'scan'),
    PF(114.5, 'att_inside.jpg', (.5, .5), 'cut'),
    F3(120.6, 'value_full', 0, 'pixel'),
    S3(132.0, 'draft_nfl_split', 1.5, 'holo'),
    F3(136.6, 'draft_nba_full', 0, 'scan'),
    PF(141.6, 'hakeem_jordan.jpg', (.31, .5), 'cut'),
    S3(146.1, 'draft_both_split', 0, 'holo'),
    B(150.5, 72.5, 'pixel'),
    TK(155.0, 265.0, 'cut', .45),
    B(159.3, 127.0, 'holo'),
    PF(162.5, 'shankbone.jpg', (.5, .3), 'scan') if os.path.exists(I + 'shankbone.jpg') else B(162.5, 186.0, 'cut'),
    F3(165.6, 'medals_full', 4.5, 'cut'),
    B(168.2, 78.0, 'holo'),
]
words = json.load(open('words_final.json')); dur = round(words[-1]['e'] + 4.3, 2)
plan = dict(
    face='work/face_final.mov', words='words_final.json', duration=dur, output='out/carl_lewis_master.mp4',
    emph=['carl', 'lewis', 'lewis.', 'greatest', 'history.', 'package', 'gold', 'medals', 'marketing', 'tupac', 'music', 'close.', 'cowboys,', 'cowboys',
          'valuable', 'franchise', 'world.', 'google', 'football.', 'bulls', 'jordan', 'basketball.', 'huge', 'million', 'dollar', 'lifetime', 'bread'],
    shots=shots,
    stats=[
        dict(t=89.4, dur=3.2, value='9.86', label='100 M WORLD RECORD', sub='Tokyo World Championships · Aug 25, 1991'),
        dict(t=104.4, dur=3.0, value='4 GOLDS', label='LA 1984 OLYMPICS', sub='100 m · 200 m · long jump · 4×100 m'),
    ],
    credits=[
        dict(t0=0.0, t1=3.4, text='Photo: Joe Kennedy / LA Times · CC BY 4.0') if HOOK else dict(t0=0.0, t1=3.4, text='Brut · via Dailymotion'),
        dict(t0=3.4, t1=7.7, text='Brut · via Dailymotion'),
        dict(t0=7.7, t1=15.2, text='Tokyo 1991 broadcast · via Dailymotion'),
        dict(t0=15.2, t1=19.7, text='Brut · via Dailymotion'),
        dict(t0=36.2, t1=42.2, text='Brut · via Dailymotion'),
        dict(t0=42.2, t1=45.6, text='NBC Palm Springs · via Dailymotion'),
        dict(t0=45.6, t1=48.1, text='Brut · via Dailymotion'),
        dict(t0=48.1, t1=51.6, text='The Star · via Dailymotion'),
        dict(t0=51.6, t1=56.8, text='Brut · via Dailymotion'),
        dict(t0=56.8, t1=60.4, text='The Star · via Dailymotion'),
        dict(t0=60.4, t1=64.0, text='Brut · via Dailymotion'),
        dict(t0=64.0, t1=75.8, text='Tokyo 1991 broadcast · via Dailymotion'),
        dict(t0=75.8, t1=76.8, text='NBC Palm Springs · via Dailymotion'),
        dict(t0=79.9, t1=83.9, text='Photo: SSG Charles Brock, U.S. Army · public domain'),
        dict(t0=83.9, t1=85.1, text='Brut · via Dailymotion'),
        dict(t0=85.1, t1=92.8, text='Tokyo 1991 broadcast · via Dailymotion'),
        dict(t0=99.5, t1=102.3, text='Brut · via Dailymotion'),
        dict(t0=102.3, t1=104.0, text='Tokyo 1991 broadcast · via Dailymotion'),
        dict(t0=104.0, t1=107.6, text='Photo: Joe Kennedy / LA Times · CC BY 4.0' if os.path.exists(I + 'trials84.jpg') else 'Brut · via Dailymotion'),
        dict(t0=107.6, t1=110.6, text='Brut · via Dailymotion'),
        dict(t0=114.5, t1=120.6, text='Photo: EvanTech10 · CC BY-SA 4.0'),
        dict(t0=141.6, t1=146.1, text='Photo: United Press International · public domain'),
        dict(t0=150.5, t1=155.0, text='Brut · via Dailymotion'),
        dict(t0=155.0, t1=159.3, text='Tokyo 1991 broadcast · via Dailymotion'),
        dict(t0=159.3, t1=162.5, text='Brut · via Dailymotion'),
        dict(t0=162.5, t1=165.6, text='Photo: David Shankbone · CC BY 3.0' if os.path.exists(I + 'shankbone.jpg') else 'Brut · via Dailymotion'),
        dict(t0=168.2, t1=dur, text='Brut · via Dailymotion'),
    ],
    poll=dict(t=168.4, question='GREATEST EVER?|LEWIS OR BOLT?', options=['LEWIS', 'BOLT']),
)
json.dump(plan, open('plan.json', 'w'), indent=1); print('duration', dur, 'shots', len(shots), 'hook photo', bool(HOOK))
