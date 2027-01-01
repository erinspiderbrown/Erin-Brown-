"""Write plan.json for editor/future.py: bottom-half B-roll (720p footage stays in the split, fit-to-slot only, never upscaled
beforehand), full-screen takeovers on sharp vertical/square photos only, credits, end poll.
usage: python3 make_plan.py"""
import json, os, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = {p['lab']: p for p in json.load(open('work/timeline.json'))}
T = lambda lab: TL[lab]['t0']
W = json.load(open('work/words_final.json'))
def at(word, after):
    return next(x['s'] for x in W if x['s'] >= after and word.lower() in (x['w'] or '').lower())
END = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'work/audio_final.wav'], capture_output=True, text=True).stdout)
F = dict
B = 'broll/'
V = lambda n: B + 'vid_' + n + '.mp4'
IMG = lambda n: B + 'img_' + n + '.jpg'
N, DN, BC, SE = V('flojo_nbc_olympic_moment'), V('flojo_1998_death_news'), V('flojo_brut_clean_1080x960'), V('flojo_serena_catsuit_tribute')
T1, T2, EU, JK = V('100m_women_final_tokyo2025'), V('200m_women_final_tokyo2025'), V('thompsonherah_eugene2021_1054_euronews'), V('shericka_jackson_eugene2022_200m')
MB, RI, FP, F4 = V('jeffersonwooden_bednarek_budapest2026_vertical'), V('richardson_budapest2023_100m_gold'), V('fraserpryce_eugene2022_100m'), V('supershoes_france24_2024')
GT = V('gabbythomas_time_how_she_won')
CROP = {N: [60, 125, 900, 340], DN: [260, 150, 800, 400], T1: [0, 60, 1280, 600], T2: [0, 60, 1280, 600], F4: [0, 0, 1150, 640],
        MB: [0, 620, 1080, 920], SE: [660, 0, 600, 430]}
DNP = [360, 20, 560, 530]          # death-news package: the framed portrait (hand on chin) and funeral stills
STAD, PARIS, JACK, MJW, ALF = (IMG('seoul_olympicstadium_opening1984'), IMG('paris2024_100m_women_vertical'), IMG('shericka_jackson_lausanne_vertical'),
                               IMG('jeffersonwooden_zurich2026_vertical2'), IMG('alfred_zurich2026_100m_win2'))
def sh(t, src, ss=0, trans='cut', **k):
    d = F(t=t, src=src, ss=ss, trans=trans, **k)
    if src in CROP and 'crop' not in k and not k.get('full'): d['crop'] = CROP[src]
    return d
