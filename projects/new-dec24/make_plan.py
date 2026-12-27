"""plan.json for editor/phone.py (PHONE house style). Cards from gfx.py; B-roll: Commons photo (Paul Foot, CC BY-SA 2.0),
European Athletics mixed-zone clip (Dailymotion, 720p, split only). Full-screen ~51%."""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
C, D = 53.94, 17.55   # Running Channel podcast clip (reel 2.05-19.60) spliced in after "this was the protocol"
END = 92.2; G = 'gfx/'; PH = 'broll/dl/c8.jpg'; CL = 'broll/dm/chambers_ea100.mp4'
def S(t, src, full=False, ss=0, focus=(.5, .5), card=False, crop=None):
    d = dict(t=t, src=src, full=full, ss=ss, focus=list(focus), nograde=card, trans='cut')
    if crop: d['crop'] = crop   # native-pixel crop, shown at 1:1 (no upscale)
    return d
shots = [S(0.0, G + 'banned.mp4', True, card=True),        # "why is it that when runners get caught for doping"
         S(4.4, CL, ss=12),
         S(7.9, PH, True, focus=(.49, .5)),                 # "even when they retired ... innocence"
         S(12.9, CL, ss=26),
         S(17.2, PH, crop=[1150, 220, 1620, 1440]),                      # "why continue that lie ... serving the time"
         S(22.2, CL, ss=40),
         S(26.4, G + 'cocktail.mp4', True, card=True),     # "this is how I did it ... people would appreciate that honesty"
         S(34.0, PH, True, crop=[1380, 330, 1080, 1920]),               # "Dwain Chambers is a UK runner"
         S(38.5, G + 'career.mp4', card=True),             # "Olympics and World Championships"
         S(42.3, G + 'timeline.mp4', True, card=True),     # "got caught for doping"
         S(46.6, CL, ss=55),                                 # "he just did an interview recently"
         S(50.4, G + 'program.mp4', True, card=True),      # "I was taking this, taking that, this was the protocol"
         # Chambers on The Running Channel podcast, top half (native 1080x960 crop above the burned-in captions)
         S(C, G + 'cocktail960.mp4', card=True),           # "anything that we had in our fridge had to stay in the fridge"
         S(60.8, G + 'program960.mp4', card=True),         # "when my girlfriend came around ... syringes"
         S(67.2, CL, ss=62),                                 # "so it didn't come easy"
         S(C + D, G + 'conte.mp4', True, card=True),        # "court for trafficking ... subpoenaed ... under oath"
         S(64.3 + D, CL, ss=70),
         S(69.2 + D, PH, True, focus=(.47, .5)),                # "suppliers still in the game"
         S(72.6 + D, G + 'poll.mp4', card=True)]
full = sum((shots[i + 1]['t'] if i + 1 < len(shots) else END) - s['t'] for i, s in enumerate(shots) if s['full'])
print(f'full-screen {full:.1f}s = {100 * full / END:.0f}%')
cr = [dict(t0=s['t'], t1=(shots[i + 1]['t'] if i + 1 < len(shots) else END), text={PH: 'Photo: Paul Foot / CC BY-SA 2.0', CL: 'Video: European Athletics'}[s['src']])
      for i, s in enumerate(shots) if s['src'] in (PH, CL) and not C <= s['t'] < C + D]
# podcast credit is burned into the top-half clip itself (work/guest_cr.mov), clear of the cards' status bars
plan = dict(face='work/face_g.mov', words='work/words_g.json', duration=END, punches=[],
            emph=['doping', 'lie', 'honesty', 'chambers', 'dwain', 'caught', 'protocol', 'court', 'oath', 'suppliers', 'fridge', 'syringes'],
            shots=shots, credits=cr, output='out/chambers_phone_v2.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
