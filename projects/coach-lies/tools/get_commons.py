"""Download chosen Commons photos (search dumps in the scratchpad) slowly, bake EXIF rotation, cap the long side at 3200 px. usage: -I get_commons.py OUTDIR dump.json regex..."""
import json,sys,re,os,time,io,requests
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS=None
out,dump,*rx=sys.argv[1:]; D=json.load(open(dump)); H={'User-Agent':'photo-research/1.0'}
meta=os.path.join(out,'credits.json'); M=json.load(open(meta)) if os.path.exists(meta) else {}
for k,v in sorted(D.items(),key=lambda x:x[1]['w']<=3840):
    if not any(re.search(r,k) for r in rx): continue
    n='wc_'+re.sub(r'[^A-Za-z0-9]+','_',k.rsplit('.',1)[0]).strip('_')
    n=re.sub('Alison_dos_Santos_sets_a_world_record.*competition_','dossantos_wr_',n); n=re.sub('Sgt_Hillary_Bor.*Affairs_','bor_rio_',n); n=re.sub('Cole_Hocker_wins.*competition_','hocker_zurich_',n); n=re.sub('^(wc_)Athletics_at_the_2024.*finale_',r'\1paris1500_',n)
    f=os.path.join(out,n[:60]+'.jpg')
    if os.path.exists(f): continue
    for a in range(3):
        u=v['th'].split('?')[0].replace('/1920px-','/3840px-') if v['w']>3840 else v['th'].split('?')[0] if v['h']*1920/v['w']>=1920 else v['url']; r=requests.get(u,headers=H,timeout=50)
        if r.ok: break
        print('wait',r.status_code,k[:50],r.headers.get('Retry-After'),flush=True); time.sleep(min(620,int(r.headers.get('Retry-After') or 30))+3)
    if not r.ok: print('FAIL',k,r.status_code,flush=True); continue
    if v['w']>3840 and 'jpeg' not in r.headers.get('content-type',''): print('type',k); continue
    im=ImageOps.exif_transpose(Image.open(io.BytesIO(r.content))).convert('RGB'); s=max(3200/max(im.size),1920/im.height)
    if s<1: im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    im.save(f,quality=93); M[os.path.basename(f)]=dict(title=k,lic=v['lic'],by=re.sub('<[^>]+>','',v['by']).strip()); json.dump(M,open(meta,'w'),indent=1,ensure_ascii=False)
    print(im.size,os.path.basename(f),flush=True); time.sleep(7)
