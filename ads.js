/* Consent-gated Google AdSense loader. Loaded by ds.js only when AOP_CONFIG.adsenseClient is a valid publisher ID.
   Nothing from Google is requested until the visitor accepts. Declining (or ignoring the banner) loads no ad code. */
(function(){
var CFG=window.AOP_CONFIG||{},client=String(CFG.adsenseClient||'').trim();
if(!/^ca-pub-\d{10,}$/.test(client)||(document.body&&document.body.hasAttribute('data-no-ads')))return;
var KEY='aop-consent';
function get(){try{return localStorage.getItem(KEY)}catch(e){return null}}
function set(v){try{localStorage.setItem(KEY,v)}catch(e){}}
function banner(){
  var old=document.getElementById('aop-consent');if(old)old.remove();
  var d=document.createElement('div');d.id='aop-consent';d.setAttribute('role','dialog');d.setAttribute('aria-label','Advertising choices');
  d.innerHTML='<p>We show ads from Google to keep the tools free. They use cookies to show and measure ads. Your tool inputs are never shared. See our <a href="/privacy-policy.html">Privacy Policy</a>.</p><div><button type="button" class="btn btn-secondary" data-v="denied">Decline</button><button type="button" class="btn btn-primary" data-v="granted">Accept ads</button></div>';
  d.addEventListener('click',function(e){var b=e.target.closest('button[data-v]');if(!b)return;set(b.getAttribute('data-v'));d.remove();if(b.getAttribute('data-v')==='granted')enable();else if(window.__aopAdsOn)location.reload()});
  document.body.appendChild(d);var f=d.querySelector('.btn-primary');if(f&&get()===null)f.focus({preventScroll:true});
}
function enable(){
  if(window.__aopAdsOn)return;window.__aopAdsOn=true;
  var s=document.createElement('script');s.async=true;s.crossOrigin='anonymous';s.src='https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client='+encodeURIComponent(client);
  s.onload=function(){
    var slots=CFG.adSlots||{};
    [].forEach.call(document.querySelectorAll('.ad-slot[data-ad]'),function(el){
      var id=String(slots[el.getAttribute('data-ad')]||'').trim();if(!/^\d+$/.test(id))return;
      el.innerHTML='<ins class="adsbygoogle" style="display:block" data-ad-client="'+client+'" data-ad-slot="'+id+'" data-ad-format="auto" data-full-width-responsive="true"></ins>';
      el.classList.add('live');try{(window.adsbygoogle=window.adsbygoogle||[]).push({})}catch(e){}
    });
  };
  document.head.appendChild(s);
}
function init(){
  var link=document.getElementById('adChoices');if(link){link.hidden=false;link.addEventListener('click',function(e){e.preventDefault();banner()})}
  var c=get();if(c==='granted')enable();else if(c===null)banner();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
