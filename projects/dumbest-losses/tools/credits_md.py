"""Write CREDITS.md from the shots actually used in plan.json."""
import json,os,re,glob
from urllib.parse import quote
P=json.load(open('plan.json')); used=sorted({s['src'] for s in P['shots']})
CR={}
for f in glob.glob('../*/broll/credits.json')+['broll/credits.json']:
    for k,v in json.load(open(f)).items(): CR[k]=v
OLD=''.join(open(f).read() for f in glob.glob('../*/CREDITS.md') if 'passport' not in f)
CB={c['t0']:c['text'] for c in P['credits']}; ST={os.path.basename(s['src']):s['t'] for s in P['shots']}
PX={'29977292':'khezez','37041100':'Raaj Ugar','36226373':'Raaj Ugar','8555728':'Timur Weber','6344467':'kaboompics','6532225':'Nataliya Vaitkevich','35117249':'Anna Chip','26052262':'Thang Cao','19911837':'Serg Alesenko','36707274':'Themba Mtegha','32469741':'Magda Ehlers','35829195':'Ludovic Delot','8720756':'Tima Miroshnichenko','8720746':'Tima Miroshnichenko','5742408':'cottonbro studio','8479267':'ArtHouse Studio','8381266':'Pavel Danilyuk','8381714':'Pavel Danilyuk','8381582':'Pavel Danilyuk','8381258':'Pavel Danilyuk','32810112':'utopia 36','37612709':'Allan González','37612727':'Allan González','8490706':'Ivan S','6631154':'kaboompics','7034349':'Tima Miroshnichenko'}
o=['# Credits: dumbest ways to lose a race','','Photo credits are burned in top-left while each photo is on screen. Photos are cropped to 9:16 with a slow zoom; nothing else is changed. Race clips play at their own pixel size on a drawn video board; the overhead shots and the entry list are drawn (labelled on screen).','','## Photos','| File | By, licence | Source |','|---|---|---|']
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
N={'x8zvpr8':'RTVE Teledeporte via El Mundo','x2mm7p5':'Pac-12 Network','x23pod7':'France Televisions','x23wsed':'France Televisions','x32zy6l':'Eurosport','x3376oz':'The Fumble (Getty Images stills)','xa63igs':'Marca','xa63594':'BFM','x65r4hb':'Euronews','x9lvzj4':'Brut'}
B=json.load(open('boards.json')); V=sorted({B[os.path.basename(f)[3:-4]]['src'][:-4] for f in used if '/bd_' in f})
o+=['','## Race and news clips (Dailymotion; TikTok/Facebook edits only, not for YouTube)']+[f'- https://www.dailymotion.com/video/{v} {N[v]}' for v in V]+['- https://www.dailymotion.com/video/x30t1v5 cross-country clip by JB, shown on a phone']
open('CREDITS.md','w').write('\n'.join(o)+'\n'); print(len(o))
