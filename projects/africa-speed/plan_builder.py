"""Africa / sprint-genetics video (Dec 2026): FUTURE plan on the A-roll from build_aroll.py (times = A-roll seconds).
B-roll: 7News SASI report (1280x720, split only), ACM Gout Gout 200 m record footage (1080p), AFP Jamaica (720p, split),
holo3d research renders (native 1080x1920, full-screen), comment cards (native 1080x960).  python3 plan_builder.py"""
import json
R = 'broll/r3d/'; DM = 'broll/dm/'
NEWS = 'raw/files/Video Dec 12 2026, 8 38 52 AM.mp4'
ACM, AFP, LEP, TT = DM + 'x9agycy.mp4', DM + 'x5rptyl.mp4', DM + 'x9bgf0q.mp4', 'broll/tt/7495817363477007659.mp4'
ASH, OJI = 'broll/sci/x38wuit.mp4', 'broll/sci/x4ok94t.mp4'
def N(t, ss, tr='cut', fx=.5): return dict(t=t, src=NEWS, ss=ss, crop=[0, 30, 1280, 690], focus=[fx, .45], trans=tr)
def G(t, ss, tr='cut', fx=.5): return dict(t=t, src=ACM, ss=ss, crop=[0, 60, 1920, 960], focus=[fx, .45], trans=tr)
def J(t, ss, tr='cut', fx=.5): return dict(t=t, src=AFP, ss=ss, focus=[fx, .45], trans=tr)
def F3(t, n, ss=0, tr='scan'): return dict(t=t, src=R + n + '.mp4', ss=ss, trans=tr, full=True)
shots = [
    # 7News open (top: anchor)
    N(0.0, 16.0, 'cut'), N(4.6, 24.0, 'pixel'), N(8.6, 36.5, 'cut'),
    # his take, part 1
    G(12.6, 4.0, 'holo', .45), N(17.0, 52.0, 'cut'), N(21.2, 0.5, 'pixel', .62), N(25.4, 16.0, 'cut'),
    N(29.2, 44.0, 'holo'), N(33.0, 64.0, 'cut'), F3(40.6, 'helix_actn3', 3.0, 'scan'),
    # 7News on SASI
    N(43.15, 48.0, 'pixel'), N(47.4, 28.0, 'cut'), N(51.6, 76.0, 'holo'), N(56.0, 84.0, 'cut'), N(60.0, 68.0, 'pixel'),
    N(64.3, 96.0, 'cut'), G(69.0, 27.0, 'holo', .55), G(73.0, 39.0, 'cut', .45), G(76.6, 9.0, 'pixel'),
    # his take, part 2 ("proven science")
    G(79.35, 12.0, 'cut'), F3(85.7, 'twitch_ama', 0, 'scan'), G(90.2, 18.0, 'pixel', .4), G(92.8, 30.0, 'cut', .6),
    # science breakdown (ElevenLabs narration, all full-screen 3D)
    F3(95.3, 'paper_ama', 0, 'holo'), F3(108.9, 'twitch_ama', 2.0, 'scan'), F3(118.0, 'quote_ama', 1.0, 'pixel'),
    F3(125.19, 'helix_actn3', 0, 'holo'), F3(133.9, 'pop_actn3', 0, 'scan'),
    F3(149.1, 'paper_galnt', 0, 'pixel'), F3(152.1, 'helix_galnt', 2.0, 'cut'), F3(153.3, 'pop_galnt', 0, 'scan'),
    F3(158.4, 'paper_galnt', 7.6, 'holo'),
    # Veuer / Epstein (top: Veuer), Jamaica training underneath
    J(177.11, 0.5, 'scan'), J(182.0, 72.0, 'cut'), J(186.8, 20.0, 'pixel'), J(191.5, 112.0, 'cut'), J(196.5, 66.0, 'holo'),
    J(201.5, 8.0, 'cut'), J(205.0, 128.0, 'pixel'),
    # his take, part 3 (controversy / racism)
    N(208.76, 64.0, 'cut'), N(213.0, 92.0, 'holo'), G(216.6, 33.0, 'cut', .55),
    G(220.73, 6.0, 'pixel'), G(224.5, 21.0, 'cut'), dict(t=227.6, src=TT, ss=72.0, crop=[0, 0, 1080, 960], trans='holo'),
    G(230.2, 36.0, 'cut', .45), N(234.0, 100.0, 'pixel'),
    # his 2025 comment-reading TikTok (top: him), cards underneath while he reads them
    dict(t=237.78, src=TT, ss=85.0, crop=[0, 0, 1080, 960], trans='scan'), G(246.4, 10.0, 'cut'), G(251.6, 39.0, 'pixel', .45),
    dict(t=257.58, src='broll/cards/comments_shatter_full.mp4', ss=0, trans='holo', nograde=True, full=True), G(272.8, 47.0, 'cut', .45),
    G(277.6, 57.0, 'pixel', .45), N(282.6, 80.0, 'cut'), N(286.2, 92.0, 'holo'),
    # the record run (top: ACM race), payoff + poll
    G(289.41, 40.0, 'scan', .45), G(295.0, 51.0, 'cut', .45), N(301.61, 44.0, 'pixel'), N(304.3, 20.0, 'cut'),
]
words = json.load(open('words_final.json'))
segs = {s['name']: s for s in json.load(open('work/segs.json'))}
# times above were written for the first A-roll; the AI 'both sides' section (161.6-177.11) is now two scientists, so later beats shift
SHIFT = round(segs['ve']['t0'] - 177.11, 3)
def sh(t): return round(t + SHIFT, 3) if t >= 177.0 else t
for x in shots: x['t'] = sh(x['t'])
sa, so1 = segs['sa'], segs['so1']
shots += [dict(t=sa['t0'], src=ASH, ss=27.2, trans='pixel'),                                   # WIRED/SI lab footage (treadmill, VO2 test)
          dict(t=round(sa['t0'] + 3.8, 3), src=R + 'paper_caveat_split.mp4', ss=0, trans='holo', nograde=True),
          dict(t=so1['t0'], src=OJI, ss=131.0, crop=[0, 0, 1920, 820], trans='scan')]      # Kenyan runners, crop above the burned-in caption
