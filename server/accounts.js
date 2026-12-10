// Accounts: username + password sign-in, cookie sessions, server-side profile (XP, level, owned cosmetics).
// Passwords are hashed with scrypt (random salt per user). Storage is one JSON file under DATA_DIR.
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const DATA_DIR = process.env.DATA_DIR || process.env.WAITLIST_DIR || path.join(__dirname, '..', 'data');
const FILE = path.join(DATA_DIR, 'accounts.json');
const SESSION_TTL = 30 * 24 * 3600 * 1000;
const MAX_USERS = +process.env.MAX_USERS || 200000;
const sha = s => crypto.createHash('sha256').update(String(s)).digest('hex');
const rnd = n => crypto.randomBytes(n).toString('base64url');
const scrypt = (pw, salt) => new Promise((res, rej) => crypto.scrypt(pw, salt, 64, { N: 16384, r: 8, p: 1, maxmem: 64 * 1024 * 1024 }, (e, k) => e ? rej(e) : res(k)));

// Null-prototype maps so names like __proto__ or constructor are ordinary keys.
const dict = o => Object.assign(Object.create(null), o || {});
let db = { users: dict(), byName: dict(), sessions: dict(), byIdent: dict() };
try { const d = JSON.parse(fs.readFileSync(FILE, 'utf8')); db = { users: dict(d.users), byName: dict(d.byName), sessions: dict(d.sessions), byIdent: dict(d.byIdent) }; } catch (_) {}
let dirty = false;
function save() { dirty = true; }
setInterval(() => {
  if (!dirty) return; dirty = false;
  try { fs.mkdirSync(DATA_DIR, { recursive: true }); fs.writeFileSync(FILE + '.tmp', JSON.stringify(db)); fs.renameSync(FILE + '.tmp', FILE); }
  catch (e) { console.error('accounts save failed', e); dirty = true; }
}, 2000).unref();

const level = xp => 1 + Math.floor(Math.sqrt(Math.max(0, xp) / 200));
const pub = u => ({ id: u.id, name: u.name, xp: u.xp, solo: u.solo || 0, level: level(u.xp + (u.solo || 0)), owned: u.owned, matches: u.matches || 0, wins: u.wins || 0, last: u.last || null });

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
function startSession(req, res, uid) {
  const tok = rnd(32);
  db.sessions[sha(tok)] = { uid, exp: Date.now() + SESSION_TTL }; save();
  const secure = req.secure ? '; Secure' : '';
  res.setHeader('Set-Cookie', 'tw_s=' + tok + '; HttpOnly; SameSite=Lax; Path=/; Max-Age=' + SESSION_TTL / 1000 + secure);
}

