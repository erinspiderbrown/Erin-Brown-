import sys,subprocess,io
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor as T
out,*fs=sys.argv[1:]
def g(a):
    f,t=a; b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f,'-frames:v','1','-vf','scale=150:267:force_original_aspect_ratio=increase,crop=150:267','-f','image2pipe','-c:v','mjpeg','-'],capture_output=True).stdout
    return Image.open(io.BytesIO(b)) if b else Image.new('RGB',(150,267),'red')
def d(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
J=[]
for f in fs:
    n=d(f); J+=[(f,round(n*x,1)) for x in (.03,.35,.65,.92)]
S=Image.new('RGB',(1200,285*((len(fs)+1)//2))); D=ImageDraw.Draw(S)
for i,(j,im) in enumerate(zip(J,T(4).map(g,J))):
    x,y=i%8*150,i//8*285; S.paste(im,(x,y+18)); D.text((x+2,y+3),(j[0].split('px_')[-1][:-4]+' ' if i%4==0 else '')+str(j[1]),fill='yellow')
S.save(out,quality=85)
