"""Final script (after the fact-check in RESEARCH.md). Writes parts_c.json, one voice part per key."""
import json
P={
'01':"Hackers got into track and field's email, and dey leaked da list. Da names dey own experts looked at and said, somethin' ain't right wit' dis blood. And it's names on here you grew up watchin'.",
'02':"Dey had Mo Farrah on it. Dey had Seefon Hassan and Evan Yayger on it. You got Galen Rupp, you got Jacob Ingabritson's big brother, and you got Azbell Kipprop. Now one of dese six got caught, and it ain't da one you think.",
'03':"First, what you lookin' at. Dis ain't a drug test. Dey take yo' blood over and over for years, and a computer learn what yo' normal look like. Den one day yo' blood don't look like yo' blood no more.",
'04':"So dey send it to a expert, and he write down what he think. Normal. Suspicious. Or two words you don't never want next to yo' name. Likely doping.",
'05':"But one expert can't get you charged. It take three of 'em, all agreein'. And on dis sheet, ain't nobody got three. So bein' on here don't mean you doped. It mean go test 'em again.",
'06':"Number six is Mo Farah. He won da five K and da ten K at two different Olympics. One of dem experts put likely doping next to his name. But it's another sheet, from April twenty sixteen, and on dat one dey marked him normal. And he ain't never been banned.",
'07':"Number five, Seefon Hassan. She ain't even get da bad words. She got suspicious, need more data. Never been banned.",
'08':"Number four, Evan Yayger. Dey rank who to test wit' plus signs, and da scale stop at three. He got five. I couldn't find nobody explainin' what five mean. He said he never took nothin', and he never got banned.",
'09':"Now at number three, you got somebody big brother. Dat's Henrick, and his little brother is Jacob Ingerbritson. One of dem experts said likely doping, and two of 'em said suspicious, need more data. He never got banned either. And back den, dey daddy was coachin' all three brothers.",
'10':"But look at Norway's rule. If you was under eighteen, dey needed yo' parents to say yes before dey could drug test you. So in twenty twenty, dey ain't surprise test not one kid. In da whole country.",
'11':"Now Jacob was already grown by den, and ain't no dopin' case on nobody in dat family. I'm talkin' about da rule. How da parents get to decide if da kid get tested?",
'12':"Number two, Galen Rupp. One expert said likely doping. Three plus signs. Never charged wit' nothin'. But we gotta talk about his coach.",
'13':"Alberto Sallazar was head of da Nike Oregon Project. He had testosterone gel rubbed on his own sons, in a Nike lab, to see how much it take to fail a test. He said he was scared somebody was gon' sabotage his runners.",
'14':"And da CEO of Nike was on da emails. He wrote back it'd be interestin' to find out da minimum it take to test positive. Dat's in da rulin'. I ain't make dat up.",
'15':"His assistant coach got a I V about twenty times da limit. So Sallazar got banned four years. And Nike backed him. Dey paid for his lawyers. Den dey shut da whole team down.",
'16':"Now da judges said ain't no proof he gave none of his runners nothin' illegal. So dey kept racin'. And Rupp won da Olympic Trials five months later. You can feel how you wanna feel about dat.",
'17':"And at number one you got Azbell Kipprop. He won da world title in da fifteen hundred three times. Now on da sheet he wasn't even likely doping. He was just suspicious, and dey said go test him more.",
'18':"Den in twenty seventeen, he tested positive for E P O. Banned four years. He still say he ain't do it. So da one wit' da softer mark is da one dat got caught.",
'19':"So one expert's opinion can't tell you who dirty. You need good testin'. So let's talk about da testin'.",
'20':"Twenty sixteen, da man settin' up da tests said most of dem blood tests in Kenya came wit' a heads up. Dey told 'em before dey came. You know what I could do wit' one night's notice?",
'21':"And why? 'Cause da blood gotta get to a lab in thirty six hours, and Kenya ain't have one. Best distance country on earth, and da blood gotta catch a flight.",
'22':"And scientists already showed small doses of E P O could beat da passport. Dey gave it to ten people for weeks. It ain't catch one of 'em.",
'23':"But dat's just bad testin'. Now lemme show you corrupt. 'Cause when people say dey let 'em dope, for some of da Russians, dat's real. It went to court.",
'24':"Lameen Jack was president of da whole sport, sixteen years. Twenty three Russians had suspicious blood, and da cases just sat dere. Some of 'em still competed at da London Olympics.",
'25':"A marathoner named Lilia Shobookova paid four hundred and fifty thousand euros to make hers go away. And when it ain't work, she got a refund. Three hundred thousand. Who give refunds on dat?",
'26':"A court in Paris found Jack guilty in twenty twenty. He appealed, and died before dey heard it. His anti dopin' boss got found guilty too. Da man whose whole job was catchin' dopers.",
'27':"So here's where I'm at. I can't tell you Farah doped. I can't tell you Rupp doped. Ain't nobody proved it. But da man runnin' da sport got found guilty, and da ones doin' it right was callin' ahead and puttin' blood on a plane.",
'28':"And dat's messed up for da clean ones too. 'Cause if you clean and you on dis list, how you ever gon' prove it?",
'29':"So tell me. If you seen yo' favorite runner on dis list, you still believe in 'em? Yes or no. And don't say you need more data. Dat's what dey said."}
json.dump(P,open('parts_c.json','w'),indent=1)
T="[casual Black Texas accent, talkin' to his boy, normal energy, into it, words run together, regular voice, not proper] "
print(len(P),sum(len(v.split()) for v in P.values()),'words',sum(len(v) for v in P.values()),'chars; with tags',sum(len(v)+len(T) for v in P.values()))
