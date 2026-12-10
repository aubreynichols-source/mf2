// Headless check of MLRS salvos, steering and tanks through the server command path.
const s = require('../server/sim').createSim();
s.setup(2, ['a', 'b'], ['#111111', '#222222'], s.maps()[0]);
const unrle = a => { const o = []; for (let j = 0; j < a.length; j += 2) for (let k = 0; k < a[j + 1]; k++) o.push(a[j]); return o; };
let own = unrle(s.full().owner);
const open = []; own.forEach((v, i) => { if (v === 255) open.push(i); });
for (const pid of [0, 1]) for (let t = 0; t < 400; t++) if (s.spawn(pid, open[Math.floor(Math.random() * open.length)]) === '') break;
s.begin(); s.devGold(0, 1e9);
for (let t = 0; t < 400; t++) s.step();
own = unrle(s.full().owner);
const mine = [], theirs = []; own.forEach((v, i) => { if (v === 0) mine.push(i); if (v === 1) theirs.push(i); });
let launcher = false; for (const i of mine) if (s.cmd(0, { t: 'launcher', i }).r === '') { launcher = true; break; }
const salvo = s.cmd(0, { t: 'mlrs', i: theirs[Math.floor(theirs.length / 2)] });
const rockets = s.full().snap.L.missiles.ids.length;
const steerM = s.cmd(0, { t: 'steer', x: 10, y: 10 });
for (let t = 0; t < 80; t++) s.step();
const tank = s.cmd(0, { t: 'tank', i: mine[Math.floor(mine.length / 2)], f: 0.5 });
const W = s.full().snap; const before = unrle(s.full().owner).filter(v => v === 0).length;
const tgt = theirs[Math.floor(theirs.length / 2)], w = Math.round(Math.sqrt(own.length * 2)); // rough width guess not needed: use map W from setup
const info = s.setup ? null : null;
const F = s.full(); const MW = Math.round(F.terr.reduce((n, v, k) => k % 2 ? n + v : n, 0) / 1);
const steerT = s.cmd(0, { t: 'steer', x: 0, y: 0 });
for (let t = 0; t < 150; t++) s.step();
const after = unrle(s.full().owner).filter(v => v === 0).length;
const tanks = s.full().snap.L.tanks;
console.log(JSON.stringify({ launcher, salvo, rockets, steerM, tank, steerT, tanksAlive: tanks.ids.length, tileDelta: after - before, tankState: Object.values(tanks.d)[0] || null }));
