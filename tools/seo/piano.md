# Piano SEO di Living Stays

Lavoro settimanale automatico (sessione programmata). Regole:

- **Niente va pubblicato senza l'ok di Francesco.** Ogni settimana si lavora su un ramo
  `seo/AAAA-MM-GG` e si apre una Pull Request verso `main`, con l'anteprima Vercel.
  Si unisce a `main` solo quando Francesco scrive "ok".
- Francesco (29/12/2026) non vuole la parola "co-hosting"/"co-host" sul sito: si scrive "host".
- Le immagini degli articoli sono illustrazioni animate a tema (`tools/blog/illustrazioni.py`), mai foto delle case:
  per un articolo nuovo si aggiunge un disegno, si rilancia lo script e si esporta anche il .webp.
- Non si toccano: il collegamento a
  KrossBooking (booking engine, `api/`, `site/case.js` per la parte dati), i dati legali.
- Nella descrizione Google della pagina Proprietari si usa "Property manager", non "co-host".
- Testi in italiano naturale e corretto, poi tradotti in EN, ES, FR, DE. Niente dati inventati:
  numeri, leggi e regole vanno verificati con una ricerca e citati nel testo con prudenza.
- Il blog si costruisce come spiegato nel README (`tools/blog/`).
- Dominio: https://living-stays.com

## Temi da fare (in ordine; si spunta quando la PR è unita)

### Per i proprietari
- [x] Gestione affitti brevi a Catania: come funziona e quanto costa un property manager
- [x] Tassa di soggiorno a Catania: come funziona per chi affitta a breve
- [ ] Alloggiati Web: guida pratica per chi affitta a breve
- [ ] Come aumentare le prenotazioni di una casa vacanza a Catania
- [ ] Gestire da soli o affidarsi a un property manager: pro e contro
- [ ] Affitti brevi ad Agrigento e alla Scala dei Turchi: cosa sapere
- Veneto: tolto dal sito su richiesta di Francesco (29/12/2026). Niente articoli o pagine sul Veneto finché non lo dice lui.

### Per gli ospiti
- [ ] Dove dormire a Catania: le zone migliori
- [ ] Scala dei Turchi: come visitarla e dove dormire
- [ ] Cosa vedere a Enna e Calascibetta
- [ ] Escursioni sull'Etna partendo da Catania
- [ ] Catania in 3 giorni: itinerario
- [ ] Gite in giornata da Catania: Taormina, Siracusa, Ortigia
- [ ] Villa con piscina privata nella Sicilia centrale: vacanza in famiglia o in gruppo

## Miglioramenti tecnici e di contenuto (uno a settimana, se c'è tempo)
- [x] Link interni: dagli articoli alle case e alla pagina Proprietari, e viceversa
- [ ] Testi alternativi (alt) delle immagini dove mancano
- [x] Breadcrumb e dati strutturati degli articoli (BlogPosting) completi
- [x] Domande frequenti (FAQ) nella pagina Proprietari, con dati strutturati FAQPage (`tools/pagine/valutazione.py`)
- [ ] Pagine Strutture ed Esperienze: un paragrafo di testo in più con le zone (Catania, Agrigento, Enna)

## Da segnalare a Francesco (cose che si fanno su KrossBooking o fuori dal sito)
- Villa Anna e Kleos hanno una sola foto sul Booking Engine: servono 10–15 foto per casa.
- Dotazioni di Kross con voci sbagliate (Naturisme, Bancomat, Musei, Romantico, Fotografia…).
- Profilo Google Business da creare, con link a living-stays.com.

## Registro
- 2026-12-15: titoli e descrizioni Google di 35 pagine in 5 lingue; dati strutturati
  (Organization/WebSite in home, Accommodation nelle case); dominio living-stays.com e
  Search Console con sitemap.
- 2026-12-21 (pubblicato il 29/12 insieme al lavoro del 28/12): articolo «Gestione affitti brevi a Catania: come
  funziona e quanto costa» in 5 lingue; link interni tra i 5 articoli già online, le case e la pagina
  Proprietari (miglioramento «Link interni», da spuntare insieme al tema quando la PR è unita).
  Script del blog corretto: non cancella più email e WhatsApp dal piè di pagina, tiene i titoli Google
  degli elenchi e aggiorna da solo le schede degli articoli anche in italiano.
- 2026-12-28 (pubblicato il 29/12 con l'ok di Francesco, PR #5, contiene anche il lavoro del 21/12): articolo «Tassa di
  soggiorno a Catania: come funziona per chi affitta a breve» in 5 lingue (regolamento comunale n. 65/2025,
  3 € a notte per case vacanza dal 1° febbraio 2026, PayTourist, scadenze, sanzioni), con link da e verso gli
  altri articoli, la pagina Proprietari e Pantano House. Miglioramento «Breadcrumb e dati strutturati degli
  articoli»: tutti gli articoli in 5 lingue hanno BlogPosting + BreadcrumbList (da spuntare quando la PR è unita).
  Controllo immagini: le sole immagini con alt vuoto sono decorative (nascoste ai lettori di schermo), va bene così.
  Ramo del 21/12 riallineato a main (testi «host» e contatti nel piè di pagina).

## Blog: dopo ogni articolo nuovo
- Lanciare `python3 tools/blog/arricchisci.py` dopo `build_blog_i18n.py` e `tools/pagine/genera.py`: aggiunge indice, barra di lettura, invito a metà, condivisione e filtri. Si può rilanciare senza doppioni.
- Il primo paragrafo risponde subito alla domanda del titolo; a fine articolo 3-4 domande frequenti reali; almeno 2 link ad altri articoli.
- Niente scambi di link e niente articoli pubblicati in automatico senza controllo.
- Illustrazioni in `tools/blog/illustrazioni.py`; se se ne crea una nuova, aggiungerla anche a `TEMA` in `arricchisci.py`.
- Niente firma degli autori negli articoli (scelta di Francesco, 29/12/2026).
- Dopo ogni modifica alle pagine: `python3 tools/pagine/piede.py` (piè di pagina) e, per ultimo, `python3 tools/seo/dati.py` (dati strutturati).
- Mai calcolatori, stime o percentuali Living Stays che permettano al proprietario di farsi la valutazione da solo: ogni articolo per proprietari porta alla valutazione gratuita (`/proprietari/#form`).
