"""Mappa del movimento per la foto dell'Etna di notte (site/img/x/etna-notte-moto.png).
R,G = direzione (128 = fermo), B = quanta lava c'è. Si lancia solo se cambia la foto:
python3 tools/pagine/lava_mappe.py"""
import numpy as np
from PIL import Image,ImageFilter
W,H=2000,1330
a=np.asarray(Image.open('site/img/x/etna-notte.webp').convert('RGB').resize((W,H)),np.float32)
r,g,b=a[...,0],a[...,1],a[...,2]
bl=lambda m,s:np.asarray(Image.fromarray((m.clip(0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s)),np.float32)/255
# profilo del monte (punti presi dalla foto)
P=[(0,750),(240,735),(340,695),(430,634),(480,634),(540,668),(630,738),(750,785),(900,825),(1070,868),(1250,900),(1450,935),(2000,950)]
rid=np.interp(np.arange(W),*zip(*P));Y,X=np.mgrid[:H,:W].astype(np.float32);sopra=rid[None]-Y
rosso=((r-b*1.15-12)/70).clip(0,1)
fumo=bl(rosso,14)*((sopra-12)/150).clip(0,1)
lava=((r-150)/70).clip(0,1)*((r-b-90)/60).clip(0,1)*(sopra<70)*(X>530)
lava[(sopra>16)&(g<120)]=0;lava[(X<660)&((sopra>34)|(b<60))]=0 # solo la colata, non l'alone
lava=bl(np.asarray(Image.fromarray((lava*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)),np.float32)/255,3)
# pendenza della colata
px=[0,540,630,760,900,1070,1470,1700,1900,2000];py=[.72,.72,.6,.35,.36,.3,.25,.5,.55,.55]
an=np.interp(np.arange(W),px,py)[None].repeat(H,0)
# getto al cratere: verso l'alto
get=np.exp(-((X-436)/26)**2-((Y-592)/42)**2)*(sopra>2)
fx=fumo*.34+lava*np.cos(an);fy=-fumo*.94+lava*np.sin(an)-get*.7
o=np.stack([128+fx.clip(-1,1)*127,128+fy.clip(-1,1)*127,lava*255],-1).clip(0,255).astype(np.uint8)
Image.fromarray(o).resize((1000,665),Image.LANCZOS).save('site/img/x/etna-notte-moto.png',optimize=True)
