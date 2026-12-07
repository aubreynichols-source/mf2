from shell import page

MINIMAP_JS = r"""
// Tiny terrain preview from a seed (value noise), used for map thumbnails.
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function minimap(cv,seed,nations){
 const w=cv.width,h=cv.height,c=cv.getContext('2d'),r=rng(seed),G=[];
 for(let o=0;o<4;o++){const n=4<<o,g=[];for(let i=0;i<(n+1)*(n+1);i++)g.push(r());G.push([n,g])}
 const im=c.createImageData(w,h),v=new Float32Array(w*h);
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){let s=0,a=1,t=0;for(const[n,g]of G){const fx=x/w*n,fy=y/h*n,ix=fx|0,iy=fy|0,tx=fx-ix,ty=fy-iy,k=n+1,q=(i,j)=>g[Math.min(n,j)*k+Math.min(n,i)];const sx=tx*tx*(3-2*tx),sy=ty*ty*(3-2*ty);s+=a*((q(ix,iy)*(1-sx)+q(ix+1,iy)*sx)*(1-sy)+(q(ix,iy+1)*(1-sx)+q(ix+1,iy+1)*sx)*sy);t+=a;a*=.5}v[y*w+x]=s/t}
 const sorted=[...v].sort((a,b)=>a-b),wl=sorted[Math.floor(v.length*.42)],ml=sorted[Math.floor(v.length*.9)];
 for(let i=0;i<w*h;i++){const e=v[i],p=i*4;let col;if(e<wl){const d=(wl-e)/wl;col=[30-d*10,74-d*20,122-d*20]}else if(e>ml)col=[214,210,196];else{const d=(e-wl)/(ml-wl);col=[96+d*60,150-d*20,70+d*30]}im.data[p]=col[0];im.data[p+1]=col[1];im.data[p+2]=col[2];im.data[p+3]=255}
 c.putImageData(im,0,0);
 const pal=['#2f80ed','#e6194b','#f58231','#ffe119','#911eb4','#46e0e0','#f032e6','#3cb44b'];
 for(let k=0;k<nations;k++){for(let t=0;t<200;t++){const x=(r()*w)|0,y=(r()*h)|0;if(v[y*w+x]>wl&&v[y*w+x]<ml){c.fillStyle=pal[k%pal.length];c.globalAlpha=.55;c.beginPath();c.arc(x,y,3+r()*6,0,7);c.fill();c.globalAlpha=1;break}}}
}
"""

css = r"""
.feat{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:0;overflow:hidden;padding:0;margin-bottom:28px}
.feat canvas{width:100%;height:100%;min-height:220px;display:block;image-rendering:auto}
.feat .fi{padding:26px;display:flex;flex-direction:column;gap:14px;justify-content:center}
.clock{font:800 54px/1 var(--display);color:var(--lime);font-variant-numeric:tabular-nums}
.filters{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin-bottom:18px}
.matches{grid-template-columns:repeat(auto-fill,minmax(270px,1fr))}
.m{padding:0;overflow:hidden;display:flex;flex-direction:column}
.m canvas{width:100%;aspect-ratio:16/9;display:block}
.m .mi{padding:16px;display:flex;flex-direction:column;gap:12px;flex:1}
.m h3{margin:0;font:800 22px/1 var(--display);text-transform:uppercase}
.kv{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.kv div{background:var(--bg2);border-radius:8px;padding:8px 10px}
.kv b{display:block;font:700 15px var(--mono)}.kv span{font-size:11px;color:var(--mut)}
.seats{height:6px;border-radius:3px;background:var(--bg2);overflow:hidden}.seats i{display:block;height:100%;background:var(--lime)}
.mrow{display:flex;justify-content:space-between;align-items:center;gap:10px;font-size:13px}
.tag{position:absolute;margin:10px;font:700 11px var(--body);letter-spacing:.08em;text-transform:uppercase;padding:4px 9px;border-radius:6px;background:rgba(7,17,13,.85);color:var(--fg)}
.m .wrap{position:relative}
.m .free{color:var(--lime)}
@media(max-width:820px){.feat{grid-template-columns:minmax(0,1fr)}}
"""

