"""Athing Mu comeback, MANUAL style with movie-style transitions + transition noises (owner, Dec 31, 2026)."""
import json, os
S = lambda t, src, **k: dict(t=t, src=src, **k)
RW, WC, BOL, WER, MU = 'broll/dm/x762yww.mp4', 'broll/dm/x8cnqax.mp4', 'broll/dm/x9n6xqm.mp4', 'broll/dm/xaxf4ii.mp4', 'dl/clip.mp4'
ph = lambda f: 'broll/ph/' + f
have = lambda f: os.path.exists(ph(f))
shots = [
    S(0.0, ph('bud4626.jpg'), full=True, focus=[.164, .4]),                      # Mu and Hodgkinson side by side, 2023 Worlds final
    S(4.5, WER, ss=50.0, crop=[520, 0, 880, 780]),                 # Audrey Werro (L'Equipe text cropped off)
    S(6.3, BOL, ss=20.0, crop=[0, 0, 1920, 780], focus=[.5, .3]),                 # Femke Bol press conference (subtitles cropped off)
    S(8.4, WC, ss=73.9),                                                          # 2022 Worlds final: Mu leading Moraa and Hodgkinson
    S(14.0, WC, ss=150.0),                                                        # her soundbite (top); Mu after winning the 2022 world title (bottom)
    S(24.6, WC, ss=140.0),                                                        # Mu close-up after the 2022 final
    S(26.8, RW, ss=133.5, crop=[0, 0, 1920, 860]),                                # the scoreboard: NEW AR 1:23.57
    S(29.6, ph('bud4627.jpg'), full=True, focus=[1.0, .35]),                     # Mu racing at Worlds
    S(33.3, MU, ss=6.2),                                                          # Texas A&M cap, the 2021 Bowerman trophy
    S(36.3, WC, ss=135.5),                                                        # Mu crossing the line, 2022
    S(39.9, ph('indoor2019.jpg'), full=True, focus=[.08, .4], trans='dots'),      # 2019, high school record board
    S(45.2, WC, ss=161.0),                                                        # Mu walking off, OREGON22 bib
    S(48.6, ph('budapest20.jpg') if have('budapest20.jpg') else WC, **({} if have('budapest20.jpg') else dict(ss=120.0))),
    S(52.6, ph('trials19.jpg'), full=True, focus=[0, .55]),                       # her Nike billboard at the 2024 Trials
    S(57.9, MU, ss=10.6),                                                         # her trailer: smiling outside
    S(61.0, MU, ss=8.6),                                                          # drills on the track
    S(64.2, MU, ss=31.0),                                                         # training pregnant
    S(67.0, MU, ss=15.4),                                                         # sled push
    S(70.2, MU, ss=22.4),                                                         # squats
    S(73.0, MU, ss=24.3),                                                         # lifting
    S(74.8, ph('bud4626.jpg'), full=True, focus=[.3, .4]),                       # Mu with Hodgkinson and Reekie: the rivals
    S(77.5, MU, ss=12.3),                                                         # TEXAS A&M building
    S(80.3, MU, ss=16.8),                                                         # the weight room with her coaches
    S(82.6, MU, ss=35.6),                                                         # her smiling in the stands
]
json.dump(dict(face='work/face_ext.mov', words='work/words_ext.json', duration=84.86, shots=shots, output='out/athing_mu_back.mp4'), open('plan.json', 'w'), indent=1)
print(len(shots), 'shots')
