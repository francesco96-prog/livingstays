"""Home: storie delle esperienze (anche nella pagina Esperienze), «Prenota direttamente», «La tua casa, nelle mani giuste».
Dopo tools/esperienze/genera.py e tools/pagine/genera.py, prima di piede.py. Si può rilanciare."""
import os,re,sys
from html import unescape
B=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,B);sys.path.insert(0,os.path.join(B,'..','blog'));S=os.path.join(B,'..','..','site')
from testi import T,U,LS
from illustrazioni import CSS,casa
CAT={'it':'/esperienze/catalogo/','en':'/en/experiences/catalogue/','es':'/es/experiencias/catalogo/','fr':'/fr/experiences/catalogue/','de':'/de/erlebnisse/katalog/'}
# foto migliore per ogni tour, nell'ordine in cui scorrono
FO={'trek':[('summit','t-etna'),('etna-3000','etna-3000-1'),('valle-del-bove','valle-del-bove-5'),('crateri-silvestri','crateri-silvestri-1'),('quad','quad-1'),('monti-sartorius','monti-sartorius-2')],
 'taste':[('vino','vino-3'),('vino','vino-2'),('vino','vino-1'),('vino','vino-7'),('vino','vino-6')],
 'lux':[('barca-gruppo','barca-gruppo-1'),('barca-privata','barca-privata-1v'),('t-siracusa','barca-gruppo-4'),('t-catania','t-catania'),('sub','sub-2')]}
W={'it':('Apri il tour','Foto precedente','Foto successiva','Qui ti rispondiamo noi','Siamo arrivati!','Benvenuti, vi aspettiamo!'),'en':('View the tour','Previous photo','Next photo','It’s us who reply','We’ve arrived!','Welcome, we’re waiting for you!'),'es':('Ver el tour','Foto anterior','Foto siguiente','Aquí te respondemos nosotros','¡Hemos llegado!','¡Bienvenidos, os esperamos!'),'fr':('Voir le tour','Photo précédente','Photo suivante','Ici, c’est nous qui répondons','Nous sommes arrivés !','Bienvenue, on vous attend !'),'de':('Zur Tour','Vorheriges Foto','Nächstes Foto','Hier antworten wir selbst','Wir sind da!','Willkommen, wir freuen uns!')}
rd=lambda p:open(os.path.join(S,p),encoding='utf-8').read()
def wr(p,t): open(os.path.join(S,p),'w',encoding='utf-8').write(t)
f=lambda u:(u.strip('/')+'/index.html').strip('/')
def tours(h):
    r={}
    for a in re.findall(r'<a class="xi".*?</a>',h,re.S):
        k=re.search(r'src="/img/esp/([^"]+)\.webp"',a)[1];k=k if k.startswith('t-') else re.sub(r'-\d+$','',k)
        r[k]=(re.search(r'href="([^"]*)"',a)[1],re.search(r'<b>(.*?)</b>',a)[1])
    return r
def panorama(t): # testata delle esperienze: il logo dentro al panorama animato
    if 'class="pan"' in t: return t
    r=r'<section class="sec alt"><div class="w"><div class="c rv"><img class="logo2"[^>]*><h2 class="st">(.*?)</h2><p class="lede"[^>]*>(.*?)</p></div><!--storie-->'
    t,n=re.subn(r,r'<section class="sec alt pan-s"><div class="pan"><img src="/img/panorama-esperienze.svg" width="2400" height="1300" alt="" loading="lazy" decoding="async"><div class="w"><img class="plg" src="/img/logo-experiences.png" alt="Living Experiences" loading="lazy"><h2>\1</h2><p class="lede">\2</p></div></div><div class="w"><!--storie-->',t)
    assert n==1;return t
