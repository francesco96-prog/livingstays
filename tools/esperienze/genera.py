"""Genera catalogo, schede e parte centrale della pagina Esperienze in 5 lingue. Uso: python3 tools/esperienze/genera.py
Testi: dati.py (italiano), traduzioni.py. Foto: site/img/esp/<id>-<n>.webp. Niente prezzi sul sito (scelta di Francesco)."""
import re,os,json,sys
from urllib.parse import quote
from html import escape
sys.dont_write_bytecode=True
from dati import ESP
from traduzioni import T
import percorso,recensioni
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','site')
B='https://living-stays.com';LS=['it','en','es','fr','de']
HUB={'it':'/esperienze/','en':'/en/experiences/','es':'/es/experiencias/','fr':'/fr/experiences/','de':'/de/erlebnisse/'}
HOME={'it':'/','en':'/en/','es':'/es/','fr':'/fr/','de':'/de/'}
CATS={'it':'catalogo','en':'catalogue','es':'catalogo','fr':'catalogue','de':'katalog'}
U={
'it':dict(liv=['Relax','Facile','Medio','Impegnativo'],cat=dict(tutte='Tutte',etna='Etna',mare='Mare',vino='Vino'),dif='Difficoltà',any='Qualsiasi',one='esperienza',many='esperienze',none='Nessuna esperienza con questi filtri: prova un’altra difficoltà.',scopri='Scopri',foto='foto',prev='Foto precedente',next='Foto successiva',
 h1='Il catalogo completo',lede='Vulcano, mare e vino: scegli l’esperienza, guarda le foto e scrivici.',ct='Catalogo esperienze: Etna, Taormina e vino | Living Experiences',cd='Tutte le esperienze Living Experiences in Sicilia: Etna in jeep 4x4, trekking, quad, barca a Taormina e degustazione in cantina. Foto, durata e difficoltà.',
 dur='Durata',ore='Orari',eta='Età',rit='Ritrovo',per='Periodo',sempre='Tutto l’anno',tram='tramonto',back='Tutte le esperienze',esp='L’esperienza',sale='Quanto si sale',par='Partenza',arr='Arrivo',quo='Quota',vet='Vetta, circa 3.400 m',come='Come si svolge',inc='Cosa include',no='Non include',porta='Cosa portare',pun='Punto d’incontro',maps='Apri in Google Maps',canc='Cancellazione',alt='Ti potrebbero piacere',
 box='Chiedi disponibilità',data='Data',ora='Orario',pers='Persone',max6='Persone (massimo 6)',quad='Quad',btn='Scrivici su WhatsApp',note='Si apre WhatsApp con il messaggio già scritto. Ti rispondiamo con disponibilità e preventivo.',ciao='Ciao! Vorrei informazioni su: ',def_='da definire',
 s1=('Etna','Crateri, grotte di lava e panorami: scegli in base a quanto vuoi salire.'),s2=('Vino e sapori','Il vulcano nel calice, tra vigneto, grotta e cantina.'),s3=('Tour della costa orientale','Taormina dal mare: in gruppo o con una barca tutta per voi.'),tr='Possibilità di transfer su richiesta (con pagamento extra).',
 k1='Jeep 4x4, trekking, grotte di lava e quad.',k2='Quattro vini del vulcano tra vigneto, grotta e cantina.',k3='Taormina in barca, tra grotte marine e Isola Bella.',
 rt='Le recensioni dei nostri ospiti',rs='su 5',rn='4 valutazioni su GetYourGuide, tutte a 5 stelle',ru='Recensione lasciata su GetYourGuide',vg='Viaggiatore GetYourGuide',tour='Tour',orig='Mostra originale',trad='Mostra traduzione',risp='Risposta di Living Experiences',d1='16 luglio 2026',d2='28 luglio 2026',ch='Svizzera',nl='Paesi Bassi',tda={'it':'','nl':'Tradotta dall’olandese'}),
'en':dict(liv=['Relaxed','Easy','Medium','Demanding'],cat=dict(tutte='All',etna='Etna',mare='Sea',vino='Wine'),dif='Difficulty',any='Any',one='experience',many='experiences',none='No experience matches these filters: try another difficulty.',scopri='Discover',foto='photo',prev='Previous photo',next='Next photo',
 h1='The full catalogue',lede='Volcano, sea and wine: choose your experience, look at the photos and message us.',ct='Experiences in Sicily: Etna, Taormina and wine | Living Experiences',cd='All Living Experiences in Sicily: Etna by 4x4 jeep, hikes, quad, Taormina by boat and winery tasting. Photos, duration and difficulty.',
 dur='Duration',ore='Times',eta='Age',rit='Meeting point',per='Season',sempre='All year round',tram='sunset',back='All experiences',esp='The experience',sale='How high you go',par='Start',arr='Top',quo='Altitude',vet='Summit, around 3,400 m',come='How it works',inc='What’s included',no='Not included',porta='What to bring',pun='Meeting point',maps='Open in Google Maps',canc='Cancellation',alt='You might also like',
 box='Ask for availability',data='Date',ora='Time',pers='People',max6='People (maximum 6)',quad='Quads',btn='Message us on WhatsApp',note='WhatsApp opens with your message ready to send. We reply with availability and a quote.',ciao='Hi! I would like information about: ',def_='to be decided',
 s1=('Etna','Craters, lava caves and views: choose by how high you want to go.'),s2=('Wine and flavours','The volcano in a glass, among vineyard, cave and cellar.'),s3=('East coast tours','Taormina from the sea: in a group or with a boat all to yourselves.'),tr='Transfer available on request (extra charge).',
 k1='4x4 jeep, hikes, lava caves and quads.',k2='Four volcanic wines among vineyard, cave and cellar.',k3='Taormina by boat, among sea caves and Isola Bella.',
 rt='Reviews from our guests',rs='out of 5',rn='4 ratings on GetYourGuide, all 5 stars',ru='Review left on GetYourGuide',vg='GetYourGuide traveller',tour='Tour',orig='Show original',trad='Show translation',risp='Reply from Living Experiences',d1='16 July 2026',d2='28 July 2026',ch='Switzerland',nl='Netherlands',tda={'it':'Translated from Italian','nl':'Translated from Dutch'}),
'es':dict(liv=['Relax','Fácil','Medio','Exigente'],cat=dict(tutte='Todas',etna='Etna',mare='Mar',vino='Vino'),dif='Dificultad',any='Cualquiera',one='experiencia',many='experiencias',none='Ninguna experiencia con estos filtros: prueba otra dificultad.',scopri='Descubrir',foto='foto',prev='Foto anterior',next='Foto siguiente',
 h1='El catálogo completo',lede='Volcán, mar y vino: elige la experiencia, mira las fotos y escríbenos.',ct='Experiencias en Sicilia: Etna, Taormina y vino | Living Experiences',cd='Todas las experiencias Living Experiences en Sicilia: Etna en jeep 4x4, trekking, quad, Taormina en barco y cata en bodega. Fotos, duración y dificultad.',
 dur='Duración',ore='Horarios',eta='Edad',rit='Encuentro',per='Temporada',sempre='Todo el año',tram='atardecer',back='Todas las experiencias',esp='La experiencia',sale='Hasta dónde se sube',par='Salida',arr='Llegada',quo='Altitud',vet='Cumbre, unos 3.400 m',come='Cómo se desarrolla',inc='Qué incluye',no='No incluye',porta='Qué llevar',pun='Punto de encuentro',maps='Abrir en Google Maps',canc='Cancelación',alt='También te puede gustar',
 box='Pregunta la disponibilidad',data='Fecha',ora='Hora',pers='Personas',max6='Personas (máximo 6)',quad='Quads',btn='Escríbenos por WhatsApp',note='Se abre WhatsApp con el mensaje ya escrito. Te respondemos con disponibilidad y presupuesto.',ciao='¡Hola! Quisiera información sobre: ',def_='por decidir',
 s1=('Etna','Cráteres, cuevas de lava y vistas: elige según cuánto quieras subir.'),s2=('Vino y sabores','El volcán en la copa, entre viñedo, cueva y bodega.'),s3=('Tour por la costa oriental','Taormina desde el mar: en grupo o con un barco solo para vosotros.'),tr='Posibilidad de traslado a petición (con pago extra).',
 k1='Jeep 4x4, trekking, cuevas de lava y quads.',k2='Cuatro vinos del volcán entre viñedo, cueva y bodega.',k3='Taormina en barco, entre cuevas marinas e Isola Bella.',
 rt='Las reseñas de nuestros huéspedes',rs='de 5',rn='4 valoraciones en GetYourGuide, todas de 5 estrellas',ru='Reseña publicada en GetYourGuide',vg='Viajero de GetYourGuide',tour='Tour',orig='Ver original',trad='Ver traducción',risp='Respuesta de Living Experiences',d1='16 de julio de 2026',d2='28 de julio de 2026',ch='Suiza',nl='Países Bajos',tda={'it':'Traducida del italiano','nl':'Traducida del neerlandés'}),
'fr':dict(liv=['Détente','Facile','Moyen','Exigeant'],cat=dict(tutte='Toutes',etna='Etna',mare='Mer',vino='Vin'),dif='Difficulté',any='Toutes',one='expérience',many='expériences',none='Aucune expérience avec ces filtres : essayez une autre difficulté.',scopri='Découvrir',foto='photo',prev='Photo précédente',next='Photo suivante',
 h1='Le catalogue complet',lede='Volcan, mer et vin : choisissez l’expérience, regardez les photos et écrivez-nous.',ct='Expériences en Sicile : Etna, Taormine et vin | Living Experiences',cd='Toutes les expériences Living Experiences en Sicile : Etna en jeep 4x4, randonnées, quad, Taormine en bateau et dégustation. Photos, durée et difficulté.',
 dur='Durée',ore='Horaires',eta='Âge',rit='Rendez-vous',per='Saison',sempre='Toute l’année',tram='coucher de soleil',back='Toutes les expériences',esp='L’expérience',sale='Jusqu’où l’on monte',par='Départ',arr='Arrivée',quo='Altitude',vet='Sommet, environ 3 400 m',come='Déroulement',inc='Ce qui est inclus',no='Non inclus',porta='À apporter',pun='Point de rendez-vous',maps='Ouvrir dans Google Maps',canc='Annulation',alt='Vous aimerez aussi',
 box='Demander les disponibilités',data='Date',ora='Heure',pers='Personnes',max6='Personnes (6 maximum)',quad='Quads',btn='Écrivez-nous sur WhatsApp',note='WhatsApp s’ouvre avec le message déjà écrit. Nous répondons avec les disponibilités et un devis.',ciao='Bonjour ! Je voudrais des informations sur : ',def_='à définir',
 s1=('Etna','Cratères, grottes de lave et panoramas : choisissez selon la hauteur.'),s2=('Vin et saveurs','Le volcan dans le verre, entre vigne, grotte et chai.'),s3=('Tour de la côte orientale','Taormine depuis la mer : en groupe ou avec un bateau rien que pour vous.'),tr='Transfert possible sur demande (avec supplément).',
 k1='Jeep 4x4, randonnées, grottes de lave et quad.',k2='Quatre vins du volcan entre vigne, grotte et chai.',k3='Taormine en bateau, entre grottes marines et Isola Bella.',
 rt='Les avis de nos clients',rs='sur 5',rn='4 évaluations sur GetYourGuide, toutes à 5 étoiles',ru='Avis laissé sur GetYourGuide',vg='Voyageur GetYourGuide',tour='Tour',orig='Voir l’original',trad='Voir la traduction',risp='Réponse de Living Experiences',d1='16 juillet 2026',d2='28 juillet 2026',ch='Suisse',nl='Pays-Bas',tda={'it':'Traduit de l’italien','nl':'Traduit du néerlandais'}),
'de':dict(liv=['Entspannt','Leicht','Mittel','Anspruchsvoll'],cat=dict(tutte='Alle',etna='Ätna',mare='Meer',vino='Wein'),dif='Schwierigkeit',any='Beliebig',one='Erlebnis',many='Erlebnisse',none='Kein Erlebnis mit diesen Filtern: Probieren Sie eine andere Schwierigkeit.',scopri='Entdecken',foto='Foto',prev='Vorheriges Foto',next='Nächstes Foto',
 h1='Der gesamte Katalog',lede='Vulkan, Meer und Wein: Erlebnis auswählen, Fotos ansehen und uns schreiben.',ct='Erlebnisse auf Sizilien: Ätna, Taormina und Wein | Living Experiences',cd='Alle Living Experiences auf Sizilien: Ätna im 4x4-Jeep, Wanderungen, Quad, Taormina mit dem Boot und Weinprobe. Fotos, Dauer und Schwierigkeit.',
 dur='Dauer',ore='Uhrzeiten',eta='Alter',rit='Treffpunkt',per='Zeitraum',sempre='Ganzjährig',tram='Sonnenuntergang',back='Alle Erlebnisse',esp='Das Erlebnis',sale='So hoch geht es',par='Start',arr='Ziel',quo='Höhe',vet='Gipfel, rund 3.400 m',come='Ablauf',inc='Inklusive',no='Nicht inklusive',porta='Mitbringen',pun='Treffpunkt',maps='In Google Maps öffnen',canc='Stornierung',alt='Das könnte Ihnen gefallen',
 box='Verfügbarkeit anfragen',data='Datum',ora='Uhrzeit',pers='Personen',max6='Personen (maximal 6)',quad='Quads',btn='Per WhatsApp schreiben',note='WhatsApp öffnet sich mit der fertigen Nachricht. Wir antworten mit Verfügbarkeit und Angebot.',ciao='Hallo! Ich hätte gern Informationen zu: ',def_='noch offen',
 s1=('Ätna','Krater, Lavahöhlen und Ausblicke: Wählen Sie, wie hoch es gehen soll.'),s2=('Wein und Aromen','Der Vulkan im Glas, zwischen Weinberg, Grotte und Keller.'),s3=('Touren an der Ostküste','Taormina vom Meer aus: in der Gruppe oder mit einem Boot nur für Sie.'),tr='Transfer auf Anfrage möglich (gegen Aufpreis).',
 k1='4x4-Jeep, Wanderungen, Lavahöhlen und Quad.',k2='Vier Weine vom Vulkan zwischen Weinberg, Grotte und Keller.',k3='Taormina mit dem Boot, zwischen Meeresgrotten und Isola Bella.',
 rt='Bewertungen unserer Gäste',rs='von 5',rn='4 Bewertungen auf GetYourGuide, alle mit 5 Sternen',ru='Bewertung auf GetYourGuide abgegeben',vg='GetYourGuide-Reisender',tour='Tour',orig='Original anzeigen',trad='Übersetzung anzeigen',risp='Antwort von Living Experiences',d1='16. Juli 2026',d2='28. Juli 2026',ch='Schweiz',nl='Niederlande',tda={'it':'Aus dem Italienischen übersetzt','nl':'Aus dem Niederländischen übersetzt'}),
}
# Esperienze su richiesta: non sono su Catania City Pass, si organizzano via WhatsApp. (foto, titolo, testo)
RQ={'it':('Su richiesta','Ancora mare',('Tour subacqueo','Alla scoperta dei fondali siciliani.'),('Catania in barca','Escursione lungo la costa di Catania.'),('Siracusa in barca','Escursione lungo la costa orientale.'),'Taormina, Catania e Siracusa in barca, e tour subacqueo.'),
'en':('On request','More sea',('Diving tour','Discover the Sicilian seabed.'),('Catania by boat','A trip along the Catania coast.'),('Syracuse by boat','A trip along the east coast.'),'Taormina, Catania and Syracuse by boat, plus diving tours.'),
'es':('A petición','Más mar',('Tour de buceo','Descubre los fondos marinos de Sicilia.'),('Catania en barco','Excursión por la costa de Catania.'),('Siracusa en barco','Excursión por la costa oriental.'),'Taormina, Catania y Siracusa en barco, y tour de buceo.'),
'fr':('Sur demande','Encore la mer',('Sortie plongée','À la découverte des fonds marins siciliens.'),('Catane en bateau','Excursion le long de la côte de Catane.'),('Syracuse en bateau','Excursion le long de la côte orientale.'),'Taormine, Catane et Syracuse en bateau, et sortie plongée.'),
'de':('Auf Anfrage','Noch mehr Meer',('Tauchtour','Entdecken Sie die Unterwasserwelt Siziliens.'),('Catania mit dem Boot','Ausflug entlang der Küste von Catania.'),('Syrakus mit dem Boot','Ausflug entlang der Ostküste.'),'Taormina, Catania und Syrakus mit dem Boot, dazu Tauchtouren.')}
for _l in LS: U[_l]['k3']=RQ[_l][5]
RF=('sub-1','t-catania','t-siracusa')
V={'it':dict(h='Il percorso',ca='Da Catania',au='in auto',ri='Rivedi il percorso',ta='Tappa',tt='Ti portiamo noi',tx='Transfer andata e ritorno da casa, aeroporto o stazione, a ogni ora. È un servizio extra: ti diciamo prima quanto costa.',tb='Chiedi il transfer',tu='/transfer/',gg='Leggi tutte le recensioni su Google',ci='circa'),
'en':dict(h='The route',ca='From Catania',au='by car',ri='Replay the route',ta='Stop',tt='We’ll drive you there',tx='Return transfers from your home, the airport or the station, at any hour. It’s an extra service: we tell you the cost beforehand.',tb='Ask for a transfer',tu='/en/transfer/',gg='Read all reviews on Google',ci='about'),
'es':dict(h='El recorrido',ca='Desde Catania',au='en coche',ri='Ver de nuevo el recorrido',ta='Etapa',tt='Te llevamos nosotros',tx='Traslado de ida y vuelta desde casa, aeropuerto o estación, a cualquier hora. Es un servicio extra: te decimos antes cuánto cuesta.',tb='Pide el traslado',tu='/es/traslados/',gg='Leer todas las reseñas en Google',ci='unos'),
'fr':dict(h='Le parcours',ca='Depuis Catane',au='en voiture',ri='Revoir le parcours',ta='Étape',tt='Nous vous emmenons',tx='Transfert aller-retour depuis votre logement, l’aéroport ou la gare, à toute heure. C’est un service en supplément : nous vous donnons le prix à l’avance.',tb='Demander le transfert',tu='/fr/transfert/',gg='Lire tous les avis sur Google',ci='environ'),
'de':dict(h='Die Strecke',ca='Ab Catania',au='mit dem Auto',ri='Strecke noch einmal ansehen',ta='Station',tt='Wir bringen Sie hin',tx='Hin- und Rücktransfer ab Unterkunft, Flughafen oder Bahnhof, rund um die Uhr. Es ist ein Extra: Den Preis nennen wir Ihnen vorab.',tb='Transfer anfragen',tu='/de/transfer/',gg='Alle Bewertungen auf Google lesen',ci='ca.')}
CAE={'it':('Esperienze','Dal mare alla vetta: tocca un punto della mappa','Vedi l’esperienza'),'en':('Experiences','From the sea to the summit: tap a point on the map','See the experience'),'es':('Experiencias','Del mar a la cima: toca un punto del mapa','Ver la experiencia'),'fr':('Expériences','De la mer au sommet : touchez un point de la carte','Voir l’expérience'),'de':('Erlebnisse','Vom Meer bis zum Gipfel: Tippen Sie auf einen Punkt der Karte','Zum Erlebnis')}
# punti sulla mappa del catalogo (site/img/spaccato.svg, 2400x1200); terzo e quarto valore: altezza dell'asta e spostamento sul telefono
PIN={'summit':(1262,262,64),'etna-3000':(1395,345,96),'valle-del-bove':(1590,545,84),'crateri-silvestri':(962,556,80),'quad':(1200,592,60),'monti-sartorius':(1790,700,74),'barca-gruppo':(2050,1010,96),'barca-privata':(2215,1062,96),'vino':(600,905,64)}
def mappa(l,E):
    u=U[l];pi='';ca=''
    for e in E:
        x,y,h=PIN[e['id']];pi+=f'<a class="pin" href="{url(l,e)}" data-cat="{e["cat"]}" data-liv="{e["liv"]}" data-p="{e["id"]}" style="--x:{x/24:.2f}%;--y:{y/12:.2f}%;--h:{h/12:.2f}" aria-label="{escape(e["t"])}"><i></i><img src="/img/esp/{e["id"]}-1.webp" alt="" decoding="async" width="60" height="60"></a>'
        ca+=f'<a class="mpc" href="{url(l,e)}" data-c="{e["id"]}" hidden><img src="/img/esp/{e["id"]}-1.webp" alt="" loading="lazy" decoding="async"><span><b>{e["t"]}</b><em>{e["dur"]}</em>{met(l,e["liv"])}<u>{CAE[l][2]} →</u></span></a>'
    return f'<section class="mpa" data-mpa><div class="mpa-s"><img class="mpa-i" src="/img/spaccato.svg" width="2400" height="1200" alt="">{pi}</div><div class="w mpa-t"><a class="mpa-b" href="{HUB[l]}">← {CAE[l][0]}</a><h1>{u["h1"]}</h1><p class="lede">{u["lede"]}</p><p class="mpa-h">{CAE[l][1]}</p></div><div class="mpa-c" aria-live="polite">{ca}</div></section>'
