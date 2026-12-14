// GET /api/case — le case del sito, lette da KrossBooking (vedi _kross.js).
//
// 🔴 NON MODIFICARE la cache: la risposta resta sulla rete di Vercel per 30 minuti
// (e fino a un giorno se Kross non risponde), così Kross riceve al massimo
// qualche richiesta l'ora anche con molte visite.

'use strict';

const { call, config, normalizza } = require('./_kross');

module.exports = async function handler(req, res) {
  if (req.method !== 'GET' && req.method !== 'HEAD') {
    res.setHeader('Allow', 'GET');
    return res.status(405).json({ ok: false, errore: 'METODO' });
  }
  if (!config()) {
    res.setHeader('Cache-Control', 'public, s-maxage=300');
    return res.status(503).json({ ok: false, errore: 'NON_CONFIGURATO' });
  }
  try {
    const data = await call('properties', {});
    if (!data || !Array.isArray(data.properties)) throw new Error('lista case assente');
    res.setHeader('Cache-Control', 'public, s-maxage=1800, stale-while-revalidate=86400, stale-if-error=86400');
    return res.status(200).json({ ok: true, aggiornato: new Date().toISOString(), case: normalizza(data.properties) });
  } catch (err) {
    console.error('[api/case]', err && err.message ? err.message : err);
    res.setHeader('Cache-Control', 'public, s-maxage=60');
    return res.status(502).json({ ok: false, errore: (err && err.code) || 'ERRORE' });
  }
};
