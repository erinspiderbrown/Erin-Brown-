"""One-off: script after the Dec 28 re-record (same content; short lines joined to their neighbours, '19 7' -> 'nineteen point seven')."""
import json
P=json.load(open('parts_c.json'))
N={"00a":"Aight, I'm rankin' every track event by how bad it hurt. And I already know number one gon' make da hurdlers mad. So let's get into it.",
"02a":"Number nine, da hundred. It's over before it even start hurtin'. Kishane Thompson lost da Olympic hundred by five thousandths of a second. Now dat hurt. But dat ain't yo' legs, dat's yo' feelin's.",
"03b":"Noah Lyles ran nineteen point seven in da Olympic final, got third, and left da track in a wheelchair. Now he had Covid, so I ain't gon' put all dat on da two hundred.",
"06a":"Number five, da steeplechase. Who came up wit' dis? You runnin' almost two miles, you got twenty-eight barriers, and seven times you landin' in water wit' yo' shoes on. And dem barriers don't fall down like hurdles do. You hit one, you da one dat's fallin'.",
"06c":"And Lamecha Girma got da world record in it. He clipped one on da last lap in Paris, hit his head, and dey took him out on a stretcher. He was okay, thank God. But nah, I'm good.",
"07b":"So he fall, he get back up, and he fall again. And da dude behind him run right past and take da gold. So why it ain't number one? 'Cause da first fifteen miles, you can hold a conversation. Ain't nobody talkin' in da next three.",
"08a":"Number three, da eight hundred. Dis a sprint dat somebody forgot to stop. When David Rudisha broke da world record, he went through da first lap in forty-nine two. Dat'd win some high school meets. And he had a whole 'nother lap.",
"11c":"And it's another study where dey tested eight different races, all da way from da hundred up to da five K. Da four hundred was da highest one. Higher den da eight hundred, higher den da mile.",
"11e":"Look at Wayde van Niekerk. He won da world title in twenty fifteen, ran forty-three four, and couldn't even take his victory lap. Dey put him on a stretcher and took him to da hospital. And he won."}
P.update(N)
for k in ('02b','06b','07c','08b'): P.pop(k,None)
json.dump(P,open('parts_c.json','w'),indent=1,ensure_ascii=False); print(len(P),sum(len(v.split()) for v in P.values()))