def storie(l,h,testi):
    R=tours(h);w=W[l];o=''
    for n,((k,fo),(ti,su)) in enumerate(zip(FO.items(),testi)):
        sl=''
        for i,(t,g) in enumerate(fo):
            u,nome=R[t];u=CAT[l]+'#richiesta' if u.startswith('https://wa.me') else u
            sl+=f'<a href="{u}"{"" if i==0 else " tabindex=-1 aria-hidden=true"} class="{"on" if i==0 else ""}"><img src="/img/esp/{g}.webp" alt="{nome}" loading="lazy" decoding="async"><span><b>{nome}</b><em>{w[0]} <i aria-hidden="true">→</i></em></span></a>'
        o+=f'<div class="sto3 rv" data-storie style="--n:{n}"><div class="sto3-f"><div class="sto3-b" aria-hidden="true">{"<i></i>"*len(fo)}</div>{sl}<button type="button" class="p" aria-label="{w[1]}">‹</button><button type="button" class="n" aria-label="{w[2]}">›</button></div><h3>{ti}</h3><p>{su}</p></div>'
    return f'<!--storie--><div class="stos">{o}</div><!--/storie-->'
CT={'it':('Gira la cartolina','Torna alla foto'),'en':('Flip the postcard','Back to the photo'),'es':('Gira la postal','Volver a la foto'),'fr':('Retourner la carte','Revoir la photo'),'de':('Postkarte umdrehen','Zurück zum Foto')}
CC={'it':('Vuoi vederle tutte, con durata e difficoltà?','Apri il catalogo'),'en':('Want to see them all, with length and difficulty?','Open the catalogue'),'es':('¿Quieres verlas todas, con duración y dificultad?','Abrir el catálogo'),'fr':('Envie de toutes les voir, avec durée et difficulté ?','Ouvrir le catalogue'),'de':('Alle Touren mit Dauer und Schwierigkeit ansehen?','Katalog öffnen')}
BO=['<path fill="#f0b985" d="M0 0h60v72H0z"/><circle cx="46" cy="16" r="7" fill="#ffe7b0"/><path fill="#4e3a33" d="M0 72V60l24-32h10l26 34v10z"/><path fill="#fff" d="M24 28h10l7 9-7-2-4 7-6-6-6 3z"/>','<path fill="#a9b994" d="M0 0h60v72H0z"/><path fill="#fbf8f2" d="M18 12h24q2 24-10 27v17h9v5H19v-5h9V39q-12-3-10-27z"/><path fill="#8c2f39" d="M19 23h22q-1 13-11 14-10-1-11-14z"/>','<path fill="#cfe3e0" d="M0 0h60v72H0z"/><path fill="#2f6f73" d="M0 48h60v24H0z"/><path fill="#fbf8f2" d="M32 12l17 30H32zM28 20v22H15z"/><path fill="#b5583a" d="M10 45h40l-7 12H17z"/>']
PF='<img class="pc-p" src="/img/esp/vino-4.webp" alt="" loading="lazy" decoding="async">'
def cartoline(l,h,testi): # Esperienze: tre cartoline che si girano, con dietro i tour (in Home ci sono le storie)
    R=tours(h);o=''
    for n,((k,fo),(ti,su)) in enumerate(zip(FO.items(),testi)):
        tt=dict.fromkeys(x for x,_ in fo);li=''
        for x in tt:
            u,nome=R[x];u=CAT[l]+'#richiesta' if u.startswith('https://wa.me') else u;li+=f'<li><a href="{u}">{nome} <span aria-hidden="true">→</span></a></li>'
        bo=f'<svg class="pc-s" viewBox="-6 -6 72 84" aria-hidden="true"><path fill="#fff" stroke="#fff" stroke-width="9" stroke-dasharray="0 9" stroke-linecap="round" d="M0 0h60v72H0z"/>{BO[n]}</svg><svg class="pc-t" viewBox="0 0 150 70" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="35" cy="35" r="31"/><circle cx="35" cy="35" r="21"/><path d="M70 20q10-8 20 0t20 0 20 0 18 0M72 32q10-8 20 0t20 0 20 0 16 0M72 44q10-8 20 0t20 0 20 0 16 0"/></g><text x="35" y="39" text-anchor="middle" font-size="11" font-family="Georgia,serif" fill="currentColor">SICILIA</text></svg>'
        o+=f'<div class="pc rv" data-cart><div class="pc-in"><div class="pc-a"><img src="/img/esp/{("summit-1","vino-5","t-mare")[n]}.webp" alt="{ti}" decoding="async" fetchpriority="low"><b aria-hidden="true">{ti}</b><button type="button" class="pc-b" aria-label="{CT[l][0]}: {ti}"><span>{CT[l][0]} ↻</span></button></div><div class="pc-r">{bo}<div class="pc-x"><h3>{ti}</h3><p>{su}</p></div><ul>{li}</ul>{PF if len(tt)<3 else ''}<button type="button" class="pc-c">↻ {CT[l][1]}</button></div></div></div>'
    return f'<!--storie--><div class="pcs" id="cartoline">{o}</div><p class="nott-k"><span>{CC[l][0]}</span><a class="btn" href="{CAT[l]}">{CC[l][1]} <span aria-hidden="true">→</span></a></p><!--cri--><!--/cri--><!--/storie-->'
