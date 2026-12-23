"""Write plan.json for editor/future.py (Protect College Sports Act). usage: python3 make_plan.py"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
END = 87.1
C = 'broll/cards/'
TSR, VOTE, CAPF = 'src/photo1.jpg', 'work/r3d/vote_full.mp4', 'work/r3d/roster_cap_full.mp4'
CAPS, LOOP = 'work/r3d/roster_cap.mp4', 'work/r3d/roster_loophole.mp4'
F = dict
def card(t, n, trans): return F(t=t, src=C + n + '.png', nograde=True, focus=[.5, .5], trans=trans)
S = [
    F(t=0.0, src=VOTE, full=True, nograde=True, trans='cut'),
    F(t=5.2, src=TSR, focus=[.5, .45], trans='scan'),
    card(9.4, 'roll', 'pixel'),
    card(14.7, 'time', 'holo'),
    card(23.0, 'canrun', 'scan'),
    card(28.7, 'fos', 'cut'),
    card(32.0, 'bill_cap', 'pixel'),
    F(t=37.6, src=CAPF, full=True, nograde=True, trans='holo'),
    card(45.0, 'bill_def', 'scan'),
    F(t=48.4, src=LOOP, nograde=True, trans='pixel'),
    card(58.6, 'blank', 'cut'),
    card(63.4, 'fox', 'holo'),
    F(t=68.0, src=CAPS, ss=2.0, nograde=True, trans='scan'),
    card(74.9, 'nbc', 'pixel'),
    card(79.2, 'blank', 'cut'),
    F(t=83.6, src=C + 'blank.png', nograde=True, focus=[.5, .5], trans='holo'),
]
assert all(S[i]['t'] < S[i + 1]['t'] for i in range(len(S) - 1))
CRED = {TSR: 'GRAPHIC: TSR', C + 'roll.png': 'SOURCE: SENATE.GOV · ROLL CALL 333', C + 'time.png': 'SOURCE: TIME · DEC 21, 2026',
        C + 'canrun.png': 'SOURCE: CANADIAN RUNNING · DEC 16, 2026', C + 'fos.png': 'SOURCE: FRONT OFFICE SPORTS · DEC 20, 2026',
        C + 'bill_cap.png': 'S. 4668 · SEC. 128 · GOVINFO.GOV', C + 'bill_def.png': 'S. 4668 · SEC. 128 · GOVINFO.GOV',
        C + 'fox.png': 'SOURCE: FOX SPORTS · DEC 20, 2026', C + 'nbc.png': 'SOURCE: NBC NEWS · DEC 22, 2026', C + 'bill_date.png': 'S. 4668 · SEC. 128(b) · GOVINFO.GOV'}
credits = []
for k, s in enumerate(S):
    t1 = S[k + 1]['t'] if k + 1 < len(S) else END
    c = CRED.get(s['src'])
    if c: credits.append(dict(t0=s['t'], t1=round(t1, 2), text=c))
stats = [
    F(t=59.0, dur=4.2, value='STILL COUNTS', label='PAID BY A FOREIGN OLYMPIC COMMITTEE', sub='EVEN AS A CITIZEN OR GREEN CARD HOLDER'),
    F(t=79.6, dur=3.8, value='NOT LAW YET', label='HEADED TO TRUMP · EXPECTED TO SIGN', sub='CAP STARTS JULY 1, 2029'),
]
emph = ['dei', 'anti-dei', 'citizen', 'green', 'card', '20%', 'refugees', 'loopholes', 'citizenship', 'marry', 'loopholes']
plan = dict(face='work/face.mov', words='work/words.json', duration=END, punches=[], emph=emph, shots=S, stats=stats, credits=credits,
            poll=dict(t=84.2, question='WILL COACHES FIND LOOPHOLES?|YES OR NO?', options=['YES', 'NO']),
            output='out/pcsa_future.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
print(len(S), 'shots')
