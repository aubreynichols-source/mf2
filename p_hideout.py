from shell import page
SK = open(__import__('os').path.join(__import__('os').path.dirname(__file__),'skins.js')).read()

css = r"""
.hero{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:0;padding:0;overflow:hidden;margin-bottom:26px}
.hero canvas{width:100%;height:100%;min-height:300px;display:block;background:#173f6b}
.hero .side{padding:22px;display:flex;flex-direction:column;gap:12px}
.slot{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:9px 12px;border:1px solid var(--bd);border-radius:10px;background:var(--bg2);font-size:14px}
.slot span{color:var(--mut);font-size:12px;letter-spacing:.08em;text-transform:uppercase;font-weight:700}
.slot b{font-weight:700}
.cols{display:flex;gap:8px;flex-wrap:wrap}
.cols button{width:30px;height:30px;border-radius:50%;border:2px solid transparent;cursor:pointer}
.cols button.on{border-color:#fff;box-shadow:0 0 0 2px var(--bg)}
.tabs{margin-bottom:18px}
.items{grid-template-columns:repeat(auto-fill,minmax(210px,1fr))}
.it{padding:0;overflow:hidden;display:flex;flex-direction:column;transition:border-color .15s,transform .15s}
.it:hover{transform:translateY(-2px);border-color:rgba(185,245,92,.35)}
.it.eq{border-color:var(--lime);box-shadow:0 0 0 1px var(--lime)}
.it canvas{width:100%;aspect-ratio:5/3;display:block;background:#173f6b}
.it .ii{padding:12px 14px 14px;display:flex;flex-direction:column;gap:6px;flex:1}
.it h3{margin:0;font:800 20px/1 var(--display);text-transform:uppercase}
.tier{font:700 10.5px var(--body);letter-spacing:.12em;text-transform:uppercase}
.it p{margin:0;color:var(--mut);font-size:13px;flex:1}
.it .row{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-top:6px}
.price{font:700 14px var(--mono)}
.price.free{color:var(--lime)}
.it .btn{padding:7px 14px;font-size:13px}
.it.eq .btn{background:var(--lime);color:var(--ink);border-color:var(--lime)}

.cols button{position:relative;box-shadow:inset 0 0 0 1px rgba(255,255,255,.18)}.cols button.lock{opacity:.75}.cols button.lock::after{content:'';position:absolute;right:-5px;bottom:-5px;width:15px;height:15px;border-radius:50%;border:1.5px solid var(--card);background:#2a3530 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%23fff'%3E%3Cpath d='M7 10V7a5 5 0 0 1 10 0v3h1a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1v-9a1 1 0 0 1 1-1zm2 0h6V7a3 3 0 0 0-6 0z'/%3E%3C/svg%3E") center/9px no-repeat}
.wallet{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.wb{display:flex;flex-direction:column;align-items:flex-end;padding:8px 14px;border:1px solid var(--bd);border-radius:12px;background:var(--bg2)}
.wb small{font:700 10px var(--body);letter-spacing:.12em;text-transform:uppercase;color:var(--mut)}.wb b{font:800 22px/1.1 var(--display);font-variant-numeric:tabular-nums}
.sec{margin:34px 0 14px;display:flex;justify-content:space-between;align-items:flex-end;gap:12px;flex-wrap:wrap}.sec h2{margin:0}
.cd{font:600 13px var(--mono);color:var(--gold)}
.feat{grid-template-columns:repeat(auto-fill,minmax(210px,1fr))}
.off{font:800 11px var(--body);letter-spacing:.06em;background:var(--gold);color:var(--ink);padding:2px 7px;border-radius:5px}
.was{color:var(--mut);text-decoration:line-through;font:600 12px var(--mono);margin-right:6px}
.bund{grid-template-columns:repeat(auto-fill,minmax(260px,1fr))}
.bd{display:flex;flex-direction:column;gap:10px}.bd h3{margin:0;font:800 22px/1 var(--display);text-transform:uppercase}.bd p{margin:0;color:var(--mut);font-size:13px}
.chips{display:flex;flex-wrap:wrap;gap:6px}.chip{font:600 12px var(--body);padding:4px 9px;border-radius:14px;border:1px solid var(--bd);background:var(--bg2)}.chip.own{color:var(--lime);border-color:rgba(185,245,92,.4)}
.bd .row{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-top:auto}
.pass{padding:18px}
.ph{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:center;margin-bottom:14px}
.xpbar{height:8px;border-radius:5px;background:var(--bg2);overflow:hidden;border:1px solid var(--bd);margin-top:8px;width:min(420px,70vw)}.xpbar i{display:block;height:100%;background:linear-gradient(90deg,var(--lime),#e3ff9a)}
.track{display:grid;grid-auto-flow:column;grid-auto-columns:96px;gap:6px;overflow-x:auto;padding-bottom:8px;scrollbar-width:thin}
.tc{display:grid;grid-template-rows:20px 96px 96px;gap:6px;align-content:start}
.tn{height:20px;line-height:20px;text-align:center;font:700 12px var(--mono);color:var(--mut)}.tc.got .tn{color:var(--lime)}.tc.cur .tn{color:var(--fg);background:rgba(185,245,92,.15);border-radius:6px}
.rw{height:96px;border:1px solid var(--bd);border-radius:10px;background:var(--bg2);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;padding:6px 4px;text-align:center;font-size:11px;line-height:1.2;color:var(--mut)}
.rw.empty{background:transparent;border-style:dashed;opacity:.35}.rw.prem{background:linear-gradient(180deg,rgba(255,211,77,.08),var(--bg2))}.rw.on{color:var(--fg);border-color:rgba(185,245,92,.45)}.rw.prem.on{border-color:rgba(255,211,77,.55)}
.rw canvas{width:58px;height:34px;border-radius:6px;display:block}.rw.lock canvas{filter:grayscale(.5) brightness(.85)}.rw.lock{opacity:.8}
.trk{display:flex;flex-direction:column;justify-content:space-around;font:700 10.5px var(--body);letter-spacing:.1em;text-transform:uppercase;color:var(--mut);padding-right:4px}
.passwrap{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px}
.trkcol{display:grid;grid-template-rows:20px 96px 96px;gap:6px;align-content:start}.trkcol span{height:96px;display:flex;align-items:center;font:700 10.5px var(--body);letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}
dialog{border:1px solid var(--bd);border-radius:16px;background:var(--card);color:var(--fg);padding:0;width:min(420px,calc(100vw - 32px))}
dialog::backdrop{background:rgba(0,0,0,.6);backdrop-filter:blur(3px)}
.dlg{padding:20px;display:flex;flex-direction:column;gap:12px}.dlg canvas{width:100%;aspect-ratio:5/3;border-radius:10px;display:block;background:#173f6b}
.dlg h3{margin:0;font:800 26px/1 var(--display);text-transform:uppercase}
.ln{display:flex;justify-content:space-between;font-size:14px}.ln b{font-family:var(--mono)}
.dlg .acts{display:flex;gap:8px;justify-content:flex-end;flex-wrap:wrap}
.it .btn.buy{border-color:rgba(255,211,77,.5)}.it .btn.buy:hover{background:rgba(255,211,77,.08);border-color:var(--gold)}
@media(max-width:860px){.hero{grid-template-columns:minmax(0,1fr)}}
"""

