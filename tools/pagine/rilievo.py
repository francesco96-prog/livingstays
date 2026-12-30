"""Il rilievo della Sicilia per la mappa (versione C). Si lancia a mano, serve solo per rifare site/img/isola*.
Fonti: costa GSHHS e rilievo ombreggiato del pacchetto basemap-data, abitati Natural Earth (tutto libero da diritti). Uso: rilievo.py <cartella dati>"""
import sys,math,numpy as np,cv2,shapefile
from PIL import Image;Image.MAX_IMAGE_PIXELS=None
sys.path.insert(0,'tools/pagine')
from luci import W,E,N,S,K,CITTA
MG=.12;W,E,N,S=W-MG*(E-W),E+MG*(E-W),N+MG*(N-S),S-MG*(N-S) # margine attorno alla mappa
Dt=sys.argv[1];A=1440;B=round(A*(N-S)/((E-W)*K));SS=3
px=lambda lo,la,s=1:((lo-W)/(E-W)*A*s,(N-la)/(N-S)*B*s);KM=A/((E-W)*K*111.2) # pixel per km
def poli(f,vuoti=False):
    m=np.zeros((B*SS,A*SS),np.uint8);r=shapefile.Reader(f)
    for s in r.iterShapes():
        b=s.bbox
        if b[2]<W or b[0]>E or b[3]<S or b[1]>N: continue
        if b[2]-b[0]>5: continue                      # il continente no: solo la Sicilia e le sue isole
        p=list(s.parts)+[len(s.points)]
        cv2.fillPoly(m,[np.array([px(*q[:2],SS) for q in s.points[a:c]],np.float32).round().astype(np.int32) for a,c in zip(p,p[1:])],255)
    return cv2.resize(m,(A,B),interpolation=cv2.INTER_AREA).astype(np.float32)/255
terra=poli(Dt+'/co/GSHHS_h_L1.shp');citta=poli(Dt+'/co/ne_10m_urban_areas.shp')*terra
def rit(f):
    g=np.asarray(Image.open(f).convert('RGB'),np.float32);h,w=g.shape[:2];X,Y=np.meshgrid((W+(np.arange(A)+.5)/A*(E-W)+180)/360*w-.5,(90-N+(np.arange(B)+.5)/B*(N-S))/180*h-.5)
    x0,x1,y0,y1=int(X.min())-4,int(X.max())+5,int(Y.min())-4,int(Y.max())+5
    return cv2.remap(g[y0:y1,x0:x1],(X-x0).astype(np.float32),(Y-y0).astype(np.float32),cv2.INTER_CUBIC)
yy,xx=np.mgrid[0:B,0:A].astype(np.float32);dk=lambda lo,la:np.hypot(xx-px(lo,la)[0],yy-px(lo,la)[1])/KM
base=np.clip(rit(Dt+'/node_modules/three-globe/example/img/earth-topology.png')[...,0],0,255)*26
# dal chiaroscuro alle pendenze: la luce viene da nord-ovest
sh=rit(Dt+'/bmx/shadedrelief.jpg').mean(2);dentro=cv2.erode(terra,np.ones((25,25)));fuori=sh[dentro>.5].mean();sh=np.where(terra>.5,sh,np.nan)
z=np.where(np.isnan(sh),0,sh-fuori);wg=(~np.isnan(sh)).astype(np.float32)*cv2.GaussianBlur(cv2.erode(terra,np.ones((13,13))),(0,0),5);z=z*wg
P=256;zp=np.pad(z,P);fy=np.fft.fftfreq(zp.shape[0])[:,None];fx=np.fft.fftfreq(zp.shape[1])[None];l=2j*np.pi*(fx+fy)/2**.5;H=np.real(np.fft.ifft2(np.fft.fft2(zp)*np.conj(l)/(np.abs(l)**2+(2*np.pi/420)**2)))[P:-P,P:-P]
H=H-cv2.GaussianBlur(H,(0,0),13*KM);H=H/H[terra>.5].std()*150
d=cv2.distanceTransform((terra>.5).astype(np.uint8),cv2.DIST_L2,5)/KM;h=np.maximum(base*.8+H*np.clip(base/500,.35,1.25),0)
for lo,la,q,s in ((14.023,37.893,1979,5),(14.69,37.93,1847,5),(13.40,37.855,1613,4.5),(13.60,37.62,1578,4.5),(14.83,37.115,986,9),(15.15,38.0,1374,4),(12.77,38.06,1110,3),(12.587,38.037,751,2),(15.38,38.10,1279,3.5),(13.30,38.05,1333,3.5),(13.72,37.98,1326,2.5),(14.39,37.66,900,6),(14.956,38.39,500,1.6),(14.962,38.496,602,1.6),(14.833,38.56,962,1.8),(15.213,38.789,924,1.4)):
    x,y=px(lo,la)
    if not(0<=x<A and 0<=y<B): continue
    h+=max(0,q-h[int(y),int(x)])*np.exp(-(dk(lo,la)/s)**2/2)
