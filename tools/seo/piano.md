# Piano SEO di Living Stays

Lavoro settimanale automatico (sessione programmata). Regole:

- **Niente va pubblicato senza l'ok di Francesco.** Ogni settimana si lavora su un ramo
  `seo/AAAA-MM-GG` e si apre una Pull Request verso `main`, con l'anteprima Vercel.
  Si unisce a `main` solo quando Francesco scrive "ok".
- Non si toccano: la scritta "Co-hosting" nella pagina Proprietari, il collegamento a
  KrossBooking (booking engine, `api/`, `site/case.js` per la parte dati), i dati legali.
- Nella descrizione Google della pagina Proprietari si usa "Property manager", non "co-host".
- Testi in italiano naturale e corretto, poi tradotti in EN, ES, FR, DE. Niente dati inventati:
  numeri, leggi e regole vanno verificati con una ricerca e citati nel testo con prudenza.
- Il blog si costruisce come spiegato nel README (`tools/blog/`).
- Dominio: https://living-stays.com

## Temi da fare (in ordine; si spunta quando la PR è unita)

### Per i proprietari
- [ ] Gestione affitti brevi a Catania: come funziona e quanto costa un property manager
- [ ] Tassa di soggiorno a Catania: come funziona per chi affitta a breve
- [ ] Alloggiati Web: guida pratica per chi affitta a breve
- [ ] Come aumentare le prenotazioni di una casa vacanza a Catania
- [ ] Gestire da soli o affidarsi a un property manager: pro e contro
- [ ] Affitti brevi ad Agrigento e alla Scala dei Turchi: cosa sapere
- [ ] Affitti brevi a Verona e sul Lago di Garda (Veneto)

### Per gli ospiti
- [ ] Dove dormire a Catania: le zone migliori
- [ ] Scala dei Turchi: come visitarla e dove dormire
- [ ] Cosa vedere a Enna e Calascibetta
- [ ] Escursioni sull'Etna partendo da Catania
- [ ] Catania in 3 giorni: itinerario
- [ ] Gite in giornata da Catania: Taormina, Siracusa, Ortigia
- [ ] Villa con piscina privata nella Sicilia centrale: vacanza in famiglia o in gruppo

## Miglioramenti tecnici e di contenuto (uno a settimana, se c'è tempo)
- [ ] Link interni: dagli articoli alle case e alla pagina Proprietari, e viceversa
- [ ] Testi alternativi (alt) delle immagini dove mancano
- [ ] Breadcrumb e dati strutturati degli articoli (BlogPosting) completi
- [ ] Domande frequenti (FAQ) nella pagina Proprietari, con dati strutturati FAQPage
- [ ] Pagine Strutture ed Esperienze: un paragrafo di testo in più con le zone (Catania, Agrigento, Enna)

## Da segnalare a Francesco (cose che si fanno su KrossBooking o fuori dal sito)
- Villa Anna e Kleos hanno una sola foto sul Booking Engine: servono 10–15 foto per casa.
- Dotazioni di Kross con voci sbagliate (Naturisme, Bancomat, Musei, Romantico, Fotografia…).
- Profilo Google Business da creare, con link a living-stays.com.

## Registro
- 2026-12-15: titoli e descrizioni Google di 35 pagine in 5 lingue; dati strutturati
  (Organization/WebSite in home, Accommodation nelle case); dominio living-stays.com e
  Search Console con sitemap.
- 2026-12-21 (in attesa di ok, ramo `seo/2026-12-21`): articolo «Gestione affitti brevi a Catania: come
  funziona e quanto costa» in 5 lingue; link interni tra i 5 articoli già online, le case e la pagina
  Proprietari (miglioramento «Link interni», da spuntare insieme al tema quando la PR è unita).
  Script del blog corretto: non cancella più email e WhatsApp dal piè di pagina, tiene i titoli Google
  degli elenchi e aggiorna da solo le schede degli articoli anche in italiano.