body = r"""
<div class="head"><div><p class="eyebrow">The Hideout</p><h1>Gear up your <em>nation</em></h1><p class="lede">Territory skins, borders, missile trails, explosions and fleets. Cosmetic only: nothing here changes how strong you are.</p></div>
<div class="wallet"><div class="wb"><small>Balance</small><b id="bal">0.00 SOL</b></div><button class="btn" type="button" id="topup">Add 1 test SOL</button><a class="btn pri" href="/game">Play with this loadout</a></div></div>
<div class="sample">Prototype: purchases spend a test balance kept on this device, and nothing real is charged. At launch they'll come out of your Moneyfront SOL balance and be saved to your account.</div>
<section class="card hero" aria-label="Your loadout">
 <canvas id="scene" width="640" height="380" aria-label="Animated preview of your equipped loadout"></canvas>
 <div class="side"><p class="lbl" style="margin:0">Your loadout</p><div id="slots" class="grid" style="gap:8px"></div>
  <p class="lbl" style="margin:6px 0 0">Nation colour</p><div class="cols" id="cols" role="group" aria-label="Nation colour"></div></div>
</section>
<div class="sec"><div><p class="eyebrow" style="margin:0 0 6px">Season 1</p><h2>Frontline pass</h2></div><span class="mut" style="font-size:13px">Earn XP by playing matches. Every tier unlocks on its own.</span></div>
<section class="card pass" aria-label="Season pass"><div class="ph"><div><b id="lvl" style="font:800 26px var(--display)">Tier 0</b> <span class="mut" id="xpt"></span><div class="xpbar"><i id="xpf"></i></div></div><div id="passbtn"></div></div>
 <div class="passwrap"><div class="trkcol"><span style="height:20px"></span><span>Free</span><span style="color:var(--gold)">Premium</span></div><div class="track" id="track"></div></div></section>
<div class="sec"><h2>This week</h2><span class="cd" id="cd"></span></div>
<div class="grid feat" id="feat"></div>
<div class="sec"><h2>Bundles</h2><span class="mut" style="font-size:13px">You only pay for the pieces you don't own yet.</span></div>
<div class="grid bund" id="bund"></div>
<div class="sec"><h2>All items</h2></div>
<div class="seg tabs" role="tablist" aria-label="Category" id="tabs"></div>
<div class="grid items" id="items"></div>
<p class="mut" id="msg" role="status" style="margin-top:16px;min-height:22px"></p>
<dialog id="dlg" aria-labelledby="dt"><form method="dialog" class="dlg"><canvas id="dcv" width="380" height="228" aria-hidden="true"></canvas><span class="tier" id="dtier"></span><h3 id="dt"></h3><p class="mut" id="dd" style="margin:0;font-size:13px"></p>
 <div class="ln"><span class="mut">Price</span><b id="dp"></b></div><div class="ln"><span class="mut">Balance after</span><b id="da"></b></div><p id="derr" style="margin:0;color:var(--red);font-size:13px"></p>
 <div class="acts"><button class="btn" value="cancel">Cancel</button><a class="btn" href="/deposit" id="ddep" hidden>Deposit SOL</a><button class="btn" type="button" id="dtop" hidden>Add 1 test SOL</button><button class="btn pri" type="button" id="dok">Buy</button></div></form></dialog>
"""