CTB={'it':'Torna alle cartoline','en':'Back to the postcards','es':'Volver a las postales','fr':'Retour aux cartes','de':'Zurück zu den Postkarten'} # se si arriva da Esperienze
VAN='<svg viewBox="0 0 220 110" aria-hidden="true"><path class="tb-r" d="M0 96H220"/><g class="tb-v"><path fill="#fff" d="M34 30Q36 22 46 22H142Q152 22 158 30L176 54Q190 57 192 66V84H28V44Z"/><path fill="#b8892b" d="M28 66H192V74H28Z"/><path fill="#31475c" d="M44 32H74V52H42ZM82 32H112V52H82ZM120 32H142L158 52H120Z"/><circle cx="62" cy="86" r="13" fill="#1c140e"/><circle cx="62" cy="86" r="5" fill="#e2c98f"/><circle cx="160" cy="86" r="13" fill="#1c140e"/><circle cx="160" cy="86" r="5" fill="#e2c98f"/></g></svg>'
def tband(l):
    v=V[l];return f'<div class="tb">{VAN}<div><h3>{v["tt"]}</h3><p>{v["tx"]}</p></div><a class="btn" href="{v["tu"]}">{v["tb"]} <span aria-hidden="true">→</span></a></div>'
# Recensioni reali dal profilo fornitore GetYourGuide, testo completo. Tutte e due per l'opzione «Etna Sud 2900m».
GT='Mount Etna: Guided Hike with Volcanologist and Jeep Ride · Etna Sud 2900m'
R1={'it':'Ieri ho vissuto un’esperienza indimenticabile sull’Etna. Un’escursione davvero spettacolare, tra paesaggi mozzafiato, lava, crateri e panorami che lasciano senza parole. L’organizzazione è stata eccellente, tutto ben gestito e in sicurezza. Un ringraziamento speciale alla guida, preparata, appassionata e capace di trasmettere con entusiasmo la storia e la forza di questo vulcano straordinario. Consiglio questa esperienza a chiunque visiti la Sicilia: salire sull’Etna è qualcosa che emoziona e rimane nel cuore. Un’avventura che rifarei senza esitazione',
'en':'Yesterday I had an unforgettable experience on Etna. A truly spectacular excursion, with breathtaking landscapes, lava, craters and views that leave you speechless. The organisation was excellent, everything well managed and safe. Special thanks to the guide, knowledgeable, passionate and able to convey the history and power of this extraordinary volcano with enthusiasm. I recommend this experience to anyone visiting Sicily: going up Etna is moving and stays in your heart. An adventure I would do again without hesitation',
'es':'Ayer viví una experiencia inolvidable en el Etna. Una excursión realmente espectacular, entre paisajes impresionantes, lava, cráteres y vistas que dejan sin palabras. La organización fue excelente, todo bien gestionado y con seguridad. Un agradecimiento especial al guía, preparado, apasionado y capaz de transmitir con entusiasmo la historia y la fuerza de este volcán extraordinario. Recomiendo esta experiencia a cualquiera que visite Sicilia: subir al Etna emociona y se queda en el corazón. Una aventura que repetiría sin dudarlo',
'fr':'Hier, j’ai vécu une expérience inoubliable sur l’Etna. Une excursion vraiment spectaculaire, entre paysages à couper le souffle, lave, cratères et panoramas qui laissent sans voix. L’organisation a été excellente, tout était bien géré et en sécurité. Un merci particulier au guide, compétent, passionné et capable de transmettre avec enthousiasme l’histoire et la force de ce volcan extraordinaire. Je conseille cette expérience à tous ceux qui visitent la Sicile : monter sur l’Etna est émouvant et reste dans le cœur. Une aventure que je referais sans hésiter',
'de':'Gestern habe ich am Ätna ein unvergessliches Erlebnis gehabt. Ein wirklich spektakulärer Ausflug mit atemberaubenden Landschaften, Lava, Kratern und Ausblicken, die sprachlos machen. Die Organisation war hervorragend, alles gut geführt und sicher. Ein besonderer Dank an den Guide, kompetent, leidenschaftlich und in der Lage, die Geschichte und Kraft dieses außergewöhnlichen Vulkans mit Begeisterung zu vermitteln. Ich empfehle dieses Erlebnis allen, die Sizilien besuchen: Auf den Ätna zu steigen bewegt und bleibt im Herzen. Ein Abenteuer, das ich ohne Zögern wiederholen würde'}
A1={'it':'Grazie di cuore per queste parole! 🌋 Siamo felicissimi che l’Etna ti abbia regalato un’esperienza così emozionante. Il tuo apprezzamento per la guida ci fa molto piacere: passione e competenza sono ciò che ci sta più a cuore. Grazie per averci consigliato a chi visita la Sicilia, ti aspettiamo per la prossima avventura! 🏔️',
'en':'Heartfelt thanks for these words! 🌋 We are delighted that Etna gave you such a moving experience. Your appreciation of the guide means a lot to us: passion and expertise are what we care about most. Thank you for recommending us to people visiting Sicily, we look forward to your next adventure! 🏔️',
'es':'¡Gracias de corazón por estas palabras! 🌋 Estamos muy felices de que el Etna te haya regalado una experiencia tan emocionante. Tu aprecio por el guía nos alegra mucho: la pasión y la competencia son lo que más nos importa. Gracias por recomendarnos a quienes visitan Sicilia, ¡te esperamos para la próxima aventura! 🏔️',
'fr':'Merci de tout cœur pour ces mots ! 🌋 Nous sommes ravis que l’Etna vous ait offert une expérience aussi émouvante. Votre appréciation du guide nous fait très plaisir : la passion et la compétence sont ce qui nous tient le plus à cœur. Merci de nous recommander à ceux qui visitent la Sicile, nous vous attendons pour la prochaine aventure ! 🏔️',
'de':'Herzlichen Dank für diese Worte! 🌋 Wir freuen uns sehr, dass der Ätna Ihnen ein so bewegendes Erlebnis geschenkt hat. Ihr Lob für den Guide freut uns sehr: Leidenschaft und Kompetenz liegen uns am meisten am Herzen. Danke, dass Sie uns Sizilien-Besuchern empfehlen, wir freuen uns auf das nächste Abenteuer! 🏔️'}
R2={'nl':'Prima excursie! We kregen goede schoenen inclusief (nieuwe) sokken en een windjack! De gids was ook goed, veel verteld, erg interessant. Mooie wandeling over de Etna met veel verschillende gebieden, kraters, over het ijs en door kloven. Een aanrader!',
'it':'Ottima escursione! Ci hanno dato buone scarpe, con calzini (nuovi) inclusi, e una giacca a vento! Anche la guida era brava, ha raccontato molto, davvero interessante. Bella camminata sull’Etna tra tante zone diverse, crateri, sul ghiaccio e attraverso gole. Consigliata!',
'en':'Great excursion! We were given good shoes, including (new) socks, and a windbreaker! The guide was good too, told us a lot, very interesting. Beautiful walk on Etna through many different areas, craters, over the ice and through gorges. Recommended!',
'es':'¡Muy buena excursión! Nos dieron buen calzado, con calcetines (nuevos) incluidos, ¡y un cortavientos! El guía también era bueno, contó muchas cosas, muy interesante. Bonita caminata por el Etna con muchas zonas distintas, cráteres, sobre el hielo y por desfiladeros. ¡Recomendable!',
'fr':'Très bonne excursion ! Nous avons reçu de bonnes chaussures, avec des chaussettes (neuves), et un coupe-vent ! Le guide était bien aussi, il a beaucoup raconté, très intéressant. Belle marche sur l’Etna à travers de nombreuses zones différentes, des cratères, sur la glace et dans des gorges. À recommander !',
'de':'Toller Ausflug! Wir bekamen gute Schuhe samt (neuen) Socken und eine Windjacke! Auch der Guide war gut, hat viel erzählt, sehr interessant. Schöne Wanderung über den Ätna mit vielen verschiedenen Bereichen, Kratern, über das Eis und durch Schluchten. Empfehlenswert!'}
rd=lambda p:open(os.path.join(S,p),encoding='utf-8').read()
def wr(p,t):
    p=os.path.join(S,p);os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w',encoding='utf-8').write(t)
