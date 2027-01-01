"""Copy the chosen photos into broll/ with plain names and credits."""
import json,glob,os,shutil
from PIL import Image
S='/tmp/claude-0/s/294193898190/scratchpad/tf/'
SI='IMAGN IMAGES / SI'
N=dict(shelton=('art/def_1','DEFENDER NETWORK'),taplin=('tap/a_1','TEXAS A&M ATHLETICS'),flagrace=('art2/ajc_10','ATLANTA JOURNAL-CONSTITUTION'),coopflag=('art2/lj_1','AP PHOTO'))
for n,i in dict(txhurd='01ks0x7vm7fyfaqpek6y',tate='01krmydatkxj1qmmbeqe',taterace='01ke5hp8dv9srrd2cg5p',tatemedal='01jyq55zrh8842zm51qm',txjump='01ktpnxyp24y71ypfvay',coop='01k1rxzwf3tp7nhjhqdj',shotgirl='01jvzngt4ppqwxetfcn7',nauman='01km4143dt2vnpvaa5dh',arcadia='01kna63dbcqnmqtcfek6',quincy='01kna85t2w4bn48q8jme',belen='01knaacskx0v3q42p76p',lincoln='01m9h5x107wkr9hdab4j',anchors='01jsqb6p2nvkw6hd5ynb',dash='01jwkqdj27krg12nfb8d',relay3='01jwkzdcmh1t56k64c65',pella='01kknaznjqa3fhwmh9kd',hurdtun='01kkyk76nksamdhpr3ka',girlswin='01kkykc6wjhs4kvxk6qx',aster='01kmk60rvcjcca7z8196',girl3='01kmk64ancnyvv64kfp4',girlwhite='01kmk66nczytdsjpsgbm',vault='01kmk6cfpj49ps5y3rcy',shock='01kkykf0tp1ey4rqwe43',hurdrow='01jtcp60rj04t6bbys9c',point='01kmk5hkg1j65df1gt4s',hurdboy='01kmk5kejn6pxrd1t1nd',marist='01kmk5n6h9x4d498b259',highj='01kmk5qyq5bxab2xhgth',wisc='01ktk3dpkkxgmfetxfft',medals='01kv6ngnwj7sg0tgbfba',girlspack='01kv6p88kka921k5g08c').items(): N[n]=(i,SI)
C=json.load(open('broll/credits.json')) if os.path.exists('broll/credits.json') else {}
for n,(p,by) in N.items():
    f=S+p+'.jpg' if '/' in p else (glob.glob(S+'s*/'+p+'.jpg') or [None])[0]
    if not f: print('MISSING',n,p); continue
    im=Image.open(f).convert('RGB'); im.save(f'broll/hs_{n}.jpg',quality=95); C[f'hs_{n}.jpg']=dict(by=by,lic='',src=os.path.basename(f)); print(n,im.size,end=' | ')
for f,by in dict(px_37892573='PresetsPix',px_37883389='PresetsPix',px_37518976='azra melek',px_6265092='Anna Shvets',px_5899705='Monstera Production',px_5848635='RDNE Stock project',px_5301816='Tima Miroshnichenko',px_30532148='Omer Toycu',px_6532231='Nataliya Vaitkevich').items(): C[f+'.mp4']=dict(by=by,lic='Pexels License')
json.dump(C,open('broll/credits.json','w'),indent=1)
