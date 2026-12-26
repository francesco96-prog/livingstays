"""Genera il catalogo e le schede delle esperienze (italiano). Uso: python3 tools/esperienze/genera.py
Testi e prezzi: dati.py. Foto: site/img/esp/<id>-<n>.webp"""
import re,os,json,sys
from urllib.parse import quote
from html import escape
sys.dont_write_bytecode=True
from dati import ESP,REC
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','site')
B='https://living-stays.com';WA='https://wa.me/393928896029?text='
rd=lambda p:open(os.path.join(S,p),encoding='utf-8').read()
def wr(p,t):
    p=os.path.join(S,p);os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w',encoding='utf-8').write(t)
LIV={1:'Relax',2:'Facile',3:'Medio',4:'Impegnativo'};CAT={'etna':'Etna','mare':'Mare','vino':'Vino'}
eur=lambda p:f'{p:.2f}'.replace('.',',') if p%1 else str(p)
UN={'persona':'a persona','barca':'per l’intera barca','quad':'per quad (1 o 2 persone)'}
UB={'persona':'a persona','barca':'a barca','quad':'a quad'}
def met(x):
    return f'<span class="mt" role="img" aria-label="Difficoltà: {LIV[x]}">'+''.join(f'<i{" class=on" if i<=x else ""}></i>' for i in range(1,5))+f'<b>{LIV[x]}</b></span>'
def im(e,i,first=False):
    return f'<img src="/img/esp/{e["id"]}-{i}.webp" alt="{escape(e["t"])}, foto {i}" decoding="async"'+('' if first else ' loading="lazy"')+'>'
def car(e,k):
    return f'<div class="car" data-car><div class="car-t">{"".join("<figure>"+im(e,i,i==1)+"</figure>" for i in range(1,k+1))}</div><button type="button" class="car-b p" aria-label="Foto precedente">‹</button><button type="button" class="car-b n" aria-label="Foto successiva">›</button><span class="car-c">1 / {k}</span></div>'
def card(e):
    u=f'/esperienze/{e["id"]}/'
    return f'<article class="xp" data-cat="{e["cat"]}" data-liv="{e["liv"]}">{car(e,4)}<a class="xp-b" href="{u}"><span class="k">{CAT[e["cat"]]} · {e["dur"]}</span><h3>{e["t"]}</h3><p>{e["sub"]}</p>{met(e["liv"])}<span class="cf"><span><strong>{eur(e["prezzo"])} €</strong> {UB[e["unita"]]}</span><b>Scopri →</b></span></a></article>'
def monte(e):
    if 'quota' not in e: return ''
    a,z=e['quota'];y=lambda m:210-(m-1000)*180/2400
    # versante sinistro della sagoma: da (40,210) a 1.000 m alla vetta (400,30) a 3.400 m
    x=lambda m:40+(m-1000)*360/2400
    f=lambda m:f'{m:,}'.replace(',','.')
    p='';lab=lambda m,t:f'<circle cx="{x(m):.0f}" cy="{y(m):.0f}" r="7"/><text x="{x(m)-14:.0f}" y="{y(m)-10:.0f}" text-anchor="end">{t} {f(m)} m</text>'
    if a and z-a<400: p=f'<circle cx="{x(a):.0f}" cy="{y(a):.0f}" r="7"/><path class="mo-l" pathLength="1" d="M{x(a):.0f} {y(a):.0f}L{x(z):.0f} {y(z):.0f}"/><circle cx="{x(z):.0f}" cy="{y(z):.0f}" r="7"/><text x="{x(z)-16:.0f}" y="{y(z)-10:.0f}" text-anchor="end">{f(a)}–{f(z)} m</text>'
    elif a: p=f'<path class="mo-l" pathLength="1" d="M{x(a):.0f} {y(a):.0f}L{x(z):.0f} {y(z):.0f}"/>'+lab(a,'Partenza')+lab(z,'Arrivo')
    else: p=lab(z,'Quota')
    t=f'Da {f(a)} a {f(z)} metri' if a else f'Quota {f(z)} metri'
    return f'<h2 class="cs-h">Quanto si sale</h2><svg class="mo" viewBox="-70 0 830 225" role="img" aria-label="{t}"><path class="mo-f" d="M40 210L400 30L432 44L452 34L720 210Z"/><text x="470" y="34" class="mo-v">Vetta, circa 3.400 m</text>{p}</svg>'
