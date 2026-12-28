"""plan.json for editor/phone.py (PHONE house style): Gout Gout's 19th birthday + the owner's Oslo reaction TikTok (Jun 10, 2026).
0-17.87: owner's new intro (split) with owner-supplied photos of Gout (split only: ~1200 px wide) and 1080x1920 cards (full).
17.87-end: the owner's own TikTok, full-screen as posted (1080x1920; its captions/title are burned in, so no new captions there)."""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
G = 'gfx/'; P = 'broll/photos/'
TT = 'broll/tt/tt.mp4'; C = 17.87
END = round(float(os.popen('ffprobe -v error -show_entries format=duration -of csv=p=0 work/face_ext.mov').read()), 2)
def S(t, src, full=False, ss=0, focus=(.5, .5), card=False, crop=None):
    d = dict(t=t, src=src, full=full, ss=ss, focus=list(focus), nograde=card, trans='cut')
    if crop: d['crop'] = crop
    return d
shots = [S(0.0, G + 'bday.mp4', True, card=True),                 # "Today is Gout Gout's birthday"
         S(2.9, P + 'gout_a.jpg', focus=(.5, .3)),                  # "He's finally turning an age other than 16"
         S(5.9, P + 'gout_b.jpg', focus=(.5, .35)),                 # "He's been 16 for the last eight years"
         S(8.8, P + 'gout_c.jpg', focus=(.55, .4)),                 # "but on this day I want to reflect"
         S(11.6, G + 'season.mp4', True, card=True),               # "on the best Gout Gout moment"
         S(15.0, G + 'oslo.mp4', True, card=True),                 # "of this 2026 year"
         S(C, TT, True, ss=0, card=True)]                          # the moment: owner's live reaction TikTok
plan = dict(face='work/face_ext.mov', words='work/words_t.json', duration=END, output='out/gout_phone.mp4',
            shots=shots, credits=[], emph=['birthday.', '16.', '2026'])
json.dump(plan, open('plan.json', 'w'), indent=1)
full = sum((shots[i + 1]['t'] if i + 1 < len(shots) else END) - s['t'] for i, s in enumerate(shots) if s['full'])
print(f'END {END}  full-screen {full:.1f}s = {100 * full / END:.0f}%')
