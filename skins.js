// ---- Moneyfront cosmetics: catalog + drawing helpers (shared by the Hideout page and the game) ----
const SKINS={
 territory:[
  {id:'classic',name:'Classic',price:0,tier:'Standard',desc:'Solid nation colour.'},
  {id:'stripes',name:'Warpaint',price:.05,tier:'Common',desc:'Diagonal battle stripes.'},
  {id:'checker',name:'Flagstone',price:.05,tier:'Common',desc:'Checkered paving.'},
  {id:'grid',name:'Survey Grid',price:.08,tier:'Rare',desc:'Cartographer’s grid lines.'},
  {id:'carbon',name:'Carbon Weave',price:.1,tier:'Rare',desc:'Woven carbon fibre.'},
  {id:'camo',name:'Jungle Camo',price:.12,tier:'Rare',desc:'Blotched woodland camouflage.'},
  {id:'topo',name:'Topographic',price:.15,tier:'Epic',desc:'Contour lines that follow the real terrain.'},
  {id:'circuit',name:'Circuitry',price:.2,tier:'Epic',desc:'Glowing circuit traces.'},
  {id:'gold',name:'Gold Rush',price:.5,tier:'Legendary',desc:'Gilded land that glitters as it spreads.'},
  {id:'hazard',name:'Hazard',price:null,season:1,tier:'Season',desc:'Black-and-yellow warning stripes.'},
  {id:'aurora',name:'Aurora',price:null,season:1,tier:'Season',desc:'Shifting northern-lights bands.'},
 ],
 border:[
  {id:'classic',name:'Classic',price:0,tier:'Standard',desc:'Dark ink outline.'},
  {id:'white',name:'Chalk',price:.03,tier:'Common',desc:'Crisp white edge.'},
  {id:'frost',name:'Frostline',price:.06,tier:'Rare',desc:'Icy blue rim.'},
  {id:'neon',name:'Neon',price:.1,tier:'Epic',desc:'Bright glow in your colour.'},
  {id:'gold',name:'Gilded',price:.25,tier:'Legendary',desc:'Solid gold frontier.'},
  {id:'ember',name:'Ember',price:null,season:1,tier:'Season',desc:'Glowing orange edge.'},
 ],
 trail:[
  {id:'classic',name:'Classic',price:0,tier:'Standard',desc:'Orange exhaust.'},
  {id:'fire',name:'Inferno',price:.05,tier:'Common',desc:'Deep red flame.'},
  {id:'plasma',name:'Plasma',price:.08,tier:'Rare',desc:'Electric blue plume.'},
  {id:'toxic',name:'Toxic',price:.08,tier:'Rare',desc:'Radioactive green.'},
  {id:'royal',name:'Royal',price:.2,tier:'Epic',desc:'Golden comet tail.'},
  {id:'rainbow',name:'Prism',price:.3,tier:'Legendary',desc:'Full-spectrum trail.'},
  {id:'comet',name:'Comet',price:null,season:1,tier:'Season',desc:'Icy white comet tail.'},
 ],
 blast:[
  {id:'classic',name:'Classic',price:0,tier:'Standard',desc:'Fireball.'},
  {id:'plasma',name:'Plasma Burst',price:.08,tier:'Rare',desc:'Blue energy shockwave.'},
  {id:'toxic',name:'Toxic Cloud',price:.08,tier:'Rare',desc:'Green fallout.'},
  {id:'void',name:'Void',price:.15,tier:'Epic',desc:'Purple implosion.'},
  {id:'gold',name:'Midas',price:.3,tier:'Legendary',desc:'Golden blast that sparkles.'},
  {id:'nova',name:'Nova',price:null,season:1,tier:'Season',desc:'White-hot pink flash.'},
 ],
 boat:[
  {id:'classic',name:'Classic',price:0,tier:'Standard',desc:'Your nation colour.'},
  {id:'ivory',name:'Ivory',price:.05,tier:'Common',desc:'Bone-white hulls.'},
  {id:'stealth',name:'Stealth',price:.1,tier:'Rare',desc:'Matte black hulls.'},
  {id:'gold',name:'Treasure Fleet',price:.2,tier:'Epic',desc:'Gold-plated boats and warships.'},
  {id:'crimson',name:'Crimson Fleet',price:null,season:1,tier:'Season',desc:'Deep red hulls.'},
 ],
 color:[
  {id:'#2f80ed',name:'Cobalt',price:0,tier:'Standard',desc:'Nation colour.'},
  {id:'#e6194b',name:'Scarlet',price:0,tier:'Standard',desc:'Nation colour.'},
  {id:'#3cb44b',name:'Forest',price:0,tier:'Standard',desc:'Nation colour.'},
  {id:'#f58231',name:'Tangerine',price:0,tier:'Standard',desc:'Nation colour.'},
  {id:'#ffe119',name:'Sun',price:.02,tier:'Common',desc:'Nation colour.'},
  {id:'#46e0e0',name:'Glacier',price:.02,tier:'Common',desc:'Nation colour.'},
  {id:'#911eb4',name:'Royal Purple',price:.02,tier:'Common',desc:'Nation colour.'},
  {id:'#f032e6',name:'Orchid',price:.02,tier:'Common',desc:'Nation colour.'},
  {id:'#ff6f61',name:'Coral',price:.02,tier:'Common',desc:'Nation colour.'},
  {id:'#b9f55c',name:'Signal Lime',price:.03,tier:'Rare',desc:'Nation colour.'},
  {id:'#f5f5f0',name:'Snow',price:.04,tier:'Rare',desc:'Nation colour.'},
  {id:'#1c1f24',name:'Obsidian',price:.05,tier:'Epic',desc:'Nation colour.'},
  {id:'#14b8a6',name:'Teal',price:null,season:1,tier:'Season',desc:'Nation colour.'},
  {id:'#ff3d81',name:'Neon Rose',price:null,season:1,tier:'Season',desc:'Nation colour.'},
  {id:'#c9a227',name:'Bullion',price:null,season:1,tier:'Season',desc:'Nation colour.'},
 ],
};
const SKIN_CATS=[['territory','Territory'],['border','Borders'],['trail','Missile trails'],['blast','Explosions'],['boat','Fleet']];
const TIER_COL={Standard:'#83958a',Common:'#cfd8cc',Rare:'#5fb3e8',Epic:'#b49cff',Legendary:'#ffd34d',Season:'#ff8a5c'};
// ---- Ownership, prices, weekly shelf, bundles, season pass ----
// Prototype: ownership, balance and XP live in this browser. At launch the server is the source of truth.
const PASS={season:1,name:'Frontline',tiers:30,xpPer:400,price:.4,
 free:{2:['color','#14b8a6'],6:['border','white'],12:['border','ember'],18:['trail','comet'],24:['blast','nova'],30:['territory','stripes']},
 prem:{1:['boat','crimson'],4:['territory','hazard'],7:['color','#ff3d81'],10:['trail','fire'],14:['blast','void'],17:['color','#c9a227'],20:['territory','topo'],23:['border','neon'],26:['boat','stealth'],30:['territory','aurora']}};
