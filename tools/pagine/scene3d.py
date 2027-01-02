"""Versione C: le scene 3D (site/img/3d) al posto di foto e disegni in Proprietari, Chi siamo, Contatti, Guide, Transfer e Domande; intestazione «Le nostre case» in Home.
Si lancia dopo home_c.py e prima di seo/dati.py. Le scene si rifanno con tools/scene3d (Blender)."""
import re,glob,json,os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fascia import JS as FASCIA
from conf3d import conf
rd=lambda p:open(p,encoding='utf-8').read()
def wr(p,t): open(p,'w',encoding='utf-8').write(t)
I3=lambda n,s='100vw',lz=True,cl='',alt='':f'<img{f" class={cl}" if cl else ""} src="/img/3d/{n}.webp" srcset="/img/3d/{n}-m.webp 1100w,/img/3d/{n}.webp 2400w" sizes="{s}" alt="{alt}" decoding="async"{" loading=lazy" if lz else " fetchpriority=high"}>'
IND={'it':('','proprietari','chi-siamo','contatti','blog'),'en':('en/','owners','about','contact','blog'),'es':('es/','propietarios','quienes-somos','contacto','blog'),'fr':('fr/','proprietaires','a-propos','contact','blog'),'de':('de/','eigentuemer','ueber-uns','kontakt','blog')}
B='tools/pagine/c_base'; MK={'proprietari':'oh3-t','chisiamo':'class="bro"','contatti':'cha-3','blog':'blog3'} # pagine com'erano prima, per rifarle ogni volta da capo
def pagine():
    for l,(b,*k) in IND.items():
        for n,x in zip(MK,k): yield l,n,f'site/{b}{x}/index.html'
if '--prima' in sys.argv:
    for l,n,p in pagine():
        if os.path.exists(p) and MK[n] in rd(p) and os.path.exists(f'{B}/{l}-{n}.html'): t=rd(p);i,j=t.index('<main'),t.index('</main>');wr(p,t[:i]+rd(f'{B}/{l}-{n}.html')+t[j:])
    sys.exit()
for l,n,p in pagine():
    if os.path.exists(p) and MK[n] not in rd(p): t=rd(p);wr(f'{B}/{l}-{n}.html',t[t.index('<main'):t.index('</main>')])
