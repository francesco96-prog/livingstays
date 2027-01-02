"""Proprietari, Chi siamo, Contatti e le fasce comuni di Home e Strutture, in 5 lingue.
Uso: python3 tools/pagine/genera.py (si può rilanciare). Testi: testi.py. Recensioni: tools/esperienze/recensioni.py.
Recensioni: per esteso solo in Strutture (case) ed Esperienze (tour); in Home i soli voti; in Chi siamo niente."""
import os,re,sys
from urllib.parse import quote
sys.dont_write_bytecode=True
Q=os.path.dirname(os.path.abspath(__file__));S=os.path.join(Q,'..','..','site');sys.path+=[os.path.join(Q,'..','esperienze')]
import recensioni as R
import json
from valutazione import quiz,faq
from noi import P,C as CHAT,F as FL
from medaglioni import med
from disegni import scala,tempio
from testi import T,U,LS,NOI,VID
rd=lambda p:open(os.path.join(S,p),encoding='utf-8').read()
def wr(p,t): open(os.path.join(S,p),'w',encoding='utf-8').write(t)
f=lambda u:(u.strip('/')+'/index.html').strip('/')
fr='<span aria-hidden="true">→</span>'
wa=lambda t:'https://wa.me/393928896029?text='+quote(t)
def main(t,m): return t[:t.index('<main>')+6]+m+t[t.index('</main>'):]
def sez(t,cl): # la sezione con quella classe
    i=t.index(f'<section class="{cl}');return i,t.index('</section>',i)+10
I=dict(van='<path d="M3 7h11l4 4h3v6h-3M3 7v10h2M9 17h6"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/><path d="M14 7v4h4"/>',help='<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.6 2.2c-.8.4-1.1.9-1.1 1.8M12 16.5v.1"/>',
 casa='<path d="M4 11l8-7 8 7M6 10v10h12V10M10 20v-6h4v6"/>',mont='<path d="M2 20l7-13 3 4 2-3 8 12z"/><path d="M7 11l2 2 2-2"/>',chi='<circle cx="8" cy="9" r="4"/><path d="M11 12l8 8M16 17l2-2M19 20l1.5-1.5"/>',cal='<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',msg='<path d="M4 5h16v11H10l-4 4v-4H4z"/>',graf='<path d="M4 20V4M4 20h16M8 16v-4M12 16V8M16 16v-6"/>')
ic=lambda k:f'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[k]}</svg>'
def duo(l):
    t=T[l];return '<!--duo--><section class="duo-s"><div class="w duo">'+''.join(f'<a class="rq rv" href="{U[l][u]}"><img src="/img/riquadro-{k}.svg" width="900" height="520" alt="" loading="lazy" decoding="async"><span><b>{a}</b>{b}</span><i>{t["go"]} <span aria-hidden="true">→</span></i></a>' for u,k,a,b in [('tr','transfer',t['tt'],t['tx']),('fq','domande',t['qt'],t['qx'])])+'</div></section><!--/duo-->'
def senzaduo(t): return re.sub(r'<!--duo-->.*?<!--/duo-->','',t,flags=re.S)
# Sicilia: costa semplificata (lon, lat)
C=[(15.65,38.27),(15.56,38.19),(15.45,38.02),(15.29,37.85),(15.2,37.72),(15.17,37.61),(15.09,37.5),(15.08,37.4),(15.2,37.3),(15.25,37.21),(15.21,37.15),(15.29,37.06),(15.33,36.98),(15.16,36.92),(15.1,36.79),(15.14,36.68),(15.07,36.65),(14.85,36.72),(14.68,36.73),(14.52,36.79),(14.44,36.89),(14.25,37.06),(13.95,37.1),(13.73,37.16),(13.58,37.26),(13.52,37.285),(13.28,37.39),(13.08,37.5),(12.9,37.57),(12.67,37.56),(12.57,37.66),(12.43,37.8),(12.5,38.02),(12.65,38.09),(12.73,38.18),(12.81,38.06),(12.9,38.03),(13.05,38.08),(13.1,38.19),(13.3,38.22),(13.37,38.12),(13.53,38.11),(13.75,37.98),(14.02,38.04),(14.35,38.02),(14.6,38.07),(14.74,38.16),(14.95,38.15),(15.1,38.13),(15.22,38.26),(15.28,38.19),(15.5,38.29)]
xy=lambda a,b:((a-12.3)*.793*265,(38.42-b)*265)
def costa():
    p=[xy(*c) for c in C];n=len(p);d=f'M{p[0][0]:.0f} {p[0][1]:.0f}'
    for i in range(n):
        a,b,c,e=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n];k=7
        d+=f'C{b[0]+(c[0]-a[0])/k:.0f} {b[1]+(c[1]-a[1])/k:.0f} {c[0]-(e[0]-b[0])/k:.0f} {c[1]-(e[1]-b[1])/k:.0f} {c[0]:.0f} {c[1]:.0f}'
    return d+'Z'
