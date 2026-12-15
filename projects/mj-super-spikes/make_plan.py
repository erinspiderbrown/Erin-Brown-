"""Write plan.json for editor/future.py: bottom-half B-roll (SD race footage stays in the split, fit-to-slot only), full-screen
takeovers on sharp vertical photos only, credits, one stat, end poll.
usage: python3 make_plan.py"""
import json, os, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = {p['lab']: p for p in json.load(open('work/timeline.json'))}
W = json.load(open('work/words_final.json'))
def at(word, after):
    return next(x['s'] for x in W if x['s'] >= after and word.lower() in x['w'].lower())
END = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'work/audio_final.wav'], capture_output=True, text=True).stdout)
F = dict
B = 'broll/'
A2, A4, LY, BJ, F24, F21, TK, KP, SL = (B + f for f in ('vid_mj_200m_atlanta1996_final_1932.mp4', 'vid_mj_400m_atlanta1996_final_4349.mp4',
    'vid_lyles_200m_eugene2022_final_1931_clockflip.mp4', 'vid_bolt_beijing2008_100_200_relay.mp4', 'vid_supershoes_news_france24.mp4',
    'vid_supershoes_tokyo2021_news_photos.mp4', 'vid_400m_final_tokyo2025_kebinatshipi.mp4', 'vid_kebinatshipi_400m_tokyo2025_photos.mp4',
    'vid_mj_photo_slideshow_vertical.mp4'))
