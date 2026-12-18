"""Kenya shot list, shared by build_top.py and make_plan.py.
Mostly full-screen (owner, Dec 17, 2026): ('F', t, src, focus) fills 1080x1920 with a high-res photo (>=1920 px tall, downscale only)
or a 1080x1920 data scene. ('S', t, top, bottom) is the split: top = (1920x1080 clip, ss, x) cropped natively to 1080x960,
bottom = (src, ss, extra) for 1080p/720p clips (fit-to-slot only) or split-only photos."""
from tl import T, at, st, en, DUR
B = 'broll/'
c = lambda i: B + 'dm_' + i + '.mp4'
p = lambda n: B + 'wc_' + n + '.jpg'
D3 = lambda n: '3d/out/' + n + '.mp4'
IT, IS, KB, KC, RS, ST = c('x9fievm'), c('x8pklt6'), c('x8dyo3l'), c('x8oow06'), c('x4p6qkr'), c('xa736bk')   # 1080p
FR, AF, EB, RC = c('x92je94'), c('xs7uou'), c('x83499h'), c('x97a5sm')

def a(w, lab, d=0.0, pre=.1): return at(w, T(lab) + d) - pre

SH = [
    ('F', 0.0, p('kipchoge_kavarna2012'), (.5, .3)),                       # hook: Kenya vest
    ('F', a('altitude', '1a'), p('iten_keiyo_escarpment_v'), (.5, .5)),
    ('F', a('genes', '1a'), p('kipchoge_berlin'), (.5, .35)),
    ('F', a('school', '1a'), p('school_walk_rain_v'), (.5, .5)),
    ('S', a('So', '1a', 6), (IT, 13.5, .5), (IS, 17.0, {})),                 # Iten group run / Iten marathon pack
    ('S', T('1b') - .1, (KB, 24.8, .5), (IT, 85.0, {})),
    ('F', a('marathon', '1b'), p('kenyan_marathoner_dublin_v'), (.5, .4)),
    ('F', a('These', '1b'), p('sawe_berlin2025_v'), (.5, .35)),
    ('S', a('crazy', '1b'), (KB, 18.0, .45), (KC, 21.0, {})),               # Kipchoge Berlin / Kiptum finish
    ('F', st('steeple'), D3('steeple'), None),
    ('F', st('xc'), D3('xc'), None),
    ('S', en('xc'), (IT, 20.0, .5), (FR, 17.0, {})),
    ('F', st('kalenjin'), D3('kalenjin'), None),
    ('F', en('kalenjin'), p('iten_gate2'), (.5, .5)),
    ('F', a('Rift', '3c'), p('riftvalley_subukia'), (.5, .5)),
    ('F', a('Home', '3c'), p('iten_gate'), (.5, .35)),
    ('S', T('4a') - .1, (IT, 90.0, .5), (AF, 7.0, {})),                    # aerial road / dawn run
    ('F', a('super', '4a'), p('riftvalley_sentinel2'), (.5, .5)),
    ('F', st('blood'), D3('blood'), None),
    ('F', st('altitude'), D3('altitude'), None),
    ('S', en('altitude'), (RS, 3.0, .45), (IS, 20.7, {})),                 # Rio steeple Kenyan / Iten pack
    ('F', a('Scientists', '5a'), p('kipchoge_ineos159'), (.3, .5)),
    ('F', T('5b') - .1, p('kipyegon_budapest2023_5000b'), (.25, .5)),
    ('S', a('teenagers', '5b'), (IT, 20.0, .5), (p('school_girls_race_machakos'), 0, {'focus': [.5, .5]})),
    ('F', T('5c') - .1, p('rudisha_heusden2010'), (.5, .5)),
    ('F', a('Skinny', '5c'), p('kipchoge_berlin2023_km25'), (.58, .5)),
    ('S', a('even', '5c', 3), (KB, 27.0, .5), (p('rudisha_wennerlund'), 0, {'focus': [.5, .5]})),
    ('S', T('5d') - .1, (KC, 22.8, .5), (RC, 37.0, {})),
    ('F', a('marathon', '5d'), p('sawe_berlin2025_01'), (.35, .5)),
    ('F', st('school'), D3('school'), None),
    ('F', en('school'), p('school_walk_group'), (.5, .5)),
    ('S', a('bus', '6b'), (IT, 92.0, .5), (FR, 128.0, {})),                 # kids running in school uniform
    ('F', st('boys'), D3('boys'), None),
    ('F', en('boys'), p('ugali_cooking_v'), (.5, .5)),
    ('F', st('carbs'), D3('carbs'), None),
    ('F', a('Ugali', '7a'), p('ugali_staple_v'), (.5, .5)),
    ('F', st('money'), D3('money'), None),
    ('S', en('money'), (IT, 85.0, .5), (FR, 0.5, {})),
    ('F', a("family's", '7c'), p('korir_boston2025'), (.5, .5)),
    ('F', a('hunger', '7c'), p('obiri_boston2024'), (.5, .5)),
    ('F', T('8a') - .1, p('iten_stpatricks_entrance'), (.5, .5)),
    ('F', a('stayed', '8a', pre=.4), p('iten_stpatricks_honorwall'), (.5, .5)),
    ('F', st('colm'), D3('colm'), None),
    ('F', en('colm'), p('cheptegei_budapest2023_10000'), (.5, .45)),
    ('S', a('Morocco', '9a'), (EB, 16.0, .5), (EB, 25.0, {})),              # El Bakkali Tokyo
    ('F', a("Uganda's", '9a'), p('cheptegei_goldcoast2018'), (.5, .35)),
    ('F', st('london'), D3('london'), None),
    ('F', st('kiptum'), D3('kiptum'), None),
    ('F', a('Kelvin', '9c', 3), p('kiptum_chicago2023'), (.5, .4)),
    ('F', st('women'), D3('women'), None),
    ('F', en('women'), p('kipyegon_paris2024_1500win'), (.5, .5)),
    ('F', st('doping'), D3('doping'), None),
    ('F', en('doping'), p('chepngetich_chicago2021'), (.5, .35)),
    ('S', a('So', '10b', 3), (RC, 59.0, .5), (IS, 96.0, {'crop': [0, 0, 1700, 920]})),
    ('S', T('10c') - .1, (RS, 6.0, .5), (p('steeple_rio2016_final'), 0, {'focus': [.5, .5]})),
    ('F', T('11a') - .1, p('iten_keiyo_escarpment_v'), (.5, .5)),
    ('F', a('body', '11a'), p('kipyegon_budapest2023_1500'), (.5, .5)),
    ('F', a('miles', '11a'), p('school_walk_rain_v'), (.5, .5)),
    ('F', a('altitude', '11a'), p('kerio_valley'), (.5, .5)),
    ('F', a('coaches', '11a'), p('iten_stpatricks_honorwall'), (.5, .5)),
    ('F', a('money', '11a'), p('korir_boston2025'), (.5, .5)),
    ('F', a('Iten', '11a'), p('iten_gate'), (.5, .35)),
    ('S', T('11b') - .1, (IT, 15.0, .5), (AF, 131.8, {})),
    ('F', a('system', '11b'), p('iten_trees_champions'), (.5, .5)),
    ('S', T('11c') - .1, (ST, 13.0, .5), (FR, 162.0, {})),                 # Sawe arms out / kid running
]
SH.sort(key=lambda s: s[1])
assert all(SH[i][1] < SH[i + 1][1] for i in range(len(SH) - 1)), [(x[1], y[1], x[2]) for x, y in zip(SH, SH[1:]) if x[1] >= y[1]]
if __name__ == '__main__':
    full = 0
    for i, s in enumerate(SH):
        t1 = SH[i + 1][1] if i + 1 < len(SH) else DUR
        if s[0] == 'F': full += t1 - s[1]
        print(f'{s[1]:7.2f} {t1 - s[1]:5.2f}', s[0], s[2] if s[0] == 'F' else (s[2][0], s[3][0]))
    print(f'full-screen {full:.1f}/{DUR:.1f} s = {100 * full / DUR:.0f}%')
