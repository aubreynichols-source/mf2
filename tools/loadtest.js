// Load test: N fake players in one room for S seconds.   node tools/loadtest.js [N=20] [S=60] [url]
const { io } = require('socket.io-client');
const N = +process.argv[2] || 20, SECS = +process.argv[3] || 60, URL = process.argv[4] || 'http://127.0.0.1:3000';
const room = 'LT' + (Date.now() % 100000);
let bytes = 0, snaps = 0, errors = 0, started = 0, acks = 0, ackMs = 0;
const clients = [];
function rleNeutral(F) { const out = []; let k = 0; for (let j = 0; j < F.owner.length; j += 2) { if (F.owner[j] === 255) for (let i = k; i < k + F.owner[j + 1]; i += 97) out.push(i); k += F.owner[j + 1]; } return out; }
for (let n = 0; n < N; n++) {
  const s = io(URL, { transports: ['websocket'] });
  clients.push(s);
  s.on('connect', () => s.emit('join', { room, token: 'loadtest-' + n + '-' + room, name: 'Bot' + n, col: '' }));
  s.on('connect_error', () => errors++);
  s.on('lobby', L => { if (n === 0 && L.players.length === N && !started) { started = 1; s.emit('start'); } });
  s.on('full', F => {
    const open = rleNeutral(F);
    const trySpawn = (left) => s.emit('c', { t: 'spawn', i: open[Math.floor(Math.random() * open.length)] }, r => { if (r.r && left > 0 && !/already/.test(r.r)) trySpawn(left - 1); });
    trySpawn(20);
    setInterval(() => { const t = Date.now(); s.emit('c', { t: 'atk', o: 255, f: 0.5 }, () => { acks++; ackMs += Date.now() - t; }); }, 2000 + n * 37);
  });
  s.on('s', S => { snaps++; bytes += JSON.stringify(S).length; });
  s.on('busy', m => { errors++; console.log('busy:', m); });
}
setTimeout(async () => {
  const h = await fetch(URL + '/healthz').then(r => r.json()).catch(() => ({}));
  console.log(JSON.stringify({ players: N, seconds: SECS, errors, snapsPerClientPerSec: +(snaps / N / SECS).toFixed(2), kbPerClientPerSec: +(bytes / N / SECS / 1024).toFixed(1), commandRoundTripMs: acks ? Math.round(ackMs / acks) : null, server: h }));
  clients.forEach(c => c.close()); process.exit(0);
}, SECS * 1000);
