"""L'Etna in rilievo del Catalogo (versione C), vista da sud: a destra lo Ionio. Stessa geometria di spaccato.svg, cosi' i punti dei tour restano al loro posto.
Scrive site/img/etna.webp (cielo trasparente). E' un'illustrazione, non una carta. Si lancia a mano."""
import numpy as np,cv2,sys
from numba import njit
from PIL import Image
LW,LH=2400,1200;Q=1.5;W,H=int(LW*Q),int(LH*Q)          # si disegna piu' grande e si riduce
DP=2600;A0,A1=800,1215                                   # profondita' del plastico; riga lontana e vicina
GX,GD=1800,1950                                          # griglia in pianta
X,D=np.meshgrid(np.linspace(0,LW,GX,dtype=np.float32),np.linspace(0,1,GD,dtype=np.float32))
rg=np.random.default_rng(11)
def rum(f,ot=5,cr=False,s=0):
    n=np.zeros((GD,GX),np.float32);a=1;t=0
    for o in range(ot):
        k=f*2**o;v=cv2.resize(rg.random((int(k*DP/1000)+3,int(k*LW/1000)+3),np.float32),(GX,GD),interpolation=cv2.INTER_CUBIC)
        n+=a*((1-np.abs(2*v-1)) if cr else v);t+=a;a*=.52
    return n/t
CX,CD=1262,.36;dx=X-CX;dy=(D-CD)*DP;an=np.arctan2(dy,dx);w=rum(3,4)-.5
r=np.hypot(dx,dy)*(1+.16*w)
prof=np.interp(r,[0,26,60,133,240,330,430,530,640,740,900,1100,1350],[628,652,648,590,482,392,306,232,150,96,46,16,4]).astype(np.float32)
prof=cv2.GaussianBlur(prof,(0,0),5)
z=prof.copy();
for qx,qy,qr,qh in ((-38,-10,46,20),(34,14,40,14),(6,40,30,-16)): z+=qh*np.exp(-((dx-qx)**2+(dy-qy)**2)/(qr*qr/2))
z-=np.exp(-((dx+36)**2+(dy+8)**2)/300)*34
# colate e canaloni a raggiera, creste
raggi=cv2.GaussianBlur(rum(7,5,True),(0,0),1);rad=(np.sin(an*13+w*16+rum(4,3)*13)*.55+np.sin(an*29+w*30)*.25)*(rum(3,3)*1.6)
z+=(rad*np.clip(r/170,0,1)*np.clip((900-r)/500,0,1)*13);z+=(raggi-.55)*np.interp(z,[0,60,250,600],[10,34,74,58])*np.clip(r/70,0,1)
# valle del Bove, a est
b=np.exp(-(((X-1500)/150)**2+(dy-190)**2/(230**2))**1.6);z-=b*92
def cono(x,d,R,h):
    q=np.hypot(X-x,(D-d)*DP);return np.where(q<R,h*np.minimum(1-q/R,.72)-np.where(q<R*.22,(R*.22-q)*h/R*1.3,0),0)
