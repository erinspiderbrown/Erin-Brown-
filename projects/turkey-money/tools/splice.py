"""Join kept ranges of raw takes into work/cut/<name>.wav for gating. usage: splice.py name=take:a-b,take:a-b ..."""
import sys,subprocess
for a in sys.argv[1:]:
    n,p=a.split('='); I=[];F='';P=p.split(',')
    for i,q in enumerate(P):
        t,r=q.split(':'); s,e=r.split('-'); I+=['-ss',s,'-to',e,'-i',f'voice_yt/raw/{t}.mp3']; F+=f'[{i}]afade=d=0.01[x{i}];' 
    F+=''.join(f'[x{i}]' for i in range(len(P)))+f'concat=n={len(P)}:v=0:a=1'
    subprocess.run(['ffmpeg','-v','error','-y']+I+['-filter_complex',F,'-ac','1',f'work/cut/{n}.wav'],check=True)
