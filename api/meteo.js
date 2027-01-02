// GET /api/meteo — il tempo di adesso a Catania, da MET Norway (servizio meteo norvegese, dati liberi CC BY 4.0).
// La risposta resta 10 minuti sulla rete di Vercel: chi visita il sito non contatta mai il servizio esterno.
'use strict';

const URL_MET = (lat, lon, alt) => `https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=${lat}&lon=${lon}&altitude=${alt}`;
// Con /api/meteo?mappa=1 si hanno insieme i posti segnati sulle mappe del sito.
const LUOGHI = {
  catania: [37.5027, 15.0873, 7],
  etna: [37.7003, 14.9996, 1900],
  taormina: [37.8516, 15.2853, 200],
  calascibetta: [37.59, 14.272, 690],
  'porto-empedocle': [37.29, 13.527, 5],
};

async function adesso(luogo) {
  const r = await fetch(URL_MET(...LUOGHI[luogo]), { headers: { 'User-Agent': 'living-stays.com iflivingstays@gmail.com' }, signal: AbortSignal.timeout(6000) });
  if (!r.ok) throw new Error('meteo ' + r.status);
  const serie = (await r.json()).properties.timeseries;
  const ora = Date.now();
  const p = serie.reduce((a, b) => (Math.abs(new Date(b.time) - ora) < Math.abs(new Date(a.time) - ora) ? b : a));
  const s = (p.data.next_1_hours || p.data.next_6_hours).summary.symbol_code;
  return { t: Math.round(p.data.instant.details.air_temperature), s, ora: p.time };
}

module.exports = async function handler(req, res) {
  if (req.method !== 'GET' && req.method !== 'HEAD') {
    res.setHeader('Allow', 'GET');
    return res.status(405).json({ ok: false });
  }
  try {
    let corpo;
    if (req.query && req.query.mappa) {
      const nomi = Object.keys(LUOGHI);
      const esiti = await Promise.allSettled(nomi.map(adesso));
      const luoghi = {};
      esiti.forEach((x, i) => { if (x.status === 'fulfilled') luoghi[nomi[i]] = { t: x.value.t, s: x.value.s }; });
      if (!Object.keys(luoghi).length) throw new Error('nessun luogo');
      corpo = { ok: true, luoghi };
    } else {
      corpo = { ok: true, ...(await adesso('catania')) };
    }
    res.setHeader('Cache-Control', 'public, s-maxage=600, stale-while-revalidate=1800, stale-if-error=7200');
    return res.status(200).json(corpo);
  } catch (err) {
    console.error('[api/meteo]', err && err.message ? err.message : err);
    res.setHeader('Cache-Control', 'public, s-maxage=60');
    return res.status(502).json({ ok: false });
  }
};
