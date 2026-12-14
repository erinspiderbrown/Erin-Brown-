"""Write plan.json for editor/future.py: bottom-half B-roll, full-screen takeovers (AI illustrations, vertical footage,
vertical photos), stats (checked facts), credits, poll.  usage: python3 make_plan.py"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = json.load(open('work/timeline.json')); END = round(TL[-1]['t1'] + 3.2, 2)
C, D, AI = 'broll/commons/', 'broll/dm/', 'ai/'
REU, USC, TORCH, LA28EV = D + 'x9j7d38_1080p_coliseum_sofi.mp4', D + 'xbdkswa_1920p.mp4', D + 'xbjb9iq_1080p.mp4', D + 'x95l6vi_1080p_la28_event.mp4'
FTV, RTI, ARI, POP = D + 'x4jkg34_1080p.mp4', D + 'x82iqaz_1080p.mp4', D + 'x22ql0g_720p.mp4', D + 'x22sp1h_720p.mp4'
EUN, SOFI, SOFIV = D + 'x93wbba_1080p_sdf_fireworks.mp4', D + 'x87qqcc_1080p.mp4', D + 'x9pg3ik_1920p.mp4'
CR = {REU: [0, 48, 1920, 1032], FTV: [228, 16, 1490, 930], RTI: [240, 0, 1440, 870], ARI: [0, 0, 1280, 600], EUN: [0, 90, 1920, 990],
      SOFI: [0, 100, 1920, 980], TORCH: [0, 90, 1920, 990], LA28EV: [0, 48, 1920, 1032]}
F = dict
S = [
    F(t=0.0, src=AI + 'ai6_wide_night_stands.mp4', full=True, trans='cut'),
    F(t=8.0, src=REU, ss=106.0, trans='scan'),
    F(t=12.1, src=FTV, ss=0.0, trans='cut'),
    F(t=15.4, src=REU, ss=71.0, trans='pixel'),
    F(t=19.8, src=USC, ss=12.5, trans='cut', focus=[.5, .5]),
    F(t=23.0, src=REU, ss=112.0, trans='holo'),
    F(t=28.5, src=C + 'coliseum_nascar_vertical_2024.jpg', trans='cut', focus=[.5, .45]),
    F(t=32.6, src=C + 'coliseum_1932_bnf.jpg', trans='scan', focus=[.5, .55]),
    F(t=38.7, src=REU, ss=118.0, trans='cut'),
    F(t=44.9, src=C + 'coliseum_1984_opening_usteam.jpg', trans='pixel', focus=[.5, .5]),
    F(t=51.7, src=FTV, ss=0.5, trans='cut'),
    F(t=55.0, src=REU, ss=123.0, trans='holo'),
    F(t=60.5, src=REU, ss=96.0, trans='cut'),
    F(t=64.6, src=C + 'carl_lewis_1984_trials_lj.jpg', full=True, trans='scan', focus=[.5, .35]),
    F(t=67.4, src=FTV, ss=9.0, trans='cut'),
    F(t=75.0, src=RTI, ss=4.0, trans='pixel'),
    F(t=79.0, src=RTI, ss=0.0, trans='cut'),
    F(t=83.8, src=USC, ss=13.0, trans='holo', focus=[.5, .5]),
    F(t=90.0, src=REU, ss=72.5, trans='cut'),
    F(t=96.2, src=USC, ss=15.0, trans='scan', focus=[.5, .5]),
    F(t=103.1, src=REU, ss=95.5, trans='cut'),
    F(t=109.3, src=REU, ss=74.0, trans='pixel'),
    F(t=115.5, src=C + 'coliseum_nascar_vertical_2024.jpg', trans='cut', focus=[.5, .5]),
    F(t=122.7, src=REU, ss=108.0, trans='holo'),
    F(t=130.1, src=AI + 'ai2_deck_construction.mp4', full=True, trans='scan'),
    F(t=138.1, src=C + 'coliseum_aerial_2025.jpg', trans='cut', focus=[.5, .45]),
    F(t=146.7, src=FTV, ss=6.0, trans='pixel'),
    F(t=155.0, src=LA28EV, ss=0.5, trans='cut'),
    F(t=162.6, src=REU, ss=76.0, trans='holo'),
    F(t=168.7, src=USC, ss=13.5, trans='cut', focus=[.5, .5]),
    F(t=175.1, src=REU, ss=97.0, trans='scan'),
    F(t=182.0, src=AI + 'ai3_under_deck_warmup.mp4', full=True, trans='pixel'),
    F(t=190.0, src=USC, ss=133.0, trans='cut', focus=[.5, .45]),
    F(t=199.0, src=AI + 'ai4_100m_final_night.mp4', full=True, trans='holo'),
    F(t=207.0, src=TORCH, ss=4.0, trans='cut'),
    F(t=212.1, src=USC, ss=14.0, trans='scan', focus=[.5, .5]),
    F(t=218.3, src=USC, ss=132.0, full=True, trans='pixel'),
    F(t=225.5, src=SOFI, ss=8.0, trans='cut'),
    F(t=228.5, src=SOFIV, ss=10.0, full=True, trans='holo'),
    F(t=232.3, src=POP, ss=5.0, trans='scan'),
    F(t=244.6, src=ARI, ss=10.0, trans='cut'),
    F(t=251.9, src=EUN, ss=9.0, trans='pixel'),
    F(t=256.0, src=C + 'sdf_2024_athletics_a.jpg', trans='cut', focus=[.5, .5]),
    F(t=264.0, src=REU, ss=77.0, trans='holo'),
    F(t=272.0, src=ARI, ss=18.0, trans='cut'),
    F(t=276.2, src=LA28EV, ss=2.0, trans='scan'),
    F(t=282.6, src=USC, ss=136.0, trans='cut', focus=[.5, .5]),
    F(t=288.8, src=FTV, ss=0.2, trans='pixel'),
    F(t=294.9, src=AI + 'ai5_peristyle_dusk.mp4', full=True, trans='holo'),
    F(t=301.9, src=AI + 'ai6_wide_night_stands.mp4', full=True, trans='scan'),
    F(t=307.9, src=REU, ss=110.0, trans='cut'),
]
for s in S:
    if s['src'] in CR and 'crop' not in s: s['crop'] = CR[s['src']]
assert all(S[i]['t'] < S[i + 1]['t'] for i in range(len(S) - 1))
ILL = 'ILLUSTRATION · AI-GENERATED · NOT REAL FOOTAGE'
CRED = {REU: 'VIDEO: REUTERS VIA THE MANILA TIMES', USC: 'VIDEO: NEW YORK POST', TORCH: 'VIDEO: MARCA', LA28EV: 'VIDEO: REUTERS · LA28 EVENT 2024',
        FTV: 'VIDEO: 1984 OLYMPIC ARCHIVE · FRANCE TV SPORT', RTI: 'VIDEO: 1984 ARCHIVE · RTI SPORT', ARI: 'PHOTOS: GLASGOW 2014 · ARIRANG NEWS',
        POP: 'VIDEO: HAMPDEN PARK 2014 · POPNSPORT', EUN: 'VIDEO: STADE DE FRANCE · EURONEWS', SOFI: 'VIDEO: SOFI STADIUM · THEPOSTGAME',
        SOFIV: 'VIDEO: SOFI STADIUM · EXPLORE TRAVEL'}
man = {it['file']: it for it in json.load(open('broll/manifest.json'))['items']}
def pcred(src):
    it = man.get(src.replace('broll/', '')); 
    if not it: return None
    a = it.get('author', '').split('.')[0].split(',')[0][:28].upper(); return f"PHOTO: {a} · {it.get('license', '').upper()}"
credits = []
for k, s in enumerate(S):
    t1 = S[k + 1]['t'] if k + 1 < len(S) else END
    c = ILL if s['src'].startswith(AI) else CRED.get(s['src']) or pcred(s['src'])
    if c:
        if credits and credits[-1]['text'] == c and abs(credits[-1]['t1'] - s['t']) < .01: credits[-1]['t1'] = round(t1, 2)
        else: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=c))
stats = [
    F(t=8.6, dur=3.2, value='$100M', label='UP TO · FALSE FLOOR + TRACK', sub='PER LA28 CHAIRMAN CASEY WASSERMAN'),
    F(t=24.0, dur=3.0, value='1923', label='COLISEUM OPENS', sub='MEMORIAL TO WWI VETERANS'),
    F(t=52.6, dur=3.4, value='2:24:52', label='JOAN BENOIT · 1984', sub='FIRST WOMEN’S OLYMPIC MARATHON'),
    F(t=67.5, dur=2.4, value='9.99', label='CARL LEWIS · 100 M', sub='GOLD · LA 1984'),
    F(t=70.1, dur=2.0, value='19.80', label='CARL LEWIS · 200 M', sub='GOLD · OLYMPIC RECORD'),
    F(t=72.2, dur=2.8, value='8.54 M', label='CARL LEWIS · LONG JUMP', sub='GOLD · LA 1984'),
    F(t=75.3, dur=3.6, value='37.83', label='USA 4×100 · LEWIS ANCHOR', sub='GOLD · WORLD RECORD'),
    F(t=91.0, dur=3.0, value='−11 FT', label='1993 RENOVATION', sub='FIELD LOWERED · TRACK REMOVED'),
    F(t=97.0, dur=3.4, value='14 ROWS', label='ADDED BY THE SIDELINES', sub='≈8,000 SEATS'),
    F(t=117.5, dur=3.4, value='JULY 27, 1984', label='NATIONAL HISTORIC LANDMARK', sub='LISTED THE DAY BEFORE THE GAMES OPENED'),
    F(t=207.4, dur=3.4, value='JULY 15', label='WOMEN’S 100M FINAL', sub='DAY 1 OF ATHLETICS · PRIMETIME'),
    F(t=213.6, dur=3.4, value='≈68,000', label='PROJECTED CAPACITY · LA28', sub='THE FLOOR COVERS THE FIRST 14 ROWS'),
    F(t=236.5, dur=3.4, value='≈2 M', label='HAMPDEN PARK · GLASGOW 2014', sub='TRACK RAISED ON STEEL · 8 ROWS REMOVED'),
    F(t=246.8, dur=3.4, value='37.58', label='JAMAICA 4×100 · BOLT ANCHOR', sub='COMMONWEALTH GAMES RECORD · IN THE RAIN'),
    F(t=258.0, dur=3.4, value='15 M', label='STADE DE FRANCE', sub='LOWER STAND SLIDES BACK FOR THE TRACK'),
    F(t=296.0, dur=3.4, value='3RD TIME', label='OLYMPICS AT THE COLISEUM', sub='1932 · 1984 · 2028'),
]
emph = ['coliseum', '11', '$100', 'million', 'olympics', '1923', '1932', 'tolan', 'didrikson', '1984', 'benoit', '2:24:52', 'carl', 'lewis', '9.99',
        '19.80', '8.54', '37.83', '1993', '14', '8,000', 'landmark', 'steel', 'stilts', 'deck', 'turf', 'wasserman', '10', 'days', 'warm-up', 'call',
        'room', 'platform', 'prime', '68,000', 'usc', 'sofi', '2014', 'bolt', '37.58', '15', 'fast', 'waste', 'cheaper']
plan = dict(face='work/top.mov', words='work/words_final.json', duration=END, punches=[], emph=emph, shots=S, stats=stats, credits=credits,
            poll=dict(t=309.0, question='$100M TEMPORARY TRACK:|WORTH IT?', options=['WORTH IT', 'NAH']),
            output='out/la28_coliseum_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(S), 'shots', len(credits), 'credits', 'dur', END)
