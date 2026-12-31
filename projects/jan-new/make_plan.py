"""Oregon girls after track (Dec 31 take), MANUAL style: footage and captions only."""
import json
S = lambda t, src, **k: dict(t=t, src=src, **k)
shots = [
    S(0.0,  'br/mk_588.mp4', full=True, ss=0),                                   # empty track: "girl who used to run track at Oregon"
    S(3.1,  'br/tacobell_store.jpg', focus=[.25, .5]),                         # Taco Bell (centre crop drops the paper's logo)
    S(5.1,  'br/gd/2025_3_20_Hayward_exterior__practice.jpg'),                   # Hayward Field
    S(9.7,  'br/gd/2023_5_14_913A9827.jpg', focus=[.5, .4]),                     # 2023 Pac-12 champions team photo
    S(14.7, 'br/mk_50639.mp4', full=True, trans='dots'),                         # photo shoot: "take all the pictures"
    S(17.5, 'br/mk_2374.mp4', full=True, ss=3),                                  # camera shutter
    S(19.0, 'src/raw/photo.webp', focus=[.5, .35]),                              # owner's relay photo: "media day photos"
    S(21.5, 'br/mk_39773.mp4', full=True),                                       # phone in bed: "lives become stagnant"
    S(24.8, 'br/dm_x656b5x.mp4', ss=10),                                         # Oregon women 4x100, Mt. SAC
    S(28.2, 'br/mk_32812.mp4'),                                                  # legs on a track
    S(30.6, 'br/mk_42566.mp4', full=True, trans='dots'),                         # football player
    S(33.9, 'br/mk_47517.mp4'),                                                  # money: "billionaire or a millionaire"
    S(36.4, 'br/mk_4446.mp4', full=True, ss=2),                                  # yacht
    S(38.6, 'br/gd/2017_6_10_2017_06_10_TF_NCAA_s_0730EE.JPG', focus=[.4, .4]),  # 2017 NCAA triple crown team
    S(43.1, 'br/gd/2024_6_8_2024-06-08__ncaa_day_4_2760.jpg', focus=[.5, 0]),   # 2024 NCAA 4x400 hug
    S(46.2, 'br/mk_588.mp4', full=True, ss=10.6),                                # sprinter runs out of frame: "disappear"
    S(49.0, 'br/mk_42308.mp4', full=True, ss=1),                                 # recording herself: "tens of thousands of likes"
    S(53.0, 'br/mk_51253.mp4', full=True),                                       # posing for a phone: "a regular picture"
    S(54.4, 'br/mk_39774.mp4', ss=2),                                            # typing on a phone
    S(57.5, 'br/dm_x656b5x.mp4', ss=36.5),                                       # Oregon uniforms racing to the line: "it's going up"
]
json.dump(dict(face='work/face_raw.mov', words='work/words.json', duration=62.8, shots=shots, output='out/oregon_girls_manual.mp4'), open('plan.json', 'w'), indent=1)
