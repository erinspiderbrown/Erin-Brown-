"""raw transcript -> captions on the tightened timeline (two pauses cut), names/mishears fixed by ear + second pass"""
import json
w=json.load(open('work/words.json')); f=lambda t: t if t<36.7 else (t-.5 if t<52.8 else t-.9)
fix={'both@5.88':'bro','40s@43.48':'for this.','fuck@40.86':'F**k','then@2.28':'than','get@21.74':'give'}
out=[]
for x in w:
    k=f"{x['w']}@{x['s']}"; t=fix.get(k,x['w']); s,e=round(f(x['s']),2),round(f(x['e']),2)
    if t=='for this.': m=round((s+e)/2,2); out+=[dict(w='for',s=s,e=m),dict(w='this.',s=m,e=e)]
    else: out.append(dict(w=t,s=s,e=max(e,s+.05)))
# sentence ends (only used to break captions; punctuation isn't shown)
ends=[('for','them','to','judge','me'),('catch','me'),('distance','race'),('the','line'),('won','a','race'),('these','races'),('with','him'),('the','fence'),('getaway','car'),('to','think'),('your','speculation'),('positive','test'),('of','there'),('right','way'),('the','game'),('meet',),('by','6'),('in','India')]
for i in range(len(out)):
    for e in ends:
        if tuple(x['w'].rstrip('.,') for x in out[i-len(e)+1:i+1])==e and out[i]['w'][-1] not in '.,': out[i]['w']+='.'
json.dump(out,open('work/words_final.json','w')); print(len(out),out[-1])
import re
for k in range(0,len(out),12): print(k,' '.join(f"{x['w']}" for x in out[k:k+12]), out[k]['s'])
