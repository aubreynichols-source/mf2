// Visitor source tracking + stats API for /marketing
const fs = require('fs');
const path = require('path');

function classify(ref, utm) {
  if (utm) return utm.toLowerCase();
  if (!ref) return 'direct';
  let h = '';
  try { h = new URL(ref).hostname.replace(/^www\./, '').toLowerCase(); } catch (e) { return 'other'; }
  if (/tilewars\.xyz$|localhost|127\.0\.0\.1/.test(h)) return 'internal';
  const map = [[/tiktok/, 'tiktok'], [/instagram/, 'instagram'], [/facebook|fb\.com|fb\.me/, 'facebook'], [/youtube|youtu\.be/, 'youtube'], [/reddit/, 'reddit'], [/discord/, 'discord'], [/t\.co$|twitter|x\.com/, 'x'], [/google\./, 'google'], [/bing\./, 'bing'], [/duckduckgo/, 'duckduckgo'], [/itch\.io/, 'itch.io'], [/crazygames/, 'crazygames'], [/poki/, 'poki']];
  for (const [re, n] of map) if (re.test(h)) return n;
  return h;
}

function mount(app, express, dataDir) {
  try { fs.mkdirSync(dataDir, { recursive: true }); } catch (e) { console.error('marketing data dir failed', e.code, dataDir); }
  const FILE = path.join(dataDir, 'visits.jsonl');
  const KEY = process.env.MARKETING_KEY || '';
  const clip = (v, n) => String(v || '').slice(0, n);

  app.post('/api/track', express.json({ limit: '2kb' }), (req, res) => {
    const b = req.body || {};
    const vid = clip(b.vid, 40);
    if (!vid) return res.status(400).end();
    const utm = clip(b.utm_source, 60);
    const src = clip(b.src, 60) || classify(clip(b.ref, 300), utm);
    const row = { t: new Date().toISOString(), vid, page: clip(b.page, 80), src, med: clip(b.utm_medium, 60), camp: clip(b.utm_campaign, 80), ref: clip(b.ref, 200), ev: clip(b.ev, 30) || 'view', mob: !!b.mob };
    fs.promises.appendFile(FILE, JSON.stringify(row) + '\n').catch(e => console.error('track write failed', e));
    res.status(204).end();
  });

  app.get('/api/marketing/stats', (req, res) => {
    if (!KEY || req.get('x-key') !== KEY) return res.status(401).json({ error: 'bad key' });
    const days = Math.min(365, Math.max(1, +req.query.days || 30));
    const since = Date.now() - days * 864e5;
    let rows = [];
    try { rows = fs.readFileSync(FILE, 'utf8').split('\n').filter(Boolean).map(l => { try { return JSON.parse(l); } catch (e) { return null; } }).filter(r => r && Date.parse(r.t) >= since); } catch (e) {}
    // first-touch source per visitor
    const first = {}, played = new Set(), finished = new Set(), mobile = new Set();
    for (const r of rows) {
      if (!first[r.vid] && r.src !== 'internal') first[r.vid] = r;
      if (r.page === '/game' || r.ev === 'play') played.add(r.vid);
      if (r.ev === 'finish' || r.page === '/results') finished.add(r.vid);
      if (r.mob) mobile.add(r.vid);
    }
    const bump = (o, k, f) => { o[k] = o[k] || { visitors: 0, played: 0, finished: 0 }; o[k].visitors++; if (played.has(f.vid)) o[k].played++; if (finished.has(f.vid)) o[k].finished++; };
    const bySrc = {}, byCamp = {}, byLand = {}, byRef = {}, byDay = {};
    for (const f of Object.values(first)) {
      bump(bySrc, f.src, f);
      if (f.camp) bump(byCamp, f.src + ' / ' + f.camp, f);
      bump(byLand, f.page || '/', f);
      if (f.ref) { let h = f.ref; try { h = new URL(f.ref).hostname; } catch (e) {} bump(byRef, h, f); }
      const d = f.t.slice(0, 10); byDay[d] = byDay[d] || {}; byDay[d][f.src] = (byDay[d][f.src] || 0) + 1;
    }
    const views = rows.filter(r => r.ev === 'view').length;
    res.json({ days, totals: { visitors: Object.keys(first).length, views, played: played.size, finished: finished.size, mobile: mobile.size }, bySrc, byCamp, byLand, byRef, byDay });
  });
}

module.exports = { mount, classify };
