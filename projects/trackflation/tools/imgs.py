"""List large photo URLs on article pages. imgs.py url ..."""
import re,subprocess,sys,html
from concurrent.futures import ThreadPoolExecutor
UA='Mozilla/5.0 (compatible; photo-research/1.0)'
def p(u):
    r=subprocess.run(['curl','-sSL','-m','25','-w','\n%{http_code}','-A',UA,u],capture_output=True); return u,html.unescape(r.stdout.decode(errors='ignore')).replace('\\/','/'),r.stderr.decode()[:100]
with ThreadPoolExecutor(6) as e:
    for u,s,er in e.map(p,sys.argv[1:]):
        print('==',u[:110],s[-3:],len(s),er)
        L=[x for x in dict.fromkeys(re.findall(r'https?://[^"\'\s<>()\\,]+?\.(?:jpe?g|webp|png)(?:\?[^"\'\s<>()\\,]*)?',s)) if not re.search('logo|icon|avatar|sponsor|ads?/|pixel|svg|flag',x,re.I)]
        for x in L[:14]: print('  ',x[:260])