wa=lambda t:'https://wa.me/393928896029?text='+quote(t)
def loc(e,l):
    if l=='it': return dict(e)
    k=('slug','t','sub','dur','eta','luogo','d','passi','si','no','porta','canc')
    return {**e,**dict(zip(k,T[l][e['id']]))}
D={l:[loc(e,l) for e in ESP] for l in LS}
url=lambda l,e:HUB[l]+e['slug']+'/'
curl=lambda l:HUB[l]+CATS[l]+'/'
def num(l,m): return f'{m:,}'.replace(',',{'en':',','fr':' '}.get(l,'.'))
def ore(l,e): return e['ore'].replace('tramonto','('+U[l]['tram']+')')
def met(l,x):
    n=U[l]['liv'][x-1]
    return f'<span class="mt" role="img" aria-label="{U[l]["dif"]}: {n}">'+''.join(f'<i{" class=on" if i<=x else ""}></i>' for i in range(1,5))+f'<b>{n}</b></span>'
def im(l,e,i,first=False):
    return f'<img src="/img/esp/{e["id"]}-{i}.webp" alt="{escape(e["t"])}, {U[l]["foto"]} {i}" decoding="async"'+('' if first else ' loading="lazy"')+'>'
def bot(l): return f'<button type="button" class="car-b p" aria-label="{U[l]["prev"]}">‹</button><button type="button" class="car-b n" aria-label="{U[l]["next"]}">›</button>'
def card(l,e,k=4):
    u=U[l]
    return f'<article class="xp x-{e["id"]}" data-cat="{e["cat"]}" data-liv="{e["liv"]}"><div class="car" data-car><div class="car-t">{"".join(f"<figure><a href=\"{url(l,e)}\" tabindex=\"-1\">"+im(l,e,i,i==1)+"</a></figure>" for i in range(1,k+1))}</div>{bot(l)}<span class="car-c">1 / {k}</span></div><a class="xp-b" href="{url(l,e)}"><span class="k">{u["cat"][e["cat"]]} · {e["dur"]}</span><h3>{e["t"]}</h3><p>{e["sub"]}</p><span class="cf">{met(l,e["liv"])}<b>{u["scopri"]} →</b></span></a></article>'
