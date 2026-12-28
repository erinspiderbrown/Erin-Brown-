"""plan.json for editor/phone.py (PHONE house style): "fast kids don't make fast adults".
Cards from gfx.py (checked facts: broll/facts.md). B-roll: adult Olympic champions only (no minors on screen).
Clips are 1080p landscape -> split only. Full-screen = 1080x1920 cards + the 8256 px Stade de France photo (native crop)."""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
END = 75.37; G = 'gfx/'
SDF = 'broll/photos/sdf_2024_athletics_a.jpg'   # aschutz57, CC BY-SA 2.0 (Commons), 3200x2133
R16 = 'broll/dm/x5v2u0m.mp4'    # Rio 2016 200m final, Bolt age 29 (1080p)
BB = 'broll/dm/x23oj7u.mp4'     # Berlin 2009 100m, Bolt 9.58 at 22 (Sports.fr; old broadcast, soft: one short beat)
JC = 'broll/dm/x83380v.mp4'     # Jacobs, Tokyo 2020 100m champion at 26 (beIN SPORTS)
def S(t, src, full=False, ss=0, focus=(.5, .5), card=False, crop=None):
    d = dict(t=t, src=src, full=full, ss=ss, focus=list(focus), nograde=card, trans='cut')
    if crop: d['crop'] = crop
    return d
shots = [S(0.0, SDF, True, crop=[1000, 0, 1200, 2133]),          # "you in high school watching all these kids run fast"
         S(5.2, R16, ss=40, focus=(.55, .5)),                     # "don't try to chase that, slow it down"
         S(9.6, G + 'study.mp4', True, card=True),                # "fast kids do not make fast adults"
         S(17.0, R16, ss=48, focus=(.6, .5)),                     # "not gonna have 10-year professional careers"
         S(22.4, JC, ss=10.5, focus=(.6, .5), crop=[0, 0, 1920, 860]),   # "I can guarantee you" (scoreboard; caption bar cropped off)
         S(27.0, SDF, True, crop=[2000, 0, 1200, 2133]),          # "if y'all base your running off these guys, don't do it"
         S(31.9, R16, ss=31, focus=(.45, .5)),                    # "you gonna have some fast high schoolers ... a year or two in college"
         S(39.2, G + 'stopwatch_full.mp4', True, card=True),      # "you want to be a guy running fast as an adult"
         S(44.7, R16, ss=71, focus=(.5, .4)),                     # "that shit you do at 16 don't mean nothing, 17"
         S(48.4, G + 'ages.mp4', True, card=True),                # "run fast at 21, 22, 23, 24, 25, 30"
         S(55.2, JC, ss=0.2, focus=(.55, .4), crop=[480, 0, 1440, 1080]),  # "running fast for free at 16" (Jacobs celebrating)
         S(58.2, R16, ss=56.5, focus=(.64, .5)),                   # "17, you get all the attention" (Bolt at the line, Rio, age 29)
         S(61.0, G + 'money.mp4', True, card=True),               # "ain't getting no bread from it"
         S(66.3, BB, ss=38, focus=(.55, .5)),                     # "don't worry about them, slow it down, take your time"
         S(72.3, G + 'poll.mp4', card=True)]                      # "better to be a fast adult than a fast kid"
full = sum((shots[i + 1]['t'] if i + 1 < len(shots) else END) - s['t'] for i, s in enumerate(shots) if s['full'])
print(f'full-screen {full:.1f}s = {100 * full / END:.0f}%')
CR = {SDF: 'Photo: aschutz57 / CC BY-SA 2.0', R16: 'Video: Rio 2016 broadcast', BB: 'Video: Sports.fr', JC: 'Video: beIN SPORTS'}
cr = [dict(t0=s['t'], t1=(shots[i + 1]['t'] if i + 1 < len(shots) else END), text=CR[s['src']]) for i, s in enumerate(shots) if s['src'] in CR]
plan = dict(face='work/face.mov', words='work/words.json', duration=END, punches=[],
            emph=['adults', 'adult', 'careers', 'college', '16', '17', '21', '30', 'free', 'bread'],
            shots=shots, credits=cr, output='out/fastkids_phone.mp4')
json.dump(plan, open('plan.json', 'w'), indent=1)
