from shell import page
from p_lobby import MINIMAP_JS

NAMES_JS = r"""
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const HANDLES=['atlas.sol','kael','frostbyte','Vanta','mapsmith','Orrin','sable_x','redline','Juno','Pyre','ghostfleet','Tamsin','nullpoint','Brask','Lumen','hexwork','Ivo','Cassia','drift.sol','Mercer','Quill','Oberon','Tilde','wrenfire','Kestrel','Halberd','Nyx','Sorrel','Bram','Elio'];
"""

# ---------------- Leaderboard ----------------
lcss = r"""
.podium{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-bottom:26px;align-items:end}
.pod{text-align:center;padding:22px 16px;position:relative}
.pod .rk{font:900 64px/1 var(--display);color:var(--bg2);-webkit-text-stroke:1.5px var(--bd);position:absolute;top:10px;left:16px}
.pod .av{width:64px;height:64px;border-radius:50%;margin:0 auto 10px;display:grid;place-items:center;font:900 28px var(--display);color:var(--ink)}
.pod h3{margin:0;font:800 24px var(--display);text-transform:uppercase}
.pod .v{font:700 18px var(--mono);color:var(--lime);margin-top:6px}
.pod.g1{padding-top:34px;border-color:rgba(255,211,77,.45);background:linear-gradient(180deg,rgba(255,211,77,.07),var(--card) 60%)}
.pod.g1 .v{color:var(--gold)}
.ctl{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin-bottom:16px}
.ctl input{max-width:240px}
tr.me td{background:rgba(185,245,92,.07)}
tr.me td:first-child{box-shadow:inset 3px 0 0 var(--lime)}
.rank{font:800 17px var(--display);color:var(--mut);width:52px}
.trend{font-size:12px}.up{color:var(--lime)}.dn{color:var(--red)}
@media(max-width:640px){.podium{grid-template-columns:minmax(0,1fr)}.pod.g1{order:-1}}
"""
lbody = r"""
<div class="head"><div><p class="eyebrow">Season 1 · ends in 6 days</p><h1>The <em>leaderboard</em></h1><p class="lede">Ranked by what players earn in paid matches. Free practice matches don't count.</p></div>
 <div class="seg" role="group" aria-label="Period" id="per"><button class="on" data-v="season">This season</button><button data-v="week">This week</button><button data-v="all">All time</button></div></div>
<div class="sample">Rankings fill in from real paid matches once the server is live. These rows show the layout.</div>
<div class="podium" id="pod"></div>
<div class="ctl"><div class="seg" role="group" aria-label="Rank by" id="by"><button class="on" data-v="sol">SOL earned</button><button data-v="wins">Wins</button><button data-v="bounties">Bounties</button><button data-v="land">Best land %</button></div>
 <input type="text" id="q" placeholder="Find a player" aria-label="Find a player"></div>
<div class="tw"><table><thead><tr><th>#</th><th>Player</th><th class="r">SOL earned</th><th class="r">Wins</th><th class="r">Matches</th><th class="r">Bounties</th><th class="r">Best land</th><th class="r">Trend</th></tr></thead><tbody id="rows"></tbody></table></div>
"""
lscript = NAMES_JS + r"""
const COLS=['#e6194b','#f58231','#ffe119','#46e0e0','#f032e6','#3cb44b','#b49cff','#ff6f61','#2f80ed'];
function build(seed){const r=rng(seed);return HANDLES.map((n,i)=>{const m=20+Math.floor(r()*90),w=Math.floor(r()*m*.22);return{n,c:COLS[i%COLS.length],sol:+(r()*14+w*.8).toFixed(2),wins:w,m,b:Math.floor(r()*m*1.6),land:+(40+r()*60).toFixed(1),t:Math.floor(r()*9)-4}}).concat([{n:'You',c:'#2f80ed',sol:3.27,wins:6,m:47,b:58,land:81.2,t:2,me:1}])}
let per='season',by='sol',data=build(1);
const key={sol:'sol',wins:'wins',bounties:'b',land:'land'},fmtv=(p)=>by==='sol'?p.sol.toFixed(2)+' SOL':by==='wins'?p.wins+' wins':by==='bounties'?p.b+' bounties':p.land+'%';
function draw(){
 const s=[...data].sort((a,b)=>b[key[by]]-a[key[by]]),q=$('#q').value.trim().toLowerCase();
 const top=s.slice(0,3),ord=[1,0,2];
 $('#pod').innerHTML=ord.map(i=>{const p=top[i];return'<div class="card pod g'+(i+1)+'"><span class="rk">'+(i+1)+'</span><div class="av" style="background:'+p.c+'">'+p.n[0].toUpperCase()+'</div><h3></h3><div class="v">'+fmtv(p)+'</div><div class="mut" style="font-size:13px;margin-top:4px">'+p.m+' matches · '+p.wins+' wins</div></div>'}).join('');
 $$('#pod h3').forEach((h,k)=>h.textContent=top[ord[k]].n);
 const tb=$('#rows');tb.innerHTML='';
 s.forEach((p,i)=>{if(q&&!p.n.toLowerCase().includes(q))return;const tr=document.createElement('tr');if(p.me)tr.className='me';
  tr.innerHTML='<td class="rank">'+(i+1)+'</td><td><span class="sw" style="background:'+p.c+'"></span><b></b></td><td class="r mono">'+p.sol.toFixed(2)+'</td><td class="r mono">'+p.wins+'</td><td class="r mono">'+p.m+'</td><td class="r mono">'+p.b+'</td><td class="r mono">'+p.land+'%</td><td class="r trend '+(p.t>0?'up':p.t<0?'dn':'mut')+'">'+(p.t>0?'▲ '+p.t:p.t<0?'▼ '+(-p.t):'–')+'</td>';
  tr.querySelector('b').textContent=p.n;tb.appendChild(tr)});
 if(!tb.children.length)tb.innerHTML='<tr><td colspan="8" class="mut">No player matches that name.</td></tr>';
}
function seg(id,f){$$(id+' button').forEach(b=>b.addEventListener('click',()=>{$$(id+' button').forEach(x=>x.classList.toggle('on',x===b));f(b.dataset.v);draw()}))}
seg('#per',v=>{per=v;data=build(v==='season'?1:v==='week'?2:3)});seg('#by',v=>by=v);$('#q').addEventListener('input',draw);draw();
"""
page('moneyfront-leaderboard.html', 'Moneyfront Leaderboard', 'Leaderboard', lbody, lscript, lcss)

