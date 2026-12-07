from shell import page

css = r"""
.dep{max-width:560px;margin:0 auto}
.dep h1{text-align:center}
.dep .lede{text-align:center;margin:10px auto 26px}
.box{padding:0;overflow:hidden}
.amt{padding:26px 24px 18px;text-align:center;border-bottom:1px solid var(--bd)}
.amt .in{display:flex;align-items:baseline;justify-content:center;gap:10px}
.amt input{width:5.5ch;min-width:0;background:transparent;border:0;color:var(--fg);font:900 72px/1 var(--display);text-align:right;outline:none;padding:0}
.amt .unit{font:800 30px var(--display);color:var(--mut)}
.chips{display:flex;gap:8px;justify-content:center;margin-top:14px;flex-wrap:wrap}
.chip{padding:7px 14px;border-radius:20px;border:1px solid var(--bd);background:transparent;color:var(--fg);font:600 13px var(--body);cursor:pointer}
.chip:hover{border-color:var(--lime)}.chip.on{background:var(--lime);color:var(--ink);border-color:var(--lime)}
.err{color:var(--red);font-size:13px;min-height:18px;margin-top:10px}
.wal{padding:18px 24px;border-bottom:1px solid var(--bd)}
.wl{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.wb{display:flex;flex-direction:column;align-items:center;gap:6px;padding:12px 6px;border-radius:12px;border:1px solid var(--bd);background:var(--bg2);color:var(--fg);font:600 12.5px var(--body);cursor:pointer}
.wb:hover{border-color:var(--lime)}
.wb i{width:34px;height:34px;border-radius:9px;display:grid;place-items:center;font:700 16px var(--body);font-style:normal;color:#fff;overflow:hidden}
.wb i img{width:34px;height:34px}
.wb small{font-size:10.5px;color:var(--mut);font-weight:600}.wb small.ok{color:var(--lime)}
.who{display:flex;align-items:center;gap:12px}
.who .dot{width:10px;height:10px;border-radius:50%;background:var(--lime);box-shadow:0 0 0 4px rgba(185,245,92,.15);flex-shrink:0}
.who code{font:600 14px var(--mono)}.who .wbal{margin-left:auto;font:600 13px var(--mono);color:var(--mut)}
.who button{background:none;border:0;color:var(--mut);text-decoration:underline;font:500 12.5px var(--body);cursor:pointer;padding:0}
.sum{padding:16px 24px;display:grid;gap:8px;font-size:14px}
.sum div{display:flex;justify-content:space-between;gap:12px}.sum span{color:var(--mut)}.sum b{font:600 13.5px var(--mono)}
.sum .tot b{color:var(--lime);font-size:15px}
.cta{padding:0 24px 22px}
.go{width:100%;padding:16px;font:800 20px var(--display);letter-spacing:.06em;text-transform:uppercase}
.status{font-size:13.5px;min-height:20px;margin-top:10px;text-align:center;color:var(--mut)}
.status.ok{color:var(--lime)}.status.bad{color:var(--red)}
.lock{margin:12px 0 0;font-size:12.5px;color:#e6dbb0;text-align:center}
.below{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px;margin-top:20px}
.hist{list-style:none;margin:0;padding:0;font-size:13.5px}.hist li{display:flex;justify-content:space-between;gap:10px;padding:8px 0;border-bottom:1px solid var(--bd)}.hist li:last-child{border:0}
.hist a{color:var(--sea);font:500 12px var(--mono);text-decoration:none}
.trust{list-style:none;margin:0;padding:0;display:grid;gap:10px;font-size:13.5px;color:var(--mut)}.trust b{color:var(--fg)}
@media(max-width:560px){.wl{grid-template-columns:repeat(2,minmax(0,1fr))}.below{grid-template-columns:minmax(0,1fr)}.amt input{font-size:60px}}
"""

