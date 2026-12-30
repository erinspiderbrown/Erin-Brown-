"""Voice parts for Trackflation. captions = the approved SCRIPT.md text; the clone text is the same words in the YouTube chat's spelling."""
import json,re
TAG="[casual Black Texas accent, talkin' to his boy, laid-back, words run together, regular voice, not proper] "
RAW=dict(re.findall(r'^\*\*([A-U])\*\* (.+)$',open('SCRIPT.md').read(),re.M))
i=RAW['B'].index('Same meet,'); RAW['B1'],RAW['B2']=RAW['B'][:i].strip(),RAW['B'][i:].strip(); del RAW['B']
NUM=[('four by four','4x4'),('four by one','4x1')]
SPOKEN=[('2010','twenty ten'),('2012','twenty twelve'),('2019','twenty nineteen'),('1964','nineteen sixty-four'),('110 hurdles','one-ten hurdles'),('6-11','six eleven'),('10.61','ten sixty-one'),('10.66','ten sixty-six'),('10.02','ten oh two'),('10.18','ten eighteen'),('40.93','forty ninety-three'),
 ('47.5','forty-seven five'),('45.21','forty-five twenty-one'),('45.30','forty-five thirty'),('48.5','Forty-eight five'),('47 flat','forty-seven flat'),('4:13','four thirteen'),('4:05','four oh five'),('3:15','three fifteen'),('8:45','eight forty-five'),('9:13','nine thirteen'),('1:57','one fifty-seven'),('1:53','one fifty-three'),('1:55','one fifty-five'),('1:56','one fifty-six'),
 ('1.7','one point seven'),('300','three hundred'),('100','hundred'),('200','two hundred'),('400','four hundred'),('800','eight hundred'),('61','sixty-one'),('65','sixty-five'),('39','thirty-nine'),('Winnsboro','Winsburro'),('Olympics','Olympics')]
W=dict(the='da',that='dat',they='dey',their='dey',them='dem',this='dis',then='den',than='dan',these='dese',your='yo\'',there='dere',**{'with':'wit',"that's":"dat's"})
def vo(s):
    for a,b in SPOKEN: s=re.sub(r'(?<![\w:.])'+re.escape(a)+r'(?!\w)',b,s)
    f=lambda m:(lambda w,r: w if r is None else (r[0].upper()+r[1:] if w[0].isupper() else r))(m[0],W.get(m[0].lower()))
    return re.sub(r"[A-Za-z]+(?:'s)?",f,s)
ORDER=['A','B1','B2']+list('CDEFGHIJKLMNOPQRSTU')
CAPT=lambda s:re.sub('four by one','4x1',re.sub('four by four','4x4',re.sub(r'\b[Nn]umber (one|two|three|four|five|six|seven|eight|nine|ten)\b',lambda m:m[0][:7]+str('one two three four five six seven eight nine ten'.split().index(m[1])+1),s)))
P={k:{k:vo(RAW[k])} for k in ORDER}; V={k:TAG+P[k][k] for k in ORDER}; C={k:CAPT(RAW[k]) for k in ORDER}
if __name__=='__main__':
    json.dump(V,open('parts_yt.json','w'),indent=1); json.dump(C,open('captions.json','w'),indent=1)
    print({k:len(RAW[k].split()) for k in ORDER},sum(map(len,V.values()))); print('\n'.join(k+' '+P[k][k] for k in ORDER))
