// Builds the Twitter/X kit: avatar, banner, 3 promo posts, and a review page.
// Flat colour, real hex-map art, no glows or gradients, so nothing looks generated.
const fs = require('fs');
const path = require('path');
const OUT = path.join(__dirname, 'social');
fs.mkdirSync(OUT, { recursive: true });

const C = { bg: '#0a0f0c', ink: '#07110d', fg: '#edf1e6', mut: '#7a8d82', lime: '#b9f55c', red: '#e6194b', blue: '#2f80ed', orange: '#f58231', purple: '#911eb4', teal: '#3cbea0', sand: '#d9cfa8' };
const NATIONS = [C.blue, C.red, C.orange, C.purple, C.teal];
const HEAD = `font-family='Barlow Condensed, Impact, Arial Narrow, sans-serif' font-weight='900'`;
const BODY = `font-family='DM Sans, Arial, sans-serif' font-weight='700'`;

// Seeded random so the art is the same every run
function rng(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }

// A hex map that looks like a real mid-game board: blobs of nations, neutral land, water
function hexMap(w, h, size, seed, opts = {}) {
  const r = rng(seed);
  const hw = size * Math.sqrt(3), rowH = size * 1.5;
  const cols = Math.ceil(w / hw) + 2, rows = Math.ceil(h / rowH) + 2;
  const owners = opts.owners || NATIONS;
  const seeds = owners.map(() => [r() * cols, r() * rows]);
  const winner = opts.winner; // index that owns most of the board
  let out = '';
  for (let y = -1; y < rows; y++) for (let x = -1; x < cols; x++) {
    const cx = x * hw + (y & 1 ? hw / 2 : 0), cy = y * rowH;
    const wave = Math.sin(x * 0.45 + seed) + Math.cos(y * 0.6 + seed * 2);
    let fill;
    if (wave < -1.25) fill = '#16384a';
    else {
      let best = 0, bd = 1e9;
      seeds.forEach((s, i) => { const d = (x - s[0]) ** 2 + (y - s[1]) ** 2 * 1.3 * (i === winner ? 0.25 : 1); if (d < bd) { bd = d; best = i; } });
      fill = bd > (opts.reach || 30) ? '#33402f' : owners[best];
    }
    const p = [];
    for (let k = 0; k < 6; k++) { const a = Math.PI / 180 * (60 * k - 30); p.push((cx + (size - 1.5) * Math.cos(a)).toFixed(1) + ',' + (cy + (size - 1.5) * Math.sin(a)).toFixed(1)); }
    out += `<polygon points='${p.join(' ')}' fill='${fill}'/>`;
  }
  return `<g opacity='${opts.opacity || 1}'>${out}</g>`;
}

const svg = (w, h, body) => `<svg xmlns='http://www.w3.org/2000/svg' width='${w}' height='${h}' viewBox='0 0 ${w} ${h}'>${body}</svg>`;
const logo = (x, y, s) => `<g transform='translate(${x} ${y}) skewX(-8)'><rect width='${s}' height='${s}' fill='${C.lime}'/><polygon fill='${C.ink}' points='${[[.18,.17],[.82,.17],[.82,.35],[.6,.35],[.6,.85],[.4,.85],[.4,.35],[.18,.35]].map(([a,b]) => (a*s).toFixed(1)+','+(b*s).toFixed(1)).join(' ')}'/></g>`;
// Torn-ticket / chip-style stamp, slightly rotated so it feels printed, not rendered
const stamp = (x, y, rot, text, size = 30) => `<g transform='translate(${x} ${y}) rotate(${rot})'><rect x='-12' y='${-size - 6}' width='${text.length * size * 0.62 + 24}' height='${size + 20}' fill='none' stroke='${C.lime}' stroke-width='4'/><text x='0' y='0' ${BODY} font-size='${size}' letter-spacing='3' fill='${C.lime}'>${text}</text></g>`;

const files = {};

// 1. Avatar 400x400: just the mark on a slice of real board. Reads at 48px.
files['avatar-400.svg'] = svg(400, 400,
  `<rect width='400' height='400' fill='${C.bg}'/>` + hexMap(400, 400, 22, 7, { opacity: 0.35 }) +
  `<rect x='60' y='60' width='280' height='280' fill='${C.bg}' opacity='.0'/>` + logo(85, 80, 240));

// 2. Banner 1500x500: the board on the right, words on the left. Avatar sits bottom-left, so keep it clear.
files['banner-1500x500.svg'] = svg(1500, 500,
  `<rect width='1500' height='500' fill='${C.bg}'/>` +
  `<g transform='translate(640 0)'>${hexMap(860, 500, 26, 3, { winner: 0 })}</g>` +
  `<polygon points='560,0 760,0 640,500 440,500' fill='${C.bg}'/><rect width='560' height='500' fill='${C.bg}'/>` +
  `<text x='70' y='190' ${HEAD} font-size='130' fill='${C.fg}'>TILE<tspan fill='${C.lime}'>WARS</tspan></text>` +
  `<text x='74' y='245' ${BODY} font-size='28' fill='${C.mut}'>20 players. One map. Nobody shares.</text>` +
  stamp(86, 330, -3, 'PLAY FREE · TILEWARS.XYZ', 26));

