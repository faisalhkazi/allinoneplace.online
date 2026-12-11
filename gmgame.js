/* Mini Games: shared helpers (sound, toolbar, swipe, touch pad, fullscreen). Needs gm.js. No external files. */
(function(){'use strict';
var GM=window.GM,GG={};
var $=function(id){return document.getElementById(id)};
GG.$=$;
/* ---- best scores ---- */
GG.best=function(k){var o=GM.get('gm-game-best-v1',{});return o[k]||0};
GG.setBest=function(k,v){var o=GM.get('gm-game-best-v1',{});if(v>(o[k]||0)){o[k]=v;GM.set('gm-game-best-v1',o);return true}return false};
/* ---- sound: tiny Web Audio synth, nothing downloaded ---- */
var actx=null,muted=!!GM.get('gm-muted-v1',false);
GG.muted=function(){return muted};
GG.setMuted=function(m){muted=!!m;GM.set('gm-muted-v1',muted)};
function audio(){
  if(actx===false)return null;
  if(!actx){try{actx=new (window.AudioContext||window.webkitAudioContext)()}catch(e){actx=false;return null}}
  if(actx.state==='suspended'&&actx.resume)actx.resume();
  return actx;
}
['pointerdown','keydown'].forEach(function(ev){document.addEventListener(ev,function(){if(!muted)audio()},{once:true,passive:true})});
GG.tone=function(f,d,type,vol,slideTo,delay){
  if(muted)return;var a=audio();if(!a)return;
  var t=a.currentTime+(delay||0),o=a.createOscillator(),g=a.createGain();
  o.type=type||'square';o.frequency.setValueAtTime(f,t);if(slideTo)o.frequency.exponentialRampToValueAtTime(slideTo,t+d);
  g.gain.setValueAtTime(vol==null?0.05:vol,t);g.gain.exponentialRampToValueAtTime(0.0001,t+d);
  o.connect(g);g.connect(a.destination);o.start(t);o.stop(t+d+0.02);
};
GG.sfx=function(n){
  switch(n){
    case 'eat':GG.tone(520,0.07,'square',0.05);GG.tone(780,0.09,'square',0.05,null,0.06);break;
    case 'jump':GG.tone(300,0.16,'square',0.04,720);break;
    case 'merge':GG.tone(440,0.08,'triangle',0.07);GG.tone(660,0.1,'triangle',0.07,null,0.07);break;
    case 'move':GG.tone(200,0.04,'triangle',0.04);break;
    case 'hit':GG.tone(220,0.3,'sawtooth',0.06,60);break;
    case 'over':GG.tone(392,0.14,'square',0.05);GG.tone(330,0.14,'square',0.05,null,0.14);GG.tone(262,0.3,'square',0.05,null,0.28);break;
    case 'win':GG.tone(523,0.1,'square',0.05);GG.tone(659,0.1,'square',0.05,null,0.1);GG.tone(784,0.2,'square',0.05,null,0.2);break;
    case 'coin':GG.tone(988,0.06,'square',0.04);GG.tone(1319,0.12,'square',0.04,null,0.06);break;
  }
};
/* ---- canvas with crisp scaling ---- */
GG.canvas=function(cv,W,H){
  var d=Math.min(2,window.devicePixelRatio||1);
  cv.width=Math.round(W*d);cv.height=Math.round(H*d);cv.style.maxWidth=W+'px';
  cv.setAttribute('tabindex','0');
  var x=cv.getContext('2d');x.setTransform(d,0,0,d,0,0);return x;
};
/* ---- toolbar: Start, Pause, Restart, Sound, Fullscreen ---- */
GG.bar=function(host,o){
  host=typeof host==='string'?$(host):host;host.className='gm-gbar';
  host.innerHTML='<button type="button" class="tt-btn pri" data-a="start">Start</button><button type="button" class="tt-btn" data-a="pause" aria-pressed="false">Pause</button><button type="button" class="tt-btn" data-a="restart">Restart</button><button type="button" class="tt-btn" data-a="mute" aria-pressed="false"></button><button type="button" class="tt-btn" data-a="fs">Fullscreen</button>';
  var b={};host.querySelectorAll('button').forEach(function(x){b[x.getAttribute('data-a')]=x});
  function lab(){b.mute.textContent='Sound: '+(muted?'off':'on');b.mute.setAttribute('aria-pressed',String(muted))}
  lab();
  var stage=o.stage&&(typeof o.stage==='string'?$(o.stage):o.stage);
  var fsOk=stage&&(stage.requestFullscreen||stage.webkitRequestFullscreen);
  if(!fsOk)b.fs.style.display='none';
  b.start.addEventListener('click',function(){o.onStart&&o.onStart()});
  b.pause.addEventListener('click',function(){o.onPause&&o.onPause()});
  b.restart.addEventListener('click',function(){o.onRestart&&o.onRestart()});
  b.mute.addEventListener('click',function(){GG.setMuted(!muted);lab();if(!muted)GG.sfx('eat')});
  b.fs.addEventListener('click',function(){
    var fe=document.fullscreenElement||document.webkitFullscreenElement;
    if(fe){(document.exitFullscreen||document.webkitExitFullscreen).call(document)}else{(stage.requestFullscreen||stage.webkitRequestFullscreen).call(stage)}
  });
  return {setState:function(s){
    b.start.style.display=(s==='idle'||s==='over')?'':'none';b.start.textContent=s==='over'?'Play again':'Start';
    b.pause.disabled=!(s==='run'||s==='pause');b.pause.textContent=s==='pause'?'Resume':'Pause';b.pause.setAttribute('aria-pressed',String(s==='pause'));
  }};
};
/* ---- keyboard: handler(action,isDown). Keys act while the game runs or the canvas has focus. ---- */
GG.keys=function(map,handler,cv,running){
  function on(e,down){
    if(e.ctrlKey||e.metaKey||e.altKey)return;
    var a=map[e.code];if(!a)return;
    var tag=(e.target&&e.target.tagName)||'';if(/INPUT|SELECT|TEXTAREA|BUTTON/.test(tag)&&e.code!=='Space')return;
    if(!(running()||document.activeElement===cv))return;
    if(/INPUT|SELECT|TEXTAREA/.test(tag))return;
    e.preventDefault();if(down&&e.repeat&&a!=='hold')return;handler(a,down);
  }
  document.addEventListener('keydown',function(e){on(e,true)});
  document.addEventListener('keyup',function(e){on(e,false)});
};
/* ---- swipe (pointer events, works with touch, pen and mouse drag) ---- */
GG.swipe=function(el,cb,min,tap){
  var id=null,sx=0,sy=0,fired=false;min=min||26;
  el.style.touchAction='none';
  el.addEventListener('pointerdown',function(e){id=e.pointerId;sx=e.clientX;sy=e.clientY;fired=false});
  el.addEventListener('pointermove',function(e){
    if(e.pointerId!==id||fired)return;var dx=e.clientX-sx,dy=e.clientY-sy;
    if(Math.max(Math.abs(dx),Math.abs(dy))>=min){fired=true;cb(Math.abs(dx)>Math.abs(dy)?(dx>0?'right':'left'):(dy>0?'down':'up'))}
  });
  function end(e){if(e.pointerId===id){if(!fired&&tap&&Math.abs(e.clientX-sx)+Math.abs(e.clientY-sy)<10)tap();id=null}}
  el.addEventListener('pointerup',end);el.addEventListener('pointercancel',function(){id=null});
};
/* ---- on-screen touch pad: [{t:'Jump',k:'jump',hold:false}] -> fn(key,isDown). Shown on touch screens. ---- */
GG.pad=function(host,btns,fn){
  host=typeof host==='string'?$(host):host;host.className='gm-tpad';
  host.innerHTML=btns.map(function(b){return '<button type="button" class="gm-pb" data-k="'+b.k+'" aria-label="'+b.l+'">'+b.t+'</button>'}).join('');
  host.querySelectorAll('.gm-pb').forEach(function(el){
    var k=el.getAttribute('data-k');
    el.addEventListener('pointerdown',function(e){e.preventDefault();el.classList.add('on');try{el.setPointerCapture(e.pointerId)}catch(x){}fn(k,true)});
    function up(e){if(el.classList.contains('on')){el.classList.remove('on');fn(k,false)}}
    el.addEventListener('pointerup',up);el.addEventListener('pointercancel',up);el.addEventListener('lostpointercapture',up);
    el.addEventListener('contextmenu',function(e){e.preventDefault()});
  });
};
/* ---- auto pause when the tab or window loses focus ---- */
GG.autoPause=function(fn){
  document.addEventListener('visibilitychange',function(){if(document.hidden)fn()});
  window.addEventListener('blur',fn);
};
/* ---- overlay text on a canvas ---- */
GG.msg=function(x,W,H,title,sub){
  x.fillStyle='rgba(8,14,28,.72)';x.fillRect(0,0,W,H);x.textAlign='center';x.textBaseline='middle';
  x.fillStyle='#fff';x.font='700 '+Math.round(Math.min(W,H)/10)+'px system-ui,sans-serif';x.fillText(title,W/2,H/2-Math.round(H/16));
  if(sub){x.fillStyle='rgba(255,255,255,.82)';x.font='500 '+Math.round(Math.min(W,H)/24)+'px system-ui,sans-serif';x.fillText(sub,W/2,H/2+Math.round(H/14))}
};
GG.rr=function(x,px,py,w,h,r){x.beginPath();x.moveTo(px+r,py);x.arcTo(px+w,py,px+w,py+h,r);x.arcTo(px+w,py+h,px,py+h,r);x.arcTo(px,py+h,px,py,r);x.arcTo(px,py,px+w,py,r);x.closePath()};
GG.rnd=function(a,b){return a+Math.random()*(b-a)};
window.GG=GG;
})();