hub=rd('esperienze/index.html')
def page(url,title,desc,img,main,extra=''):
    h=hub[:hub.index('<main>')];f=hub[hub.index('</main>'):]
    h=re.sub(r'<link rel="alternate"[^>]*>','',h)
    h=re.sub(r'<title>.*?</title>',lambda m:f'<title>{escape(title)}</title>',h)
    h=re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*',lambda m:m[1]+escape(desc),h)
    h=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m[1]+escape(title),h)
    h=re.sub(r'(<link rel="canonical" href=")[^"]*',lambda m:m[1]+B+url,h)
    h=re.sub(r'(<meta property="og:image" content=")[^"]*',lambda m:m[1]+B+img,h)
    h=h.replace('</head>',extra+'</head>')
    f=f.replace('</body>','<script src="/esperienze.js" defer></script></body>') if 'esperienze.js' not in f else f
    wr(url.strip('/')+'/index.html',h+'<main>'+main+f)
recs=lambda:'<section class="sec revsec"><div class="w"><div class="c"><span class="eb">Recensioni da GetYourGuide</span><h2 class="st">Chi è già salito con noi</h2></div><div class="revs due">'+''.join(f'<figure class="rev"><div class="stars" aria-label="5 stelle su 5">★★★★★</div><blockquote>{t}</blockquote><figcaption>{a}</figcaption></figure>' for t,a in REC)+'</div><p class="rn">Recensioni del tour <a href="/esperienze/etna-3000/">Etna con jeep 4x4 e guida vulcanologica</a>.</p></div></section>'
# catalogo
extra='<div class="xcat xr"><a class="xc" href="'+WA+quote('Ciao, vorrei informazioni sul tour subacqueo')+'"><img src="/img/esp/sub-1.webp" alt="Tour subacqueo" loading="lazy" decoding="async"><div><h3>Tour subacqueo</h3><p>Scopri i fondali con chi li conosce.</p></div></a>'+''.join(f'<a class="xc" href="{WA+quote("Ciao, vorrei informazioni sulla barca a "+c)}"><img src="/img/esp/{i}.webp" alt="Mare" loading="lazy" decoding="async"><div><h3>Barca a {c}</h3><p>Escursione lungo la costa orientale.</p></div></a>' for c,i in [('Catania','barca-gruppo-4'),('Siracusa','barca-gruppo-2')])+'</div>'
chips=''.join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k=="tutte" else "false"}">{n}</button>' for k,n in [('tutte','Tutte'),('etna','Etna'),('mare','Mare'),('vino','Vino')])
liv=''.join(f'<option value="{k}">{v}</option>' for k,v in LIV.items())
main=f'''<section class="ph dk" style="background-image:url(/img/x/x-etna-notte.webp)"><div class="w"><span class="eb">Living Experiences</span><h1>Il catalogo completo</h1><p class="lede">Vulcano, mare e vino: scegli l’esperienza, guarda le foto e scrivici la data.</p></div></section><section class="sec cat"><div class="w"><div class="flt" role="group" aria-label="Filtra le esperienze">{chips}<label>Difficoltà<select data-liv-f><option value="">Qualsiasi</option>{liv}</select></label></div><p class="flt-n" aria-live="polite">{len(ESP)} esperienze</p><div class="xps">{''.join(card(e) for e in ESP)}</div></div></section><section class="sec alt" id="richiesta"><div class="w"><div class="c"><span class="eb">Su richiesta</span><h2 class="st">Ancora mare</h2></div>{extra}</div></section>{recs()}'''
page('/esperienze/catalogo/','Catalogo esperienze: Etna, Taormina e vino | Living Experiences','Tutte le esperienze Living Experiences in Sicilia: Etna in jeep 4x4, trekking, quad, barca a Taormina e degustazione in cantina. Foto, durata, difficoltà e prezzi.','/img/esp/summit-1.webp',main)
# schede
for e in ESP:
    u=f'/esperienze/{e["id"]}/';li=lambda l:''.join(f'<li>{x}</li>' for x in l)
    alt=[x for x in ESP if x is not e];alt.sort(key=lambda x:x['cat']!=e['cat']);alt=alt[:3]
    fx=[('Durata',e['dur']),('Orari',e['ore']),('Età',e['eta']),('Ritrovo',e['luogo'])]
    lab={'persona':'Persone','barca':'Persone (massimo 6)','quad':'Quad'}[e['unita']]
    mx={'persona':10,'barca':6,'quad':6}[e['unita']]
    box=f'''<aside class="xbox" data-px="{e['prezzo']}" data-un="{e['unita']}" data-t="{escape(e['t'])}"><p class="xpr"><strong>{eur(e['prezzo'])} €</strong> {UN[e['unita']]}</p><label>Data<input type="date" name="data"></label><label>Orario<select name="ora">{''.join(f'<option>{o}</option>' for o in e['ore'].split(' · '))}</select></label><label>{lab}<input type="number" name="n" min="1" max="{mx}" value="{1 if e['unita']=='quad' else 2}"></label><p class="xtot">Totale indicativo <strong></strong></p><a class="btn" href="{WA+quote('Ciao, vorrei informazioni su: '+e['t'])}" target="_blank" rel="noopener">Chiedi su WhatsApp</a><p class="fnote">Si apre WhatsApp con il messaggio già scritto. Ti confermiamo noi la disponibilità.</p></aside>'''
    main=f'''<section class="cs-top"><div class="w"><a class="cs-back" href="/esperienze/catalogo/">← Tutte le esperienze</a></div><div class="stp" data-stp><div class="stp-t" tabindex="0" role="region" aria-label="Foto dell’esperienza">{''.join(im(e,i,i<3) for i in range(1,e['n']+1))}</div><button type="button" class="car-b p" aria-label="Foto precedenti">‹</button><button type="button" class="car-b n" aria-label="Foto successive">›</button></div></section><section class="cs-body"><div class="w cs-grid"><div class="cs-main"><span class="eb">{CAT[e['cat']]}</span><h1>{e['t']}</h1><p class="lede">{e['sub']}</p>{met(e['liv'])}<dl class="fx">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in fx)}</dl><h2 class="cs-h">L’esperienza</h2>{''.join(f'<p>{x}</p>' for x in e['d'])}{monte(e)}<h2 class="cs-h">Come si svolge</h2><ol class="tl">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in e['passi'])}</ol><div class="io"><div><h2 class="cs-h">Cosa include</h2><ul class="si">{li(e['si'])}</ul></div><div><h2 class="cs-h">Non include</h2><ul class="no">{li(e['no'])}</ul></div></div>{'<h2 class="cs-h">Cosa portare</h2><ul class="hl">'+li(e['porta'])+'</ul>' if e['porta'] else ''}<h2 class="cs-h">Punto d’incontro</h2><p>{e['luogo']}. <a href="https://www.google.com/maps/search/?api=1&query={quote(e['mappa'])}" target="_blank" rel="noopener">Apri in Google Maps</a></p><h2 class="cs-h">Cancellazione</h2><p>{e['canc']}</p></div>{box}</div></section>{recs() if e.get('rec') else ''}<section class="sec alt"><div class="w"><h2 class="st c">Ti potrebbero piacere</h2><div class="xps">{''.join(card(x) for x in alt)}</div></div></section>'''
    ld={'@context':'https://schema.org','@type':'TouristTrip','name':e['t'],'description':e['d'][0],'image':f'{B}/img/esp/{e["id"]}-1.webp','url':B+u,'provider':{'@type':'Organization','name':'Living Experiences','url':B+'/esperienze/'},'offers':{'@type':'Offer','price':e['prezzo'],'priceCurrency':'EUR','description':UN[e['unita']]}}
    page(u,f'{e["t"]} | Living Experiences',f'{e["sub"]}. Durata {e["dur"]}, difficoltà {LIV[e["liv"]].lower()}, {eur(e["prezzo"])} € {UB[e["unita"]]}. Foto, programma e prenotazione su WhatsApp.',f'/img/esp/{e["id"]}-1.webp',main,'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>')