shots.sort(key=lambda x: x['t'])
dur = segs['tail']['t1']
NEWS_C, ACM_C, AFP_C = '7NEWS Adelaide · via Dailymotion', 'Footage: ACM / AAP · via Dailymotion', 'AFP · via Dailymotion'
credits = []
for i, s in enumerate(shots):
    t1 = shots[i + 1]['t'] if i + 1 < len(shots) else dur
    src = s['src']
    txt = NEWS_C if src == NEWS else ACM_C if src == ACM else AFP_C if src == AFP else '@erinspiderbrown · TikTok 2025' if src == TT else 'WIRED / Sports Illustrated · via Dailymotion' if src == ASH else 'USA TODAY Sports · via Dailymotion' if src == OJI else None
    if txt: credits.append(dict(t0=s['t'], t1=t1, text=txt))
credits.append(dict(t0=segs['ve']['t0'], t1=segs['ve']['t1'], text='Top: Veuer · via Dailymotion'))
# WIRED/SI is credited while its footage fills both halves (sa.t0 to +3.8 s); a 'Top:' credit would sit on the caveat cards
plan = dict(
    face='work/face_final.mov', words='words_final.json', duration=dur, output='out/africa_speed_master.mp4',
    emph=['australia', 'african', 'africans', 'genetically', 'superior', 'superior.', 'science.', 'speed,', 'gout', 'racism,', 'racist',
          'twenty-three', 'fast-twitch', 'thirty', 'forty', 'eighteen', 'one', 'thirty-eight', 'fourteen', 'puzzle.', 'genome.', 'training.', 'environment.', 'genes.', 'jamaica,', 'epstein,',
          'sprinting.', 'comments', 'human.', 'guarantee.', 'country.', 'untapped', 'talent.'],
    shots=shots,
    stats=[
        dict(t=73.4, dur=3.4, value='20.02', label='GOUT GOUT · 200 M', sub='Australian record · Ostrava, 24 June 2025'),
        dict(t=round(sa['t0'] + .3, 3), dur=3.4, value='DR. EUAN ASHLEY', label='STANFORD · MEDICINE & GENETICS', sub='The Elite Study'),
        dict(t=round(so1['t0'] + .3, 3), dur=3.6, value='DR. ROBERT OJIAMBO', label='PHYSIOLOGY · MOI UNIVERSITY', sub='Eldoret, Kenya'),
        dict(t=sh(295.3), dur=3.6, value='20.04', label='AGE 16 · ALL SCHOOLS, BRISBANE', sub="broke Peter Norman's 20.06 from 1968 · Dec 2024"),
    ],
    credits=credits,
    poll=dict(t=sh(302.0), question='WHAT MAKES ELITE SPRINTERS?|GENES OR ENVIRONMENT?', options=['GENES', 'ENVIRONMENT']),
)
json.dump(plan, open('plan.json', 'w'), indent=1); print('duration', dur, 'shots', len(shots))
