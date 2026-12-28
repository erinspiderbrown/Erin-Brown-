"""Slow Commons listing: categories first, plain search second. One request every 15 s; waits out Retry-After. usage: -I cats.py out.json Name ..."""
import json,sys,time,requests
out,*Q=sys.argv[1:]; D={}
def get(p):
    for a in range(4):
        r=requests.get('https://commons.wikimedia.org/w/api.php',params=dict(action='query',format='json',maxlag=5,prop='imageinfo',iiprop='size|url|extmetadata',iiurlwidth=1920,iiextmetadatafilter='Artist|LicenseShortName',**p),headers={'User-Agent':'photo-research/1.0'},timeout=30)
        if r.status_code==200: time.sleep(15); return (r.json().get('query') or {}).get('pages',{}).values()
        w=int(r.headers.get('Retry-After') or 60); print('wait',r.status_code,w,flush=True); time.sleep(min(w,600)+10)
    sys.exit('still refused, stopping')
for q in Q:
    V=list(get(dict(generator='categorymembers',gcmtitle='Category:'+q,gcmtype='file',gcmlimit=50))) if not q.startswith('?') else []
    if not V: V=list(get(dict(generator='search',gsrsearch=q.strip('?'),gsrnamespace=6,gsrlimit=30)))
    print('##',q,len(V),flush=True)
    for v in V:
        if 'imageinfo' not in v: continue
        i=v['imageinfo'][0]; m=i.get('extmetadata',{})
        if min(i['width'],i['height'])<900 or not v['title'].lower().endswith(('jpg','jpeg','png')): continue
        D[v['title'][5:]]=dict(w=i['width'],h=i['height'],url=i['url'],th=i.get('thumburl',i['url']),by=m.get('Artist',{}).get('value',''),lic=m.get('LicenseShortName',{}).get('value',''),q=q); print('  ',i['width'],i['height'],v['title'][5:][:110],flush=True)
    json.dump(D,open(out,'w'))
