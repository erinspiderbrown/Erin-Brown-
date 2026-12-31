"""Oregon girls after track (Dec 31 take), MANUAL style v2: real Oregon footage and sharp sources only (no 720p, no cheesy stock)."""
import json
S = lambda t, src, **k: dict(t=t, src=src, **k)
EUG = 'br/dm_x9rltt6.mp4'   # Eugene / Autzen game-day travel video (1080p); only stretches without its burned-in subtitles
shots = [
    S(0.0,  'br/mk_588.mp4', full=True, ss=0),                                    # empty track, 4K
    S(3.1,  'br/tacobell_store.jpg', focus=[.25, .5]),                            # Taco Bell storefront
    S(5.1,  'br/gd/2025_3_20_Hayward_exterior__practice.jpg'),                    # Hayward Field
    S(9.7,  'br/gd/2023_5_14_913A9827.jpg', focus=[.5, .4]),                      # 2023 Pac-12 champions
    S(14.7, 'br/mk_2374.mp4', full=True, ss=3, trans='dots'),                     # camera shutter: "take all the pictures"
    S(17.5, 'src/raw/photo.webp', full=True, focus=[.42, .3]),                    # owner's relay photo, full-screen (4807 px)
    S(21.5, 'br/mk_39773.mp4', full=True),                                        # phone in bed: "stagnant"
    S(24.8, EUG, ss=817.8),                                                       # Autzen exterior: "LARP this lifestyle"
    S(28.2, 'br/gd/2024_6_8_2024-06-08__ncaa_day_4_2760.jpg', focus=[.5, 0]),     # 2024 NCAA 4x400: "what happens to them?"
    S(30.6, EUG, ss=395.0),                                                       # Oregon football on the field
    S(33.9, 'br/mk_18296.mp4', full=True, ss=1),                                  # counting hundreds, 4K: "billionaire or a millionaire"
    S(36.4, 'br/mk_4280.mp4', ss=2),                                              # superyacht
    S(38.6, 'src/raw/photo.webp', focus=[.5, .35]),                               # relay photo, whole team in the split
    S(43.1, EUG, ss=715.0),                                                       # the Duck at Autzen
    S(46.2, 'br/mk_588.mp4', full=True, ss=10.6, trans='dots'),                   # sprinter runs out of frame: "disappear"
    S(49.0, 'br/mk_42308.mp4', full=True, ss=1),                                  # filming herself: "tens of thousands of likes"
    S(53.0, 'br/mk_51253.mp4', full=True),                                        # posing for a phone: "a regular picture"
    S(54.4, 'br/mk_39774.mp4', ss=2),                                             # typing on a phone
    S(57.5, 'br/gd/2017_6_10_2017_06_10_TF_NCAA_s_0730EE.JPG', focus=[.4, .4]),   # Oregon uniforms: 2017 NCAA team
]
json.dump(dict(face='work/face_raw.mov', words='work/words.json', duration=62.8, shots=shots, output='out/oregon_girls_manual_v2.mp4'), open('plan.json', 'w'), indent=1)
