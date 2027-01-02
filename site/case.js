/*
 * Living Stays — le case da KrossBooking.
 *
 * Disegna le schede delle case, la pagina di ogni casa e il riquadro di prenotazione.
 * Lo stesso file serve due volte:
 *  - a tools/kross/genera.js, che scrive le pagine statiche (le legge anche Google);
 *  - al browser, che chiede /api/case e aggiorna la pagina se su Kross è cambiato qualcosa.
 *
 * Il sito non mostra prezzi e non incassa: «Verifica prezzo e prenota» apre la pagina
 * della casa sul Booking Engine Kross con date e ospiti già inseriti. Prezzo e pagamento
 * stanno lì.
 */
(function (root, factory) {
  var api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else { root.LSCase = api; api.avvia(); }
})(this, function () {
  'use strict';

  var BE = 'https://iflivingstays.kross.travel';
  var WA = '393928896029';
  var MAIL = 'iflivingstays@gmail.com';
  var LANGS = ['it', 'en', 'es', 'fr', 'de'];
  var BASE = { it: '/strutture/', en: '/en/stays/', es: '/es/alojamientos/', fr: '/fr/hebergements/', de: '/de/unterkuenfte/' };
  // Il Booking Engine parla italiano e inglese.
  var BE_LANG = { it: 'it', en: 'en', es: 'en', fr: 'en', de: 'en' };
  var MAX_DOTAZIONI = 12;

  var T = {
    it: {
      ospite: 'ospite', ospiti: 'ospiti', camera: 'camera', camere: 'camere', bagno: 'bagno', bagni: 'bagni',
      fino: 'fino a {n} ospiti', scopri: 'Scopri la casa', diretta: 'Prenota direttamente', richiesta: 'Su richiesta',
      tutte: 'Tutte le strutture', casa: 'La casa', dotazioni: 'Dotazioni', mostraTutte: 'Mostra tutte le dotazioni ({n})',
      mostraMeno: 'Mostra meno', daSapere: 'Da sapere', checkin: 'Check-in dalle {h}', checkout: 'Check-out entro le {h}',
      animaliSi: 'Animali ammessi', animaliNo: 'Animali non ammessi', cin: 'CIN', altre: 'Le altre case',
      boxTitolo: 'Prenota il tuo soggiorno', boxSotto: 'Prezzo finale e pagamento sicuro sul nostro portale di prenotazione.',
      arrivo: 'Arrivo', partenza: 'Partenza', scegli: 'Scegli', ospitiL: 'Ospiti', cta: 'Verifica prezzo e prenota',
      ctaHint: 'Le date scelte le ritrovi già inserite nella pagina di prenotazione.',
      occupato: 'Alcune notti del periodo scelto risultano occupate: prova altre date.',
      notte: 'notte', notti: 'notti', domande: 'Hai domande? Scrivici su WhatsApp',
      calOcc: 'Occupato', calCanc: 'Cancella date', calChiudi: 'Chiudi', calPart: 'Ora scegli la partenza', calArr: 'Scegli l’arrivo',
      reqTitolo: 'Questa casa si prenota su richiesta', reqTesto: 'Scegli date e ospiti e scrivici: ti rispondiamo con disponibilità e tariffa.',
      reqWa: 'Richiedi su WhatsApp', reqMail: 'Richiedi via email', reqMsg: 'Buongiorno, vorrei informazioni per {casa}',
      reqDate: 'dal {a} al {b}', barra: 'Verifica disponibilità', nonTrovata: 'Questa casa non è più disponibile sul sito.',
      caricamento: 'Caricamento…', prec: 'Mese precedente', succ: 'Mese successivo', chiudi: 'Chiudi', foto: 'Foto',
      tutteFoto: 'Tutte le foto ({n})',
      letti: { double_bed: ['letto matrimoniale', 'letti matrimoniali'], queen_bed: ['letto queen size', 'letti queen size'], king_bed: ['letto king size', 'letti king size'], single_bed: ['letto singolo', 'letti singoli'], twin_bed: ['letto singolo', 'letti singoli'], sofa_bed: ['divano letto', 'divani letto'], bunk_bed: ['letto a castello', 'letti a castello'], _: ['letto', 'letti'] }
    },
    en: {
      ospite: 'guest', ospiti: 'guests', camera: 'bedroom', camere: 'bedrooms', bagno: 'bathroom', bagni: 'bathrooms',
      fino: 'up to {n} guests', scopri: 'Discover the home', diretta: 'Book direct', richiesta: 'On request',
      tutte: 'All stays', casa: 'The home', dotazioni: 'Amenities', mostraTutte: 'Show all amenities ({n})',
      mostraMeno: 'Show less', daSapere: 'Good to know', checkin: 'Check-in from {h}', checkout: 'Check-out by {h}',
      animaliSi: 'Pets allowed', animaliNo: 'No pets', cin: 'CIN', altre: 'Our other homes',
      boxTitolo: 'Book your stay', boxSotto: 'Final price and secure payment on our booking portal.',
      arrivo: 'Check-in', partenza: 'Check-out', scegli: 'Select', ospitiL: 'Guests', cta: 'Check price and book',
      ctaHint: 'Your dates will already be filled in on the booking page.',
      occupato: 'Some nights in the selected period are taken: please try other dates.',
      notte: 'night', notti: 'nights', domande: 'Questions? Message us on WhatsApp',
      calOcc: 'Booked', calCanc: 'Clear dates', calChiudi: 'Close', calPart: 'Now select check-out', calArr: 'Select check-in',
      reqTitolo: 'This home is booked on request', reqTesto: 'Choose dates and guests and message us: we will reply with availability and rate.',
      reqWa: 'Ask on WhatsApp', reqMail: 'Ask by email', reqMsg: 'Hello, I would like information about {casa}',
      reqDate: 'from {a} to {b}', barra: 'Check availability', nonTrovata: 'This home is no longer available on the site.',
      caricamento: 'Loading…', prec: 'Previous month', succ: 'Next month', chiudi: 'Close', foto: 'Photo',
      tutteFoto: 'All photos ({n})',
      letti: { double_bed: ['double bed', 'double beds'], queen_bed: ['queen bed', 'queen beds'], king_bed: ['king bed', 'king beds'], single_bed: ['single bed', 'single beds'], twin_bed: ['single bed', 'single beds'], sofa_bed: ['sofa bed', 'sofa beds'], bunk_bed: ['bunk bed', 'bunk beds'], _: ['bed', 'beds'] }
    },
    es: {
      ospite: 'huésped', ospiti: 'huéspedes', camera: 'dormitorio', camere: 'dormitorios', bagno: 'baño', bagni: 'baños',
      fino: 'hasta {n} huéspedes', scopri: 'Descubre la casa', diretta: 'Reserva directa', richiesta: 'Bajo petición',
      tutte: 'Todos los alojamientos', casa: 'La casa', dotazioni: 'Equipamiento', mostraTutte: 'Ver todo el equipamiento ({n})',
      mostraMeno: 'Ver menos', daSapere: 'Información útil', checkin: 'Entrada desde las {h}', checkout: 'Salida antes de las {h}',
      animaliSi: 'Se admiten mascotas', animaliNo: 'No se admiten mascotas', cin: 'CIN', altre: 'Nuestras otras casas',
      boxTitolo: 'Reserva tu estancia', boxSotto: 'Precio final y pago seguro en nuestro portal de reservas.',
      arrivo: 'Llegada', partenza: 'Salida', scegli: 'Elegir', ospitiL: 'Huéspedes', cta: 'Ver precio y reservar',
      ctaHint: 'Las fechas elegidas aparecerán ya en la página de reserva.',
      occupato: 'Algunas noches del periodo elegido están ocupadas: prueba otras fechas.',
      notte: 'noche', notti: 'noches', domande: '¿Tienes dudas? Escríbenos por WhatsApp',
      calOcc: 'Ocupado', calCanc: 'Borrar fechas', calChiudi: 'Cerrar', calPart: 'Ahora elige la salida', calArr: 'Elige la llegada',
      reqTitolo: 'Esta casa se reserva bajo petición', reqTesto: 'Elige fechas y huéspedes y escríbenos: te respondemos con disponibilidad y tarifa.',
      reqWa: 'Pregunta por WhatsApp', reqMail: 'Pregunta por email', reqMsg: 'Hola, quisiera información sobre {casa}',
      reqDate: 'del {a} al {b}', barra: 'Ver disponibilidad', nonTrovata: 'Esta casa ya no está disponible en el sitio.',
      caricamento: 'Cargando…', prec: 'Mes anterior', succ: 'Mes siguiente', chiudi: 'Cerrar', foto: 'Foto',
      tutteFoto: 'Todas las fotos ({n})',
      letti: { double_bed: ['cama de matrimonio', 'camas de matrimonio'], queen_bed: ['cama queen', 'camas queen'], king_bed: ['cama king', 'camas king'], single_bed: ['cama individual', 'camas individuales'], twin_bed: ['cama individual', 'camas individuales'], sofa_bed: ['sofá cama', 'sofás cama'], bunk_bed: ['litera', 'literas'], _: ['cama', 'camas'] }
    },
    fr: {
      ospite: 'voyageur', ospiti: 'voyageurs', camera: 'chambre', camere: 'chambres', bagno: 'salle de bain', bagni: 'salles de bain',
      fino: 'jusqu’à {n} voyageurs', scopri: 'Découvrir la maison', diretta: 'Réserver en direct', richiesta: 'Sur demande',
      tutte: 'Tous les hébergements', casa: 'La maison', dotazioni: 'Équipements', mostraTutte: 'Voir tous les équipements ({n})',
      mostraMeno: 'Voir moins', daSapere: 'Bon à savoir', checkin: 'Arrivée à partir de {h}', checkout: 'Départ avant {h}',
      animaliSi: 'Animaux acceptés', animaliNo: 'Animaux non acceptés', cin: 'CIN', altre: 'Nos autres maisons',
      boxTitolo: 'Réservez votre séjour', boxSotto: 'Prix final et paiement sécurisé sur notre portail de réservation.',
      arrivo: 'Arrivée', partenza: 'Départ', scegli: 'Choisir', ospitiL: 'Voyageurs', cta: 'Voir le prix et réserver',
      ctaHint: 'Vos dates seront déjà saisies sur la page de réservation.',
      occupato: 'Certaines nuits de la période choisie sont déjà prises : essayez d’autres dates.',
      notte: 'nuit', notti: 'nuits', domande: 'Une question ? Écrivez-nous sur WhatsApp',
      calOcc: 'Occupé', calCanc: 'Effacer les dates', calChiudi: 'Fermer', calPart: 'Choisissez maintenant le départ', calArr: 'Choisissez l’arrivée',
      reqTitolo: 'Cette maison se réserve sur demande', reqTesto: 'Choisissez dates et voyageurs et écrivez-nous : nous répondons avec disponibilité et tarif.',
      reqWa: 'Demander sur WhatsApp', reqMail: 'Demander par email', reqMsg: 'Bonjour, je souhaite des informations sur {casa}',
      reqDate: 'du {a} au {b}', barra: 'Voir les disponibilités', nonTrovata: 'Cette maison n’est plus disponible sur le site.',
      caricamento: 'Chargement…', prec: 'Mois précédent', succ: 'Mois suivant', chiudi: 'Fermer', foto: 'Photo',
      tutteFoto: 'Toutes les photos ({n})',
      letti: { double_bed: ['lit double', 'lits doubles'], queen_bed: ['lit queen size', 'lits queen size'], king_bed: ['lit king size', 'lits king size'], single_bed: ['lit simple', 'lits simples'], twin_bed: ['lit simple', 'lits simples'], sofa_bed: ['canapé-lit', 'canapés-lits'], bunk_bed: ['lit superposé', 'lits superposés'], _: ['lit', 'lits'] }
    },
    de: {
      ospite: 'Gast', ospiti: 'Gäste', camera: 'Schlafzimmer', camere: 'Schlafzimmer', bagno: 'Bad', bagni: 'Bäder',
      fino: 'bis zu {n} Gäste', scopri: 'Das Haus entdecken', diretta: 'Direkt buchen', richiesta: 'Auf Anfrage',
      tutte: 'Alle Unterkünfte', casa: 'Das Haus', dotazioni: 'Ausstattung', mostraTutte: 'Gesamte Ausstattung anzeigen ({n})',
      mostraMeno: 'Weniger anzeigen', daSapere: 'Gut zu wissen', checkin: 'Check-in ab {h} Uhr', checkout: 'Check-out bis {h} Uhr',
      animaliSi: 'Haustiere erlaubt', animaliNo: 'Keine Haustiere', cin: 'CIN', altre: 'Unsere weiteren Häuser',
      boxTitolo: 'Aufenthalt buchen', boxSotto: 'Endpreis und sichere Zahlung auf unserem Buchungsportal.',
      arrivo: 'Anreise', partenza: 'Abreise', scegli: 'Wählen', ospitiL: 'Gäste', cta: 'Preis prüfen und buchen',
      ctaHint: 'Ihre Daten sind auf der Buchungsseite bereits eingetragen.',
      occupato: 'Einige Nächte im gewählten Zeitraum sind belegt: bitte andere Daten wählen.',
      notte: 'Nacht', notti: 'Nächte', domande: 'Fragen? Schreiben Sie uns auf WhatsApp',
      calOcc: 'Belegt', calCanc: 'Daten löschen', calChiudi: 'Schließen', calPart: 'Jetzt die Abreise wählen', calArr: 'Anreise wählen',
      reqTitolo: 'Dieses Haus wird auf Anfrage gebucht', reqTesto: 'Wählen Sie Daten und Gäste und schreiben Sie uns: Wir antworten mit Verfügbarkeit und Preis.',
      reqWa: 'Auf WhatsApp anfragen', reqMail: 'Per E-Mail anfragen', reqMsg: 'Guten Tag, ich hätte gerne Informationen zu {casa}',
      reqDate: 'vom {a} bis {b}', barra: 'Verfügbarkeit prüfen', nonTrovata: 'Dieses Haus ist auf der Website nicht mehr verfügbar.',
      caricamento: 'Wird geladen…', prec: 'Vorheriger Monat', succ: 'Nächster Monat', chiudi: 'Schließen', foto: 'Foto',
      tutteFoto: 'Alle Fotos ({n})',
      letti: { double_bed: ['Doppelbett', 'Doppelbetten'], queen_bed: ['Queensize-Bett', 'Queensize-Betten'], king_bed: ['Kingsize-Bett', 'Kingsize-Betten'], single_bed: ['Einzelbett', 'Einzelbetten'], twin_bed: ['Einzelbett', 'Einzelbetten'], sofa_bed: ['Schlafsofa', 'Schlafsofas'], bunk_bed: ['Etagenbett', 'Etagenbetten'], _: ['Bett', 'Betten'] }
    }
  };

  // ─── utilità ────────────────────────────────────────────────────────────
  function esc(s) {
    return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function fmt(s, o) { return String(s).replace(/\{(\w+)\}/g, function (m, k) { return o[k] != null ? o[k] : m; }); }
  function t(lang) { return T[lang] || T.it; }
  function hash(o) {
    var s = JSON.stringify(o), h = 5381;
    for (var i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) | 0;
    return (h >>> 0).toString(36);
  }
  function plur(n, uno, tanti) { return n + ' ' + (n === 1 ? uno : tanti); }
  function nome(c, lang) { return (c.nome && (c.nome[lang] || c.nome.it)) || c.slug; }
  function nomeH(c, lang) { return esc(nome(c, lang)).replace(/ (·|-) /g, '\u00a0$1 '); } // niente righe che iniziano con il punto
  function descr(c, lang) { return (c.descr && (c.descr[lang] || c.descr.it)) || ''; }
  function url(c, lang) { return BASE[lang] + c.slug + '/'; }
  function breve(testo, max) {
    var s = String(testo || '').split('\n')[0];
    var fine = s.search(/[.!?](\s|$)/);
    if (fine > 40 && fine < max) return s.slice(0, fine + 1);
    if (s.length <= max) return s;
    s = s.slice(0, max);
    return s.slice(0, s.lastIndexOf(' ')).replace(/[,;:\s]+$/, '') + '…';
  }
  function pad(n) { return n < 10 ? '0' + n : '' + n; }
  function iso(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function parse(s) { var p = s.split('-'); return new Date(+p[0], +p[1] - 1, +p[2], 12); }
  function addDays(s, n) { var d = parse(s); d.setDate(d.getDate() + n); return iso(d); }

  // ─── menu «Destinazione» della ricerca ─────────────────────────────────
  // Le città sono quelle delle case che il sito mostra: se su Kross cambia una casa,
  // il menu cambia da solo. Il valore è la città come la scrive Kross, perché il
  // Booking Engine filtra su quella (parametro `city` della ricerca, vedi site.js).
  function citta(list) {
    var visto = {}, out = [];
    list.forEach(function (c) {
      var x = String(c.citta || '').trim();
      if (x && !visto[x.toLowerCase()]) { visto[x.toLowerCase()] = 1; out.push(x); }
    });
    return out.sort(function (a, b) { return a.localeCompare(b, 'it'); });
  }
  function opzioniCitta(list) {
    return citta(list).map(function (x) { return '<option value="' + esc(x) + '">' + esc(x) + '</option>'; }).join('');
  }
  /** Rifà le voci del menu tenendo la prima («Tutte le destinazioni») e, se c'è ancora, la scelta fatta. */
  function aggiornaMenuCitta(sel, list) {
    var tutte = sel.options[0], scelta = sel.value, opts = opzioniCitta(list);
    var ora = [].slice.call(sel.options, 1).map(function (o) { return o.outerHTML; }).join('');
    if (ora === opts) return;
    sel.innerHTML = '';
    sel.appendChild(tutte);
    sel.insertAdjacentHTML('beforeend', opts);
    sel.value = citta(list).indexOf(scelta) >= 0 ? scelta : '';
  }

  /** Link alla casa sul Booking Engine, con date e ospiti se ci sono. */
  function beUrl(c, lang, sel) {
    var q = ['lang=' + BE_LANG[lang]];
    if (sel && sel.from && sel.to && sel.to > sel.from) q.push('from=' + sel.from, 'to=' + sel.to);
    if (sel && sel.guests) q.push('guests=' + sel.guests);
    return BE + '/details/room/id/' + c.id + '?' + q.join('&');
  }

  function fatti(c, lang) {
    var L = t(lang), out = [];
    if (c.ospiti) out.push(plur(c.ospiti, L.ospite, L.ospiti));
    if (c.camere) out.push(plur(c.camere, L.camera, L.camere));
    if (c.bagni) out.push(plur(c.bagni, L.bagno, L.bagni));
    return out;
  }

  // ─── schede ─────────────────────────────────────────────────────────────
  function card(c, lang, anim) {
    var L = t(lang);
    var testo = breve(descr(c, lang), 130);
    var sotto = c.ospiti ? fmt(L.fino, { n: c.ospiti }) : '';
    return '<a class="card rv' + (anim ? ' in' : '') + '" href="' + url(c, lang) + '">' +
      '<div class="im"><img src="' + esc(c.foto[0]) + '" alt="' + esc(nome(c, lang)) + '" loading="lazy" decoding="async">' +
      '<span class="tag' + (c.richiesta ? ' r' : '') + '">' + (c.richiesta ? L.richiesta : L.diretta) + '</span></div>' +
      '<div class="bd"><span class="k">' + esc(c.citta) + '</span><h3>' + nomeH(c, lang) + '</h3>' +
      (testo ? '<p>' + esc(testo) + '</p>' : '<p></p>') +
      '<div class="cf"><span>' + esc(sotto) + '</span><b>' + L.scopri + ' →</b></div></div></a>';
  }

  function grid(list, lang, anim) {
    return list.map(function (c) { return card(c, lang, anim); }).join('');
  }

  // ─── pagina Strutture: una fascia per casa, con testo diverso da quello della home ──
  function assoluta(u) { return u && u.charAt(0) === '/' ? 'https://living-stays.com' + u : u; }
  var EXTRA = { 'villa-anna': ['/img/p/villa-3.webp', '/img/r/villa-9.webp'], 'kleos-deluxe-suite': ['/img/p/kleos-4.webp', '/img/p/kleos-5.webp'] };
  function seconda(testo) { // salta la prima frase, già usata in home
    var s = String(testo || '').replace(/\s+/g, ' '), i = s.search(/[.!?] /);
    if (i < 0 || i > s.length - 60) return s;
    s = s.slice(i + 2); var out = '', m, re = /[^.!?]+[.!?]+/g;
    while ((m = re.exec(s))) { if (out && (out + m[0]).length > 270) break; out += m[0]; }
    return (out || s).trim();
  }
  function fascia(c, lang, anim) {
    var L = t(lang), nm = esc(nome(c, lang)), u = url(c, lang);
    var ft = c.foto.slice(0, 3); if (ft.length < 3) ft = ft.concat((EXTRA[c.slug] || []).slice(0, 3 - ft.length));
    var fx = fatti(c, lang); if (c.mq) fx.push(c.mq + ' m²');
    var no = (c.servizi || []).map(function (s) { return s.n[lang] || s.n.it; }); // «Piscina» sparisce se c'è già «Piscina privata»
    var se = no.filter(function (x, i) { return !no.some(function (y, j) { return j !== i && y.length > x.length && y.toLowerCase().indexOf(x.toLowerCase() + ' ') === 0; }) && no.indexOf(x) === i; }).slice(0, 5).map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('');
    return '<article class="fas rv' + (anim ? ' in' : '') + '"><a class="fas-f n' + ft.length + '" href="' + u + '" tabindex="-1" aria-hidden="true">' +
      ft.map(function (f) { return '<span><img src="' + esc(f) + '" alt="" loading="lazy" decoding="async"></span>'; }).join('') +
      '<img class="fas-l" src="/img/luogo-' + esc(c.slug) + '.svg" alt="" width="200" height="200" onerror="this.remove()"></a>' +
      '<div class="fas-t"><span class="k">' + esc(c.citta) + '</span><h2><a href="' + u + '">' + nomeH(c, lang) + '</a></h2>' +
      '<div class="facts">' + fx.map(function (f) { return '<span>' + esc(f) + '</span>'; }).join('') + '</div>' +
      '<p>' + esc(seconda(descr(c, lang))) + '</p>' + (se ? '<ul>' + se + '</ul>' : '') +
      '<div class="row"><a class="btn" href="' + u + '">' + L.scopri + ' <span aria-hidden="true">→</span></a>' +
      (c.richiesta ? '' : '<a class="btn o" href="' + esc(beUrl(c, lang)) + '">' + L.barra + '</a>') + '</div></div></article>';
  }
  function lista(list, lang, anim) { return list.map(function (c) { return fascia(c, lang, anim); }).join(''); }

  // ─── pagina della casa ──────────────────────────────────────────────────
  function galleria(c, lang) {
    var n = c.foto.length, k = Math.min(n, 5), L = t(lang);
    var nm = esc(nome(c, lang));
    return '<div class="cg n' + k + '">' + c.foto.map(function (f, i) {
      return '<button type="button" aria-label="' + L.foto + ' ' + (i + 1) + '"' + (i >= 5 ? ' hidden' : '') + '>' +
        '<img src="' + esc(f) + '" alt="' + nm + (i ? ' — ' + (i + 1) : '') + '"' + (i ? ' loading="lazy"' : ' fetchpriority="high"') + ' decoding="async">' +
        (i === 4 && n > 5 ? '<span class="cg-more">' + fmt(L.tutteFoto, { n: n }) + '</span>' : '') + '</button>';
    }).join('') + '</div>';
  }

  function lettiTesto(c, lang) {
    var L = t(lang).letti;
    return (c.letti || []).map(function (b) { var w = L[b.tipo] || L._; return b.n + ' ' + (b.n === 1 ? w[0] : w[1]); }).join(' · ');
  }

  function box(c, lang) {
    var L = t(lang), opts = '', max = c.ospiti || 8, def = Math.min(2, max);
    for (var i = 1; i <= max; i++) opts += '<option value="' + i + '"' + (i === def ? ' selected' : '') + '>' + plur(i, L.ospite, L.ospiti) + '</option>';
    var msg = encodeURIComponent(fmt(L.reqMsg, { casa: nome(c, lang) }));
    var cta = c.richiesta
      ? '<a class="btn cs-cta" data-cta href="https://wa.me/' + WA + '?text=' + msg + '">' + L.reqWa + ' <span aria-hidden="true">→</span></a>' +
        '<a class="btn o cs-cta2" data-mail href="mailto:' + MAIL + '?subject=' + encodeURIComponent(nome(c, lang)) + '&amp;body=' + msg + '">' + L.reqMail + '</a>'
      : '<a class="btn cs-cta" data-cta href="' + esc(beUrl(c, lang, { guests: def })) + '">' + L.cta + ' <span aria-hidden="true">→</span></a>' +
        '<p class="cs-hint">' + L.ctaHint + '</p>';
    return '<div class="cs-box" id="prenota" data-box data-id="' + c.id + '" data-lang="' + lang + '"' + (c.richiesta ? ' data-req' : '') + '>' +
      '<p class="cs-bt">' + (c.richiesta ? L.reqTitolo : L.boxTitolo) + '</p>' +
      '<p class="cs-bs">' + (c.richiesta ? L.reqTesto : L.boxSotto) + '</p>' +
      '<div class="cs-pick"><div class="cs-dates">' +
      '<button type="button" data-k="from"><small>' + L.arrivo + '</small><b>' + L.scegli + '</b></button>' +
      '<button type="button" data-k="to"><small>' + L.partenza + '</small><b>' + L.scegli + '</b></button></div>' +
      '<div class="cs-cal" hidden></div>' +
      '<label class="cs-g"><small>' + L.ospitiL + '</small><select name="guests">' + opts + '</select></label></div>' +
      '<p class="cs-n" hidden></p><p class="cs-warn" hidden>' + L.occupato + '</p>' + cta +
      (c.richiesta ? '' : '<a class="cs-wa" href="https://wa.me/' + WA + '?text=' + msg + '">' + L.domande + '</a>') +
      '</div>';
  }

  function dettaglio(c, list, lang, anim) {
    var L = t(lang), nm = esc(nome(c, lang));
    var paragrafi = descr(c, lang).split(/\n+/).filter(Boolean).map(function (p) { return '<p>' + esc(p) + '</p>'; }).join('');
    var serv = (c.servizi || []).map(function (s, i) {
      return '<li' + (i >= MAX_DOTAZIONI ? ' hidden' : '') + '>' + esc(s.n[lang] || s.n.it) + '</li>';
    }).join('');
    var info = [];
    var lt = lettiTesto(c, lang);
    if (lt) info.push(lt);
    if (c.checkin) info.push(fmt(L.checkin, { h: c.checkin }));
    if (c.checkout) info.push(fmt(L.checkout, { h: c.checkout }));
    info.push(c.animali ? L.animaliSi : L.animaliNo);
    if (c.cin) info.push(L.cin + ' ' + esc(c.cin));
    var fx = fatti(c, lang);
    if (c.mq) fx.push(c.mq + ' m²');
    var altre = list.filter(function (x) { return x.id !== c.id; });
    var a = anim ? ' in' : '';
    return '<div data-casa="' + esc(c.slug) + '" data-v="' + hash(c) + '">' +
      '<section class="cs-top"><div class="w"><a class="cs-back" href="' + BASE[lang] + '">← ' + L.tutte + '</a>' + galleria(c, lang) + '</div></section>' +
      '<section class="cs-body"><div class="w cs-grid"><div class="cs-main rv' + a + '">' +
      '<span class="eb">' + esc(c.citta) + '</span><h1>' + nm + '</h1>' +
      '<div class="facts">' + fx.map(function (f) { return '<span>' + esc(f) + '</span>'; }).join('') + '</div>' +
      (paragrafi ? '<h2 class="cs-h">' + L.casa + '</h2><div class="cs-descr">' + paragrafi + '</div>' : '') +
      (serv ? '<h2 class="cs-h">' + L.dotazioni + '</h2><ul class="hl cs-serv">' + serv + '</ul>' +
        (c.servizi.length > MAX_DOTAZIONI ? '<button type="button" class="cs-more" data-more="' + esc(fmt(L.mostraTutte, { n: c.servizi.length })) + '" data-less="' + esc(L.mostraMeno) + '">' + fmt(L.mostraTutte, { n: c.servizi.length }) + '</button>' : '') : '') +
      '<h2 class="cs-h">' + L.daSapere + '</h2><ul class="cs-info">' + info.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul>' +
      '</div><aside class="cs-side">' + box(c, lang) + '</aside></div></section>' +
      (altre.length ? '<section class="sec alt cs-altre"><div class="w"><div class="c"><span class="eb">' + L.tutte + '</span><h2 class="st">' + L.altre + '</h2></div><div class="grid">' + grid(altre, lang, anim) + '</div></div></section>' : '') +
      '<div class="cs-bar"><div><b>' + nm + '</b><small>' + esc(c.citta) + '</small></div><a class="btn" href="#prenota">' + L.barra + '</a></div>' +
      '<div class="cs-lb" role="dialog" aria-modal="true" aria-label="' + L.foto + '"><button class="x" aria-label="' + L.chiudi + '">×</button><button class="p" aria-label="‹">‹</button><img alt=""><button class="n" aria-label="›">›</button></div>' +
      '</div>';
  }

  function nonTrovata(lang) {
    var L = t(lang);
    return '<section class="ph cs-none"><div class="w"><p class="lede">' + L.nonTrovata + '</p><p><a class="btn" href="' + BASE[lang] + '">' + L.tutte + ' →</a></p></div></section>';
  }

  // ─── testi per la testata della pagina (usati da tools/kross/genera.js) ──
  var TIPO = { it: 'Casa vacanza', en: 'Holiday rental', es: 'Alquiler vacacional', fr: 'Location de vacances', de: 'Ferienunterkunft' };
  var A = { it: 'a', en: 'in', es: 'en', fr: 'à', de: 'in' };
  function meta(c, lang) {
    var d = breve(descr(c, lang).replace(/\n/g, ' '), 155), n = nome(c, lang), tipo = TIPO[lang] || TIPO.it;
    // La città entra nel titolo una volta sola: se il nome la contiene già non si ripete.
    var titolo = (c.citta && n.indexOf(c.citta) < 0) ? n + ' — ' + tipo + ' ' + (A[lang] || 'a') + ' ' + c.citta : n + ' — ' + tipo;
    return { titolo: titolo + ' | Living Stays', descrizione: d || n, immagine: assoluta(c.foto[0]) };
  }

  // ─── dati strutturati schema.org per Google (usati da tools/kross/genera.js) ──
  function schema(c, lang, origin) {
    var o = {
      '@context': 'https://schema.org', '@type': 'Accommodation',
      name: nome(c, lang), url: origin + url(c, lang),
      description: breve(descr(c, lang).replace(/\n/g, ' '), 300),
      image: (c.foto || []).slice(0, 8).map(assoluta),
      address: { '@type': 'PostalAddress', addressLocality: c.citta, addressRegion: 'Sicilia', addressCountry: 'IT' },
      provider: { '@type': 'Organization', '@id': origin + '/#org', name: 'Living Stays', url: origin + '/' }
    };
    if (c.ospiti) o.occupancy = { '@type': 'QuantitativeValue', maxValue: c.ospiti };
    if (c.camere) o.numberOfBedrooms = c.camere;
    if (c.bagni) o.numberOfBathroomsTotal = c.bagni;
    if (c.mq) o.floorSize = { '@type': 'QuantitativeValue', value: c.mq, unitCode: 'MTK' };
    if (typeof c.animali === 'boolean') o.petsAllowed = c.animali;
    if (c.cin) o.identifier = { '@type': 'PropertyValue', name: 'CIN', value: c.cin };
    var s = (c.servizi || []).map(function (x) { return { '@type': 'LocationFeatureSpecification', name: (x.n && (x.n[lang] || x.n.it)) || x.c, value: true }; });
    if (s.length) o.amenityFeature = s;
    return '<script type="application/ld+json">' + JSON.stringify(o).replace(/</g, '\\u003c') + '</script>';
  }

  // ─── browser ────────────────────────────────────────────────────────────
  function avvia() {
    if (typeof document === 'undefined') return;
    var d = document, lang = (d.documentElement.lang || 'it').slice(0, 2);
    if (!T[lang]) lang = 'it';
    var griglie = [].slice.call(d.querySelectorAll('[data-case-grid]'));
    var menuCitta = [].slice.call(d.querySelectorAll('form[data-be] select[name="city"]'));
    var casa = d.querySelector('[data-casa]');
    var guscio = d.querySelector('[data-casa-shell]');
    if (casa) attiva(casa, lang);
    if (!griglie.length && !menuCitta.length && !casa && !guscio) return;

    fetch('/api/case', { headers: { Accept: 'application/json' } })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (j) {
        if (!j || j.ok !== true || !Array.isArray(j.case)) {
          if (guscio) guscio.innerHTML = nonTrovata(lang);
          return;
        }
        var list = j.case, v = hash(list);
        menuCitta.forEach(function (s) { aggiornaMenuCitta(s, list); });
        griglie.forEach(function (g) {
          if (g.getAttribute('data-v') === v) return;
          g.innerHTML = (g.hasAttribute('data-lista') ? lista : grid)(list, lang, true);
          g.setAttribute('data-v', v);
        });
        var slug = casa ? casa.getAttribute('data-casa') : decodeURIComponent((location.pathname.split('/').filter(Boolean).pop() || ''));
        var target = casa || guscio;
        if (!target) return;
        var c = list.filter(function (x) { return x.slug === slug; })[0];
        if (!c) { target.outerHTML = '<div data-casa-none>' + nonTrovata(lang) + '</div>'; return; }
        if (casa && casa.getAttribute('data-v') === hash(c)) return;
        var tmp = d.createElement('div');
        tmp.innerHTML = dettaglio(c, list, lang, true);
        var nuovo = tmp.firstChild;
        target.parentNode.replaceChild(nuovo, target);
        if (guscio) { d.title = meta(c, lang).titolo; }
        attiva(nuovo, lang);
      })
      .catch(function () { if (guscio) guscio.innerHTML = nonTrovata(lang); });
  }

  function attiva(root, lang) {
    var more = root.querySelector('.cs-more');
    if (more) more.onclick = function () {
      var open = more.getAttribute('aria-expanded') === 'true';
      [].forEach.call(root.querySelectorAll('.cs-serv li'), function (li, i) { if (i >= MAX_DOTAZIONI) li.hidden = open; });
      more.setAttribute('aria-expanded', open ? 'false' : 'true');
      more.textContent = open ? more.getAttribute('data-more') : more.getAttribute('data-less');
    };
    lightbox(root);
    var b = root.querySelector('[data-box]');
    if (b) prenotazione(b, lang, root);
  }

  function lightbox(root) {
    var lb = root.querySelector('.cs-lb');
    if (!lb) return;
    var im = lb.querySelector('img'), bs = [].slice.call(root.querySelectorAll('.cg button')), i = 0;
    var set = bs.map(function (x) { return x.querySelector('img').getAttribute('src'); });
    function show() { im.src = set[i]; }
    function close() { lb.classList.remove('on'); document.removeEventListener('keydown', key); }
    function key(e) {
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowLeft') { i = (i - 1 + set.length) % set.length; show(); }
      if (e.key === 'ArrowRight') { i = (i + 1) % set.length; show(); }
    }
    bs.forEach(function (b, k) {
      b.onclick = function () { i = k; show(); lb.classList.add('on'); document.addEventListener('keydown', key); };
    });
    // «Tutte le foto»: dalla quinta si apre la galleria completa.
    lb.querySelector('.x').onclick = close;
    lb.querySelector('.p').onclick = function () { i = (i - 1 + set.length) % set.length; show(); };
    lb.querySelector('.n').onclick = function () { i = (i + 1) % set.length; show(); };
    lb.onclick = function (e) { if (e.target === lb) close(); };
  }

  function prenotazione(box, lang, root) {
    var L = t(lang), id = +box.getAttribute('data-id'), req = box.hasAttribute('data-req');
    var nm = (root.querySelector('h1') || {}).textContent || '';
    var bFrom = box.querySelector('[data-k="from"]'), bTo = box.querySelector('[data-k="to"]');
    var cal = box.querySelector('.cs-cal'), sel = box.querySelector('select');
    var warn = box.querySelector('.cs-warn'), notti = box.querySelector('.cs-n');
    var cta = box.querySelector('[data-cta]'), mail = box.querySelector('[data-mail]');
    var oggi = iso(new Date());
    var st = { from: '', to: '', step: 'from', mese: oggi.slice(0, 7) };
    var occ = {}, caricati = {}, ignoto = false;
    var fmtData = new Intl.DateTimeFormat(lang, { day: 'numeric', month: 'short' });
    var fmtMese = new Intl.DateTimeFormat(lang, { month: 'long', year: 'numeric' });
    var fmtLungo = new Intl.DateTimeFormat(lang, { day: 'numeric', month: 'long', year: 'numeric' });

    function carica(mese) {
      if (caricati[mese] || ignoto) return;
      caricati[mese] = 'in corso';
      fetch('/api/calendario?casa=' + id + '&mese=' + mese)
        .then(function (r) { return r.ok ? r.json() : null; })
        .then(function (j) {
          if (!j || j.ok !== true || !j.noto) { ignoto = true; return; }
          j.occupate.forEach(function (x) { occ[x] = 1; });
          caricati[mese] = 1;
          var p = mese.split('-'), dopo = new Date(+p[0], +p[1], 1, 12);
          caricati[iso(dopo).slice(0, 7)] = 1;
          disegna(); aggiorna();
        })
        .catch(function () { ignoto = true; });
    }

    // Prima notte occupata dopo l'arrivo: la partenza non può andare oltre.
    function limite(from) {
      for (var i = 0; i < 400; i++) { var x = addDays(from, i); if (occ[x]) return x; }
      return null;
    }

    function disegna() {
      if (cal.hidden) return;
      var p = st.mese.split('-'), primo = new Date(+p[0], +p[1] - 1, 1, 12);
      var giorni = new Date(+p[0], +p[1], 0).getDate();
      var vuoti = (primo.getDay() + 6) % 7;
      var lim = st.step === 'to' && st.from ? limite(addDays(st.from, 1)) : null;
      var h = '<div class="cs-cal-h"><button type="button" data-m="-1" aria-label="' + L.prec + '"' + (st.mese <= oggi.slice(0, 7) ? ' disabled' : '') + '>‹</button>' +
        '<b>' + fmtMese.format(primo) + '</b><button type="button" data-m="1" aria-label="' + L.succ + '">›</button></div>' +
        '<p class="cs-cal-s">' + (st.step === 'to' ? L.calPart : L.calArr) + '</p><div class="cs-cal-g">';
      var lun = new Date(2024, 0, 1, 12);
      for (var w = 0; w < 7; w++) { h += '<i>' + new Intl.DateTimeFormat(lang, { weekday: 'narrow' }).format(new Date(lun.getTime() + w * 864e5)) + '</i>'; }
      for (var v = 0; v < vuoti; v++) h += '<span></span>';
      for (var g = 1; g <= giorni; g++) {
        var x = st.mese + '-' + pad(g), cls = [], off = false;
        if (x < oggi) off = true;
        if (st.step === 'from' && occ[x]) { off = true; cls.push('occ'); }
        if (st.step === 'to') {
          if (st.from && x <= st.from) off = true;
          if (lim && x > lim) off = true;
          if (occ[x] && x !== lim) cls.push('occ');
        }
        if (x === st.from || x === st.to) cls.push('on');
        if (st.from && st.to && x > st.from && x < st.to) cls.push('in');
        h += '<button type="button" data-d="' + x + '"' + (off ? ' disabled' : '') + (cls.length ? ' class="' + cls.join(' ') + '"' : '') + (occ[x] ? ' title="' + L.calOcc + '"' : '') + '>' + g + '</button>';
      }
      h += '</div><div class="cs-cal-f"><span><i class="occ"></i>' + L.calOcc + '</span><button type="button" data-clear>' + L.calCanc + '</button><button type="button" data-close>' + L.calChiudi + '</button></div>';
      cal.innerHTML = h;
      carica(st.mese);
    }

    function apri(step) {
      st.step = step === 'to' && st.from ? 'to' : 'from';
      if (st.step === 'to' && st.from) st.mese = st.from.slice(0, 7);
      else if (st.from) st.mese = st.from.slice(0, 7);
      cal.hidden = false;
      bFrom.classList.toggle('on', st.step === 'from');
      bTo.classList.toggle('on', st.step === 'to');
      disegna();
    }
    function chiudi() { cal.hidden = true; bFrom.classList.remove('on'); bTo.classList.remove('on'); }

    function aggiorna() {
      bFrom.querySelector('b').textContent = st.from ? fmtData.format(parse(st.from)) : L.scegli;
      bTo.querySelector('b').textContent = st.to ? fmtData.format(parse(st.to)) : L.scegli;
      var ok = st.from && st.to && st.to > st.from;
      var n = ok ? Math.round((parse(st.to) - parse(st.from)) / 864e5) : 0;
      notti.hidden = !ok;
      if (ok) notti.textContent = fmtLungo.format(parse(st.from)) + ' → ' + fmtLungo.format(parse(st.to)) + ' · ' + plur(n, L.notte, L.notti);
      var bloccata = false;
      if (ok && !ignoto) for (var i = 0; i < n; i++) if (occ[addDays(st.from, i)]) { bloccata = true; break; }
      warn.hidden = !bloccata;
      var g = +sel.value;
      if (req) {
        var testo = fmt(L.reqMsg, { casa: nm }) + (ok ? ' ' + fmt(L.reqDate, { a: fmtLungo.format(parse(st.from)), b: fmtLungo.format(parse(st.to)) }) : '') + ', ' + plur(g, L.ospite, L.ospiti) + '.';
        cta.href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(testo);
        if (mail) mail.href = 'mailto:' + MAIL + '?subject=' + encodeURIComponent(nm) + '&body=' + encodeURIComponent(testo);
      } else {
        cta.href = beUrl({ id: id }, lang, { from: ok ? st.from : '', to: ok ? st.to : '', guests: g });
      }
    }

    bFrom.onclick = function () { cal.hidden || st.step !== 'from' ? apri('from') : chiudi(); };
    bTo.onclick = function () { cal.hidden || st.step !== 'to' ? apri('to') : chiudi(); };
    sel.onchange = aggiorna;
    cal.onclick = function (e) {
      var el = e.target.closest('button');
      if (!el || el.disabled) return;
      if (el.hasAttribute('data-m')) {
        var p = st.mese.split('-'), m = new Date(+p[0], +p[1] - 1 + (+el.getAttribute('data-m')), 1, 12);
        st.mese = iso(m).slice(0, 7); disegna(); return;
      }
      if (el.hasAttribute('data-clear')) { st.from = st.to = ''; st.step = 'from'; aggiorna(); apri('from'); return; }
      if (el.hasAttribute('data-close')) { chiudi(); return; }
      var x = el.getAttribute('data-d');
      if (!x) return;
      if (st.step === 'from') {
        st.from = x;
        if (st.to && st.to <= x) st.to = '';
        var lim = limite(addDays(x, 1));
        if (st.to && lim && st.to > lim) st.to = '';
        aggiorna(); apri('to');
      } else {
        st.to = x; aggiorna(); chiudi();
      }
    };
    aggiorna();
  }

  return {
    LANGS: LANGS, BASE: BASE, T: T,
    grid: grid, lista: lista, card: card, dettaglio: dettaglio, nonTrovata: nonTrovata, meta: meta, schema: schema, hash: hash, beUrl: beUrl, url: url, nome: nome,
    citta: citta, opzioniCitta: opzioniCitta,
    avvia: avvia
  };
});