PIN=[(15.087,37.502),(13.527,37.29),(14.27,37.59)];CASE=[('pantano-house','pantano-1'),('kleos-deluxe-suite','kleos-1'),('villa-anna','villa-1')]
def mappa(l):
    e=xy(14.99,37.75);pins=''.join((lambda x,y:f'<g class="pn{" on" if n==0 else ""}" data-n="{n}" transform="translate({x:.0f} {y:.0f})"><circle class="pu" r="8"/><path d="M0 0C-5-12-17-18-17-31a17 17 0 0 1 34 0C17-18 5-12 0 0Z"/><circle cy="-31" r="6.5"/><text {chr(120)+"=\"28\" y=\"-22\" class=\"lx\"" if n==0 else "y=\"-60\" text-anchor=\"middle\""}>{T[l]["pos"][n][0].split(",")[0]}</text></g>')(*xy(*PIN[n])) for n in (2,1,0))
    return f'<svg class="sic" viewBox="-14 -10 750 500" role="img" aria-label="{T[l]["dv"]}"><path class="mr" d="{costa()}"/><path class="tr" d="{costa()}"/><path class="et" d="M{e[0]-34:.0f} {e[1]+20:.0f}l26-40 6 5 7-6 29 41z"/><path class="ne" d="M{e[0]-8:.0f} {e[1]-20:.0f}l6 5 7-6 9 13-7-1-5 7-5-6-6 6-4-6z"/><g transform="translate(150 322) scale(.86)">{scala()}</g><path class="on3" d="M136 326q14-7 28 0t28 0 28 0 28 0"/><g transform="translate(290 306) scale(.7)">{tempio("#fff6df","#a87b45")}</g>{pins}</svg>'
DET={'it':'/strutture/','en':'/en/stays/','es':'/es/alojamientos/','fr':'/fr/hebergements/','de':'/de/unterkuenfte/'}
def mock(l):
    m=T[l]['mk'];pren={(0,1):(3,'a'),(0,5):(2,'b'),(1,0):(2,'b'),(1,3):(4,'c'),(2,1):(5,'a'),(3,0):(3,'c'),(3,4):(3,'b')}
    cel=''.join(f'<span>{g}</span>' for g in m[5])
    for r in range(4): cel+=''.join(f'<i style="grid-row:{r+2};grid-column:{c+1}">{r*7+c+1}</i>' for c in range(7))+''.join(f'<em class="{k}" style="grid-row:{r+2};grid-column:{c+1}/span {n};animation-delay:{.25+r*.25+c*.06:.2f}s"></em>' for (q,c),(n,k) in pren.items() if q==r)
    bar=''.join(f'<i style="--h:{h}%;animation-delay:{.6+n*.08:.2f}s"></i>' for n,h in enumerate([34,42,55,68,74,88,100,96,80,62,40,46]))
    nt=''.join(f'<li style="animation-delay:{1+n*.55:.2f}s">{ic(k)}{x}</li>' for n,(k,x) in enumerate([('cal',m[2]),('casa',m[3]),('graf',m[4])]))
    return f'<div class="mk" aria-hidden="true"><div class="mk-w"><header><b>{m[0]}</b><small>{m[1]}</small></header><div class="mk-c">{cel}</div><p>{m[6]}</p><div class="mk-b">{bar}</div></div><ul>{nt}</ul></div>'
