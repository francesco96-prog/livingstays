"""Versione C: Home cinematografica. Prende testi e link dalla Home normale (salvata in tools/pagine/c_base) e la ricompone.
«--prima» rimette la Home normale, cosi' gli altri generatori lavorano come sempre; senza argomenti crea la versione C (per ultima, prima di seo/dati.py)."""
import re,sys,os,glob,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from luci import xy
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
LUOGHI={'Catania':(15.0873,37.5027),'Calascibetta':(14.272,37.590),'Porto Empedocle':(13.527,37.290)} # una citta' nuova va aggiunta qui per comparire sulla mappa
MP={'it':("Da ogni casa, un’isola intera","Le nostre case e le esperienze, accese sulla mappa. Scegli un nome per andarci.",'Da','in linea d’aria'),'en':("From every home, a whole island","Our homes and experiences, lit up on the map. Choose a name to go there.",'From','as the crow flies'),'es':("Desde cada casa, una isla entera","Nuestras casas y experiencias, encendidas en el mapa. Elige un nombre para ir.",'Desde','en línea recta'),'fr':("De chaque maison, une île entière","Nos maisons et nos expériences, allumées sur la carte. Choisissez un nom pour y aller.",'Depuis','à vol d’oiseau'),'de':("Von jedem Haus aus eine ganze Insel","Unsere Häuser und Erlebnisse, leuchtend auf der Karte. Wählen Sie einen Namen.",'Von','Luftlinie')}
def cita(l): # tre recensioni vere, prese dalle pagine Strutture ed Esperienze nella lingua giusta
    base='site/' if l=='it' else f'site/{l}/';pg=[rd(f) for f in glob.glob(base+'*/index.html') if 'id="recensioni"' in rd(f)];R=[]
    for chi,fr in (('Šárka',2),('Simona D.',0),('Ainė',0)):
        for t in pg:
            m=re.search(r'<article class="gr"><header>(?:(?!</article>).)*?<b>'+re.escape(chi)+r'</b>.*?</article>',t,re.S)
            if m: break
        a=m[0];q=re.search(r'<p class="gt"[^>]*>(.*?)</p>',a,re.S)[1];po=re.search(r'<span class="gy \w+">(.*?)</span>',a)[1]
        if fr: q=' '.join(re.split(r'(?<=[.!?])\s+',q)[:fr])+' […]'
        R.append((q,chi,po))
    return R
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
    tour=[(u,s.replace('crateri-silvestri-1','crateri-silvestri-2'),n,k) for u,s,n,k in tour] # la 1 ha un marchio in filigrana
    hub=g(r'<!--/storie--><div class="c"[^>]*><a class="btn o" href="([^"]*)"')
    rv=g(r'<section class="sec revsec">(.*?)</section>');rh=g(r'<h2[^>]*>(.*?)</h2>',rv);rl=g(r'<p class="lede">(.*?)</p>',rv);vt=g(r'(<ul class="vt">.*?</ul>)',rv);rb=g(r'<div class="row">(.*?)</div>',rv)
    wn=g(r'<section class="why wn">(.*?)</section>');wh=g(r'<h2[^>]*>(.*?)</h2>',wn);wl=g(r'<p class="lede">(.*?)</p>',wn);wb=g(r'<div class="wn-a">(<a.*?</a>)',wn);wi=re.findall(r'<li><i></i>(.*?)</li>',wn)
    du=re.findall(r'<a class="rq rv" href="([^"]*)">.*?<b>(.*?)</b>(.*?)</span>',g(r'<!--duo-->(.*?)<!--/duo-->'),re.S)
    ow=g(r'<section class="sec own">(.*?)</section>');oe=g(r'<span class="eb">(.*?)</span>',ow);oh=g(r'<h2[^>]*>(.*?)</h2>',ow);ol=g(r'<p class="lede">(.*?)</p>',ow);ob=g(r'(<a class="btn".*?</a>)',ow)
    L=len(re.sub('<[^>]+>','',h1))
    hero=f'''<section class="sol" data-sol data-ph="{'|'.join(ph)}" style="--l:{L}"><div class="sol-f">{Q('elefante',F('elefante','on',False))}{F('giorno')}{Q('via',F('via-larga'))}<img src="/img/x/etna-notte.webp" srcset="/img/x/etna-notte-m.webp 1600w,/img/x/etna-notte.webp 2880w" sizes="100vw" alt="" loading="lazy" decoding="async"></div><div class="sol-t"><p class="sol-o"><span>{ora}</span> <b data-ora>--:--</b></p><h1>{wo(h1)}</h1><div class="sol-l"><p>{le}</p><div class="row">{bt}</div></div></div><div class="sol-a"><svg viewBox="0 0 1000 200" preserveAspectRatio="none" aria-hidden="true"><path vector-effect="non-scaling-stroke" d="M0 190Q500-66 1000 190"/></svg><button type="button" class="sol-s" role="slider" aria-label="{hint}" aria-valuemin="0" aria-valuemax="3" aria-valuenow="0" aria-valuetext="{ph[0]}"><i></i><span data-lab>{ph[0]}</span></button><em>{hint}</em></div></section><div class="sol-b"><div class="w">{fo}<p class="sb-n">{sn}</p></div></div>'''
    # frase d'apertura con le foto dentro le parole: Catania, Scala dei Turchi, Enna
    fr=(h2.rstrip('.')+'. '+hl).split();pil=lambda n:f'<span class="pil"><img src="/img/f/{n}-m.webp" alt="" loading="lazy" decoding="async"></span>'
    out=[];fatti=set()
    for i,x in enumerate(fr):
        z='villa' if i==len(fr)-1 else ''
        for k,n in (('Catan','via'),('Turchi','kleos')):
            if k in x and k not in fatti: fatti.add(k);z=n
        out.append(f'<span class="pn"><span>{x}</span>&nbsp;{pil(z)}</span>' if z else f'<span>{x}</span>')
    man=f'<section class="man" data-man><p class="man-e">{eb}</p><h2>'+' '.join(out)+'</h2></section>'
    # le tre case tutte insieme in una schermata: si apre quella che si guarda
    cas='<section class="tri" data-tri>'
    for i,(u,im,al,k,n,p,ff,sc) in enumerate(ca):
        n0,*bb=re.split(r'\s+[·-]\s+',n.replace('&nbsp;',' '),maxsplit=1)
        cas+=f'<a class="tri-p{" on" if not i else ""}" href="{u}"><img src="{im}" alt="{al}" loading="lazy" decoding="async"><div class="tri-x"><p class="tri-k">{k} · {ff}</p><h3>{n0}</h3><div class="tri-d"><p>{p}</p><span class="lk">{sc.replace(" →","")}<i aria-hidden="true">→</i></span></div></div></a>'
    cas+='</section>'
    mt,ml,da,km=MP[l];foto={'Catania':'pantano-1','Porto Empedocle':'kleos-1','Calascibetta':'villa-1'};lato={'Calascibetta':'sx','Catania':'gi','Porto Empedocle':'sx'}
    ET=(14.994,37.751);TA=(15.2853,37.8516);dist=lambda a,b:round(6371*2*math.asin(math.sqrt(math.sin(math.radians(b[1]-a[1])/2)**2+math.cos(math.radians(a[1]))*math.cos(math.radians(b[1]))*math.sin(math.radians(b[0]-a[0])/2)**2)))
    pos=lambda co:'left:%.2f%%;top:%.2f%%'%tuple(z*100 for z in xy(*co));mk=''
    for u,im,al,k,n,p,ff,sc in ca:
        k=k.strip()
        if k not in LUOGHI: continue
        co=LUOGHI[k];mk+=f'<a class="isl-p {lato[k]}" href="{u}" style="{pos(co)}" data-e="{dist(co,ET)}" data-t="{dist(co,TA)}"><i></i><span><img src="/img/p/{foto[k]}.webp" alt="" loading="lazy" decoding="async"><b>{re.split(r"\s+[·-]\s+",n.replace("&nbsp;"," "))[0]}</b><small>{k}</small></span></a>'
    mk+=f'<a class="isl-p es sx" data-es="e" href="{next(u for u,s,n,k in tour if "t-etna" in s)}" style="{pos(ET)}"><i></i><span><b>Etna</b></span></a>'+''.join(f'<a class="isl-p es su" data-es="t" href="{u}" style="{pos(TA)}"><i></i><span><b>Taormina</b></span></a>' for u,s,n,k in tour if 'barca-gruppo' in s)
    mpx=f'<section class="isl" data-isl><div class="isl-x"><h2>{mt}</h2><p>{ml}</p><div class="isl-d" aria-hidden="true"><p>{da} <b data-da></b></p><dl><div><dt>Etna</dt><dd><b data-ke></b> km</dd></div><div><dt>Taormina</dt><dd><b data-kt></b> km</dd></div></dl><small>{km}</small></div></div><div class="isl-m"><canvas aria-hidden="true"></canvas>{mk}</div></section>'
    lav=f'<section class="lvc" data-lvc><div class="lvc-i" data-px>{F("lava")}</div><div class="lvc-x"><img src="/img/logo-experiences-negativo.webp" alt="Living Experiences" width="400" height="316" loading="lazy"><h2>{xh}</h2><p>{xl}</p></div></section>'
    sto=re.sub(r'(<!--.*?-->)','',st).replace('crateri-silvestri-1','crateri-silvestri-2').strip()
    lis=f'<section class="sto-c">{sto}<a class="btn" href="{hub}">{tut} <span aria-hidden="true">→</span></a></section>'
    # voti in una riga, parole degli ospiti in grande
    ci=''.join(f'<figure><blockquote>{q}</blockquote><figcaption><b>{n}</b>{w}</figcaption></figure>' for q,n,w in cita(l))
    vv=re.findall(r'<li class="(\w+)">(?:<a href="([^"]*)"[^>]*>)?<strong>(.*?)<small>(.*?)</small></strong><span><b>(.*?)</b>(.*?)<br>(.*?)</span>',vt)
    vr=''.join((f'<a href="{h}" target="_blank" rel="noopener">' if h else '<span>')+f'<i aria-hidden="true">★</i><b>{v}</b>{s} {po} · {c}, {ch}'+('</a>' if h else '</span>') for _,h,v,s,po,c,ch in vv)
    vo=f'<section class="par"><div class="par-h"><h2>{rh}</h2><p>{vr}</p></div><div class="par-c">{ci}</div><div class="row">{rb}</div></section>'
    di=f'<section class="dir"><div class="dir-x"><h2>{wh}</h2><p class="lede">{wl}</p>{wb}</div><div class="dir-f"><figure><div data-px><img src="/img/ivana-g.webp" alt="Ivana" loading="lazy" decoding="async"></div><figcaption>Ivana</figcaption></figure><figure><div data-px="-1"><img src="/img/francesco-g.webp" alt="Francesco" loading="lazy" decoding="async"></div><figcaption>Francesco</figcaption></figure></div><ul>'+''.join(f'<li>{x}</li>' for x in wi)+'</ul></section>'
    pr=f'<section class="pro"><div class="pro-i" data-px>{F("villa")}</div><div class="pro-x"><span class="eb">{oe}</span><h2>{oh}</h2><p class="lede">{ol}</p>{ob}</div></section>'
    ul='<section class="ul2">'+''.join(f'<a href="{u}"><b>{a}</b><span>{b}</span><i aria-hidden="true">→</i></a>' for u,a,b in du)+'</section>'
    return '<main class="hcx">'+hero+man+cas+mpx+lav+lis+vo+di+pr+ul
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