# ---------------- Match results ----------------
rcss = r"""
.hero{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:0;padding:0;overflow:hidden;margin-bottom:24px}
.hero canvas{width:100%;height:100%;min-height:260px;display:block}
.hero .hi{padding:26px;display:flex;flex-direction:column;gap:14px;justify-content:center}
.crown{font:900 46px/1 var(--display);text-transform:uppercase}
.crown em{font-style:normal;color:var(--gold)}
.meta{display:flex;gap:8px;flex-wrap:wrap}
.cols{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:16px}
.tl{list-style:none;margin:0;padding:0;position:relative}
.tl li{display:grid;grid-template-columns:56px minmax(0,1fr);gap:12px;padding:10px 0;border-bottom:1px solid var(--bd);font-size:14px}
.tl li:last-child{border:0}.tl time{font:600 12.5px var(--mono);color:var(--mut)}
.pos{color:var(--lime)}.neg{color:var(--red)}
tr.win td{background:rgba(255,211,77,.06)}
@media(max-width:860px){.hero,.cols{grid-template-columns:minmax(0,1fr)}}
"""
rbody = r"""
<div class="sample">Results pages are created automatically after every paid match. This one shows the layout.</div>
<section class="card hero" aria-label="Match summary">
 <canvas id="map" width="320" height="200" aria-label="Final map"></canvas>
 <div class="hi"><p class="eyebrow" style="margin:0">Match #20431 · Iron Delta · Large</p>
  <div class="crown"><em>atlas.sol</em> conquered the map</div>
  <div class="meta"><span class="pill ok">Victory at 80.4% land</span><span class="pill info">31:12</span><span class="pill warn">0.5 SOL buy-in</span></div>
  <div class="grid" style="grid-template-columns:repeat(3,minmax(0,1fr))"><div><p class="lbl">Players</p><div class="num">25</div></div><div><p class="lbl">Prize pool</p><div class="num">11.56</div></div><div><p class="lbl">Winner took</p><div class="num" style="color:var(--gold)">+4.62</div></div></div>
  <div style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn pri" id="share" type="button">Copy link</button><a class="btn" href="/lobby">Play again</a></div>
  <p class="mut" id="sm" role="status" style="margin:0;min-height:20px;font-size:13px"></p></div>
</section>
<div class="cols">
 <section><h2>Final standings</h2><div class="tw"><table><thead><tr><th>#</th><th>Player</th><th class="r">Land</th><th class="r">Bounties</th><th class="r">Out at</th><th class="r">Payout</th></tr></thead><tbody id="st"></tbody></table></div></section>
 <section><h2>How it went</h2><div class="card"><ul class="tl" id="tl"></ul></div></section>
</div>
"""
rscript = MINIMAP_JS + r"""
minimap($('#map'),11,8);
const S=[['atlas.sol','#e6194b',80.4,9,'–',4.62],['kael','#f58231',7.1,4,'–',2.31],['You','#2f80ed',5.3,3,'–',1.85],['frostbyte','#46e0e0',0,2,'28:40',.93],['Vanta','#f032e6',0,2,'26:05',.92],['mapsmith','#3cb44b',0,1,'21:13',.46],['Orrin','#ffe119',0,1,'18:52',.46],['redline','#b49cff',0,0,'14:30',0]];
$('#st').innerHTML=S.map((r,i)=>'<tr class="'+(i===0?'win':'')+'"><td class="mono">'+(i+1)+'</td><td><span class="sw" style="background:'+r[1]+'"></span>'+r[0]+'</td><td class="r mono">'+r[2].toFixed(1)+'%</td><td class="r mono">'+r[3]+'</td><td class="r mono mut">'+r[4]+'</td><td class="r mono '+(r[5]>0?'pos':'mut')+'">'+(r[5]>0?'+'+r[5].toFixed(2)+' SOL':'0')+'</td></tr>').join('')+'<tr><td colspan="6" class="mut">+ 17 more players</td></tr>';
const T=[['0:00','25 players dropped in on Iron Delta.'],['3:15','All open land taken. Peace period over.'],['8:42','kael wiped out two neighbours in the south.'],['14:30','redline eliminated by atlas.sol. First bounty taken.'],['21:13','atlas.sol launched the first missile.'],['26:05','Vanta eliminated by kael.'],['28:40','frostbyte eliminated by atlas.sol.'],['31:12','atlas.sol reached 80% of the land. Match over.']];
$('#tl').innerHTML=T.map(t=>'<li><time>'+t[0]+'</time><span>'+t[1]+'</span></li>').join('');
$('#share').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(location.href);$('#sm').textContent='Link copied.'}catch(_){$('#sm').textContent='Copy this page’s address from your browser to share it.'}});
"""
page('moneyfront-results.html', 'Iron Delta Results', '', rbody, rscript, rcss)

