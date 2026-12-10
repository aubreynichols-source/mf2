// Shared header, footer and account state for the site pages. Load at the end of <body>.
(function(){
 const path=location.pathname.replace(/\.html$/,'').replace(/\/$/,'')||'/';
 const LINKS=[['/game','Play'],['/lobby','Lobby'],['/leaderboard','Leaderboard'],['/create','Create'],['/hideout','Hideout'],['/profile','Profile']];
 const h=document.createElement('header');h.className='top';
 h.innerHTML='<div class="top-in"><a class="logo" href="/"><i>T</i><b>TILEWARS</b></a><nav class="nav" aria-label="Main">'+LINKS.map(([u,n])=>'<a href="'+u+'"'+(path===u?' class="on"':'')+'>'+n+'</a>').join('')+'</nav><a class="bal" id="twBadge" href="/signin">Sign in</a></div>';
 document.body.prepend(h);
 const f=document.createElement('footer');f.className='foot';
 f.innerHTML='<div class="foot-in"><div><a href="/how-to-play">How to play</a><a href="/about">About &amp; contact</a><a href="/terms">Terms</a><a href="/terms#privacy">Privacy &amp; ads</a><a href="/math">Game math</a><a href="/settings">Settings</a><a href="/waitlist">Waitlist</a></div><div>Tilewars · free to play</div></div>';
 document.body.append(f);
 const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
 const localXp=()=>{try{return Math.max(0,+localStorage.getItem('mf_xp')||0)}catch(_){return 0}};
 const level=xp=>1+Math.floor(Math.sqrt(Math.max(0,xp)/200));
 const TW=window.TW={me:null,esc,localXp,level,
  xp(){return Math.max(TW.me?TW.me.xp+(TW.me.solo||0):0,localXp())},
  toast(msg){let t=document.getElementById('twToast');if(!t){t=document.createElement('div');t.id='twToast';t.className='toast';t.setAttribute('role','status');document.body.append(t)}t.textContent=msg;t.classList.add('show');clearTimeout(t._h);t._h=setTimeout(()=>t.classList.remove('show'),1600)}};
 TW.ready=fetch('/api/me',{credentials:'include'}).then(r=>r.json()).then(j=>{TW.me=j.user||null}).catch(()=>{}).then(()=>{
  const b=document.getElementById('twBadge');
  if(TW.me){b.href='/profile';b.innerHTML='Lv <b>'+level(TW.xp())+'</b> · '+esc(TW.me.name)}
  else if(localXp()>0)b.innerHTML='Guest · Lv <b>'+level(localXp())+'</b>';
 });
})();
