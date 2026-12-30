# Living Stays

Sito di Living Stays e Living Experiences (living-stays.com).

- `site/` — il sito statico (HTML, `s.css`, `site.js`, immagini in `site/img/`)
- Ogni modifica su `main` viene pubblicata automaticamente da Vercel.

Collegato a Vercel il 6 novembre 2026.

- `tools/pagine/` — Proprietari, Chi siamo, Contatti e le fasce comuni di Home e Strutture (voti, recensioni, Transfer/Domande): `python3 tools/pagine/genera.py`. Testi in `testi.py`. Dopo `tools/blog` va rilanciato.
- `tools/esperienze/percorso.py` — disegni animati dei percorsi (scena, tappe, quote, distanza da Catania); `recensioni.py` — recensioni vere con originale e traduzioni.
- `tools/blog/illustrazioni.py` — disegni animati degli articoli (`site/img/blog/`).
- `tools/blog/` — testi tradotti degli articoli (EN/DE/ES/FR) e script che genera le pagine del blog: `python3 tools/blog/build_blog_i18n.py site`

## Le case arrivano da KrossBooking

Le schede della pagina Strutture e della home e le pagine delle singole case
(`/strutture/<casa>/`, `/en/stays/<casa>/` …) si costruiscono dai dati di Kross:
nome sul Booking Engine, foto, descrizione per lingua, dotazioni, ospiti, camere, bagni,
letti, orari, animali, CIN. **Per cambiarli si cambiano su Kross, non nel codice.**

- **Quali case compaiono:** quelle pubblicate sul Booking Engine (`iflivingstays.kross.travel`),
  spuntate in Kross → Utilità → Servizi Esterni e con almeno una foto. «Solo su richiesta»
  sul Booking Engine = sul sito la richiesta va su WhatsApp/email.
- **Prezzi e pagamento** non stanno sul sito: «Verifica prezzo e prenota» apre la casa sul
  Booking Engine con date e ospiti già inseriti.
- **Collegamento:** `api/case.js` (case) e `api/calendario.js` (notti occupate) chiedono a Kross
  attraverso il gateway Mattone. Servono due impostazioni del progetto Vercel, in Production e
  Preview: `MATTONE_GATEWAY_URL` e `KROSS_STUDENT_TOKEN` (è una password: mai nel codice).
  Le risposte restano in cache (30 minuti le case, 5 il calendario): Kross accetta poche
  richieste al minuto, non togliere la cache.
- **Aggiornamento:** il browser chiede `/api/case` e ridisegna schede e pagine se su Kross è
  cambiato qualcosa. Per riscrivere anche le pagine statiche (Google, nuove case con un indirizzo
  proprio): `node tools/kross/genera.js --da-sito https://living-stays.com`, poi ramo e PR.
  Senza `--da-sito` usa l'ultima fotografia (`tools/kross/case.json`).
- **Menu «Destinazione» della ricerca** (home e Strutture): le voci sono le città delle case che il
  sito mostra, scritte come su Kross (il Booking Engine filtra su quelle). Si aggiorna da solo nel
  browser con i dati vivi e si riscrive nelle pagine con `genera.js`: non si tocca a mano.
- Una casa nuova ancora senza pagina statica si apre lo stesso: l'indirizzo viene servito dalla
  pagina `…/casa/`, che la disegna dai dati vivi (vedi `rewrites` in `vercel.json`).
- `site/case.js` disegna schede, pagina della casa, calendario e riquadro di prenotazione,
  nelle 5 lingue; lo stile sta in fondo a `site/s.css` (blocco «case da Kross»).

## Esperienze (5 lingue)

Catalogo (`/esperienze/catalogo/`) e schede si generano da `tools/esperienze/dati.py` (testi da
Catania City Pass, senza prezzi) e `traduzioni.py` con `python3 tools/esperienze/genera.py`. Foto in `site/img/esp/`. Non modificare le pagine a mano.

## Domande frequenti (5 lingue)

Si generano con `python3 tools/faq/genera.py` (testi nello stesso file); lo script aggiunge anche il link nel piè di pagina.

## Transfer (5 lingue)

`python3 tools/transfer/genera.py`, da lanciare dopo `tools/faq/genera.py` (usa la pagina FAQ come base).

### Restyling: strumenti in più
- `tools/blog/arricchisci.py`: indice, barra di lettura, condivisione e filtri del blog (sempre per ultimo).
- `tools/pagine/video.py`: video della piattaforma in 5 lingue (dati d'esempio), in `site/video/`.
- Il logo completo del piè di pagina è `site/img/logo-negativo.webp`.
- Chi siamo e Contatti: testi in `tools/pagine/noi.py`, medaglioni in `medaglioni.py`, le tre scene animate in `scene.py` (`site/img/scena-*.svg`). In Contatti non c'è più il modulo: la conversazione (`site/site.js`) raccoglie gli stessi dati e prepara il messaggio per WhatsApp o email.
- Ordine completo: `node tools/kross/genera.js` (se cambiano le case) → `tools/blog/build_blog_i18n.py site` → `tools/esperienze/genera.py` → `tools/faq/genera.py` → `tools/transfer/genera.py` → `tools/pagine/genera.py` → `tools/blog/arricchisci.py` → `tools/pagine/home.py` (storie delle esperienze, prenotazione diretta, proprietari in Home) → (disegni larghi: `tools/pagine/scene_larghe.py`, solo se cambiano) → `tools/pagine/lava.py` (Etna in movimento in Esperienze e Catalogo) → `tools/pagine/piede.py` → `tools/pagine/adulta.py` (versione B: foto al posto dei disegni) → (versione C) `tools/pagine/home_c.py`, con `--prima` all’inizio per rimettere la Home normale → `tools/seo/dati.py`.
- `tools/pagine/disegni.py`: sera siciliana (Proprietari), testata del Blog, tondi dei luoghi (Strutture), Scala dei Turchi e tempio della mappa.
