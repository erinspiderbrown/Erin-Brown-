"""Voice parts: "Every Track Beef, Ranked By Who Really Won". YouTube chat's voice recipe. part -> shot label -> clone text; captions.json has normal spelling.
No countries or foreign cities in the voice (accent drift): those go on screen. Hard names stay on screen (Bednarek, Ingebrigtsen, Jefferson-Wooden)."""
import json,re
TAG="[casual Black Texas accent, talkin' to his boy, laid-back, words run together, regular voice, not proper] "
P={
"A":{"01":"Kenny put both hands on Noah Lyles right after da finish line, on national TV, and dat ain't even da pettiest thing on dis list.",
 "02":"Seven track beefs, and I went and pulled da results on every one, 'cause anybody can win a argument on a podcast. I only care about who was in front when dey crossed da line. And da last one, da winner gon' make somebody throw dey phone."},
"B":{"03":"Startin' at seven wit' da fakest one, Noah Lyles and Tyreek Hill. Tyreek tell da whole world he can beat da Olympic champion. So Noah win a sixty indoors, rip his bib off, and it's a sign under dere sayin' Tyreek could never.",
 "04":"Den Tyreek go run a ten one five, which is movin' for a football player, and he hold up his own sign sayin' Noah could never. Dey had a date and everything. And da race got canceled. Two grown men did arts and crafts at each other for months and ain't nobody run a step."},
"C":{"05":"Six, Noah again, and dis time he picked a fight wit' da whole N B A. He said dey win da finals and put world champion on dey hat, and he asked 'em, world champion of what?",
 "06":"K D wrote, somebody help dis brother. Draymond jumped in. Aaron Gordon said he'd smoke him in da two hundred. Aaron Gordon! Six foot eight, wit' knees dat sound like bubble wrap.",
 "07":"And da next summer Noah go win da Olympic hundred by five thousandths of a second. So he da world champion and da Olympic champion, and he ain't need nobody to pass him da ball. Give dat one to Noah."},
"D":{"08":"Five is Fred Kerley against everybody wit' a pulse. Fred went on a podcast and said Noah really not on his level. Noah said he perfectly fine wit' dat, 'cause he got gold. And da record back him up, 'cause when dem two raced in da hundred and da two, Noah was up eight to two.",
 "09":"Den Fred miss three drug tests and get two years. So he go to da steroid Olympics, say he ain't takin' nothin', win da hundred in nine ninety-seven, and tell da other dudes dey need to get on dat stuff a little bit more. Said he was dere to disrespect da field.",
 "10":"Now he lost da beef wit' Noah, ain't no way around it. But dey gave dat man two hundred and fifty thousand dollars for bein' rude, so I can't call him a loser neither."},
"E":{"11":"Four gon' get me in trouble. Sha-Care-ree and Melissa. Same coach, same practice, and ain't neither one of 'em ever called it beef, dat's da internet. But Sha-Care-ree used to own dis. She won da first seven finals dey ever ran against each other.",
 "12":"Den Melissa woke up one day and chose violence. Dis Fourth of July dey side by side, Sha-Care-ree reachin' for da tape, Melissa lean, and she get it by one hundredth. And she get on da mic and say, I wanted it more, so I got it.",
 "13":"To yo' own trainin' partner! Somebody gotta ride home wit' dat. And in September she beat her again, ten sixty-two to ten seventy-six. Melissa got dis one, and practice gotta be real quiet."},
"F":{"14":"Three is Sha-Care-ree against a whole island. Twenty twenty-one, first big race back after dat suspension, and she finish dead last. Ninth out of nine. And da top three was all from da same island.",
 "15":"And she stood dere, just got dusted by eight people, and told da camera, count me out if you want to. And da internet did. Dey cooked her for two years.",
 "16":"So two years go by and she at da world championships, stuck way out in lane nine where can't nobody even see you. And she run ten sixty-five and beat two of da same ladies dat dusted her dat day.",
 "16b":"And she told 'em, I'm not back, I'm better. Now dey did get her back at da worlds last year, I'ma keep it real. But when everybody was watchin' to see if she could do it, she went and did it."},
"G":{"17":"Two is da best one, and it's distance runners. Stay wit' me. Dese skinny dudes is mean. Yakab got beat at da worlds by Josh Kurr, and when dey asked him about it he called Josh just da next guy.",
 "18":"So Josh go on a podcast and say da man got a big ego and a whole lotta yes-men. Den Josh break da indoor two mile record, and Yakab say he would've beat him in dat race blindfolded. Blindfolded! He'd have ended up in da concession stand.",
 "19":"Den dey get to da Olympics, and dem two so busy watchin' each other dat a whole 'nother dude come up da inside and take da gold. Josh got second. Yakab got fourth."},
"H":{"20":"And dis year Yakab called da whole field a bunch of cowards. One week later him and Josh supposed to run each other for a hundred and fifty thousand dollars, and Yakab pulled out da day before. Now he did have surgery on his Achilles dis year, so I'ma be fair.",
 "21":"But man, you can't be callin' people cowards and den pull out on Instagram da next week. So Josh lined up without him, won da race, and took dat whole check home.",
 "21b":"Yakab still got da better record if you count every race dey ever ran, eleven to three. But since dis beef started, da worlds and den da Olympics, Josh was in front both times."},
"I":{"22":"And dat leave Noah and Kenny. Twenty twenty-five nationals, da two hundred, Kenny got da lead, and Noah run him down, turn his whole head, and stare at him right dere at da line. So Kenny shoved him in da back, two hands.",
 "23":"Den he told him on live TV, if you got a problem, I expect a call. He was ready to fight and he still wanted it scheduled. Seven weeks later dey line up at da worlds, and Noah beat him again, by six hundredths. And dey say dey squashed it after dat shove, had a long talk and everything."},
"J":{"24":"And Noah went on a interview and said, every time he beat me, he losin'. And I hated dat, 'cause he right. Kenny beat Noah at two different Olympics, and both times somebody else was in front of 'em. Dat man won da beef twice and still went home wit' silver.",
 "25":"Dis summer, same thing. Noah run nine seventy-nine at nationals, Kenny get third. So you thinkin' dis one over wit'. It's Noah, turn da video off."},
"K":{"26":"But den Noah pulled up hurt in da two hundred, and in September dey had da first ever Ultimate Championship, da most money track ever put up. And Noah sittin' in da stands, hurt. And Kenny go win da hundred in nine eighty-five.",
 "27":"Come back da next day and win da two hundred in nineteen fifty-two. Dat's da exact same time Noah beat him wit' at da worlds. No silver. Two golds, a hundred and fifty thousand dollars apiece."},
"L":{"28":"So Noah won every race dat came wit' a stare, and Kenny got da check. And I'm givin' it to Kenny. Da man been hearin' silver jokes his whole career, and da biggest payday dey ever had, he took both of 'em.",
 "29":"I know Noah fans is already typin', he was hurt, it don't count. Go 'head and type it, I'll be down dere readin'. And tell me which beef I left off, 'cause Noah probably started another one while you was watchin' dis."},
}
MERGE={"A":[["01","02"]],"C":[["05","06"],["07"]],"J":[["24","25"]]}      # which shot labels share one voice take
P={(k if len(g)==1 else f"{k}{n+1}"):{l:v[l] for l in q} for k,v in P.items() for g in [MERGE.get(k) or [[l] for l in v]] for n,q in enumerate(g)}
N=[("dey phone","their phone"),("dey hat","their hat"),("a argument","an argument"),("a interview","an interview"),("N B A","NBA"),("K D","KD"),("Sha-Care-ree","Sha'Carri"),("Yakab","Jakob"),("Josh Kurr","Josh Kerr"),
 ("ten one five","10.15"),("two hundred and fifty thousand dollars","$250,000"),("a hundred and fifty thousand dollars","$150,000"),("nine ninety-seven","9.97"),("nine seventy-nine","9.79"),("nine eighty-five","9.85"),("nineteen fifty-two","19.52"),
 ("ten sixty-two","10.62"),("ten seventy-six","10.76"),("ten sixty-five","10.65"),("Twenty twenty-one","2021"),("Twenty twenty-five","2025"),("first seven hundred meter finals","first seven 100-meter finals"),("da hundred and da two","the 100 and the 200"),("da two hundred","the 200"),("da hundred","the 100"),("Olympic hundred","Olympic 100"),
 ("lane nine","lane 9"),("Lane nine","Lane 9"),("two mile","2-mile"),("eight to two","8 to 2"),("eleven to three","11 to 3"),("a sixty indoors","a 60 indoors"),("Six foot eight","6'8\""),("Ninth out of nine","9th out of 9"),("Seven track beefs","7 track beefs"),
 ("Startin' at seven","Starting at 7"),("Six, Noah","6, Noah"),("Five is","5 is"),("Four gon'","4 gon'"),("Three is","3 is"),("Two is da","2 is the"),("hisself","himself")]
W={"da":"the","dat":"that","dat's":"that's","dey":"they","den":"then","dis":"this","dese":"these","dem":"them","dere":"there","dan":"than","wit'":"with","yo'":"your"}
def cap(s):
    for a,b in N: s=re.sub(r'(?<![A-Za-z])'+re.escape(a)+r'(?![A-Za-z])',b.replace('\\','\\\\'),s)
    def f(m): w=m[0]; r=W.get(w.lower()); return w if r is None else (r.capitalize() if w[0].isupper() else r)
    return re.sub(r"[A-Za-z]+(?:'s|')?",f,s)
V={k:TAG+' '.join(v.values()) for k,v in P.items()}; C={l:cap(s) for v in P.values() for l,s in v.items()}
if __name__=='__main__':
    json.dump(V,open('parts_yt.json','w'),indent=1); json.dump(C,open('captions.json','w'),indent=1)
    print({k:len(v[len(TAG):].split()) for k,v in V.items()},sum(map(len,V.values()))); print('\n'.join(l+' '+x for l,x in C.items())); print('\n'.join(V.values()))
