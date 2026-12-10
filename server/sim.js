// Runs the game's own rules headless. The match code is read straight out of public/game.html,
// so single-player and multiplayer can never drift apart.
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const html = fs.readFileSync(path.join(__dirname, '..', 'public', 'game.html'), 'utf8');
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
const gameSrc = scripts.sort((a, b) => b.length - a.length)[0];
const bridgeSrc = fs.readFileSync(path.join(__dirname, 'bridge.js'), 'utf8');
// Wrapped in a function so the game's variables are locals, not slow lookups on the sandbox's global object.
const script = new vm.Script('(function(){\n' + gameSrc + '\n' + bridgeSrc + '\n})();', { filename: 'game-sim.js' });

// A stand-in for every browser object: any property read, call or construction gives itself back.
function makeStub() {
  const f = function () {};
  const stub = new Proxy(f, {
    get(_t, k) {
      if (k === Symbol.toPrimitive) return () => 0;
      if (k === Symbol.iterator) return function* () {};
      if (k === 'length' || k === 'size') return 0;
      if (k === 'then') return undefined;
      return stub;
    },
    set() { return true; },
    apply() { return stub; },
    construct() { return stub; },
    has() { return false; },
  });
  return stub;
}

function createSim() {
  const stub = makeStub();
  const sandbox = {
    console, URLSearchParams, performance, MF_HEADLESS: true,
    document: stub, navigator: stub, Image: stub, Audio: stub,
    location: { search: '', hash: '', hostname: 'server', protocol: 'https:', pathname: '/game', origin: '' },
    localStorage: { getItem: () => null, setItem() {}, removeItem() {} },
    sessionStorage: { getItem: () => null, setItem() {}, removeItem() {} },
    innerWidth: 1280, innerHeight: 720, devicePixelRatio: 1,
    addEventListener() {}, removeEventListener() {},
    requestAnimationFrame() { return 0; }, cancelAnimationFrame() {},
    setTimeout() { return 0; }, clearTimeout() {}, setInterval() { return 0; }, clearInterval() {},
    crypto: require('crypto').webcrypto,
  };
  sandbox.window = sandbox; sandbox.self = sandbox; sandbox.globalThis = sandbox;
  const ctx = vm.createContext(sandbox);
  script.runInContext(ctx);
  return sandbox.MPX;
}

module.exports = { createSim };
