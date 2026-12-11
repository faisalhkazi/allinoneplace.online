/* Gaming Utility & Skill Lab: small shared helpers. No dependencies. */
(function(){'use strict';
var GM={};
GM.$=function(id){return document.getElementById(id)};
GM.esc=function(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})};
GM.get=function(k,d){try{var v=localStorage.getItem(k);return v===null?d:JSON.parse(v)}catch(e){return d}};
GM.set=function(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
/* number -> short string without trailing zeros */
GM.fmt=function(n,d){if(!isFinite(n))return '-';var s=n.toFixed(d==null?3:d);return s.indexOf('.')>=0?s.replace(/0+$/,'').replace(/\.$/,''):s};
GM.copy=function(text,btn){
  function done(ok){if(!btn)return;var o=btn.getAttribute('data-label')||btn.textContent;btn.setAttribute('data-label',o);btn.textContent=ok?'Copied':'Press Ctrl+C';setTimeout(function(){btn.textContent=o},1400)}
  function fallback(){var t=document.createElement('textarea');t.value=text;t.setAttribute('readonly','');t.style.cssText='position:fixed;top:0;left:0;opacity:0';document.body.appendChild(t);t.select();var ok=false;try{ok=document.execCommand('copy')}catch(e){}document.body.removeChild(t);done(ok)}
  if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(text).then(function(){done(true)},fallback)}else fallback();
};
/* query string helpers (clean URLs, no history entries) */
GM.query=function(){var o={};try{new URLSearchParams(location.search).forEach(function(v,k){o[k]=v})}catch(e){}return o};
GM.setQuery=function(o){try{var p=new URLSearchParams();Object.keys(o).forEach(function(k){if(o[k]!==''&&o[k]!=null)p.set(k,o[k])});var q=p.toString();history.replaceState(null,'',location.pathname+(q?'?'+q:''))}catch(e){}};
window.GM=GM;
})();
