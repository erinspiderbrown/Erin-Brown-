"""Erase-the-records shot list, shared by build_top.py and make_plan.py.
Mostly full-screen (owner, Dec 17, 2026): ('F', t, src, focus[, ss]) fills 1080x1920 with a high-res photo (>=1920 px on the crop, downscale
only), a 1080x1920 data scene or an archive card (cards/: sub-1080 prints shown at native size on a dark card, never enlarged).
('S', t, top, bottom) is the split: top = (1920x1080 clip, ss, x) cropped natively to 1080x960, bottom = (src, ss, extra)."""
from tl import T, at, st, en, DUR
B = 'broll/'
c = lambda i: B + 'dm_' + i + '.mp4'
p = lambda n: B + 'wc_' + n + '.jpg'
D3 = lambda n: '3d/out/' + n + '.mp4'
K = lambda n: 'cards/' + n + '.mp4'
MC, LD = c('x9qsy4a'), c('x93hxbe')                       # 1080p: Marca Tokyo 2025 roundup, Listin Diario Paulino/Koch
TK, GP, FT = c('x9qs5sg'), c('x29neq9'), c('x7npmv5')     # 720p (bottom only): Tokyo 400 final broadcast, AFP Geipel, France TV GDR explainer

def a(w, lab, d=0.0, pre=.1): return at(w, T(lab) + d) - pre

SH = [
    ('S', 0.0, (MC, 146.0, .5), (TK, 236.0, {})),                                   # hook: Tokyo 2025 400 m / finish
    ('F', st('oldest'), D3('oldest'), None),
    ('S', T('1b') - .1, (MC, 140.0, .5), (TK, 178.0, {})),
    ('F', a('something', '1b'), p('stasi_archive_files_v'), (.5, .5)),
    ('F', T('2a') - .1, K('krato'), None),
    ('F', a('oldest', '2a'), p('werro_euro2026_800final1_v'), (.5, .5)),
    ('F', st('helsinki'), D3('helsinki'), None),
    ('F', st('list80s'), D3('list80s'), None),
    ('F', T('2e') - .1, K('koch_d'), None),
    ('F', a('Eastern', '2e'), p('berlinwall_potsdamerplatz1989_v'), (.5, .5)),
    ('S', T('3a') - .1, (MC, 150.0, .5), (TK, 196.0, {})),
    ('F', a('1985', '3a'), K('koch_a'), None),
    ('F', T('4a') - .1, p('berlinwall_1989_18_v'), (.5, .5)),
    ('F', a('researchers', '4a'), p('stasi_file_document_v'), (.5, .5)),
    ('F', st('files'), D3('files'), None),
    ('S', T('4c') - .1, (LD, 16.2, .5), (GP, 12.0, {})),                             # Koch archive still (news) / AFP Geipel: "steroids disguised as vitamins"
    ('S', a('Some', '4c'), (MC, 104.0, .5), (FT, 66.0, {})),                          # France TV: syringe + medals
    ('F', T('4d') - .1, K('koch_b'), None),
    ('F', a('letter', '4d'), p('stasi_archive_files_v'), (.5, .5)),
    ('F', T('4e') - .1, p('berlinwall_1989_20'), (.5, .5)),
    ('F', a('conspiracy', '4e'), p('brandenburg_gate_1989_fortepan'), (.5, .5)),
    ('F', T('5a') - .1, K('koch_c'), None),
    ('F', T('5b') - .1, K('krato'), None),
    ('F', T('5c') - .1, p('berlinwall_1989_14_v'), (.5, .5)),
    ('S', a('positive', '5c'), (LD, 28.5, .5), (FT, 6.0, {})),
    ('S', T('5d') - .1, (MC, 118.0, .5), (TK, 300.0, {})),
    ('F', T('6a') - .1, p('berlinwall_1989_17_v'), (.5, .5)),
    ('F', st('plan'), D3('plan'), None),
    ('F', T('6d') - .1, p('radcliffe_berlin2011_v'), (.5, .4)),
    ('F', a('Even', '6d'), p('radcliffe_london2005'), (.5, .45)),
    ('F', T('6e') - .1, D3('list80s'), None, 16.0),                                   # the records list, all rows in
    ('F', st('tokyo'), D3('tokyo'), None),
    ('F', st('ghost400'), D3('ghost400'), None),
    ('S', T('7c') - .1, (MC, 154.0, .5), (p('paulino_bislett2024_400'), 0, {'focus': [.5, .5]})),
    ('F', a('lost', '7c'), D3('tokyo'), None, 7.0),
    ('F', st('werro'), D3('werro'), None),
    ('F', st('ghost800'), D3('ghost800'), None),
    ('S', T('8a') - .1, (MC, 162.0, .5), (TK, 440.0, {})),                            # Sydney hands to face / reaction
    ('F', a('clean', '8a'), K('koch_d'), None),
    ('F', T('8b') - .1, p('mclaughlin_mtsac2024_v'), (.5, .4)),
    ('F', a('Paulino', '8b'), p('paulino_bislett2024_400'), (.5, .5)),
    ('F', a('Werro', '8b'), p('werro_euro2026_800final3'), (.5, .45)),
    ('F', T('9a') - .1, p('mclaughlin_ncaa2018_v'), (.5, .4)),
    ('F', a('back', '9a'), K('koch_b'), None),
    ('F', T('9b') - .1, p('berlinwall_1989_08'), (.5, .5)),
    ('F', a('clean', '9b'), p('usa4x400_gold_paris2024'), (.5, .45)),
    ('F', T('9c') - .1, p('werro_zurich2026_presser09_v'), (.5, .4)),
    ('F', a('erase', '9c'), p('werro_zurich2026_07'), (.5, .45)),
    ('F', T('9d') - .1, p('werro_zurich2026_05_v'), (.5, .4)),
    ('F', a('clock', '9d'), D3('tokyo'), None, 6.0),
    ('S', T('10a') - .1, (MC, 168.0, .5), (TK, 458.0, {})),
]
assert all(SH[i][1] < SH[i + 1][1] for i in range(len(SH) - 1)), [(x[1], y[1], y[2]) for x, y in zip(SH, SH[1:]) if x[1] >= y[1]]