def monte(l,e):
    v=V[l];u=U[l];q,(km,ora)=percorso.P[e['id']][3:]
    if l=='de': ora=ora.replace(' h',' Std.')
    qt=lambda m:f'<em>{num(l,m)} m</em>' if m else ''
    li=''.join(f'<li><button type="button"{" aria-current=step" if n==0 else ""}><i>{n+1}</i><b>{a}</b><span>{b}</span>{qt(m)}</button></li>' for n,((a,b),m) in enumerate(zip(e['passi'],q)))
    return f'<div class="rt" data-rt><div class="rt-h"><h2 class="cs-h">{v["h"]}</h2><p>{v["ca"]}: <b>{v["ci"]} {km} km</b>, {ora} {v["au"]}</p></div><div class="rt-w">{percorso.svg(e["id"],escape(v["h"]+": "+", ".join(a for a,_ in e["passi"])))}<button type="button" class="rt-p">↻ <span>{v["ri"]}</span></button></div><ol>{li}</ol></div>'
def rec(l):
    u=U[l];st='<span class="gs" role="img" aria-label="5/5">★★★★★</span>'
    def one(ini,nome,paese,data,iso,testi,o,reply=''):
        if o==l: tx=f'<p class="gt">{testi[o]}</p>'
        else: tx=f'<div data-tr><p class="gt">{testi[l]}</p><p class="gt" lang="{o}" hidden>{testi[o]}</p><p class="gl"><span>{u["tda"][o]}</span> <button type="button" data-o="{u["orig"]}" data-t="{u["trad"]}">{u["orig"]}</button></p></div>'
        return f'<article class="gr"><header><span class="ga getyourguide" aria-hidden="true">{ini}</span><div><b>{nome}</b><span>{paese}</span></div><time datetime="{iso}">{data}</time></header><p class="gv">{st} <b>5</b></p>{tx}{reply}<footer><span>{u["tour"]}: {GT}</span><span class="gy getyourguide">{recensioni.SU[l]} GetYourGuide</span></footer></article>'
    r=f'<div class="gp"><b>{u["risp"]}</b><p>{A1[l]}</p></div>'
    c=[one("V",u["vg"],u["ch"],u["d1"],"2026-07-16",R1,"it",r),one("E","Erik",u["nl"],u["d2"],"2026-07-28",R2,"nl")]+[recensioni.carta(l,x,'') for x in recensioni.ESPER]
    return f'<section class="sec revsec" id="recensioni"><div class="w"><h2 class="st">{u["rt"]}</h2>{recensioni.voti(l,("GetYourGuide","Google"))}<div class="grs g2"><div>{c[0]}{c[4]}</div><div>{c[2]}{c[3]}{c[1]}</div></div><p class="c gm"><a class="btn o" href="https://www.google.com/maps?cid=3968985898104391835" target="_blank" rel="noopener">{V[l]["gg"]}</a></p></div></section>'