const BUNDLES=[
 {id:'midas',name:'Midas Collection',off:.32,desc:'Everything gold.',items:[['territory','gold'],['border','gold'],['trail','royal'],['blast','gold'],['boat','gold']]},
 {id:'plasma',name:'Plasma Ops',off:.3,desc:'Electric blue from border to blast.',items:[['territory','circuit'],['border','frost'],['trail','plasma'],['blast','plasma']]},
 {id:'fallout',name:'Fallout',off:.3,desc:'Camouflage and radioactive green.',items:[['territory','camo'],['border','neon'],['trail','toxic'],['blast','toxic']]},
 {id:'ghost',name:'Ghost Fleet',off:.3,desc:'Matte black and a void blast.',items:[['territory','carbon'],['border','white'],['boat','stealth'],['blast','void']]},
];
const SHOP_CATS=[...SKIN_CATS,['color','Colours']];
function lsGet(k,d){try{const v=localStorage.getItem(k);return v===null?d:v}catch(_){return d}}
function lsSet(k,v){try{localStorage.setItem(k,v)}catch(_){}}
function ownLoad(){let o={};try{o=JSON.parse(lsGet('mf_owned','{}'))||{}}catch(_){}return o}
function ownAdd(cat,id){const o=ownLoad();o[cat]=o[cat]||[];if(!o[cat].includes(id))o[cat].push(id);lsSet('mf_owned',JSON.stringify(o))}
function itemOf(cat,id){return(SKINS[cat]||[]).find(s=>s.id===id)}
function xpGet(){return Math.max(0,+lsGet('mf_xp','0')||0)}
function passLevel(){return Math.min(PASS.tiers,Math.floor(xpGet()/PASS.xpPer))}
function passPremium(){return ownLoad().pass===PASS.season}
function passTierOf(cat,id){for(const tr of ['free','prem'])for(const k in PASS[tr]){const r=PASS[tr][k];if(r[0]===cat&&r[1]===id)return{track:tr,tier:+k}}return null}
function isOwned(cat,id){const it=itemOf(cat,id);if(!it)return false;if(it.price===0)return true;const o=ownLoad();if((o[cat]||[]).includes(id))return true;
 const lv=passLevel(),pr=o.pass===PASS.season;for(const tr of ['free','prem']){if(tr==='prem'&&!pr)continue;for(const k in PASS[tr]){const r=PASS[tr][k];if(+k<=lv&&r[0]===cat&&r[1]===id)return true}}return false}
