(function(){
  var d=window.AOP_APPS,host=document.getElementById('appGrid');
  if(!d||!host)return;
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  host.innerHTML=d.items.map(function(a){
    return '<article class="app-card">'+(a.img?'<img class="app-img" src="'+esc(a.img)+'" alt="" loading="lazy">':'')+
      '<div class="app-body"><span class="app-tag">'+esc(a.tag||'Paid app')+'</span><h3>'+esc(a.name)+'</h3><p>'+esc(a.desc)+'</p>'+
      (a.points&&a.points.length?'<ul>'+a.points.map(function(p){return '<li>'+esc(p)+'</li>'}).join('')+'</ul>':'')+
      '<div class="app-cta"><a class="btn app-btn" href="'+esc(a.url)+'" target="_blank" rel="noopener">Get the app</a>'+(a.price?'<span class="app-price">'+esc(a.price)+'</span>':'')+'</div></div></article>';
  }).join('');
})();
