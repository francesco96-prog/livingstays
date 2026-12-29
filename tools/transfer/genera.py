"""Genera la pagina transfer in 5 lingue. Uso: python3 tools/transfer/genera.py (dopo tools/faq/genera.py)
Aeroporto e stazione ferroviaria, 24 ore su 24 (Francesco, 29 dicembre 2026). Niente prezzi: si chiede il preventivo."""
import re,os,json,glob
from html import escape
from urllib.parse import quote
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','site');B='https://living-stays.com'
LS=['it','en','es','fr','de']
CT={'it':'contatti','en':'en/contact','es':'es/contacto','fr':'fr/contact','de':'de/kontakt'}
FQ={'it':'domande-frequenti','en':'en/faq','es':'es/preguntas-frecuentes','fr':'fr/questions-frequentes','de':'de/haeufige-fragen'}
P={'it':'transfer','en':'en/transfer','es':'es/traslados','fr':'fr/transfert','de':'de/transfer'}
D={
'it':dict(nav='Transfer',ti='Transfer privato da aeroporto e stazione, 24 ore su 24 | Living Stays',h='Transfer privato',l='Dall’aeroporto o dalla stazione ferroviaria alla tua casa. A qualsiasi ora, 24 ore su 24.',d='Transfer privato dall’aeroporto e dalla stazione ferroviaria, 24 ore su 24, andata e ritorno. Chiedi il preventivo su WhatsApp.',
 c=[('Aeroporto','Scrivici il numero del volo e l’orario di arrivo.'),('Stazione ferroviaria','Scrivici l’orario del treno e da dove arrivi.'),('24 ore su 24','Anche se arrivi di notte o parti all’alba.')],
 how='Come funziona',s=[('Compila la richiesta','Data, orario, partenza e numero di persone.'),('Ricevi il preventivo','Ti rispondiamo su WhatsApp con disponibilità e costo.'),('Confermi e parti tranquillo','Il transfer è un servizio extra, non compreso nel soggiorno.')],
 f='Chiedi un preventivo',v='Viaggio',vo=['Solo andata','Solo ritorno','Andata e ritorno'],da='Dove ti prendiamo',dao=['Aeroporto','Stazione ferroviaria','Altro (scrivilo nelle note)'],a='Destinazione',ao=['Pantano House, Catania','Kleos, Porto Empedocle','Villa Anna, Calascibetta','Altro indirizzo'],dt='Data',o='Orario',vt='Numero del volo o del treno',n='Persone',no='Note (bagagli, bambini, indirizzo)',b='Chiedi il preventivo su WhatsApp',nt='Si apre WhatsApp con la richiesta già scritta. La prenotazione vale solo dopo la nostra conferma.',ciao='Ciao! Vorrei un preventivo per un transfer.',x='da definire'),
'en':dict(nav='Transfers',ti='Private airport and train station transfers, 24 hours a day | Living Stays',h='Private transfers',l='From the airport or train station to your home. At any time, 24 hours a day.',d='Private transfers from the airport and train station, 24 hours a day, one way or return. Ask for a quote on WhatsApp.',
 c=[('Airport','Send us your flight number and arrival time.'),('Train station','Send us your train time and where you are coming from.'),('24 hours a day','Even if you land at night or leave at dawn.')],
 how='How it works',s=[('Fill in the request','Date, time, pick-up point and number of people.'),('Get your quote','We reply on WhatsApp with availability and cost.'),('Confirm and relax','Transfers are an extra service, not included in your stay.')],
 f='Ask for a quote',v='Trip',vo=['Arrival only','Departure only','Return trip'],da='Pick-up point',dao=['Airport','Train station','Other (tell us in the notes)'],a='Destination',ao=['Pantano House, Catania','Kleos, Porto Empedocle','Villa Anna, Calascibetta','Another address'],dt='Date',o='Time',vt='Flight or train number',n='People',no='Notes (luggage, children, address)',b='Ask for a quote on WhatsApp',nt='WhatsApp opens with your request ready to send. The booking is valid only after we confirm it.',ciao='Hi! I would like a quote for a transfer.',x='to be decided'),
'es':dict(nav='Traslados',ti='Traslado privado desde aeropuerto y estación, 24 horas | Living Stays',h='Traslados privados',l='Del aeropuerto o la estación de tren a tu casa. A cualquier hora, las 24 horas.',d='Traslado privado desde el aeropuerto y la estación de tren, las 24 horas, ida y vuelta. Pide presupuesto por WhatsApp.',
 c=[('Aeropuerto','Escríbenos el número de vuelo y la hora de llegada.'),('Estación de tren','Escríbenos la hora del tren y desde dónde llegas.'),('Las 24 horas','También si llegas de noche o sales al amanecer.')],
 how='Cómo funciona',s=[('Rellena la solicitud','Fecha, hora, recogida y número de personas.'),('Recibe el presupuesto','Te respondemos por WhatsApp con disponibilidad y coste.'),('Confirma y viaja tranquilo','El traslado es un servicio extra, no incluido en la estancia.')],
 f='Pide un presupuesto',v='Viaje',vo=['Solo ida','Solo vuelta','Ida y vuelta'],da='Dónde te recogemos',dao=['Aeropuerto','Estación de tren','Otro (escríbelo en las notas)'],a='Destino',ao=['Pantano House, Catania','Kleos, Porto Empedocle','Villa Anna, Calascibetta','Otra dirección'],dt='Fecha',o='Hora',vt='Número de vuelo o tren',n='Personas',no='Notas (equipaje, niños, dirección)',b='Pide presupuesto por WhatsApp',nt='Se abre WhatsApp con la solicitud ya escrita. La reserva es válida solo tras nuestra confirmación.',ciao='¡Hola! Quisiera un presupuesto para un traslado.',x='por decidir'),
'fr':dict(nav='Transferts',ti='Transfert privé depuis l’aéroport et la gare, 24h/24 | Living Stays',h='Transferts privés',l='De l’aéroport ou de la gare jusqu’à votre maison. À toute heure, 24h/24.',d='Transfert privé depuis l’aéroport et la gare, 24h/24, aller simple ou aller-retour. Demandez un devis sur WhatsApp.',
 c=[('Aéroport','Indiquez-nous le numéro de vol et l’heure d’arrivée.'),('Gare','Indiquez-nous l’heure du train et votre provenance.'),('24h/24','Même si vous arrivez la nuit ou partez à l’aube.')],
 how='Comment ça marche',s=[('Remplissez la demande','Date, heure, lieu de prise en charge et nombre de personnes.'),('Recevez le devis','Nous répondons sur WhatsApp avec disponibilité et coût.'),('Confirmez et voyagez serein','Le transfert est un service en supplément, non compris dans le séjour.')],
 f='Demander un devis',v='Trajet',vo=['Aller simple','Retour simple','Aller-retour'],da='Lieu de prise en charge',dao=['Aéroport','Gare','Autre (précisez dans les notes)'],a='Destination',ao=['Pantano House, Catane','Kleos, Porto Empedocle','Villa Anna, Calascibetta','Autre adresse'],dt='Date',o='Heure',vt='Numéro de vol ou de train',n='Personnes',no='Notes (bagages, enfants, adresse)',b='Demander le devis sur WhatsApp',nt='WhatsApp s’ouvre avec la demande déjà écrite. La réservation n’est valable qu’après notre confirmation.',ciao='Bonjour ! Je voudrais un devis pour un transfert.',x='à définir'),
'de':dict(nav='Transfer',ti='Privater Transfer ab Flughafen und Bahnhof, rund um die Uhr | Living Stays',h='Privater Transfer',l='Vom Flughafen oder Bahnhof zu Ihrem Haus. Jederzeit, rund um die Uhr.',d='Privater Transfer ab Flughafen und Bahnhof, rund um die Uhr, Hin- und Rückfahrt. Angebot per WhatsApp anfragen.',
 c=[('Flughafen','Schreiben Sie uns Flugnummer und Ankunftszeit.'),('Bahnhof','Schreiben Sie uns die Zugzeit und woher Sie kommen.'),('Rund um die Uhr','Auch bei Ankunft in der Nacht oder Abreise im Morgengrauen.')],
 how='So funktioniert es',s=[('Anfrage ausfüllen','Datum, Uhrzeit, Abholort und Personenzahl.'),('Angebot erhalten','Wir antworten per WhatsApp mit Verfügbarkeit und Preis.'),('Bestätigen und entspannt reisen','Der Transfer ist ein Extra und nicht im Aufenthalt enthalten.')],
 f='Angebot anfragen',v='Fahrt',vo=['Nur Hinfahrt','Nur Rückfahrt','Hin- und Rückfahrt'],da='Abholort',dao=['Flughafen','Bahnhof','Anderer Ort (bitte in den Notizen angeben)'],a='Ziel',ao=['Pantano House, Catania','Kleos, Porto Empedocle','Villa Anna, Calascibetta','Andere Adresse'],dt='Datum',o='Uhrzeit',vt='Flug- oder Zugnummer',n='Personen',no='Notizen (Gepäck, Kinder, Adresse)',b='Angebot per WhatsApp anfragen',nt='WhatsApp öffnet sich mit der fertigen Anfrage. Die Buchung gilt erst nach unserer Bestätigung.',ciao='Hallo! Ich hätte gern ein Angebot für einen Transfer.',x='noch offen'),
}
rd=lambda p:open(os.path.join(S,p),encoding='utf-8').read()
JS='''<script>(function(){var f=document.querySelector('[data-tf]');f.data.min=new Date().toLocaleDateString('sv');f.addEventListener('submit',function(e){e.preventDefault();var r=[f.dataset.tf];[].forEach.call(f.elements,function(x){if(!x.name)return;var v=x.value.trim();if(x.type==='date'&&v)v=v.split('-').reverse().join('/');if(!v){if(x.name==='note'||x.name==='volo')return;v=f.dataset.x}r.push(x.closest('label').firstChild.textContent.trim()+': '+v)});window.open('https://wa.me/393928896029?text='+encodeURIComponent(r.join('\\n')),'_blank','noopener')})})();</script>'''
for l in LS:
    d=D[l];t=rd(FQ[l]+'/index.html');h=t[:t.index('<main>')];f=t[t.index('</main>'):]
    h=re.sub(r'\s*<link rel="alternate"[^>]*>','',h);h=re.sub(r'<script type="application/ld\+json">.*?</script>','',h,flags=re.S)
    h=re.sub(r'<title>.*?</title>',lambda m:f'<title>{d["ti"]}</title>',h)
    for k,v in [('name="description"',d['d']),('property="og:description"',d['d']),('property="og:title"',d['ti']),('property="og:url"',f'{B}/{P[l]}/')]:
        h=re.sub(rf'(<meta {k} content=")[^"]*',lambda m:m[1]+escape(v),h)
    h=re.sub(r'(<link rel="canonical" href=")[^"]*',lambda m:m[1]+f'{B}/{P[l]}/',h)
    ld={'@context':'https://schema.org','@type':'Service','name':d['h'],'description':d['d'],'url':f'{B}/{P[l]}/','provider':{'@type':'Organization','name':'Living Stays','url':B+'/'}}
    h=h.replace('</head>',''.join(f'<link rel="alternate" hreflang="{k}" href="{B}/{P[v]}/">' for k,v in [(x,x) for x in LS]+[('x-default','it')])+'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script></head>')
    for k in LS:
        sw=lambda z:re.sub(rf'<a href="/{FQ[k]}/"([^>]*\blang="{k}")',lambda m:f'<a href="/{P[k]}/"{m[1]}',z)
        h=sw(h);f=sw(f)
    sel=lambda n,o:f'<select name="{n}">'+''.join(f'<option>{x}</option>' for x in o)+'</select>'
    form=f'''<form class="tff" id="form" data-tf="{escape(d['ciao'])}" data-x="{d['x']}"><h2 class="st">{d['f']}</h2><div><label>{d['v']}{sel('viaggio',d['vo'])}</label><label>{d['da']}{sel('da',d['dao'])}</label><label>{d['a']}{sel('a',d['ao'])}</label><label>{d['vt']}<input name="volo" autocomplete="off"></label><label>{d['dt']}<input type="date" name="data" required></label><label>{d['o']}<input type="time" name="ora" required></label><label>{d['n']}<input type="number" name="persone" min="1" max="20" value="2" required></label><label class="w2">{d['no']}<textarea name="note" rows="3"></textarea></label></div><button class="btn" type="submit">{d['b']}</button><p class="fnote">{d['nt']}</p></form>'''
    main=f'''<main><section class="ph"><div class="w"><span class="eb">Living Stays</span><h1>{d['h']}</h1><p class="lede">{d['l']}</p><a class="btn" href="#form">{d['f']}</a></div></section><section class="sec" style="padding-top:10px"><div class="w hcs">{''.join(f'<div class="hc tfc"><h3>{a}</h3><p>{b}</p></div>' for a,b in d['c'])}</div></section><section class="sec alt"><div class="w tfg"><div><h2 class="st">{d['how']}</h2><ol class="tl">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in d['s'])}</ol></div>{form}</div></section>'''
    p=os.path.join(S,P[l]);os.makedirs(p,exist_ok=True);open(p+'/index.html','w',encoding='utf-8').write(h+main+f.replace('</body>',JS+'</body>'))
n=0
for p in glob.glob(os.path.join(S,'**','*.html'),recursive=True):
    r=os.path.relpath(p,S).split(os.sep)[0];l=r if r in LS else 'it';t=open(p,encoding='utf-8').read()
    i=t.find('<footer');u=f'<a href="/{P[l]}/">{D[l]["nav"]}</a>'
    if i<0 or u in t[i:]: continue
    j=t.find(f'<a href="/{FQ[l]}/">',i)
    if j<0: print('manca il link:',p);continue
    open(p,'w',encoding='utf-8').write(t[:j]+u+t[j:]);n+=1
sm=rd('sitemap.xml')
for l in LS:
    x=f'{B}/{P[l]}/'
    if f'<loc>{x}</loc>' not in sm: sm=sm.replace('</urlset>',f'<url><loc>{x}</loc></url></urlset>')
open(os.path.join(S,'sitemap.xml'),'w',encoding='utf-8').write(sm);print('pagine collegate',n)