body = r"""
<div class="head"><div><p class="eyebrow">Lobby</p><h1>Pick your <em>front</em></h1><p class="lede">Every match has a buy-in and up to 25 human players. 92.5% of each buy-in becomes that player's bounty. Conquer a player and their bounty is yours.</p></div>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="/deposit">Deposit SOL</a><a class="btn pri" href="/game">Practice vs AI</a></div></div>
<div class="sample">Paid matches open at launch. These listings show how the lobby will look; practice matches against the AI are playable now.</div>

<section class="card feat" aria-label="Next match">
 <canvas id="featMap" width="320" height="180" aria-label="Map preview"></canvas>
 <div class="fi"><p class="lbl" style="margin:0">Next match · Large map</p>
  <h2 style="font-size:36px;margin:0" id="featName">Iron Delta</h2>
  <div class="clock" id="featClock">02:00</div>
  <div class="kv"><div><b>0.5 SOL</b><span>buy-in</span></div><div><b id="featPool">8.33 SOL</b><span>prize pool</span></div><div><b id="featSeats">18/25</b><span>players</span></div></div>
  <button class="btn pri" type="button" data-join="paid">Join · 0.5 SOL</button>
 </div>
</section>

<div class="filters">
 <div class="seg" role="group" aria-label="Buy-in" id="fBuy"><button class="on" data-v="all">All</button><button data-v="0">Free</button><button data-v="0.1">0.1</button><button data-v="0.5">0.5</button><button data-v="1">1</button><button data-v="5">5 SOL</button></div>
 <div class="seg" role="group" aria-label="Map size" id="fSize"><button class="on" data-v="all">Any size</button><button data-v="Small">Small</button><button data-v="Medium">Medium</button><button data-v="Large">Large</button></div>
 <span class="mut" id="count" style="margin-left:auto;font-size:13px"></span>
</div>
<div class="grid matches" id="list"></div>
<p class="mut" id="msg" role="status" style="margin-top:18px;min-height:22px"></p>
"""

script = MINIMAP_JS + r"""
const M=[
 {n:'Iron Delta',s:'Large',b:.5,seats:18,max:25,t:120,cr:'atlas.sol',seed:11},
 {n:'Coral Bay',s:'Small',b:0,seats:9,max:25,t:35,cr:'Moneyfront',seed:3},
 {n:'Shattered Coast',s:'Medium',b:.1,seats:21,max:25,t:64,cr:'Moneyfront',seed:7},
 {n:'Whiteout',s:'Medium',b:1,seats:6,max:25,t:410,cr:'frostbyte',seed:19},
 {n:'Lake Country',s:'Small',b:.1,seats:24,max:25,t:12,cr:'Moneyfront',seed:5},
 {n:'Continent',s:'Large',b:5,seats:4,max:25,t:900,cr:'Moneyfront',seed:23},
 {n:'Thornwall',s:'Medium',b:.5,seats:13,max:25,t:240,cr:'kael.sol',seed:29},
 {n:'The Crossing',s:'Small',b:0,seats:15,max:25,t:80,cr:'Moneyfront',seed:31},
 {n:'Twin Seas',s:'Large',b:1,seats:11,max:25,t:520,cr:'mapsmith',seed:37},
];
const start=performance.now();let fb='all',fs='all';
const left=m=>Math.max(0,m.t-(performance.now()-start)/1000);
const clock=s=>String(Math.floor(s/60)).padStart(2,'0')+':'+String(Math.floor(s%60)).padStart(2,'0');
function render(){
 const L=M.filter(m=>(fb==='all'||m.b===+fb)&&(fs==='all'||m.s===fs));
 $('#count').textContent=L.length+' open match'+(L.length===1?'':'es');
 $('#list').innerHTML=L.length?L.map((m,i)=>'<article class="card m"><div class="wrap"><span class="tag">'+m.s+'</span><canvas width="192" height="108" data-seed="'+m.seed+'" aria-hidden="true"></canvas></div><div class="mi"><div class="mrow"><h3>'+m.n+'</h3><span class="mono" data-clock="'+M.indexOf(m)+'">'+clock(left(m))+'</span></div><div class="kv"><div><b class="'+(m.b?'':'free')+'">'+(m.b?m.b+' SOL':'Free')+'</b><span>buy-in</span></div><div><b>'+(m.b?(m.b*m.seats*.925).toFixed(2):'–')+'</b><span>pool SOL</span></div><div><b>'+m.seats+'/'+m.max+'</b><span>players</span></div></div><div class="seats" aria-hidden="true"><i style="width:'+(m.seats/m.max*100)+'%"></i></div><div class="mrow"><span class="mut">Map by '+m.cr+'</span><button class="btn '+(m.b?'':'pri')+'" type="button" data-join="'+(m.b?'paid':'free')+'">'+(m.b?'Join · '+m.b+' SOL':'Play free')+'</button></div></div></article>').join(''):'<p class="mut">No matches with those filters. Try another buy-in.</p>';
 $$('#list canvas').forEach(c=>minimap(c,+c.dataset.seed,6));
}
function seg(id,set){$$(id+' button').forEach(b=>b.addEventListener('click',()=>{$$(id+' button').forEach(x=>x.classList.toggle('on',x===b));set(b.dataset.v);render()}))}
seg('#fBuy',v=>fb=v);seg('#fSize',v=>fs=v);
document.addEventListener('click',e=>{const b=e.target.closest('[data-join]');if(!b)return;if(b.dataset.join==='free'){location.href='/game';return}$('#msg').textContent='Paid matches open at launch. Deposit now on devnet to test, or play a free match against the AI.'});
minimap($('#featMap'),11,8);render();
setInterval(()=>{$$('[data-clock]').forEach(e=>e.textContent=clock(left(M[+e.dataset.clock])));$('#featClock').textContent=clock(left(M[0]))},1000);
"""

page('moneyfront-lobby.html', 'Moneyfront Lobby', 'Lobby', body, script, css)
print('lobby ok')