def metti(t,l,h,storie=None):
    storie=storie or globals()['storie']
    if '<!--storie-->' in t:
        te=re.findall(r'<h3>(.*?)</h3><p>(.*?)</p></div>',t[t.index('<!--storie-->'):t.index('<!--/storie-->')])
        return re.sub(r'<!--storie-->.*?<!--/storie-->',lambda m:storie(l,h,te),t,flags=re.S)
    i=t.index('<div class="xcat">');j=t.index('<small>03</small>',i);j=t.index('</div>',t.index('</a>',j))+6
    return t[:i]+storie(l,h,re.findall(r'<h3>(.*?)</h3><p>(.*?)</p>',t[i:j]))+t[j:]
def scena(l):
    w=W[l];K,G,L,A,TC,V='#2b1f16','#b8892b','#e2c98f','#fbf8f2','#b5583a','#2f6f73'
    b=lambda x,y,t,bg,fg,an,c:f'<g class="{c}"><g class="h"><rect x="{x}" y="{y}" width="{len(t)*10.4+44:.0f}" height="54" rx="27" fill="{bg}"/><text x="{x+22}" y="{y+34}" font-size="21" fill="{fg}" style="font-family:Jost,system-ui,sans-serif">{t}</text></g></g>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 600">{CSS}<style>.lu{{animation:lu 5s ease-in-out infinite alternate}}@keyframes lu{{from{{opacity:.35}}to{{opacity:.75}}}}</style>
