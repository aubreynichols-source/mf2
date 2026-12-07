from shell import page

# ---------------- Map creator ----------------
ccss = r"""
.ed{display:grid;grid-template-columns:240px minmax(0,1fr) 250px;gap:16px;align-items:start}
.tools{display:flex;flex-direction:column;gap:16px}
.tbtns{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}
.tb{display:flex;align-items:center;gap:8px;padding:9px 10px;border-radius:9px;border:1px solid var(--bd);background:var(--bg2);color:var(--fg);font:600 13px var(--body);cursor:pointer}
.tb i{width:16px;height:16px;border-radius:4px;flex-shrink:0;box-shadow:inset 0 0 0 1px rgba(0,0,0,.3)}
.tb.on{border-color:var(--lime);box-shadow:0 0 0 1px var(--lime)}
.stage{position:relative;background:#0f2a44;border-radius:12px;overflow:hidden;border:1px solid var(--bd);touch-action:none}
.stage canvas{display:block;width:100%;height:auto;cursor:crosshair;image-rendering:auto}
.cursor{position:absolute;border:2px solid #fff;border-radius:50%;pointer-events:none;box-shadow:0 0 0 1px rgba(0,0,0,.5);transform:translate(-50%,-50%)}
.drop{display:flex;flex-direction:column;align-items:center;gap:2px;padding:14px;border:1.5px dashed var(--bd);border-radius:10px;cursor:pointer;text-align:center}
.drop:hover,.drop.over{border-color:var(--lime);background:rgba(185,245,92,.05)}
.drop input{position:absolute;opacity:0;width:1px;height:1px}
.drop:focus-within{outline:2px solid var(--lime);outline-offset:2px}
.drop small{color:var(--mut);font-size:12px}
.stage.over::after{content:'Drop to import';position:absolute;inset:0;display:grid;place-items:center;background:rgba(7,17,13,.7);color:var(--lime);font:800 28px var(--display);text-transform:uppercase}
#imode button{flex:1}
.frm{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:4px;margin-top:10px}.frm button{padding:7px 0;border-radius:8px;border:1px solid var(--bd);background:var(--bg2);color:var(--fg);font:700 14px var(--body);cursor:pointer}.frm button:hover{border-color:var(--lime)}.frm button:disabled{opacity:.4;cursor:not-allowed}
.chk{display:flex;gap:8px;align-items:center;font-size:13px;margin-top:10px}.chk input{accent-color:var(--lime)}
.card.hero{border-color:rgba(185,245,92,.35);background:linear-gradient(180deg,rgba(185,245,92,.06),var(--card) 60%)}
textarea{resize:vertical;font:500 14px var(--body)}
.pinrow{display:flex;gap:6px;align-items:center;margin-top:6px}.pinrow input{padding:7px 9px;font-size:13px}.pinrow span{font:600 11px var(--mono);color:var(--mut);white-space:nowrap}.pinrow button{background:none;border:0;color:var(--mut);cursor:pointer;font-size:16px;padding:0 4px}.pinrow button:hover{color:var(--red)}
.mix{display:flex;height:10px;border-radius:5px;overflow:hidden;margin:8px 0}
.kvl{display:flex;justify-content:space-between;font-size:13px;padding:5px 0;border-bottom:1px solid var(--bd)}.kvl:last-child{border:0}
.range{width:100%;accent-color:var(--lime)}
.st{font-size:13px;min-height:20px;color:var(--lime)}
@media(max-width:1060px){.ed{grid-template-columns:minmax(0,1fr)}.tools{flex-direction:row;flex-wrap:wrap}.tools>.card{flex:1 1 220px}}
"""
cbody = r"""
<div class="head"><div><p class="eyebrow">Map creator</p><h1>Build a <em>front</em></h1><p class="lede">Pick any real place on Earth and its coastlines and countries become your map. Or upload a PNG, or paint land, water, snow and mountains by hand. Every buy-in on a match played on your map pays you a share of the 2.5% creator pool.</p></div>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="/creator">Creator dashboard</a></div></div>
<div class="ed">
 <div class="tools">
  <section class="card hero" aria-labelledby="rwh"><p class="lbl" id="rwh">Real-world map</p>
   <select id="rg" aria-label="Region"><option value="">Pick a region…</option><option value="0">World</option><option value="1">Europe</option><option value="2">North America</option><option value="3">United States</option><option value="4">Central America & Caribbean</option><option value="5">South America</option><option value="6">Africa</option><option value="7">Middle East</option><option value="8">Mediterranean</option><option value="9">British Isles</option><option value="10">Scandinavia & Baltic</option><option value="11">Asia</option><option value="12">South Asia</option><option value="13">East Asia</option><option value="14">Southeast Asia</option><option value="15">Japan & Korea</option><option value="16">Oceania</option></select>
   <p class="lbl" style="margin-top:12px"><label for="cq">Or a country</label></p><input type="text" id="cq" list="cl" placeholder="e.g. Japan" autocomplete="off"><datalist id="cl"></datalist>
   <div class="frm" role="group" aria-label="Move and zoom the frame"><button type="button" data-m="l" aria-label="Move west" title="West">←</button><button type="button" data-m="u" aria-label="Move north" title="North">↑</button><button type="button" data-m="d" aria-label="Move south" title="South">↓</button><button type="button" data-m="r" aria-label="Move east" title="East">→</button><button type="button" data-m="o" aria-label="Zoom out" title="Zoom out">−</button><button type="button" data-m="i" aria-label="Zoom in" title="Zoom in">+</button></div>
   <label class="chk"><input type="checkbox" id="rwN" checked> A nation in every country</label>
   <label class="chk"><input type="checkbox" id="rwS" checked> Ice near the poles</label>
   <p class="mut" style="font-size:12px;margin:8px 0 0">Coastlines and borders from Natural Earth (public domain). They carry no height, so brush on mountains where you want them.</p></section>
  <section class="card"><p class="lbl">Upload a PNG</p>
   <label class="drop" id="drop"><input type="file" id="file" accept="image/png,image/jpeg,image/webp"><b>Choose image</b><small>or drop it on the canvas</small></label>
   <div class="seg" role="group" aria-label="Read image as" id="imode" style="margin-top:10px;width:100%"><button class="on" data-v="color" type="button">Color map</button><button data-v="height" type="button">Grayscale</button></div>
   <div id="hctl" hidden><p class="lbl" style="margin-top:12px"><label for="wl">Water level · <span id="wlv">40</span>%</label></p><input class="range" type="range" id="wl" min="5" max="90" value="40"></div>
   <label style="display:flex;gap:8px;align-items:center;font-size:13px;margin-top:12px"><input type="checkbox" id="clean" checked style="accent-color:var(--lime)"> Remove tiny islands &amp; lakes</label>
   <p class="mut" id="imghint" style="font-size:12.5px;margin:8px 0 0">Blue = water, white = snow, grey or brown = mountain, anything else = grass. Resized to 240 × 150.</p></section>
  <section class="card"><p class="lbl">Paint</p><div class="tbtns" id="tools" role="group" aria-label="Terrain">
   <button class="tb on" data-t="1"><i style="background:#6fa64a"></i>Grass</button><button class="tb" data-t="0"><i style="background:#2a5f96"></i>Water</button>
   <button class="tb" data-t="2"><i style="background:#e8ecef"></i>Snow</button><button class="tb" data-t="3"><i style="background:#8c7a64"></i>Mountain</button><button class="tb" data-t="4"><i style="background:#06080a"></i>Void</button><button class="tb" data-t="pin"><i style="background:#b9f55c;border-radius:50%"></i>Nation</button></div>
   <p class="mut" style="font-size:12px;margin:8px 0 0">Void is impassable: nobody can own, cross or bomb it. Use it to cut the map into any shape.</p>
   <p class="lbl" style="margin-top:16px"><label for="brush">Brush size · <span id="bv">6</span></label></p><input class="range" type="range" id="brush" min="1" max="24" value="6"></section>
  <section class="card"><p class="lbl">Start from</p><div style="display:flex;flex-direction:column;gap:8px"><button class="btn" id="gen" type="button">Random continent</button><button class="btn" id="islands" type="button">Island chain</button><button class="btn" id="ocean" type="button">Blank ocean</button><button class="btn" id="cleanBtn" type="button">Clean up islands &amp; lakes</button></div></section>
 </div>
 <div><div class="stage" id="stage"><canvas id="cv" width="960" height="600" aria-label="Map canvas: drag to paint"></canvas><div class="cursor" id="cur" hidden></div></div>
  <div style="display:flex;gap:8px;margin-top:10px;flex-wrap:wrap"><button class="btn" id="undo" type="button">Undo</button><button class="btn" id="redo" type="button">Redo</button><span class="mut" style="margin-left:auto;font-size:13px;align-self:center">Drag to paint · Ctrl+Z to undo</span></div></div>
 <aside class="tools">
  <section class="card"><p class="lbl"><label for="nm">Map name</label></p><input type="text" id="nm" value="Untitled Front" maxlength="28">
   <p class="lbl" style="margin-top:14px"><label for="sz">Size &amp; AI nations</label></p><select id="sz"><option value="15">Small · 15 AI nations</option><option value="17" selected>Medium · 17 AI nations</option><option value="20">Large · 20 AI nations</option></select>
   <p class="lbl" style="margin-top:14px"><label for="au">Author</label></p><input type="text" id="au" maxlength="32" placeholder="Your name or wallet">
   <p class="lbl" style="margin-top:14px"><label for="ds">Description</label></p><textarea id="ds" rows="2" maxlength="140" placeholder="One line about the map"></textarea></section>
  <section class="card"><p class="lbl">Nation spawns · <span id="pc">0</span></p><p class="mut" style="font-size:12.5px;margin:0 0 8px">Pick the Nation tool and click land to place a named starting point. Click a pin again to remove it. Unplaced AI nations spawn at random.</p><div id="pins"></div></section>
  <section class="card"><p class="lbl">Terrain mix</p><div class="mix" id="mix"></div><div id="kv"></div><p class="mut" style="font-size:12.5px;margin:8px 0 0" id="check"></p></section>
  <section class="card" style="display:flex;flex-direction:column;gap:8px"><button class="btn pri" id="play" type="button">Play this map</button><button class="btn" id="save" type="button">Save draft</button><button class="btn" id="export" type="button">Copy map file</button><button class="btn" type="button" disabled>Submit for review · at launch</button><p class="st" id="st" role="status"></p></section>
 </aside>
</div>
"""
cscript = r"""
const W=240,H=150,S=4,cv=$('#cv'),c=cv.getContext('2d'),COL=[[42,95,150],[111,166,74],[232,236,239],[140,122,100],[8,10,12]];
let pins=[];
const MIN_ISLAND=12,MIN_LAKE=40;
let t=new Uint8Array(W*H),tool='1',brush=6,hist=[],fut=[],painting=false;
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let x=Math.imul(s^s>>>15,1|s);x=x+Math.imul(x^x>>>7,61|x)^x;return((x^x>>>14)>>>0)/4294967296}}
function noise(seed,oct){const r=rng(seed),G=[];for(let o=0;o<oct;o++){const n=3<<o,g=[];for(let i=0;i<(n+1)*(n+1);i++)g.push(r());G.push([n,g])}
 return(x,y)=>{let s=0,a=1,tt=0;for(const[n,g]of G){const fx=x*n,fy=y*n,ix=Math.min(n-1,fx|0),iy=Math.min(n-1,fy|0),tx=fx-ix,ty=fy-iy,k=n+1,q=(i,j)=>g[j*k+i],sx=tx*tx*(3-2*tx),sy=ty*ty*(3-2*ty);s+=a*((q(ix,iy)*(1-sx)+q(ix+1,iy)*sx)*(1-sy)+(q(ix,iy+1)*(1-sx)+q(ix+1,iy+1)*sx)*sy);tt+=a;a*=.5}return s/tt}}
function generate(kind){push();const seed=(Math.random()*1e9)|0,n=noise(seed,5),m=noise(seed+7,3);
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const dx=x/W-.5,dy=y/H-.5,d=Math.sqrt(dx*dx+dy*dy);let e=n(x/W,y/H);
  e=kind==='islands'?e-.06+(m(x/W,y/H)-.5)*.3:e+.4-d*1.05;
  const i=y*W+x;t[i]=e<.5?0:e>.86?3:(e>.8&&m(x/W,y/H)>.55?2:1)}draw();stats()}
function draw(){const im=c.createImageData(W*S,H*S),d=im.data;
 for(let y=0;y<H*S;y++)for(let x=0;x<W*S;x++){const i=((y/S)|0)*W+((x/S)|0),k=t[i],p=(y*W*S+x)*4;let col=COL[k];
  const sh=(k===0)?((i%W>0&&t[i-1])||(i>=W&&t[i-W])?14:0):0;d[p]=col[0]+sh;d[p+1]=col[1]+sh;d[p+2]=col[2]+sh;d[p+3]=255}
 c.putImageData(im,0,0);
 c.textAlign='center';c.font='700 22px DM Sans,sans-serif';
 for(const p of pins){const x=(p.x+.5)*S,y=(p.y+.5)*S;c.fillStyle='rgba(0,0,0,.35)';c.beginPath();c.ellipse(x,y+3,10,4,0,0,7);c.fill();c.fillStyle='#b9f55c';c.strokeStyle='#07110d';c.lineWidth=3;c.beginPath();c.arc(x,y-14,11,0,7);c.fill();c.stroke();c.beginPath();c.moveTo(x-6,y-6);c.lineTo(x,y+2);c.lineTo(x+6,y-6);c.fill();c.lineWidth=5;c.strokeStyle='rgba(0,0,0,.75)';c.strokeText(p.name,x,y-32);c.fillStyle='#fff';c.fillText(p.name,x,y-32)}
}
function stats(){const n=[0,0,0,0,0];for(const v of t)n[v]++;const tot=W*H,land=tot-n[0]-n[4];
 const names=['Water','Grass','Snow','Mountain','Void'],cols=['#2a5f96','#6fa64a','#e8ecef','#8c7a64','#06080a'];
 $('#mix').innerHTML=n.map((v,k)=>'<i style="width:'+(v/tot*100)+'%;background:'+cols[k]+'"></i>').join('');
 $('#kv').innerHTML=n.map((v,k)=>'<div class="kvl"><span><span class="sw" style="background:'+cols[k]+'"></span>'+names[k]+'</span><b class="mono">'+(v/tot*100).toFixed(1)+'%</b></div>').join('');
 const lp=land/tot*100;$('#check').textContent=lp<25?'Needs more land: aim for at least 25% so nations have room.':lp>85?'Very little water. Boats and ports won’t matter much.':'Good balance for a playable map.'}
function push(){hist.push(t.slice());if(hist.length>40)hist.shift();fut=[]}
function at(e){const r=cv.getBoundingClientRect();return[(e.clientX-r.left)/r.width*W,(e.clientY-r.top)/r.height*H]}
function paint(e){if(tool==='pin')return;const[x,y]=at(e),r=brush,tv=+tool;for(let dy=-r;dy<=r;dy++)for(let dx=-r;dx<=r;dx++){if(dx*dx+dy*dy>r*r)continue;const px=Math.round(x+dx),py=Math.round(y+dy);if(px<0||py<0||px>=W||py>=H)continue;t[py*W+px]=tv}draw()}
cv.addEventListener('pointerdown',e=>{if(tool==='pin'){placePin(e);return}cv.setPointerCapture(e.pointerId);push();painting=true;paint(e)});
function placePin(e){const[x,y]=at(e),px=Math.round(x),py=Math.round(y);if(px<0||py<0||px>=W||py>=H)return;
 const near=pins.findIndex(p=>(p.x-px)**2+(p.y-py)**2<25);if(near>=0){pins.splice(near,1);renderPins();draw();return}
 const k=t[py*W+px];if(k===0||k===4){$('#st').textContent='Nations have to start on land.';return}
 if(pins.length>=40){$('#st').textContent='That\u2019s the most spawns a map can have (40).';return}
 pins.push({name:'Nation '+(pins.length+1),x:px,y:py});renderPins();draw()}
function renderPins(){$('#pc').textContent=pins.length;const box=$('#pins');box.innerHTML='';
 pins.forEach((p,i)=>{const r=document.createElement('div');r.className='pinrow';const inp=document.createElement('input');inp.type='text';inp.value=p.name;inp.maxLength=20;inp.setAttribute('aria-label','Nation '+(i+1)+' name');inp.addEventListener('input',()=>{p.name=inp.value;draw()});
  const at=document.createElement('span');at.textContent=p.x+','+p.y;const del=document.createElement('button');del.type='button';del.setAttribute('aria-label','Remove '+p.name);del.textContent='\u00d7';del.addEventListener('click',()=>{pins.splice(i,1);renderPins();draw()});r.append(inp,at,del);box.appendChild(r)})}
function cleanup(){
 const seen=new Uint8Array(W*H),q=new Int32Array(W*H);let isl=0,lak=0;
 for(let s0=0;s0<W*H;s0++){if(seen[s0]||t[s0]===4)continue;const water=t[s0]===0;let qh=0,qt=0;q[qt++]=s0;seen[s0]=1;
  while(qh<qt){const i=q[qh++],x=i%W;for(const j of [x>0?i-1:-1,x<W-1?i+1:-1,i-W,i+W]){if(j<0||j>=W*H||seen[j])continue;const jw=t[j]===0;if(t[j]===4||jw!==water)continue;seen[j]=1;q[qt++]=j}}
  if(water&&qt<MIN_LAKE){for(let k=0;k<qt;k++)t[q[k]]=1;lak++}else if(!water&&qt<MIN_ISLAND){for(let k=0;k<qt;k++)t[q[k]]=0;isl++}}
 pins=pins.filter(p=>{const k=t[p.y*W+p.x];return k!==0&&k!==4});renderPins();
 return[isl,lak]}
cv.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect(),s=$('#stage').getBoundingClientRect(),cur=$('#cur');cur.hidden=tool==='pin';const px=brush*2/W*r.width;cur.style.width=cur.style.height=px+'px';cur.style.left=(e.clientX-s.left)+'px';cur.style.top=(e.clientY-s.top)+'px';if(painting)paint(e)});
cv.addEventListener('pointerleave',()=>$('#cur').hidden=true);
addEventListener('pointerup',()=>{if(painting){painting=false;stats()}});
$$('#tools .tb').forEach(b=>b.addEventListener('click',()=>{$$('#tools .tb').forEach(x=>x.classList.toggle('on',x===b));tool=b.dataset.t;cv.style.cursor=tool==='pin'?'copy':'crosshair'}));
$('#cleanBtn').addEventListener('click',()=>{push();const[a,b]=cleanup();draw();stats();$('#st').textContent='Removed '+a+' tiny island'+(a===1?'':'s')+' and '+b+' small lake'+(b===1?'':'s')+'.'});
$('#brush').addEventListener('input',e=>{brush=+e.target.value;$('#bv').textContent=brush});
function undo(){if(!hist.length)return;fut.push(t.slice());t=hist.pop();draw();stats()}
function redo(){if(!fut.length)return;hist.push(t.slice());t=fut.pop();draw();stats()}
$('#undo').addEventListener('click',undo);$('#redo').addEventListener('click',redo);
addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='z'){e.preventDefault();e.shiftKey?redo():undo()}});
$('#gen').addEventListener('click',()=>generate('continent'));$('#islands').addEventListener('click',()=>generate('islands'));$('#ocean').addEventListener('click',()=>{push();t.fill(0);draw();stats()});
function pack(){let s='',run=1;for(let i=1;i<=t.length;i++){if(i<t.length&&t[i]===t[i-1]&&run<35){run++;continue}s+=t[i-1]+run.toString(36);run=1}
 return JSON.stringify({format:'moneyfront-map-1',name:$('#nm').value.trim()||'Untitled Front',author:$('#au').value.trim(),description:$('#ds').value.trim(),w:W,h:H,npcs:+$('#sz').value,nations:pins.map(p=>({name:p.name.trim()||'Nation',coordinates:[p.x,p.y]})),terrain:'0=water 1=grass 2=snow 3=mountain 4=void, run-length encoded',data:s})}
$('#play').addEventListener('click',()=>{const lp=[...t].filter(v=>v>=1&&v<=3).length/t.length;if(lp<.08){$('#st').textContent='Add more land first: nations need room to start.';return}try{localStorage.setItem('mf_map_draft',pack());location.href='/game?map=custom'}catch(_){$('#st').textContent='Couldn\u2019t save the map in this browser.'}});
$('#save').addEventListener('click',()=>{try{localStorage.setItem('mf_map_draft',pack());$('#st').textContent='Draft saved in this browser.'}catch(_){$('#st').textContent='Couldn’t save here. Use Copy map file instead.'}});
$('#export').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(pack());$('#st').textContent='Map file copied.'}catch(_){$('#st').textContent='Copy was blocked by the browser.'}});

// ---- Real-world maps: Natural Earth country outlines (world-atlas TopoJSON), Mercator, rendered onto the tile grid ----
const WA='https://cdn.jsdelivr.net/npm/world-atlas@2.0.2/countries-50m.json';
const REGIONS=[["World", [-170, -57, 190, 78]], ["Europe", [-25, 34, 45, 71]], ["North America", [-170, 7, -50, 75]], ["United States", [-125, 24, -66, 50]], ["Central America & Caribbean", [-95, 6, -58, 27]], ["South America", [-92, -57, -30, 14]], ["Africa", [-20, -36, 55, 38]], ["Middle East", [24, 10, 64, 43]], ["Mediterranean", [-10, 29, 37, 47]], ["British Isles", [-11, 49.5, 2.5, 61]], ["Scandinavia & Baltic", [3, 53, 33, 71.5]], ["Asia", [25, -11, 150, 62]], ["South Asia", [60, 5, 98, 37]], ["East Asia", [95, 15, 150, 52]], ["Southeast Asia", [92, -12, 142, 25]], ["Japan & Korea", [124, 30, 146, 46]], ["Oceania", [110, -48, 180, -5]]];
const RN={'United States of America':'United States','Dem. Rep. Congo':'DR Congo','Central African Rep.':'Central Africa','Bosnia and Herz.':'Bosnia','Dominican Rep.':'Dominican Rep','S. Sudan':'South Sudan','Eq. Guinea':'Equatorial Guinea','Solomon Is.':'Solomon Islands','Falkland Is.':'Falklands','Fr. S. Antarctic Lands':'French Southern','Czechia':'Czechia','Macedonia':'North Macedonia','N. Cyprus':'North Cyprus','W. Sahara':'Western Sahara','Côte d\'Ivoire':'Ivory Coast','eSwatini':'Eswatini','Timor-Leste':'East Timor','Papua New Guinea':'Papua New Guinea','United Arab Emirates':'UAE','Saudi Arabia':'Saudi Arabia','Russia':'Russia','Antarctica':'Antarctica'};
const RAD=Math.PI/180,TAU=2*Math.PI,YMAX=Math.log(Math.tan(Math.PI/4+85*RAD/2));
const merc=lat=>Math.log(Math.tan(Math.PI/4+Math.max(-85,Math.min(85,lat))*RAD/2)),unmerc=Y=>(2*Math.atan(Math.exp(Y))-Math.PI/2)/RAD;
let geo=null,geoP=null,frame=null,rwTitle='';
function decodeTopo(tp){
 const tf=tp.transform,arcs=tp.arcs.map(a=>{if(!tf)return a;let x=0,y=0;return a.map(q=>{x+=q[0];y+=q[1];return[x*tf.scale[0]+tf.translate[0],y*tf.scale[1]+tf.translate[1]]})});
 const ring=r=>{const out=[];r.forEach((ai,k)=>{const a=ai<0?arcs[~ai].slice().reverse():arcs[ai];for(let j=k?1:0;j<a.length;j++)out.push(a[j])});return out};
 const obj=tp.objects.countries||Object.values(tp.objects)[0];
 return obj.geometries.filter(g=>g.type==='Polygon'||g.type==='MultiPolygon').map(g=>{
  const name=((g.properties&&g.properties.name)||'').trim(),polys=(g.type==='Polygon'?[g.arcs]:g.arcs).map(p=>p.map(ring));
  const f={name,label:(RN[name]||name).slice(0,18),rings:[],parts:[]};
  for(const p of polys){const pr=p.map(r=>{const a=new Float64Array(r.length*2);r.forEach((q,i)=>{a[i*2]=q[0]*RAD;a[i*2+1]=merc(q[1])});return a});
   for(const a of pr){let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(let i=0;i<a.length;i+=2){const X=a[i],Y=a[i+1];if(X<x0)x0=X;if(X>x1)x1=X;if(Y<y0)y0=Y;if(Y>y1)y1=Y}let ring=a;if(x1-x0>1.9*Math.PI){// ring that wraps the globe (Antarctica): close it along the nearer pole so a flat fill covers the right side
    const Yp=(y0+y1)/2<0?-YMAX-1:YMAX+1,n=a.length;ring=new Float64Array(n+4);ring.set(a);ring[n]=a[n-2];ring[n+1]=Yp;ring[n+2]=a[0];ring[n+3]=Yp;y0=Math.min(y0,Yp);y1=Math.max(y1,Yp)}
   ring.bb=[x0,y0,x1,y1];f.rings.push(ring)}
   const o=f.rings[f.rings.length-pr.length];let A=0,cx=0,cy=0;for(let i=0,n=o.length/2;i<n;i++){const j=(i+1)%n,x=o[i*2],y=o[i*2+1],xn=o[j*2],yn=o[j*2+1],c=x*yn-xn*y;A+=c;cx+=(x+xn)*c;cy+=(y+yn)*c}
   if(Math.abs(A)>1e-12)f.parts.push({area:Math.abs(A/2),cx:cx/(3*A),cy:cy/(3*A),bb:o.bb})}
  f.parts.sort((a,b)=>b.area-a.area);return f})}
function ensureGeo(){if(geo)return Promise.resolve(geo);if(geoP)return geoP;$('#st').textContent='Loading world outlines…';
 geoP=fetch(WA).then(r=>{if(!r.ok)throw new Error(r.status);return r.json()}).then(tp=>{geo=decodeTopo(tp);
  $('#cl').innerHTML=geo.filter(f=>f.name&&f.name!=='Antarctica').map(f=>f.name).sort().map(n=>'<option value="'+n.replace(/"/g,'&quot;')+'"></option>').join('');$('#st').textContent='';return geo})
  .catch(e=>{geoP=null;$('#st').textContent='Couldn’t load the world outlines. Check your connection and try again.';throw e});return geoP}
function fitBox(x0,y0,x1,y1,pad,minW){const w=Math.max((x1-x0)*(1+pad),(y1-y0)*(1+pad)*W/H,minW||0);frame={X:(x0+x1)/2,Y:(y0+y1)/2,w:Math.min(w,TAU*1.05)};clampFrame()}
function clampFrame(){const h=frame.w*H/W;frame.w=Math.min(frame.w,TAU*1.05,2*YMAX*W/H);const h2=frame.w*H/W;frame.Y=Math.max(-YMAX+h2/2,Math.min(YMAX-h2/2,frame.Y));if(frame.X>Math.PI)frame.X-=TAU;if(frame.X<-Math.PI)frame.X+=TAU}
function realWorld(name){if(!geo||!frame)return;push();
 const SS=4,cw=W*SS,chh=H*SS,h=frame.w*H/W,ox=frame.X-frame.w/2,oy=frame.Y+h/2,k=cw/frame.w;
 const mk=()=>{const o=document.createElement('canvas');o.width=cw;o.height=chh;return o};
 const fill=(ctx,fs)=>{ctx.fillStyle='#fff';ctx.beginPath();for(const f of fs)for(const a of f.rings)for(const sh of [-TAU,0,TAU]){const b=a.bb;if(b[2]+sh<ox||b[0]+sh>ox+frame.w||b[1]>oy||b[3]<oy-h)continue;
   for(let i=0;i<a.length;i+=2){const px=(a[i]+sh-ox)*k,py=(oy-a[i+1])*k;i?ctx.lineTo(px,py):ctx.moveTo(px,py)}ctx.closePath()}ctx.fill()};
 const cover=fs=>{const o=mk(),g=o.getContext('2d');fill(g,fs);const d=g.getImageData(0,0,cw,chh).data,out=new Float32Array(W*H);
  for(let y=0;y<chh;y++)for(let x=0;x<cw;x++)out[((y/SS)|0)*W+((x/SS)|0)]+=d[(y*cw+x)*4+3];for(let i=0;i<W*H;i++)out[i]/=255*SS*SS;return out};
 const land=cover(geo),ice=$('#rwS').checked?cover(geo.filter(f=>f.name==='Greenland'||f.name==='Antarctica')):null;
 for(let y=0;y<H;y++){const lat=unmerc(oy-(y+.5)/H*h),polar=Math.abs(lat)>=66;for(let x=0;x<W;x++){const i=y*W+x;t[i]=land[i]>=.5?((ice&&(polar||ice[i]>=.5))?2:1):0}}
 let msg='';if($('#clean').checked){const[a,b]=cleanup();if(a||b)msg=' Removed '+a+' speck'+(a===1?'':'s')+' of land and '+b+' small lake'+(b===1?'':'s')+'.'}
 if($('#rwN').checked){const cand=[];
  for(const f of geo){if(!f.name||f.name==='Antarctica')continue;let tot=0,best=null;
   for(const p of f.parts)for(const sh of [-TAU,0,TAU]){const tx=(p.cx+sh-ox)/frame.w*W,ty=(oy-p.cy)/h*H;if(tx<0||ty<0||tx>=W||ty>=H)continue;const at=p.area*(W/frame.w)**2;tot+=at;if(!best||at>best.at)best={tx,ty,at}}
   if(!best||tot<8)continue;
   let bx=-1,by=-1,bd=1e9;const cx=Math.round(best.tx-.5),cy=Math.round(best.ty-.5);for(let dy=-7;dy<=7;dy++)for(let dx=-7;dx<=7;dx++){const x=cx+dx,y=cy+dy;if(x<0||y<0||x>=W||y>=H)continue;const v=t[y*W+x];if(v<1||v>3)continue;const d=dx*dx+dy*dy;if(d<bd){bd=d;bx=x;by=y}}
   if(bx>=0)cand.push({name:f.label,x:bx,y:by,tot})}
  cand.sort((a,b)=>b.tot-a.tot);pins=[];for(const c of cand){if(pins.length>=40)break;if(pins.some(p=>(p.x-c.x)**2+(p.y-c.y)**2<49))continue;pins.push({name:c.name,x:c.x,y:c.y})}
 }else pins=pins.filter(p=>{const v=t[p.y*W+p.x];return v>=1&&v<=3});
 renderPins();if(name&&(/^Untitled Front$/.test($('#nm').value)||$('#nm').value===rwTitle)){rwTitle=name.slice(0,28);$('#nm').value=rwTitle}
 draw();stats();const lp=[...t].filter(v=>v>=1&&v<=3).length/t.length;
 $('#st').textContent=(lp<.02?'Hardly any land in this frame. Move or zoom out.':'Built '+(name||'this area')+(pins.length?' with '+pins.length+' nation'+(pins.length===1?'':'s')+'.':'.'))+msg}
let rwLast='';
function goRegion(i){const r=REGIONS[i];if(!r)return;ensureGeo().then(()=>{const b=r[1];fitBox(b[0]*RAD,merc(b[1]),b[2]*RAD,merc(b[3]),0,0);rwLast=r[0];realWorld(r[0])}).catch(()=>{})}
let cqDone='';
function goCountry(q){if(q===cqDone)return;cqDone=q;q=q.trim().toLowerCase();if(!q)return;ensureGeo().then(()=>{const f=geo.find(f=>f.name.toLowerCase()===q)||geo.find(f=>f.label.toLowerCase()===q)||geo.find(f=>f.name.toLowerCase().startsWith(q));
 if(!f||!f.parts.length){$('#st').textContent='No country called “'+q+'”. Pick one from the list.';return}
 const b=f.parts[0].bb;fitBox(b[0],b[1],b[2],b[3],1.1,10*RAD);$('#rg').value='';rwLast=f.label;realWorld(f.label)}).catch(()=>{})}
$('#rg').addEventListener('change',e=>{if(e.target.value!==''){$('#cq').value='';cqDone='';goRegion(+e.target.value)}});
$('#cq').addEventListener('focus',()=>{ensureGeo().catch(()=>{})});
$('#cq').addEventListener('change',e=>goCountry(e.target.value));
$('#cq').addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();goCountry(e.target.value)}});
$$('.frm button').forEach(b=>b.addEventListener('click',()=>{if(!frame){$('#st').textContent='Pick a region or country first.';return}const m=b.dataset.m,h=frame.w*H/W;
 if(m==='l')frame.X-=frame.w*.2;if(m==='r')frame.X+=frame.w*.2;if(m==='u')frame.Y+=h*.2;if(m==='d')frame.Y-=h*.2;if(m==='i')frame.w/=1.4;if(m==='o')frame.w*=1.4;frame.w=Math.max(frame.w,2*RAD);clampFrame();realWorld(rwLast)}));
$('#rwN').addEventListener('change',()=>{if(frame&&geo)realWorld(rwLast)});$('#rwS').addEventListener('change',()=>{if(frame&&geo){realWorld(rwLast)}});
// ---- PNG import ----
let src=null,imode='color';
function classify(r,g,b,a){
 if(a>=20&&r<14&&g<14&&b<14)return 4;           // pure black: impassable void
 if(a<128)return 0;
 const mx=Math.max(r,g,b)/255,mn=Math.min(r,g,b)/255,l=(mx+mn)/2,d=mx-mn,s=d===0?0:d/(1-Math.abs(2*l-1));
 let h=0;if(d){if(mx===r/255)h=60*(((g-r*0+0)/255-b/255)/d%6);else if(mx===g/255)h=60*((b-r)/255/d+2);else h=60*((r-g)/255/d+4)}if(h<0)h+=360;
 if(l>.82&&d<.16)return 2;                       // near-white: snow
 if(s>.18&&h>=175&&h<=265)return 0;            // blues and teals: water
 if(s<.16&&l<.72)return 3;                       // greys: mountain
 if(h>=15&&h<=50&&s<.55&&l<.5)return 3;          // browns: mountain
 return 1;                                        // everything else: grass
}
function importImage(){
 if(!src)return;push();
 const tmp=document.createElement('canvas');tmp.width=W;tmp.height=H;const tc=tmp.getContext('2d');
 // fit the image inside 240x150, ocean around any leftover space
 const k=Math.min(W/src.width,H/src.height),dw=src.width*k,dh=src.height*k;
 tc.fillStyle='rgb(40,90,150)';tc.fillRect(0,0,W,H);tc.imageSmoothingQuality='high';tc.drawImage(src,(W-dw)/2,(H-dh)/2,dw,dh);
 const px=tc.getImageData(0,0,W,H).data,wl=+$('#wl').value/100;
 for(let i=0;i<W*H;i++){const r=px[i*4],g=px[i*4+1],b=px[i*4+2],a=px[i*4+3];
  if(imode==='height'){const v=b/255;t[i]=a>=20&&r<14&&g<14&&b<14?4:a<128||v<wl?0:v>Math.min(.97,wl+(1-wl)*.85)?2:v>wl+(1-wl)*.6?3:1}
  else t[i]=classify(r,g,b,a)}
 let msg='Imported.';if($('#clean').checked){const[a,b]=cleanup();if(a||b)msg+=' Removed '+a+' tiny island'+(a===1?'':'s')+' and '+b+' small lake'+(b===1?'':'s')+'.'}
 draw();stats();$('#st').textContent=msg+' Paint over anything that came out wrong.';
}
function loadFile(f){
 if(!f)return;if(!/^image\//.test(f.type)){$('#st').textContent='That file isn\u2019t an image. Use a PNG, JPG or WebP.';return}
 if(f.size>15*1024*1024){$('#st').textContent='That image is over 15 MB. Use a smaller one.';return}
 const url=URL.createObjectURL(f),im=new Image();
 im.onload=()=>{src=im;URL.revokeObjectURL(url);if($('#nm').value==='Untitled Front')$('#nm').value=f.name.replace(/\.[^.]+$/,'').slice(0,28);importImage()};
 im.onerror=()=>{$('#st').textContent='Couldn\u2019t read that image.';URL.revokeObjectURL(url)};im.src=url;
}
$('#file').addEventListener('change',e=>{loadFile(e.target.files[0]);e.target.value=''});
const stg=$('#stage');
['dragenter','dragover'].forEach(ev=>stg.addEventListener(ev,e=>{e.preventDefault();stg.classList.add('over')}));
['dragleave','drop'].forEach(ev=>stg.addEventListener(ev,e=>{e.preventDefault();stg.classList.remove('over')}));
stg.addEventListener('drop',e=>loadFile(e.dataTransfer.files[0]));
$$('#imode button').forEach(b=>b.addEventListener('click',()=>{$$('#imode button').forEach(x=>x.classList.toggle('on',x===b));imode=b.dataset.v;$('#hctl').hidden=imode!=='height';
 $('#imghint').textContent=imode==='height'?'Reads the blue channel, so any grayscale image works. Dark = low, bright = high. Pure black = void. Below the water level becomes sea; the brightest parts become mountains and snow.':'Blue = water, white = snow, grey or brown = mountain, pure black = void, anything else = grass. Resized to 240 \u00d7 150.';if(src)importImage()}));
$('#wl').addEventListener('input',e=>{$('#wlv').textContent=e.target.value});$('#wl').addEventListener('change',()=>{if(src)importImage()});
let loaded=false;try{const d=JSON.parse(localStorage.getItem('mf_map_draft')||'null');if(d&&d.format==='moneyfront-map-1'&&d.w===W){let i=0;for(let k=0;k<d.data.length;k+=2){const v=+d.data[k],n=parseInt(d.data[k+1],36);t.fill(v,i,i+n);i+=n}$('#nm').value=d.name;$('#sz').value=String(d.npcs);$('#au').value=d.author||'';$('#ds').value=d.description||'';pins=(d.nations||[]).map(n=>({name:n.name,x:n.coordinates[0],y:n.coordinates[1]}));renderPins();loaded=true}}catch(_){}
if(loaded){draw();stats();$('#st').textContent='Loaded your saved draft.'}else generate('continent');
"""
page('moneyfront-create.html', 'Moneyfront Map Creator', 'Create', cbody, cscript, ccss)

