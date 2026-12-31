// GET /api/meteo — il tempo di adesso a Catania, da MET Norway (servizio meteo norvegese, dati liberi CC BY 4.0).
// La risposta resta 10 minuti sulla rete di Vercel: chi visita il sito non contatta mai il servizio esterno.
'use strict';

const URL_METEO = 'https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=37.5027&lon=15.0873&altitude=7';

module.exports = async function handler(req, res) {
  if (req.method !== 'GET' && req.method !== 'HEAD') {
    res.setHeader('Allow', 'GET');
    return res.status(405).json({ ok: false });
  }
  try {
    const r = await fetch(URL_METEO, { headers: { 'User-Agent': 'living-stays.com iflivingstays@gmail.com' }, signal: AbortSignal.timeout(6000) });
    if (!r.ok) throw new Error('meteo ' + r.status);
    const serie = (await r.json()).properties.timeseries;
    const ora = Date.now();
    const p = serie.reduce((a, b) => (Math.abs(new Date(b.time) - ora) < Math.abs(new Date(a.time) - ora) ? b : a));
    const s = (p.data.next_1_hours || p.data.next_6_hours).summary.symbol_code;
    res.setHeader('Cache-Control', 'public, s-maxage=600, stale-while-revalidate=1800, stale-if-error=7200');
    return res.status(200).json({ ok: true, t: Math.round(p.data.instant.details.air_temperature), s, ora: p.time });
  } catch (err) {
    console.error('[api/meteo]', err && err.message ? err.message : err);
    res.setHeader('Cache-Control', 'public, s-maxage=60');
    return res.status(502).json({ ok: false });
  }
};