function balGet(){return Math.max(0,Math.round((+lsGet('mf_bal','0')||0)*1000)/1000)}
function balSet(v){lsSet('mf_bal',String(Math.round(v*1000)/1000))}
function weekNo(now){return Math.floor(((now||Date.now())/864e5+3)/7)}
function weekEnds(now){return((weekNo(now)+1)*7-3)*864e5}
function featured(now){let a=weekNo(now)*2654435761>>>0;const rnd=()=>{a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296};
 const pool=[];for(const[k]of SHOP_CATS)for(const s of SKINS[k])if(s.price>0)pool.push([k,s.id]);for(let i=pool.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[pool[i],pool[j]]=[pool[j],pool[i]]}
 const out=[],seen=new Set();for(const p of pool){if(seen.has(p[0])&&out.length<SHOP_CATS.length)continue;seen.add(p[0]);out.push(p);if(out.length===4)break}return out}
const FEATURE_OFF=.2;
function isFeatured(cat,id){return featured().some(f=>f[0]===cat&&f[1]===id)}
function priceOf(cat,id){const it=itemOf(cat,id);if(!it||it.price==null)return null;return isFeatured(cat,id)?Math.round(it.price*(1-FEATURE_OFF)*1000)/1000:it.price}
function bundleBase(b){let s=0;for(const[c,i]of b.items)if(!isOwned(c,i))s+=itemOf(c,i).price;return s}
function bundlePrice(b){return Math.round(bundleBase(b)*(1-b.off)*100)/100}
function bundleFull(b){return b.items.reduce((a,[c,i])=>a+itemOf(c,i).price,0)}
function buy(kind,cat,id){// returns '' on success or a reason
 let cost,give;
 if(kind==='item'){if(isOwned(cat,id))return 'You already own this.';cost=priceOf(cat,id);if(cost==null)return 'Season pass reward: not for sale.';give=()=>ownAdd(cat,id)}
 else if(kind==='bundle'){const b=BUNDLES.find(x=>x.id===id);if(!b)return 'Unknown bundle.';cost=bundlePrice(b);if(cost<=0)return 'You already own everything in this bundle.';give=()=>{for(const[c,i]of b.items)ownAdd(c,i)}}
 else if(kind==='pass'){if(passPremium())return 'You already have the premium pass.';cost=PASS.price;give=()=>{const o=ownLoad();o.pass=PASS.season;lsSet('mf_owned',JSON.stringify(o))}}
 else return 'Unknown purchase.';
 const bal=balGet();if(bal+1e-9<cost)return 'Not enough SOL: you need '+cost+' SOL and have '+bal+'.';
 balSet(bal-cost);give();
 let log=[];try{log=JSON.parse(lsGet('mf_purchases','[]'))}catch(_){}log.unshift({kind,cat,id,cost,t:Date.now()});lsSet('mf_purchases',JSON.stringify(log.slice(0,100)));
 return '';
}
function skinLoad(){let e={};try{e=JSON.parse(localStorage.getItem('mf_equip')||'{}')}catch(_){}for(const[k]of SKIN_CATS)if(!SKINS[k].some(s=>s.id===e[k])||!isOwned(k,e[k]))e[k]='classic';return e}
function colorLoad(){const c=lsGet('mf_color','#2f80ed');return isOwned('color',c)?c:'#2f80ed'}
function skinSave(e){try{localStorage.setItem('mf_equip',JSON.stringify(e))}catch(_){}}
function skinHash(x,y){let h=(x*374761393+y*668265263)|0;h=(h^(h>>>13))*1274126177|0;return((h^(h>>>16))>>>0)/4294967296}
// brightness/colour for one territory cell; base = [r,g,b]; returns [r,g,b]
function skinCell(id,x,y,base,el){
 let [r,g,b]=base,k=1;
 switch(id){
  case 'stripes':k=((x+y)>>2)&1?1:.72;break;
  case 'checker':k=(((x>>2)+(y>>2))&1)?1:.76;break;
  case 'grid':k=(x%6===0||y%6===0)?.62:1;break;
  case 'carbon':k=((((x+y)&3)<2)!==(((x-y)&3)<2))?.8:1.04;break;
  case 'camo':{const n=Math.sin(x*.21+Math.sin(y*.17)*2)+Math.sin(y*.23+Math.sin(x*.13)*2);k=n>.7?.66:n>-.4?.84:1.05;r=r*.85+40*.15;g=g*.85+70*.15;b=b*.85+30*.15;break}
  case 'topo':{const e=el===undefined?(Math.sin(x*.09)+Math.cos(y*.08))*.5:el,f=(e*36)%1;k=f<.14?.58:1;break}
  case 'circuit':{const on=(x%8===0&&y%3!==0)||(y%8===0&&x%3!==0)||(x%8===4&&y%8===4);if(on){r=Math.min(255,r*.5+200*.5);g=Math.min(255,g*.5+240*.5);b=Math.min(255,b*.5+255*.5)}else k=.82;break}
  case 'hazard':{const on=((x+y)>>2)&1;if(on){r=r*.25+245*.75;g=g*.25+200*.75;b=b*.25+30*.75}else{r=r*.3+22*.7;g=g*.3+22*.7;b=b*.3+24*.7}break}
  case 'aurora':{const w=Math.sin(x*.12+Math.sin(y*.09)*2.2)*.5+.5,v=Math.sin(y*.05+x*.02)*.5+.5;r=r*.45+(40+120*v)*.55;g=g*.45+(200+50*w)*.55;b=b*.45+(150+100*(1-w))*.55;k=.95+.1*w;break}
  case 'gold':{r=r*.35+217*.65;g=g*.35+180*.65;b=b*.35+74*.65;const h=skinHash(x,y);k=h>.985?1.45:h>.9?1.12:((x+y)%7===0?1.06:.94);break}
 }
 return[Math.min(255,r*k),Math.min(255,g*k),Math.min(255,b*k)];
}
function skinBorder(id,base){
 switch(id){case 'white':return[235,240,236];case 'frost':return[170,225,255];case 'gold':return[240,200,80];case 'ember':return[255,130,40];
  case 'neon':return[Math.min(255,base[0]*1.25+60),Math.min(255,base[1]*1.25+60),Math.min(255,base[2]*1.25+60)];
  default:return[base[0]*.55,base[1]*.55,base[2]*.55]}
}
// missile trail segment j (1 = nearest the head, 8 = oldest) -> rgba string
function skinTrail(id,j,t){
 const a=.9-j*.1;
 switch(id){case 'fire':return'rgba(255,'+(110-j*9)+',30,'+a+')';case 'plasma':return'rgba('+(80+j*6)+',200,255,'+a+')';case 'toxic':return'rgba(150,255,'+(90+j*5)+','+a+')';
  case 'royal':return'rgba(255,'+(220-j*6)+',90,'+a+')';case 'comet':return'rgba('+(235-j*10)+','+(245-j*6)+',255,'+a+')';case 'rainbow':return'hsla('+((t*400+j*40)%360)+',95%,62%,'+a+')';default:return'rgba(255,'+(180-j*12)+',80,'+a+')'}
}
function skinBlast(id){return{classic:[255,140,50,255,230,160],plasma:[90,190,255,200,240,255],toxic:[120,255,90,220,255,180],void:[150,80,255,220,190,255],gold:[255,210,80,255,245,190],nova:[255,120,200,255,240,250]}[id]||[255,140,50,255,230,160]}
function skinHull(id){return{ivory:'#e8e2d0',stealth:'#22292e',gold:'#c9a227',crimson:'#8b1e2d'}[id]||null}
