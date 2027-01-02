// Collegamento a KrossBooking attraverso il gateway Mattone.
//
// 🔴 NON MODIFICARE senza sapere cosa si tocca: da qui arrivano le case del sito.
//
// Il sito NON parla direttamente con Kross: chiede al gateway Mattone
// (`POST <MATTONE_GATEWAY_URL>/api/booking/<azione>`, header `X-Student-Token`).
// Servono due impostazioni del progetto Vercel (mai nel codice, mai nel browser):
//
//   MATTONE_GATEWAY_URL   indirizzo del gateway (https://mcp.mattone.co)
//   KROSS_STUDENT_TOKEN   chiave del collegamento: è una password
//
// Kross accetta poche richieste al minuto: le risposte delle funzioni in /api
// restano in cache sulla rete di Vercel (vedi case.js e calendario.js).
// Non aggiungere chiamate e non togliere la cache.
//
// I file che iniziano con «_» dentro /api non diventano indirizzi del sito.

'use strict';

const TIMEOUT_MS = 25000;
const LANGS = ['it', 'en', 'es', 'fr', 'de'];

function config(env) {
  const e = env || process.env;
  const url = (e.MATTONE_GATEWAY_URL || '').trim().replace(/\/+$/, '');
  const token = (e.KROSS_STUDENT_TOKEN || '').trim();
  return url && token ? { url, token } : null;
}

class GatewayError extends Error {
  constructor(code, status, retryable) {
    super('Kross: ' + code + (status ? ' (HTTP ' + status + ')' : ''));
    this.code = code;
    this.status = status || null;
    this.retryable = !!retryable;
  }
}

/** Chiama il gateway e restituisce `data`. Un errore non diventa mai «nessuna casa». */
async function call(action, body, env) {
  const cfg = config(env);
  if (!cfg) throw new GatewayError('NON_CONFIGURATO', null, false);
  let res;
  try {
    res = await fetch(cfg.url + '/api/booking/' + action, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'X-Student-Token': cfg.token },
      body: JSON.stringify(body || {}),
      signal: AbortSignal.timeout(TIMEOUT_MS),
    });
  } catch (err) {
    throw new GatewayError(err && err.name === 'TimeoutError' ? 'TIMEOUT' : 'RETE', null, true);
  }
  let parsed = null;
  try { parsed = await res.json(); } catch (e) { parsed = null; }
  if (!parsed || typeof parsed !== 'object') throw new GatewayError('RISPOSTA_NON_VALIDA', res.status, res.status >= 500);
  if (parsed.ok !== true) {
    throw new GatewayError(typeof parsed.error_code === 'string' ? parsed.error_code : 'ERRORE', res.status, parsed.retryable === true);
  }
  if (parsed.data == null) throw new GatewayError('NESSUN_DATO', res.status, false);
  return parsed.data;
}

// ─── Pulizia dei dati di Kross ────────────────────────────────────────────

/** Toglie le emoji (sul sito i testi restano sobri) e gli spazi in più. */
function cleanText(v) {
  if (typeof v !== 'string') return '';
  return v
    .replace(/[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{2B00}-\u{2BFF}\u{FE0F}\u{200D}\u{20E3}]/gu, '')
    .replace(/<[^>]*>/g, ' ')
    .replace(/[ \t]+/g, ' ')
    .replace(/ *\n */g, '\n')
    .replace(/\n{3,}/g, '\n\n')
    .replace(/ ([,.;:!?])/g, '$1')
    .trim();
}

function slugify(s) {
  return String(s || '')
    .normalize('NFD').replace(/[̀-ͯ]/g, '')
    .toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
}

function perLang(obj, fallback) {
  const out = {};
  const src = obj && typeof obj === 'object' && !Array.isArray(obj) ? obj : {};
  for (const l of LANGS) out[l] = cleanText(src[l]);
  // Lingua mancante: inglese, poi italiano, poi il testo di riserva.
  for (const l of LANGS) if (!out[l]) out[l] = out.en || out.it || cleanText(fallback);
  return out;
}

function int(n) {
  const v = Number(n);
  return Number.isFinite(v) && v > 0 ? Math.round(v) : null;
}

function hhmm(v) {
  return typeof v === 'string' && /^\d{1,2}:\d{2}/.test(v) && v.slice(0, 5) !== '00:00' ? v.slice(0, 5) : null;
}

