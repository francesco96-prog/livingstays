#!/usr/bin/env node
/*
 * Rigenera le pagine delle case dai dati di KrossBooking.
 *
 *   node tools/kross/genera.js                      usa l'ultima fotografia (tools/kross/case.json)
 *   node tools/kross/genera.js --da-sito <url>      prima scarica i dati aggiornati da <url>/api/case
 *                                                   (es. https://living-stays.com) e li salva
 *
 * Cosa scrive (in tutte e 5 le lingue):
 *  - la griglia delle case nella pagina Strutture e nella home (tra i segni <!--case:...-->);
 *  - le voci del menu «Destinazione» della ricerca (home e Strutture): le città delle case;
 *  - una pagina per ogni casa: /strutture/<casa>/, /en/stays/<casa>/ …;
 *  - la pagina «guscio» /strutture/casa/ per una casa nuova non ancora generata;
 *  - gli indirizzi delle case nella sitemap.
 *
 * Anche senza rigenerare, il sito si aggiorna da solo: il browser chiede /api/case e
 * ridisegna schede e pagine se su Kross è cambiato qualcosa. Rigenerare serve a Google
 * e a chi visita il sito senza JavaScript.
 */
'use strict';

const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..', '..');
const SITE = path.join(ROOT, 'site');
const SNAP = path.join(__dirname, 'case.json');
const ELENCO = path.join(__dirname, 'pagine-generate.json');
const ORIGIN = 'https://living-stays.com';
const R = require(path.join(SITE, 'case.js'));
const { BASE, LANGS, T } = R;
const HOME = { it: '/', en: '/en/', es: '/es/', fr: '/fr/', de: '/de/' };

// Foto di sfondo dell'apertura della pagina Strutture (dietro titolo, testo e ricerca, come in home).
// Sul telefono un ritaglio verticale centrato sull'Etna (strutture-m.webp), sul computer la foto intera.
const FOTO_PH = '<div class="cs-ph-m" aria-hidden="true"><picture><source media="(max-width:700px)" srcset="/img/strutture-m.webp"><img src="/img/strutture.webp" alt="" fetchpriority="high" decoding="async"></picture></div>';

function read(p) { return fs.readFileSync(p, 'utf8'); }
function write(p, s) { fs.mkdirSync(path.dirname(p), { recursive: true }); fs.writeFileSync(p, s); }
function pageFile(urlPath) { return path.join(SITE, urlPath, 'index.html'); }
function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }

/** Sostituisce il blocco tra <!--case:nome--> e <!--/case:nome-->; lancia se non c'è. */
function swapBlock(html, name, inner) {
  const a = `<!--case:${name}-->`, b = `<!--/case:${name}-->`;
  const i = html.indexOf(a), j = html.indexOf(b);
  if (i < 0 || j < i) throw new Error(`segno ${a} mancante`);
  return html.slice(0, i + a.length) + inner + html.slice(j);
}