C=[(985,.52,74,46),(1050,.545,50,32),(905,.50,44,27),(1330,.60,60,34),(1765,.50,56,34),(1825,.53,44,26),(1716,.475,40,24),(1120,.64,52,26),(760,.55,46,24),(1560,.66,42,20),(690,.44,40,22),(1430,.53,40,24)]
co=np.zeros_like(z)
for c in C: co=np.maximum(co,cono(*c))
z+=co
# colline lontane, pianura, costa
z+=np.clip(1-D/.10,0,1)*(rum(3,4)*150-30).clip(0)*np.clip((np.abs(X-CX)-560)/330,0,1)
costa=1905+np.interp(D,[0,.35,.45,.6,.8,1],[390,250,40,-10,-90,-215])+(rum(5,4)[:, :1]-.5)*190+(rum(6,4)-.5)*50
mare=X>costa;dc=(costa-X);z=z*np.clip(dc/150,0,1)**.55+np.clip(dc/9,0,1)*9
z=np.maximum(z,0);z[mare]=0
quo=z-co*.55                                             # quota "vera" per i colori
# boschi, vigne, paesi
n1=rum(9,4);n2=rum(40,2);bo=np.clip((quo-118)/45,0,1)*np.clip((292+n1*70-quo)/42,0,1)*np.clip((rum(11,3)-.30)*7,0,1)*(co<6)
ciu=rg.random((GD//5+1,GX//5+1),np.float32);ch=cv2.resize(ciu,(GX,GD),interpolation=cv2.INTER_CUBIC);z+=bo*(4+ch*11)
ul=((rg.random((GD//9+1,GX//9+1))>.80).astype(np.float32));ul=cv2.GaussianBlur(cv2.resize(ul,(GX,GD),interpolation=cv2.INTER_NEAREST),(0,0),2.2)*np.clip((130-quo)/40,0,1)*np.clip((D-.42)*8,0,1)*(dc>40)*(n1>.44);z+=ul*13
vig=np.exp(-(((X-560)/235)**2+((D-.60)/.10)**2)**2)*(dc>30);vig=np.maximum(vig,np.exp(-(((X-1500)/150)**2+((D-.80)/.06)**2)**2));fil=(np.sin((D*DP*.9+X*.16)*.36)>.1)*np.clip(vig*1.6,0,1);z=z*(1-vig*.0)+fil*6
tet=np.zeros((GD,GX),np.uint8);mur=np.zeros((GD,GX),np.float32)
def paese(cx,cd,nn,sx,sd,g=1):
    for _ in range(nn):
        x=rg.normal(cx,sx);d=rg.normal(cd,sd);i,j=int(x/LW*GX),int(d*GD);a,b=int(rg.integers(10,19)*g),int(rg.integers(26,46)*g)
        if not(12<i<GX-12 and 12<j<GD-14) or dc[j,i]<16 or tet[j-1:j+b+1,i-1:i+a+1].any(): continue
        mur[j:j+b,i:i+a]=z[j:j+b,i:i+a].mean()+rg.uniform(7,13)*g;tet[j:j+b,i:i+a]=rg.integers(1,5)
for p in ((1090,.76,34,75,.034),(1665,.74,24,50,.032),(1800,.63,16,34,.03),(400,.74,12,46,.026),(860,.89,20,80,.026),(1420,.92,14,60,.022),(230,.87,10,50,.026)): paese(*p)
paese(585,.66,3,34,.012,2.)
ht=np.where(tet>0,mur,z);bo[tet>0]=0
px=LW/GX;pd=DP/GD;gy,gx=np.gradient(ht);gx/=px;gy/=pd;nn=np.sqrt(gx*gx+gy*gy+1)
L=np.array([.62,.50,.60]);L/=np.linalg.norm(L)          # mattina: il sole arriva dal mare
@njit
def ombre(h,lx,ly,lz,px,pd):
    B,A=h.shape;o=np.ones((B,A),np.float32);m=h.max()
    for y in range(B):
        for x in range(A):
            v=h[y,x];s=1.;t=1.5
            while t<330:
                a=x+lx*t;b=y+ly*t*px/pd;H=v+lz*t*px
                if a<0 or b<0 or a>=A-1 or b>=B-1 or H>m: break
                q=(h[int(b),int(a)]-H)/(1.5+t*.10)
                if q>0: s=min(s,1-q)
                if s<=0: s=0.;break
                t+=1.+t*.02
            o[y,x]=s
    return o
om=1-.86*(1-cv2.GaussianBlur(ombre(ht.astype(np.float32),L[0],L[1],L[2],px,pd),(0,0),.7))
di=np.clip((-gx*L[0]-gy*L[1]+L[2])/nn,0,1)
ao=np.clip(1-(cv2.GaussianBlur(ht,(0,0),9)-ht)/42,.62,1.12)*np.clip(1-(cv2.GaussianBlur(ht,(0,0),3)-ht)/26,.7,1.1)
c=lambda *v:np.array(v,np.float32)/255
def mix(a,b,t): return a+(b-a)*np.clip(t,0,1)[...,None]
q=quo+(n1-.5)*56+(n2-.5)*16;pen=1-1/nn
col=np.ones((GD,GX,3),np.float32)*c(222,199,146);col=mix(col,c(196,190,122),(n1-.40)*5);cam=rg.random((GD//46+2,GX//64+2,1),np.float32)
par=cv2.resize(np.concatenate([cam,rg.random(cam.shape,np.float32),cam],2),(GX,GD),interpolation=cv2.INTER_NEAREST);col*=1+(par[...,:1]-.5)*.17;col[...,1]*=1+(par[...,1]-.5)*.07
col=mix(col,c(158,166,96),(q-52)/55);col=mix(col,c(120,140,78),(q-118)/55);col=mix(col,c(150,118,86),(q-262)/50);col=mix(col,c(112,84,68),(q-325)/60);col=mix(col,c(78,62,57),(q-420)/80)
lav=np.clip((np.sin(an*7+w*8)*.5+.5-.58)*5,0,1)*np.clip((q-230)/60,0,1);col=mix(col,c(66,54,52),lav*.75);ros=np.clip(co/16,0,1)*np.clip(1-lav,0,1);col=mix(col,c(138,82,62),ros*.7)
col=mix(col,c(62,96,58)*(.78+.5*ch[...,None]),bo);col=mix(col,c(108,128,72),np.clip(ul*2.2,0,1));col=mix(col,c(98,126,58),fil*.92);col=mix(col,c(196,164,112),(vig>.35)*(1-fil)*.6)
ne=np.clip((quo-548+(raggi-.55)*230+rad*14+(n2-.5)*60)/16,0,1)*np.clip(1.25-pen*1.1,0,1);col=mix(col,c(250,250,249),ne)
for k,v in ((1,c(196,96,62)),(2,c(214,122,80)),(3,c(226,150,104)),(4,c(240,222,190))): col[tet==k]=v
sp=np.clip(1-dc/13,0,1)*(~mare);col=mix(col,c(246,230,192),sp)
# luce calda, ombra azzurra
S=np.array([1.0,.88,.70]);Am=np.array([.40,.46,.55]);cc=col*(Am+S*(di*om)[...,None]*1.02)*ao[...,None]
# mare
pr=np.clip(-dc/260,0,1)*np.clip(D*1.6+.25,0,1);ms=c(142,206,204)*(1-pr[...,None])+c(38,122,142)*pr[...,None];on=rum(26,3);on2=np.sin((D*DP)*.11+w*22+on*9);ms=ms*(1+.05*on2[...,None]+(on[...,None]-.5)*.16)
sc=np.clip(1-(-dc)/ (13+on*22),0,1)*(on>.36);ms=mix(ms,c(255,252,244),sc*.85);lu=np.exp(-((X-2180)/150)**2)*np.clip((on2*on-.36)*5,0,1)*np.clip(1-D,0,1);ms=mix(ms,c(255,246,214),lu*.8);cc[mare]=(ms*(.80+.20*om[...,None]))[mare]
gr=cc.mean(2,keepdims=True);cc=gr+(cc-gr)*.80;cc=np.where(cc>.75,.75+.25*(1-np.exp(-(cc-.75)/.25)),cc)
fo=np.clip((.52-D)/.52,0,1)**1.7*.80*np.clip(1-z/430,.12,1);cc=mix(cc,c(214,226,224),fo)
@njit
def proietta(h,co,W,H,Q,A0,A1,mur):
    B,A=h.shape;im=np.zeros((H,W,4),np.float32);top=np.full(W,H,np.int64);S=2600
    for x in range(W):
        fx=(x+.5)/W*A-.5;x0=min(A-2,max(0,int(fx)));t=fx-x0
        for s in range(S-1,-1,-1):
            fy=s/S*(B-1);y0=min(B-2,int(fy));u=fy-y0
            if mur[y0,x0]>0: x1=x0;y1=y0;v=h[y0,x0]
            else: x1=x0+1;y1=y0+1;v=(h[y0,x0]*(1-t)+h[y0,x1]*t)*(1-u)+(h[y1,x0]*(1-t)+h[y1,x1]*t)*u
            yy=int((A0+(A1-A0)*s/S-v)*Q)
            if yy<top[x]:
                n=top[x]-yy;m=1. if (n<5*Q or mur[y0,x0]==0) else 0.
                for k in range(max(0,yy),top[x]):
                    if k<H:
                        for c in range(3):
                            a=(co[y0,x0,c]*(1-t)+co[y0,x1,c]*t)*(1-u)+(co[y1,x0,c]*(1-t)+co[y1,x1,c]*t)*u
                            if mur[y0,x0]>0 and k-yy>5*Q: a=(.93,.84,.70)[c]*(.86+.10*(x0%3)/2)
                            im[k,x,c]=a
                        im[k,x,3]=1
                top[x]=max(0,yy)
    return im
im=proietta(ht.astype(np.float32),cc.astype(np.float32),W,H,Q,A0,A1,tet)
im[...,:3]*=im[...,3:];im=cv2.resize(im,(LW,LH),interpolation=cv2.INTER_AREA);a=im[...,3:];rgb=im[...,:3]/np.maximum(a,1e-4)
out=(np.dstack([np.clip(rgb,0,1),a])*255).round().astype(np.uint8);g=Image.fromarray(out,'RGBA');g.save('site/img/etna.webp',quality=84,method=6);g.resize((1280,640),Image.LANCZOS).save('site/img/etna-m.webp',quality=80,method=6)
import os;print(os.path.getsize('site/img/etna.webp'),os.path.getsize('site/img/etna-m.webp'))
b=Image.new('RGBA',(LW,LH),(214,232,232,255));b.alpha_composite(g);b.convert('RGB').resize((1600,800)).save('/tmp/w/j.jpg',quality=90)
