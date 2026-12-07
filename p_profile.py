from shell import page

css = r"""
.prof{display:flex;gap:20px;align-items:center;flex-wrap:wrap}
.av{width:84px;height:84px;border-radius:50%;display:grid;place-items:center;font:900 40px var(--display);color:var(--ink);background:var(--lime);flex-shrink:0;box-shadow:0 0 0 4px var(--bg),0 0 0 6px var(--bd)}
.stats{grid-template-columns:repeat(6,minmax(0,1fr));margin:26px 0}
.stats .card{padding:16px}
.wallet{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:16px;margin-bottom:26px}
.balbig{font:900 58px/1 var(--display);font-variant-numeric:tabular-nums}
.balbig small{font-size:24px;color:var(--mut);margin-left:8px}
.split{display:flex;gap:10px;margin-top:14px;flex-wrap:wrap}
.place{font:800 18px var(--display)}
.place.p1{color:var(--gold)}
.pos{color:var(--lime)}.neg{color:var(--red)}
@media(max-width:980px){.stats{grid-template-columns:repeat(3,minmax(0,1fr))}.wallet{grid-template-columns:minmax(0,1fr)}}
@media(max-width:520px){.stats{grid-template-columns:repeat(2,minmax(0,1fr))}}
"""

body = r"""
<div class="head"><div class="prof"><div class="av" id="av">C</div><div><p class="eyebrow">Commander</p><h1 id="pname">Commander</h1><p class="lede mono" id="paddr" style="margin-top:6px">No wallet connected</p></div></div>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="/settings">Edit profile</a><a class="btn" href="/login" id="connectBtn">Connect wallet</a></div></div>
<div class="sample">Your real balance and match history will come from the Moneyfront server. The numbers below show the layout.</div>

<div class="wallet">
 <section class="card" aria-label="Balance"><p class="lbl">Moneyfront balance</p><div class="balbig">2.415<small>SOL</small></div>
  <p class="mut" style="margin:8px 0 0">1.900 available · 0.515 locked in a running match</p>
  <div class="split"><a class="btn pri" href="/deposit">Deposit</a><a class="btn" href="/withdraw">Withdraw</a><a class="btn" href="/lobby">Find a match</a></div></section>
 <section class="card" aria-label="This season"><p class="lbl">Season 1 · rank</p><div class="balbig" style="color:var(--lime)">#142</div>
  <p class="mut" style="margin:8px 0 0">Top 8% of 1,870 ranked players · 6 days left in the season</p>
  <div class="split"><a class="btn" href="/leaderboard">View leaderboard</a></div></section>
</div>

<div class="grid stats">
 <div class="card"><p class="lbl">Matches</p><div class="num">47</div></div>
 <div class="card"><p class="lbl">Wins</p><div class="num">6</div></div>
 <div class="card"><p class="lbl">Win rate</p><div class="num">12.8%</div></div>
 <div class="card"><p class="lbl">Net SOL</p><div class="num pos">+3.27</div></div>
 <div class="card"><p class="lbl">Bounties taken</p><div class="num">58</div></div>
 <div class="card"><p class="lbl">Best match</p><div class="num">+2.31</div></div>
</div>

<div class="head" style="margin-bottom:14px"><h2 style="margin:0">Match history</h2>
 <div class="seg" role="group" aria-label="Filter" id="hf"><button class="on" data-v="all">All</button><button data-v="win">Wins</button><button data-v="paid">Paid</button><button data-v="free">Free</button></div></div>
<div class="tw"><table><thead><tr><th>When</th><th>Map</th><th class="r">Buy-in</th><th class="r">Place</th><th class="r">Land</th><th class="r">Bounties</th><th class="r">Result</th><th></th></tr></thead><tbody id="hist"></tbody></table></div>
"""