# ---------------- Terms / fair play / FAQ ----------------
tcss = r"""
.terms{display:grid;grid-template-columns:220px minmax(0,1fr);gap:40px;align-items:start}
.toc{position:sticky;top:90px;display:flex;flex-direction:column;gap:2px}
.toc a{padding:6px 10px;border-left:2px solid var(--bd);color:var(--mut);text-decoration:none;font-size:14px}.toc a:hover{color:var(--fg);border-color:var(--lime)}
.doc section{padding:26px 0;border-top:1px solid var(--bd);scroll-margin-top:80px}
.doc section:first-child{border-top:0;padding-top:0}
.doc p,.doc li{max-width:70ch;color:#cfd8cc}
.doc li+li{margin-top:6px}
details{border:1px solid var(--bd);border-radius:10px;background:var(--card);margin-bottom:8px}
summary{cursor:pointer;padding:14px 16px;font-weight:600;list-style:none;display:flex;justify-content:space-between;gap:12px}
summary::after{content:'+';color:var(--lime);font-weight:700}details[open] summary::after{content:'–'}
summary::-webkit-details-marker{display:none}
details p{padding:0 16px 14px;margin:0}
.draft{padding:12px 16px;border:1px solid rgba(255,138,122,.4);background:rgba(255,138,122,.06);border-radius:10px;color:#ffd0c8;font-size:13.5px;margin-bottom:26px}
@media(max-width:860px){.terms{grid-template-columns:minmax(0,1fr)}.toc{position:static;flex-direction:row;flex-wrap:wrap}.toc a{border-left:0;border-bottom:2px solid var(--bd)}}
"""
tbody = r"""
<div class="head"><div><p class="eyebrow">Rules</p><h1>Terms, fair play <em>&amp; FAQ</em></h1><p class="lede">Plain-language rules for playing Moneyfront with real SOL.</p></div></div>
<div class="draft"><b>Draft for legal review.</b> This text sets out how Moneyfront intends to work. It is not legal advice, and it must be reviewed by a lawyer in each country you launch in before any real funds are accepted.</div>
<div class="terms">
<nav class="toc" aria-label="On this page"><a href="#terms">Terms of service</a><a href="#eligible">Who can play</a><a href="#money">Buy-ins &amp; payouts</a><a href="#fair">Fair play</a><a href="#responsible">Responsible play</a><a href="#faq">FAQ</a></nav>
<div class="doc">
<section id="terms"><h2>Terms of service</h2>
<p>By creating an account or connecting a wallet you agree to these terms. Moneyfront is a skill-based strategy game. Match outcomes depend on player decisions; the map, spawn points and AI behaviour are generated fairly for every player in a match.</p>
<ul><li>You are responsible for your wallet, its keys and any transactions you approve.</li><li>Moneyfront never asks for your seed phrase or private key.</li><li>We may suspend accounts that break the fair-play rules below, and withhold winnings gained by breaking them.</li><li>We may change these terms. Changes take effect for matches started after they're posted.</li></ul></section>
<section id="eligible"><h2>Who can play</h2>
<ul><li>You must be at least 18, or the age of majority where you live, whichever is higher.</li><li>Paid matches are not available where skill-based games for money are restricted. The list of blocked regions will be published here before launch.</li><li>One account per person. Multiple accounts are not allowed.</li></ul></section>
<section id="money"><h2>Buy-ins &amp; payouts</h2>
<ul><li>Each buy-in is split: <b>92.5%</b> becomes your bounty in the match, <b>5%</b> goes to Moneyfront, and <b>2.5%</b> goes to the map creators' pool.</li><li>When a player conquers you, they take your bounty. When you conquer someone, you take theirs. The match winner keeps everything they've collected.</li><li>AI nations carry no money. Only human players have bounties.</li><li>Deposits have no Moneyfront fee. Withdrawals have no Moneyfront fee; Solana network fees are covered by Moneyfront.</li><li>If a match fails to start or the server fails mid-match, every buy-in in that match is refunded in full.</li></ul></section>
<section id="fair"><h2>Fair play</h2>
<p>Not allowed, and grounds for losing winnings and your account:</p>
<ul><li>Bots, scripts, macros or modified clients.</li><li>Running more than one account, or teaming up with your own second account.</li><li>Agreeing outside the game to throw a match or feed bounties to another player.</li><li>Exploiting bugs instead of reporting them.</li></ul>
<p>In-game alliances are part of the game and are allowed. Every paid match is logged so that disputes can be checked.</p></section>
<section id="responsible"><h2>Responsible play</h2>
<ul><li>Only play with money you can afford to lose.</li><li>You can set a daily deposit limit or take a break from paid matches in Settings. Limits take effect immediately; raising a limit takes 24 hours.</li><li>If playing for money stops being fun, take a break and talk to someone you trust.</li></ul></section>
<section id="faq"><h2>FAQ</h2>
<details><summary>Can I play without paying?</summary><p>Yes. Practice matches against the AI are always free, and some lobby matches have no buy-in.</p></details>
<details><summary>What happens to my bounty if I disconnect?</summary><p>Your nation stays on the map and keeps defending itself. If you're conquered while away, your bounty goes to the player who took you.</p></details>
<details><summary>How fast are withdrawals?</summary><p>Usually under a minute: one Solana transfer to your wallet. SOL in a running match unlocks when the match ends.</p></details>
<details><summary>How do map creators get paid?</summary><p>2.5% of every buy-in goes into a creator pool. It's shared between creators by how many minutes humans spend playing each creator's maps, and paid out weekly.</p></details>
<details><summary>Are the AI nations rigged?</summary><p>No. AI nations follow the same rules as players, carry no money, and can't be controlled by anyone. The full rules and numbers are on the game math page.</p></details>
<details><summary>Which wallets work?</summary><p>Phantom, Trust Wallet, Solflare, Backpack, and other Solana wallets.</p></details>
</section>
</div></div>
"""
page('moneyfront-terms.html', 'Moneyfront Terms', '', tbody, '', tcss)
print('board+results+terms ok')