def page(l,path,alts,title,desc,img,main,extra=''):
    h=hub[l][:hub[l].index('<main>')];f=hub[l][hub[l].index('</main>'):]
    h=re.sub(r'\s*<link rel="alternate"[^>]*>','',h)
    h=re.sub(r'<title>.*?</title>',lambda m:f'<title>{escape(title)}</title>',h)
    h=re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*',lambda m:m[1]+escape(desc),h)
    h=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m[1]+escape(title),h)
    h=re.sub(r'(<link rel="canonical" href=")[^"]*',lambda m:m[1]+B+path,h)
    h=re.sub(r'(<meta property="og:url" content=")[^"]*',lambda m:m[1]+B+path,h)
    h=re.sub(r'(<meta property="og:image" content=")[^"]*',lambda m:m[1]+B+img,h)
    h=h.replace('</head>',''.join(f'<link rel="alternate" hreflang="{k}" href="{B+v}">' for k,v in [*alts.items(),('x-default',alts['it'])])+extra+'</head>')
    for k in LS: # il cambio lingua porta alla stessa pagina
        sw=lambda t:re.sub(rf'<a href="{HUB[k]}"([^>]*\blang="{k}")',lambda m:f'<a href="{alts[k]}"{m[1]}',t)
        h=sw(h);f=sw(f)
    if 'esperienze.js' not in f: f=f.replace('</body>','<script src="/esperienze.js" defer></script></body>')
    wr(path.strip('/')+'/index.html',h+'<main>'+main+f)