async function loadData() {
  const k = process.argv.indexOf('--da-sito');
  if (k > 0) {
    const origin = String(process.argv[k + 1] || '').replace(/\/+$/, '');
    if (!/^https?:\/\//.test(origin)) throw new Error('--da-sito vuole un indirizzo, es. https://living-stays.com');
    const res = await fetch(origin + '/api/case');
    const j = await res.json().catch(() => null);
    if (!j || j.ok !== true || !Array.isArray(j.case)) {
      throw new Error(`${origin}/api/case non ha dato le case (${(j && j.errore) || res.status}). Fotografia NON aggiornata.`);
    }
    write(SNAP, JSON.stringify({ aggiornato: j.aggiornato, case: j.case }, null, 1) + '\n');
    console.log(`Fotografia aggiornata da ${origin}: ${j.case.length} case.`);
    return j.case;
  }
  return JSON.parse(read(SNAP)).case;
}

// ─── menu «Destinazione» della ricerca ───────────────────────────────────
/** Tiene la prima voce («Tutte le destinazioni») e mette dopo le città delle case. */
function menuCitta(html, list, where) {
  const re = /(<select name="city">)(<option value="">[^<]*<\/option>)[\s\S]*?(<\/select>)/;
  if (!re.test(html)) throw new Error(`${where}: menu «Destinazione» non trovato`);
  return html.replace(re, (m, a, tutte, b) => a + tutte + R.opzioniCitta(list) + b);
}

// ─── pagina Strutture ────────────────────────────────────────────────────
function listing(lang, list) {
  const file = pageFile(BASE[lang]);
  let html = read(file);
  const main = html.indexOf('<main>');
  const phEnd = html.indexOf('</section>', main) + '</section>'.length;
  if (!html.includes('<!--case:lista-->')) {
    // Primo giro: tutto quello che segue l'intestazione della pagina diventa il blocco delle case.
    const end = html.indexOf('</main>');
    html = html.slice(0, phEnd) + '<!--case:lista--><!--/case:lista-->' + html.slice(end);
  }
  html = html.replace(/<div class="cs-ph-m"[\s\S]*?<\/div>/, FOTO_PH);
  if (!html.includes('class="ph cs-ph')) {
    const ph = html.indexOf('<section class="ph">', main);
    if (ph < 0 || ph > phEnd) throw new Error(`Strutture ${lang}: apertura della pagina non trovata`);
    html = html.slice(0, ph) + '<section class="ph cs-ph">' + FOTO_PH + html.slice(ph + '<section class="ph">'.length);
  }
  const v = R.hash(list);
  const inner =
    `<section class="cs-list"><div class="w"><div class="fass" data-case-grid data-lista data-v="${v}">${R.lista(list, lang)}</div></div></section>`;
  html = swapBlock(html, 'lista', inner);
  html = menuCitta(html, list, `Strutture ${lang}`);
  if (!html.includes('/case.js')) html = html.replace('<script src="/site.js" defer></script>', '<script src="/site.js" defer></script><script src="/case.js" defer></script>');
  write(file, html);
}

// ─── home: la griglia delle case ─────────────────────────────────────────
function home(lang, list) {
  const file = pageFile(HOME[lang]);
  let html = read(file);
  if (!html.includes('<!--case:home-->')) {
    const sec = html.indexOf('<section class="sec homes"');
    const g = html.indexOf('<div class="grid">', sec);
    const secEnd = html.indexOf('</section>', g);
    const gEnd = secEnd - '</div>'.length; // dopo la griglia si chiude solo il contenitore .w
    if (sec < 0 || g < 0 || html.slice(gEnd, secEnd) !== '</div>') throw new Error(`home ${lang}: griglia delle case non trovata`);
    html = html.slice(0, g) + '<!--case:home--><!--/case:home-->' + html.slice(gEnd);
  }
  html = swapBlock(html, 'home', `<div class="grid" data-case-grid data-v="${R.hash(list)}">${R.grid(list, lang)}</div>`);
  html = menuCitta(html, list, `home ${lang}`);
  if (!html.includes('/case.js')) html = html.replace('<script src="/site.js" defer></script>', '<script src="/site.js" defer></script><script src="/case.js" defer></script>');
  write(file, html);
}

// ─── pagine delle case ───────────────────────────────────────────────────
/** Testata e piè di pagina della pagina Strutture, con i dati della casa al posto di quelli della lista. */
function pageFromListing(lang, urls, title, description, image, mainHtml, extraHead) {
  let html = read(pageFile(BASE[lang]));
  const self = urls[lang];
  html = html.replace(/<title>[^<]*<\/title>/, `<title>${esc(title)}</title>`)
    .replace(/<meta name="description" content="[^"]*">/, `<meta name="description" content="${esc(description)}">`)
    .replace(/<meta property="og:title" content="[^"]*">/, `<meta property="og:title" content="${esc(title)}">`)
    .replace(/<meta property="og:description" content="[^"]*">/, `<meta property="og:description" content="${esc(description)}">`)
    .replace(/<meta property="og:image" content="[^"]*">/, `<meta property="og:image" content="${esc(image)}">`)
    .replace(/<link rel="canonical" href="[^"]*">/, `<link rel="canonical" href="${ORIGIN}${self}">`);
  for (const l of LANGS) {
    html = html
      .split(`hreflang="${l}" href="${ORIGIN}${BASE[l]}"`).join(`hreflang="${l}" href="${ORIGIN}${urls[l]}"`)
      .split(`<a href="${BASE[l]}" hreflang="${l}"`).join(`<a href="${urls[l]}" hreflang="${l}"`)
      .split(`<a href="${BASE[l]}" lang="${l}"`).join(`<a href="${urls[l]}" lang="${l}"`);
  }
  html = html.split(`hreflang="x-default" href="${ORIGIN}${BASE.it}"`).join(`hreflang="x-default" href="${ORIGIN}${urls.it}"`);
  if (extraHead) html = html.replace('</head>', extraHead + '</head>');
  const a = html.indexOf('<main>') + '<main>'.length, b = html.indexOf('</main>');
  html = html.slice(0, a) + mainHtml + html.slice(b);
  html = html.replace('<body>', '<body class="cs-page">');
  return html;
}

function detail(c, list) {
  const urls = {};
  for (const l of LANGS) urls[l] = R.url(c, l);
  for (const l of LANGS) {
    const m = R.meta(c, l);
    write(pageFile(urls[l]), pageFromListing(l, urls, m.titolo, m.descrizione, m.immagine, R.dettaglio(c, list, l), R.schema(c, l, ORIGIN)));
  }
  return Object.values(urls);
}

function shell(lang) {
  const urls = {};
  for (const l of LANGS) urls[l] = BASE[l] + 'casa/';
  const L = T[lang];
  const html = pageFromListing(lang, urls, `${L.tutte} | Living Stays`, L.tutte, `${ORIGIN}/img/strutture.webp`,
    `<div data-casa-shell><section class="ph"><div class="w"><p class="lede">${L.caricamento}</p></div></section></div>`,
    '<meta name="robots" content="noindex">');
  write(pageFile(urls[lang]), html);
}

// ─── sitemap ─────────────────────────────────────────────────────────────
function sitemap(detailUrls, oldUrls) {
  const file = path.join(SITE, 'sitemap.xml');
  let xml = read(file);
  for (const u of oldUrls) xml = xml.split(`<url><loc>${ORIGIN}${u}</loc></url>`).join('');
  const add = detailUrls.map((u) => `<url><loc>${ORIGIN}${u}</loc></url>`).join('');
  xml = xml.replace('</urlset>', add + '</urlset>');
  write(file, xml);
}

async function main() {
  const list = await loadData();
  if (!list.length) throw new Error('Nessuna casa nei dati: non riscrivo le pagine (controlla Kross e il collegamento).');
  const old = fs.existsSync(ELENCO) ? JSON.parse(read(ELENCO)) : [];

  for (const l of LANGS) { listing(l, list); home(l, list); shell(l); }
  const urls = [];
  for (const c of list) urls.push(...detail(c, list));

  // Pagine di case che non ci sono più: si cancellano solo quelle scritte da questo script.
  for (const u of old) {
    if (urls.includes(u)) continue;
    const dir = path.join(SITE, u);
    const ok = LANGS.some((l) => u.startsWith(BASE[l]) && u !== BASE[l] && !u.endsWith('/casa/'));
    if (ok && fs.existsSync(path.join(dir, 'index.html'))) { fs.rmSync(dir, { recursive: true }); console.log('Tolta:', u); }
  }
  sitemap(urls, old);
  write(ELENCO, JSON.stringify(urls, null, 1) + '\n');
  console.log(`Fatto: ${list.length} case × ${LANGS.length} lingue (${list.map((c) => c.slug).join(', ')}).`);
}

main().catch((e) => { console.error('ERRORE:', e.message); process.exit(1); });
