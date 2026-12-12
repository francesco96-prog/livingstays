// GET /api/calendario?casa=<id>&mese=AAAA-MM — notti libere e occupate di una casa
// per due mesi a partire da `mese` (calendario del riquadro di prenotazione).
//
// 🔴 NON MODIFICARE la cache: 5 minuti sulla rete di Vercel. Le richieste sono
// sempre per mese intero, così visitatori diversi condividono la stessa risposta.
// Il calendario aiuta a scegliere le date, ma l'ultima parola è del Booking Engine.

'use strict';

const { call, config } = require('./_kross');

function pad(n) { return n < 10 ? '0' + n : String(n); }

module.exports = async function handler(req, res) {
  if (req.method !== 'GET' && req.method !== 'HEAD') {
    res.setHeader('Allow', 'GET');
    return res.status(405).json({ ok: false, errore: 'METODO' });
  }
  const q = req.query || {};
  const casa = Number(q.casa);
  const mese = String(q.mese || '');
  const m = /^(\d{4})-(\d{2})$/.exec(mese);
  if (!Number.isInteger(casa) || casa <= 0 || !m || Number(m[2]) < 1 || Number(m[2]) > 12) {
    return res.status(400).json({ ok: false, errore: 'PARAMETRI', aiuto: 'casa=<id> e mese=AAAA-MM' });
  }
  const y = Number(m[1]);
  const mo = Number(m[2]);
  const oggi = new Date();
  const primoMeseOk = new Date(Date.UTC(oggi.getUTCFullYear(), oggi.getUTCMonth() - 1, 1));
  const ultimoMeseOk = new Date(Date.UTC(oggi.getUTCFullYear() + 2, oggi.getUTCMonth(), 1));
  const inizio = new Date(Date.UTC(y, mo - 1, 1));
  if (inizio < primoMeseOk || inizio > ultimoMeseOk) {
    return res.status(400).json({ ok: false, errore: 'MESE_FUORI_INTERVALLO' });
  }
  if (!config()) {
    res.setHeader('Cache-Control', 'public, s-maxage=300');
    return res.status(503).json({ ok: false, errore: 'NON_CONFIGURATO' });
  }
  const fine = new Date(Date.UTC(y, mo + 1, 0)); // ultimo giorno del mese successivo
  const dal = y + '-' + pad(mo) + '-01';
  const al = fine.getUTCFullYear() + '-' + pad(fine.getUTCMonth() + 1) + '-' + pad(fine.getUTCDate());
  try {
    const data = await call('calendar', { id_room_types: [casa], date_from: dal, date_to: al });
    const ranges = data && Array.isArray(data.ranges) ? data.ranges : null;
    if (!ranges) throw new Error('calendario assente');
    // Solo le notti occupate: tutto il resto del periodo è libero.
    const occupate = [];
    for (const r of ranges) {
      if (Number(r.id_room_type) !== casa || Number(r.available) > 0) continue;
      const a = new Date(String(r.date_from) + 'T00:00:00Z');
      const b = new Date(String(r.date_to) + 'T00:00:00Z');
      for (let d = a; d <= b; d = new Date(d.getTime() + 86400000)) {
        const iso = d.toISOString().slice(0, 10);
        if (iso >= dal && iso <= al) occupate.push(iso);
      }
    }
    res.setHeader('Cache-Control', 'public, s-maxage=300, stale-while-revalidate=600');
    return res.status(200).json({ ok: true, casa, dal, al, occupate, noto: ranges.length > 0 });
  } catch (err) {
    console.error('[api/calendario]', err && err.message ? err.message : err);
    res.setHeader('Cache-Control', 'public, s-maxage=30');
    return res.status(502).json({ ok: false, errore: (err && err.code) || 'ERRORE' });
  }
};
