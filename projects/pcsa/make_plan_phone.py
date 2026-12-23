"""plan_phone.json for editor/phone.py (PHONE house style, Dec 23, 2026). Cards from gfx.py. Full-screen ~43% of runtime."""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
END = 87.1; G = 'gfx/'
def S(t, src, full=False): return dict(t=t, src=src, full=full, nograde=True, trans='cut', focus=[.5, .5])
shots = [S(0.0, G + 'vote.mp4', True),          # "The Protect College Sports Act ... people who passed it"
         S(5.2, 'src/photo1.jpg'),               # owner's TSR graphic
         S(9.4, G + 'fos.mp4'),
         S(14.7, G + 'canrun.mp4'),              # "what the track ... think"
         S(19.0, G + 'time.mp4'),
         S(23.0, G + 'widget.mp4', True),        # "giving foreign athletes opportunities"
         S(28.7, G + 'nbc.mp4'),                 # "let me tell you what they're going to do"
         S(32.0, G + 'bill1.mp4', True),         # "U.S. citizen or green card ... capped to 20%"
         S(40.7, G + 'roster_cap.mp4'),          # "bringing these guys over in high school ... refugees"
         S(48.4, G + 'roster_loop.mp4', True),   # "exceptions and loopholes ... they'll just have citizenship"
         S(56.7, G + 'bill2.mp4', True),         # "marry one of their daughters ... green card ... not count"
         S(66.3, G + 'fox.mp4', True),           # "These guys can be like U.S. citizens"
         S(70.0, G + 'notes.mp4'),
         S(79.2, G + 'calendar.mp4'),            # "you just finna see how loopholes work"
         S(84.2, G + 'poll.mp4')]
shots[1]['focus'] = [.5, .45]; shots[1]['nograde'] = False
full = sum((shots[i + 1]['t'] if i + 1 < len(shots) else END) - s['t'] for i, s in enumerate(shots) if s['full'])
print(f'full-screen {full:.1f}s = {100 * full / END:.0f}%')
plan = dict(face='work/face.mov', words='work/words.json', duration=END, punches=[],
            emph=['dei', 'anti-dei', 'citizen', 'green', 'card', '20%', 'refugees', 'loopholes', 'citizenship', 'marry'],
            shots=shots, credits=[dict(t0=5.2, t1=9.4, text='Graphic: TSR')], output='out/pcsa_phone.mp4')
json.dump(plan, open('plan_phone.json', 'w'), indent=1)