body = r"""
<div class="dep">
 <p class="eyebrow" style="text-align:center">Deposit · <span id="net">Devnet test SOL</span></p>
 <h1>Fund your <em>war chest</em></h1>
 <p class="lede">Send SOL from your own wallet to your Moneyfront balance. Your wallet shows the exact amount before anything moves.</p>
 <section class="card box" aria-label="Deposit">
  <div class="amt"><label class="lbl" for="amount">Amount</label>
   <div class="in"><input id="amount" inputmode="decimal" autocomplete="off" value="0.5" aria-describedby="err"><span class="unit">SOL</span></div>
   <div class="chips" role="group" aria-label="Quick amounts"><button class="chip" type="button" data-v="0.1">0.1</button><button class="chip" type="button" data-v="0.5">0.5</button><button class="chip" type="button" data-v="1">1</button><button class="chip" type="button" data-v="5">5</button><button class="chip" type="button" data-v="max">Max</button></div>
   <div class="err" id="err" role="alert"></div></div>
  <div class="wal"><p class="lbl">From wallet</p>
   <div class="wl" id="pick">
    <button class="wb" data-w="phantom" type="button"><i style="background:#ab9ff2">P</i>Phantom<small data-t="phantom">…</small></button>
    <button class="wb" data-w="trust" type="button"><i style="background:#3375bb">T</i>Trust<small data-t="trust">…</small></button>
    <button class="wb" data-w="solflare" type="button"><i style="background:#fc5c38">S</i>Solflare<small data-t="solflare">…</small></button>
    <button class="wb" data-w="backpack" type="button"><i style="background:#e33e3f">B</i>Backpack<small data-t="backpack">…</small></button>
   </div>
   <div class="who" id="on" hidden><span class="dot"></span><code id="addr"></code><span class="wbal" id="wbal">…</span><button id="chg" type="button">Change</button></div></div>
  <div class="sum"><div><span>Network fee</span><b>≈ 0.000005 SOL</b></div><div><span>Moneyfront fee</span><b>0</b></div><div class="tot"><span>Added to your balance</span><b id="get">0.5 SOL</b></div></div>
  <div class="cta"><button class="btn pri go" id="go" type="button" disabled>Choose a wallet</button>
   <div class="status" id="status" role="status" aria-live="polite"></div>
   <p class="lock" id="lock" hidden>Deposits switch on when the Moneyfront treasury address is set. Nothing can be sent yet.</p></div>
 </section>
 <div class="below">
  <section class="card"><p class="lbl">Recent deposits</p><ul class="hist" id="hist"><li class="mut">None yet</li></ul></section>
  <section class="card"><p class="lbl">Safe by design</p><ul class="trust"><li><b>Your keys stay yours.</b> We never ask for a seed phrase.</li><li><b>One plain transfer</b>, visible on the Solana explorer.</li><li><b>No deposit fee.</b> Only the tiny network fee.</li></ul></section>
 </div>
</div>
"""

