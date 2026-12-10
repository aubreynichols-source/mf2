/**
 * Tilewars server: serves the site and runs multiplayer matches.
 *
 *   npm install && npm start      ->  http://localhost:3000
 *
 * The server is the only authority on a match. Browsers send clicks as commands;
 * the server runs the rules (server/sim.js) and broadcasts what changed 5 times a second.
 * No money is handled here.
 */
const express = require('express');
const http = require('http');
const path = require('path');
const { Server } = require('socket.io');
const { createSim } = require('./server/sim');
const accounts = require('./server/accounts');

const PORT = process.env.PORT || 3000;
const ORIGINS = (process.env.ALLOWED_ORIGINS || '').split(',').map(s => s.trim()).filter(Boolean); // empty = same origin only
const MAX_PLAYERS = +process.env.MAX_PLAYERS || 20;
const MIN_PLAYERS = 2;
const LOBBY_COUNTDOWN = 20;       // seconds, once MIN_PLAYERS are in
const PICK_MS = 15000;            // time to choose a start
const TICK_MS = 100;              // must match TICK in the game
const SNAP_EVERY = 2;             // ticks per broadcast
const MAX_ROOMS = +process.env.MAX_ROOMS || 40;
const EMPTY_ROOM_MS = 60000;
const MATCH_MINUTES = +process.env.MATCH_MINUTES || 15;   // a match ends on time if nobody has won
const DEV = process.env.MF_DEV === '1';                // local testing only: lets a client grant itself gold
const COLS = ['#2f80ed','#e6194b','#3cb44b','#f58231','#ffe119','#46e0e0','#911eb4','#f032e6','#ff6f61','#b9f55c','#14b8a6','#ff3d81','#9a6324','#6a5acd','#1e90ff','#ff8c00','#dc143c','#20b2aa','#c71585','#adff2f','#4682b4','#d2691e','#fabebe','#e6beff'];

const app = express();
app.disable('x-powered-by');
app.set('trust proxy', 1);          // behind Render's proxy: req.ip is the real visitor, so per-IP limits work
app.use((req, res, next) => {
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('Referrer-Policy', 'strict-origin-when-cross-origin');
  res.setHeader('X-Robots-Tag', 'noindex, nofollow');
  next();
});
app.get('/healthz', (req, res) => res.json({ ok: true, tickAvgMs: perf.ticks ? +(perf.ms / perf.ticks).toFixed(2) : 0, tickMaxMs: +perf.max.toFixed(1), rooms: rooms.size, players: [...rooms.values()].reduce((n, r) => n + r.players.length, 0) }));
// Public rooms for the lobby page. Private rooms (made with a code) stay hidden.
app.get('/api/rooms', (req, res) => {
  res.set('Cache-Control', 'no-store');
  res.json({ max: MAX_PLAYERS, rooms: [...rooms.values()].filter(r => r.public).map(r => ({ code: r.code, phase: r.phase, players: r.players.length, startsIn: r.startsIn })) });
});
accounts.mount(app, express);
require('./server/oauth').mount(app, express);
// Waitlist sign-ups (email or phone) with a founder reward choice. Appended to data/waitlist.jsonl.
const fs = require('fs');
const WL_DIR = process.env.WAITLIST_DIR || path.join(__dirname, 'data');
const wlHits = new Map();           // ip -> { n, t } simple rate limit
setInterval(() => { const now = Date.now(); for (const [k, h] of wlHits) if (now - h.t > 60000) wlHits.delete(k); }, 300000).unref();
// Contacts kept in memory, loaded once at startup, so sign-ups never re-read the whole file.
const WL_FILE = path.join(WL_DIR, 'waitlist.jsonl');
const wlSet = new Set();
try { fs.mkdirSync(WL_DIR, { recursive: true }); } catch (e) { console.error('waitlist dir failed', e); }
try { for (const l of fs.readFileSync(WL_FILE, 'utf8').split('\n')) { if (!l) continue; try { wlSet.add(JSON.parse(l).contact); } catch (_) {} } } catch (_) {}
app.post('/api/waitlist', express.json({ limit: '2kb' }), (req, res) => {
  const ip = req.ip || 'x', now = Date.now();
  const h = wlHits.get(ip);
  if (h && now - h.t < 60000) { if (++h.n > 5) return res.status(429).json({ error: 'Too many tries. Wait a minute.' }); } else wlHits.set(ip, { n: 1, t: now });
  const b = req.body || {};
  const type = b.type === 'phone' ? 'phone' : 'email';
  let contact = String(b.contact || '').trim().slice(0, 120);
  if (type === 'email') { if (!/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(contact)) return res.status(400).json({ error: 'Enter a valid email address.' }); contact = contact.toLowerCase(); }
  else { const d = contact.replace(/[^0-9]/g, ''); if (d.length < 8 || d.length > 15) return res.status(400).json({ error: 'Enter a valid phone number with country code.' }); contact = '+' + d; }
  const reward = b.reward === 'ship' ? 'ship' : 'trail';
  const name = cleanName(b.name);
  if (wlSet.has(contact)) return res.json({ ok: true, dup: true });
  wlSet.add(contact);
  fs.promises.appendFile(WL_FILE, JSON.stringify({ t: new Date().toISOString(), type, contact, name, reward }) + '\n')
    .then(() => res.json({ ok: true }))
    .catch(e => { wlSet.delete(contact); console.error('waitlist write failed', e); res.status(500).json({ error: 'Could not save. Try again.' }); });
});
require('./server/marketing').mount(app, express, WL_DIR);
app.get('/ads.txt', (req, res) => { const t = (process.env.ADS_TXT || '').split('\\n').join('\n').trim(); if (!t) return res.status(404).type('text/plain').send(''); res.type('text/plain').send(t + '\n'); });
app.use(express.static(path.join(__dirname, 'public'), { extensions: ['html'], maxAge: 0 }));