<path fill="#1f464f" d="M0 0h720v600H0z"/><circle cx="640" cy="74" r="40" fill="#ffe7b0"/><circle cx="657" cy="63" r="37" fill="#1f464f"/><g fill="#fff" opacity=".7"><circle cx="70" cy="70" r="2.500"/><circle cx="180" cy="40" r="2"/><circle cx="470" cy="60" r="2.500"/><circle cx="690" cy="210" r="2"/></g>
<path fill="#183840" d="M300 470L520 214q20-10 44 0L760 440v60H300z"/><path fill="#cfdcdc" opacity=".85" d="M520 214q20-10 44 0l38 44-22-4-16 26-20-20-22 28-14-26-22 8z"/><path fill="#16323a" d="M0 500H720V600H0z"/>
<path fill="#d9a86c" d="M60 90h330v430H60z"/><path fill="#c9965a" d="M60 90h330v16H60zM46 78h358v16H46z"/><path fill="{A}" d="M128 520V286a97 97 0 0 1 194 0V520z"/><path fill="#ffdf9a" d="M144 520V288a81 81 0 0 1 162 0V520z"/><path class="lu" fill="#fff3cf" d="M144 520L60 600H400L306 520z"/><path fill="#c97f55" d="M236 520V420h52v100z" opacity=".9"/><path fill="{V}" d="M244 420q-6-46 18-74 22 28 18 74z"/><circle cx="196" cy="330" r="20" fill="{G}"/><path stroke="#a67c33" stroke-width="3" d="M196 207v104"/><path fill="{V}" d="M144 520V288q0-34 24-58v276z"/><circle cx="160" cy="406" r="5" fill="{L}"/>
<g class="a"><path fill="{K}" d="M356 210h8v26h-8z"/><path class="lu" fill="#ffe9ad" d="M344 236h32l8 40h-48z"/></g><path fill="#eadcc0" d="M112 520h226v18H112z"/>
<g><path fill="none" stroke="{K}" stroke-width="7" d="M436 424v-40h44v40"/><rect x="404" y="424" width="108" height="112" rx="14" fill="{TC}"/><path stroke="#96452d" stroke-width="6" d="M430 424v112M486 424v112"/><circle cx="426" cy="542" r="8" fill="{K}"/><circle cx="490" cy="542" r="8" fill="{K}"/></g><g><path fill="none" stroke="{K}" stroke-width="6" d="M546 470v-26h30v26"/><rect x="526" y="470" width="70" height="66" rx="11" fill="{G}"/><path stroke="#8a661c" stroke-width="5" d="M526 498h70"/></g>
{b(400,316,w[4],'#fff',K,'','a')}{b(300,152,w[5],G,'#fff','','b')}</svg>'''
AVV=lambda l:'<span class="fcz"><img src="/img/ivana.webp" alt="Ivana" loading="lazy"><img src="/img/francesco.webp" alt="Francesco" loading="lazy"></span>'
for l in LS:
    u=U[l];t=T[l];w=W[l];hub=rd(f(u['xp']));wr(f(u['xp']),metti(hub,l,hub,cartoline).replace('<section class="sec"><div class="w"><!--storie-->','<section class="sec nott"><div class="w"><!--storie-->'))
    p=f(u['ho']);s=panorama(metti(rd(p),l,hub));wr(f'img/arrivo-{l}.svg',scena(l))
    # prenota direttamente
    i=s.index('<section class="why');j=s.index('</section>',i)+10;o=s[i:j]
    h=re.search(r'<h2[^>]*>(.*?)</h2>',o)[1];pa=re.search(r'</h2><p[^>]*>(.*?)</p>',o)[1];li=re.findall(r'<li>(.*?)</li>',o);li=[re.sub('<[^>]+>','',x) for x in li];b=re.search(r'<a class="btn"[^>]*>.*?</a>',o)[0]
    new=f'<section class="why wn"><div class="w"><div class="wn-t rv"><h2 class="st">{h}</h2><p class="lede">{pa}</p><div class="wn-a">{b}<div class="wn-p">{AVV(l)}<span>{w[3]}</span></div></div></div><div class="wn-i rv"><object type="image/svg+xml" data="/img/arrivo-{l}.svg" aria-hidden="true" tabindex="-1"></object></div><ul>'+''.join(f'<li><i></i>{x}</li>' for x in li)+'</ul></div></section>'
    s=s[:i]+new+s[j:]
    # proprietari
    i=s.rindex('<section class="sec',0,s.index('</main>'));o=s[i:s.index('</section>',i)+10];d=o[o.index('<span class="eb">'):o.rindex('</a>')+4]
    m=t['mk'];new=f'<section class="sec own"><div class="w split"><div class="own-i rv"><img class="g1" src="https://cdn.krossbooking.com/iflivingstays/images/3/2/17822238331839.jpg" alt="Pantano House, Catania" loading="lazy" decoding="async"><img class="g2" src="https://cdn.krossbooking.com/iflivingstays/images/3/7/17863784081052.jpg" alt="Kleos, Porto Empedocle" loading="lazy" decoding="async"><span class="nt n1">{m[2]}</span><span class="nt n2">{m[3]}</span></div><div class="rv">{d}</div></div></section>'
    s=s[:i]+new+s[i+len(o):];wr(p,s)
    p={'it':'blog/index.html'}.get(l,f'{l}/blog/index.html');s=rd(p)
    if 'blogt' not in s: s=s.replace('<section class="ph"><div class="w">','<section class="ph blogt"><img class="sx" src="/img/blog-sx.svg" alt="" width="400" height="358"><img class="dx" src="/img/blog-dx.svg" alt="" width="400" height="358"><div class="w">',1);wr(p,s)
print('home ok')