function mount(app, express) {
  const json = express.json({ limit: '2kb' });
  const hits = new Map();
  const limited = (key, max, ms) => { const now = Date.now(), h = hits.get(key); if (h && now - h.t < ms) return ++h.n > max; hits.set(key, { n: 1, t: now }); return false; };
  setInterval(() => {
    const now = Date.now();
    for (const [k, h] of hits) if (now - h.t > 3600000) hits.delete(k);
    for (const k in db.sessions) if (db.sessions[k].exp < now) delete db.sessions[k];
  }, 600000).unref();

  const cleanUser = s => String(s || '').trim();
  const validUser = s => /^[A-Za-z0-9_-]{3,16}$/.test(s);
  const validPass = s => typeof s === 'string' && s.length >= 8 && s.length <= 100;

  app.post('/api/auth/register', json, async (req, res) => {
    const b = req.body || {}, name = cleanUser(b.username), pw = b.password;
    if (!validUser(name)) return res.status(400).json({ error: 'Username must be 3-16 letters, numbers, _ or -.' });
    if (!validPass(pw)) return res.status(400).json({ error: 'Password must be 8-100 characters.' });
    if (limited('reg:' + req.ip, 8, 3600000)) return res.status(429).json({ error: 'Too many sign-ups from your network. Try again later.' });
    const key = name.toLowerCase();
    if (db.byName[key]) return res.status(409).json({ error: 'That username is taken.' });
    if (Object.keys(db.users).length >= MAX_USERS) return res.status(503).json({ error: 'Sign-ups are full right now.' });
    try {
      const salt = crypto.randomBytes(16), hash = await scrypt(pw, salt);
      if (db.byName[key]) return res.status(409).json({ error: 'That username is taken.' });
      const uid = 'u_' + rnd(9);
      db.byName[key] = uid;
      db.users[uid] = { id: uid, name, salt: salt.toString('hex'), hash: hash.toString('hex'), xp: 0, owned: {}, matches: 0, made: Date.now() };
      startSession(req, res, uid);
      res.json({ ok: true, user: pub(db.users[uid]) });
    } catch (e) { console.error('register failed', e); res.status(500).json({ error: 'Could not create the account. Try again.' }); }
  });

  app.post('/api/auth/login', json, async (req, res) => {
    const b = req.body || {}, name = cleanUser(b.username), pw = b.password;
    const bad = () => res.status(401).json({ error: 'Wrong username or password.' });
    if (!validUser(name) || !validPass(pw)) return bad();
    if (limited('lip:' + req.ip, 30, 900000) || limited('lun:' + name.toLowerCase() + ':' + req.ip, 10, 900000)) return res.status(429).json({ error: 'Too many tries. Wait a few minutes.' });
    try {
      const u = db.users[db.byName[name.toLowerCase()]];
      const salt = u && u.hash ? Buffer.from(u.salt, 'hex') : Buffer.alloc(16);   // same work whether or not the user exists
      const hash = await scrypt(pw, salt);
      if (!u || !u.hash || !crypto.timingSafeEqual(hash, Buffer.from(u.hash, 'hex'))) return bad();
      startSession(req, res, u.id);
      res.json({ ok: true, user: pub(u) });
    } catch (e) { console.error('login failed', e); res.status(500).json({ error: 'Could not sign in. Try again.' }); }
  });

  // Top players by XP, cached for 30 seconds so the page can poll it cheaply.
  let lb = [], lbAt = 0;
  app.get('/api/leaderboard', (req, res) => {
    const now = Date.now();
    if (now - lbAt > 30000) {
      lb = Object.values(db.users).filter(u => (u.matches || 0) > 0).sort((a, b) => b.xp - a.xp).slice(0, 100)
        .map(u => ({ name: u.name, level: level(u.xp), xp: u.xp, wins: u.wins || 0, matches: u.matches || 0 }));
      lbAt = now;
    }
    res.set('Cache-Control', 'no-store'); res.json({ players: lb });
  });
  // Single-player XP is reported by the browser, so it is capped and kept apart from online XP.
  // It raises your level; the leaderboard only counts online XP, which the server grants itself.
  app.post('/api/xp/solo', json, (req, res) => {
    const u = userOf(req); if (!u) return res.status(401).json({ error: 'Sign in first.' });
    const n = Math.round(+((req.body || {}).xp) || 0);
    if (!(n > 0)) return res.status(400).json({ error: 'Bad XP.' });
    const now = Date.now(), day = new Date().toISOString().slice(0, 10);
    if (u.soloAt && now - u.soloAt < 120000) return res.status(429).json({ error: 'Too soon.' });
    if (u.soloDay !== day) { u.soloDay = day; u.soloToday = 0; }
    const add = Math.max(0, Math.min(900, n, 6000 - u.soloToday));
    u.solo = (u.solo || 0) + add; u.soloToday += add; u.soloAt = now; save();
    res.json({ ok: true, added: add, user: pub(u) });
  });
  app.get('/api/me', (req, res) => { const u = userOf(req); res.set('Cache-Control', 'no-store'); res.json(u ? { user: pub(u) } : { user: null }); });
  app.post('/api/auth/logout', (req, res) => {
    const tok = cookie(req, 'tw_s'); if (tok) { delete db.sessions[sha(tok)]; save(); }
    res.setHeader('Set-Cookie', 'tw_s=; HttpOnly; SameSite=Lax; Path=/; Max-Age=0'); res.json({ ok: true });
  });
}

// Server-side grants. Called only by trusted server code (match results, verified payments), never by a client request.
const grantXp = (uid, n, last) => {
  const u = db.users[uid]; if (!u) return null;
  const add = Math.max(0, Math.min(2000, Math.round(n)));
  u.xp += add; u.matches = (u.matches || 0) + 1;
  if (last) { u.last = Object.assign({}, last, { xp: add }); if (last.won) u.wins = (u.wins || 0) + 1; }
  save(); return pub(u);
};
const grantItem = (uid, cat, id) => { const u = db.users[uid]; if (!u) return false; (u.owned[cat] || (u.owned[cat] = [])).includes(id) || u.owned[cat].push(id); save(); return true; };

// Passwordless accounts (Google, Apple, magic link). idents look like 'google:<sub>', 'apple:<sub>', 'email:<addr>'.
// Only pass 'email:' idents for addresses the provider has verified, so one inbox maps to one account.
function uniqueName(hint) {
  let base = String(hint || '').replace(/[^A-Za-z0-9_-]/g, '').slice(0, 12);
  if (base.length < 3) base = 'player';
  for (let i = 0; i < 50; i++) {
    const n = i ? base + (1000 + crypto.randomInt(9000)) : base;
    if (!db.byName[n.toLowerCase()]) return n;
  }
  return 'p_' + rnd(9).replace(/[^A-Za-z0-9]/g, '').slice(0, 12);
}
function linkOrCreate(idents, { email, name } = {}) {
  idents = idents.filter(Boolean);
  let uid = idents.map(i => db.byIdent[i]).find(id => id && db.users[id]);
  if (!uid) {
    if (Object.keys(db.users).length >= MAX_USERS) return null;
    uid = 'u_' + rnd(9);
    const n = uniqueName(name || (email || '').split('@')[0]);
    db.byName[n.toLowerCase()] = uid;
    db.users[uid] = { id: uid, name: n, salt: null, hash: null, email: email || null, xp: 0, owned: {}, matches: 0, made: Date.now() };
  }
  const u = db.users[uid];
  if (email && !u.email) u.email = email;
  for (const i of idents) db.byIdent[i] = uid;
  save();
  return u;
}

module.exports = { mount, userOf, grantXp, grantItem, level, linkOrCreate, startSession };
