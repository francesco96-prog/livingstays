"""Testata di Esperienze e Catalogo: Etna di notte che si muove (site/lava.js) e
bordo a crinali verso la pagina chiara. Da lanciare dopo home.py. Si può ripetere."""
import re,glob,random
def crinale(seme,punti,aspro):
    """linea di monte: pochi punti scelti, spezzati a caso ma sempre uguali"""
    r=random.Random(seme);p=[(float(x),float(y)) for x,y in punti];k=aspro
    for _ in range(4):
        q=[p[0]]
        for (x0,y0),(x1,y1) in zip(p,p[1:]): q+=[((x0+x1)/2+r.uniform(-.12,.12)*(x1-x0),(y0+y1)/2+r.uniform(-k,k)),(x1,y1)]
        p=q;k*=.52
    return 'M0 200V'+f'{p[0][1]:.1f}'+''.join(f'L{x:.0f} {y:.1f}' for x,y in p[1:])+'V200z'
ST=[('#2b1712',3,[(0,96),(240,66),(420,18),(500,20),(700,76),(1000,112),(1350,84),(1640,58),(2000,104)],9),
('#6b4a38',8,[(0,134),(330,120),(640,142),(980,128),(1330,92),(1430,94),(1700,130),(2000,118)],7),
('#c9ab84',5,[(0,150),(420,166),(820,146),(1200,160),(1620,150),(2000,160)],5),
('',12,[(0,184),(400,170),(900,184),(1400,176),(2000,186)],4)]
svg=lambda ST,k='lava-c':f'<svg class="{k}""lava-c" viewBox="0 0 2000 200" preserveAspectRatio="none" aria-hidden="true">'+''.join(f'<path {f"""fill="{c}\"""" if c else """class="lava-f\""""} d="{crinale(s,p,k)}"/>' for c,s,p,k in ST)+'</svg>'
CR=svg(ST)
# in Esperienze la notte continua sotto alle cartoline, e il chiaro arriva dopo
NO=svg([('#24120d',3,ST[0][2],9),('#1b0d09',8,ST[1][2],7),('#140906',5,[(0,160),(420,172),(820,158),(1200,170),(1620,162),(2000,170)],5)])
FI=svg([('#4a2c20',17,[(0,96),(320,60),(700,96),(1100,70),(1500,24),(1620,26),(2000,90)],9),('#8a6247',19,[(0,130),(400,120),(900,134),(1400,100),(2000,132)],7),('#cdb08a',23,[(0,162),(600,150),(1200,166),(2000,154)],5),('#f3ece0',29,[(0,184),(700,176),(1300,188),(2000,180)],4)],'nott-c')
IM='<img class="lava-i" src="/img/x/etna-notte.webp" srcset="/img/x/etna-notte-m.webp 1600w,/img/x/etna-notte.webp 2880w" sizes="(max-aspect-ratio:3/2) 150vh,100vw" width="2880" height="1915" alt="" fetchpriority="high">'
n=0
for f in glob.glob('site/**/*.html',recursive=True):
    t=open(f,encoding='utf-8').read()
    if 'x-etna-notte.webp)' not in t and 'data-lava' not in t: continue
    o=t
    t=re.sub(r'<section class="ph dk(?: lv| lava)?"[^>]*(?:etna-notte|data-lava)[^>]*>(?:<img class="(?:lv|lava)-i"[^>]*>)?',lambda m:'<section class="ph dk lava" data-lava>'+IM,t,count=1)
    i=t.index('data-lava');j=t.index('</section>',i)
    hub='class="sec nott"' in t
    b=re.sub(r'<svg class="(?:lv|lava)-c".*?</svg>','',t[i:j],flags=re.S)
    t=t[:i]+b+(NO if hub else CR)+t[j:]
    t=re.sub(r'<!--cri-->.*?<!--/cri-->',lambda m:'<!--cri-->'+FI+'<!--/cri-->',t,flags=re.S)
    if '/lava.js' not in t: t=t.replace('<script src="/site.js" defer></script>','<script src="/site.js" defer></script><script src="/lava.js" defer></script>',1)
    assert '/lava.js' in t,f
    n+=1
    if t!=o: open(f,'w',encoding='utf-8').write(t)
print('lava',n)