script = r"""
// ---- Config: set before going live ----
const CLUSTER='devnet',RPC_URL='https://api.devnet.solana.com',TREASURY='',MIN_SOL=0.05,FEE_RESERVE=0.001;
const W3=window.solanaWeb3,isMobile=/Android|iPhone|iPad|iPod/i.test(navigator.userAgent);
const explorer=sig=>'https://explorer.solana.com/tx/'+sig+(CLUSTER==='mainnet-beta'?'':'?cluster='+CLUSTER);
let provider=null,walletName='',addr=null,walletSol=null,busy=false;
$('#net').textContent=CLUSTER==='mainnet-beta'?'Mainnet':'Devnet test SOL';
const providers={
 phantom:()=>(window.phantom&&window.phantom.solana&&window.phantom.solana.isPhantom)?window.phantom.solana:null,
 trust:()=>(window.trustwallet&&window.trustwallet.solana)||(window.trustWallet&&window.trustWallet.solana)||(window.solana&&(window.solana.isTrust||window.solana.isTrustWallet)?window.solana:null),
 solflare:()=>(window.solflare&&window.solflare.isSolflare)?window.solflare:null,
 backpack:()=>(window.backpack&&window.backpack.solana)||null};
const names={phantom:'Phantom',trust:'Trust Wallet',solflare:'Solflare',backpack:'Backpack'};
const deep={phantom:u=>'https://phantom.app/ul/browse/'+encodeURIComponent(u)+'?ref='+encodeURIComponent(location.origin),trust:u=>'https://link.trustwallet.com/open_url?coin_id=501&url='+encodeURIComponent(u)};
// official icons come from the installed wallet itself (Wallet Standard)
const std=new Map();
function reg(w){if(w&&w.name&&w.icon){std.set(w.name.toLowerCase(),w);logos()}}
addEventListener('wallet-standard:register-wallet',e=>{try{e.detail({register:reg})}catch(_){}});
function logos(){$$('.wb').forEach(b=>{const k=b.dataset.w;let src=null;for(const[n,w]of std)if(n.includes(k))src=w.icon;const i=b.querySelector('i');if(src&&!i.querySelector('img')){const im=document.createElement('img');im.src=src;im.alt='';i.textContent='';i.style.background='transparent';i.appendChild(im)}})}
function tags(){for(const k in providers){const el=document.querySelector('[data-t='+k+']'),ok=!!providers[k]();el.textContent=ok?'Detected':isMobile&&deep[k]?'Open app':'Not installed';el.className=ok?'ok':''}logos()}
const short=a=>a.slice(0,4)+'…'+a.slice(-4);
function status(t,k,html){const s=$('#status');s.className='status'+(k?' '+k:'');html?s.innerHTML=t:s.textContent=t}
const amount=()=>{const v=parseFloat(String($('#amount').value).replace(',','.'));return isFinite(v)?v:NaN};
function validate(){const a=amount();if(!(a>0))return'Enter an amount in SOL.';if(a<MIN_SOL)return'The minimum deposit is '+MIN_SOL+' SOL.';if(!/^\d*([.,]\d{0,9})?$/.test($('#amount').value.trim()))return'Use at most 9 decimal places.';if(walletSol!==null&&a>walletSol-FEE_RESERVE)return'Your wallet has '+walletSol.toFixed(4)+' SOL. Leave a little for the fee.';return''}
function update(){const a=amount(),e=validate(),g=$('#go');
 $('#get').textContent=a>0?a+' SOL':'–';$('#err').textContent=$('#amount').value?e:'';
 $$('.chip').forEach(c=>c.classList.toggle('on',c.dataset.v!=='max'&&parseFloat(c.dataset.v)===a));
 $('#lock').hidden=!!TREASURY;
 if(!addr){g.disabled=true;g.textContent='Choose a wallet'}else if(!TREASURY){g.disabled=true;g.textContent='Deposits switch on at launch'}else if(!W3){g.disabled=true;g.textContent='Solana library missing'}else if(e){g.disabled=true;g.textContent='Deposit'}else{g.disabled=busy;g.textContent=busy?'Waiting for wallet…':'Deposit '+a+' SOL'}
 const w=$('#amount');w.style.width=Math.max(2,String(w.value).length+.5)+'ch'}
async function connect(k){const p=providers[k]();
 if(!p){if(isMobile&&deep[k]){location.href=deep[k](location.href);return}status(names[k]+' isn’t installed in this browser.','bad');return}
 try{status('Approve the connection in '+names[k]+'…');const r=await p.connect(),key=(r&&r.publicKey)||p.publicKey;provider=p;walletName=names[k];addr=key.toString();
  try{sessionStorage.setItem('mf_wallet',addr);sessionStorage.setItem('mf_wallet_name',walletName)}catch(_){}
  $('#pick').hidden=true;$('#on').hidden=false;$('#addr').textContent=walletName+' · '+short(addr);status('');balance();hist();update()}
 catch(e){status(/reject|denied|cancel/i.test(String(e&&e.message))?'Connection declined.':'Couldn’t connect: '+(e&&e.message||e),'bad')}}
const conn=()=>new W3.Connection(RPC_URL,'confirmed');
async function balance(){if(!addr)return;$('#wbal').textContent='…';try{if(!W3)throw 0;walletSol=(await conn().getBalance(new W3.PublicKey(addr)))/W3.LAMPORTS_PER_SOL;$('#wbal').textContent=walletSol.toFixed(3)+' SOL'}catch(_){walletSol=null;$('#wbal').textContent='balance unavailable'}update()}
const hk=()=>'mf_deposits_'+(addr||'');
const load=()=>{try{return JSON.parse(localStorage.getItem(hk())||'[]')}catch(_){return[]}};
const save=h=>{try{localStorage.setItem(hk(),JSON.stringify(h.slice(0,20)))}catch(_){}};
function hist(){const h=load(),ul=$('#hist');if(!h.length){ul.innerHTML='<li class="mut">None yet</li>';return}ul.innerHTML='';
 for(const d of h){const li=document.createElement('li'),a=document.createElement('a');a.href=explorer(d.sig);a.target='_blank';a.rel='noopener';a.textContent=short(d.sig);
  const l=document.createElement('span');l.textContent=d.sol+' SOL ';l.appendChild(a);const r=document.createElement('span');r.className='pill '+(d.state==='ok'?'ok':d.state==='bad'?'bad':'warn');r.textContent=d.state==='ok'?'Confirmed':d.state==='bad'?'Failed':'Pending';li.append(l,r);ul.appendChild(li)}}
async function deposit(){if(validate()||!TREASURY||!provider||busy||!W3)return;const s=amount(),lam=Math.round(s*W3.LAMPORTS_PER_SOL);busy=true;update();let sig=null;
 try{status('Preparing the transfer…');const c=conn(),{blockhash,lastValidBlockHeight}=await c.getLatestBlockhash(),from=new W3.PublicKey(addr);
  const tx=new W3.Transaction({feePayer:from,blockhash,lastValidBlockHeight}).add(W3.SystemProgram.transfer({fromPubkey:from,toPubkey:new W3.PublicKey(TREASURY),lamports:lam}));
  status('Approve '+s+' SOL in '+walletName+'…');const r=await provider.signAndSendTransaction(tx);sig=r.signature||r;
  const h=load();h.unshift({sig,sol:s,t:Date.now(),state:'pend'});save(h);hist();status('Sent. Waiting for confirmation…');
  const res=await c.confirmTransaction({signature:sig,blockhash,lastValidBlockHeight},'confirmed'),ok=!res.value.err;
  const h2=load(),d=h2.find(x=>x.sig===sig);if(d)d.state=ok?'ok':'bad';save(h2);hist();
  status(ok?'Deposit confirmed. <a href="'+explorer(sig)+'" target="_blank" rel="noopener">View on explorer</a>':'The network rejected the transfer. Only the fee was spent.',ok?'ok':'bad',ok);balance()}
 catch(e){const m=String(e&&e.message||e);status(/reject|denied|cancel/i.test(m)?'You declined in your wallet. Nothing was sent.':sig?'Sent, but confirmation timed out. Check the explorer before trying again.':'Couldn’t send: '+m,'bad')}
 finally{busy=false;update()}}
$$('.wb').forEach(b=>b.addEventListener('click',()=>connect(b.dataset.w)));
$('#chg').addEventListener('click',async()=>{try{provider&&provider.disconnect&&await provider.disconnect()}catch(_){}provider=null;addr=null;walletSol=null;$('#pick').hidden=false;$('#on').hidden=true;hist();update()});
$$('.chip').forEach(c=>c.addEventListener('click',()=>{$('#amount').value=c.dataset.v==='max'?(walletSol!==null?Math.max(0,Math.floor((walletSol-FEE_RESERVE)*1e4)/1e4):''):c.dataset.v;update()}));
$('#amount').addEventListener('input',update);$('#go').addEventListener('click',deposit);
if(!W3)status('The Solana library didn’t load. Check your connection and reload.','bad');
tags();setTimeout(tags,700);update();
try{dispatchEvent(new CustomEvent('wallet-standard:app-ready',{detail:{register:reg}}))}catch(_){}
"""
page('moneyfront-deposit.html', 'Moneyfront Deposit', 'Profile', body, script, css,
     pre='<script src="https://unpkg.com/@solana/web3.js@1.95.3/lib/index.iife.min.js"></script>')
print('deposit ok')
