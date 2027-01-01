"""Voice parts: "Every Lie Your Track Coach Told You, Ranked". YouTube chat's voice recipe. part -> shot label -> clone text; captions are derived (normal spelling, digits). No names are spoken."""
import json,re
TAG="[casual Black Texas accent, talkin' to his boy, laid-back, words run together, regular voice, not proper] "
P={
"A":{"01":"Yo' track coach been lyin' to you since da first day of practice, and I'm finna rank every single lie, from da ones dat's kinda funny to da one dat can cost you a scholarship.",
 "02":"And number one, I promise somebody in dese comments still mad about it. And stay to da end, 'cause da athletes ain't innocent neither, and I'm finna tell on myself."},
"B":{"03":"Number ten. We got a light day today. Okay, so why is it cones out? Why you got da stopwatch? Why da distance kids lookin' at us like dey sorry for us?",
 "04":"It ain't never been a light day in da history of track. A light day is six two hundreds, and he call it light 'cause it was eight on Monday."},
"C":{"05":"Number nine. Last one, fast one. So you empty da tank. You see Jesus around da curve, you layin' on da track, you can't feel yo' face. And den he look at da watch and say, aight, one more.",
 "06":"One more? You just said last one. And it's always 'cause one dude jogged it, and now all twelve of us gotta pay for what he did."},
"D":{"07":"Number eight. Don't worry about da time, I ain't even timin' dis one. And he got his hand in his pocket. What's in yo' pocket, coach? You cross da line and he go, hm. Dat's it, just hm.",
 "08":"And den two weeks later in da middle of a argument he hit you wit', well, you ran twenty-four six on dat third one. So you was timin' it."},
"E":{"09":"Number seven. Go cool down and flush dat lactic acid out so you won't be sore tomorrow. Dat one ain't even his fault, somebody lied to him first. 'Cause most of dat lactic is out yo' blood in about a hour, whether you jog or go lay down in da grass.",
 "10":"You sore da next day 'cause you beat yo' muscles up. So go ahead and cool down, but you still walkin' down dem stairs backwards in da mornin'."},
"F":{"11":"Number six. Cross country gon' help yo' hundred. No it ain't. He need five people to score in cross country and he got four. Dat's what dat is. You a sprinter, you got out of breath tyin' yo' shoe, and now you three miles deep in da woods in October gettin' passed by a kid wit' a inhaler.",
 "12":"And you know what dat did for yo' start? Nothin'. But da team got to score."},
"G":{"13":"Number five. I just need you for one race. I know dis one personal. My tenth grade year, district meet, I'm tryin' to go to state in da two hundred and da four hundred. My coach put me in da four hundred and every relay we had. All of 'em.",
 "14":"I run da four by one, I run da four by two, I go win da four hundred, and he walk up to me talkin' about, get ready for da four by four."},
"H":{"15":"And we went at it right dere in da middle of da field in front of everybody. One race turned into my whole Saturday.",
 "16":"So before I get in da top four, go to da comments and put da one yo' coach used to say. And if you a coach and you watchin' dis, you put yours down dere too, 'cause we know you know."},
"I":{"17":"Number four. Everybody got a fair shot at da four by four. No dey don't. Dat lineup been done since August. It's three dudes dat's locked in, and one spot he got everybody fightin' over.",
 "18":"And you can beat somebody at practice all week, and den da heat sheet come out and it's da same four names from last year. And he tell you, we went wit' experience. How I'm supposed to get experience if I'm holdin' everybody sweats?"},
"J":{"19":"Number three. Trust da process, we peak in May. Now dis one can be true, dat's what make it dangerous. A good coach can show you da plan. He can tell you why you slow in February and what's changin' in April. But some of 'em ain't got no process.",
 "20":"You run slow in March, trust da process. You run slow in April, trust da process. Now it's May, you still slow, and he tell you, we buildin' for next year. I'm a senior, coach."},
"K":{"21":"Number two, and I ain't gon' joke too much on dis one. You ain't hurt, you just sore. Sometimes he right, 'cause we be fakin'. But sore is both yo' legs feelin' heavy for a couple days. If it's one spot, and it's sharp, and it's worse every time you run on it, dat ain't sore."},
"L":{"22":"Dat's how people end up runnin' on a stress fracture and missin' da whole season. And da coach gon' have another four hundred runner next year. You ain't gettin' another shin. So go tell yo' mama and get it looked at."},
"M":{"23":"And number one, da biggest lie in track and field. I been talkin' to some colleges about you. Which ones? What's da coach name? Show me da email.",
 "24":"'Cause it's kids dat sat dere dey whole senior year waitin' on a phone call, and dat man ain't never called nobody. And by da time dey find out, it's May, and da money gone."},
"N":{"25":"And dat's why I ain't wait on nobody. I was in da tenth grade runnin' forty-nine, and I took my S A T and started emailin' college coaches myself. My times, my test scores, everything. And some of 'em loved me, and one of 'em told me I was too slow and I could walk on.",
 "26":"And I still ended up runnin' Division One."},
"O":{"27":"So if you in high school right now, tonight, go send ten emails. Don't let nobody else be in charge of yo' future, especially not somebody dat told you it was a light day."},
"P":{"28":"Now I gotta be fair, 'cause we lied to dem too. My first year of college I had a four hundred on Saturday and he wanted me to run another one on Sunday. So I text him three in da mornin', coach, I got food poisonin', I done threw up twice. And he was nice about it. He said get some rest, make sure you drink some water."},
"Q":{"29":"Next thing you know I'm at da football game wit' a cowboy hat on, swingin' a towel, and E S P N put me on TV. He sent me da clip."},
"R":{"30":"So here's how I see it. Da good ones lie to get one more rep out of you, 'cause if he told you da truth, you'd have went home. Da bad ones lie so you don't ask no questions.",
 "31":"And you can tell which one you got real easy. Ask him why. A good coach gon' explain it to you. A bad one gon' tell you to get back on da line."},
"S":{"32":"So what's da biggest lie yo' track coach ever told you? Put it down below in da comments, and tag him in it if you graduated already. If you still on da team, don't do dat. You got practice tomorrow."},
}
N=[("four by one","4x1"),("four by two","4x2"),("four by four","4x4"),("Number ten","Number 10"),("Number nine","Number 9"),("Number eight","Number 8"),("Number seven","Number 7"),("Number six","Number 6"),("Number five","Number 5"),("Number four","Number 4"),("Number three","Number 3"),("Number two","Number 2"),("number one","number 1"),("top four","top 4"),("six two hundreds","six 200s"),("all twelve","all 12"),("twenty-four six","24.6"),("yo' hundred","your 100"),("tenth grade","10th grade"),("da two hundred","the 200"),("four hundred","400"),("forty-nine","49"),("ten emails","10 emails"),("three in da mornin'","3 in the morning"),("S A T","SAT"),("E S P N","ESPN"),("A argument","An argument"),("a argument","an argument"),("a hour","an hour"),("a inhaler","an inhaler"),("dere dey whole","there their whole")]
W={"da":"the","dat":"that","dat's":"that's","dey":"they","den":"then","dis":"this","dese":"these","dem":"them","dere":"there","dan":"than","wit'":"with","yo'":"your"}
def cap(s):
    for a,b in N: s=re.sub(r'(?<![A-Za-z])'+re.escape(a),b.replace('\\','\\\\'),s)
    def f(m): w=m[0]; r=W.get(w.lower()); return w if r is None else (r.capitalize() if w[0].isupper() else r)
    return re.sub(r"[A-Za-z]+(?:'s|')?",f,s)
V={k:TAG+' '.join(v.values()) for k,v in P.items()}; C={l:cap(s) for v in P.values() for l,s in v.items()}
if __name__=='__main__':
    json.dump(V,open('parts_yt.json','w'),indent=1); json.dump(C,open('captions.json','w'),indent=1)
    print({k:sum(len(x.split()) for x in v.values()) for k,v in P.items()})
    print(sum(len(x.split()) for x in C.values()),'words',sum(map(len,V.values())),'chars'); print('\n'.join(C.values()))
