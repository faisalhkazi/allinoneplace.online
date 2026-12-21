/* Free Tool Hubs — shared UI: theme, header, footer, search, favorites, recents, homepage. */
(function(){
'use strict';
var CATS=window.AOP_CATEGORIES||[], TOOLS=window.AOP_TOOLS||[], CFG=window.AOP_CONFIG||{};
var $=function(s,r){return (r||document).querySelector(s)}, $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var U=function(u){return /^(\/|https?:)/.test(u)?u:'/'+u};
var esc=function(v){return String(v==null?'':v).replace(/[&<>"']/g,function(m){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]})};
CATS=CATS.filter(function(c){return TOOLS.some(function(t){return t.c===c.id})});
var catName={};CATS.forEach(function(c){catName[c.id]=c.name});
TOOLS.forEach(function(t){t.id=t.u.replace(/\.html/,'').replace(/[^a-z0-9]+/gi,'-').replace(/^-|-$/g,'')});
var byId={};TOOLS.forEach(function(t){byId[t.id]=t});

/* Safe storage */
var store={get:function(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v):d}catch(e){return d}},set:function(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};

/* Icons (24px stroke) */
var P={
 calculators:'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M12 12h2M16 12h0M8 16h2M12 16h2M16 16h0"/>',
 business:'<path d="M3 17l5-5 4 4 8-9"/><path d="M15 7h5v5"/>',
 finance:'<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18M7 15h3"/>',
 developer:'<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13 6l-2 12"/>',
 website:'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
 qa:'<path d="M9 4h6M10 4v3M14 4v3"/><rect x="7" y="7" width="10" height="13" rx="5"/><path d="M3 12h4M17 12h4M4 18l3-2M20 18l-3-2"/>',
 teacher:'<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11.5V16c0 1.5 3 3 6 3s6-1.5 6-3v-4.5M22 9v6"/>',
 career:'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 012-2h2a2 2 0 012 2v2M3 13h18"/>',
 gaming:'<rect x="2" y="7" width="20" height="11" rx="5"/><path d="M7 10v5M4.5 12.5h5M15.5 11h.01M18 14h.01"/>',
 text:'<path d="M4 6h16M4 11h10M4 16h16M4 21h8"/>',
 media:'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9.5v5l4.5-2.5z"/>',
 health:'<path d="M12 20s-7-4.4-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.600-7 10-7 10z"/>',
 converters:'<path d="M7 4L3 8l4 4M3 8h14M17 20l4-4-4-4M21 16H7"/>',
 islamic:'<path d="M20 14.5A8 8 0 019.5 4a8 8 0 1010.5 10.5z"/>',
 create:'<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M18 15l.8 2.2L21 18l-2.2.8L18 21l-.8-2.2L15 18l2.2-.8z"/>'
};
var svg=function(p,extra){return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'+(extra||'')+'>'+p+'</svg>'};
var ICON_SEARCH=svg('<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>');
var ICON_STAR=svg('<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9 6.8 19.6l1-5.8L3.5 9.7l5.9-.9z"/>');
var ICON_MOON=svg('<path d="M20 14.5A8 8 0 019.5 4a8 8 0 1010.5 10.5z"/>'), ICON_SUN=svg('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5L19 19M19 5l-1.5 1.5M6.5 17.5L5 19"/>'), ICON_MENU=svg('<path d="M4 7h16M4 12h16M4 17h16"/>');

/* Theme */
function applyTheme(t){if(t==='light'||t==='dark')document.documentElement.setAttribute('data-theme',t);else document.documentElement.removeAttribute('data-theme')}
function isDark(){var t=document.documentElement.getAttribute('data-theme');return t!=='light'}
applyTheme(store.get('aop-theme',null));

/* Header / footer */
var NAV_CATS=['calculators','developer','career'].filter(function(id){return catName[id]});
var NAV_MORE=['business','text','health','converters','media'].filter(function(id){return catName[id]});
function renderHeader(){
  var host=$('#aop-header');if(!host)return;
  var page=(/^\/(index\.html)?$/.test(location.pathname)?'index.html':'x');
  var links=NAV_CATS.map(function(id){return '<a href="/?c='+id+'#browse">'+esc(catName[id])+'</a>'}).join('');
  var mlink=function(id,c){return '<a'+(c?' class="'+c+'"':'')+' href="/?c='+id+'#browse">'+esc(catName[id])+'</a>'};
  if(NAV_MORE.length)links+=NAV_MORE.map(function(id){return mlink(id,'aop-xc')}).join('')+'<details class="aop-more"><summary>More</summary><div class="aop-mm">'+NAV_MORE.map(function(id){return mlink(id)}).join('')+'</div></details>';
  host.outerHTML='<header class="aop-header"><div class="wrap">'+
   '<a class="aop-brand" href="/" aria-label="Free Tool Hubs home"><img src="/assets/favicon.svg" alt="" width="28" height="28"><span>Free Tool Hubs</span></a>'+
   '<nav class="aop-nav" id="aopNav" aria-label="Primary"><a href="/#browse" '+(page==='index.html'?'aria-current="page"':'')+'>All tools</a>'+links+'<a class="aop-hl" href="/resume-builder.html">Free ATS Resume</a><a class="aop-tt" href="/teacher-toolkit/">Teacher Toolkit</a><a class="aop-gm" href="/gaming/">Gaming Tools</a><a class="aop-ap" href="/apps/">Premium Apps</a>'+(CFG.youtube?'<a class="aop-yt" href="'+esc(CFG.youtube)+'" target="_blank" rel="noopener">&#9654; YouTube</a>':'')+'</nav>'+
   '<a class="aop-icon-btn" href="/dashboard/" aria-label="Your dashboard: favorites and history" title="Your dashboard">'+ICON_STAR+'</a>'+
   '<button class="aop-icon-btn" id="aopSearchBtn" type="button" aria-label="Search tools">'+ICON_SEARCH+'</button>'+
   '<button class="aop-icon-btn" id="aopTheme" type="button" aria-label="Toggle light and dark mode"></button>'+
   '<button class="aop-icon-btn aop-menu-btn" id="aopMenu" type="button" aria-label="Menu" aria-expanded="false" aria-controls="aopNav">'+ICON_MENU+'</button>'+
   '</div></header>';
  var tb=$('#aopTheme');
  function paint(){tb.innerHTML=isDark()?ICON_SUN:ICON_MOON}
  paint();
  tb.addEventListener('click',function(){var next=isDark()?'light':'dark';store.set('aop-theme',next);applyTheme(next);paint()});
  var mb=$('#aopMenu'),nav=$('#aopNav');
  document.addEventListener('click',function(e){var d=$('.aop-more');if(d&&d.open&&!d.contains(e.target))d.open=false});
  mb.addEventListener('click',function(){var o=mb.getAttribute('aria-expanded')==='true';mb.setAttribute('aria-expanded',String(!o));nav.classList.toggle('open',!o)});
  $('#aopSearchBtn').addEventListener('click',function(){
    var i=$('#toolSearch');
    if(i){i.scrollIntoView({block:'center',behavior:'smooth'});i.focus()} else location.href='/#search';
  });
}
function renderFooter(){
  var host=$('#aop-footer');if(!host)return;
  var catLinks=CATS.slice(0,6).map(function(c){return '<li><a href="/?c='+c.id+'#browse">'+esc(c.name)+'</a></li>'}).join('');
  var more=CATS.slice(6).map(function(c){return '<li><a href="/?c='+c.id+'#browse">'+esc(c.name)+'</a></li>'}).join('');
  var yt=CFG.youtube?'<li><a href="'+esc(CFG.youtube)+'" rel="noopener" target="_blank">YouTube</a></li>':'';
  host.outerHTML='<footer class="aop-footer"><div class="wrap">'+
   '<div class="foot-cols">'+
    '<div><div class="fh">Free Tool Hubs</div><p style="margin:0;max-width:30ch">Practical tools for work, business, creativity and everyday life.</p></div>'+
    '<div><div class="fh">Tools</div><ul>'+catLinks+'</ul></div>'+
    '<div><div class="fh">More</div><ul>'+more+'<li><a href="/templates.html">Templates</a></li><li><a href="/videos.html">Videos</a></li><li><a href="/apps/">Premium Apps</a></li>'+yt+'</ul></div>'+
    '<div><div class="fh">Company</div><ul><li><a href="/guides/">Guides</a></li><li><a href="/about.html">About</a></li><li><a href="/hire-me/">Hire me</a></li><li><a href="/contact.html">Contact</a></li><li><a href="/privacy-policy.html">Privacy Policy</a></li><li><a href="/terms.html">Terms &amp; Conditions</a></li><li><a href="/disclaimer.html">Disclaimer</a></li><li><a href="/affiliate-disclosure.html">Affiliate Disclosure</a></li><li><a href="#" id="adChoices" hidden>Ad choices</a></li></ul></div>'+
   '</div>'+
   '<div class="foot-note"><span>© '+new Date().getFullYear()+' Free Tool Hubs. Results are for general information; verify financial, tax or legal decisions with a qualified professional.</span></div>'+
  '</div></footer>';
}

/* Favorites & recents */
var favs=store.get('aop-favs',[]), recents=store.get('aop-recents',[]);
function isFav(id){return favs.indexOf(id)>-1}
function toggleFav(id){var i=favs.indexOf(id);if(i>-1)favs.splice(i,1);else favs.unshift(id);store.set('aop-favs',favs)}
var history=store.get('aop-history',[]);
function pushRecent(id){
  if(!byId[id])return;
  recents=[id].concat(recents.filter(function(x){return x!==id})).slice(0,8);store.set('aop-recents',recents);
  var now=Date.now(),last=history[0];
  if(!(last&&last.id===id&&now-last.t<60000)){history.unshift({id:id,t:now});history=history.slice(0,60);store.set('aop-history',history)}
}
/* Recommendations: weight categories by favorites (3), recent tools (1) and history; skip tools already saved */
function recommend(n){
  var w={},skip={};
  favs.forEach(function(id){var t=byId[id];if(t){w[t.c]=(w[t.c]||0)+3;skip[id]=1}});
  recents.forEach(function(id){var t=byId[id];if(t){w[t.c]=(w[t.c]||0)+1;skip[id]=1}});
  history.forEach(function(h){var t=byId[h.id];if(t)w[t.c]=(w[t.c]||0)+.25});
  return TOOLS.filter(function(t){return !skip[t.id]&&w[t.c]}).map(function(t){return{t:t,s:w[t.c]*2+(t.pop?1:0)+(t.added?.5:0)}})
    .sort(function(a,b){return b.s-a.s||a.t.n.localeCompare(b.t.n)}).slice(0,n).map(function(x){return x.t});
}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-id]');if(a)pushRecent(a.getAttribute('data-id'))});

/* Public API for page scripts (dashboard) */
var API=window.AOP={};

/* Cards */
function card(t,opts){
  opts=opts||{};
  var star='<button class="fav-btn" type="button" data-fav="'+t.id+'" aria-pressed="'+isFav(t.id)+'" aria-label="Favorite '+esc(t.n)+'">'+ICON_STAR+'</button>';
  return '<div class="card-wrap" style="position:relative;display:flex">'+star+
   '<a class="card" style="flex:1" href="'+esc(U(t.u))+'" data-id="'+t.id+'">'+
   '<span class="ico">'+svg(P[t.c]||P.create)+'</span>'+
   (opts.badge?'<span class="badge">'+esc(opts.badge)+'</span>':'')+
   '<h3>'+esc(t.n)+'</h3><p>'+esc(t.d)+'</p><span class="meta">'+esc(catName[t.c]||'')+'</span></a></div>';
}
function row(t,opts){
  opts=opts||{};
  var star='<button class="fav-btn row-fav" type="button" data-fav="'+t.id+'" aria-pressed="'+isFav(t.id)+'" aria-label="Favorite '+esc(t.n)+'">'+ICON_STAR+'</button>';
  return '<div class="prow-wrap"><a class="prow" href="'+esc(U(t.u))+'" data-id="'+t.id+'" title="'+esc(t.d)+'"><span class="ico">'+svg(P[t.c]||P.create)+'</span><span class="pn">'+esc(t.n)+'</span><small>'+esc(opts.badge||catName[t.c]||'')+'</small></a>'+star+'</div>';
}
function wireFavs(root){
  $$('[data-fav]',root||document).forEach(function(b){
    if(b._w)return;b._w=1;
    b.addEventListener('click',function(e){e.preventDefault();e.stopPropagation();var id=b.getAttribute('data-fav');toggleFav(id);
      $$('[data-fav="'+id+'"]').forEach(function(x){x.setAttribute('aria-pressed',String(isFav(id)))});renderForYou();if(API.onChange)API.onChange()});
  });
}

/* Search */
function score(t,q){
  var n=t.n.toLowerCase(),words=n.split(/\s+/),hay=(t.d+' '+(t.k||'')+' '+(catName[t.c]||'')).toLowerCase(),s=0;
  q.split(/\s+/).forEach(function(w){
    if(!w)return;
    if(n===w)s+=100;else if(n.indexOf(w)===0)s+=60;else if(words.some(function(x){return x.indexOf(w)===0}))s+=40;else if(n.indexOf(w)>-1)s+=25;else if(hay.indexOf(w)>-1)s+=10;else s-=1000;
  });
  return s;
}
function search(q){q=q.trim().toLowerCase();if(!q)return[];return TOOLS.map(function(t){return{t:t,s:score(t,q)}}).filter(function(x){return x.s>0}).sort(function(a,b){return b.s-a.s}).slice(0,8).map(function(x){return x.t})}
function initSearch(){
  var input=$('#toolSearch'),box=$('#suggest');if(!input||!box)return;
  var items=[],sel=-1;
  function close(){box.hidden=true;input.setAttribute('aria-expanded','false');sel=-1}
  function paint(){
    $$('a',box).forEach(function(a,i){a.setAttribute('aria-selected',String(i===sel))});
  }
  function open(){
    var q=input.value;items=search(q);
    if(!q.trim()){close();return}
    box.innerHTML=items.length?items.map(function(t,i){return '<a role="option" id="sg'+i+'" href="'+esc(U(t.u))+'" data-id="'+t.id+'" aria-selected="false"><span><strong>'+esc(t.n)+'</strong><small>'+esc(t.d)+'</small></span><span class="tag">'+esc(catName[t.c])+'</span></a>'}).join(''):'<div class="none">No tool matches “'+esc(q.trim())+'”. Try a shorter word, like “json” or “loan”.</div>';
    box.hidden=false;input.setAttribute('aria-expanded','true');sel=-1;
  }
  input.addEventListener('input',open);
  input.addEventListener('focus',open);
  input.addEventListener('keydown',function(e){
    if(e.key==='ArrowDown'&&items.length){e.preventDefault();sel=(sel+1)%items.length;paint();input.setAttribute('aria-activedescendant','sg'+sel)}
    else if(e.key==='ArrowUp'&&items.length){e.preventDefault();sel=(sel<=0?items.length:sel)-1;paint();input.setAttribute('aria-activedescendant','sg'+sel)}
    else if(e.key==='Enter'&&items.length){e.preventDefault();var t=items[sel>-1?sel:0];pushRecent(t.id);location.href=U(t.u)}
    else if(e.key==='Escape'){close();input.blur()}
  });
  document.addEventListener('click',function(e){if(!e.target.closest('.search'))close()});
  document.addEventListener('keydown',function(e){
    if(e.key==='/'&&!/input|textarea|select/i.test((document.activeElement||{}).tagName||'')&&!e.metaKey&&!e.ctrlKey){e.preventDefault();input.focus()}
  });
  if(location.hash==='#search')input.focus();
}

/* Homepage */
var activeCat='all';
function renderForYou(){
  var sec=$('#foryou');if(!sec)return;
  var f=favs.map(function(i){return byId[i]}).filter(Boolean), r=recents.map(function(i){return byId[i]}).filter(Boolean).filter(function(t){return favs.indexOf(t.id)<0});
  var list=f.concat(r).slice(0,8);
  sec.hidden=!list.length;if(!list.length)return;
  $('#foryouGrid').innerHTML=list.map(function(t){return row(t,{badge:isFav(t.id)?'Favorite':'Recent'})}).join('');
  wireFavs(sec);
}
function renderRecs(){
  var sec=$('#recs');if(!sec)return;
  var list=recommend(4);sec.hidden=!list.length;if(!list.length)return;
  $('#recsGrid').innerHTML=list.map(function(t){return row(t)}).join('');wireFavs(sec);
}
function renderBrowse(){
  var grid=$('#browseGrid');if(!grid)return;
  var list=TOOLS.filter(function(t){return activeCat==='all'||t.c===activeCat});
  var shown=expanded?list:list.slice(0,LIMIT);grid.innerHTML=shown.map(function(t){return row(t)}).join('');wireFavs(grid);var mb=$('#browseMore');if(mb){mb.hidden=expanded||list.length<=LIMIT;mb.textContent='Show all '+list.length+' tools'}
  $$('#chips .chip').forEach(function(c){c.setAttribute('aria-pressed',String(c.getAttribute('data-c')===activeCat))});
  var cnt=$('#browseCount');if(cnt)cnt.textContent=list.length+' tool'+(list.length===1?'':'s');
}
var CAT_IMG={calculators:'calculators',business:'business',finance:'loans',developer:'developer',website:'website-tools',qa:'testing',career:'career',teacher:'teacher',gaming:'developer',islamic:'islamic',create:'templates',text:'website-tools',media:'templates',health:'calculators',converters:'business'};
var expanded=false,LIMIT=12;
function showBrowse(scroll){var b=$('#browse');if(!b)return;b.hidden=false;if(scroll)b.scrollIntoView({behavior:'smooth'})}
function initHome(){
  if(!$('#browseGrid'))return;
  $('#popGrid').innerHTML=TOOLS.filter(function(t){return t.pop}).slice(0,8).map(function(t){return row(t)}).join('');wireFavs($('#popGrid'));
  $('#catGrid').innerHTML=CATS.map(function(c,i){
    var n=TOOLS.filter(function(t){return t.c===c.id}).length;
    return '<a class="tile" href="/?c='+c.id+'#browse" data-cat="'+c.id+'" style="--i:'+i+';--img:url(/assets/tiles/'+(CAT_IMG[c.id]||'calculators')+'.webp)"><span class="tile-ico">'+svg(P[c.id])+'</span><span class="tile-txt"><span class="tile-pill">'+n+' tools</span><strong>'+esc(c.name)+'</strong>'+(c.blurb?'<span class="tile-blurb">'+esc(c.blurb)+'</span>':'')+'<span class="tile-cta">Browse '+esc(c.name)+' &rarr;</span></span></a>';
  }).join('');
  $('#chips').innerHTML='<button class="chip" type="button" data-c="all">All</button>'+CATS.map(function(c){return '<button class="chip" type="button" data-c="'+c.id+'">'+esc(c.name)+'</button>'}).join('');
  $('#chips').addEventListener('click',function(e){var b=e.target.closest('.chip');if(!b)return;activeCat=b.getAttribute('data-c');expanded=false;renderBrowse()});
  $('#catGrid').addEventListener('click',function(e){var a=e.target.closest('[data-cat]');if(!a)return;e.preventDefault();activeCat=a.getAttribute('data-cat');expanded=false;renderBrowse();window.history.replaceState(null,'','?c='+activeCat+'#browse');showBrowse(true)});
  $('#showAll').addEventListener('click',function(){activeCat='all';expanded=false;renderBrowse();showBrowse(true)});
  window.addEventListener('hashchange',function(){if(location.hash==='#browse'){showBrowse(true)}});
  $('#browseMore').addEventListener('click',function(){expanded=true;renderBrowse()});
  var q=new URLSearchParams(location.search).get('c');if(q&&catName[q])activeCat=q;
  var qk=$('#quick');if(qk){var names=['EMI Calculator','JSON Formatter','Resume Builder','QR Code Generator','Password Generator'];qk.innerHTML='<span>Popular:</span>'+names.map(function(n){var t=TOOLS.filter(function(x){return x.n===n})[0];return t?'<a href="'+esc(U(t.u))+'" data-id="'+t.id+'">'+esc(n)+'</a>':''}).join('')}
  var nl=$('#newsletter');if(CFG.newsletterAction){nl.hidden=false;$('#newsForm').setAttribute('action',CFG.newsletterAction)}
  $('#toolCount').textContent=TOOLS.length;
  $('#showAll').textContent='Browse all '+TOOLS.length+' tools';
  if(q||location.hash==='#browse')showBrowse(false);
  renderBrowse();renderForYou();renderRecs();wireFavs();
  if(location.hash==='#browse'&&q)setTimeout(function(){$('#browse').scrollIntoView()},50);
}

/* Related tools on tool pages: same category, newest first */
function renderRelated(here){
  var host=$('#related');if(!host)return;
  var cur=TOOLS.filter(function(t){return t.u===here})[0];
  var cat=(cur&&cur.c)||host.getAttribute('data-cat');
  var list=TOOLS.filter(function(t){return t.c===cat&&t!==cur}).sort(function(a,b){return (b.added||'')<(a.added||'')?-1:1}).slice(0,4);
  var partner=cur&&cur.r?TOOLS.filter(function(t){return t.u===cur.r})[0]:null;
  if(partner&&list.indexOf(partner)<0&&partner!==cur){list=list.slice(0,3);list.push(partner)}
  if(!list.length){host.hidden=true;return}
  var rg=$('#relatedGrid');rg.className='plist';rg.removeAttribute('style');rg.innerHTML=list.map(function(t){return row(t)}).join('');wireFavs(host);
}

/* Favorite + share controls on tool pages */
function initToolPage(here){
  var lede=$('main .lede');if(!lede||!document.body.getAttribute('data-tool'))return;
  var t=TOOLS.filter(function(x){return x.u===here})[0];
  var rel=$('#related'),H=(window.AOP_CONTENT||{}).hints||{},hint=t&&H[t.c];
  if(rel&&hint){var h=document.createElement('p');h.className='custom-hint';h.innerHTML='<span>'+esc(hint)+'</span><a href="/hire-me/">Tell me about your idea →</a>';rel.insertAdjacentElement('afterend',h)}
  var row=document.createElement('p');row.className='share-row';
  row.innerHTML=(t?'<button type="button" class="secondary-btn" id="favPage" aria-pressed="'+isFav(t.id)+'"></button> ':'')+'<button type="button" class="secondary-btn" id="sharePage">Share link</button><span class="mini-note" id="shareMsg" role="status" style="margin-left:8px"></span>';
  lede.insertAdjacentElement('afterend',row);
  var fb=$('#favPage');
  if(fb){var paint=function(){var on=isFav(t.id);fb.setAttribute('aria-pressed',String(on));fb.textContent=on?'★ Favorited':'☆ Add to favorites'};paint();fb.addEventListener('click',function(){toggleFav(t.id);paint()})}
  $('#sharePage').addEventListener('click',function(){
    var url=location.origin+location.pathname,msg=$('#shareMsg');
    function ok(m){msg.textContent=m;setTimeout(function(){msg.textContent=''},2000)}
    if(navigator.share){navigator.share({title:document.title,url:url}).catch(function(){})}
    else if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(url).then(function(){ok('Link copied')},function(){ok(url)})}
    else{var ta=document.createElement('textarea');ta.value=url;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');ok('Link copied')}catch(e){ok(url)}ta.remove()}
  });
}

/* Keyboard shortcuts: / search, g then d dashboard, g then h home, t theme */
function initShortcuts(){
  var pending=0;
  document.addEventListener('keydown',function(e){
    if(e.metaKey||e.ctrlKey||e.altKey)return;
    var tag=((document.activeElement||{}).tagName||'').toLowerCase();if(/input|textarea|select/.test(tag)||(document.activeElement&&document.activeElement.isContentEditable))return;
    var k=e.key.toLowerCase();
    if(pending&&Date.now()-pending<1200){pending=0;if(k==='d'){location.href='/dashboard/';return}if(k==='h'){location.href='/';return}}
    if(k==='g'){pending=Date.now();return}
    if(k==='t'){var b=$('#aopTheme');if(b)b.click()}
  });
}

function init(){renderHeader();renderFooter();initSearch();initHome();initShortcuts();
  var here=location.pathname.replace(/^\//,'')+location.search;
  TOOLS.forEach(function(t){if(t.u===here)pushRecent(t.id)});
  renderRelated(here);initToolPage(here);
  API.TOOLS=TOOLS;API.CATS=CATS;API.byId=byId;API.catName=catName;API.store=store;API.card=card;API.row=row;API.wireFavs=wireFavs;API.esc=esc;API.U=U;API.recommend=recommend;API.isFav=isFav;API.toggleFav=toggleFav;API.applyTheme=applyTheme;
  API.favs=function(){return favs};API.recents=function(){return recents};API.history=function(){return history};
  API.setState=function(o){if(o.favs){favs=o.favs;store.set('aop-favs',favs)}if(o.recents){recents=o.recents;store.set('aop-recents',recents)}if(o.history){history=o.history;store.set('aop-history',history)}};
  API.clearHistory=function(){history=[];store.set('aop-history',history)};API.clearRecents=function(){recents=[];store.set('aop-recents',recents)};
  if(CFG.adsenseClient){var ad=document.createElement('script');ad.src='/ads.js';document.head.appendChild(ad)}
  if(API.ready)API.ready();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
