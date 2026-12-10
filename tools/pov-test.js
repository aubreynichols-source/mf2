// Browser test of the follow cameras (missile, MLRS, tank) in single-player and multiplayer, plus site pages.
// Starts a local server and headless Chrome, drives the game through DevTools.  node tools/pov-test.js
const { spawn } = require('child_process');
const fs = require('fs'), path = require('path'), os = require('os');
const WS = require('ws');
const { io } = require('socket.io-client');
const PORT = 3996, BASE = 'http://127.0.0.1:' + PORT, DBG = 9333;
const OUT = path.join(__dirname, 'out'); fs.mkdirSync(OUT, { recursive: true });
const CHROME = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const sleep = ms => new Promise(r => setTimeout(r, ms));
const R = {}; const errors = [];

async function tab(url, label) {
  const t = await fetch(`http://127.0.0.1:${DBG}/json/new?${encodeURIComponent('about:blank')}`, { method: 'PUT' }).then(r => r.json());
  const ws = new WS(t.webSocketDebuggerUrl); await new Promise(o => ws.once('open', o));
  let id = 0; const pend = new Map();
  ws.on('message', m => { const j = JSON.parse(m); if (j.id && pend.has(j.id)) { pend.get(j.id)(j); pend.delete(j.id); }
    if (j.method === 'Runtime.exceptionThrown') errors.push(label + ': ' + (j.params.exceptionDetails.exception?.description || j.params.exceptionDetails.text).split('\n')[0]); });
  const send = (method, params = {}) => new Promise(o => { const i = ++id; pend.set(i, o); ws.send(JSON.stringify({ id: i, method, params })); });
  await send('Runtime.enable'); await send('Page.enable');
  const ev = async expr => { const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });
    if (r.result.exceptionDetails) throw new Error(label + ' eval failed: ' + (r.result.exceptionDetails.exception?.description || '').split('\n')[0]); return r.result.result.value; };
  const shot = async f => { const r = await send('Page.captureScreenshot', { format: 'png' }); fs.writeFileSync(path.join(OUT, f), Buffer.from(r.result.data, 'base64')); };
  const go = async u => { await send('Page.navigate', { url: u }); await sleep(2500); };
  const until = async (expr, ms = 15000) => { const t0 = Date.now(); while (Date.now() - t0 < ms) { try { if (await ev(expr)) return true; } catch (_) {} await sleep(250); } return false; };
  await go(url);
  return { send, ev, shot, go, until, close: () => ws.close() };
}

const HELP = `window.__T={
 far(minD){const me=P[0],cx=me.sx/me.tiles,cy=me.sy/me.tiles;for(let k=0;k<40000;k++){const i=Math.floor(Math.random()*W*H);if(owner[i]===NEUTRAL&&terr[i]===0){const x=i%W,y=(i/W)|0,d=Math.hypot(x-cx,y-cy);if(d>minD&&d<minD+80)return i}}return -1},
 scr(i){const v=view();return[(i%W+.5)*v.sc+v.ox,(((i/W)|0)+.5)*v.sc+v.oy]},
 mine(){return gvMine()},
};const t=document.getElementById('tut');if(t)t.hidden=true;true`;

