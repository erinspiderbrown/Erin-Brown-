"""Cover in the owner's own style: one full-bleed real photo, two short lines (white, warm yellow), soft shadow, nothing else."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps,ImageEnhance
import numpy as np,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); W,H=1080,1920
def line(s,size,col):
    f=ImageFont.truetype('Kanit-BlackItalic.ttf',size*2); b=f.getbbox(s); m=Image.new('L',(b[2]-b[0]+40,b[3]-b[1]+40)); ImageDraw.Draw(m).text((20-b[0],20-b[1]),s,font=f,fill=255); h=m.height
    g=np.linspace(0,1,h)[:,None,None]; a,c=[np.array(x,float) for x in col]; I=Image.fromarray(np.broadcast_to(a*(1-g)+c*g,(h,m.width,3)).astype(np.uint8)); I.putalpha(m); return I.resize((m.width//2,h//2),Image.LANCZOS)
def cover(src,box,lines,out,shade):
    im=ImageOps.exif_transpose(Image.open(src)).convert('RGB').crop(box); assert im.width>=W and im.height>=H,im.size
    im=im.resize((W,H),Image.LANCZOS); im=ImageEnhance.Contrast(im).enhance(1.06)
    yy=np.arange(H)[:,None,None]/H; c,w,k=shade; a=np.asarray(im,float)*(1-k*np.exp(-((yy-c)/w)**2)); im=Image.fromarray(a.astype(np.uint8)).convert('RGBA')
    T=Image.new('RGBA',(W,H))
    for s,size,col,y in lines: L=line(s,size,col); assert L.width<=1000,(s,L.width); T.alpha_composite(L,((W-L.width)//2,y))
    sh=T.getchannel('A'); 
    for r,dy,o in ((26,14,.75),(6,7,.6)):
        S=Image.new('RGBA',(W,H),(0,0,0,0)); m=Image.new('L',(W,H)); m.paste(sh,(0,dy)); S.putalpha(m.filter(ImageFilter.GaussianBlur(r)).point(lambda v:int(v*o))); im.alpha_composite(S)
    im.alpha_composite(T); im.convert('RGB').save(out,quality=96,subsampling=0)
WH=((255,255,255),(226,228,232)); YE=((255,222,96),(247,170,36))
if __name__=='__main__':
    O='../../../exports/thumbnails/coach_lies_thumb'
    # the profile grid shows the middle 3:4, so carry the out-of-focus background up 290 px to keep the face inside it
    a=ImageOps.exif_transpose(Image.open('../../pain-ranking/broll/wc_dossantos_wr_05.jpg')).convert('RGB'); P=290; w,h=a.size
    b=Image.new('RGB',(w,h+P)); b.paste(a,(0,P)); top=a.crop((0,0,w,70)).resize((w,P+70),Image.BICUBIC).filter(ImageFilter.GaussianBlur(24))
    m=Image.new('L',(w,P+70),255); m.paste(Image.fromarray((np.linspace(1,0,70)[:,None]*np.full((1,w),255)).astype(np.uint8)),(0,P)); b.paste(top,(0,0),m)
    n=np.random.default_rng(1).normal(0,2.2,(P,w,1)); c=np.asarray(b,float).copy(); c[:P]+=n; Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save('../work/ext.png')
    cover('../work/ext.png',(70,0,1853,3170),[('COACH SAID',126,WH,1412),('LIGHT DAY',176,YE,1514)],O+'.jpg',(.79,.09,.5))
    Image.open(O+'.jpg').crop((0,240,1080,1680)).save(O+'_3x4.jpg',quality=96,subsampling=0)