def ric(l):
    r=RQ[l]
    c=''.join(f'<a class="xc" href="{wa(U[l]["ciao"]+n)}" target="_blank" rel="noopener"><img src="/img/esp/{g}.webp" alt="{n}" loading="lazy" decoding="async"><div><h3>{n}</h3><p>{s}</p></div></a>' for g,(n,s) in zip(RF,r[2:5]))
    return f'<section class="sec alt" id="richiesta"><div class="w"><span class="eb">{r[0]}</span><h2 class="st">{r[1]}</h2><div class="xcat">{c}</div>{tband(l)}</div></section>'
hub={l:rd(HUB[l].strip('/')+'/index.html') for l in LS}
urls=[]
for l in LS:
    u=U[l];E=D[l]
    chips=''.join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k=="tutte" else "false"}">{n}</button>' for k,n in u['cat'].items())
    opt=''.join(f'<option value="{i}">{v}</option>' for i,v in enumerate(u['liv'],1))
    main=f'''{mappa(l,E)}<section class="sec cat"><div class="w"><div class="flt" role="group" data-one="{u['one']}" data-many="{u['many']}" data-none="{u['none']}">{chips}<label>{u['dif']}<select><option value="">{u['any']}</option>{opt}</select></label></div><p class="flt-n" aria-live="polite">{len(E)} {u['many']}</p><div class="xps">{''.join(card(l,e) for e in E)}</div></div></section>{ric(l)}{rec(l)}'''
    page(l,curl(l),{k:curl(k) for k in LS},u['ct'],u['cd'],'/img/esp/summit-1.webp',main);urls.append(curl(l))
    for n,e in enumerate(E):
        p=url(l,e);urls.append(p);li=lambda x:''.join(f'<li>{i}</li>' for i in x)
        if n==0: vis={x['id']:0 for x in E} # suggerimenti: sempre diversi, ogni tour compare tante volte quanto gli altri
        g=lambda f:min((x for x in E if x is not e and x not in alt and f(x)),key=lambda x:(vis[x['id']],(E.index(x)-n)%len(E)),default=None);alt=[]
        for f in (lambda x:x['cat']==e['cat'],lambda x:x['cat']!=e['cat'],lambda x:True):
            x=g(f) or g(lambda x:True);alt.append(x);vis[x['id']]+=1
        fx=[(u['dur'],e['dur']),(u['ore'],ore(l,e)),(u['eta'],e['eta']),(u['rit'],e['luogo'])]+([(u['per'],u['sempre'])] if e.get('sempre') else [])
        lab,mx,st={'persona':(u['pers'],10,2),'barca':(u['max6'],6,2),'quad':(u['quad'],6,1)}[e['unita']]
        box=f'''<aside class="xbox" data-c="{escape(u['ciao']+e['t'])}" data-l="{escape('|'.join([u['data'],u['ora'],u['quad'] if e['unita']=='quad' else u['pers'],u['def_']]))}"><h2>{u['box']}</h2><label>{u['data']}<input type="date" name="data"></label><label>{u['ora']}<select name="ora">{''.join(f'<option>{o}</option>' for o in ore(l,e).split(' · '))}</select></label><label>{lab}<input type="number" name="n" min="1" max="{mx}" value="{st}"></label><a class="btn" href="{wa(u['ciao']+e['t'])}" target="_blank" rel="noopener">{u['btn']}</a><p class="fnote">{u['note']}</p></aside>'''
        main=f'''<section class="cs-top"><div class="w"><a class="cs-back" href="{curl(l)}" data-h="{HUB[l]}" data-t="← {CTB[l]}">← {u['back']}</a></div><div class="stp" data-stp><div class="stp-t" tabindex="0" role="region" aria-label="{escape(e['t'])}">{''.join(im(l,e,i,i<3) for i in range(1,e['n']+1))}</div>{bot(l)}</div></section><section class="cs-body"><div class="w cs-grid"><div class="cs-main"><span class="eb">{u['cat'][e['cat']]}</span><h1>{e['t']}</h1><p class="lede">{e['sub']}</p>{met(l,e['liv'])}<dl class="fx">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in fx)}</dl><h2 class="cs-h">{u['esp']}</h2>{''.join(f'<p>{x}</p>' for x in e['d'])}{monte(l,e)}<div class="io"><div><h2 class="cs-h">{u['inc']}</h2><ul class="si">{li(e['si'])}</ul></div><div><h2 class="cs-h">{u['no']}</h2><ul class="no">{li(e['no'])}</ul></div></div>{f'<h2 class="cs-h">{u["porta"]}</h2><ul class="hl">'+li(e['porta'])+'</ul>' if e['porta'] else ''}<h2 class="cs-h">{u['pun']}</h2><p>{e['luogo']}. <a href="https://www.google.com/maps/search/?api=1&query={quote(e['mappa'])}" target="_blank" rel="noopener">{u['maps']}</a></p>{tband(l)}<h2 class="cs-h">{u['canc']}</h2><p>{e['canc']}</p></div>{box}</div></section><section class="sec alt"><div class="w"><h2 class="st c">{u['alt']}</h2><div class="xps">{''.join(card(l,x) for x in alt)}</div></div></section>'''
        ld={'@context':'https://schema.org','@type':'TouristTrip','name':e['t'],'description':e['d'][0],'image':f'{B}/img/esp/{e["id"]}-1.webp','url':B+p,'provider':{'@type':'Organization','name':'Living Experiences','url':B+HUB[l]}}
        page(l,p,{k:url(k,D[k][n]) for k in LS},f'{e["t"]} | Living Experiences',f'{e["sub"]}. {u["dur"]}: {e["dur"]}. {u["dif"]}: {u["liv"][e["liv"]-1].lower()}. {e["luogo"]}.',f'/img/esp/{e["id"]}-1.webp',main,'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>')
    # pagina Esperienze
    row=lambda e:f'<a class="xi" href="{url(l,e)}"><img src="/img/esp/{e["id"]}-1.webp" alt="" loading="lazy" decoding="async"><span><b>{e["t"]}</b><em>{e["dur"]}</em>{met(l,e["liv"])}</span><i aria-hidden="true">→</i></a>'
    rr=''.join(f'<a class="xi" href="{wa(u["ciao"]+n)}" target="_blank" rel="noopener"><img src="/img/esp/{g}.webp" alt="" loading="lazy" decoding="async"><span><b>{n}</b><em>{RQ[l][0]}</em></span><i aria-hidden="true">→</i></a>' for g,(n,s) in zip(RF,RQ[l][2:5]))
    sez=lambda i,n,s,c,a,coda='':f'<section class="sec{" alt" if a else ""}" id="{i}"><div class="w"><span class="eb">{n}</span><h2 class="st">{s[0]}</h2><p class="lede">{s[1]}</p><div class="xis">{"".join(row(e) for e in E if e["cat"]==c)}{rr if c=="mare" else ""}</div>{coda}</div></section>'
    new='<!--esperienze-->'+sez('trek','01',u['s1'],'etna',1)+sez('taste','02',u['s2'],'vino',0)+sez('lux','03',u['s3'],'mare',1,tband(l))+rec(l)+'<!--/esperienze-->'
    h=hub[l]
    if '<!--esperienze-->' in h: h=re.sub(r'<!--esperienze-->.*?<!--/esperienze-->',lambda m:new,h,flags=re.S)
    else: h=h[:h.index('<section class="sec alt" id="trek"')]+new+h[h.index('<section class="sec wa"'):]
    h=h.replace('href="https://luxuryexperiences.my.canva.site/" target="_blank" rel="noopener"',f'href="{curl(l)}"')
    if 'esperienze.js' not in h: h=h.replace('</body>','<script src="/esperienze.js" defer></script></body>')
    # le tre schede grandi, qui e in home
    def tre(t):
        if '<!--storie-->' in t: return t # ora ci sono le storie: tools/pagine/home.py
        i=t.index('<div class="xcat">');j=t.index('<small>03</small>',i);j=t.index('</a>',j)+4;b=t[i:j]
        P=[('t-etna',u['s1'][0],u['k1']),('t-vino',None,u['k2']),('t-mare',None,u['k3'])]
        a=b.split('<a class="xc');assert len(a)==4
        for q,(g,n,k) in enumerate(P,1):
            a[q]=re.sub(r'href="[^"]*"',f'href="{curl(l)}#{["etna","vino","mare"][q-1]}"',a[q],count=1)
            a[q]=re.sub(r'src="[^"]*"',f'src="/img/esp/{g}.webp"',a[q],count=1);a[q]=re.sub(r'<p>.*?</p>',lambda m:f'<p>{k}</p>',a[q],count=1)
            if n: a[q]=re.sub(r'<h3>.*?</h3>',f'<h3>{n}</h3>',a[q]);a[q]=re.sub(r'alt="[^"]*"',f'alt="{n}"',a[q],count=1)
        return t[:i]+'<a class="xc'.join(a)+t[j:]
    wr(HUB[l].strip('/')+'/index.html',tre(h))
    hp=(HOME[l].strip('/')+'/index.html').strip('/');wr(hp,tre(rd(hp)))
sm=rd('sitemap.xml')
for x in urls:
    if f'<loc>{B+x}</loc>' not in sm: sm=sm.replace('</urlset>',f'<url><loc>{B+x}</loc></url></urlset>')
wr('sitemap.xml',sm);print(len(urls),'pagine')
