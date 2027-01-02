"""Foto piu' leggere senza togliere niente: per ogni foto di esperienze e case prepara due misure piccole (-s 560, -c 860 pixel) e dice al browser di prendere quella che serve; fuori schermo si caricano solo arrivandoci.
Si lancia per ultimo, prima di seo/dati.py. Si puo' rilanciare."""
import glob,os,re
from PIL import Image
S='site';D={}
def misure(u):
    if u in D: return D[u]
    f=S+u
    if not os.path.exists(f): D[u]=None;return None
    g=Image.open(f);w,h=g.size;v=[]
    for k,W,q in(('-s',560,70),('-c',860,70)):
        if w<=W*1.12: continue
        o=f[:-5]+k+'.webp'
        if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(f): g.convert('RGB').resize((W,round(h*W/w)),Image.LANCZOS).save(o,quality=q,method=6)
        v.append((u[:-5]+k+'.webp',W))
    D[u]=(v,w);return D[u]
n=0
for p in glob.glob(S+'/**/*.html',recursive=True):
    t=open(p,encoding='utf-8').read()
    def f(m):
        x=m[0]
        if 'srcset' in x: return x
        u=re.search(r'src="(/img/(?:esp|p)/[^"]+\.webp)"',x)
        if not u: return x
        v=misure(u[1])
        if not v: return x
        if v[0]: x=x.replace(u[0],f'{u[0]} srcset="'+','.join(f'{a} {b}w' for a,b in v[0])+f',{u[1]} {v[1]}w" sizes="(max-width:760px) 58vw,(max-width:1500px) 34vw,520px"',1)
        if 'loading=' not in x and 'fetchpriority="high"' not in x and 'fetchpriority=high' not in x: x=x.replace('<img','<img loading="lazy"',1)
        return x
    u=re.sub(r'<img [^>]*>',f,t)
    if u!=t: open(p,'w',encoding='utf-8').write(u);n+=1
print('leggero',n,'pagine',len(D),'foto')
