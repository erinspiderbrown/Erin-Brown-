"""Lyles photo-finish shot list (PHONE style), shared by build_top.py and make_plan.py.
Mostly full-screen (owner, Dec 17 + Dec 23, 2026): ('F', t, src, focus[, ss]) = phone cards (1080x1920) or Commons photos whose 9:16 crop is
>=1080x1920 (downscale only). ('S', t, top, bottom) = split for 1080p news footage: top = (1920x1080 clip, ss, xfrac) cropped natively to
1080x960; bottom = (src, ss, extra). Soundbites: the speaker clip is on top, starting at the same in-point as its audio (lip sync)."""
from tl import T, E, at, CARD, DUR
B = 'broll/'
c = lambda i: B + 'dm_' + i + '.mp4'
p = lambda n: B + 'wc_' + n + '.jpg'
K = lambda n: 'cards/' + n + '.mp4'
JK, TM, PJ, SU, EM = c('x93jkb4'), c('x93k1pc'), c('x93jc8q'), c('x93j7qo'), c('x93j3pq')
IM, IH, IU, MA, PT, BT = c('x93im3y'), c('x93ihxe'), c('x93iu96'), c('x93ihtq'), c('x9oybjk'), c('x839zpg')
JKC = {'crop': [0, 0, 1920, 950]}          # Claro ticker off the bottom
def a(w, lab, pre=.1): return at(w, T(lab)) - pre
def card(n, t=None, ss=None):               # full-screen card, entering at t (default: its own start); ss = in-point inside the card
    s = CARD(n)['start']; t = s if t is None else t; ss = max(0, t - s) if ss is None else ss
    assert ss < CARD(n)['dur'] - .5, (n, t, ss); return ('F', round(t, 3), K(n), None, round(ss, 3))
SB = lambda lab: T(lab) - .02               # soundbite start (audio in-point sits exactly at T)

