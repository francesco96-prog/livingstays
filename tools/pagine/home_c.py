"""Versione C: Home cinematografica. Prende testi e link dalla Home normale (salvata in tools/pagine/c_base) e la ricompone.
«--prima» rimette la Home normale, cosi' gli altri generatori lavorano come sempre; senza argomenti crea la versione C (per ultima, prima di seo/dati.py)."""
import re,sys,os,glob
P={'it':'site/index.html','en':'site/en/index.html','es':'site/es/index.html','fr':'site/fr/index.html','de':'site/de/index.html'}
B='tools/pagine/c_base';os.makedirs(B,exist_ok=True)
rd=lambda p:open(p,encoding='utf-8').read()
def wr(p,t): open(p,'w',encoding='utf-8').write(t)
def main(t): return t.index('<main'),t.index('</main>')
if '--prima' in sys.argv:
    for l,p in P.items():
        t=rd(p)
        if '<main class="hcx">' in t: i,j=main(t);wr(p,t[:i]+rd(f'{B}/{l}.html')+t[j:])
    sys.exit()
W={'it':(('Alba','Giorno','Tramonto','Notte'),'A Catania sono le','Sposta il sole','Tutte le esperienze'),'en':(('Dawn','Day','Sunset','Night'),'In Catania it is','Move the sun','All experiences'),'es':(('Amanecer','Día','Atardecer','Noche'),'En Catania son las','Mueve el sol','Todas las experiencias'),'fr':(('Aube','Jour','Couchant','Nuit'),'À Catane, il est','Déplacez le soleil','Toutes les expériences'),'de':(('Morgen','Tag','Abend','Nacht'),'In Catania ist es','Bewegen Sie die Sonne','Alle Erlebnisse')}
F=lambda n,cl='',lazy=True,s='100vw',alt='':f'<img class="{cl}" src="/img/f/{n}.webp" srcset="/img/f/{n}-m.webp 1100w,/img/f/{n}.webp 2200w" sizes="{s}" alt="{alt}" decoding="async"{" loading=lazy" if lazy else " fetchpriority=high"}>'
Q=lambda n,i:f'<picture><source media="(orientation:portrait)" srcset="/img/f/{n}-v.webp">{i}</picture>' # telefono: foto verticale originale
wo=lambda t:' '.join(f'<span class="wo"><i style="--i:{i}">{x}</i></span>' for i,x in enumerate(t.split()))
def crea(l,m):
    g=lambda r,s=m:re.search(r,s,re.S)[1]
    ph,ora,hint,tut=W[l]
    hx=g(r'<section class="hx">(.*?)</section>');h1=g(r'<h1>(.*?)</h1>',hx);le=g(r'<p class="lede">(.*?)</p>',hx);bt=g(r'<div class="row hx-b">(.*?)</div>',hx)
    ho=g(r'<section class="sec homes">(.*?)</section>');fo=g(r'(<form.*?</form>)',ho);eb=g(r'<span class="eb">(.*?)</span>',ho);h2=g(r'<h2[^>]*>(.*?)</h2>',ho);hl=g(r'<p class="lede"[^>]*>(.*?)</p>',ho);sn=g(r'<p class="sb-n">(.*?)</p>',ho)
    ca=re.findall(r'<a class="card rv" href="([^"]*)"><div class="im"><img src="([^"]*)" alt="([^"]*)".*?<span class="k">(.*?)</span><h3>(.*?)</h3><p>(.*?)</p><div class="cf"><span>(.*?)</span><b>(.*?)</b>',ho,re.S)
    pan=g(r'<div class="pan">(.*?)</div></div>');xh=g(r'<h2>(.*?)</h2>',pan);xl=g(r'<p class="lede">(.*?)</p>',pan)
    st=g(r'<!--storie-->(.*?)<!--/storie-->');tour=[];visti=set()
    for blocco in st.split('data-storie')[1:]:
        k=g(r'<h3>(.*?)</h3>',blocco)
        for u,s,n in re.findall(r'<a href="([^"]*)".*?src="([^"]*)".*?<b>(.*?)</b>',blocco,re.S):
            if '#' in u or u in visti: continue
            visti.add(u);tour.append((u,s,n,k))
    hub=g(r'<!--/storie--><div class="c"[^>]*><a class="btn o" href="([^"]*)"')
    rv=g(r'<section class="sec revsec">(.*?)</section>');rh=g(r'<h2[^>]*>(.*?)</h2>',rv);rl=g(r'<p class="lede">(.*?)</p>',rv);vt=g(r'(<ul class="vt">.*?</ul>)',rv);rb=g(r'<div class="row">(.*?)</div>',rv)
    wn=g(r'<section class="why wn">(.*?)</section>');wh=g(r'<h2[^>]*>(.*?)</h2>',wn);wl=g(r'<p class="lede">(.*?)</p>',wn);wb=g(r'<div class="wn-a">(<a.*?</a>)',wn);wi=re.findall(r'<li><i></i>(.*?)</li>',wn)
    du=re.findall(r'<a class="rq rv" href="([^"]*)">.*?<b>(.*?)</b>(.*?)</span>',g(r'<!--duo-->(.*?)<!--/duo-->'),re.S)
    ow=g(r'<section class="sec own">(.*?)</section>');oe=g(r'<span class="eb">(.*?)</span>',ow);oh=g(r'<h2[^>]*>(.*?)</h2>',ow);ol=g(r'<p class="lede">(.*?)</p>',ow);ob=g(r'(<a class="btn".*?</a>)',ow)
    L=len(re.sub('<[^>]+>','',h1))
    hero=f'''<section class="sol" data-sol data-ph="{'|'.join(ph)}" style="--l:{L}"><div class="sol-f">{Q('elefante',F('elefante','on',False))}{F('giorno')}{Q('via',F('via-larga'))}<img src="/img/x/etna-notte.webp" srcset="/img/x/etna-notte-m.webp 1600w,/img/x/etna-notte.webp 2880w" sizes="100vw" alt="" loading="lazy" decoding="async"></div><div class="sol-t"><p class="sol-o"><span>{ora}</span> <b data-ora>--:--</b></p><h1>{wo(h1)}</h1><div class="sol-l"><p>{le}</p><div class="row">{bt}</div></div></div><div class="sol-a"><svg viewBox="0 0 1000 200" preserveAspectRatio="none" aria-hidden="true"><path vector-effect="non-scaling-stroke" d="M0 190Q500-66 1000 190"/></svg><button type="button" class="sol-s" role="slider" aria-label="{hint}" aria-valuemin="0" aria-valuemax="3" aria-valuenow="0" aria-valuetext="{ph[0]}"><i></i><span data-lab>{ph[0]}</span></button><em>{hint}</em></div></section><div class="sol-b"><div class="w">{fo}<p class="sb-n">{sn}</p></div></div>'''
    man=f'<section class="man" data-man><p class="man-e">{eb}</p><h2>'+' '.join(f'<span>{x}</span>' for x in (h2.rstrip('.')+'. '+hl).split())+'</h2></section>'
    cas='<section class="cas" data-cas style="--n:'+str(len(ca))+'"><div class="cas-s"><div class="cas-t">'
    for i,(u,im,al,k,n,p,ff,sc) in enumerate(ca):
        a,*b=re.split(r'\s+[·-]\s+',n.replace('&nbsp;',' '),maxsplit=1);cas+=f'<article class="cas-p"><a class="cas-i" href="{u}" tabindex="-1" aria-hidden="true"><img src="{im}" alt="" loading="lazy" decoding="async"></a><div class="cas-x"><span class="cas-n">{i+1:02d}<small>/{len(ca):02d}</small></span><p class="cas-k">{k} · {ff}</p><h3><a href="{u}">{a}</a></h3>{f"<p class=cas-u>{b[0]}</p>" if b else ""}<p>{p}</p><a class="lk" href="{u}">{sc.replace(" →","")}<i aria-hidden="true">→</i></a></div></article>'
    cas+='</div><div class="cas-b" aria-hidden="true"><i></i></div></div></section>'
    lav=f'<section class="lvb" data-lvb><div class="lvb-s"><div class="lvb-i">{F("lava")}</div><div class="lvb-x"><img src="/img/logo-experiences-negativo.webp" alt="Living Experiences" width="400" height="316" loading="lazy"><h2>{xh}</h2><p>{xl}</p></div></div></section>'
    lis='<section class="ind-x" data-ind><ol>'+''.join(f'<li><a href="{u}"><em>{k}</em><b>{n}</b><img src="{s}" alt="" loading="lazy" decoding="async"><i aria-hidden="true">→</i></a></li>' for u,s,n,k in tour)+f'</ol><a class="btn" href="{hub}">{tut} <span aria-hidden="true">→</span></a><div class="ind-f" aria-hidden="true"></div></section>'
    vo=f'<section class="vot" data-vot><div class="w"><h2>{rh}</h2><p class="lede">{rl}</p>{vt}<div class="row">{rb}</div></div></section>'
    di=f'<section class="dir"><div class="dir-f"><figure data-px><img src="/img/ivana-g.webp" alt="Ivana" loading="lazy" decoding="async"></figure><figure data-px="-1"><img src="/img/francesco-g.webp" alt="Francesco" loading="lazy" decoding="async"></figure></div><div class="dir-x"><h2>{wh}</h2><p class="lede">{wl}</p>{wb}<ul>'+''.join(f'<li>{x}</li>' for x in wi)+'</ul></div></section>'
    pr=f'<section class="pro"><div class="pro-i" data-px>{F("villa")}</div><div class="pro-x"><span class="eb">{oe}</span><h2>{oh}</h2><p class="lede">{ol}</p>{ob}</div></section>'
    ul='<section class="ul2">'+''.join(f'<a href="{u}"><b>{a}</b><span>{b}</span><i aria-hidden="true">→</i></a>' for u,a,b in du)+'</section>'
    return '<main class="hcx">'+hero+man+cas+lav+lis+vo+di+pr+ul
for l,p in P.items():
    t=rd(p);i,j=main(t);m=t[i:j]
    if '<main class="hcx">' in m: continue
    wr(f'{B}/{l}.html',m);t=t[:i]+crea(l,m)+t[j:]
    wr(p,t)
for f in glob.glob('site/**/*.html',recursive=True): # stile e movimento della versione C su tutto il sito
    t=rd(f)
    if '/c.css' in t or 's.css' not in t: continue
    t=t.replace('<link rel="stylesheet" href="/s.css">','<link rel="stylesheet" href="/s.css"><link rel="stylesheet" href="/c.css">',1).replace('<script src="/site.js" defer></script>','<script src="/site.js" defer></script><script src="/c.js" defer></script>',1);wr(f,t)
print('home C ok')