script = SK + r"""
const BOAT_PATH=['M1.6 14.2h20.8l-3.3 5.8H4.9z','M5.6 13.6v-2.8a1.5 1.5 0 0 1 3 0v2.8zM10.5 13.6v-2.8a1.5 1.5 0 0 1 3 0v2.8zM15.4 13.6v-2.8a1.5 1.5 0 0 1 3 0v2.8z','M7.1 6.8a1.5 1.5 0 1 0 .01 0zM12 6.8a1.5 1.5 0 1 0 .01 0zM16.9 6.8a1.5 1.5 0 1 0 .01 0z'];
let EQ=skinLoad(),cat='territory',color=colorLoad();
const rgb=h=>[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)];
// ---- painters ----
function landBg(c,w,h){const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#7fb24f');g.addColorStop(1,'#6aa043');c.fillStyle=g;c.fillRect(0,0,w,h)}
function blob(c,w,h,terrId,borderId,cell,col,cxp,cyp,rx,ry){
 // tile-based nation blob so patterns look exactly like in game
 const T=Math.max(2,cell),gw=Math.ceil(w/T),gh=Math.ceil(h/T),base=rgb(col),inside=(x,y)=>{const dx=(x*T+T/2-cxp)/rx,dy=(y*T+T/2-cyp)/ry;return dx*dx+dy*dy+.12*Math.sin(x*.7)*Math.cos(y*.6)<1};
 for(let y=0;y<gh;y++)for(let x=0;x<gw;x++){if(!inside(x,y))continue;const edge=!inside(x-1,y)||!inside(x+1,y)||!inside(x,y-1)||!inside(x,y+1);
  const cc=edge?skinBorder(borderId,base):skinCell(terrId,x,y,base,(Math.sin(x*.18)+Math.cos(y*.15))*.25+.5);c.fillStyle='rgba('+cc.map(Math.round).join(',')+','+(edge?.97:.78)+')';c.fillRect(x*T,y*T,T,T)}
}
function boatBadge(c,x,y,r,id){const col=skinHull(id)||color;c.save();c.translate(x,y);c.beginPath();c.arc(0,0,r,0,7);c.fillStyle=col;c.fill();c.lineWidth=Math.max(1.8,r*.17);c.strokeStyle='rgba(0,0,0,.5)';c.stroke();c.scale(r*1.25/24,r*1.25/24);c.translate(-12,-12);c.fillStyle=id==='ivory'?'#2a2a2a':'#fff';for(const d of BOAT_PATH)c.fill(new Path2D(d));c.restore()}
function trailArc(c,x0,y0,x1,y1,f,id,t){const arc=Math.min(120,Math.hypot(x1-x0,y1-y0)*.4),pos=q=>[x0+(x1-x0)*q,y0+(y1-y0)*q-Math.sin(Math.PI*q)*arc];c.lineCap='round';
 for(let j=8;j>0;j--){const a=Math.max(0,f-j*.03),b=Math.max(0,f-(j-1)*.03),[ax,ay]=pos(a),[bx,by]=pos(b);c.strokeStyle=skinTrail(id,j,t);c.lineWidth=5-j*.45;c.beginPath();c.moveTo(ax,ay);c.lineTo(bx,by);c.stroke()}
 const[mx,my]=pos(f);c.fillStyle='#fff6c8';c.beginPath();c.arc(mx,my,4,0,7);c.fill()}
function blastAt(c,x,y,r,a,id){const bc=skinBlast(id),rr=r*(.35+.75*a);c.fillStyle='rgba('+bc[0]+','+bc[1]+','+bc[2]+','+(.6*(1-a))+')';c.beginPath();c.arc(x,y,rr,0,7);c.fill();c.strokeStyle='rgba('+bc[3]+','+bc[4]+','+bc[5]+','+(1-a)+')';c.lineWidth=3;c.stroke();
 if(id==='gold'){c.fillStyle='rgba(255,240,180,'+(1-a)+')';for(let q=0;q<12;q++){const an=q*.53+a*2,d=rr*(.6+.5*((q*7)%5)/5);c.fillRect(x+Math.cos(an)*d-1.5,y+Math.sin(an)*d-1.5,3,3)}}}
function preview(cv,kind,id){const c=cv.getContext('2d'),w=cv.width,h=cv.height;c.clearRect(0,0,w,h);
 if(kind==='territory'||kind==='border'){landBg(c,w,h);blob(c,w,h,kind==='territory'?id:EQ.territory,kind==='border'?id:EQ.border,4,color,w/2,h/2,w*.38,h*.38)}
 else if(kind==='trail'){c.fillStyle='#173f6b';c.fillRect(0,0,w,h);trailArc(c,20,h-20,w-30,h-30,.82,id,1.3)}
 else if(kind==='blast'){landBg(c,w,h);blastAt(c,w/2,h/2,h*.42,.35,id)}
 else if(kind==='boat'){c.fillStyle='#1f4f86';c.fillRect(0,0,w,h);c.strokeStyle='rgba(255,255,255,.18)';c.setLineDash([4,6]);c.beginPath();c.moveTo(20,h*.7);c.quadraticCurveTo(w*.5,h*.2,w-20,h*.45);c.stroke();c.setLineDash([]);boatBadge(c,w*.5,h*.48,h*.2,id)}
}
// ---- animated loadout scene ----
const scene=$('#scene'),sc=scene.getContext('2d');let t0=performance.now();
function frame(now){const w=scene.width,h=scene.height,t=(now-t0)/1000;
 sc.fillStyle='#1d4f86';sc.fillRect(0,0,w,h);sc.fillStyle='#7fb24f';sc.beginPath();sc.ellipse(w*.34,h*.55,w*.33,h*.42,0,0,7);sc.fill();sc.fillStyle='#d6cc96';sc.beginPath();sc.ellipse(w*.86,h*.28,w*.16,h*.2,0,0,7);sc.fill();sc.fillStyle='#8fb85a';sc.beginPath();sc.ellipse(w*.86,h*.28,w*.14,h*.18,0,0,7);sc.fill();
 const grow=.75+.25*Math.min(1,(t%8)/4);blob(sc,w,h,EQ.territory,EQ.border,5,color,w*.34,h*.55,w*.3*grow,h*.38*grow);
 const f=(t%3)/2.2;if(f<=1)trailArc(sc,w*.36,h*.5,w*.86,h*.28,f,EQ.trail,t);else blastAt(sc,w*.86,h*.28,55,(f-1)/.36,EQ.blast);
 const bp=(t%6)/6,bx=w*.62+Math.sin(bp*Math.PI*2)*30,by=h*.78+Math.cos(bp*Math.PI*2)*10;boatBadge(sc,bx,by,15,EQ.boat);
 requestAnimationFrame(frame)}
if(!matchMedia('(prefers-reduced-motion: reduce)').matches)requestAnimationFrame(frame);else frame(performance.now()+2200);
// ---- UI ----
const SOL=n=>(Math.round(n*1000)/1000).toLocaleString('en',{minimumFractionDigits:2,maximumFractionDigits:3})+' SOL';
const say=t=>{$('#msg').textContent=t};
function refreshBal(){const b=balGet();$('#bal').textContent=SOL(b);const nb=$('.bal');if(nb)nb.textContent=SOL(b)}
function priceHtml(cat,id){const it=itemOf(cat,id),p=priceOf(cat,id);if(p==null)return'';return(p!==it.price?'<span class="was">'+it.price+'</span>':'')+p+' SOL'}
function btnFor(cat,id){const it=itemOf(cat,id),eq=cat==='color'?color===id:EQ[cat]===id;
 if(isOwned(cat,id))return'<button class="btn" type="button" data-eq="'+id+'" data-cat="'+cat+'">'+(eq?'Equipped':'Equip')+'</button>';
 if(it.price==null){const pt=passTierOf(cat,id);return'<button class="btn" type="button" disabled title="'+(pt&&pt.track==='prem'?'Premium':'Free')+' track">Tier '+(pt?pt.tier:'?')+(pt&&pt.track==='prem'?' ★':'')+'</button>'}
 return'<button class="btn buy" type="button" data-buy="'+id+'" data-cat="'+cat+'">Buy</button>'}
function card(cat,s,extra){const eq=cat==='color'?color===s.id:EQ[cat]===s.id,p=priceOf(cat,s.id);
 return'<article class="card it'+(eq&&isOwned(cat,s.id)?' eq':'')+'"><canvas width="250" height="150" data-id="'+s.id+'" data-cat="'+cat+'" aria-hidden="true"></canvas><div class="ii"><span class="tier" style="color:'+TIER_COL[s.tier]+'">'+s.tier+(extra||'')+'</span><h3>'+s.name+'</h3><p>'+s.desc+'</p><div class="row"><span class="price '+(s.price?'':'free')+'">'+(isOwned(cat,s.id)?'Owned':s.price===0?'Free':s.price==null?'Season pass':priceHtml(cat,s.id))+'</span>'+btnFor(cat,s.id)+'</div></div></article>'}
function paintCanvases(root){root.querySelectorAll('canvas[data-cat]').forEach(cv=>preview(cv,cv.dataset.cat,cv.dataset.id))}
function preview2(cv,cat,id){if(cat==='color'){const c=cv.getContext('2d'),w=cv.width,h=cv.height;landBg(c,w,h);blob(c,w,h,EQ.territory,EQ.border,4,id,w/2,h/2,w*.38,h*.38)}else preview(cv,cat,id)}
const _prev=preview;preview=function(cv,cat,id){return cat==='color'?preview2(cv,cat,id):_prev(cv,cat,id)};
function slots(){$('#slots').innerHTML=SKIN_CATS.map(([k,n])=>{const it=itemOf(k,EQ[k]);return'<div class="slot"><span>'+n+'</span><b style="color:'+TIER_COL[it.tier]+'">'+it.name+'</b></div>'}).join('')}
function items(){const L=SKINS[cat];$('#items').innerHTML=L.map(s=>card(cat,s)).join('');paintCanvases($('#items'))}
function cols(){$('#cols').innerHTML=SKINS.color.map(c=>{const own=isOwned('color',c.id),p=priceOf('color',c.id);return'<button type="button" style="background:'+c.id+'" data-c="'+c.id+'" title="'+c.name+(own?'':p==null?' · season pass reward':' · '+p+' SOL')+'" aria-label="'+c.name+(own?'':', locked')+'" class="'+(c.id===color?'on':'')+(own?'':' lock')+'"></button>'}).join('')}
function feat(){const F=featured();$('#feat').innerHTML=F.map(([c,id])=>card(c,itemOf(c,id),' · <span class="off">-'+Math.round(FEATURE_OFF*100)+'%</span>')).join('');paintCanvases($('#feat'))}
function tick(){const ms=weekEnds()-Date.now(),d=Math.floor(ms/864e5),h=Math.floor(ms/36e5)%24,m=Math.floor(ms/6e4)%60;$('#cd').textContent='New items in '+(d?d+'d ':'')+h+'h '+m+'m';if(ms<1000)setTimeout(()=>{feat();items()},1500)}
function bund(){$('#bund').innerHTML=BUNDLES.map(b=>{const p=bundlePrice(b),full=bundleFull(b);return'<article class="card bd"><h3>'+b.name+'</h3><p>'+b.desc+'</p><div class="chips">'+b.items.map(([c,i])=>'<span class="chip'+(isOwned(c,i)?' own':'')+'">'+itemOf(c,i).name+'</span>').join('')+'</div><div class="row"><span class="price">'+(p>0?'<span class="was">'+full.toFixed(2)+'</span>'+p.toFixed(2)+' SOL':'All owned')+'</span>'+(p>0?'<button class="btn buy" type="button" data-bundle="'+b.id+'">Buy bundle</button>':'')+'</div></article>'}).join('')}
function passUI(){const xp=xpGet(),lv=passLevel(),pr=passPremium(),into=lv>=PASS.tiers?PASS.xpPer:xp%PASS.xpPer;
 $('#lvl').textContent='Tier '+lv;$('#xpt').textContent=lv>=PASS.tiers?'Season complete':into+' / '+PASS.xpPer+' XP to tier '+(lv+1);$('#xpf').style.width=(into/PASS.xpPer*100)+'%';
 $('#passbtn').innerHTML=pr?'<span class="pill ok">Premium unlocked</span>':'<button class="btn pri" type="button" id="buypass">Unlock premium · '+PASS.price+' SOL</button>';
 let h='';for(let t=1;t<=PASS.tiers;t++){if(!PASS.free[t]&&!PASS.prem[t])continue;const cell=(tr)=>{const r=PASS[tr][t];if(!r)return'<div class="rw empty'+(tr==='prem'?' prem':'')+'"></div>';const it=itemOf(r[0],r[1]),on=t<=lv&&(tr==='free'||pr);
   return'<div class="rw'+(tr==='prem'?' prem':'')+(on?' on':' lock')+'" title="'+it.name+'"><canvas width="116" height="68" data-cat="'+r[0]+'" data-id="'+r[1]+'"></canvas>'+it.name+'</div>'};
  h+='<div class="tc'+(t<=lv?' got':'')+(t>lv&&!h.includes(' cur')?' cur':'')+'"><div class="tn">Tier '+t+'</div>'+cell('free')+cell('prem')+'</div>'}
 $('#track').innerHTML=h;paintCanvases($('#track'));const cur=$('#track .cur');if(cur)$('#track').scrollLeft=Math.max(0,cur.offsetLeft-$('#track').offsetLeft-120)}
function all(){refreshBal();slots();cols();feat();bund();passUI();items()}
// ---- buying ----
let pend=null;
function openBuy(kind,cat,id){pend={kind,cat,id};const d=$('#dlg'),cv=$('#dcv');let name,tier,desc,cost;
 if(kind==='item'){const it=itemOf(cat,id);name=it.name;tier=it.tier+' · '+(SHOP_CATS.find(c=>c[0]===cat)||[0,''])[1];desc=it.desc;cost=priceOf(cat,id);preview(cv,cat,id)}
 else if(kind==='bundle'){const b=BUNDLES.find(x=>x.id===id);name=b.name;tier='Bundle';desc=b.items.filter(([c,i])=>!isOwned(c,i)).map(([c,i])=>itemOf(c,i).name).join(', ');cost=bundlePrice(b);const c=cv.getContext('2d');c.clearRect(0,0,cv.width,cv.height);const [c0,i0]=b.items[0];_prev(cv,c0,i0)}
 else{name='Frontline premium pass';tier='Season 1';desc='Unlocks the premium track: '+Object.keys(PASS.prem).length+' rewards, including everything on tiers you have already reached.';cost=PASS.price;const c=cv.getContext('2d');const g=c.createLinearGradient(0,0,cv.width,cv.height);g.addColorStop(0,'#3a2f0a');g.addColorStop(1,'#111a15');c.fillStyle=g;c.fillRect(0,0,cv.width,cv.height);c.fillStyle='#ffd34d';c.font='900 64px Barlow Condensed, system-ui';c.textAlign='center';c.fillText('PREMIUM',cv.width/2,cv.height/2+20)}
 const bal=balGet(),short=bal+1e-9<cost;
 $('#dt').textContent=name;$('#dtier').textContent=tier;$('#dd').textContent=desc;$('#dp').textContent=SOL(cost);$('#da').textContent=short?'—':SOL(bal-cost);
 $('#derr').textContent=short?'Not enough SOL. You have '+SOL(bal)+'.':'';$('#dok').disabled=short;$('#ddep').hidden=!short;$('#dtop').hidden=!short;
 d.showModal()}
$('#dok').addEventListener('click',()=>{if(!pend)return;const r=buy(pend.kind,pend.cat,pend.id);if(r){$('#derr').textContent=r;return}
 let nm;if(pend.kind==='item'){nm=itemOf(pend.cat,pend.id).name;if(pend.cat==='color'){color=pend.id;lsSet('mf_color',color)}else{EQ[pend.cat]=pend.id;skinSave(EQ)}}else if(pend.kind==='bundle')nm=BUNDLES.find(b=>b.id===pend.id).name;else nm='Premium pass';
 $('#dlg').close();all();say(nm+' unlocked'+(pend.kind==='item'?' and equipped.':'.'));pend=null});
$('#dtop').addEventListener('click',()=>{balSet(balGet()+1);refreshBal();if(pend)openBuy(pend.kind,pend.cat,pend.id)});
$('#topup').addEventListener('click',()=>{balSet(balGet()+1);refreshBal();say('Added 1 test SOL. This is not real money.')});
document.addEventListener('click',e=>{const t=e.target.closest('button');if(!t)return;
 if(t.dataset.buy){openBuy('item',t.dataset.cat,t.dataset.buy);return}
 if(t.dataset.bundle){openBuy('bundle',null,t.dataset.bundle);return}
 if(t.id==='buypass'){openBuy('pass');return}
 if(t.dataset.eq){const c=t.dataset.cat,id=t.dataset.eq;if(!isOwned(c,id))return;if(c==='color'){color=id;lsSet('mf_color',id)}else{EQ[c]=id;skinSave(EQ)}all();say(itemOf(c,id).name+' equipped.');return}
 if(t.parentElement&&t.parentElement.id==='cols'){const id=t.dataset.c;if(isOwned('color',id)){color=id;lsSet('mf_color',id);all();say(itemOf('color',id).name+' equipped.')}else if(priceOf('color',id)!=null)openBuy('item','color',id);else{const pt=passTierOf('color',id);say(itemOf('color',id).name+' is a season pass reward (tier '+pt.tier+(pt.track==='prem'?', premium':'')+').')}}});
$('#tabs').innerHTML=SHOP_CATS.map(([k,n])=>'<button type="button" role="tab" data-c="'+k+'" class="'+(k===cat?'on':'')+'">'+n+'</button>').join('');
$$('#tabs button').forEach(b=>b.addEventListener('click',()=>{cat=b.dataset.c;$$('#tabs button').forEach(x=>x.classList.toggle('on',x===b));items()}));
addEventListener('storage',()=>{EQ=skinLoad();color=colorLoad();all()});
all();tick();setInterval(tick,30000);
"""
page('moneyfront-hideout.html', 'The Hideout', 'Hideout', body, script, css)
print('hideout ok')
