"""Caption fixes for the ElevenLabs narration (whisper medium.en on work/voice_14.wav -> words_final.json)."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(f'{H}/work/words_raw.json'))
MERGE = {('203', '-30,'): '2:03:30,', ('203', '-30.'): '2:03:30.', ('211', '-41,'): '2:11:41,', ('213', '-32,'): '2:13:32,',
         ('59', '-12'): '59:12', ('101', '-36.'): '1:01:36.', ('14', '-23'): '14:23', ('203', '-11,'): '2:03:11,', ('203', '-11.'): '2:03:11.',
         ('203', '-40.'): '2:03:40.', ('201', '-48'): '2:01:48', ('204', '-43.'): '2:04:43.', ('2', '.2'): '2.2K',
         ('y', "'all"): "y'all"}
FIX = {'All': 'Aight,', 'right,': None, 'Yassine': 'Yaseen', 'Yassine,': 'Yaseen,', 'Yassine.': 'Yaseen.', "Yassine's": "Yaseen's",
       'Abdallah,': 'Abdalla,', 'Dariba': 'Deriba', 'Dariba,': 'Deriba,', 'Niebret': 'Nibret', 'Melok,': 'Melak,', 'Melok': 'Melak',
       "Melok's": "Melak's", 'Faye': 'Feyisa', 'Samulu,': 'Mulu,', 'Connor': 'Conner', 'Mance,': 'Mantz,', '614': '6:14', '635.': '6:35.',
       '6th,': '6,', '6th.': '6.', 'marathon,': 'Marathon,', 'Nibrat': 'Nibret', 'Yasin,': 'Yaseen,', 'Yasin': 'Yaseen',
       'Yasin.': 'Yaseen.', "Yasin's": "Yaseen's", '211': '2:11', '203.': '2:03.'}
W = []
i = 0
while i < len(R):
    x = dict(R[i]); nx = R[i + 1] if i + 1 < len(R) else None
    if nx and (x['w'], nx['w']) in MERGE:
        W.append({'w': MERGE[(x['w'], nx['w'])], 's': x['s'], 'e': nx['e']}); i += 2; continue
    if x['w'] == '211' and nx and nx['w'] == '-203.':      # he says "two eleven to two oh three"
        mid = round((x['e'] + nx['s']) / 2, 2)
        W += [{'w': '2:11', 's': x['s'], 'e': mid}, {'w': 'to', 's': mid, 'e': nx['s']}, {'w': '2:03.', 's': nx['s'], 'e': nx['e']}]; i += 2; continue
    if x['w'] in FIX:
        if FIX[x['w']] is None: W[-1]['e'] = x['e']; i += 1; continue
        x['w'] = FIX[x['w']]
    W.append(x); i += 1
json.dump(W, open(f'{H}/words_final.json', 'w'))
print(' '.join(w['w'] for w in W))