S = [
    # ---- hook (1a–1a2) ----
    sh(0.0, N, 12.0, 'cut'),
    sh(2.4, T1, 183.0),
    sh(T('1a2') - .1, N, 18.0, 'pixel'),
    sh(7.0, T1, 190.3),
    # ---- the records (1b; top: records 3D) ----
    sh(T('1b') - .1, DN, 37.0, 'holo'),
    sh(12.4, BC, 7.0),
    sh(15.0, DN, 63.0),
    # ---- the wind comments (1c) ----
    sh(T('1c') - .1, DN, 45.0, 'scan'),
    sh(21.0, N, 8.2),
    # ---- the show (2a) ----
    sh(T('2a') - .1, SE, 12.0, 'pixel'),
    sh(28.6, SE, 4.5, focus=[.5, .5], crop=[0, 0, 640, 430]),
    sh(at('nails', 30) - .9, DN, 19.5, crop=DNP),
    sh(at('wearin', 34) - 1.0, N, 24.0, 'holo'),
    # ---- 1984 silver, 1988 (2b) ----
    sh(T('2b') - .1, DN, 54.0, 'scan'),
    sh(41.4, N, 5.8),
    # ---- 10.96 -> 10.49 (2c; top: jump100 3D) ----
    sh(T('2c') - .1, N, 12.5, 'pixel'),
    sh(at('trials', 47) - .2, BC, 43.0),
    sh(T('2c2') - .1, FP, 7.0, 'holo', focus=[.5, .5]),
    sh(55.2, RI, 15.0, focus=[.5, .5]),
    # ---- Seoul (3a) ----
    sh(T('3a') - .1, N, 23.0, 'scan'),
    sh(62.2, DN, 60.0),
    sh(T('3a2') - .1, STAD, full=True, focus=[.5, .55], trans='holo'),
    # ---- 200 WR twice (3b) ----
    sh(T('3b') - .1, DN, 63.0, 'pixel'),
    sh(75.0, DN, 57.0),
    sh(78.0, N, 27.0),
    # ---- 21.96 -> 21.34, legal wind (3b2–3c; top: jump200 3D) ----
    sh(T('3b2') - .1, N, 9.0, 'scan'),
    sh(84.8, BC, 11.0),
    sh(T('3c') - .1, N, 14.0, 'holo'),
    sh(92.0, DN, 64.0),
    # ---- the wind gauge (4a–4c; top: wind 3D) ----
    sh(T('4a') - .1, N, 12.0, 'pixel'),
    sh(100.0, DN, 38.0),
    sh(T('4b') - .1, DN, 47.0, 'scan'),
    sh(108.0, BC, 12.5),
    sh(T('4c') - .1, DN, 50.0, 'holo'),
    sh(118.0, BC, 108.0),
    # ---- still the record; 10.61 in the final (4d) ----
    sh(T('4d') - .1, N, 10.0, 'pixel'),
    sh(125.7, DN, 43.0),
    sh(at('10.61', 126) - .3, N, 17.0, 'scan'),
    sh(131.6, N, 23.5),
    # ---- drug tests (5a–5b) ----
    sh(T('5a') - .1, DN, 19.5, 'holo', crop=DNP),
    sh(138.2, N, 5.8),
    sh(141.2, DN, 57.0, 'pixel'),
    sh(144.0, N, 27.0),
    sh(T('5b') - .1, N, 21.0, 'scan'),
    sh(150.0, DN, 60.0),
    sh(153.2, N, 8.2),
    # ---- 1998 (5c) ----
    sh(T('5c') - .1, DN, 24.0, 'holo', crop=DNP),
    sh(159.6, DN, 30.5, crop=DNP),
    # ---- today's spikes (6a) ----
    sh(T('6a') - .1, PARIS, full=True, focus=[.5, .5], trans='scan'),
    sh(at('carbon', 165) + .4, F4, 50.0, 'pixel'),
    # ---- 100 list (6b; top: list100 3D) ----
    sh(T('6b') - .1, EU, 2.5, 'holo', focus=[.45, .5]),
    sh(at('Elaine', 172) + 1.4, EU, 12.3, focus=[.45, .5]),
    sh(179.4, EU, 16.0, focus=[.5, .4]),
    # ---- 200 list (6c; top: list200 3D) ----
    sh(T('6c') - .1, JK, 172.0, 'scan', focus=[.45, .5]),
    sh(at('Melissa', 185) - .3, MB, 13.0),
    sh(at('Alfred', 188) - .3, T1, 49.0, 'pixel'),
    sh(192.2, T2, 325.0),
    # ---- the quotes (6c2): full-screen photos ----
    sh(T('6c2') - .05, JACK, full=True, focus=[.5, .25], trans='holo'),
    sh(at('Melissa', 200) - .3, MJW, full=True, focus=[.5, .25], trans='cut'),
    # ---- the studies (7a–7b; top: studies 3D) ----
    sh(T('7a') - .1, F4, 53.0, 'scan'),
    sh(208.6, F4, 56.0),
    sh(211.4, F4, 50.0, 'pixel'),
    sh(T('7b') - .1, T1, 182.0, 'holo'),
    sh(218.6, T2, 320.0),
    sh(221.6, F4, 57.0, 'scan'),
    # ---- our math (8a–8d; top: proj / legal 3D) ----
    sh(T('8a') - .1, N, 12.0, 'pixel'),
    sh(229.4, BC, 73.0),
    sh(T('8b') - .1, DN, 63.0, 'holo'),
    sh(237.0, N, 23.0),
    sh(T('8c') - .1, N, 16.0, 'scan'),
    sh(243.6, BC, 77.0),
    sh(T('8d') - .1, N, 19.0, 'pixel'),
    sh(250.6, DN, 45.0),
    sh(253.2, N, 24.0),
    # ---- the 10.72 case (9a; top: worst 3D) ----
    sh(T('9a') - .1, T1, 184.0, 'holo'),
    sh(259.0, RI, 17.0, focus=[.5, .5]),
    sh(262.0, T1, 190.3, 'cut'),
    # ---- worst case / best case, Torrence (9b–9b2) ----
    sh(T('9b') - .1, JK, 180.0, 'scan', focus=[.45, .5]),
    sh(268.0, N, 15.0),
    sh(T('9b2') - .1, DN, 40.0, 'pixel'),
    sh(275.2, N, 11.0),
    # ---- Gabby Thomas (9c) ----
    sh(T('9c') - .1, GT, 40.0, 'holo', focus=[.4, .5]),
    sh(283.6, GT, 30.0, focus=[.45, .5]),
    # ---- still can't catch her (10a): full-screen ----
    sh(T('10a') - .1, ALF, full=True, focus=[.5, .3], trans='scan'),
    sh(at('1988', 290) - .3, N, 23.0, 'pixel'),
    # ---- 38 years (10a2–10b; top: records / proj 3D) ----
    sh(T('10a2') - .1, DN, 37.0, 'holo'),
    sh(300.0, N, 19.0),
    sh(T('10b') - .1, N, 12.0, 'scan'),
    sh(307.0, BC, 51.0),
    sh(310.6, DN, 63.0, 'pixel'),
    # ---- Al (10c) ----
    sh(T('10c') - .1, DN, 19.5, 'holo', crop=DNP),
    sh(at('Well', 318) - .2, N, 27.0),
    # ---- ending + poll ----
    sh(T('11') - .1, N, 23.5, 'scan'),
    sh(326.6, BC, 7.0),
]
for s in S: s['t'] = round(s['t'], 2)
assert all(S[i]['t'] < S[i + 1]['t'] for i in range(len(S) - 1)), [(a['t'], b['t']) for a, b in zip(S, S[1:]) if a['t'] >= b['t']]

