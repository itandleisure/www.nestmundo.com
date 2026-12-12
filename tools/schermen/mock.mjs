// Nep-Supabase voor schermafbeeldingen van de app: alles lokaal, geen echte gegevens.
import http from 'node:http';
import fs from 'node:fs';
const PORT = 54321;
let state = JSON.parse(fs.readFileSync(new URL('./data.json', import.meta.url)));
let as = 'm-ouder';
const log = new Set();
const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': '*', 'Access-Control-Allow-Methods': '*', 'Access-Control-Expose-Headers': '*' };
function send(res, code, body, extra = {}) { res.writeHead(code, { 'Content-Type': 'application/json', ...cors, ...extra }); res.end(body === undefined ? '' : JSON.stringify(body)); }
function filt(rows, q) {
  for (const [k, v] of q) {
    if (['select', 'order', 'limit', 'offset', 'or', 'and', 'on_conflict', 'columns'].includes(k)) continue;
    const m = /^(eq|neq|in|is|gte|lte|gt|lt|like|ilike|cs|not)\.(.*)$/.exec(v); if (!m) continue;
    const [, op, val] = m;
    rows = rows.filter(r => { const x = r[k]; if (x === undefined) return true;
      if (op === 'eq') return String(x) === val; if (op === 'neq') return String(x) !== val;
      if (op === 'in') return val.replace(/[()"]/g, '').split(',').includes(String(x));
      if (op === 'is') return val === 'null' ? x == null : String(x) === val; return true; });
  }
  const lim = q.get('limit'); if (lim) rows = rows.slice(0, +lim);
  return rows;
}
http.createServer((req, res) => {
  if (req.method === 'OPTIONS') return send(res, 204);
  const u = new URL(req.url, 'http://x'); const p = u.pathname;
  let body = ''; req.on('data', c => body += c); req.on('end', () => {
    if (p.startsWith('/__as/')) { as = p.slice(6); return send(res, 200, { as }); }
    if (p === '/__data') { state = JSON.parse(fs.readFileSync(new URL('./data.json', import.meta.url))); return send(res, 200, {}); }
    if (p.startsWith('/__taal/')) { const t = p.slice(8); const o = state.talen?.[t] ?? {};
      for (const [tab, per] of Object.entries(o)) {
        if (tab === 'rpc' || tab === 'functions') { Object.assign(state[tab], per); continue; }
        if (tab === 'rijen') { Object.assign(state.tables, per); continue; }
        for (const [id, ov] of Object.entries(per)) { const r = (state.tables[tab] ?? []).find(x => x.id === id); if (r) Object.assign(r, ov); } }
      return send(res, 200, { taal: t }); }
    if (p === '/__log') return send(res, 200, [...log]);
    const me = state.tables.family_members.find(m => m.id === as);
    if (p.startsWith('/auth/v1/user')) return send(res, 200, { id: me.user_id, aud: 'authenticated', role: 'authenticated', email: 'demo@example.invalid', app_metadata: {}, user_metadata: {} });
    if (p.startsWith('/auth/v1/')) return send(res, 200, {});
    if (p.startsWith('/rest/v1/rpc/')) { const fn = p.slice(13); log.add('rpc ' + fn); const r = state.rpc[fn]; let a = {}; try { a = JSON.parse(body || '{}'); } catch {}
      let v = r === undefined ? null : r; if (v && typeof v === 'object' && !Array.isArray(v) && v.__key) v = (v.__per ?? {})[a[v.__key]] ?? v.__default ?? null; return send(res, 200, v); }
    if (p.startsWith('/rest/v1/')) { const t = p.slice(9); log.add(req.method + ' ' + t);
      if (req.method !== 'GET' && req.method !== 'HEAD') return send(res, 201, (req.headers.prefer || '').includes('return=representation') ? [] : undefined);
      let rows = state.tables[t] ?? []; if (t === 'family_members' && u.searchParams.get('user_id')) rows = rows.filter(m => m.user_id === u.searchParams.get('user_id').slice(3));
      else rows = filt(rows, u.searchParams);
      const one = (req.headers.accept || '').includes('vnd.pgrst.object');
      if (one) return rows.length ? send(res, 200, rows[0]) : send(res, 406, { code: 'PGRST116', message: 'no rows' });
      return send(res, 200, rows, { 'Content-Range': `0-${Math.max(rows.length - 1, 0)}/${rows.length}` });
    }
    if (p.startsWith('/functions/v1/')) { const fn = p.slice(14); let a = {}; try { a = JSON.parse(body || '{}'); } catch {}
      log.add('fn ' + fn + ' ' + (a.actie ?? '')); let v = state.functions?.[fn] ?? {}; if (v.__actie) v = v.__actie[a.actie] ?? {}; return send(res, 200, v); }
    if (p.startsWith('/storage/v1/')) { log.add('storage ' + p); return send(res, 200, []); }
    log.add('?? ' + p); send(res, 404, {});
  });
}).listen(PORT, () => console.log('mock op', PORT));
