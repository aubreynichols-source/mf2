// Google sign-in, Sign in with Apple, and email magic links. No extra dependencies (Node 20 fetch + crypto).
// Env: PUBLIC_URL (https://tilewars.xyz), GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET,
//      APPLE_SERVICE_ID, APPLE_TEAM_ID, APPLE_KEY_ID, APPLE_PRIVATE_KEY (.p8 contents, \n allowed),
//      RESEND_API_KEY, MAIL_FROM ("Tilewars <login@tilewars.xyz>").
const crypto = require('crypto');
const accounts = require('./accounts');
const E = process.env;
const base = () => (E.PUBLIC_URL || '').replace(/\/$/, '');
const rnd = n => crypto.randomBytes(n).toString('base64url');
const sha = s => crypto.createHash('sha256').update(String(s)).digest('hex');
const b64json = s => JSON.parse(Buffer.from(String(s).split('.')[1] || '', 'base64url').toString('utf8'));
const cookie = (req, name) => { const m = String(req.headers.cookie || '').match(new RegExp('(?:^|; )' + name + '=([^;]*)')); return m ? decodeURIComponent(m[1]) : ''; };
const esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');

// CSRF state: random value in a short-lived cookie, echoed back by the provider.
// SameSite=None because Apple returns with a cross-site POST.
function newState(res) {
  const s = rnd(24);
  res.append('Set-Cookie', 'tw_o=' + s + '; HttpOnly; Secure; SameSite=None; Path=/auth; Max-Age=600');
  return s;
}
function checkState(req, res, got) {
  const want = cookie(req, 'tw_o');
  res.append('Set-Cookie', 'tw_o=; HttpOnly; Secure; SameSite=None; Path=/auth; Max-Age=0');
  return want && got && want.length === String(got).length && crypto.timingSafeEqual(Buffer.from(want), Buffer.from(String(got)));
}
const fail = (res, why) => res.redirect(303, '/signin?err=' + encodeURIComponent(why));
function finish(req, res, idents, info) {
  const u = accounts.linkOrCreate(idents, info);
  if (!u) return fail(res, 'Sign-ups are full right now.');
  accounts.startSession(req, res, u.id);
  res.redirect(303, '/signin');
}
async function postForm(url, form) {
  const r = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(form) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(url + ' ' + r.status + ' ' + JSON.stringify(j));
  return j;
}

function appleSecret() {
  const enc = o => Buffer.from(JSON.stringify(o)).toString('base64url');
  const now = Math.floor(Date.now() / 1000);
  const data = enc({ alg: 'ES256', kid: E.APPLE_KEY_ID }) + '.' + enc({ iss: E.APPLE_TEAM_ID, iat: now, exp: now + 3000, aud: 'https://appleid.apple.com', sub: E.APPLE_SERVICE_ID });
  const key = String(E.APPLE_PRIVATE_KEY).replace(/\\n/g, '\n');
  return data + '.' + crypto.sign('sha256', Buffer.from(data), { key, dsaEncoding: 'ieee-p1363' }).toString('base64url');
}