script = r"""
const H=[
 {d:'Today 09:41',m:'Iron Delta',b:.5,p:1,n:25,l:81.2,k:9,net:2.31},
 {d:'Today 08:57',m:'Coral Bay',b:0,p:4,n:19,l:12.4,k:2,net:0},
 {d:'Yesterday',m:'Thornwall',b:.5,p:7,n:25,l:5.1,k:1,net:-.21},
 {d:'Yesterday',m:'Lake Country',b:.1,p:2,n:24,l:31.0,k:5,net:.38},
 {d:'Dec 1',m:'Whiteout',b:1,p:12,n:22,l:0,k:0,net:-1},
 {d:'Nov 30',m:'Shattered Coast',b:.1,p:1,n:25,l:80.4,k:7,net:.86},
 {d:'Nov 30',m:'The Crossing',b:0,p:9,n:25,l:2.2,k:0,net:0},
];
let f='all';
function draw(){
 const L=H.filter(h=>f==='all'||(f==='win'&&h.p===1)||(f==='paid'&&h.b>0)||(f==='free'&&!h.b));
 $('#hist').innerHTML=L.map(h=>'<tr><td class="mut">'+h.d+'</td><td>'+h.m+'</td><td class="r mono">'+(h.b?h.b+' SOL':'Free')+'</td><td class="r"><span class="place'+(h.p===1?' p1':'')+'">#'+h.p+'</span><span class="mut"> / '+h.n+'</span></td><td class="r mono">'+h.l.toFixed(1)+'%</td><td class="r mono">'+h.k+'</td><td class="r mono '+(h.net>0?'pos':h.net<0?'neg':'mut')+'">'+(h.net>0?'+':'')+(h.b?h.net.toFixed(2)+' SOL':'–')+'</td><td><a href="/results" class="mut" style="font-size:13px">Details</a></td></tr>').join('')||'<tr><td colspan="8" class="mut">No matches here yet.</td></tr>';
}
$$('#hf button').forEach(b=>b.addEventListener('click',()=>{$$('#hf button').forEach(x=>x.classList.toggle('on',x===b));f=b.dataset.v;draw()}));
let name='Commander',w=null;try{name=localStorage.getItem('mf_name')||name;w=sessionStorage.getItem('mf_wallet')}catch(_){}
$('#pname').textContent=name;$('#av').textContent=name[0].toUpperCase();
try{const c=localStorage.getItem('mf_color');if(c)$('#av').style.background=c}catch(_){}
if(w){$('#paddr').textContent=w.slice(0,6)+'…'+w.slice(-6);$('#connectBtn').textContent='Change wallet'}
draw();
"""
page('moneyfront-profile.html', 'Moneyfront Profile', 'Profile', body, script, css)

