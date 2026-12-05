/* Renders the YouTube feature band ([data-watch="home"]) and the video grid ([data-watch="grid"]). */
(function(){
  var V=window.AOP_VIDEOS;if(!V)return;
  function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  function url(id){return 'https://www.youtube.com/watch?v='+encodeURIComponent(id)}
  function img(id){return 'https://i.ytimg.com/vi/'+encodeURIComponent(id)+'/hqdefault.jpg'}
  var PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>';
  function thumb(v,cls){return '<a class="yt-thumb '+(cls||'')+'" href="'+url(v.id)+'" target="_blank" rel="noopener" aria-label="Watch on YouTube: '+esc(v.title)+'"><img src="'+img(v.id)+'" alt="" loading="lazy"><span class="yt-play">'+PLAY+'</span></a>'}
  var home=document.querySelector('[data-watch="home"]');
  if(home){
    var f=V.items[0],more=V.items.slice(1,4);
    home.innerHTML='<div class="wrap"><div class="yt-band">'+
      '<div class="yt-feature">'+thumb(f,'big')+'<p class="yt-cap">'+esc(f.title)+'</p></div>'+
      '<div class="yt-copy"><p class="yt-eyebrow"><span class="yt-dot"></span>Islamic reminders on YouTube</p>'+
      '<h2 id="watchH">Take a moment for your heart.</h2>'+
      '<p>Short Hadith and dua reminders from <strong>'+esc(V.name)+'</strong>. Watch one, then subscribe so you never miss the next.</p>'+
      '<div class="yt-actions"><a class="btn yt-btn" href="'+esc(V.channel)+'" target="_blank" rel="noopener">'+PLAY+' Subscribe on YouTube</a><a class="yt-more" href="/videos.html">See all videos &rarr;</a></div>'+
      '<div class="yt-row">'+more.map(function(v){return thumb(v)}).join('')+'</div></div></div></div>';
    home.hidden=false;
  }
  var grid=document.querySelector('[data-watch="grid"]');
  if(grid){
    grid.innerHTML=V.items.map(function(v){return '<article class="yt-card">'+thumb(v)+'<h3><a href="'+url(v.id)+'" target="_blank" rel="noopener">'+esc(v.title)+'</a></h3></article>'}).join('');
  }
  var feat=document.querySelector('[data-watch="featured"]');
  if(feat){var f2=V.items[0];feat.innerHTML=thumb(f2,'big')+'<p class="yt-cap">'+esc(f2.title)+'</p>'}
  document.querySelectorAll('[data-yt-channel]').forEach(function(a){a.href=V.channel});
})();