SH = [
    ('F', 0.0, p('lyles_paris2024_c'), (.5, .35)),                                          # hook: Lyles hero portrait
    ('S', a('thousandths', '1a'), (JK, 93.4, .5), (TM, 30.0, {})),                          # OMEGA photo-finish image / overhead finish photo
    ('F', a('crossed', '1a'), p('lyles_paris2024_a'), (.5, .35)),
    ('S', SB('1a_sb'), (IM, 10.40 - .02, .62), (TM, 68.3, {})),                             # Lyles soundbite (synced) / Lyles and Thompson waiting
    ('S', a('oh', '1a_sb'), (IM, 10.40 - .02 + (at('oh', T('1a_sb')) - .1 - SB('1a_sb')), .62), (JK, 30.0, JKC)),
    ('F', T('1b') - .1, p('thompson_paris2024_a'), (.5, .3)),
    ('S', a('big', '1b'), (JK, 15.0, .5), (TM, 79.2, {})),                                  # waiting / hand on Thompson's shoulder
    ('S', a('board', '1b'), (JK, 167.0, .5), (TM, 73.7, {})),                               # result board / Lyles staring at the board
    ('S', SB('1b_sb'), (IH, 47.90 - .02, .25), (JK, 40.0, JKC)),                            # Thompson soundbite (synced)
    ('S', a('But', '1b_sb'), (IH, 47.90 - .02 + (at('But', T('1b_sb')) - .1 - SB('1b_sb')), .25), (TM, 76.0, {})),
    ('F', T('1c') - .1, p('lyles_paris2024_b'), (.5, .35)),
    ('F', a('count', '1c'), p('stade_paris2024'), (.5, .5)),
    ('S', T('2a') - .1, (JK, 5.0, .5), (TM, 8.2, {})),                                      # start wide / overhead start
    card('results'),
    ('S', SB('2a_sb'), (IU, 137.86 - .02, .5), (JK, 80.0, JKC)),                            # Lyles at the presser (synced) / side-on finish
    card('stopwatch'),
    card('results', T('2c') - .1),
    ('S', T('3a') - .1, (JK, 116.0, .5), (TM, 8.2, {})),                                    # broadcast reaction-time graphic / overhead start
    card('reaction'),
    card('track'),
    ('S', a('top', '3c', .1), (MA, 6.0, .5), (JK, 84.0, JKC)),                               # MARCA 3D replay (before its wrong labels) / low finish
    card('track', a('Kishane', '3d')),
    ('S', T('3e') - .1, (IH, 40.0, .25), (JK, 102.0, JKC)),                                 # Thompson at the presser (no audio) / replay
    ('F', a('patient', '3e'), p('thompson_paris2024_a'), (.5, .45)),
    ('S', T('4a') - .1, (JK, 94.5, .5), (TM, 46.4, {})),                                    # OMEGA photo finish / overhead lean
    ('S', a('foot', '4a'), (JK, 97.0, .5), (TM, 30.0, {})),
    card('torso'),
    card('camera'),
    ('S', T('4d') - .1, (JK, 93.0, .5), (p('photofinish_ricoh1964_b'), 0, {'focus': [.5, .5]})),
    ('S', a('board', '4d'), (JK, 20.0, .5), (TM, 73.7, {})),
    card('inches'),
    ('F', T('6a') - .1, p('finish_kalevan2018'), (.5, .5)),
    ('F', T('6a2') - .1, p('lyles_usatf2018'), (.5, .4)),
    ('S', a('dip', '6a2'), (TM, 46.4, .5), (JK, 86.0, JKC)),
    ('S', SB('6a2_sb'), (IH, 6.30 - .02, .55), (TM, 35.5, {})),                             # Lyles soundbite (synced) 24 s, bottom rotates
    ('S', a('couldn\'t', '6a2_sb'), None, (JK, 82.0, JKC)),
    ('S', a('something', '6a2_sb'), None, (JK, 90.0, JKC)),
    ('S', a('type', '6a2_sb'), None, (TM, 46.4, {})),
    ('S', a('Ralph', '6a2_sb'), None, (p('lyles_usatf2019'), 0, {'focus': [.5, .4]})),
    ('S', a('right', '6a2_sb'), None, (JK, 94.0, JKC)),
    ('F', T('6b') - .1, p('lyles_xie_paris2024'), (.5, .35)),
    ('F', a('last', '6b'), p('lyles_paris2024_c'), (.5, .45)),
    ('F', T('7a') - .1, p('paris_olympics_20240802'), (.5, .5)),
    ('S', a('give', '7a'), (JK, 147.0, .5), (TM, 84.6, {})),                                # Lyles rings the bell / celebrations
    ('F', a('high', '7b', .3), p('barshim_2014'), (.5, .4)),
    card('ties', a('Mutaz', '7b', .3)),
    ('S', a('asked', '7b'), (BT, 12.0, .5), (p('barshim_tamberi_tokyo2021'), 0, {'focus': [.5, .4]})),
    ('F', a('got', '7b'), p('barshim_tamberi_tokyo2021'), (.45, .4)),
    card('ties', T('7c') - .1),
    ('S', T('7d') - .1, (JK, 104.0, .5), (TM, 57.3, {})),
    ('S', a('separated', '7d'), (JK, 97.5, .5), (TM, 35.5, {})),
    ('F', T('8a') - .1, p('felix_relay_london2012'), (.5, .4)),
    card('felix'),
    ('F', T('8c') - .1, p('felix_trials2008'), (.6, .4)),
    card('felix', a('make', '8c')),
    ('S', T('9a') - .1, (JK, 168.0, .5), (TM, 88.0, {})),                                   # official board / celebrations
    ('F', T('9b') - .1, p('photofinish_historic'), (.5, .5)),
    ('S', a('Kishane', '9b'), (JK, 93.4, .5), (TM, 30.0, {})),
    ('F', a('rule', '9b'), p('finish_kalevan2018'), (.3, .5)),
    ('F', T('9c') - .1, p('barshim_tamberi_tokyo2021'), (.55, .4)),
    card('stopwatch', a('5', '9c'), 3.6),
    ('F', T('9d') - .1, p('photofinish_ricoh1964_a'), (.5, .5)),
    ('F', a('Felix', '9d'), p('felix_2021'), (.5, .35)),
    ('F', T('10a') - .1, p('thompson_paris2024_a'), (.5, .35)),
    card('worlds25'),
    ('F', T('10c') - .1, p('lyles_paris2024_b'), (.5, .4)),
]
SH = [s for s in SH if s[1] < DUR]
for k, s in enumerate(SH):                  # every card shot must end inside its clip
    if s[0] == 'F' and s[2].startswith('cards/'):
        t1 = SH[k + 1][1] if k + 1 < len(SH) else DUR; n = s[2][6:-4]
        if s[4] + (t1 - s[1]) > CARD(n)['dur'] + .05: raise SystemExit(f'CARD OVERRUN {n} {s[1]:.2f} {s[4] + t1 - s[1]:.2f} > {CARD(n)["dur"]}')
assert all(SH[i][1] < SH[i + 1][1] for i in range(len(SH) - 1)), [(x[1], y[1], y[2]) for x, y in zip(SH, SH[1:]) if x[1] >= y[1]]
