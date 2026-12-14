"""Write plan.json for editor/future.py (bottom-half B-roll, full-screen takeovers, stats, credits, poll).
usage: python3 make_plan.py"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = {p['label']: p for p in json.load(open('work/timeline.json'))}
S = lambda l: TL[l]['t0']
END = TL['13b']['t1'] + 3.0
ALF, MJW, PTV, RTR, SZU, ESS, ETH, ETHI, SOFI, SCW, VOG, PAR, LAS, SOFV = (f'br/dm_{x}.mp4' for x in
    ['x93gljq', 'x9qkyq2', 'x9mzcbc', 'x9kwbw8', 'x8nm8my', 'x9z9r5k', 'x834vt5', 'x832r5x', 'x87v6rs', 'x8negvd', 'x91t052', 'x93rrjc', 'x95l6vi', 'x9pg3ik'])
CO, CE = 'work/3d/col_full_open.mp4', 'work/3d/col_full_end.mp4'
PU = 'br/par_up.mp4'    # Diario As Paris 10-50 s, cropped clear of the broadcast chrome (856x760 at 690,145), FSRCNN-upscaled from the original
PCROP = [0, 70, 1920, 800]          # Diario As Paris: drop the ticker + the bottom banner
ICROP = [0, 0, 1920, 840]           # beIN interview: drop burned subtitles
TR = ['scan', 'cut', 'pixel', 'cut', 'holo', 'cut']
F = lambda t, src, ss=0.0, **k: dict(t=t, src=src, ss=ss, **k)
S_ = [
    # 1 hook
    F(0.0, CO, full=True, nograde=True, trans='cut'),
    F(6.3, SCW, 9.5), F(10.8, SCW, 15.0), F(13.4, VOG, 0.5), F(17.2, SCW, 39.5), F(20.4, SZU, 4.0, focus=[.55, .4]),
    # 2 history
    F(S('2a'), ETH, 1.0, focus=[.62, .4]), F(29.5, ETHI, 22.0, crop=ICROP), F(33.5, SZU, 0.2), F(S('2b'), SCW, 50.0), F(41.0, VOG, 302.0),
    # 3 Paris / Tokyo / LA
    F(S('3a'), PU, 4.0), F(49.6, ETH, 2.0, focus=[.62, .4]), F(51.2, VOG, 70.0), F(S('3a2'), PU, 32.0), F(60.2, SCW, 15.0),
    F(63.0, SCW, 21.0), F(S('3b'), LAS, 8.0, crop=[0, 0, 1920, 860]), F(71.0, VOG, 0.5), F(73.4, SCW, 33.0),
    # 4 the men
    F(S('4a'), SCW, 24.0), F(80.0, MJW, 48.0), F(84.0, SZU, 10.0), F(S('4b'), VOG, 180.0),
    # 5 why: SoFi
    F(S('5a'), SOFI, 24.0), F(94.1, SOFV, 13.5, full=True), F(99.6, SOFI, 80.0, focus=[.25, .4]), F(102.4, SCW, 15.5), F(103.7, SOFV, 42.0, focus=[.5, .45]),
    F(S('5b'), RTR, 22.0), F(110.2, PTV, 26.0), F(S('5c'), SCW, 18.0), F(118.3, VOG, 300.5), F(122.9, SCW, 9.5),
    # 6 prime time
    F(S('6a'), SCW, 39.5), F(131.5, SZU, 22.0), F(134.5, LAS, 8.0, crop=[0, 0, 1920, 860]), F(S('6b'), SCW, 27.0), F(144.6, VOG, 120.0), F(147.2, SZU, 26.0, focus=[.4, .4]),
    # 7 visibility
    F(S('7a'), MJW, 60.0), F(155.0, ESS, 0.0, full=True), F(158.6, SZU, 18.0), F(S('7b2'), SCW, 33.0), F(163.5, VOG, 305.0),
    # 8 the pushback
    F(S('8a'), PU, 18.0), F(171.8, RTR, 11.0), F(175.3, RTR, 66.0),
    F(S('8b'), SCW, 15.0), F(183.1, MJW, 100.0), F(S('8b2'), SCW, 9.5), F(189.1, VOG, 60.0), F(S('8b3'), MJW, 140.0), F(196.7, VOG, 200.0),
    F(S('8c'), RTR, 22.0), F(204.2, MJW, 36.0), F(209.6, VOG, 120.0), F(212.0, MJW, 160.0),
    # 9 a real champion
    F(S('9a'), ETHI, 8.0, crop=ICROP), F(218.5, SZU, 18.0), F(222.1, PU, 6.0), F(226.2, MJW, 75.0), F(S('9b'), SCW, 3.0), F(230.5, VOG, 0.5), F(235.2, SCW, 30.0),
    # 10 contenders
    F(S('10a'), SCW, 39.0), F(241.5, PU, 28.0), F(244.9, ETH, 8.0, focus=[.62, .4]), F(S('10b'), MJW, 24.0), F(249.6, SCW, 42.0),
    F(252.0, SCW, 33.0), F(255.2, MJW, 120.0), F(S('10c'), SZU, 26.0, focus=[.4, .4]), F(260.9, SZU, 4.0), F(S('10d'), ETH, 0.2, focus=[.62, .4]),
    F(265.6, ETHI, 10.0, crop=ICROP), F(268.1, MJW, 60.0), F(271.1, SCW, 15.0),
    # 11 the Coliseum
    F(S('11a'), LAS, 8.0, crop=[0, 0, 1920, 860]), F(276.7, RTR, 128.0), F(279.9, LAS, 16.0, crop=[0, 0, 1920, 860]), F(283.2, RTR, 0.5),
    F(S('11a2'), SCW, 30.0), F(289.6, SZU, 22.0), F(S('11b'), VOG, 302.0), F(296.2, SCW, 42.0), F(298.7, LAS, 2.0, crop=[0, 0, 1920, 860]),
    # 12 100 years / the record
    F(S('12a'), VOG, 0.5), F(306.9, ETH, 2.0, focus=[.62, .4]), F(308.7, LAS, 4.0, crop=[0, 0, 1920, 860]), F(312.1, SCW, 33.0),
    F(S('12b'), ETHI, 12.0, crop=ICROP), F(319.3, VOG, 305.0), F(323.1, SCW, 15.0), F(325.3, SZU, 18.0),
    # 13 ending
    F(S('13a'), SCW, 36.0), F(331.7, PU, 19.0), F(334.6, CE, 334.6 - S('13a'), full=True, nograde=True), F(338.0, SZU, 4.0),
    F(340.4, VOG, 300.5), F(342.4, SCW, 39.5),
]
for k, s in enumerate(S_):
    s['t'] = round(s['t'], 2)
    s.setdefault('trans', 'cut' if s.get('full') else TR[k % len(TR)])
    s.setdefault('focus', [.5, .4])
assert all(S_[i]['t'] < S_[i + 1]['t'] for i in range(len(S_) - 1)), [(a['t'], b['t']) for a, b in zip(S_, S_[1:]) if a['t'] >= b['t']]

CRED = {ALF: 'VIDEO: BEIN SPORTS', MJW: 'VIDEO: DIARIO AS', PTV: 'VIDEO: PTV PHILIPPINES', RTR: 'VIDEO: REUTERS · THE MANILA TIMES',
        SZU: 'VIDEO: ZURICH DIAMOND LEAGUE · REAL SPORTZ', ESS: 'VIDEO: ESSENCE', ETH: 'VIDEO: BEIN SPORTS · TOKYO 2020', ETHI: 'VIDEO: BEIN SPORTS · TOKYO 2020',
        SOFI: 'VIDEO: BEIN SPORTS', SCW: 'VIDEO: BEIN SPORTS · BUDAPEST 2023', VOG: 'VIDEO: VOGUE', PAR: 'VIDEO: DIARIO AS · PARIS 2024', PU: 'VIDEO: DIARIO AS · PARIS 2024',
        LAS: 'VIDEO: REUTERS · THE MANILA TIMES', SOFV: 'VIDEO: EXPLORE TRAVEL'}
credits = []
for k, s in enumerate(S_):
    t1 = S_[k + 1]['t'] if k + 1 < len(S_) else END
    c = CRED.get(s['src'])
    if not c: continue
    if credits and credits[-1]['text'] == c and abs(credits[-1]['t1'] - s['t']) < .01: credits[-1]['t1'] = round(t1, 2)
    else: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=c))

stats = [
    dict(t=287.4, dur=3.0, value='77,500', label='COLISEUM CAPACITY', sub='LA MEMORIAL COLISEUM · TODAY'),
    dict(t=296.0, dur=3.2, value='10.97', label='EVELYN ASHFORD · LA 1984', sub='OLYMPIC RECORD · SAME STADIUM'),
    dict(t=317.6, dur=3.4, value='10.49', label='FLORENCE GRIFFITH JOYNER', sub='WORLD RECORD · 16 JULY 1988'),
]
emph = ['10.72', '10.61', '10.62', '10.97', '10.49', 'three', '1928', '2028', 'la28', 'gold', 'silver', 'prime', '13', 'visibility', 'fairness',
        'champion', 'first', 'one', 'coliseum', 'sofi', 'flo-jo', 'record']
plan = dict(face='work/top.mov', words='work/words_final.json', duration=round(END, 2), punches=[], emph=emph, shots=S_, stats=stats, credits=credits,
            poll=dict(t=round(S('13b') + 4.3, 2), question='3 ROUNDS IN 1 DAY:|GOOD IDEA?', options=['YES', 'NAH']),
            output='out/la28_womens_100m_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(S_), 'shots', len(credits), 'credits', 'dur', END)