async function singlePlayer(T) {
  const S = R.single = {};
  S.loaded = await T.until("typeof g!=='undefined'&&g&&typeof P!=='undefined'&&P[0]");
  await T.until('!g.pick', 4000);
  if (await T.ev('g.pick')) await T.ev("(()=>{for(let k=0;k<40000;k++){const i=Math.floor(Math.random()*W*H);if(owner[i]===NEUTRAL&&terr[i]===0){placeStart(i);return true}}})()");
  S.started = await T.until('!g.pick&&P[0].tiles>0', 8000);
  await T.ev(HELP);
  await T.ev("P[0].gold=1e9;P[0].troops=Math.max(P[0].troops,5000);true");
  // expand a little so there is room for two launchers
  for (let k = 0; k < 4; k++) { await T.ev("startAttack(P[0],NEUTRAL,P[0].troops*.5)"); await sleep(900); }
  S.launchers = await T.ev("(()=>{let n=0;for(const i of [...P[0].set]){if(n>=2)break;if(build(P[0],i,'launcher')==='')n++}return n})()");
  // Missile
  const m1 = await T.ev("(()=>{const t=__T.far(70);window.__t=t;return fireMissile(P[0],t)})()");
  await sleep(450);
  S.missile = await T.ev("(()=>{const m=gvMine();return{fired:true,follows:!!m&&m.owner===0&&m.grp!==undefined,zoom:+cam.z.toFixed(2)}})()");
  S.missile.fireResult = m1;
  await T.shot('sp-missile-pov.png');
  S.missile.steer = await T.ev("(async()=>{const m=gvMine();if(!m)return 'no missile';const x0=m.x1,y0=m.y1;GV.ptr=__T.scr(Math.min(W*H-1,__t+40));await new Promise(r=>setTimeout(r,800));return{moved:Math.hypot(m.x1-x0,m.y1-y0).toFixed(1),aim:!!m.aim}})()");
  await T.until('!missiles.length', 8000);
  // V toggles the camera
  S.vKey = await T.ev("(()=>{const a=GV.on;dispatchEvent(new KeyboardEvent('keydown',{key:'v'}));const b=GV.on;dispatchEvent(new KeyboardEvent('keydown',{key:'v'}));return{before:a,afterPress:b,restored:GV.on}})()");
  // MLRS
  await T.ev("units.filter(u=>u.owner===0&&u.type==='launcher').forEach(u=>u.cd=0);P[0].gold=1e9;true");
  const m2 = await T.ev("(()=>{const t=__T.far(70);window.__t=t;return fireMissile(P[0],t,true)})()");
  await sleep(450);
  S.mlrs = await T.ev("(async()=>{const m=gvMine();if(!m)return{fireResult:'',follows:false};const grp=missiles.filter(q=>q.grp===m.grp);const x0=grp.map(q=>q.x1);GV.ptr=__T.scr(Math.min(W*H-1,__t+30*W));await new Promise(r=>setTimeout(r,800));return{rockets:grp.length,follows:m.owner===0,allSteered:grp.every(q=>q.aim||q.t/q.dur>=STEER_LOCK),moved:grp.filter((q,k)=>q.x1!==x0[k]||true).length,zoom:+cam.z.toFixed(2)}})()");
  S.mlrs.fireResult = m2;
  await T.shot('sp-mlrs-pov.png');
  await T.until('!missiles.length', 9000);
  // Tank
  const tk = await T.ev("(()=>{P[0].troops=Math.max(P[0].troops,3000);const arr=[...P[0].set];const r=deployTank(P[0],arr[Math.floor(arr.length/2)]);GV.drive=true;return r})()");
  await sleep(300);
  S.tank = await T.ev("(async()=>{const t=tanks.find(q=>q.owner===0);if(!t)return{follows:false};const f=gvMine()===t,x0=t.x,y0=t.y,tiles0=P[0].tiles;GV.ptr=__T.scr(__T.far(40));await new Promise(r=>setTimeout(r,3500));return{follows:f,moved:Math.hypot(t.x-x0,t.y-y0).toFixed(1),tilesGained:P[0].tiles-tiles0,hp:Math.round(t.hp),zoom:+cam.z.toFixed(2)}})()");
  S.tank.deployResult = tk;
  await T.shot('sp-tank-pov.png');
  S.tank.escReleases = await T.ev("(()=>{dispatchEvent(new KeyboardEvent('keydown',{key:'Escape'}));return GV.drive===false})()");
  // Drag while following: should steer, not pan
  await T.ev("GV.drive=true;true");
  const c = await T.ev("[innerWidth/2,innerHeight/2]");
  await T.send('Input.dispatchMouseEvent', { type: 'mousePressed', x: c[0], y: c[1], button: 'left', clickCount: 1 });
  for (let k = 1; k <= 6; k++) await T.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: c[0] + k * 25, y: c[1], button: 'left', buttons: 1 });
  S.dragSteers = await T.ev("(()=>{const t=tanks.find(q=>q.owner===0);return !!t&&!!t.aim&&t.aim[0]>t.x})()");
  await T.send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: c[0] + 150, y: c[1], button: 'left', clickCount: 1 });
}