# ---------------- Withdraw ----------------
wcss = r"""
.wd{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:20px;align-items:start}
.amt{display:flex;align-items:center;gap:10px;background:var(--bg2);border:1px solid var(--bd);border-radius:12px;padding:6px 16px}
.amt input{flex:1;min-width:0;background:transparent;border:0;color:var(--fg);font:800 44px/1.2 var(--display);padding:6px 0;outline:none}
.amt b{font:700 20px var(--display);color:var(--mut)}
.chips{display:flex;gap:8px;margin-top:10px}.chips button{flex:1;padding:8px 0;border-radius:8px;border:1px solid var(--bd);background:transparent;color:var(--fg);font:600 13px var(--body);cursor:pointer}.chips button:hover{border-color:var(--lime)}
.row{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-bottom:1px dashed var(--bd);font-size:14px}.row:last-child{border-bottom:0}.row span{color:var(--mut)}.row b{font:600 13.5px var(--mono);text-align:right;overflow-wrap:anywhere}
.step+.step{margin-top:22px;padding-top:22px;border-top:1px solid var(--bd)}
.err{color:var(--red);font-size:13px;min-height:20px;margin-top:8px}
.lock{margin-top:12px;padding:12px 14px;border-radius:10px;border:1px solid rgba(255,211,77,.35);background:rgba(255,211,77,.06);font-size:13px;color:#e8dcae}
.go{width:100%;margin-top:16px;padding:15px;font:800 19px var(--display);letter-spacing:.06em;text-transform:uppercase}
ol.how{margin:0;padding-left:18px;color:var(--mut);font-size:14px}ol.how li+li{margin-top:8px}ol.how b{color:var(--fg)}
@media(max-width:820px){.wd{grid-template-columns:minmax(0,1fr)}}
"""
wbody = r"""
<div class="head"><div><p class="eyebrow">Wallet</p><h1>Cash <em>out</em></h1><p class="lede">Send SOL from your Moneyfront balance back to your own wallet. Bounties you've won are withdrawable as soon as a match ends.</p></div></div>
<div class="wd">
<section class="card" aria-label="Withdraw">
 <div class="step"><p class="lbl" style="display:flex;justify-content:space-between"><label for="amt">1 · Amount</label><span class="mono" style="letter-spacing:0;text-transform:none">Available: <b id="avail">1.900</b> SOL <small class="mut">(sample)</small></span></p>
  <div class="amt"><input id="amt" inputmode="decimal" value="1" autocomplete="off" aria-describedby="err"><b>SOL</b></div>
  <div class="chips"><button type="button" data-f=".25">25%</button><button type="button" data-f=".5">50%</button><button type="button" data-f="1">All</button></div>
  <div class="err" id="err" role="alert"></div></div>
 <div class="step"><p class="lbl"><label for="to">2 · Send to</label></p>
  <input type="text" id="to" class="mono" placeholder="Your Solana wallet address" autocomplete="off" spellcheck="false">
  <p class="mut" style="font-size:12.5px;margin:6px 0 0">Defaults to the wallet you signed in with. Double-check it: transfers can't be reversed.</p></div>
 <div class="step"><p class="lbl">3 · Review</p>
  <div class="card" style="background:var(--bg2);padding:4px 16px">
   <div class="row"><span>Withdraw</span><b id="rA">1 SOL</b></div>
   <div class="row"><span>Moneyfront fee</span><b>0</b></div>
   <div class="row"><span>Network fee (paid by Moneyfront)</span><b>≈ 0.000005 SOL</b></div>
   <div class="row"><span>To</span><b id="rT">–</b></div>
   <div class="row"><span>You receive</span><b id="rR" style="color:var(--lime)">1 SOL</b></div>
  </div>
  <button class="btn pri go" id="go" type="button" disabled>Withdrawals open at launch</button>
  <div class="lock">Withdrawals are paid by the Moneyfront server once accounts go live. Nothing can be sent from this page yet.</div></div>
</section>
<aside class="grid">
 <section class="card"><p class="lbl">How withdrawals work</p><ol class="how"><li><b>Only to a wallet you control.</b> New addresses need a signed message from that wallet.</li><li><b>Locked funds stay put.</b> SOL in a running match unlocks when the match ends.</li><li><b>Usually under a minute.</b> One Solana transfer, visible on the explorer.</li></ol></section>
 <section class="card"><p class="lbl">Recent withdrawals</p><p class="mut" style="margin:0">None yet.</p></section>
</aside></div>
"""
wscript = r"""
const AV=1.9;
const b58=/^[1-9A-HJ-NP-Za-km-z]{32,44}$/;
try{const w=sessionStorage.getItem('mf_wallet');if(w)$('#to').value=w}catch(_){}
function up(){const a=parseFloat(String($('#amt').value).replace(',','.')),t=$('#to').value.trim();let e='';
 if(!(a>0))e='Enter an amount in SOL.';else if(a<.01)e='The minimum withdrawal is 0.01 SOL.';else if(a>AV)e='You have '+AV+' SOL available.';else if(t&&!b58.test(t))e='That doesn’t look like a Solana address.';
 $('#err').textContent=$('#amt').value?e:'';$('#rA').textContent=a>0?a+' SOL':'–';$('#rR').textContent=a>0?a+' SOL':'–';$('#rT').textContent=t&&b58.test(t)?t.slice(0,4)+'…'+t.slice(-4):'–'}
$$('.chips button').forEach(b=>b.addEventListener('click',()=>{$('#amt').value=+(AV*+b.dataset.f).toFixed(3);up()}));
$('#amt').addEventListener('input',up);$('#to').addEventListener('input',up);up();
"""
page('moneyfront-withdraw.html', 'Moneyfront Withdraw', 'Profile', wbody, wscript, wcss)
print('profile+withdraw ok')
