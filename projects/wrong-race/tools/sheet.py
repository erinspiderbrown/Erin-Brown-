"""Contact sheet: usage sheet.py out.jpg cell_w files... (videos: 4 frames each)"""
import sys,subprocess,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
o,w,*F=sys.argv[1:]; w=int(w); C=1500//(w+6)
def g(f):
    if f.endswith('.mp4'):
        d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
        L=Image.new('RGB',(w,int(w/4*1.78)))
        for i in range(4):
            r=subprocess.run(['ffmpeg','-v','error','-ss',str(d*(i+.4)/4.2),'-i',f,'-frames:v','1','-vf',f'scale={w//4}:-2','-f','image2pipe','-c:v','mjpeg','-'],capture_output=True).stdout
            import io; L.paste(Image.open(io.BytesIO(r)),(i*w//4,0))
        return L,f'{os.path.basename(f)} {d:.0f}s'
    im=Image.open(f); n=f'{os.path.basename(f)[:38]} {im.width}x{im.height}'; im.thumbnail((w,int(w*.75))); return im,n
with ThreadPoolExecutor(2) as ex: R=list(ex.map(g,F))
h=max(r[0].height for r in R)+18; S=Image.new('RGB',(C*(w+6),(len(R)+C-1)//C*h)); D=ImageDraw.Draw(S)
for i,(im,n) in enumerate(R): x,y=i%C*(w+6),i//C*h; S.paste(im,(x,y+16)); D.text((x,y+2),n,fill=(255,255,0))
S.save(o,quality=85); print(S.size)
