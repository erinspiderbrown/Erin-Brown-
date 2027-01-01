"""Voice parts: "Turkey Offered Them $300,000 to Quit Their Country". YouTube chat's voice recipe. part -> shot label -> clone text; captions are derived (normal spelling, digits).
Spoken names: Campbell, Wayne only. Everybody else is on screen."""
import json,re
TAG="[casual Black Texas accent, talkin' to his boy, laid-back, words run together, regular voice, not proper] "
P={
"A":{"01":"If Turkey offered you three hundred thousand dollars to stop runnin' for yo' country, you takin' it? And don't lie, 'cause dey went and asked Olympic medalists, and eleven people signed up to switch.",
 "02":"Den track stepped in and told every last one of 'em no. And da dude dey blocked went out dis year and threw da shot put farther dan anybody in da world."},
"B":{"03":"So last Olympics, Turkey took a hundred and one athletes to Paris, every sport, and came home wit' zero gold medals. Zero. You and yo' cousins could've went over dere and won da same amount of golds.",
 "04":"And most countries would go build a track, find some kids, be patient. Turkey said nah, who already good, and what do dey cost?"},
"C":{"05":"And dey ain't go get no bums neither. Dey got da Olympic champ in da discus. Dey got Wayne, da silver medalist in da long jump. Dey got Campbell, da bronze medalist in da shot put.",
 "06":"And dey got da best young triple jumper on earth, and all four of dem from Jamaica. So dat's a whole field event team dey got from one island."},
"D":{"07":"And dey wasn't done. Five Kenyans, and one of 'em used to have da marathon world record. Da Nigerian sprinter from my last video, da one dat got to da Olympics and her name wasn't on da list for da hundred.",
 "08":"And a heptathlete from Russia, so dat's eleven people, and dat ain't recruitin', dat's a fantasy draft."},
"E":{"09":"Now here go da money, and dis from da man runnin' da whole thing over dere. Three to seven thousand dollars a month, salary. Some of 'em gettin' three hundred thousand over two and a half years, 'cause when you switch, you gotta sit out three years, no Olympics, no worlds.",
 "10":"And if you win da Olympics for Turkey, dey give you a thousand gold coins. Dat's over a million dollars."},
"F":{"11":"So put yo'self in it. You throw a heavy ball for a livin'. Nobody know yo' name, you ain't on no commercial, and you gotta eat like four grown men every day.",
 "12":"And somebody call and say, we'll pay you every month, we'll pay yo' doctor, just wear dis red shirt. You hangin' up on 'em? You ain't hangin' up. You askin' what size da shirt come in."},
"G":{"13":"And look at how Campbell was livin', 'cause dis man got a Olympic medal for Jamaica, da first one dey ever got in da shot put, and he said he still ain't have a shoe sponsor, so he got a Olympic medal and he still buyin' his own shoes.",
 "14":"And he went off on his federation, 'cause he said Adidas put forty million on da table for 'em, eight years, and dey turned it down and stayed wit' Puma."},
"H":{"15":"And Wayne got two silver medals, worlds and da Olympics. He said he never got one email from nobody tellin' him congratulations. Not one email. My dentist email me on my birthday.",
 "16":"And he said if he get hurt, he payin' for it hisself. So when dey asked him why he leavin', he said, I love my country, but loyalty don't pay bills. And I can't even argue wit' dat."},
"I":{"17":"So before I tell you how it ended, put it in da comments right now. Three hundred thousand dollars, but you can't never wear yo' country's jersey again. You takin' it or you stayin'?",
 "18":"And if you say you stayin', I want you to go look at yo' bank account and den come back and type it again."},
"J":{"19":"Now let me be fair, 'cause da other side got a point. Say you a little country. You find a kid, you coach him, you feed him, you send him to meets for ten years. And soon as he get good, somebody wit' more money come snatch him.",
 "20":"Dat's like you teach yo' lil cousin to hoop for ten years, and Duke walk up wit' a bag. Dat's who track said dey was protectin', da little countries."},
"K":{"21":"So April dis year, da panel put all eleven of 'em in one pile and said no. Dey said dis was a plan, run by da Turkish government, through a club da government own and pay for.",
 "22":"And dey said a national team ain't supposed to be somethin' you go buy. Okay. Dat sound good. But let me show you why dat don't sit right wit' me."},
"L":{"23":"'Cause everybody been doin' dis. Bahrain got a Olympic gold in da steeplechase from a girl born in Kenya. She switched when she was fifteen. Turkey won da two hundred at worlds in twenty seventeen wit' a man dat used to run for another country.",
 "24":"And at da European Championships in twenty sixteen, Turkey had seven Kenyans on da team, at da European Championships, and every one of 'em got to run."},
"M":{"25":"And check da dates. Turkey said dey sent da paperwork in twenty twenty-five. Den dis March, track made da rule tighter. And Turkey said dey got a letter in April tellin' 'em da old paperwork go by da old rules. A week later, everybody denied.",
 "26":"Now da president of track said dey would've got denied under da old rules too. Maybe so. But if yo' teacher change da test after you turned it in, you callin' yo' mama."},
"N":{"27":"And da athletes da ones dat paid for it. While dey was waitin' on a answer, world championships came and went, and none of dem four was in it.",
 "28":"Da Olympic champ in da discus, probably at da house watchin' it on TV like me and you. Dat's a whole year of yo' prime, and you only get like six or seven of 'em."},
"O":{"29":"But watch dis. Turkey ain't stop helpin' Campbell. And dis man came out dis year and broke Jamaica's record five times. Den da last throw of da Diamond League final, twenty-three oh eight. Farthest throw in da whole world dis year.",
 "30":"And Nike finally gave him a contract. He asked for help for years, and soon as he tried to leave, everybody found his number."},
"P":{"31":"And you know what he said when he won? He said Turkey gave him all da support he was missin', and it paid off right away. And he said he still wanna go to da Olympics for Turkey.",
 "32":"So Turkey payin' for it, Jamaica got da record, and he can't wear da shirt of da people dat's helpin' him. Dat's like yo' ex payin' for yo' gym membership and yo' new girl gettin' da abs."},
"Q":{"33":"So here's how I see it. Let 'em go. A football player get traded, a coach leave for a bigger check, you'd leave yo' job tomorrow for five more dollars a hour, and don't nobody call you a traitor.",
 "34":"You want 'em to stay? Pay 'em. Or at least send da man a email. It ain't free to love yo' country when yo' country won't call you back."},
"R":{"35":"Turkey still fightin' it, and it might end up in sports court, so dis ain't over. So what you doin', takin' da three hundred thousand, or stayin' home? Let me know down below in da comments."},
}
N=[("three hundred thousand dollars","$300,000"),("Three hundred thousand dollars","$300,000"),("three hundred thousand","$300,000"),("a hundred and one","101"),("Three to seven thousand dollars","$3,000 to $7,000"),("two and a half","2 and a half"),("three years","3 years"),("a thousand gold","1,000 gold"),("forty million","$40 million"),("eight years","8 years"),("ten years","10 years"),("was fifteen","was 15"),("da two hundred","the 200"),("da hundred","the 100"),("twenty seventeen","2017"),("twenty sixteen","2016"),("twenty twenty-five","2025"),("twenty-three oh eight","23.08"),("five times","5 times"),("five more dollars","$5 more"),("eleven people","11 people"),("Eleven people","11 people"),("eleven of","11 of"),("a Olympic","an Olympic"),("A Olympic","An Olympic"),("a answer","an answer"),("a email","an email"),("a hour","an hour")]
W={"da":"the","dat":"that","dat's":"that's","dey":"they","den":"then","dis":"this","dese":"these","dem":"them","dere":"there","dan":"than","'fore":"before","wit'":"with","yo'":"your","hisself":"himself","yo'self":"yourself"}
def cap(s):
    s=s.replace("yo'self","yourself")
    for a,b in N: s=re.sub(r'(?<![A-Za-z])'+re.escape(a),b.replace('\\','\\\\'),s)
    def f(m): w=m[0]; r=W.get(w.lower()); return w if r is None else (r.capitalize() if w[0].isupper() else r)
    return re.sub(r"'fore|[A-Za-z]+(?:'s|')?",f,s)
V={k:TAG+' '.join(v.values()) for k,v in P.items()}; C={l:cap(s) for v in P.values() for l,s in v.items()}
if __name__=='__main__':
    json.dump(V,open('parts_yt.json','w'),indent=1); json.dump(C,open('captions.json','w'),indent=1)
    print({k:sum(len(x.split()) for x in v.values()) for k,v in P.items()})
    print(sum(len(x.split()) for x in C.values()),'words'); print('\n'.join(C.values()))