VILLA='/img/r/villa-8.webp'
K='https://cdn.krossbooking.com/iflivingstays/images/3/'
FK=lambda x:'/img/r/villa-8.webp' if x=='villa' else K+x+'.jpg' # la foto serale di Villa Anna non si usa
TRE=''.join(f'<img src="{FK(x)}" alt="" decoding="async">' for x in ('2/17822238331839','villa','7/17863784081052')) # Pantano, Villa Anna, Kleos
HOME=['home-via','home-porto','home-elefante'] # sinistra, centro, destra
HX=f'<div class="hx-m n{len(HOME)}" aria-hidden="true">'+''.join(f'<img src="/img/{x}.webp" alt=""{" fetchpriority=high" if n==0 else ""} decoding="async">' for n,x in enumerate(HOME))+'</div>'
def telefono(l): # video della piattaforma: tools/pagine/video.py
    pa,av=VID[l][3:];return f'<div class="vid rv"><video src="/video/piattaforma-{l}.mp4" poster="/video/piattaforma-{l}.webp" width="900" height="1000" muted loop playsinline preload="none" data-auto aria-label="{T[l]["mk"][0]}"></video><button type="button" data-p="{pa}" data-a="{av}" aria-label="{av}"></button></div>'
for l in LS:
    t=T[l];u=U[l]
    # ---- Proprietari
    p=f(u['pr']);s=rd(p);h1=re.search(r'<h1>(.*?)</h1>',s)[1]
    k=lambda a,z,q=0:s[s.index(a,q):s.index(z,s.index(a,q))+len(z)]
    svc=k('<h2 class="st c rv">','</h2><div class="svc rv">');i=s.index('<div class="svc rv">');j=s.index('</section>',i);servizi=s[i:j].rsplit('</div>',1)[0]
    ti=svc[:svc.index('</h2>')+5]
    i=s.index('<div class="num rv">');q=s.rindex('<h2 class="st c rv">',0,i);come=s[q:s.index('</section>',i)].rsplit('</div>',1)[0]
    i=s.index('<div class="bgrid');gi=s.rindex('<section class="sec',0,i);guide=s[gi:s.index('</main>')]
    area='https://vr.krossbooking.com/iflivingstays/login?logout=true'
    m=f'<section class="oh sera"><div class="w"><div><span class="eb">{t["eb"]}</span><h1>{h1}</h1><p class="lede">{t["pl"]}</p><div class="row"><a class="btn" href="#form">{t["cta"]} {fr}</a><a class="btn l" href="{area}" rel="noopener">{t["area"]}</a></div></div>{mock(l)}</div></section>'
    def disegni(b,ks):
        b=re.sub(r'<object class="di".*?</object>','',b,flags=re.S);it=iter(ks)
        return re.sub(r'<div><h3>',lambda _:f'<div><object class="di" type="image/svg+xml" data="/img/blog/{next(it)}.svg" aria-hidden="true" tabindex="-1"></object><h3>',b)
    servizi=disegni(servizi,('annunci','prezzi','ospiti','pulizie','manutenzione','burocrazia'));come=disegni(come,('passo1','passo2','passo3','passo4'))
    m+=f'<section class="sec"><div class="w">{ti}{servizi}</div></section><section class="sec alt how"><div class="w">{come}</div></section>'
    m+=f'<section class="sec"><div class="w split od">{telefono(l)}<div class="rv"><h2 class="st">{t["mh"]}</h2><p class="lede">{t["ml"]}</p><ul class="fa">'+''.join(f'<li>{ic(a)}<span><b>{b}</b>{c}</span></li>' for a,(b,c) in zip(('cal','msg','graf'),t['mi']))+f'</ul><a class="btn o" href="{area}" rel="noopener">{t["area"]} {fr}</a></div></div></section>'
    guide=re.sub('^<section class="sec">','<section class="sec alt">',guide)
    wr(p,main(s,m+quiz(l)+faq(l)+guide))
    # ---- Chi siamo: ritratti, due strade brevi, tre scene (testi in noi.py)
    p=f(u['cs']);s=rd(p);q=NOI[l];n=P[l]
    m='<section class="spl spc">'+''.join(f'<article tabindex="0"><img src="/img/{a.lower()}-g.webp" alt="{a}, Living Stays" decoding="async"><div><h2>{a}</h2><p class="q">{x[0]}</p><div class="mo"><p>{x[1]}</p></div></div></article>' for a,x in (('Ivana',q['i']),('Francesco',q['f'])))+'</section>'
    passi=lambda Z,ks,c:f'<ol class="{c}">'+''.join(f'<li>{med(k)}<b>{a}</b><span>{b}</span></li>' for (a,b),k in zip(Z,ks))+'</ol>'
    m+=f'<section class="inc" data-inc><div class="w"><h1>{n["h"]}</h1><div class="inc-g">{passi(n["i"],("hotel","etna","laurea"),"l")}<div class="cen"><img src="/img/logo-stays.png" alt="Living Stays"></div>{passi(n["f"],("lingue","camion","palazzo"),"r")}<svg class="uni" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path vector-effect="non-scaling-stroke" d="M25 0C25 65 50 45 50 100M75 0C75 65 50 45 50 100"/></svg><p class="mot">{n["m"]}</p></div><div class="brb">'+''.join(f'<article class="{c} rv"><img src="/img/brand-{i}.svg" width="900" height="520" alt="" loading="lazy" decoding="async"><div><h2>{a}</h2><p>{b}</p></div></article>' for (a,b),c,i in ((n['b'],'bb1','case'),(n['o'],'bb2','ricordi')))+'</div><div class="sto">'+''.join(f'<details class="ac"><summary>{n["s"]} {a}</summary><div><p>{x[1]}</p></div></details>' for a,x in (('Ivana',q['i']),('Francesco',q['f'])))+'</div></div></section>'
    m+=f'<section class="sec alt"><div class="w"><h2 class="st c">{q["o"]}</h2><div class="nic">'+''.join(f'<a class="rv" href="{h}"><span class="arc"><object type="image/svg+xml" data="/img/scena-{k}.svg" aria-hidden="true" tabindex="-1"></object></span><h3>{a}</h3><p>{b}</p></a>' for h,k,(a,b) in zip((u['st'],u['xp'],u['pr']),('case','esperienze','proprietari'),q['c']))+'</div></div></section>'
    m+=f'<section class="sec mp" data-map><div class="w"><div class="mp-t"><h2 class="st">{t["dv"]}</h2><p class="lede">{t["dl"]}</p><ul>'+''.join(f'<li><a class="{"on" if n==0 else ""}" data-n="{n}" href="{DET[l]}{c[0]}/"><img src="/img/p/{c[1]}.webp" alt="" loading="lazy" decoding="async"><span><small>{a}</small><b>{b}</b>{d}</span></a></li>' for n,((a,b,d),c) in enumerate(zip(t['pos'],CASE)))+f'</ul></div>{mappa(l)}</div></section>'
    m+=f'<section class="sec wa"><div class="w rv"><h2>{t["fh"]}</h2><p class="lede">{t["fl"]}</p><div class="row"><a class="btn" href="{u["ct"]}">{t["fa"]} {fr}</a><a class="btn l" href="{u["pr"]}">{t["fb"]}</a></div></div></section>'
    wr(p,main(s,m))
    # ---- Contatti: una conversazione che raccoglie tutto, poi WhatsApp o email (testi in noi.py)
    p=f(u['ct']);s=senzaduo(rd(p));eb=re.search(r'<span class="eb">(.*?)</span>',s)[1];h1=re.search(r'<h1>(.*?)</h1>',s)[1];n=CHAT[l]
    li=''.join(f'<li><small>{a}</small><a href="{h}">{"<i class=ico></i>" if "instagram" in h else ""}{b}</a></li>' for a,(b,h) in zip(n['dt'][:3]+['Living Stays','Living Experiences'],(('+39 392 889 6029','tel:+393928896029'),('iflivingstays@gmail.com','mailto:iflivingstays@gmail.com'),('livingexperiences26@gmail.com','mailto:livingexperiences26@gmail.com'),('@living_stays','https://www.instagram.com/living_stays/'),('@_livingexperiences_','https://www.instagram.com/_livingexperiences_/'))))
    dati=json.dumps({**{k:v for k,v in n.items() if k not in ('lede','dt')},'f':FL,'l':l},ensure_ascii=False).replace('</','<\\/')
    m=f'<section class="cha"><img class="cha-g" src="/img/golfo.svg" width="2400" height="1200" alt=""><div class="w"><div class="cha-t"><span class="eb">{eb}</span><h1>{h1}</h1><p class="lede">{n["lede"]}</p><ul class="ctl">{li}</ul></div><div class="box"><header><span class="fcz"><img src="/img/ivana.webp" alt="Ivana"><img src="/img/francesco.webp" alt="Francesco"></span><div><b>Ivana &amp; Francesco</b><small>Living Stays</small></div><button type="button" data-re hidden aria-label="{n["re"]}">↺<span> {n["re"]}</span></button></header><div class="pgr" aria-hidden="true"><i></i></div><div class="log" aria-live="polite"><noscript><a class="btn" href="https://wa.me/393928896029">{t["wa"]}</a></noscript></div><div class="ris"></div><button type="button" class="ind" hidden>← {n["back"]}</button><template class="tf"><div class="frb">{med("palazzo")}</div></template><template class="ti">{"".join(med(x) for x in ("palazzo","etna","firma","camion","lingue"))}</template><script type="application/json" data-chat>{dati}</script></div></div></section>'
    wr(p,main(s,m+duo(l)))
    # ---- Strutture: titolo, tre archi e ricerca
    p=f(u['st']);s=senzaduo(rd(p)).replace(*t['lino'])
    i=s.index('<section class="ph cs-ph');j=s.index('</section>',i)+10;o=s[i:j];g=lambda r:re.search(r,o,re.S)[1]
    ar=''.join(f'<img class="a{n}" src="{FK(x)}" alt="{a}" decoding="async">' for n,(x,a) in enumerate((('2/17822238331839','Pantano House'),('villa','Villa Anna'),('7/17863784081052','Kleos'))))
    s=s[:i]+f'<section class="ph cs-ph arc3"><img class="arc3-g" src="/img/borgo.svg" width="2400" height="1200" alt=""><div class="w"><div class="arc3-t"><span class="eb">{g(r'<span class="eb">(.*?)</span>')}</span><h1>{g(r"<h1>(.*?)</h1>")}</h1><p class="lede">{g(r'<p class="lede">(.*?)</p>')}</p></div><div class="arc3-i">{ar}</div>{g(r"(<form.*?</form>)")}</div></section>'+s[j:]
    i,j=sez(s,'sec revsec')
    ca=lambda n:R.carta(l,R.CASE[n],'Pantano House')
    rv=f'<section class="sec revsec" id="recensioni"><div class="w"><h2 class="st">{t["rh"]}</h2><p class="lede">{t["rl"]}</p>{R.voti(l,("Airbnb","Booking"))}<div class="grs g3"><div>{ca(0)}{ca(4)}</div><div>{ca(3)}</div><div>{ca(2)}{ca(1)}{""}</div></div></div></section>'
    wr(p,s[:i]+duo(l)+rv+s[j:])
    # ---- Home
    p=f(u['ho']);s=senzaduo(rd(p));i,j=sez(s,'sec revsec')
    vt=f'<section class="sec revsec"><div class="w c"><h2 class="st">{t["vh"]}</h2><p class="lede">{t["vl"]}</p>{R.voti(l,("Airbnb","Google","GetYourGuide"))}<div class="row"><a class="btn o" href="{u["st"]}#recensioni">{t["vb"][0]}</a><a class="btn o" href="{u["xp"]}#recensioni">{t["vb"][1]}</a></div></div></section>'
    s=s[:i]+vt+s[j:]
    s=re.sub(r'<div class="hx-m[^"]*" aria-hidden="true">.*?</div>',HX,s,count=1,flags=re.S)
    s=re.sub(r'<li>★ [^<]*</li>',f'<li>{t["voto"]}</li>',s)
    s=re.sub(rf'(<a class="btn" href="{u["pr"]}">)[^<]*<',lambda m:f'{m[1]}{t["host"]} <',s)
    i,j=sez(s,'why');wr(p,s[:j]+duo(l)+s[j:])
print('ok')
