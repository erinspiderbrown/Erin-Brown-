"""Voice parts: "I Ranked the Dumbest Ways to Lose a Race". YouTube chat's voice recipe. part -> shot label -> clone text; captions are derived (normal spelling, digits). Writes parts_yt.json + captions.json.
Names: only plain American ones are spoken (Kenny, Christian, Carson, Joshua, Molly Huddle, Emily); everybody else is "dis man / dis lady" and the name goes on screen."""
import json,re
TAG="[casual Black Texas accent, talkin' to his boy, laid-back, words run together, regular voice, not proper] "
P={
"A":{"01":"You can run da best race of yo' life and still lose it doin' somethin' dumb, so I'm rankin' da ten dumbest ways to lose a race, from ten all da way down to one.",
 "02":"And everybody on here can really run, dat's what make it worse. And I already know one of dese is you, 'cause I seen you do it at da district meet."},
"B":{"03":"Number ten, stop before da line. Dis man got a Olympic medal, he way out in front in a cross country race, and he see da signs and think dat's da finish, so he just quit runnin', ten meters short.",
 "04":"And da dude in second come up on him, and instead of takin' it, he pointed at da line and made him go win it. Now if dat was yo' teammate behind you, you winnin'? Nah. He gone, and he already posted it."},
"C":{"05":"Number nine, follow da motorcycle. Big city marathon, da leaders like fifteen miles in, and da bike in front of 'em turn off da course, and dey just went wit' it. Six of da best runners in da race, runnin' down da wrong street behind a man on a motorcycle.",
 "06":"Dey lost about two minutes. And da local dude dat was a minute behind 'em stayed on da road and won da whole thing. So next time you gettin' dropped, just stay back dere, somebody might get lost."},
"D":{"07":"Number eight, don't sign up. Dis lady done ran ten ninety-three in da hundred, she make it all da way to da Olympics, and she find out her name ain't on da list. Nobody put her in da race.",
 "08":"She said her federation messed up, and da federation said dey did sign her up and dey don't know how her name went missin'. So she lost da Olympic hundred and ain't never got in da blocks. And you mad 'cause yo' coach put you in da four by four."},
"E":{"09":"Number seven, da U.S. men and dat baton. Four of da fastest dudes alive, and all dey gotta do is hand each other a stick. Last Olympics, my man Kenny took off too early, Christian ran up in his back, and by da time he got it dey was out da zone. Disqualified.",
 "10":"Dat made eleven times since ninety-five dey done dropped it, got thrown out, or had it took back, and dat's just da Olympics and worlds. I seen seventh graders pass dat stick wit' one shoe untied. Dey had years to practice handin' somebody a stick."},
"F":{"11":"Number six, don't know how to count. Dis man leadin' a five K, he come around, he throw his hands up, he pull off da track, he happy. And everybody behind him just kept runnin', 'cause it was a whole lap left.",
 "12":"So now he gotta get back in, and he finished tenth, in thirteen oh nine. He threw hisself a party in da middle of da race and still ran thirteen oh nine. Yo' five K best is nineteen minutes and you ain't stop for nothin'."},
"G":{"13":"Now before I get to da top five, put yo' dumbest loss in da comments. And don't lie on it neither, say what really happened, 'cause yo' teammates gon' be in dere too."},
"H":{"14":"Number five, put yo' arms up at mile twenty-six. Dis was da Delaware Marathon dis year. Carson got da lead, he can see da finish line, he slow down and put his arms up. And here come Joshua, flyin', and he took it by less dan a second.",
 "15":"Now some folks say Carson wasn't even showin' off, he was just dead tired, and I can believe dat. But dat's two hours and forty-three minutes of runnin', and you lost by less time dan it take to sneeze. Just keep runnin' 'til da road stop."},
"I":{"16":"Number four, grab da flag. Twelve miles of race walkin', and she got da bronze medal wrapped up. She already got da flag around her neck, she smilin', and it's about five meters left. And homegirl in da blue come walkin' past her like she late for work.",
 "17":"Dey gave both of 'em da same exact time, one twenty-eight forty-eight. One of 'em got a medal and da other one got a flag. And I know how you is, you be pointin' at yo' mama in da stands wit' thirty meters to go."},
"J":{"18":"Number three, wave at da crowd. Dis a Oregon dude, at home, at Hayward Field, winnin' da steeplechase, and he comin' down da last stretch wavin' his arms for da crowd to get louder. And dey got louder, 'cause da Washington dude was comin' up right behind him.",
 "19":"He thought dat was for him. Lost by a tenth of a second, in his own house, in front of all his people. Da whole crowd tryin' to tell you to run, and you up dere tellin' dem to scream."},
"K":{"20":"Number two, let yo' own teammate get you. World championships, ten K, twenty-five laps, and Molly Huddle got dat bronze medal right dere, so she go 'head and throw her arms up one step before da line. And her own teammate Emily, in da same exact jersey, come runnin' right up on da side of her and take it.",
 "21":"So she lost a world medal by nine hundredths of a second, and y'all on da same team, so you can't even talk about her at practice. You ever had somebody take yo' spot and den ask you for a ride home? Dat's what dat is."},
"L":{"22":"And number one, take yo' shirt off. Dis man winnin' a championship steeplechase by like ten meters, it's over, he got it. And he come off da last water jump, take his whole shirt off, put it in his mouth, and run down da home stretch like dat.",
 "23":"And he won. Crossed da line first. Den about two hours later, 'fore he even got da medal, dey took it from him, 'cause you can't be runnin' wit' yo' jersey in yo' mouth. So he ain't lose to nobody in dat race. Dat man lost to a shirt."},
"M":{"24":"And you know what he did? Came back three days later, kept his shirt on, and won da fifteen hundred.",
 "25":"So which one dumber? A, take yo' shirt off and lose da gold. Or B, let yo' own teammate get you by one step. Put A or B in da comments, and tag da one person on yo' team who gon' do dis at da next meet."},
}
N=[("ten ninety-three","10.93"),("four by four","4x4"),("since ninety-five","since '95"),("thirteen oh nine","13:09"),("five K","5K"),("ten K","10K"),("nineteen minutes","19 minutes"),("mile twenty-six","mile 26"),("two hours and forty-three minutes","2 hours and 43 minutes"),
 ("one twenty-eight forty-eight","1:28:48"),("twenty-five laps","25 laps"),("nine hundredths","9 hundredths"),("fifteen hundred","1500"),("da hundred","the 100"),("da Olympic hundred","the Olympic 100"),("thirty meters","30 meters"),("ten meters","10 meters"),("fifteen miles","15 miles"),("Twelve miles","12 miles"),("eleven times","11 times"),
 ("Number ten","Number 10"),("Number nine","Number 9"),("Number eight","Number 8"),("Number seven","Number 7"),("Number six","Number 6"),("Number five","Number 5"),("Number four","Number 4"),("Number three","Number 3"),("Number two","Number 2"),("number one","number 1"),("top five","top 5")]
W={"da":"the","dat":"that","dat's":"that's","dey":"they","den":"then","dis":"this","dese":"these","dem":"them","dere":"there","dan":"than","'fore":"before","wit'":"with","yo'":"your","hisself":"himself"}
def cap(s):
    for a,b in N: s=s.replace(a,b)
    def f(m): w=m[0]; r=W.get(w.lower()); return w if r is None else (r.capitalize() if w[0].isupper() else r)
    return re.sub(r"'fore|[A-Za-z]+(?:'s|')?",f,s)
V={k:TAG+' '.join(v.values()) for k,v in P.items()}; C={l:cap(s) for v in P.values() for l,s in v.items()}
if __name__=='__main__':
    json.dump(V,open('parts_yt.json','w'),indent=1); json.dump(C,open('captions.json','w'),indent=1)
    for k,v in P.items(): print(k,sum(len(x.split()) for x in v.values()))
    print(sum(len(x.split()) for x in C.values()),'words'); print('\n'.join(C.values()))
