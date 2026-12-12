"""Write plan.json for editor/future.py (bottom-half B-roll, full-screen takeovers, stats, credits, poll).
usage: python3 make_plan.py"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NT = '../new-talk/br/'
TL = {p['i']: p for p in json.load(open('work/timeline.json'))}
END = TL[14]['t1'] + 3.0
F = dict  # shorthand
BER, P12, SEV, CEY, F24, FYI, TRN, GOW = (NT + 'vid_bolt_958_berlin.mp4', 'br/vid_p12_lyles_100m_paris.mp4', 'br/vid_seville_silesia_2026.mp4',
    'br/vid_ceylon_wch2025_100m_final.mp4', 'br/vid_f24_hitech_shoes.mp4', 'br/vid_fyi_nike_shoes_records.mp4', 'br/vid_puma_bolt_train_ad_clean.mp4',
    'br/vid_puma_bolt_gowild_vertical.mp4')
I24 = 'br/vid_i24_bolt_injury_london2017.mp4'
PTV, LDN = 'br/vid_ptv_thompson_silesia.mp4', NT + 'vid_bolt_london2012_963.mp4'
IMG = lambda n: NT + n
G0 = TL[10]['t0']   # ghost race scene t=0 (s09 start)
S = [
    # ---- hook ----
    F(t=0.0, src=IMG('img_bolt_lightning_pose_portrait.jpg'), full=True, focus=[.5, .3], trans='cut'),
    F(t=3.2, src=P12, ss=1.0, trans='scan', focus=[.5, .5]),
    F(t=9.0, src=P12, ss=88.8, trans='cut', focus=[.5, .5]),
    F(t=14.4, src=F24, ss=0.2, trans='pixel', focus=[.5, .6]),
    F(t=18.5, src=F24, ss=47.2, trans='cut', focus=[.55, .5]),
    F(t=21.0, src=GOW, ss=5.2, full=True, trans='holo'),
    F(t=24.6, src=F24, ss=52.2, trans='scan', focus=[.5, .6]),
    F(t=27.6, src=SEV, ss=123.5, trans='cut', focus=[.5, .5]),
    # ---- owner's 30-second-test bite ----
    F(t=TL[1]['t0'], src=F24, ss=110.0, trans='pixel', focus=[.5, .5]),
    # ---- what a super spike is ----
    F(t=TL[2]['t0'] + .2, src=F24, ss=50.5, trans='cut', focus=[.6, .5]),
    F(t=44.5, src=TRN, ss=4.0, trans='scan', focus=[.5, .6]),
    F(t=49.5, src=BER, ss=16.0, trans='cut', focus=[.5, .5]),
    F(t=56.2, src=F24, ss=56.2, trans='holo', focus=[.5, .5]),
    F(t=61.0, src=F24, ss=0.5, trans='cut', focus=[.5, .65]),
    F(t=66.4, src=F24, ss=109.0, trans='pixel', focus=[.5, .5]),
    F(t=70.4, src=CEY, ss=262.0, trans='cut', focus=[.5, .5]),
    # ---- Bolt's 9.58 (top: splits sim) ----
    F(t=TL[4]['t0'] - .1, src=BER, ss=14.0, trans='scan', focus=[.5, .5]),
    F(t=86.0, src=BER, ss=36.5, trans='cut', focus=[.45, .5]),
    F(t=90.0, src=LDN, ss=2.0, trans='pixel', focus=[.5, .5]),
    F(t=95.0, src=IMG('img_bolt_london2012_wide.jpg'), trans='cut', focus=[.5, .5]),
    F(t=100.0, src=BER, ss=21.0, trans='holo', focus=[.5, .5]),
    # ---- what the studies say (top: chart) ----
    F(t=TL[5]['t0'] - .1, src=GOW, ss=8.4, full=True, trans='scan'),
    F(t=107.6, src=SEV, ss=123.5, trans='cut', focus=[.5, .5]),
    F(t=113.0, src=P12, ss=0.5, trans='pixel', focus=[.5, .5]),
    F(t=119.0, src=CEY, ss=291.0, trans='cut', focus=[.5, .5]),
    F(t=125.0, src=SEV, ss=229.0, trans='holo', focus=[.5, .5]),
    F(t=131.0, src=F24, ss=51.0, trans='cut', focus=[.5, .5]),
    F(t=136.5, src=F24, ss=108.0, trans='scan', focus=[.5, .5]),
    # ---- the projection (top: number line) ----
    F(t=TL[6]['t0'] - .1, src=BER, ss=36.5, trans='cut', focus=[.45, .5]),
    F(t=148.0, src=IMG('img_bolt_beijing2008_prep.jpg'), trans='pixel', focus=[.5, .35]),
    F(t=154.0, src=IMG('img_bolt_beijing2008_finish.jpg'), trans='cut', focus=[.5, .4]),
    F(t=TL[7]['t0'] - .1, src=IMG('img_bolt_2012_brussels_portrait.jpg'), full=True, trans='holo', focus=[.5, .35]),
    F(t=164.8, src=TRN, ss=6.0, trans='scan', focus=[.5, .5]),
    F(t=169.5, src=F24, ss=47.2, trans='cut', focus=[.6, .5]),
    F(t=175.0, src=IMG('img_bolt_london2012_portrait.jpg'), trans='pixel', focus=[.5, .3]),
    F(t=181.4, src=GOW, ss=6.2, full=True, trans='scan'),
    F(t=185.0, src=IMG('img_bolt_2012_lausanne_finish.jpg'), trans='cut', focus=[.5, .35]),
    # ---- the other side (top: all-time board -> depth -> records) ----
    F(t=TL[8]['t0'] - .1, src=P12, ss=101.0, trans='holo', focus=[.5, .5]),
    F(t=196.0, src=PTV, ss=43.5, trans='cut', focus=[.5, .5]),
    F(t=201.5, src=P12, ss=152.0, trans='pixel', focus=[.45, .5]),
    F(t=207.0, src=SEV, ss=210.0, trans='cut', focus=[.5, .5]),
    F(t=213.0, src=CEY, ss=303.0, trans='scan', focus=[.5, .5]),
    F(t=219.0, src=SEV, ss=130.0, trans='cut', focus=[.5, .5]),
    F(t=225.0, src=CEY, ss=370.0, trans='holo', focus=[.5, .5]),
    # ---- owner's 300 m bite ----
    F(t=TL[9]['t0'], src=F24, ss=0.5, trans='cut', focus=[.5, .65]),
    # ---- the ghost race (full screen 3D) ----
    F(t=round(G0, 3), src='3d/ghost.mp4', ss=0.0, full=True, trans='scan', nograde=True),
    # ---- injuries (top: lower-leg model) ----
    F(t=TL[11]['t0'] - .1, src=F24, ss=0.2, trans='pixel', focus=[.5, .7]),
    F(t=274.0, src=TRN, ss=9.0, trans='cut', focus=[.5, .6]),
    F(t=279.0, src=F24, ss=109.0, trans='scan', focus=[.5, .6]),
    F(t=284.5, src=F24, ss=12.0, trans='cut', focus=[.5, .5]),
    F(t=290.0, src=F24, ss=36.0, trans='holo', focus=[.5, .5]),
    F(t=296.2, src=CEY, ss=345.0, trans='cut', focus=[.5, .5]),
    F(t=TL[13]['t0'] - .1, src=IMG('img_bolt_beijing2008_celebration.jpg'), trans='pixel', focus=[.5, .3]),
    F(t=300.4, src=I24, ss=22.4, trans='cut', focus=[.5, .5], crop=[0, 0, 1920, 860]),
    F(t=305.0, src=I24, ss=35.0, trans='cut', focus=[.5, .4], crop=[0, 0, 1920, 860]),
    F(t=310.0, src=TRN, ss=18.0, trans='scan', focus=[.5, .5]),
    # ---- ending ----
    F(t=TL[14]['t0'] - .1, src=SEV, ss=152.0, trans='holo', focus=[.5, .5]),
    F(t=321.0, src=IMG('img_bolt_2012_lausanne_finish.jpg'), full=True, trans='scan', focus=[.5, .4]),
    F(t=325.0, src=P12, ss=1.0, trans='pixel', focus=[.5, .5]),
    F(t=331.0, src=IMG('img_bolt_lightning_pose_portrait.jpg'), trans='cut', focus=[.5, .3]),
]
for s in S:
    s['t'] = round(s['t'], 2)
    if s['src'] == P12 and 'crop' not in s: s['crop'] = [0, 0, 1920, 1010]
assert all(S[i]['t'] < S[i + 1]['t'] for i in range(len(S) - 1)), [(a['t'], b['t']) for a, b in zip(S, S[1:]) if a['t'] >= b['t']]

CRED = {BER: 'VIDEO: BERLIN 2009 · SPORTS.FR', P12: 'VIDEO: PARIS 2024 · CLARO SPORTS / PÁGINA12', SEV: 'VIDEO: SILESIA DL 2026 · DIAMOND LEAGUE FEED',
        CEY: 'VIDEO: TOKYO 2025 WORLDS BROADCAST', F24: 'VIDEO: FRANCE 24', FYI: 'VIDEO: FYI NEWS', TRN: 'VIDEO: PUMA · TRAIN AD 2015',
        GOW: 'VIDEO: PUMA · GO WILD', PTV: 'VIDEO: PTV PHILIPPINES', I24: 'VIDEO: I24NEWS · LONDON 2017', LDN: 'VIDEO: LONDON 2012 OLYMPIC BROADCAST',
        IMG('img_bolt_lightning_pose_portrait.jpg'): 'PHOTO: BRUNEL UNIVERSITY · CC BY 2.0',
        IMG('img_bolt_2012_brussels_portrait.jpg'): 'PHOTO: ARIAN ZWEGERS · CC BY 2.0',
        IMG('img_bolt_beijing2008_finish.jpg'): 'PHOTO: BOB DENARO · CC BY 2.0',
        IMG('img_bolt_beijing2008_prep.jpg'): 'PHOTO: BRYAN ALLISON · CC BY-SA 2.0',
        IMG('img_bolt_london2012_portrait.jpg'): 'PHOTO: NICK WEBB · CC BY 2.0',
        IMG('img_bolt_london2012_wide.jpg'): 'PHOTO: TAB59 · CC BY-SA 2.0',
        IMG('img_bolt_london2012_roll.jpg'): 'PHOTO: WIKIMEDIA COMMONS · CC BY-SA',
        IMG('img_bolt_2012_lausanne_finish.jpg'): 'PHOTO: LUDOVIC PÉRON · CC BY-SA 3.0',
        IMG('img_bolt_beijing2008_celebration.jpg'): 'PHOTO: RICHARD GILES · CC BY-SA 2.0'}
if os.path.exists('credits_map.json'): CRED.update(json.load(open('credits_map.json')))
credits = []
for k, s in enumerate(S):
    t1 = S[k + 1]['t'] if k + 1 < len(S) else END
    if s['src'].startswith('3d/'): continue
    c = CRED.get(s['src'])
    if c:
        if credits and credits[-1]['text'] == c and abs(credits[-1]['t1'] - s['t']) < .01: credits[-1]['t1'] = round(t1, 2)
        else: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=c))

stats = [
    dict(t=73.4, dur=2.8, value='20 MM', label='MAX SOLE · SPRINT SPIKES', sub='WORLD ATHLETICS RULE · JULY 2020'),
    dict(t=TL[13]['t0'] + 5.3, dur=3.2, value='LONDON 2017', label='BOLT’S LAST RACE · 4×100M FINAL', sub='PULLED UP · HAMSTRING'),
]
emph = ['9.58', '9.42', '9.52', '9.51', '9.54', '9.75', '9.79', '9.5', '12.27', '41', '.146', '4.64', '.81', '20', '49', '19', 'five', 'hamstring',
        'hamstrings', 'bolt', "bolt's", 'puma', 'foam', 'carbon', 'prime', '12.09', '45.80', '2017', 'faster', 'weaker', 'hurt', 'hundredths', 'ghost']
plan = dict(face='work/top.mov', words='work/words_final.json', duration=round(END, 2), punches=[], emph=emph, shots=S, stats=stats, credits=credits,
            poll=dict(t=round(TL[14]['t0'] + 19.4, 2), question='PRIME BOLT IN SUPER SPIKES:|UNDER 9.50?', options=['YES', 'NO']),
            output='out/bolt_super_spikes_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(S), 'shots', len(credits), 'credits', 'dur', END)
