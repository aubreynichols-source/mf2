// Headless check that a guided missile can be steered through the server command path.
const s = require('../server/sim').createSim();
const maps = s.maps(); s.setup(2, ['a', 'b'], ['#111111', '#222222'], maps[0]);
const unrle = a => { const o = []; for (let j = 0; j < a.length; j += 2) for (let k = 0; k < a[j + 1]; k++) o.push(a[j]); return o; };
let F = s.full(), own = unrle(F.owner), N = own.length, neutral = own[0] === 255 ? 255 : Math.max(...own.filter(v => v !== 255 ? false : true).concat(255));
const open = []; own.forEach((v, i) => { if (v === 255) open.push(i); });
for (const pid of [0, 1]) for (let t = 0; t < 400; t++) { if (s.spawn(pid, open[Math.floor(Math.random() * open.length)]) === '') break; }
s.begin(); s.devGold(0, 1e9);
for (let t = 0; t < 400; t++) s.step();
own = unrle(s.full().owner);
const mine = [], theirs = []; own.forEach((v, i) => { if (v === 0) mine.push(i); if (v === 1) theirs.push(i); });
let built = 'none'; for (const i of mine) { const r = s.cmd(0, { t: 'launcher', i }).r; if (r === '') { built = i; break; } }
const fire = s.cmd(0, { t: 'missile', i: theirs[Math.floor(theirs.length / 2)] });
s.snap();
const steer = s.cmd(0, { t: 'steer', x: 5, y: 5 });
for (let t = 0; t < 8; t++) s.step();
const S = s.snap(), d = S.L.missiles.d;
console.log(JSON.stringify({ tiles0: mine.length, tiles1: theirs.length, launcher: built, fire, steer, missileDelta: d }));
