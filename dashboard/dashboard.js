(function(){
'use strict';
function start(){
  var A=window.AOP,$=function(s){return document.querySelector(s)};
  function cards(el,list,opts){el.innerHTML=list.map(function(t){return A.card(t,opts)}).join('');A.wireFavs(el)}
  function ago(t){var s=Math.max(0,(Date.now()-t)/1000);if(s<60)return 'just now';if(s<3600)return Math.floor(s/60)+' min ago';if(s<86400)return Math.floor(s/3600)+' h ago';if(s<172800)return 'yesterday';return new Date(t).toLocaleDateString()}
  function render(){
    var f=A.favs().map(function(i){return A.byId[i]}).filter(Boolean);
    cards($('#favGrid'),f);$('#favEmpty').hidden=f.length>0;
    var r=A.recents().map(function(i){return A.byId[i]}).filter(Boolean);
    cards($('#recGrid'),r);$('#recEmpty').hidden=r.length>0;$('#clearRecents').hidden=!r.length;
    var s=A.recommend(4),personal=s.length>0;
    if(!personal)s=A.TOOLS.filter(function(t){return t.pop&&!A.isFav(t.id)}).slice(0,4);
    $('#sugNote').textContent=personal?'Based on the tools you favorite and use.':'Popular tools to get you started. Favorite a few and this list will adapt to you.';
    cards($('#sugGrid'),s);
    var h=A.history().filter(function(x){return A.byId[x.id]});
    $('#hisList').innerHTML=h.map(function(x){var t=A.byId[x.id];return '<li style="display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-bottom:1px solid var(--line)"><a href="'+A.esc(A.U(t.u))+'" data-id="'+t.id+'" style="font-weight:500">'+A.esc(t.n)+'</a><span style="color:var(--text-3);font-size:14px;white-space:nowrap">'+ago(x.t)+'</span></li>'}).join('');
    $('#hisEmpty').hidden=h.length>0;$('#clearHistory').hidden=!h.length;
    var cur=A.store.get('aop-theme',null)||'system';
    [].forEach.call(document.querySelectorAll('#themeRow button'),function(b){b.classList.toggle('active',b.getAttribute('data-t')===cur)});
  }
  A.onChange=render;
  $('#clearRecents').onclick=function(){A.clearRecents();render()};
  $('#clearHistory').onclick=function(){A.clearHistory();render()};
  $('#themeRow').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var t=b.getAttribute('data-t');
    if(t==='system'){try{localStorage.removeItem('aop-theme')}catch(x){}A.applyTheme(null)}else{A.store.set('aop-theme',t);A.applyTheme(t)}
    var tb=document.getElementById('aopTheme');render()});
  $('#export').onclick=function(){
    var data={app:'allinoneplace',version:1,exported:new Date().toISOString(),theme:A.store.get('aop-theme',null),favs:A.favs(),recents:A.recents(),history:A.history()};
    var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}));a.download='allinoneplace-data.json';document.body.appendChild(a);a.click();a.remove();
    $('#dataMsg').textContent='Exported.';
  };
  $('#import').addEventListener('change',function(e){
    var file=e.target.files[0],msg=$('#dataMsg');if(!file)return;
    if(file.size>200000){msg.textContent='That file is too large to be a valid export.';return}
    var rd=new FileReader();rd.onload=function(){
      var d;try{d=JSON.parse(rd.result)}catch(x){msg.textContent='That file is not valid JSON.';return}
      if(!d||d.app!=='allinoneplace'||d.version!==1){msg.textContent='This is not an All in One Place export.';return}
      var ids=function(a){return Array.isArray(a)?a.filter(function(i){return typeof i==='string'&&A.byId[i]}).filter(function(v,i,s){return s.indexOf(v)===i}):[]};
      var hist=Array.isArray(d.history)?d.history.filter(function(x){return x&&typeof x.id==='string'&&A.byId[x.id]&&typeof x.t==='number'&&isFinite(x.t)}).slice(0,60).map(function(x){return{id:x.id,t:x.t}}):[];
      A.setState({favs:ids(d.favs).slice(0,200),recents:ids(d.recents).slice(0,8),history:hist});
      if(d.theme==='light'||d.theme==='dark'){A.store.set('aop-theme',d.theme);A.applyTheme(d.theme)}
      msg.textContent='Imported '+ids(d.favs).length+' favorites and '+hist.length+' history items.';render();
    };rd.readAsText(file);e.target.value='';
  });
  render();
}
if(window.AOP&&window.AOP.TOOLS)start();else{window.AOP=window.AOP||{};window.AOP.ready=start}
})();