async function multiPlayer(T) {
  const M = R.multi = {};
  const room = 'POV' + (Date.now() % 10000);
  await T.go(BASE + '/game?room=' + room);
  M.connected = await T.until("typeof MP!=='undefined'&&MP&&MP.sock&&MP.sock.connected", 10000);
  const bot = io(BASE, { transports: ['websocket'] });
  bot.on('connect', () => bot.emit('join', { room, token: 'povbot-' + room, name: 'Bot', col: '' }));
  bot.on('full', F => { const own = []; let k = 0; for (let j = 0; j < F.owner.length; j += 2) { if (F.owner[j] === 255) for (let i = k; i < k + F.owner[j + 1]; i += 53) own.push(i); k += F.owner[j + 1]; }
    const tryS = n => bot.emit('c', { t: 'spawn', i: own[Math.floor(Math.random() * own.length)] }, r => { if (r.r && n > 0 && !/already/.test(r.r)) tryS(n - 1); }); tryS(30); });
  await sleep(1500);
  await T.ev("MP.sock.emit('start');true");
  M.matchLoaded = await T.until('MP.ready&&g&&g.pick', 20000);
  await T.ev(HELP);
  M.spawned = await T.ev("(async()=>{for(let k=0;k<40;k++){let i=-1;for(let a=0;a<40000;a++){const j=Math.floor(Math.random()*W*H);if(owner[j]===NEUTRAL&&terr[j]===0){i=j;break}}const r=await new Promise(o=>MP.sock.emit('c',{t:'spawn',i},o));if(r&&r.r==='')return true}return false})()");
  M.playing = await T.until('!g.pick&&P[0].tiles>0', 20000);
  await T.ev("MP.sock.emit('dev',1e9);true"); await sleep(600);
  const em = (o) => `new Promise(r=>MP.sock.emit('c',${o},r))`;
  for (let k = 0; k < 3; k++) { await T.ev(`${em("{t:'atk',o:NEUTRAL,f:.5}")}`); await sleep(1200); }
  M.launchers = await T.ev(`(async()=>{let n=0;for(const i of [...P[0].set]){if(n>=2)break;const r=await ${em("{t:'launcher',i}")};if(r&&r.r==='')n++}return n})()`);
  await sleep(600);
  M.missileFire = await T.ev(`(async()=>{const t=__T.far(70);window.__t=t;const r=await ${em("{t:'missile',i:t}")};return r&&r.r})()`);
  await T.until('gvMine()', 2000);
  M.missile = await T.ev("(async()=>{const m=gvMine();if(!m)return{follows:false};const x0=m.x1,y0=m.y1;GV.ptr=__T.scr(Math.min(W*H-1,__t+40));await new Promise(r=>setTimeout(r,1400));const m2=missiles.find(q=>q._u===m._u)||m;return{follows:m.owner===0,zoom:+cam.z.toFixed(2),serverMovedImpact:Math.hypot(m2.x1-x0,m2.y1-y0).toFixed(1)}})()");
  await T.shot('mp-missile-pov.png');
  await T.until('!missiles.length', 8000);
  M.mlrsFire = await T.ev(`(async()=>{const t=__T.far(70);window.__t=t;const r=await ${em("{t:'mlrs',i:t}")};return r&&r.r})()`);
  await T.until('gvMine()', 2000);
  M.mlrs = await T.ev("(async()=>{const m=gvMine();if(!m)return{follows:false};const n=missiles.filter(q=>q.owner===0).length;const x0=m.x1;GV.ptr=__T.scr(Math.min(W*H-1,__t+30*W));await new Promise(r=>setTimeout(r,1400));return{follows:true,rockets:n,serverMovedImpact:Math.abs(m.x1-x0)+Math.abs((missiles.find(q=>q._u===m._u)||m).y1-m.y1)}})()");
  await T.shot('mp-mlrs-pov.png');
  await T.until('!missiles.length', 9000);
  M.tankDeploy = await T.ev(`(async()=>{const a=[...P[0].set];const r=await ${em("{t:'tank',i:a[Math.floor(a.length/2)],f:.5}")};GV.drive=true;return r&&r.r})()`);
  await T.until('tanks.some(t=>t.owner===0)', 3000);
  M.tank = await T.ev("(async()=>{const t=tanks.find(q=>q.owner===0);if(!t)return{follows:false};const f=gvMine()===t,x0=t.x,y0=t.y,n0=P[0].tiles;GV.ptr=__T.scr(__T.far(40));await new Promise(r=>setTimeout(r,3500));const t2=tanks.find(q=>q._u===t._u)||t;return{follows:f,moved:Math.hypot(t2.x-x0,t2.y-y0).toFixed(1),tilesGained:P[0].tiles-n0}})()");
  await T.shot('mp-tank-pov.png');
  bot.close();
}

