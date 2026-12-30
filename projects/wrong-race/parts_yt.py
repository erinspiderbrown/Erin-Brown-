"""Voice parts: "Every Event Switch, Ranked By How Bad It Went". YouTube chat's voice recipe. part -> shot label -> clone text; captions.json has normal spelling."""
import json,re
TAG="[casual Black Texas accent, talkin' to his boy, laid-back, words run together, regular voice, not proper] "
P={
"A":{"01":"Usain Bolt ran a eight hundred one time, and he lost to somebody sellin' dey car. I'm so serious. And dat ain't even number one on dis list.",
 "02":"Dese is eight runners who got put in da wrong race, and I ranked 'em by how bad it went. It start off good, 'cause a couple of 'em found out dey was in da wrong event dey whole life. Den it get real ugly. And if yo' coach ever looked at you and said, hey, I need you in da four by four, dis one for you."},
"B":{"03":"Number eight, da four hundred runner in da hundred. Dat's Fred Kerley. Dis man already ran a forty-three in da four hundred, he set, and den he tell everybody he runnin' da hundred now. And da internet cooked him. Everybody a coach in da comments, talkin' 'bout he throwin' his career away.",
 "04":"So he go get silver at da Olympics in nine eighty-four. Next year he win da whole world championship. So he left da event dat make you throw up, and went to da one dat's over in nine seconds, and got better. Dat ain't da wrong race, dat's a man who finally got some sense."},
"C":{"05":"Seven, da eight hundred runner in da four by four. Now at yo' school, dis da kid da coach throw in 'cause somebody ain't show up. But at da Olympics in twenty twenty-one, dey gave da last leg to Uh-thing Moo, nineteen years old, and she had just won da eight hundred. And look who else on da team. Sydney. Allyson Felix. Legends.",
 "06":"And da eight hundred girl ran da fastest leg outta all of 'em. Forty-eight thirty-two. Over a whole second faster dan anybody else on dat team, and dey won by more dan three seconds. So be nice to yo' eight hundred runners. Dey ain't slow, dey just make bad decisions."},
"D":{"07":"Six, da two hundred runner in da four by four. My boy from Botswana win da Olympic two hundred, and two days later his country need him on da anchor. And he run forty-three oh four. Dat's da fastest leg anybody ran in dat whole race, and it ain't even his event.",
 "08":"And dey still lost, by one tenth, to da USA. But next year dey lined up again at da worlds, and dey beat us by seven hundredths. So shout out to dem, but I ain't happy about it."},
"E":{"09":"Five, da hurdler in da eight hundred. Dis lady was winnin' everything in da four hundred hurdles, two world titles, and she woke up one day and said, you know what, I want da eight hundred. Nobody do dat on purpose. Dat's like quittin' a good job to go work outside.",
 "10":"First one she ever ran as a pro, one fifty-nine. Den she get bronze at da Europeans in one fifty-five. Den third again at da Ultimate Championship. So it's workin'. But she went from first place every week to third place and more pain. So I had to put her in da middle."},
"F":{"11":"Now four is where it start goin' bad, and it's da one everybody been through. Da hundred runner in da four by four. You know how dat go. First two hundred, you feel like Michael Johnson. Den you hit dat last turn and somebody put a refrigerator on yo' back.",
 "12":"Dey did it to Noah Lyles, at da world indoors. And people was mad before he even ran. Fred Kerley said dey was playin' favorites. But look, Noah got da baton in first place, and he handed it off in first place. Forty-five six.",
 "13":"Den da anchor got caught right at da line, and USA lost by six hundredths. And Noah ain't even have da stick no more! He did his job, still went home wit' silver, and half of y'all still gon' say it's his fault. Dat's why it's number four. You can't win wit' dis one."},
"G":{"14":"Three, da miler in da half marathon. Yakab. Olympic champion, just won a big fifteen hundred on a Friday night. And dat Sunday he said, let me go run thirteen miles right quick, wit' da best road runners in da world.",
 "15":"And for six miles he right dere wit' 'em. He go through ten K in twenty-seven twenty-seven, and dat's his country's record. And right after dat his body said, no sir. He stopped. In da middle of da street. And dem dudes just kept goin'.",
 "16":"And he still had seven miles left! Dat's da worst part, you can't even go home, yo' car at da finish line. He got thirty-fourth, more dan five minutes behind, and laid down flat on his back in da road. He said if it wasn't for da crowd, he never woulda finished."},
"H":{"17":"Two, da sprinter in da eight hundred. Here go Bolt. Fastest man dat ever lived, retired, and a car company pay him to run two laps. Before da race he said his best was two oh five, and if he put some spikes on, he'd go under two minutes.",
 "18":"He came through da first lap in seventy-four seconds. My auntie seen dat and started stretchin'. And he finished in about two forty. And da person he was racin' wasn't even on da track. It was a customer, on dey phone, tryin' to get a offer on dey car. And dey beat him by three seconds.",
 "19":"Now it was a commercial, he was havin' fun, he got paid. But I don't wanna hear no more about Bolt coulda ran dis and Bolt coulda ran dat. We seen da eight hundred. Leave it alone."},
"I":{"20":"And number one. Da shot putter in da hurdles. Dis a real race, at da European team championships. Belgium had two hurdlers get hurt, and if nobody run, da whole team get disqualified. So dey need a body. And da lady who throw da shot put raised her hand.",
 "21":"So da gun go off, and dem girls gone. And she just jog up to da first hurdle, and step over it. Like it's a baby gate. Den she go to da next one, and step over dat one too. All ten of 'em.",
 "22":"Da winner ran thirteen twenty-two. She ran thirty-two eighty-one. Da winner coulda ran it, got her sweats on, and came back to watch da end. And dis lady came across dat line wit' da biggest smile, and all dem other girls showed her love."},
"J":{"23":"So dat's da worst race on dis list by a mile, and she da only one I'd want on my team. 'Cause half of y'all won't even run da four by four when coach ask nice. You start limpin' as soon as he pick up dat clipboard.",
 "24":"So tell me, what's da worst race yo' coach ever put you in, and what did you run? Don't lie about da time neither. And if you a thrower and you ever ran da hurdles, you go first."},
}
MERGE={"A":[["01","02"]],"H":[["17"],["18"],["19"]],"J":[["23","24"]]}
P={(k if len(g)==1 else f"{k}{n+1}"):{l:v[l] for l in q} for k,v in P.items() for g in [MERGE.get(k) or [[l] for l in v]] for n,q in enumerate(g)}
N=[("Seven, da","7, da"),("Six, da","6, da"),("a eight hundred one","an 800 one"),("sellin' dey car","sellin' their car"),("on dey phone","on their phone"),("on dey car","on their car"),("wrong event dey whole","wrong event their whole"),("a offer","an offer"),
("four by four","4x4"),("ran a forty-three in","ran a 43 in"),("da four hundred","the 400"),("da eight hundred","the 800"),("yo' eight hundred","your 800"),("da two hundred","the 200"),("Olympic two hundred","Olympic 200"),("First two hundred","First 200"),("da hundred","the 100"),("Da hundred","The 100"),
("nine eighty-four","9.84"),("nine seconds","9 seconds"),("twenty twenty-one","2021"),("Uh-thing Moo","Athing Mu"),("nineteen years","19 years"),("Forty-eight thirty-two","48.32"),("dan three seconds","than 3 seconds"),("forty-three oh four","43.04"),
("one fifty-nine","1:59"),("one fifty-five","1:55"),("Forty-five six","45.6"),("Yakab","Jakob"),("fifteen hundred","1500"),("thirteen miles","13 miles"),("six miles","6 miles"),("ten K","10K"),("twenty-seven twenty-seven","27:27"),("seven miles","7 miles"),("thirty-fourth","34th"),("five minutes","5 minutes"),
("two oh five","2:05"),("two minutes","2 minutes"),("seventy-four seconds","74 seconds"),("two forty","2:40"),("by three seconds","by 3 seconds"),("thirteen twenty-two","13.22"),("thirty-two eighty-one","32.81"),
("Number eight","Number 8"),("Seven, da","7, the"),("Six, da","6, the"),("Five, da","5, the"),("four is where","4 is where"),("number four","number 4"),("Three, da","3, the"),("Two, da","2, the"),("number one","number 1"),("is eight runners","is 8 runners"),("outta","out of")]
W={"da":"the","dat":"that","dat's":"that's","dey":"they","den":"then","dis":"this","dese":"these","dem":"them","dere":"there","dan":"than","wit'":"with","yo'":"your"}
def cap(s):
    for a,b in N: s=re.sub(r'(?<![A-Za-z])'+re.escape(a)+r'(?![A-Za-z])',b.replace('\\','\\\\'),s)
    def f(m): w=m[0]; r=W.get(w.lower()); return w if r is None else (r.capitalize() if w[0].isupper() else r)
    return re.sub(r"[A-Za-z]+(?:'s|')?",f,s)
V={k:TAG+' '.join(v.values()) for k,v in P.items()}; C={l:cap(s) for v in P.values() for l,s in v.items()}
if __name__=='__main__':
    json.dump(V,open('parts_yt.json','w'),indent=1); json.dump(C,open('captions.json','w'),indent=1)
    print({k:len(v[len(TAG):].split()) for k,v in V.items()},sum(map(len,V.values()))); print('\n'.join(l+' '+x for l,x in C.items())); print('\n'.join(V.values()))