# pagina Esperienze: pulsante, foto e righe al posto della vecchia tabella
row=lambda e:f'<a class="xi" href="/esperienze/{e["id"]}/"><img src="/img/esp/{e["id"]}-1.webp" alt="" loading="lazy" decoding="async"><span><b>{e["t"]}</b><em>{e["dur"]} · {eur(e["prezzo"])} € {UB[e["unita"]]}</em>{met(e["liv"])}</span><i aria-hidden="true">→</i></a>'
g=lambda c:'<div class="xis">'+''.join(row(e) for e in ESP if e['cat']==c)+'</div>'
def sez(i,n,t,p,c,alt,coda=''):
    return f'<section class="sec{" alt" if alt else ""}" id="{i}"><div class="w"><span class="eb">{n}</span><h2 class="st">{t}</h2><p class="lede">{p}</p>{g(c)}{coda}</div></section>'
new=sez('trek','01','Etna','Crateri, grotte di lava e panorami: scegli in base a quanto vuoi salire.','etna',True)+sez('taste','02','Vino e sapori','Il vulcano nel calice, tra vigneto, grotta e cantina.','vino',False)+sez('lux','03','Tour della costa orientale','Taormina dal mare. A Catania e Siracusa le escursioni in barca si organizzano su richiesta.','mare',True,'<p class="rn">Possibilità di transfer su richiesta (con pagamento extra). <a href="/esperienze/catalogo/#richiesta">Barca a Catania, a Siracusa e tour subacqueo</a>.</p>')
h=hub
a=h.index('<section class="sec alt" id="trek"');z=h.index('<section class="sec wa"')
h=h[:a]+'<!--esperienze-->'+new+recs()+'<!--/esperienze-->'+h[z:] if '<!--esperienze-->' not in h else re.sub(r'<!--esperienze-->.*?<!--/esperienze-->',lambda m:'<!--esperienze-->'+new+recs()+'<!--/esperienze-->',h,flags=re.S)
h=h.replace('href="https://luxuryexperiences.my.canva.site/" target="_blank" rel="noopener"','href="/esperienze/catalogo/"')
top=h.index('<div class="xcat">');end=h.index('<!--esperienze-->');t=h[top:end]
t=t.replace('/img/x/x-trekking.webp','/img/esp/summit-1.webp').replace('/img/x/x-tasting.webp','/img/esp/vino-3.webp').replace('/img/x/x-barca.webp','/img/esp/barca-gruppo-1.webp').replace('Vino DOC dell’Etna e miele dell’ultimo borgo del vulcano.','Quattro vini del vulcano tra vigneto, grotta e cantina.').replace('<h3>Trekking</h3>','<h3>Etna</h3>').replace('Sentieri, crateri e lava sull’Etna, con guide esperte.','Jeep 4x4, trekking, grotte di lava e quad.')
h=h[:top]+t+h[end:]
wr('esperienze/index.html',h)
sm=rd('sitemap.xml')
for u in ['/esperienze/catalogo/']+[f'/esperienze/{e["id"]}/' for e in ESP]:
    if B+u not in sm: sm=sm.replace('</urlset>',f'<url><loc>{B}{u}</loc></url>\n</urlset>')
wr('sitemap.xml',sm)
