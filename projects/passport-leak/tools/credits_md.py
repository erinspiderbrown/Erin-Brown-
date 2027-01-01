"""Write CREDITS.md from the shots actually used in plan.json."""
import json,os,re,glob
from urllib.parse import quote
P=json.load(open('plan.json')); used=sorted({s['src'] for s in P['shots']})
CR={}
for f in glob.glob('../*/broll/credits.json')+['broll/credits.json']:
    for k,v in json.load(open(f)).items(): CR[k]=v
OLD=''.join(open(f).read() for f in glob.glob('../*/CREDITS.md') if 'passport' not in f)
CB={c['t0']:c['text'] for c in P['credits']}; ST={os.path.basename(s['src']):s['t'] for s in P['shots']}
PX={'8720756':'Tima Miroshnichenko','8720746':'Tima Miroshnichenko','5742408':'cottonbro studio','8479267':'ArtHouse Studio','8381266':'Pavel Danilyuk','8381714':'Pavel Danilyuk','8381582':'Pavel Danilyuk','8381258':'Pavel Danilyuk','32810112':'utopia 36','37612709':'Allan González','37612727':'Allan González','8490706':'Ivan S','6631154':'kaboompics','7034349':'Tima Miroshnichenko'}
o=['# Credits: passport leak video','','Photo credits are burned in top-left while each photo is on screen. Photos are cropped to 9:16 with a slow zoom; nothing else is changed. The sheets and the ruling page are redrawn graphics (labelled on screen); the leaked files themselves were not downloaded.','','## Photos','| File | By, licence | Source |','|---|---|---|']
for f in used:
    b=os.path.basename(f)
    if not b.endswith('.jpg'): continue
    m=re.search(r'\| '+re.escape(b)+r' .*?(https://commons\S+)',OLD)
    u='https://commons.wikimedia.org/wiki/File:'+quote(CR[b]['title'].replace(' ','_')) if b in CR else m.group(1) if m else 'see the other projects\' CREDITS.md'
    o.append(f"| {b} | {CB.get(ST[b],'?').title() if b not in CR else CR[b]['by']+', '+CR[b]['lic']} | {u} |")
o+=['','## Stock clips (Pexels licence; objects and places only)']
for f in used:
    b=os.path.basename(f)
    if b.startswith('px_'): i=b[3:-4]; o.append(f"- https://www.pexels.com/video/{i}/ {PX.get(i,'')}".rstrip())
open('CREDITS.md','w').write('\n'.join(o)+'\n'); print(len(o))