# ---------------- Creator dashboard ----------------
dcss = r"""
.k4{grid-template-columns:repeat(4,minmax(0,1fr));margin-bottom:22px}
.two{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:16px;margin-bottom:22px}
svg text{fill:var(--mut);font:11px var(--body)}
.pos{color:var(--lime)}
@media(max-width:900px){.k4{grid-template-columns:repeat(2,minmax(0,1fr))}.two{grid-template-columns:minmax(0,1fr)}}
"""
dbody = r"""
<div class="head"><div><p class="eyebrow">Creator dashboard</p><h1>Your maps, <em>your cut</em></h1><p class="lede">2.5% of every buy-in goes to the creator pool. Each week it's shared by the minutes humans spend playing each creator's maps.</p></div>
<a class="btn pri" href="/create">New map</a></div>
<div class="sample">Earnings appear here once paid matches run on your published maps.</div>
<div class="grid k4">
 <div class="card"><p class="lbl">This week</p><div class="num pos">0.84 SOL</div><p class="mut" style="margin:6px 0 0;font-size:13px">pays out Monday</p></div>
 <div class="card"><p class="lbl">All time</p><div class="num">6.12 SOL</div></div>
 <div class="card"><p class="lbl">Human minutes</p><div class="num">18.4k</div><p class="mut" style="margin:6px 0 0;font-size:13px">this week</p></div>
 <div class="card"><p class="lbl">Pool share</p><div class="num">3.1%</div><p class="mut" style="margin:6px 0 0;font-size:13px">of all creator minutes</p></div>
</div>
<div class="two">
 <section class="card"><p class="lbl">Weekly earnings · SOL</p><svg id="ch" viewBox="0 0 560 220" width="100%" role="img" aria-label="Weekly creator earnings, last 8 weeks"></svg></section>
 <section class="card"><p class="lbl">How your share is worked out</p>
  <p style="margin:0 0 10px;font:600 14px var(--mono)">your payout = pool × your minutes ÷ all minutes</p>
  <p class="mut" style="margin:0;font-size:14px">Only minutes played by humans in paid matches count. AI-only practice doesn't. Payouts go to the wallet on your profile every Monday.</p></section>
</div>
<h2>Your maps</h2>
<div class="tw"><table><thead><tr><th>Map</th><th>Status</th><th class="r">Matches</th><th class="r">Human minutes</th><th class="r">Avg rating</th><th class="r">Earned</th></tr></thead><tbody>
 <tr><td>Iron Delta <span class="mut">· Large</span></td><td><span class="pill ok">Live</span></td><td class="r mono">412</td><td class="r mono">11.2k</td><td class="r mono">4.6</td><td class="r mono pos">4.37 SOL</td></tr>
 <tr><td>Glass Archipelago <span class="mut">· Medium</span></td><td><span class="pill ok">Live</span></td><td class="r mono">138</td><td class="r mono">6.1k</td><td class="r mono">4.2</td><td class="r mono pos">1.52 SOL</td></tr>
 <tr><td>Saltpan <span class="mut">· Small</span></td><td><span class="pill warn">In review</span></td><td class="r mono">–</td><td class="r mono">–</td><td class="r mono">–</td><td class="r mono">–</td></tr>
 <tr><td>Untitled Front <span class="mut">· draft</span></td><td><span class="pill info">Draft</span></td><td class="r mono">–</td><td class="r mono">–</td><td class="r mono">–</td><td class="r"><a href="/create" class="mut">Keep editing</a></td></tr>
</tbody></table></div>
"""
dscript = r"""
const V=[.31,.42,.38,.55,.61,.58,.72,.84],L=['Oct 13','Oct 20','Oct 27','Nov 3','Nov 10','Nov 17','Nov 24','Dec 1'];
const w=560,h=220,l=40,b=28,t=10,pw=w-l-12,ph=h-t-b,mx=1,bw=pw/V.length;let s='';
for(let k=0;k<=4;k++){const v=mx*k/4,y=t+ph-v/mx*ph;s+='<line x1="'+l+'" x2="'+(w-12)+'" y1="'+y+'" y2="'+y+'" stroke="#1f2f27"/><text x="'+(l-8)+'" y="'+(y+4)+'" text-anchor="end">'+v.toFixed(2)+'</text>'}
V.forEach((v,i)=>{const x=l+i*bw+bw*.18,bh=v/mx*ph,y=t+ph-bh;s+='<rect x="'+x+'" y="'+y+'" width="'+(bw*.64)+'" height="'+bh+'" rx="4" fill="'+(i===V.length-1?'#b9f55c':'#3c5a3f')+'"/><text x="'+(x+bw*.32)+'" y="'+(h-10)+'" text-anchor="middle">'+L[i]+'</text>'});
s+='<text x="'+(l+(V.length-1)*bw+bw*.5)+'" y="'+(t+ph-V[7]/mx*ph-8)+'" text-anchor="middle" style="fill:#edf1e6;font-weight:700">'+V[7]+'</text>';
$('#ch').innerHTML=s;
"""
page('moneyfront-creator.html', 'Moneyfront Creator Dashboard', 'Create', dbody, dscript, dcss)
print('create+creator ok')
