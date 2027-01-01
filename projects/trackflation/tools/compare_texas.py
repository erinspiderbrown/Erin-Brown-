import re,html,statistics as st,json
def sec(x):
    x=x.strip().rstrip('w')
    if '-' in x: f,i=x.split('-'); return int(f)*12+float(i)
    p=x.split(':'); return float(p[-1])+60*(int(p[0]) if len(p)>1 else 0)
t=html.unescape(re.sub(r'<[^>]+>','',open('q10.html',errors='ignore').read()))
def norm(n):
    n=n.replace('Meter','').replace('Dash','').replace('Run','').lower()
    return re.sub(r'\s+',' ',n).strip()
def parse(txt):
    d={}
    for b in re.split(r'\n\s*(?=Event \d+)',txt):
        m=re.match(r'Event \d+\s+((?:Boys|Girls).*?)\s+[56]A',b)
        if not m: continue
        r=re.findall(r'^\s{0,3}(\d+)\s+(\S.*?)\s+(J?\d+-[\d.]+|(?:\d+:)?\d+\.\d+)w?\s*$',b,flags=re.M)
        d.setdefault(norm(m[1]),[]).extend((a[1][:26].strip(),a[2]) for a in r)
    return d
A=parse(t);B=parse('\n'.join(l for l in open('q26.txt').read().replace('\f','').split('\n') if not re.search(r'AllTrax|UIL State Track|2026 Champ|Mike A|Performance List|Event \d+ \.\.\.|Name  +Year|Team  +Relay',l)))
for k in A:
    a=A[k][:8];b=B.get(k)
    if not b or len(b)<8: print('missing',k,b); continue
    a8=[sec(x[1]) for x in a];b8=[sec(x[1]) for x in b][:8]
    fld='-' in a[0][1]
    beat=sum((s>a8[0]) if fld else (s<a8[0]) for s in [sec(x[1]) for x in b])
    ch=(st.mean(b8)/st.mean(a8)-1)*100*(1 if fld else -1)
    print(f"{k:24} 10: {a[0][1]:>9}..{a[-1][1]:>9} | 26: {b[0][1]:>9}..{b[7][1]:>9} n{len(b)} | improve {ch:+.2f}% | 2026 kids ahead of 2010 #1: {beat} | 2010 #8 beaten? med10 {a[3][1]} med26 {b[3][1]}")
print('--- averages top8 seeds')
for k in A:
    if '-' in A[k][0][1]: continue
    a=[sec(x[1]) for x in A[k]][:8]; b=[sec(x[1]) for x in B[k]][:8]
    print(f"{k:22} {st.mean(a):8.2f} -> {st.mean(b):8.2f}  diff {st.mean(a)-st.mean(b):.2f}  median diff {st.median(a)-st.median(b):.2f}  n={len(a)},{len(b)}")
for k in ('boys 4x400 relay','boys 4x100 relay','boys 400','girls 1600','boys 800','boys 1600'): print(k,A[k],'\n   ',B[k])
