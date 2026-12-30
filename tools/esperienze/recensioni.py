"""Recensioni reali: testo completo, in originale (lingua o) e tradotto. Lette il 29 dicembre 2026 su
Airbnb e Booking (Pantano House) e su Google (Living Experiences). Quelle GetYourGuide sono in genera.py.
(portale, nome, provenienza, data, lingua, stelle o None, {testi}). Non aggiungere testi inventati."""
PAESI={'IT':('Italia','Italy','Italia','Italie','Italien'),'DK':('Danimarca','Denmark','Dinamarca','Danemark','Dänemark')}
MESI={'set26':('settembre 2026','September 2026','septiembre de 2026','septembre 2026','September 2026'),'ott26':('ottobre 2026','October 2026','octubre de 2026','octobre 2026','Oktober 2026'),'nov26':('novembre 2026','November 2026','noviembre de 2026','novembre 2026','November 2026'),'giu26':('giugno 2026','June 2026','junio de 2026','juin 2026','Juni 2026'),'aut26':('autunno 2026','autumn 2026','otoño de 2026','automne 2026','Herbst 2026')}
TDA={'it':{'en':'Tradotta dall’inglese','de':'Tradotta dal tedesco'},'en':{'it':'Translated from Italian','de':'Translated from German'},'es':{'it':'Traducida del italiano','en':'Traducida del inglés','de':'Traducida del alemán'},'fr':{'it':'Traduit de l’italien','en':'Traduit de l’anglais','de':'Traduit de l’allemand'},'de':{'it':'Aus dem Italienischen übersetzt','en':'Aus dem Englischen übersetzt'}}
BT={'it':('Mostra originale','Mostra traduzione'),'en':('Show original','Show translation'),'es':('Ver original','Ver traducción'),'fr':('Voir l’original','Voir la traduction'),'de':('Original anzeigen','Übersetzung anzeigen')}
CASE=[
('Airbnb','Šárka',None,'nov26','en',5,dict(
 en='We loved this place. The apartment is comfortable like home, it has a wonderful view and a cute balcony. It’s perfectly located in the city centre, and you experience wonderful local atmosphere. In reality, it’s much bigger than in the pictures. We loved the eclectic design and decorations, and everything was just perfect.',
 it='Abbiamo adorato questo posto. L’appartamento è confortevole come una casa, ha una vista meravigliosa e un grazioso balcone. È in una posizione perfetta nel centro della città e si vive una bellissima atmosfera locale. In realtà è molto più grande che nelle foto. Ci sono piaciuti lo stile eclettico e le decorazioni, ed era tutto semplicemente perfetto.',
 es='Nos encantó este lugar. El apartamento es cómodo como una casa, tiene una vista maravillosa y un balcón precioso. Está perfectamente situado en el centro de la ciudad y se vive un ambiente local estupendo. En realidad es mucho más grande que en las fotos. Nos encantaron el estilo ecléctico y la decoración, y todo fue sencillamente perfecto.',
 fr='Nous avons adoré cet endroit. L’appartement est confortable comme à la maison, avec une vue magnifique et un joli balcon. Il est parfaitement situé dans le centre-ville et l’on y vit une merveilleuse ambiance locale. En réalité, il est bien plus grand que sur les photos. Nous avons aimé le style éclectique et la décoration, et tout était simplement parfait.',
 de='Wir haben diesen Ort geliebt. Die Wohnung ist gemütlich wie ein Zuhause, hat eine wunderbare Aussicht und einen süßen Balkon. Sie liegt perfekt im Stadtzentrum, und man erlebt eine wunderbare lokale Atmosphäre. In Wirklichkeit ist sie viel größer als auf den Fotos. Uns gefielen der eklektische Stil und die Dekoration, und alles war einfach perfekt.')),
('Booking','Veronica','IT','ott26','it',None,dict(
 it='L’alloggio è molto spazioso e curato, in una buona posizione per girare Catania. Cucina attrezzata per chi vuole mangiare a casa.',
 en='The place is very spacious and well kept, in a good position for getting around Catania. Equipped kitchen for those who want to eat at home.',
 es='El alojamiento es muy espacioso y cuidado, en una buena posición para recorrer Catania. Cocina equipada para quien quiera comer en casa.',
 fr='Le logement est très spacieux et soigné, bien situé pour découvrir Catane. Cuisine équipée pour ceux qui veulent manger à la maison.',
 de='Die Unterkunft ist sehr geräumig und gepflegt und liegt gut, um Catania zu erkunden. Ausgestattete Küche für alle, die zu Hause essen möchten.')),
('Airbnb','Sophia',None,'set26','de',5,dict(
 de='Wir haben uns direkt wie zu Hause gefühlt. Schönes Appartement, offen, mit Klimaanlage. Ich habe sehr gut in dem Bett geschlafen und es liegt sehr central nicht weit vom Centrum entfernt. Ivana hat sofort auf Nachrichten geantwortet. Wir durften vor Check in unsere Koffer bereits im Appartement lassen',
 it='Ci siamo sentiti subito come a casa nostra. Bell’appartamento, aperto, con aria condizionata. Ho dormito molto bene ed è in posizione molto centrale, non lontano dal centro. Ivana ha risposto subito ai messaggi. Abbiamo potuto lasciare le valigie nell’appartamento già prima del check-in',
 en='We felt at home straight away. Lovely apartment, open, with air conditioning. I slept very well in the bed, and it is very central, not far from the centre. Ivana replied to messages immediately. We were allowed to leave our suitcases in the apartment before check-in',
 es='Nos sentimos como en casa desde el primer momento. Bonito apartamento, abierto, con aire acondicionado. Dormí muy bien y está en una posición muy céntrica, no lejos del centro. Ivana respondió enseguida a los mensajes. Pudimos dejar las maletas en el apartamento antes del check-in',
 fr='Nous nous sommes tout de suite sentis chez nous. Bel appartement, ouvert, avec climatisation. J’ai très bien dormi et il est très central, non loin du centre. Ivana a répondu immédiatement aux messages. Nous avons pu laisser nos valises dans l’appartement avant le check-in')),
('Airbnb','Parita',None,'ott26','en',5,dict(
 en='We had a wonderful time in this apartment located very centrally and close to some great restaurants. The apartment itself is beautiful, very spacious and very comfortable. The recommendations by Ivana for the restaurants around are great too. We had a car to travel outside of Catania, however, it’s completely walkable around Catania from the apartment to great venues, historical monuments including the piazza duomo, not to mention, pasticceria savia, which is about an 8 minute walk. We would definitely recommend this apartment and Ivana was very helpful in recommending excursions, restaurants etc. thank you',
 it='Siamo stati benissimo in questo appartamento, in posizione centralissima e vicino ad alcuni ottimi ristoranti. L’appartamento è splendido, molto spazioso e molto confortevole. Ottimi anche i consigli di Ivana sui ristoranti della zona. Avevamo un’auto per spostarci fuori Catania, ma dall’appartamento si raggiungono a piedi tanti luoghi interessanti e monumenti storici, tra cui piazza Duomo, per non parlare della pasticceria Savia, a circa 8 minuti. Consigliamo vivamente questo appartamento, e Ivana è stata molto gentile nel consigliarci escursioni, ristoranti ecc. Grazie',
 es='Lo pasamos de maravilla en este apartamento, muy céntrico y cerca de muy buenos restaurantes. El apartamento es precioso, muy espacioso y muy cómodo. Las recomendaciones de Ivana sobre los restaurantes de la zona también son estupendas. Teníamos coche para salir de Catania, pero desde el apartamento se llega a pie a muchos sitios y monumentos históricos, como la piazza Duomo, por no hablar de la pastelería Savia, a unos 8 minutos. Recomendamos sin duda este apartamento, e Ivana nos ayudó mucho con excursiones, restaurantes, etc. Gracias',
 fr='Nous avons passé un merveilleux séjour dans cet appartement très central et proche d’excellents restaurants. L’appartement est magnifique, très spacieux et très confortable. Les conseils d’Ivana sur les restaurants du quartier sont excellents aussi. Nous avions une voiture pour sortir de Catane, mais tout se fait à pied depuis l’appartement : de beaux lieux, des monuments historiques dont la piazza Duomo, sans oublier la pâtisserie Savia, à environ 8 minutes. Nous recommandons vivement cet appartement, et Ivana nous a beaucoup aidés pour les excursions, les restaurants, etc. Merci',
 de='Wir hatten eine wunderbare Zeit in dieser sehr zentral gelegenen Wohnung, ganz in der Nähe toller Restaurants. Die Wohnung selbst ist wunderschön, sehr geräumig und sehr komfortabel. Auch Ivanas Restaurant-Empfehlungen sind großartig. Wir hatten ein Auto für Ausflüge außerhalb von Catania, aber von der Wohnung aus erreicht man zu Fuß viele schöne Orte und historische Sehenswürdigkeiten wie die Piazza Duomo, ganz zu schweigen von der Pasticceria Savia, etwa 8 Minuten entfernt. Wir empfehlen diese Wohnung auf jeden Fall, und Ivana war bei Ausflügen, Restaurants usw. sehr hilfsbereit. Danke')),
('Booking','Ainė','DK','set26','en',None,dict(
 en='Beautiful and unique apartment with a romantic balcony. Very clean and spacious. The host was very friendly and helpful.',
 it='Appartamento bellissimo e unico, con un balcone romantico. Molto pulito e spazioso. L’host è stato molto gentile e disponibile.',
 es='Apartamento precioso y único, con un balcón romántico. Muy limpio y espacioso. El anfitrión fue muy amable y servicial.',
 fr='Appartement magnifique et unique, avec un balcon romantique. Très propre et spacieux. L’hôte était très sympathique et serviable.',
 de='Wunderschöne, einzigartige Wohnung mit einem romantischen Balkon. Sehr sauber und geräumig. Der Gastgeber war sehr freundlich und hilfsbereit.')),
('Airbnb','Emil',None,'giu26','en',5,dict(
 en='Such a lovely place with a beautiful surrounding and a tiny but very romantic balcony on a picturesque street. Really big and clean apartment, with everything you need. I would definitely recommend this place to anyone going to catania.',
 it='Un posto davvero incantevole, con dintorni bellissimi e un balcone piccolo ma molto romantico su una strada pittoresca. Appartamento davvero grande e pulito, con tutto il necessario. Lo consiglierei sicuramente a chiunque vada a Catania.',
 es='Un lugar encantador, con un entorno precioso y un balcón pequeño pero muy romántico en una calle pintoresca. Apartamento muy grande y limpio, con todo lo necesario. Lo recomendaría sin duda a cualquiera que vaya a Catania.',
 fr='Un endroit vraiment charmant, dans un bel environnement, avec un balcon petit mais très romantique sur une rue pittoresque. Appartement très grand et propre, avec tout le nécessaire. Je le recommande sans hésiter à tous ceux qui vont à Catane.',
 de='Ein wirklich schöner Ort in reizvoller Umgebung mit einem winzigen, aber sehr romantischen Balkon an einer malerischen Straße. Richtig große und saubere Wohnung mit allem, was man braucht. Ich würde sie jedem empfehlen, der nach Catania reist.')),
]
ESPER=[
('Google','Simona D.',None,'aut26','it',5,dict(
 it='Un’esperienza meravigliosa! Ho scelto il tour 4x4 ed il servizio è stato ottimo dall’inizio alla fine! Fortemente consigliato.',
 en='A wonderful experience! I chose the 4x4 tour and the service was excellent from start to finish! Highly recommended.',
 es='¡Una experiencia maravillosa! Elegí el tour en 4x4 y el servicio fue excelente de principio a fin. Muy recomendable.',
 fr='Une expérience merveilleuse ! J’ai choisi le tour en 4x4 et le service a été excellent du début à la fin ! Vivement recommandé.',
 de='Ein wunderbares Erlebnis! Ich habe die 4x4-Tour gewählt, und der Service war von Anfang bis Ende hervorragend! Sehr zu empfehlen.')),
('Google','Anika H.',None,'aut26','en',5,dict(
 en='It was amazing! We had such a great time on this tour. My sister and I can highly recommend it! The tour guide was absolutely hilarious - We loved it!',
 it='È stato fantastico! Ci siamo divertite tantissimo in questo tour. Io e mia sorella lo consigliamo vivamente! La guida era divertentissima: ci è piaciuto da morire!',
 es='¡Fue increíble! Lo pasamos genial en este tour. ¡Mi hermana y yo lo recomendamos mucho! El guía era divertidísimo: ¡nos encantó!',
 fr='C’était incroyable ! Nous avons passé un super moment pendant cette excursion. Ma sœur et moi la recommandons vivement ! Le guide était hilarant : nous avons adoré !',
 de='Es war großartig! Wir hatten auf dieser Tour so viel Spaß. Meine Schwester und ich können sie sehr empfehlen! Der Guide war unglaublich witzig – wir fanden es toll!')),
('Google','Serena A.',None,'aut26','it',5,dict(
 it='Tour in quad sull’Etna e visita alla cantina Sava... impeccabile esperienza!!! Ringrazio Ivana che mi ha consigliato ed organizzato passo dopo passo l’esperienza lì a Catania e poi Fabio, il titolare della cantina, che ci ha accolto nella sua terra come fosse casa 🥰 Siete stati così attenti ai dettagli, piacevolmente sorpresa da questo splendido viaggio 🥰 A presto, Serena',
 en='Quad tour on Etna and a visit to the Sava winery... a flawless experience!!! Thank you to Ivana, who advised me and organised the experience in Catania step by step, and to Fabio, the owner of the winery, who welcomed us to his land as if it were home 🥰 You were so attentive to detail, I was pleasantly surprised by this wonderful trip 🥰 See you soon, Serena',
 es='Tour en quad por el Etna y visita a la bodega Sava... ¡¡¡una experiencia impecable!!! Gracias a Ivana, que me aconsejó y organizó paso a paso la experiencia en Catania, y a Fabio, el dueño de la bodega, que nos recibió en su tierra como si fuera nuestra casa 🥰 Habéis cuidado tanto los detalles, gratamente sorprendida por este espléndido viaje 🥰 Hasta pronto, Serena',
 fr='Tour en quad sur l’Etna et visite de la cave Sava... une expérience impeccable !!! Merci à Ivana, qui m’a conseillée et a organisé pas à pas l’expérience à Catane, et à Fabio, le propriétaire de la cave, qui nous a accueillis sur ses terres comme à la maison 🥰 Vous avez été si attentifs aux détails, agréablement surprise par ce splendide voyage 🥰 À bientôt, Serena',
 de='Quad-Tour am Ätna und Besuch des Weinguts Sava... ein tadelloses Erlebnis!!! Danke an Ivana, die mich beraten und das Erlebnis in Catania Schritt für Schritt organisiert hat, und an Fabio, den Inhaber des Weinguts, der uns auf seinem Land wie zu Hause empfangen hat 🥰 Ihr wart so aufmerksam bis ins Detail, ich war von dieser wunderbaren Reise angenehm überrascht 🥰 Bis bald, Serena')),
]
LS=['it','en','es','fr','de']
STELLE='<span class="gs" role="img" aria-label="5/5">★★★★★</span>'
SU={'it':'Recensione su','en':'Review on','es':'Reseña en','fr':'Avis sur','de':'Bewertung auf'}
def carta(l,r,sotto):
    por,nome,pa,me,o,st,T=r;n=LS.index(l)
    dove=' · '.join(x for x in (PAESI[pa][n] if pa else '',sotto) if x)
    if o==l: tx=f'<p class="gt">{T[o]}</p>'
    else: tx=f'<div data-tr><p class="gt">{T[l]}</p><p class="gt" lang="{o}" hidden>{T[o]}</p><p class="gl"><span>{TDA[l][o]}</span> <button type="button" data-o="{BT[l][0]}" data-t="{BT[l][1]}">{BT[l][0]}</button></p></div>'
    return f'<article class="gr"><header><span class="ga {por.lower()}" aria-hidden="true">{nome[0]}</span><div><b>{nome}</b><span>{dove}</span></div><time>{MESI[me][n]}</time></header>'+(f'<p class="gv">{STELLE} <b>5</b></p>' if st else '')+tx+f'<footer><span class="gy {por.lower()}">{SU[l]} {por}</span></footer></article>'
VOTI=[('Airbnb','4,93','5',43),('Booking','8,3','10',34),('Google','4,7','5',40),('GetYourGuide','5,0','5',4)]
RE={'it':'recensioni','en':'reviews','es':'reseñas','fr':'avis','de':'Bewertungen'}
def voti(l,quali):
    f=lambda x:x.replace(',','.') if l=='en' else x
    ga=lambda p,x:f'<a href="https://www.google.com/maps?cid=3968985898104391835" target="_blank" rel="noopener">{x}</a>' if p=='Google' else x # scheda Google di Living Experiences
    return '<ul class="vt">'+''.join(f'<li class="{p.lower()}">'+ga(p,f'<strong>{f(v)}<small>/{m}</small></strong><span><b>{p}</b>{n} {RE[l]}{"<br>Pantano House" if p in ("Airbnb","Booking") else "<br>Living Experiences"}</span>')+'</li>' for p,v,m,n in VOTI if p in quali)+'</ul>'