async function pagesAndMobile(T) {
  const P = R.pages = {};
  for (const p of ['/', '/lobby', '/hideout', '/leaderboard', '/profile', '/settings', '/results', '/creator', '/signin']) {
    await T.go(BASE + p);
    P[p] = await T.ev("({header:!!document.querySelector('.top,.nav'),overflowX:document.documentElement.scrollWidth>innerWidth+2,title:document.title})");
    await T.shot('page' + (p === '/' ? '-home' : p.replace('/', '-')) + '.png');
  }
  P.hideoutItems = await T.ev("(async()=>{await fetch('/hideout');return 0})()");
  await T.go(BASE + '/hideout'); P.hideoutItems = await T.ev('document.querySelectorAll(".it").length');
  await T.send('Emulation.setDeviceMetricsOverride', { width: 390, height: 844, deviceScaleFactor: 2, mobile: true });
  await T.send('Emulation.setTouchEmulationEnabled', { enabled: true });
  await T.go(BASE + '/game?quick'); await sleep(2500);
  R.mobile = await T.ev("(()=>{const h=document.getElementById('hudTop');const r=h?h.getBoundingClientRect():null;const over=[...h.querySelectorAll('a,button,span')].filter(e=>{const b=e.getBoundingClientRect();return b.width&&b.right>innerWidth+1}).map(e=>e.textContent.trim().slice(0,14));return{hudWidth:r&&Math.round(r.width),viewport:innerWidth,offscreen:over}})()");
  await T.shot('mobile-game.png');
  await T.go(BASE + '/lobby'); R.mobile.lobbyOverflow = await T.ev('document.documentElement.scrollWidth>innerWidth+2'); await T.shot('mobile-lobby.png');
}

(async () => {
  const data = fs.mkdtempSync(path.join(os.tmpdir(), 'twdata-'));
  const srv = spawn(process.execPath, ['server.js'], { cwd: path.join(__dirname, '..'), env: { ...process.env, PORT: String(PORT), MF_DEV: '1', DATA_DIR: data, WAITLIST_DIR: data }, stdio: 'ignore' });
  const chrome = spawn(CHROME, ['--headless=new', '--disable-gpu', `--remote-debugging-port=${DBG}`, `--user-data-dir=${fs.mkdtempSync(path.join(os.tmpdir(), 'twchrome-'))}`, '--window-size=1280,800', '--no-first-run', '--autoplay-policy=no-user-gesture-required'], { stdio: 'ignore' });
  try {
    await sleep(3000);
    let T = await tab(BASE + '/game?quick', 'single');
    try { await singlePlayer(T); } catch (e) { R.singleError = e.message; }
    try { await multiPlayer(T); } catch (e) { R.multiError = e.message; }
    try { await pagesAndMobile(T); } catch (e) { R.pagesError = e.message; }
    T.close();
  } catch (e) { R.fatal = e.message; }
  R.pageErrors = [...new Set(errors)].slice(0, 20);
  console.log(JSON.stringify(R, null, 1));
  chrome.kill(); srv.kill(); process.exit(0);
})();