const server = http.createServer(app);
const io = new Server(server, {
  cors: ORIGINS.length ? { origin: ORIGINS } : undefined,
  maxHttpBufferSize: 4096,          // commands are tiny; refuse anything big
  pingTimeout: 30000, pingInterval: 10000,
  perMessageDeflate: { threshold: 1024 },
});

const rooms = new Map();            // code -> room
const byToken = new Map();          // token -> room (for reconnects)

const cleanName = s => (String(s || '').replace(/[^A-Za-z0-9 _-]/g, '').trim().slice(0, 16)) || 'Player';
const cleanCol = s => (/^#[0-9a-f]{6}$/i.test(String(s)) ? String(s).toLowerCase() : '');
const cleanCode = s => String(s || '').replace(/[^A-Za-z0-9]/g, '').slice(0, 8).toUpperCase();
const newCode = () => { let c; do { c = Math.random().toString(36).slice(2, 7).toUpperCase(); } while (rooms.has(c)); return c; };

function makeRoom(code, isPublic) {
  const room = { code, public: isPublic, phase: 'lobby', players: [], sim: null, timer: null, countdown: null, startsIn: null, tickN: 0, pickEnds: 0, emptySince: 0 };
  rooms.set(code, room);
  return room;
}
function destroyRoom(room) {
  clearInterval(room.timer); clearInterval(room.countdown);
  for (const p of room.players) if (byToken.get(p.token) === room) byToken.delete(p.token);
  rooms.delete(room.code);
}
function uniqueName(room, name, self) {
  let n = name, k = 2;
  while (room.players.some(p => p !== self && p.name.toLowerCase() === n.toLowerCase())) n = name.slice(0, 13) + ' ' + k++;
  return n;
}
function pickCol(room, want, self) {
  const used = new Set(room.players.filter(p => p !== self).map(p => p.col));
  if (want && !used.has(want)) return want;
  return COLS.find(c => !used.has(c)) || COLS[room.players.length % COLS.length];
}
function sendLobby(room) {
  for (const p of room.players) {
    if (!p.sock) continue;
    p.sock.emit('lobby', {
      code: room.code, max: MAX_PLAYERS, min: MIN_PLAYERS, startsIn: room.startsIn,
      youHost: room.players[0] === p,
      players: room.players.map((q, k) => ({ name: q.name, col: q.col, you: q === p, host: k === 0 })),
    });
  }
}
function updateCountdown(room) {
  if (room.phase !== 'lobby') return;
  if (room.players.length >= MIN_PLAYERS && !room.countdown) {
    room.startsIn = LOBBY_COUNTDOWN;
    room.countdown = setInterval(() => {
      room.startsIn--;
      if (room.startsIn <= 0) startMatch(room); else sendLobby(room);
    }, 1000);
  } else if (room.players.length < MIN_PLAYERS && room.countdown) {
    clearInterval(room.countdown); room.countdown = null; room.startsIn = null;
  }
}
function startMatch(room) {
  if (room.phase !== 'lobby' || !room.players.length) return;
  clearInterval(room.countdown); room.countdown = null; room.startsIn = null;
  try {
    room.sim = createSim();
    room.sim.limit = MATCH_MINUTES * 60000;
    const maps = room.sim.maps();
    room.sim.setup(room.players.length, room.players.map(p => p.name), room.players.map(p => p.col), maps[Math.floor(Math.random() * maps.length)]);
  } catch (e) {
    console.error('match failed to start', e);
    for (const p of room.players) if (p.sock) p.sock.emit('busy', 'The match could not start. Please try again.');
    destroyRoom(room); return;
  }
  room.phase = 'pick'; room.pickEnds = Date.now() + PICK_MS;
  room.players.forEach((p, k) => { p.pid = k; });
  room.sim.snap();                                   // clear the change log before the first full state
  for (const p of room.players) sendFull(room, p);
  // Fixed-rate clock: catch up if a timer fires late, so game time keeps pace with real time.
  room.next = Date.now() + TICK_MS;
  room.timer = setInterval(() => {
    const now = Date.now(); let n = 0;
    if (now - room.next > 1000) room.next = now;          // far behind (machine stalled): do not replay it all
    while (now >= room.next && n++ < 4 && rooms.get(room.code) === room && room.phase !== 'over') { tickRoom(room); room.next += TICK_MS; }
  }, 25);
  console.log(`[${room.code}] match started with ${room.players.length} players`);
}
function sendFull(room, p) {
  if (!p.sock) return;
  const F = room.sim.full(); F.me = p.pid; F.snap.pickLeft = Math.max(0, room.pickEnds - Date.now());
  p.sock.emit('full', F);
}
function broadcast(room, ev, data) { for (const p of room.players) if (p.sock) p.sock.emit(ev, data); }
const perf = { ticks: 0, ms: 0, max: 0 };
function tickRoom(room) {
  const t0 = performance.now();
  try {
    const sim = room.sim; room.tickN++;
    if (room.phase === 'pick') {
      if (Date.now() >= room.pickEnds || sim.allPlaced()) { sim.begin(); room.phase = 'play'; }
    } else if (room.phase === 'play') {
      sim.step();
    }
    if (room.tickN % SNAP_EVERY === 0) {
      const S = sim.snap();
      if (room.phase === 'pick') S.pickLeft = Math.max(0, room.pickEnds - Date.now());
      broadcast(room, 's', S);
    }
    const over = sim.over();
    if (over && room.phase === 'play') {
      room.phase = 'over'; clearInterval(room.timer);
      broadcast(room, 's', sim.snap());
      const finalRes = sim.results();
      broadcast(room, 'over', { leader: over.leader, results: finalRes });
      // XP is granted here, on the server, from the real result. Guests earn none.
      for (const p of room.players) {
        if (!p.uid || p.pid < 0) continue;
        const rank = finalRes.findIndex(r => r.id === p.pid) + 1;
        if (!rank) continue;
        const r = finalRes[rank - 1], won = over.leader === p.pid;
        const xp = 100 + Math.min(400, r.share * 100 * 4) + (won ? 300 : 0) + (rank <= 3 ? 100 : 0);
        try { accounts.grantXp(p.uid, xp, { t: Date.now(), rank, of: finalRes.length, share: +r.share.toFixed(4), won }); } catch (e) { console.error('grantXp failed', e); }
      }
      console.log(`[${room.code}] match over`, JSON.stringify(sim.results().slice(0, 3)));
      setTimeout(() => destroyRoom(room), 30000);
      return;
    }
    // close matches everyone has left
    if (room.players.every(p => !p.sock)) { if (!room.emptySince) room.emptySince = Date.now(); else if (Date.now() - room.emptySince > EMPTY_ROOM_MS) { console.log(`[${room.code}] abandoned`); destroyRoom(room); } }
    else room.emptySince = 0;
    const dt = performance.now() - t0; perf.ticks++; perf.ms += dt; if (dt > perf.max) perf.max = dt;
  } catch (e) {
    console.error(`[${room.code}] tick failed`, e);
    broadcast(room, 'busy', 'This match hit a server error and was stopped.');
    destroyRoom(room);
  }
}

const ipConns = new Map();          // ip -> live socket count (bot protection)
const MAX_CONNS_PER_IP = +process.env.MAX_CONNS_PER_IP || 6;
io.on('connection', sock => {
  const fwd = String(sock.handshake.headers['x-forwarded-for'] || '').split(',').map(s => s.trim()).filter(Boolean);
  const ip = fwd.length ? fwd[fwd.length - 1] : sock.handshake.address;
  const nConn = (ipConns.get(ip) || 0) + 1;
  if (nConn > MAX_CONNS_PER_IP) { sock.emit('busy', 'Too many connections from your network.'); sock.disconnect(true); return; }
  ipConns.set(ip, nConn);
  sock.on('disconnect', () => { const n = (ipConns.get(ip) || 1) - 1; if (n <= 0) ipConns.delete(ip); else ipConns.set(ip, n); });
  let room = null, me = null, cmds = 0, cmdWindow = Date.now();

  sock.on('join', data => {
    if (me || !data || typeof data !== 'object') return;
    const token = String(data.token || '').slice(0, 64);
    if (token.length < 8) return;
    // reconnect to a running match
    const old = byToken.get(token);
    if (old && rooms.get(old.code) === old) {
      const p = old.players.find(q => q.token === token);
      if (p) {
        const acct = accounts.userOf(sock.handshake);
        if (p.uid && (!acct || acct.id !== p.uid)) { sock.emit('busy', 'Sign in to the same account to rejoin.'); return; }
        if (p.sock && p.sock !== sock) p.sock.disconnect(true);
        p.sock = sock; room = old; me = p;
        if (room.phase === 'lobby') sendLobby(room); else if (room.sim) sendFull(room, p);
        return;
      }
    }
    const code = cleanCode(data.room);
    if (code) {
      room = rooms.get(code);
      if (room && room.phase !== 'lobby') { sock.emit('busy', 'That match has already started.'); room = null; return; }
      if (room && room.players.length >= MAX_PLAYERS) { sock.emit('busy', 'That room is full.'); room = null; return; }
      if (!room) { if (rooms.size >= MAX_ROOMS) { sock.emit('busy', 'The server is full right now. Try again in a minute.'); return; } room = makeRoom(code, false); }
    } else {
      room = [...rooms.values()].find(r => r.public && r.phase === 'lobby' && r.players.length < MAX_PLAYERS);
      if (!room) { if (rooms.size >= MAX_ROOMS) { sock.emit('busy', 'The server is full right now. Try again in a minute.'); return; } room = makeRoom(newCode(), true); }
    }
    const acct = accounts.userOf(sock.handshake);   // signed-in account (cookie), or null for guests
    me = { token, sock, name: '', col: '', pid: -1, uid: acct ? acct.id : null };
    me.name = uniqueName(room, cleanName(data.name), me);
    me.col = pickCol(room, cleanCol(data.col), me);
    room.players.push(me); byToken.set(token, room);
    updateCountdown(room); sendLobby(room);
  });

  sock.on('name', v => {
    if (!me || !room || room.phase !== 'lobby') return;
    me.name = uniqueName(room, cleanName(v), me); sendLobby(room);
  });

  sock.on('start', () => { if (me && room && room.phase === 'lobby' && room.players[0] === me) startMatch(room); });

  sock.on('c', (c, ack) => {
    if (typeof ack !== 'function') return;
    if (!me || !room || !room.sim || me.pid < 0 || !c || typeof c !== 'object') return ack({ r: 'x' });
    const now = Date.now();
    if (now - cmdWindow > 1000) { cmdWindow = now; cmds = 0; }
    if (++cmds > 15) return ack({ r: 'Slow down a little.' });
    try {
      if (c.t === 'spawn') return ack({ r: room.phase === 'pick' ? room.sim.spawn(me.pid, c.i) : 'The match has already started.' });
      if (room.phase !== 'play') return ack({ r: 'The match is not running.' });
      ack(room.sim.cmd(me.pid, c));
    } catch (e) { console.error(`[${room.code}] command failed`, c, e); ack({ r: 'x' }); }
  });

  if (DEV) sock.on('dev', n => { if (me && room && room.sim && me.pid >= 0) room.sim.devGold(me.pid, Math.min(1e9, +n || 0)); });

  sock.on('disconnect', () => {
    if (!me || !room) return;
    if (me.sock === sock) me.sock = null;
    if (room.phase === 'lobby') {
      room.players = room.players.filter(p => p !== me); byToken.delete(me.token);
      if (!room.players.length) destroyRoom(room); else { updateCountdown(room); sendLobby(room); }
    }
  });
});

server.listen(PORT, () => console.log(`Tilewars on http://localhost:${PORT}`));
process.on('uncaughtException', e => console.error('uncaught', e));
process.on('unhandledRejection', e => console.error('unhandled', e));