IMG = lambda n: B + 'img_' + n + '.jpg'
RC, BBR, WVN = IMG('mj_laureus2024_redcarpet'), IMG('bolt_brussels2013_vertical'), IMG('vanniekerk_brussels2015_vertical')
T = lambda lab: TL[lab]['t0']
S = [
    # ---- hook (1a–1b) ----
    F(t=0.0, src=RC, full=True, focus=[.5, .25], trans='cut'),
    F(t=3.4, src=A2, ss=4.0, trans='scan', focus=[.4, .5]),
    F(t=at('Bolt', 0) - .2, src=BJ, ss=52.3, trans='cut', focus=[.5, .5]),
    F(t=at('under', 0) - .4, src=A4, ss=45.5, trans='pixel', focus=[.45, .5]),
    F(t=T('1b') - .1, src=F24, ss=56.0, trans='holo', focus=[.5, .5], crop=[0, 0, 1150, 720]),
    # ---- the record (1c–1d; top: record 3D) ----
    F(t=T('1c') - .1, src=A2, ss=53.0, trans='scan', focus=[.45, .5]),
    F(t=20.6, src=A2, ss=60.0, trans='cut', focus=[.6, .5]),
    F(t=23.6, src=F24, ss=52.0, trans='pixel', focus=[.5, .5], crop=[0, 0, 1150, 720]),
    F(t=26.4, src=LY, ss=23.0, trans='cut', focus=[.45, .5]),
    F(t=at('flipped', 29) - 1.0, src=LY, ss=47.0, trans='holo', focus=[.1, .5]),
    F(t=at('flipped', 29) + 1.1, src=LY, ss=64.5, trans='cut', focus=[.5, .4]),
    F(t=at('BBC', 29) - 1.2, src=IMG('mj_laureus2024_portrait2'), trans='cut', focus=[.5, .2]),
    # ---- how he ran, the 200 WR twice (2a–2d; top: Barcelona photo, then wr200 3D) ----
    F(t=T('2a') - .1, src=A2, ss=44.0, trans='scan', focus=[.4, .5]),
    F(t=44.6, src=A2, ss=53.0, trans='cut', focus=[.45, .5]),
    F(t=48.6, src=A4, ss=40.0, trans='pixel', focus=[.5, .5]),
    F(t=51.2, src=A4, ss=54.0, trans='cut', focus=[.5, .5]),
    F(t=T('2b') - .1, src=A2, ss=24.0, trans='holo', focus=[.4, .45]),
    F(t=59.0, src=A2, ss=42.0, trans='cut', focus=[.45, .5]),
    F(t=63.0, src=A2, ss=57.5, trans='scan', focus=[.5, .5]),
    F(t=T('2c') - .1, src=A2, ss=62.0, trans='cut', focus=[.6, .5]),
    F(t=70.6, src=A2, ss=64.0, trans='pixel', focus=[.5, .4]),
    F(t=T('2c2') - .1, src=A2, ss=76.0, trans='cut', focus=[.5, .5]),
    F(t=T('2d') - .1, src=A2, ss=0.0, trans='holo', focus=[.5, .6]),
    F(t=at('hamstring', 79) - .4, src=A2, ss=86.0, trans='cut', focus=[.5, .35]),
    # ---- Seville 43.18 (3a–3b; top: seville 3D). No 1999 footage: Atlanta 400 (credited ATLANTA 1996) ----
    F(t=T('3a') - .1, src=A4, ss=29.5, trans='scan', focus=[.5, .5]),
    F(t=91.6, src=A4, ss=40.0, trans='cut', focus=[.5, .5]),
    F(t=T('3b') - .1, src=A4, ss=54.0, trans='pixel', focus=[.5, .5]),
    F(t=at('thirty-one', 96) - .3 if any('thirty-one' in x['w'].lower() for x in W) else 101.0, src=A4, ss=2.0, trans='cut', focus=[.5, .35]),
    # ---- perspective (4a–4c; top: span 3D) ----
    F(t=T('4a') - .1, src=A2, ss=62.0, trans='holo', focus=[.6, .5]),
    F(t=at('Bolt', 106) - .3, src=BJ, ss=67.5, trans='cut', focus=[.5, .5]),
    F(t=T('4b') - .1, src=A4, ss=55.0, trans='scan', focus=[.5, .5]),
    F(t=at('43.49', 120) + .9, src=A4, ss=64.0, trans='cut', focus=[.5, .5]),
    F(t=at('2000', 125) - .3, src=A4, ss=66.0, trans='pixel', focus=[.5, .4]),
    F(t=T('4c') - .1, src=SL, ss=2.0, trans='cut', focus=[.5, .3]),
    F(t=139.0, src=F24, ss=52.0, trans='holo', focus=[.5, .5], crop=[0, 0, 1150, 720]),
    F(t=141.8, src=F24, ss=40.5, trans='cut', focus=[.5, .5], crop=[0, 0, 1150, 720]),
    # ---- the spikes (5a–5c; top: Kebinatshipi photo, then studies 3D) ----
    F(t=T('5a') - .1, src=F24, ss=12.0, trans='scan', focus=[.5, .5], crop=[0, 0, 1150, 720]),
    F(t=148.6, src=F24, ss=36.0, trans='cut', focus=[.5, .5], crop=[0, 0, 1150, 720]),
    F(t=at('foam', 150) - .3, src=F24, ss=56.0, trans='pixel', focus=[.5, .5], crop=[0, 0, 1150, 720]),
    F(t=155.0, src=F24, ss=104.0, trans='cut', focus=[.5, .5], crop=[0, 0, 1150, 720]),
    F(t=T('5b') - .1, src=TK, ss=72.0, trans='holo', focus=[.5, .5], crop=[0, 120, 1000, 600]),
    F(t=162.4, src=TK, ss=96.0, trans='cut', focus=[.5, .5], crop=[0, 120, 1000, 600]),
    F(t=T('5c') - .1, src=LY, ss=13.0, trans='scan', focus=[.45, .5]),
    F(t=171.0, src=LY, ss=23.5, trans='cut', focus=[.45, .5]),
    # ---- our math, 200 (6a–6c; top: proj200 3D) ----
    F(t=T('6a') - .1, src=A2, ss=44.0, trans='pixel', focus=[.4, .5]),
    F(t=at('Lyles', 175) - .3, src=IMG('lyles_oregon2022'), trans='cut', focus=[.5, .3]),
    F(t=T('6b') - .1, src=A2, ss=53.0, trans='holo', focus=[.45, .5]),
    F(t=at('Bolt', 184) - .3, src=IMG('bolt_2011'), trans='cut', focus=[.5, .35]),
    F(t=T('6c') - .1, src=A2, ss=86.0, trans='scan', focus=[.5, .35]),
    F(t=197.0, src=A2, ss=46.0, trans='cut', focus=[.4, .5]),
    F(t=201.4, src=F24, ss=57.0, trans='pixel', focus=[.5, .5], crop=[0, 0, 1150, 720]),
    F(t=204.8, src=A2, ss=65.0, trans='cut', focus=[.5, .4]),
    # ---- the 400 surprise (7a–7c; top: studies400, then list400 3D) ----
    F(t=T('7a') - .1, src=A4, ss=40.0, trans='holo', focus=[.5, .5]),
    F(t=212.6, src=TK, ss=97.0, trans='cut', focus=[.5, .5], crop=[0, 120, 1000, 600]),
    F(t=T('7a2') - .1, src=LY, ss=24.0, trans='scan', focus=[.45, .5]),
    F(t=at('women', 216) - .3, src=F21, ss=26.0, trans='cut', crop=[420, 0, 860, 600]),
    F(t=at('400', 222) - .3, src=TK, ss=100.0, trans='pixel', focus=[.5, .5], crop=[0, 120, 1000, 600]),
    F(t=T('7b') - .1, src=TK, ss=56.5, trans='cut', focus=[.5, .5], crop=[0, 120, 1000, 600]),
    F(t=230.6, src=TK, ss=74.0, trans='holo', focus=[.5, .5], crop=[0, 120, 1000, 600]),
    F(t=234.6, src=A4, ss=55.0, trans='cut', focus=[.5, .5]),
    F(t=T('7c') - .1, src=TK, ss=104.0, trans='scan', focus=[.5, .5], crop=[0, 120, 1000, 600]),
    F(t=at('43.39', 239) - .3, src=KP, ss=41.0, trans='cut', focus=[.5, .4]),
    F(t=at('tenths', 239) - .3, src=A2, ss=0.5, trans='pixel', focus=[.5, .6]),
    # ---- van Niekerk (8a): full-screen photo ----
    F(t=at('Wayde', 252) - .3, src=WVN, full=True, focus=[.5, .3], trans='holo'),
    F(t=258.6, src=A4, ss=63.0, trans='cut', focus=[.5, .5]),
    # ---- our math, 400 (8b–8c; top: proj400 3D) ----
    F(t=T('8b') - .1, src=A4, ss=35.5, trans='scan', focus=[.5, .5]),
    F(t=264.6, src=A4, ss=45.5, trans='cut', focus=[.5, .5]),
    F(t=268.2, src=A4, ss=60.0, trans='pixel', focus=[.5, .5]),
    F(t=T('8c') - .1, src=TK, ss=96.0, trans='cut', focus=[.5, .5], crop=[0, 120, 1000, 600]),
    F(t=277.0, src=TK, ss=110.0, trans='holo', focus=[.5, .5], crop=[0, 120, 1000, 600]),
    F(t=280.6, src=A4, ss=66.0, trans='cut', focus=[.5, .4]),
    # ---- the old heads (9a–9c) ----
    F(t=T('9a') - .1, src=A2, ss=88.0, trans='scan', focus=[.5, .35]),
    F(t=at('Bolt', 284) - .3, src=BBR, full=True, focus=[.5, .25], trans='pixel'),
    F(t=at('Michael', 290) - .3, src=A4, ss=100.0, trans='cut', focus=[.5, .4]),
    F(t=296.4, src=A2, ss=101.0, trans='holo', focus=[.5, .4]),
    F(t=T('9b') - .1, src=A4, ss=55.0, trans='scan', focus=[.5, .5]),
    F(t=304.6, src=TK, ss=105.0, trans='cut', focus=[.5, .5], crop=[0, 120, 1000, 600]),
    F(t=T('9c') - .1, src=A2, ss=53.0, trans='pixel', focus=[.45, .5]),
    F(t=313.6, src=BJ, ss=67.5, trans='cut', focus=[.5, .5]),
    F(t=at('400', 309) - .4, src=A4, ss=58.0, trans='holo', focus=[.5, .5]),
    # ---- ending + poll ----
    F(t=T('10') - .1, src=RC, full=True, focus=[.5, .25], trans='scan'),
    F(t=at('43', 324) - 1.4, src=A4, ss=66.0, trans='cut', focus=[.5, .4]),
]
for s in S: s['t'] = round(s['t'], 2)
assert all(S[i]['t'] < S[i + 1]['t'] for i in range(len(S) - 1)), [(a['t'], b['t']) for a, b in zip(S, S[1:]) if a['t'] >= b['t']]

