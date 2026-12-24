"""plan.json for the gold medal vs world record video. Times are on the trimmed A-roll."""
import json
DUR = json.load(open('work/timeline.json'))['timeline'][-1]['t1']
D3 = lambda n: f'gfx/{n}.mp4'
F = dict(full=True)
S = lambda t, src, **k: dict(t=t, src=src, trans='cut', nograde=True, **k)
shots = [
    S(0.0, D3('medal'), **F), S(1.93, D3('board'), **F), S(3.1, D3('scale')),
    S(4.7, 'clips/k_port.mp4'), S(7.0, 'up/k_blocks.mp4'), S(8.9, 'up/k_sixth.mp4'), S(12.02, 'up/k_london.mp4'),
    S(13.65, D3('hurdles'), **F), S(15.2, 'clips/k_full.mp4', **F), S(16.72, 'ph/keni_sky.jpg', focus=[.72, .5]),
    S(19.6, D3('medals')), S(22.35, D3('boardoff')),
    S(24.95, 'ph/safp08b.jpg', focus=[.42, .4]), S(26.2, 'ph/safp08a.jpg', focus=[.33, .4], **F), S(28.8, 'ph/safp08b.jpg', focus=[.42, .4]),
    S(31.0, 'ph/flo_npr2.jpg', focus=[.55, .3], **F), S(32.35, 'ph/flo_npr1.jpg', focus=[.5, .4], **F),
    S(33.7, 'up/bolt.mp4'), S(35.65, 'ph/wvn_si.jpg', focus=[.52, .2], **F), S(37.35, D3('scale'), ss=1.4),
    S(40.3, 'up/asafa_up.mp4'), S(42.95, D3('watches'), **F), S(47.05, D3('board97')), S(50.15, D3('case'), **F),
    S(54.2, 'up/asafa_bow.mp4'), S(56.6, D3('case2'), **F), S(59.8, D3('scale'), ss=0.4),
]
st = lambda t, dur, value, label='', sub='', **k: dict(t=t, dur=dur, value=value, label=label, sub=sub, **k)
stats = [
    st(9.2, 2.6, '6th', '2016 U.S. Trials final', 'Only the top 3 make the team'),
    st(12.3, 1.3, '14 days', 'later, in London'),
    st(17.0, 2.4, '', 'Old record: 12.21, set in 1988', y=1500),
    st(29.0, 1.9, '10.60', 'Her best', 'World record: 10.49'),
    st(32.5, 1.15, '10.49', 'Still the record since 1988', y=1130),
    st(33.85, 1.7, '9.58', 'Still the record since 2009'),
    st(35.8, 1.45, '43.03', 'Gold and the record, same race', 'Rio 2016', y=1080),
    st(44.9, 2.0, '', 'Most sub-10s in history', y=1130),
    st(47.4, 2.6, '', 'June 2005 to May 2008', y=1570),
    st(50.5, 3.6, '', 'Individual medals only', 'He has a relay gold from Rio 2016', y=0),
    st(56.9, 2.8, '', 'Individual medals only', y=-150),
]
end = lambda i: (shots[i + 1]['t'] if i + 1 < len(shots) else DUR) - .05
cr = {3: 'David King / U.S. Trials', 4: 'David King / U.S. Trials', 5: 'David King / U.S. Trials', 6: 'David King / Diamond League', 8: 'David King / Diamond League',
      9: 'Photo: Sky Sports', 12: 'Photo: Getty / NBC Sports', 13: 'Photo: Getty / NBC Sports', 14: 'Photo: Getty / NBC Sports', 15: 'Photo: Getty / NPR', 16: 'Photo: Getty / NPR',
      17: 'Berlin 2009', 18: 'Photo: Sports Illustrated', 20: 'London 2012', 24: 'London 2012'}
credits = [dict(t0=shots[i]['t'] + .05, t1=end(i), text=c) for i, c in cr.items()]
emph = ['gold', 'medal,', 'medal', 'record.', 'record', 'keni', 'harrison.', 'harrison', 'hurdles.', 'shelly-ann', 'flo-jo', 'usain', 'wayde', 'asafa', 'powell', 'both', '97']
json.dump(dict(face='work/aroll.mov', words='work/words_final.json', duration=round(DUR, 2), emph=emph, shots=shots, top_over=[], stats=stats, credits=credits,
     poll=dict(t=62.35, question='GOLD MEDAL OR|WORLD RECORD?', options=['GOLD', 'RECORD']), output='out/gold_vs_record.mp4'), open('plan.json', 'w'), indent=1, ensure_ascii=False)
full = sum(end(i) + .05 - s['t'] for i, s in enumerate(shots) if s.get('full')); print('dur', DUR, 'full-screen share', round(full / DUR, 2))