// 3. Promo posts 1600x900
files['post-1-table-open.svg'] = svg(1600, 900,
  `<rect width='1600' height='900' fill='${C.bg}'/>` + `<g transform='translate(800 0)'>${hexMap(800, 900, 34, 11)}</g>` +
  `<rect x='740' width='120' height='900' fill='${C.bg}' transform='skewX(-6)'/>` +
  `<text x='90' y='170' ${BODY} font-size='30' letter-spacing='6' fill='${C.lime}'>THE TABLE IS OPEN</text>` +
  `<text x='84' y='360' ${HEAD} font-size='210' fill='${C.fg}'>20 SEATS.</text>` +
  `<text x='84' y='560' ${HEAD} font-size='210' fill='${C.lime}'>1 WINNER.</text>` +
  `<text x='90' y='650' ${BODY} font-size='34' fill='${C.mut}'>Grab land. Raise an army. Take theirs.</text>` +
  stamp(102, 790, -2, 'SIT DOWN FREE · TILEWARS.XYZ', 30));

files['post-2-odds.svg'] = svg(1600, 900,
  `<rect width='1600' height='900' fill='${C.lime}'/>` +
  `<text x='800' y='150' text-anchor='middle' ${BODY} font-size='34' letter-spacing='10' fill='${C.ink}'>YOUR ODDS TONIGHT</text>` +
  `<text x='800' y='560' text-anchor='middle' ${HEAD} font-size='440' fill='${C.ink}'>1 IN 20</text>` +
  `<text x='800' y='660' text-anchor='middle' ${BODY} font-size='38' fill='${C.ink}'>Unless you play smarter than the other 19.</text>` +
  `<rect x='560' y='720' width='480' height='86' fill='${C.ink}'/><text x='800' y='777' text-anchor='middle' ${BODY} font-size='32' letter-spacing='4' fill='${C.lime}'>TILEWARS.XYZ</text>`);

files['post-3-last-standing.svg'] = svg(1600, 900,
  `<rect width='1600' height='900' fill='${C.bg}'/>` + hexMap(1600, 900, 30, 21, { winner: 0, reach: 200, owners: [C.blue, C.red, C.purple] }) +
  `<rect x='0' y='250' width='1600' height='400' fill='${C.bg}' opacity='.92'/>` +
  `<text x='800' y='400' text-anchor='middle' ${HEAD} font-size='150' fill='${C.fg}'>HOUSE ALWAYS WINS.</text>` +
  `<text x='800' y='540' text-anchor='middle' ${HEAD} font-size='150' fill='${C.lime}'>BE THE HOUSE.</text>` +
  `<text x='800' y='610' text-anchor='middle' ${BODY} font-size='30' fill='${C.mut}'>Hold 80% of the map and it all pays out to you. Free in your browser.</text>` +
  stamp(610, 800, 0, 'TILEWARS.XYZ', 40));

for (const [n, s] of Object.entries(files)) fs.writeFileSync(path.join(OUT, n), s);

// Review page: shows each asset at real size plus how it sits on a profile
const card = (n, note) => `<section><h2>${n}</h2><p>${note}</p><img src='${n}'></section>`;
fs.writeFileSync(path.join(OUT, 'review.html'), `<!doctype html><meta charset='utf-8'><title>Tilewars X kit</title>
<link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@900&family=DM+Sans:wght@400;700&display=swap'>
<style>body{background:#15181a;color:#ddd;font:15px DM Sans,sans-serif;max-width:1640px;margin:0 auto;padding:30px}h1{font:900 40px Barlow Condensed}section{margin:40px 0}img{max-width:100%;display:block;border:1px solid #333}h2{font-size:16px;margin:0}p{color:#888;margin:4px 0 12px}
.prof{position:relative;max-width:1500px;background:#000}.prof .av{position:absolute;left:24px;bottom:-60px;width:134px;border:4px solid #000;border-radius:50%}.sm{display:flex;gap:16px;align-items:end}.sm img{border-radius:50%}</style>
<h1>Tilewars · X / Twitter kit</h1>
<section><h2>Profile preview</h2><p>Banner with the round avatar crop on top, the way X shows it.</p><div class='prof'><img src='banner-1500x500.svg'><img class='av' src='avatar-400.svg'></div></section>
<section style='margin-top:90px'><h2>Avatar at feed sizes</h2><div class='sm'><img src='avatar-400.svg' width='200'><img src='avatar-400.svg' width='48'><img src='avatar-400.svg' width='32'></div></section>
${card('post-1-table-open.svg', 'Launch post. Copy: The table is open. 20 seats, one walks away with the map. Free: tilewars.xyz')}
${card('post-2-odds.svg', 'Scroll-stopper. Copy: Your odds tonight are 1 in 20. Improve them. tilewars.xyz')}
${card('post-3-last-standing.svg', 'Closer. Copy: The house always wins. So take the house. tilewars.xyz')}
`);
console.log('wrote', Object.keys(files).length + 1, 'files to', OUT);