CRED = {A2: 'VIDEO: ATLANTA 1996 · OLYMPICS', A4: 'VIDEO: ATLANTA 1996 · OLYMPICS', LY: 'VIDEO: WORLDS 2022 · beIN SPORTS',
        BJ: 'VIDEO: BEIJING 2008 · OLYMPICS', F24: 'VIDEO: FRANCE 24', F21: 'VIDEO: FRANCE 24', TK: 'VIDEO: WORLDS 2025 TOKYO',
        KP: 'VIDEO: AFRICANEWS', SL: 'PHOTO: BARCELONA 1992',
        RC: 'PHOTO: BARCEX · CC BY-SA 4.0', IMG('mj_laureus2024_portrait2'): 'PHOTO: BARCEX · CC BY-SA 4.0',
        IMG('lyles_oregon2022'): 'PHOTO: ERIK VAN LEEUWEN · GFDL', IMG('bolt_2011'): 'PHOTO: STEPHANE KEMPINAIRE · CC BY 3.0',
        BBR: 'PHOTO: ARIAN ZWEGERS · CC BY 2.0', WVN: 'PHOTO: ARIAN ZWEGERS · CC BY 2.0'}
credits = []
for k, s in enumerate(S):
    t1 = S[k + 1]['t'] if k + 1 < len(S) else END
    c = CRED[s['src']]
    if credits and credits[-1]['text'] == c and abs(credits[-1]['t1'] - s['t']) < .01: credits[-1]['t1'] = round(t1, 2)
    else: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=c))

stats = [dict(t=round(at('Michael', 290) + .6, 2), dur=3.4, value='200 + 400', label='SAME OLYMPICS · ATLANTA 1996', sub='THE ONLY MAN EVER')]
emph = ['19.32', '19.31', '19.66', '9.20', '43.18', '43.29', '43.49', '30.85', '19.30', '19.22', '19.14', '19.19', '43.03', '43.38', '43.39', '42.9',
        '11.52', '21.22', 'bolt', "bolt's", 'lyles', 'reynolds', 'niekerk', 'hamstring', 'gold', 'record', 'thirty-one', 'twelve', 'nobody',
        'math', 'prime', 'faster', 'percent', 'hundredth.', 'hundredths.', 'forty-three']
plan = dict(face='work/top.mov', words='work/words_final.json', duration=round(END, 2), punches=[], emph=emph, shots=S, stats=stats, credits=credits,
            poll=dict(t=round(at('43', 324) - .3, 2), question='PRIME MJ IN SUPER SPIKES:|UNDER 43?', options=['YES', 'NO']),
            output='out/mj_super_spikes_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(S), 'shots', len(credits), 'credits', 'dur', END)
