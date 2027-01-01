"""Voice parts for Trackflation. captions = the approved SCRIPT.md text; the clone text is the same words in the YouTube chat's spelling."""
import json,re
TAG="[casual Black Texas accent, talkin' to his boy, laid-back, words run together, regular voice, not proper] "
RAW=dict(re.findall(r'^\*\*([A-U])\*\* (.+)$',open('SCRIPT.md').read(),re.M))
i=RAW['B'].index('Then I ranked'); RAW['B1'],RAW['B2']=RAW['B'][:i].strip(),RAW['B'][i:].strip(); del RAW['B']
NUM=[('four by four','4x4'),('four by one','4x1')]
SPOKEN=[('2010', 'twenty ten'), ('2012', 'twenty twelve'), ('1964', 'nineteen sixty-four'), ('110 hurdles', 'one-ten hurdles'), ('3:08', 'three oh eight'), ('3:13', 'three thirteen'), ('3:11', 'three eleven'), ('1:48.2', 'one forty-eight two'), ('1:42', 'one forty-two'), ('1:56', 'one fifty-six'), ('40.66', 'forty sixty-six'), ('10.34', 'ten thirty-four'), ('9.94', 'nine ninety-four'), ('10.02', 'ten oh two'), ('10.18', 'ten eighteen'), ('8:57', 'eight fifty-seven'), ('8:34', 'eight thirty-four'), ('45.9', 'forty-five nine'), ('44.47', 'forty-four forty-seven'), ('47 flat', 'forty-seven flat'), ('13.46', 'thirteen forty-six'), ('12.98', 'twelve ninety-eight'), ('20.82', 'twenty eighty-two'), ('19.75', 'nineteen seventy-five'), ('4:04', 'four oh four'), ('3:57', 'three fifty-seven'), ('4:41', 'four forty-one'), ('4:27', 'four twenty-seven'), ('100', 'hundred'), ('200', 'two hundred'), ('400', 'four hundred'), ('800', 'eight hundred'), ('39', 'thirty-nine'), ('25', 'twenty-five'), ('17', 'seventeen'), ('Winnsboro', 'Winsburro')]

W=dict(the='da',that='dat',they='dey',their='dey',them='dem',this='dis',then='den',than='dan',these='dese',your='yo\'',there='dere',**{'with':'wit',"that's":"dat's"})
def vo(s):
    for a,b in SPOKEN: s=re.sub(r'(?<![\w:.])'+re.escape(a)+r'(?!\w)',b,s)
    f=lambda m:(lambda w,r: w if r is None else (r[0].upper()+r[1:] if w[0].isupper() else r))(m[0],W.get(m[0].lower()))
    return re.sub(r'(?<=[.] )([a-z])',lambda m:m[1].upper(),re.sub(r"[A-Za-z]+(?:'s)?",f,s))
ORDER=['A','B1','B2']+list('CDEFGHIJKLMNOPQRSTU')
CAPT=lambda s:re.sub('four by one','4x1',re.sub('four by four','4x4',re.sub(r'\b[Nn]umber (one|two|three|four|five|six|seven|eight|nine|ten)\b',lambda m:m[0][:7]+str('one two three four five six seven eight nine ten'.split().index(m[1])+1),s)))
P={k:{k:vo(RAW[k])} for k in ORDER}; V={k:TAG+P[k][k] for k in ORDER}; C={k:CAPT(RAW[k]) for k in ORDER}
if __name__=='__main__':
    json.dump(V,open('parts_yt.json','w'),indent=1); json.dump(C,open('captions.json','w'),indent=1)
    print({k:len(RAW[k].split()) for k in ORDER},sum(map(len,V.values()))); print('\n'.join(k+' '+P[k][k] for k in ORDER))