CASE={'it':('Scegli la tua Sicilia','Un balcone sul barocco di Catania, una villa con piscina tra gli ulivi, una suite a dieci minuti dalla Scala dei Turchi. Case diverse, la stessa cura.',('Il barocco','Gli ulivi','Il mare')),
'en':('Choose your Sicily','A balcony over baroque Catania, a villa with a pool among the olive trees, a suite ten minutes from the Scala dei Turchi. Different homes, the same care.',('Baroque','Olive groves','The sea')),
'es':('Elige tu Sicilia','Un balcón sobre la Catania barroca, una villa con piscina entre olivos, una suite a diez minutos de la Scala dei Turchi. Casas distintas, el mismo cuidado.',('El barroco','Los olivos','El mar')),
'fr':('Choisissez votre Sicile','Un balcon sur Catane la baroque, une villa avec piscine parmi les oliviers, une suite à dix minutes de la Scala dei Turchi. Des maisons différentes, le même soin.',('Le baroque','Les oliviers','La mer')),
'de':('Wählen Sie Ihr Sizilien','Ein Balkon über dem barocken Catania, eine Villa mit Pool zwischen Olivenbäumen, eine Suite zehn Minuten von der Scala dei Turchi. Verschiedene Häuser, dieselbe Sorgfalt.',('Barock','Olivenhaine','Das Meer'))}
CITTA=('Catania','Calascibetta','Porto Empedocle')
UI={'it':('Tocca una stanza','Prima','Con noi','Trascina per confrontare','Tutta la casa'),'en':('Tap a room','Before','With us','Drag to compare','The whole house'),'es':('Toca una habitación','Antes','Con nosotros','Arrastra para comparar','Toda la casa'),'fr':('Touchez une pièce','Avant','Avec nous','Glissez pour comparer','Toute la maison'),'de':('Tippen Sie auf ein Zimmer','Vorher','Mit uns','Ziehen zum Vergleichen','Das ganze Haus')}
U2={'it':('Giorno','Sera','Stanza precedente','Stanza successiva'),'en':('Day','Evening','Previous room','Next room'),'es':('Día','Noche','Habitación anterior','Habitación siguiente'),'fr':('Jour','Soir','Pièce précédente','Pièce suivante'),'de':('Tag','Abend','Vorheriges Zimmer','Nächstes Zimmer')}
BZ=os.environ.get('BOZZE','0')=='1' # le bozze da confrontare; a scelta fatta si tiene solo la prima della lista SCELTE
SCELTE=dict(facciamo=1,funziona=1)
FOTO=0 # Chi siamo: 0 mostra le tre versioni delle foto da scegliere, 1-2-3 tiene solo quella scelta
ST=json.load(open('tools/pagine/dati/stanze.json')) if os.path.exists('tools/pagine/dati/stanze.json') else [[20+30*(i%3),30+35*(i//3),24,24] for i in range(6)]
SV=('annunci','prezzi','ospiti','pulizie','manutenzione','burocrazia')
def bozze(nome,tit,B,alt=''):
    n=len(B)
    if not BZ: return f'<section class="bzs {alt}"><h2>{tit}</h2><div class="bz on">{B[SCELTE[nome]-1]}</div></section>'+('<!--conf-->' if nome=='funziona' else '')
    t=''.join(f'<button type="button" aria-pressed="{str(not i).lower()}">{x}</button>' for i,x in enumerate(('Bozza 1','Bozza 2','Bozza 3')[:n]))
    return f'<section class="bzs {alt}" data-bozze><h2>{tit}</h2><div class="bz-t">{t}</div>'+''.join(f'<div class="bz{"" if i else " on"}">{b}</div>' for i,b in enumerate(B))+'</section>'
def servizi(l,V):
    u=UI[l]
    g=U2[l]
    b1=f'{FASCIA}<div class="spc3" data-spc><div class="spc-s"><div class="spc-z">{I3("spac-giorno","(max-width:960px) 210vw,100vw")}<i class="spc-o"></i>'+''.join(f'<button type="button" style="left:{x}%;top:{y}%;width:{w}%;height:{h}%" aria-label="{a}"><span><i></i>{a}</span></button>' for (x,y,w,h),(a,_) in zip(ST,V))+f'</div></div><button type="button" class="spc-g" aria-pressed="false" data-a="{g[1]}" data-b="{g[0]}"><i></i><span>{g[1]}</span></button><div class="spc-t"><p class="spc-h">{u[0]}</p>'+''.join(f'<article><h3>{a}</h3><p>{b}</p></article>' for a,b in V)+f'<div class="spc-c"><button type="button" data-v="-1" aria-label="{g[2]}">←</button><div role="group"><button type="button" data-pd="0" aria-pressed="true">{u[1]}</button><button type="button" data-pd="1" aria-pressed="false">{u[2]}</button></div><button type="button" data-v="1" aria-label="{g[3]}">→</button></div><button type="button" class="spc-x">{u[4]}</button></div></div>'
    b2='<div class="ele" data-ele><ul>'+''.join(f'<li{" class=on" if not i else ""}><button type="button"><b>{a}</b></button><p>{b}</p></li>' for i,(a,b) in enumerate(V))+'</ul><div class="ele-i">'+''.join(f'<div{" class=on" if not i else ""}><img src="/img/3d/st{i+1}.webp" alt="" loading="lazy" decoding="async"></div>' for i in range(6))+'</div></div>'
    b3='<div class="w svc sva">'+''.join(f'<div><object class="di" type="image/svg+xml" data="/img/blog/{k}.svg" aria-hidden="true" tabindex="-1"></object><h3>{a}</h3><p>{b}</p></div>' for k,(a,b) in zip(SV,V))+'</div>'
    return [b1,b2,b3]
def passi(l,V):
    u=UI[l]
    li='<ol>'+''.join(f'<li{" class=on" if not i else ""}><button type="button"><b>{a}</b><span>{b}</span></button></li>' for i,(a,b) in enumerate(V))+'</ol>'
    b1=f'<div class="viv" data-viv><div class="viv-i">'+''.join(f'<img{" class=on" if not i else ""} src="/img/3d/fase{i+1}.webp" alt="" loading="lazy" decoding="async">' for i in range(4))+f'</div>{li}</div>'
    b2=f'<div class="pdp" data-pdp><div class="pdp-i"><img src="/img/3d/fase4.webp" alt="" loading="lazy" decoding="async"><div class="pdp-a"><img src="/img/3d/fase1.webp" alt="" loading="lazy" decoding="async"></div><span class="a">{u[1]}</span><span class="b">{u[2]}</span><input type="range" min="0" max="100" value="50" aria-label="{u[3]}"><i class="pdp-l" aria-hidden="true"></i></div><ol>'+''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in V)+'</ol></div>'
    b3='<div class="w num sva">'+''.join(f'<div><object class="di" type="image/svg+xml" data="/img/blog/passo{i+1}.svg" aria-hidden="true" tabindex="-1"></object><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(V))+'</div>'
    return [b1,b2,b3]
voci=lambda h:re.findall(r'<h3>(.*?)</h3><p>(.*?)</p>',h,re.S)
for l,(b,pr,cs,co,bl) in IND.items():
    # Home
    p=f'site/{b}index.html';t=rd(p)
    if 'class="man"' in t:
        h,q,tb=CASE[l];tr=dict(zip(CITTA,tb));k=[x.strip() for x in re.findall(r'<p class="tri-k">(.*?) ·',t)]
        bt=''.join(f'<button type="button"{" class=on" if not i else ""}><b>{tr.get(c,c)}</b><small>{c}</small></button>' for i,c in enumerate(k))
        t=re.sub(r'<section class="man".*?</section>',lambda m:f'<section class="scg"><h2>{h}</h2><p>{q}</p><div class="scg-b" data-scg>{bt}</div></section>',t,flags=re.S)
        t=t.replace('<b data-ora>--:--</b></p>','<b data-ora>--:--</b><a class="met" data-met hidden href="https://www.yr.no/en/forecast/daily-table/2-2525068/Italy/Sicily/Catania/Catania" target="_blank" rel="noopener" title="Dati meteo: MET Norway"></a></p>')
        d=re.search(r'<section class="ul2">(.*?)</section>',t,re.S)
        if d:
            V=re.findall(r'<a href="([^"]*)"><b>(.*?)</b><span>(.*?)</span>',d[1]);t=t.replace(d[0],'<!--duo--><section class="duo-s">'+'<div class="duo3">'+''.join(f'<a href="{u}">{I3(n,"(max-width:760px) 100vw,50vw")}<span><b>{a}</b>{x}</span><i aria-hidden="true">→</i></a>' for (u,a,x),n in zip(V,("trans","faq")))+'</div></section><!--/duo-->')
        wr(p,t)
    # Proprietari
    p=f'site/{b}{pr}/index.html';t=rd(p)
    if 'oh3-t' not in t:
        o=re.search(r'<section class="oh sera">.*?</section>',t,re.S)[0];sx=re.search(r'<div class="w"><div>(.*?</div>)</div>',o,re.S)[1];av=re.findall(r'<li [^>]*>(.*?)</li>',o,re.S)
        t=t.replace(o,f'<section class="oh oh3">{I3("prop","100vw",False,"oh3-i")}<div class="oh3-t">{sx}</div><ul aria-hidden="true">'+''.join(f'<li>{x}</li>' for x in av)+'</ul></section>')
        for cl,n,f in (('svc','facciamo',servizi),('num','funziona',passi)):
            m=re.search(r'<section class="sec(?: alt how)?"><div class="w"><h2 class="st c rv">([^<]*)</h2><div class="'+cl+r' rv">(.*?)</div></div></div></section>',t,re.S);t=t.replace(m[0],bozze(n,m[1],f(l,voci(m[2]+'</div>')),'chi' if cl=='num' else ''))
        t=t.replace('<!--conf-->',conf(l));wr(p,t)
    # Chi siamo
    p=f'site/{b}{cs}/index.html';t=rd(p)
    if 'class="bro"' not in t:
        V=re.findall(r'<article tabindex="0"><img src="([^"]*)" alt="([^"]*)"[^>]*><div><h2>(.*?)</h2><p class="q">(.*?)</p>',t);h1=re.search(r'<h1>(.*?)</h1>',t)[1]
        nm=[n for a,x,n,q in V];K_={'Ivana':'ivana','Francesco':'francesco'};rit=lambda n,cl='':f'<img{cl} src="/img/{K_[n]}-r.webp" alt="{n}, Living Stays" decoding="async">'
        D1='<div class="due-1">'+''.join(f'<figure><img src="{a}" alt="{x}" decoding="async"><figcaption><b>{n}</b></figcaption></figure>' for a,x,n,q in V)+'</div>'
        D2='<div class="due-2">'+''.join(f'<figure class="{K_[n]}"><div><i></i>{rit(n)}</div><figcaption><b>{n}</b></figcaption></figure>' for n in nm)+'</div>'
        D3='<div class="due-3"><i class="d3-s"></i>'+''.join(f'<figure class="{K_[n]}">{rit(n)}<figcaption><b>{n}</b></figcaption></figure>' for n in nm)+'</div>'
        if FOTO: bz=(D1,D2,D3)[FOTO-1]
        else: bz='<div data-bozze><div class="bz-t">'+''.join(f'<button type="button" aria-pressed="{str(i==1).lower()}">{x}</button>' for i,x in enumerate(('Foto 1','Foto 2','Foto 3')))+'</div>'+''.join(f'<div class="bz{" on" if i==1 else ""}">{d}</div>' for i,d in enumerate((D1,D2,D3)))+'</div>'
        t=re.sub(r'<section class="spl spc">.*?</section>',lambda m:f'<section class="due"><h1>{h1}</h1>{bz}</section>',t,flags=re.S)
        t=t.replace(f'<div class="w"><h1>{h1}</h1><div class="inc-g">','<div class="w"><div class="inc-g">')
        t=re.sub(r'<div class="sto">.*?</details></div>','',t,flags=re.S)
        B=re.findall(r'<article class="bb\d rv">.*?<h2>(.*?)</h2><p>(.*?)</p></div></article>',t,re.S)
        m=re.search(r'<div class="brb">.*?</article></div>',t,re.S);t=t.replace(m[0],'')
        bro='<section class="bro">'+''.join(f'<article>{n}<div><h2>{a}</h2><p>{x}</p></div></article>' for (a,x),n in zip(B,(I3('logo',"(max-width:960px) 100vw,62vw"),'<img src="/img/f/obiettivo.webp" srcset="/img/f/obiettivo-m.webp 1000w,/img/f/obiettivo.webp 1800w" sizes="(max-width:960px) 100vw,62vw" alt="" loading="lazy" decoding="async">')))+'</section>'
        t=re.sub(r'(</section>)(<section class="sec alt"><div class="w"><h2[^>]*>[^<]*</h2><div class="nic">)',lambda m:m[1]+bro+m[2],t,count=1)
        for n in ('case','esp','propr'): t=re.sub(r'<span class="arc"><img class="" [^>]*></span>',lambda m:f'<span class="arc">{I3("proprv" if n=="propr" else n,"(max-width:760px) 90vw,400px")}</span >',t,count=1)
        t=t.replace('</span >','</span>');wr(p,t)
    # Contatti
    p=f'site/{b}{co}/index.html';t=rd(p);t=re.sub(r'<img class="cha-g"[^>]*>',lambda m:I3('cont','100vw',False,'cha-3'),t);wr(p,t)
    # Guide per proprietari
    p=f'site/{b}{bl}/index.html'
    if os.path.exists(p):
        t=rd(p)
        if 'blog3' not in t:
            t=re.sub(r'(<section class="ph) blogt(">)(.*?)(<div class="w">)',lambda m:f'{m[1]} blogt blog3{m[2]}{I3("propr","100vw",False)}{m[4]}',t,count=1,flags=re.S);wr(p,t)
# Transfer e Domande: gli stessi riquadri ovunque
for f in glob.glob('site/**/*.html',recursive=True):
    t=rd(f);m=re.search(r'<div class="w duo">(.*?)</div></section>',t,re.S)
    if not m: continue
    V=re.findall(r'<a class="rq rv" href="([^"]*)">.*?<b>(.*?)</b>(.*?)</span>',m[1],re.S)
    if len(V)!=2: print('duo?',f);continue
    wr(f,t.replace(m[0],'<div class="duo3">'+''.join(f'<a href="{u}">{I3(n,"(max-width:760px) 100vw,50vw")}<span><b>{a}</b>{x}</span><i aria-hidden="true">→</i></a>' for (u,a,x),n in zip(V,("trans","faq")))+'</div></section>'))
print('scene 3D ok')
