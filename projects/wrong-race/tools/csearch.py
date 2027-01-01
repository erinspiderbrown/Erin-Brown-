"""Slow Commons file search (one request at a time, honours Retry-After, stops after 2 refusals). usage: -I csearch.py out.json "query" ..."""
import json,sys,time,requests
out,*Q=sys.argv[1:]; D={}; bad=0
for q in Q:
    p=dict(action='query',format='json',maxlag=5,generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=25,prop='imageinfo',iiprop='size|url|extmetadata',iiurlwidth=1920,iiextmetadatafilter='Artist|LicenseShortName')
    r=requests.get('https://commons.wikimedia.org/w/api.php',params=p,headers={'User-Agent':'photo-research/1.0'},timeout=25)
    if r.status_code!=200:
        bad+=1; w=int(r.headers.get('Retry-After') or 10); print('refused',r.status_code,q,w)
        if bad>=2 or w>90: break
        time.sleep(w+3); continue
    n=0
    for v in (r.json().get('query') or {}).get('pages',{}).values():
        i=v['imageinfo'][0]; m=i.get('extmetadata',{})
        if min(i['width'],i['height'])<1000: continue
        n+=1; D[v['title'][5:]]=dict(w=i['width'],h=i['height'],url=i['url'],th=i.get('thumburl',i['url']),by=m.get('Artist',{}).get('value',''),lic=m.get('LicenseShortName',{}).get('value',''),q=q)
    print('##',q,n); [print('  ',v['w'],v['h'],k[:110]) for k,v in D.items() if v['q']==q]; time.sleep(9)
json.dump(D,open(out,'w'))