CRED = {N: 'VIDEO: SEOUL 1988 · NBC', DN: 'VIDEO: NET. / IMS', BC: 'PHOTO: BRUT', SE: 'VIDEO: INSTYLE / GETTY',
        T1: 'VIDEO: WORLDS 2025 TOKYO', T2: 'VIDEO: WORLDS 2025 TOKYO', EU: 'VIDEO: DIAMOND LEAGUE · EUGENE 2021', JK: 'VIDEO: WORLDS 2022 · beIN SPORTS',
        MB: 'VIDEO: INFRONT VIA REUTERS', RI: 'VIDEO: WORLDS 2023 · beIN SPORTS', FP: 'VIDEO: WORLDS 2022 · beIN SPORTS', F4: 'VIDEO: FRANCE 24',
        GT: 'VIDEO: TIME', STAD: 'PHOTO: SEOUL MUSEUM OF HISTORY · KOGL', PARIS: 'PHOTO: ERIC SALARD · CC BY-SA 2.0',
        JACK: 'PHOTO: QUEJAYTEE · CC BY-SA 4.0', MJW: 'PHOTO: QUEJAYTEE · CC BY-SA 4.0', ALF: 'PHOTO: QUEJAYTEE · CC BY-SA 4.0'}
credits = []
for k, s in enumerate(S):
    t1 = S[k + 1]['t'] if k + 1 < len(S) else END
    c = CRED[s['src']]
    if credits and credits[-1]['text'] == c and abs(credits[-1]['t1'] - s['t']) < .01: credits[-1]['t1'] = round(t1, 2)
    else: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=c))

emph = ['10.49', '21.34', '10.96', '21.96', '21.56', '10.61', '10.72', '10.54', '21.41', '21.47', '21.51', '10.37', '21.15', '21.09', '10.60',
        '48.08', '10.4', '21.1', 'thirty-eight', 'zero', 'record', 'world', 'gold', 'silver', 'percent', 'math', 'prime', 'flo-jo', 'clean',
        'legal', 'wind', 'nobody', 'never', 'absolutely', 'history', 'tenths.', 'tenth.', 'super']
plan = dict(face='work/top.mov', words='work/words_final.json', duration=round(END, 2), punches=[], emph=emph, shots=S, stats=[], credits=credits,
            poll=dict(t=round(at('comments', 324) - 1.2, 2), question='PRIME FLO-JO IN SUPER SPIKES:|UNDER 10.40?', options=['YES', 'NO']),
            output='out/flojo_super_spikes_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(S), 'shots', len(credits), 'credits', 'dur', END)