// Servizi di Kross che non sono dotazioni (posizione, voci negative, supplementi).
const SERVIZI_NASCOSTI = new Set([
  'downtown', 'town', 'churches', 'restaurants',
  'wheelchair_inaccessible', 'guests_furnish_own', 'extra_person_charge_for_rollaway_use',
  'long_term_stays_allowed', 'spare_electrical_outlet_available_at_desk', 'lamp',
]);
// Dotazioni che contano di più per l'ospite: vengono mostrate per prime.
const SERVIZI_PRIMA = [
  'pool', 'private_pool', 'swimming_pool', 'wireless_internet_connection', 'internet_access', 'air_conditioning',
  'air_conditioning_in_rooms', 'kitchen', 'full_kitchen', 'washer', 'free_parking', 'parking', 'paid_parking_on_premises',
  'balcony', 'garden', 'outdoor_veranda', 'bbq_area', 'fireplace', 'coffeetea_maker', 'dishwasher', 'tv', 'hairdryer',
];

function servizi(list) {
  if (!Array.isArray(list)) return [];
  const seen = new Set();
  const out = [];
  for (const a of list) {
    const code = String((a && a.cod_amenity) || '').toLowerCase();
    if (!code || seen.has(code) || SERVIZI_NASCOSTI.has(code) || /_not_avail|inaccessible/.test(code)) continue;
    seen.add(code);
    out.push({ c: code, n: perLang(a.name_amenity_translations, a.name_amenity) });
  }
  // «Accesso a internet» ripete «Internet wireless»: se c'è il wifi, si mostra solo quello.
  if (seen.has('wireless_internet_connection')) {
    const i = out.findIndex((x) => x.c === 'internet_access');
    if (i >= 0) out.splice(i, 1);
  }
  const rank = (c) => { const i = SERVIZI_PRIMA.indexOf(c); return i < 0 ? 999 : i; };
  return out.sort((x, y) => rank(x.c) - rank(y.c));
}

function letti(details) {
  if (!Array.isArray(details)) return [];
  const tot = {};
  for (const room of details) {
    const beds = room && room.beds;
    if (!beds || typeof beds !== 'object') continue;
    for (const [k, v] of Object.entries(beds)) { const n = int(v); if (n) tot[k] = (tot[k] || 0) + n; }
  }
  return Object.entries(tot).map(([tipo, n]) => ({ tipo, n }));
}

/*
 * Correzioni decise da Francesco, che vincono sui dati di Kross.
 * villa-anna: 6 ospiti finché la casa non è registrata per 8 (poi basta togliere «ospiti»);
 * la foto serale della facciata non va mostrata, al suo posto la piscina di giorno.
 */
const CORREZIONI = {
  'villa-anna': { ospiti: 6, foto: ['/img/r/villa-8.webp'] },
};

/**
 * Le case da mostrare: quelle pubblicate sul Booking Engine (non nascoste) e con
 * almeno una foto su Kross. Una casa senza foto resta fuori finché non la si carica.
 */
function normalizza(raw) {
  const list = Array.isArray(raw) ? raw : [];
  const out = [];
  for (const p of list) {
    if (!p || !int(p.id_room_type)) continue;
    const onBE = Array.isArray(p.be_enabled) ? p.be_enabled.length > 0 : !!p.be_enabled;
    if (!onBE || p.hide_be === true) continue;
    const foto = (Array.isArray(p.images) ? p.images : [])
      .slice()
      .sort((a, b) => (Number(a && a.order) || 0) - (Number(b && b.order) || 0))
      .map((i) => i && i.url)
      .filter((u) => typeof u === 'string' && /^https:\/\//.test(u));
    if (foto.length === 0) continue;
    const nomeInterno = cleanText(p.name_room_type);
    const slug = slugify(nomeInterno), fisso = CORREZIONI[slug] || {};
    out.push({
      id: int(p.id_room_type),
      slug,
      nome: perLang(p.be_name, nomeInterno),
      citta: cleanText(p.city),
      cin: cleanText(p.cin) || null,
      ospiti: fisso.ospiti || int(p.max_occupancy) || int(p.qt_guests),
      camere: int(p.number_of_bedrooms) || int(p.n_bedrooms),
      bagni: int(p.number_of_bathrooms),
      mq: int(p.size_sqm),
      letti: letti(p.bedroom_details),
      checkin: hhmm(p.check_in_from),
      checkout: hhmm(p.check_out_to),
      animali: p.pets_allowed === true,
      richiesta: p.be_only_request === true,
      foto: fisso.foto || foto,
      descr: perLang(p.be_description, p.descr_room_type),
      servizi: servizi(p.amenities),
    });
  }
  return out.sort((a, b) => a.id - b.id);
}

module.exports = { call, config, normalizza, cleanText, slugify, GatewayError, LANGS };
