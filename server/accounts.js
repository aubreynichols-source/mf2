// Accounts: email magic-link sign-in, cookie sessions, server-side profile (XP, level, owned cosmetics).
// Storage is one JSON file under DATA_DIR (a Render persistent disk in production).
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const DATA_DIR = process.env.DATA_DIR || process.env.WAITLIST_DIR || path.join(__dirname, '..', 'data');
const FILE = path.join(DATA_DIR, 'accounts.json');
const SITE_URL = (process.env.SITE_URL || '').replace(/\/$/, '');
const LINK_TTL = 15 * 60 * 1000;
const SESSION_TTL = 30 * 24 * 3600 * 1000;
const sha = s => crypto.createHash('sha256').update(String(s)).digest('hex');
const rnd = n => crypto.randomBytes(n).toString('base64url');

let db = { users: {}, byEmail: {}, links: {}, sessions: {} };
try { db = Object.assign(db, JSON.parse(fs.readFileSync(FILE, 'utf8'))); } catch (_) {}
let dirty = false;
function save() { dirty = true; }
setInterval(() => {
  if (!dirty) return; dirty = false;
  try { fs.mkdirSync(DATA_DIR, { recursive: true }); fs.writeFileSync(FILE + '.tmp', JSON.stringify(db)); fs.renameSync(FILE + '.tmp', FILE); }
  catch (e) { console.error('accounts save failed', e); dirty = true; }
}, 2000).unref();

const level = xp => 1 + Math.floor(Math.sqrt(Math.max(0, xp) / 200));
const pub = u => ({ id: u.id, email: u.email, name: u.name, xp: u.xp, level: level(u.xp), owned: u.owned });

function cookie(req, name) {
  const m = String(req.headers.cookie || '').match(new RegExp('(?:^|; )' + name + '=([^;]*)'));
  return m ? decodeURIComponent(m[1]) : '';
}
function userOf(req) {
  const tok = cookie(req, 'tw_s'); if (!tok) return null;
  const s = db.sessions[sha(tok)];
  if (!s || s.exp < Date.now()) return null;
  return db.users[s.uid] || null;
}

async function sendMail(to, link) {
  const key = process.env.RESEND_API_KEY;
  if (!key) { console.log('[accounts] no RESEND_API_KEY; sign-in link for ' + to + ': ' + link); return; }
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST', headers: { Authorization: 'Bearer ' + key, 'Content-Type': 'application/json' },
    body: JSON.stringify({ from: process.env.MAIL_FROM || 'Tilewars <login@tilewars.example>', to: [to], subject: 'Your Tilewars sign-in link',
      text: 'Click to sign in (valid 15 minutes):\n' + link + '\n\nIf you did not ask for this, ignore this email.' }),
  });
  if (!r.ok) throw new Error('mail failed ' + r.status);
}

function mount(app, express) {
  const json = express.json({ limit: '2kb' });
  const hits = new Map();
  const limited = (key, max, ms) => { const now = Date.now(), h = hits.get(key); if (h && now - h.t < ms) return ++h.n > max; hits.set(key, { n: 1, t: now }); return false; };
  setInterval(() => { const now = Date.now(); for (const [k, h] of hits) if (now - h.t > 3600000) hits.delete(k); for (const k in db.links) if (db.links[k].exp < now) delete db.links[k]; }, 600000).unref();

  app.post('/api/auth/request', json, async (req, res) => {
    const email = String((req.body || {}).email || '').trim().toLowerCase().slice(0, 120);
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(email)) return res.status(400).json({ error: 'Enter a valid email address.' });
    if (limited('ip:' + req.ip, 10, 3600000) || limited('em:' + email, 3, 3600000)) return res.status(429).json({ error: 'Too many requests. Try again later.' });
    const tok = rnd(32);
    db.links[sha(tok)] = { email, exp: Date.now() + LINK_TTL }; save();
    const base = SITE_URL || (req.protocol + '://' + req.get('host'));
    try { await sendMail(email, base + '/api/auth/verify?t=' + tok); } catch (e) { console.error(e); return res.status(502).json({ error: 'Could not send the email. Try again.' }); }
    res.json({ ok: true });   // same answer whether or not the account exists
  });

  app.get('/api/auth/verify', (req, res) => {
    const h = sha(String(req.query.t || '')), l = db.links[h];
    delete db.links[h];
    if (!l || l.exp < Date.now()) return res.status(400).send('This link has expired or was already used. Request a new one.');
    let uid = db.byEmail[l.email];
    if (!uid) { uid = 'u_' + rnd(9); db.byEmail[l.email] = uid; db.users[uid] = { id: uid, email: l.email, name: l.email.split('@')[0].replace(/[^A-Za-z0-9_-]/g, '').slice(0, 16) || 'Player', xp: 0, owned: {}, matches: 0, made: Date.now() }; }
    const tok = rnd(32);
    db.sessions[sha(tok)] = { uid, exp: Date.now() + SESSION_TTL }; save();
    const secure = req.secure ? '; Secure' : '';
    res.setHeader('Set-Cookie', 'tw_s=' + tok + '; HttpOnly; SameSite=Lax; Path=/; Max-Age=' + SESSION_TTL / 1000 + secure);
    res.redirect('/game');
  });

  app.get('/api/me', (req, res) => { const u = userOf(req); res.set('Cache-Control', 'no-store'); res.json(u ? { user: pub(u) } : { user: null }); });
  app.post('/api/auth/logout', (req, res) => {
    const tok = cookie(req, 'tw_s'); if (tok) { delete db.sessions[sha(tok)]; save(); }
    res.setHeader('Set-Cookie', 'tw_s=; HttpOnly; SameSite=Lax; Path=/; Max-Age=0'); res.json({ ok: true });
  });
}

// Server-side grants. Called only by trusted server code (match results, verified payments), never by a client request.
const grantXp = (uid, n) => { const u = db.users[uid]; if (!u) return null; u.xp += Math.max(0, Math.min(2000, Math.round(n))); u.matches++; save(); return pub(u); };
const grantItem = (uid, cat, id) => { const u = db.users[uid]; if (!u) return false; (u.owned[cat] || (u.owned[cat] = [])).includes(id) || u.owned[cat].push(id); save(); return true; };

module.exports = { mount, userOf, grantXp, grantItem, level };