function mount(app, express) {
  const hits = new Map();
  const limited = (key, max, ms) => { const now = Date.now(), h = hits.get(key); if (h && now - h.t < ms) return ++h.n > max; hits.set(key, { n: 1, t: now }); return false; };
  const links = new Map();   // sha(token) -> { email, exp }
  setInterval(() => { const now = Date.now(); for (const [k, v] of links) if (v.exp < now) links.delete(k); for (const [k, h] of hits) if (now - h.t > 3600000) hits.delete(k); }, 300000).unref();

  app.get('/api/auth/providers', (req, res) => res.json({ google: !!E.GOOGLE_CLIENT_ID, apple: !!E.APPLE_SERVICE_ID, magic: !!E.RESEND_API_KEY || !!E.MF_DEV }));

  // ---- Google ----
  app.get('/auth/google', (req, res) => {
    if (!E.GOOGLE_CLIENT_ID) return fail(res, 'Google sign-in is not set up yet.');
    const q = new URLSearchParams({ client_id: E.GOOGLE_CLIENT_ID, redirect_uri: base() + '/auth/google/cb', response_type: 'code', scope: 'openid email profile', state: newState(res), prompt: 'select_account' });
    res.redirect('https://accounts.google.com/o/oauth2/v2/auth?' + q);
  });
  app.get('/auth/google/cb', async (req, res) => {
    if (!checkState(req, res, req.query.state) || !req.query.code) return fail(res, 'Google sign-in expired. Try again.');
    try {
      // id_token comes straight from Google over TLS, so its claims can be trusted without re-verifying the signature.
      const t = await postForm('https://oauth2.googleapis.com/token', { code: String(req.query.code), client_id: E.GOOGLE_CLIENT_ID, client_secret: E.GOOGLE_CLIENT_SECRET, redirect_uri: base() + '/auth/google/cb', grant_type: 'authorization_code' });
      const c = b64json(t.id_token);
      if (c.aud !== E.GOOGLE_CLIENT_ID || !['accounts.google.com', 'https://accounts.google.com'].includes(c.iss) || !c.sub) throw new Error('bad google token');
      const email = c.email_verified ? String(c.email).toLowerCase() : null;
      finish(req, res, ['google:' + c.sub, email && 'email:' + email], { email, name: c.given_name || c.name });
    } catch (e) { console.error('google login failed', e.message); fail(res, 'Google sign-in failed. Try again.'); }
  });

  // ---- Apple (response_mode=form_post) ----
  app.get('/auth/apple', (req, res) => {
    if (!E.APPLE_SERVICE_ID) return fail(res, 'Apple sign-in is not set up yet.');
    const q = new URLSearchParams({ client_id: E.APPLE_SERVICE_ID, redirect_uri: base() + '/auth/apple/cb', response_type: 'code', scope: 'name email', response_mode: 'form_post', state: newState(res) });
    res.redirect('https://appleid.apple.com/auth/authorize?' + q);
  });
  app.post('/auth/apple/cb', express.urlencoded({ extended: false, limit: '8kb' }), async (req, res) => {
    const b = req.body || {};
    if (!checkState(req, res, b.state) || !b.code) return fail(res, 'Apple sign-in expired. Try again.');
    try {
      const t = await postForm('https://appleid.apple.com/auth/token', { code: String(b.code), client_id: E.APPLE_SERVICE_ID, client_secret: appleSecret(), redirect_uri: base() + '/auth/apple/cb', grant_type: 'authorization_code' });
      const c = b64json(t.id_token);
      if (c.aud !== E.APPLE_SERVICE_ID || c.iss !== 'https://appleid.apple.com' || !c.sub) throw new Error('bad apple token');
      const email = (c.email_verified === true || c.email_verified === 'true') && c.email ? String(c.email).toLowerCase() : null;
      let name; try { name = JSON.parse(b.user || '{}').name?.firstName; } catch (_) {}   // Apple only sends the name on the very first sign-in
      finish(req, res, ['apple:' + c.sub, email && 'email:' + email], { email, name });
    } catch (e) { console.error('apple login failed', e.message); fail(res, 'Apple sign-in failed. Try again.'); }
  });

  // ---- Magic link ----
  app.post('/api/auth/magic', express.json({ limit: '2kb' }), async (req, res) => {
    const email = String((req.body || {}).email || '').trim().toLowerCase();
    if (!/^[^\s@]{1,64}@[^\s@]{1,190}\.[a-z]{2,}$/i.test(email)) return res.status(400).json({ error: 'Enter a valid email address.' });
    if (limited('mip:' + req.ip, 10, 3600000) || limited('mem:' + email, 3, 900000)) return res.status(429).json({ error: 'Too many links requested. Wait a few minutes.' });
    const tok = rnd(32);
    links.set(sha(tok), { email, exp: Date.now() + 15 * 60000 });
    const url = base() + '/auth/magic?t=' + tok;
    if (!E.RESEND_API_KEY) { console.log('[magic link]', email, url); return res.json({ ok: true }); }
    try {
      const r = await fetch('https://api.resend.com/emails', { method: 'POST', headers: { Authorization: 'Bearer ' + E.RESEND_API_KEY, 'Content-Type': 'application/json' }, body: JSON.stringify({
        from: E.MAIL_FROM || 'Tilewars <login@tilewars.xyz>', to: email, subject: 'Your Tilewars sign-in link',
        text: 'Sign in to Tilewars:\n' + url + '\n\nThe link works once and expires in 15 minutes. If you did not ask for it, ignore this email.',
        html: `<p>Sign in to Tilewars:</p><p><a href="${esc(url)}" style="background:#b9f55c;color:#07110d;padding:12px 22px;font-weight:700;text-decoration:none">Sign in</a></p><p style="color:#777">The link works once and expires in 15 minutes. If you did not ask for it, ignore this email.</p>` }) });
      if (!r.ok) throw new Error('resend ' + r.status + ' ' + await r.text());
      res.json({ ok: true });
    } catch (e) { console.error('magic send failed', e.message); res.status(502).json({ error: 'Could not send the email. Try again.' }); }
  });
  // GET only shows a button: mail scanners prefetch links, so the token is spent on POST, not on open.
  app.get('/auth/magic', (req, res) => {
    res.set('Cache-Control', 'no-store').set('Referrer-Policy', 'no-referrer');
    res.send(`<!doctype html><meta name=viewport content="width=device-width,initial-scale=1"><title>Sign in · Tilewars</title><body style="background:#0a0f0c;color:#edf1e6;font:16px system-ui;display:grid;place-items:center;min-height:100vh;margin:0"><form method=post action="/auth/magic" style="text-align:center"><h1 style="font-weight:900">TILEWARS</h1><input type=hidden name=t value="${esc(req.query.t || '')}"><button style="background:#b9f55c;color:#07110d;border:0;padding:14px 30px;font:700 17px system-ui;cursor:pointer">Finish signing in</button></form>`);
  });
  app.post('/auth/magic', express.urlencoded({ extended: false, limit: '2kb' }), (req, res) => {
    const k = sha((req.body || {}).t || ''), v = links.get(k);
    links.delete(k);
    if (!v || v.exp < Date.now()) return fail(res, 'That link expired or was already used. Request a new one.');
    finish(req, res, ['email:' + v.email], { email: v.email });
  });
}

module.exports = { mount };