r=dk(14.995,37.751);an=np.arctan2(yy-px(14.995,37.751)[1],xx-px(14.995,37.751)[0]);et=3350*np.exp(-r/9.2)-150-60*np.sin(an*9+r*.5)*np.exp(-((r-9)/6)**2);et=np.where(r<1.1,et-(1.1-r)*300,et)
bove=np.exp(-((dk(15.04,37.738)/3.1)**4));et-=bove*380;t=np.clip((r-5)/24,0,1);h=h*t;h=np.maximum(h,et)+0;h=np.where(np.abs(h-et)<120,h+(120-np.abs(h-et))**2/480,h)
# valli: l'acqua scende e scava (legge della potenza del corso d'acqua). Da' carattere ai monti, non e' una misura
from numba import njit
@njit
def scava(h,m,k,giri,up):
    B,A=h.shape;D=((-1,0,1.),(1,0,1.),(0,-1,1.),(0,1,1.),(-1,-1,1.414),(-1,1,1.414),(1,-1,1.414),(1,1,1.414))
    for _ in range(giri):
        o=np.argsort(-h.ravel());ar=np.ones(A*B,np.float64);re=np.full(A*B,-1,np.int64);di=np.ones(A*B)
        for c in o:
            y,x=c//A,c%A
            if m[y,x]<.5: continue
            b=0.;t=-1
            for dy,dx,l in D:
                v,u=y+dy,x+dx
                if v<0 or u<0 or v>=B or u>=A: continue
                s=(h[y,x]-h[v,u])/l
                if s>b: b=s;t=v*A+u;di[c]=l
            re[c]=t
            if t>=0: ar[t]+=ar[c]
        for c in o[::-1]:
            y,x=c//A,c%A;t=re[c]
            if m[y,x]<.5: continue
            if t<0:
                q=0.;n=0
                for dy,dx,l in D:
                    v,u=y+dy,x+dx
                    if 0<=v<B and 0<=u<A: q+=h[v,u];n+=1
                h[y,x]=q/n+.4;continue
            f=k[y,x]*ar[c]**.5/di[c];h[y,x]=(h[y,x]+up[y,x]+f*h[t//A,t%A])/(1+f)
    return h
rg=np.random.default_rng(7);n=np.zeros((B,A),np.float32)
for o,am in ((14,1),(30,.6),(70,.35),(160,.2)): n+=am*cv2.resize(rg.random((max(2,B*o//640),max(2,A*o//640)),np.float32),(A,B),interpolation=cv2.INTER_CUBIC)
giov=np.clip((r-13)/14,.10,1);h0=h.copy();q=2;sm=lambda v:cv2.resize(v.astype(np.float32),(A//q,B//q),interpolation=cv2.INTER_AREA)
tt=sm(terra);n2=sm(n-n.mean());hh=(sm(h)*(1+n2*.85)+n2*140*sm(np.clip(h/400,0,1))*sm(giov))*(tt>.5);hh=np.maximum(hh,0).astype(np.float64)
up=(sm(h0)*(1+n2*.7)*.022).clip(0).astype(np.float64)
for i in range(70):
    v=cv2.resize(rg.random((B//q//2,A//q//2),np.float32),(A//q,B//q),interpolation=cv2.INTER_CUBIC)-.5
    hh=scava(hh+v*(4+hh*.02)*(tt>.5),tt,sm(giov).astype(np.float64)*.011,1,up);hh=np.where(tt>.5,hh*.84+cv2.GaussianBlur(hh,(0,0),.9)*.16,0)
hh=hh.astype(np.float32)
hh=cv2.GaussianBlur(cv2.resize(hh,(A,B),interpolation=cv2.INTER_CUBIC),(0,0),1.0)
# stesse quote medie di prima, con le creste e le valli nuove
b1=cv2.GaussianBlur(hh,(0,0),9*KM);b0=cv2.GaussianBlur(h0,(0,0),5*KM);w=np.clip((r-13)/8,0,1);w=w*w*(3-2*w);h=h0*(1-w)+(b0+(hh-b1)*np.clip(b0/np.maximum(b1,60),.3,1.6)*1.3)*w
h=np.maximum(h,0);v=1-np.clip((r-15)/10,0,1);c=np.where(h>900,900+1150*(1-np.exp(-np.maximum(h-900,0)/1150)),h);h=np.where(r<15,h,h*v+c*(1-v))
h=cv2.GaussianBlur(h.astype(np.float32),(0,0),.8)*np.clip(d/3.2,0,1)**.7+np.clip(d,0,1)*14;h=np.clip(h,0,3300)
co=cv2.GaussianBlur(terra,(0,0),.6);df=cv2.distanceTransform((terra<.5).astype(np.uint8),cv2.DIST_L2,5)/KM
lu=cv2.GaussianBlur(citta,(0,0),1.6)*.9+cv2.GaussianBlur(citta,(0,0),7)*.8
for lo,la,f,_ in CITTA: lu+=f*.8*np.exp(-(dk(lo,la)/4.5)**2)
lu=np.clip(lu,0,1)*terra
# un solo foglio in grigio, sei riquadri: altezza, pendenza x, pendenza y / distanza dalla costa, luci, vuoto
gy,gx=np.gradient(h);k=.011;nn=np.sqrt(1+(gx*k)**2+(gy*k)**2);f8=lambda v:np.clip(v,0,255).round().astype(np.uint8)
im=np.vstack([np.hstack([f8(np.sqrt(h/3300)*255),f8(127.5-gx*k/nn*127.5),f8(127.5-gy*k/nn*127.5)]),np.hstack([f8(np.where(terra>.5,128+(d*KM-.5+terra-.5)*4,128-(df*KM-.5-terra+.5)*1.1)),f8(lu*255),np.zeros((B,A),np.uint8)])])
Image.fromarray(im).save('site/img/isola.webp',quality=88,method=6);np.save('/tmp/w/h.npy',h);np.save('/tmp/w/terra.npy',co)
import os;print(A,B,h.max(),os.path.getsize('site/img/isola.webp'))
