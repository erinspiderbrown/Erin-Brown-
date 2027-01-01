"""Track-bend graphics, 1080x1920. Lanes are drawn much wider than real life so they read on a phone (on screen: ILLUSTRATION). gx_laneN.jpg = lane N lit, 0 = none."""
import numpy as np,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
os.makedirs('gfx',exist_ok=True); W,H,K=1080,1920,2; F='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
R0,LW=36.5,1.22*4      # lanes drawn 4x wide so they read on a phone; radii still in order
rng=np.random.default_rng(3); yy,xx=np.mgrid[0:H,0:W]; S=19.5; cx,cy=-30,1210   # px per m, bend centre
r=np.hypot(xx-cx,yy-cy)/S; r0=14.0; lw=4.15; n=(r-r0)/lw+1
noise=rng.normal(0,5,(H,W)); import warnings
def lane(k):
    a=np.zeros((H,W,3),np.float32); a[:]=(66,120,62); T=(n>=1)&(n<10); a[T]=(176,62,44)
    if k: a[(n>=k)&(n<k+1)]=(226,92,58); a[T&~((n>=k)&(n<k+1))]*=.62
    L=np.zeros((H,W),bool)
    for j in range(1,11): L|=abs((n-j)*lw*S)<4
    a[L]=(244,242,236); a+=noise[...,None]*1.6; im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)); d=ImageDraw.Draw(im)
    for j in range(1,10):
        rr=(r0+(j-.5)*lw)*S; th=np.deg2rad(-34-0*j); x,y=cx+rr*np.cos(th),cy+rr*np.sin(th); s=104 if j==k else 62
        if 20<x<1060: d.text((x,y),str(j),font=ImageFont.truetype(F,s),fill=(255,255,255) if (j==k or not k) else (225,214,208),anchor='mm')
    im.save(f'gfx/gx_lane{k}.jpg',quality=94)
for k in range(10): lane(k)
P=Image.new('RGB',(1080,1536//2*1)); [P.paste(Image.open(f'gfx/gx_lane{k}.jpg').resize((216,384)),(k%5*216,k//5*384)) for k in range(10)]; P.save('/tmp/claude-0/s/294193898190/scratchpad/ln/gx.jpg')
