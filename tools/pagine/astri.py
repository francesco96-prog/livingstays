"""Sole, luna e raggi della Home (site/img/f/sole, luna, corona)."""
import numpy as np,cv2
from PIL import Image
O='site/img/f/'
S=900;g=np.random.default_rng(11);Y,X=np.mgrid[0:S,0:S].astype(np.float32);R=S*.485;x=(X-S/2+.5)/R;y=(Y-S/2+.5)/R;r2=x*x+y*y;z=np.sqrt(np.clip(1-r2,0,1))
# rumore 3D sulla sfera, per non vedere stiramenti ai bordi
def rum(f,seme):
    q=np.random.default_rng(seme);n=int(f*2)+4;G=q.random((n,n,n)).astype(np.float32);p=[(a+1)*f+.5 for a in(x,y,z)];i=[np.floor(a).astype(int)%(n-1) for a in p];w=[(lambda t:t*t*(3-2*t))(a-np.floor(a)) for a in p];o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): o=o+G[i[0]+a,i[1]+b,i[2]+c]*(w[0] if a else 1-w[0])*(w[1] if b else 1-w[1])*(w[2] if c else 1-w[2])
    return o
fb=lambda f,s,k=5:sum(rum(f*2**i,s+i)*.5**i for i in range(k))/sum(.5**i for i in range(k))
alfa=np.clip((1-np.sqrt(r2))*R/1.6+.5,0,1)
sm=lambda a,b,t:(lambda q:q*q*(3-2*q))(np.clip((t-a)/(b-a),0,1))
def salva(rgb,a,n,w): im=np.dstack([np.clip(rgb,0,1),a]);im=Image.fromarray((im*255+.5).astype(np.uint8),'RGBA').resize((w,w),Image.LANCZOS);im.save(O+n+'.webp',quality=90,method=6)
# --- luna
h=fb(3,5,6)*.05;alb=np.full((S,S),.80,np.float32);w=fb(1.5,40,4)
mari=[(-.38,-.38,.34),(-.12,-.42,.26),(.24,-.40,.20),(.40,-.16,.23),(.62,.04,.15),(-.62,-.02,.34),(-.45,.22,.24),(-.15,.20,.20),(.52,-.42,.11),(.42,.12,.14)]
M=np.zeros((S,S),np.float32)
for a,b,c in mari: M=np.maximum(M,sm(1.18,.72,np.hypot(x-a,y-b)/c+(w-.5)*1.1))
alb-=M*(.30+.14*(fb(5,60,4)-.5));alb+=(fb(9,80,4)-.5)*.16
def cratere(cx,cy,ra,raggi=0,prof=1):
    global h,alb
    cz=np.sqrt(max(0,1-cx*cx-cy*cy));d=np.arccos(np.clip(x*cx+y*cy+z*cz,-1,1))/ra
    h+=prof*ra*np.where(d<1,(d*d-1)*.34+.13*np.exp(-((d-1)/.16)**2),.13*np.exp(-((d-1)/.32)**2))+prof*ra*.10*np.exp(-(d/.18)**2)*(ra>.05)
    alb+=.05*np.exp(-((d-1)/.25)**2)-.03*(d<.8)
    if raggi:
        an=np.arctan2(y-cy,x-cx);k=np.random.default_rng(int(ra*1e4));s=sum(np.exp(-(np.angle(np.exp(1j*(an-k.uniform(-3.14,3.14))))/k.uniform(.03,.10))**2)*np.exp(-d/k.uniform(4,raggi)) for _ in range(15));alb+=np.clip(s,0,1)*.22+.18*np.exp(-(d/1.5)**2)
cratere(-.10,.70,.085,17);cratere(-.33,-.10,.062,9);cratere(-.60,-.13,.036,6);cratere(.18,.78,.10);cratere(-.22,.45,.075);cratere(.10,.42,.09);cratere(.06,.24,.065);cratere(.66,.36,.10);cratere(.46,.56,.08);cratere(-.55,.55,.085);cratere(.30,.20,.05);cratere(-.05,-.80,.06);cratere(.74,-.34,.05,5)
for _ in range(420):
    a=g.uniform(0,6.283);q=np.sqrt(g.random())*.97;cx,cy=q*np.cos(a),q*np.sin(a);i,j=int((cy*R)+S/2),int((cx*R)+S/2)
    if g.random()<M[i,j]*.85: continue
    cratere(cx,cy,min(.06,.010*(1-g.random())**-.62),0,.9)
gy,gx=np.gradient(h*R);e=sm(0,.30,z);n=np.stack([x-gx*1.5*e,y-gy*1.5*e,z],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-6;L=np.array([-.40,-.32,.86]);L/=np.linalg.norm(L)
l=np.clip((n@L),0,1)**.75;l=.24+l*1.12;c=(np.clip(alb,.2,1.1)*l)[...,None]*np.array([1.0,.975,.925]);salva(c,alfa,'luna',420)
# --- sole: superficie con granuli, bordo piu' caldo
q=fb(7,200,5);q2=fb(16,300,3);cel=np.abs(fb(5,400,4)-.5)*2;v=np.clip(.5+(q-.5)*1.5+(q2-.5)*.9-cel*.28,0,1);mu=z
lum=np.clip(.30+.62*mu**.55+(v-.45)*.74,0,1.15)
K=np.array([[.96,.36,.05],[1,.50,.09],[1,.66,.16],[1,.86,.42],[1,.97,.80]]);p=np.clip(lum,0,1)*4;i=np.clip(p.astype(int),0,3);f=(p-i)[...,None];c=K[i]*(1-f)+K[i+1]*f
c+=np.clip(1-mu,0,1)[...,None]**4*np.array([.25,.12,.02]);salva(c,alfa,'sole',420);salva(c**1.25*np.array([1.0,.60,.30]),alfa,'sole-t',420)
# --- corona: raggi morbidi che girano piano
r=np.sqrt(((X-S/2)/(S/2))**2+((Y-S/2)/(S/2))**2);an=np.arctan2(Y-S/2,X-S/2);N=np.random.default_rng(3)
s=sum(N.uniform(.4,1)*np.exp(-(np.angle(np.exp(1j*(an-a)))/N.uniform(.03,.11))**2) for a in np.linspace(0,6.283,29)[:-1]+N.uniform(-.09,.09,28))
r0=.40;d=np.clip((r-r0)/(1-r0),0,1);a=(np.exp(-d*5.2)*.62+np.clip(s,0,1.2)*np.exp(-d*3.4)*.50)*sm(1,.72,r)*(r>r0*.9);c=np.dstack([np.ones_like(r),.86-.28*d,.52-.34*d]);salva(c,np.clip(a,0,1),'corona',560)
