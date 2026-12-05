/* Enquiry form. Delivery is real or not offered: it never shows success unless the endpoint accepted the message.
   Needs window.AOP_CONTENT.contact (site-content.js). */
(function(){
var C=(window.AOP_CONTENT||{}).contact||{},TYPES=((window.AOP_CONTENT||{}).services||[]).map(function(s){return s.t}).concat(['Something else']);
var T0=Date.now();
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function mode(){return C.formEndpoint?'endpoint':(C.email?'mailto':'off')}
function formHTML(id){
  var o=TYPES.map(function(t){return '<option>'+esc(t)+'</option>'}).join('');
  return '<form class="enq" novalidate>'+
  '<div class="enq-row"><div class="field"><label for="'+id+'n">Your name</label><input id="'+id+'n" name="name" autocomplete="name" maxlength="100" required></div>'+
  '<div class="field"><label for="'+id+'e">Email</label><input id="'+id+'e" name="email" type="email" autocomplete="email" maxlength="160" required></div></div>'+
  '<div class="field"><label for="'+id+'t">Project type</label><select id="'+id+'t" name="type" required><option value="">Choose one…</option>'+o+'</select></div>'+
  '<div class="field"><label for="'+id+'d">Tell me about your project</label><textarea id="'+id+'d" name="description" rows="5" maxlength="3000" required placeholder="What are you trying to achieve? Who will use it?"></textarea></div>'+
  '<div class="enq-row"><div class="field"><label for="'+id+'b">Estimated budget <span class="opt">(optional)</span></label><input id="'+id+'b" name="budget" maxlength="80" placeholder="e.g. a rough range"></div>'+
  '<div class="field"><label for="'+id+'m">Expected timeline <span class="opt">(optional)</span></label><input id="'+id+'m" name="timeline" maxlength="80" placeholder="e.g. within two months"></div></div>'+
  '<div class="enq-hp" aria-hidden="true"><label>Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label></div>'+
  (C.turnstileSiteKey?'<div class="cf-turnstile" data-sitekey="'+esc(C.turnstileSiteKey)+'"></div>':'')+
  '<label class="enq-consent"><input type="checkbox" name="consent" required> I agree that my details are used to reply to this enquiry. See the <a href="/privacy-policy.html">Privacy Policy</a>.</label>'+
  '<p class="enq-msg" role="status" aria-live="polite"></p>'+
  '<button class="btn btn-primary" type="submit">'+(mode()==='mailto'?'Open email draft':'Send enquiry')+'</button>'+
  (mode()==='mailto'?'<p class="enq-note">This opens your email app with the message filled in. Nothing is sent from this site.</p>':'')+
  (mode()==='off'?'<p class="enq-note">The enquiry form is not switched on yet, so it cannot send messages. Please check back soon.</p>':'')+
  '</form>';
}
function wire(root){
  var f=root.querySelector('form');if(!f)return;var msg=f.querySelector('.enq-msg'),btn=f.querySelector('button[type=submit]');
  if(mode()==='off')btn.disabled=true;
  if(C.turnstileSiteKey&&!document.querySelector('script[data-ts]')){var s=document.createElement('script');s.src='https://challenges.cloudflare.com/turnstile/v0/api.js';s.async=true;s.setAttribute('data-ts','1');document.head.appendChild(s)}
  function say(t,bad){msg.textContent=t;msg.className='enq-msg'+(bad?' bad':' good')}
  f.addEventListener('submit',function(e){
    e.preventDefault();if(mode()==='off')return;
    var d={};['name','email','type','description','budget','timeline','website'].forEach(function(k){d[k]=(f.elements[k].value||'').trim()});
    if(d.website){return}                                    // honeypot filled: silently drop
    if(!d.name||d.name.length<2)return say('Please enter your name.',1);
    if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(d.email))return say('Please enter a valid email address.',1);
    if(!d.type)return say('Please choose a project type.',1);
    if(d.description.length<20)return say('Please describe your project in at least a sentence or two (20+ characters).',1);
    if(!f.elements.consent.checked)return say('Please tick the box to agree to the privacy note.',1);
    if(Date.now()-T0<3000)return say('That was very quick. Please check your details and try again.',1);
    var last=0;try{last=+localStorage.getItem('aop-enq-last')||0}catch(x){}
    if(Date.now()-last<30000)return say('Please wait a moment before sending another message.',1);
    if(mode()==='mailto'){
      var body='Name: '+d.name+'\nEmail: '+d.email+'\nProject type: '+d.type+'\nBudget: '+(d.budget||'-')+'\nTimeline: '+(d.timeline||'-')+'\n\n'+d.description;
      location.href='mailto:'+C.email+'?subject='+encodeURIComponent('Project enquiry: '+d.type)+'&body='+encodeURIComponent(body);
      return say('Your email app should open with the message ready. If it does not, write to '+C.email+'.');
    }
    btn.disabled=true;var old=btn.textContent;btn.textContent='Sending…';say('');
    var payload={name:d.name,email:d.email,type:d.type,description:d.description,budget:d.budget,timeline:d.timeline,page:location.pathname,'cf-turnstile-response':(f.elements['cf-turnstile-response']||{}).value||''};
    fetch(C.formEndpoint,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(payload)})
    .then(function(r){if(!r.ok)throw new Error('http '+r.status);try{localStorage.setItem('aop-enq-last',String(Date.now()))}catch(x){}f.reset();say('Thank you. Your enquiry was received.')})
    .catch(function(){say('Sorry, your message could not be sent.'+(C.email?' Please email '+C.email+' instead.':' Please try again later.'),1)})
    .then(function(){btn.disabled=false;btn.textContent=old});
  });
}

function renderContent(){
  var K=window.AOP_CONTENT||{};
  function put(sel,fn){[].forEach.call(document.querySelectorAll(sel),function(el){el.innerHTML=fn(el)})}
  put('[data-services]',function(el){var n=+el.getAttribute('data-services')||99;return (K.services||[]).slice(0,n).map(function(x){return '<div class="card svc"><h3>'+esc(x.t)+'</h3><p>'+esc(x.d)+'</p></div>'}).join('')});
  put('[data-service-list]',function(){return (K.services||[]).map(function(x){return '<li>'+esc(x.t)+'</li>'}).join('')});
  put('[data-problems]',function(){return (K.problems||[]).map(function(x){return '<div class="card"><h3>'+esc(x.t)+'</h3><p>'+esc(x.d)+'</p></div>'}).join('')});
  put('[data-skills]',function(){return (K.skills||[]).map(function(x){return '<li>'+esc(x)+'</li>'}).join('')});
  put('[data-projects]',function(){return (K.projects||[]).map(function(x){return '<a class="card proj" href="'+esc(x.u)+'"><span class="eyebrow">'+esc(x.tag)+'</span><h3>'+esc(x.t)+'</h3><p>'+esc(x.d)+'</p><span class="link-more">View →</span></a>'}).join('')});
  put('[data-process]',function(){return (K.process||[]).map(function(x,i){return '<li><span class="step-n">'+(i+1)+'</span><div><h3>'+esc(x.t)+'</h3><p>'+esc(x.d)+'</p></div></li>'}).join('')});
  put('[data-faq]',function(){return (K.faq||[]).map(function(q){return '<details><summary>'+esc(q[0])+'</summary><p>'+esc(q[1])+'</p></details>'}).join('')});
  put('[data-founder-meta]',function(){var f=K.founder||{};return (f.name?'<strong>'+esc(f.name)+'</strong>':'')+(f.role?'<span>'+esc(f.role)+'</span>':'')});
  put('[data-founder-photo]',function(){var f=K.founder||{};return f.photo?'<img src="/'+esc(String(f.photo).replace(/^\//,''))+'" alt="'+esc(f.name||'Founder')+'" width="120" height="120" loading="lazy">':'<span class="mono-av" aria-hidden="true">'+esc((f.name||'A').charAt(0).toUpperCase())+'</span>'});
}
function mount(){
  renderContent();
  var rv=document.querySelectorAll('.reveal');if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});[].forEach.call(rv,function(el){io.observe(el)})}else[].forEach.call(rv,function(el){el.classList.add('in')});
  [].forEach.call(document.querySelectorAll('[data-enquiry]'),function(el,i){el.innerHTML=formHTML('enq'+i);wire(el)});
  var dlg=null;
  function open(e){
    if(e)e.preventDefault();
    if(!window.HTMLDialogElement){location.href='/hire-me/#enquire';return}
    if(!dlg){dlg=document.createElement('dialog');dlg.className='enq-dialog';dlg.setAttribute('aria-labelledby','enqTitle');
      dlg.innerHTML='<div class="enq-head"><h2 id="enqTitle">Let’s discuss your project</h2><button type="button" class="enq-x" aria-label="Close">×</button></div><div data-modal-form>'+formHTML('enqm')+'</div>';
      document.body.appendChild(dlg);wire(dlg);dlg.querySelector('.enq-x').onclick=function(){dlg.close()};
      dlg.addEventListener('click',function(ev){if(ev.target===dlg)dlg.close()})}
    dlg.showModal();
  }
  [].forEach.call(document.querySelectorAll('[data-open-enquiry]'),function(b){b.addEventListener('click',open)});
  var c=document.querySelectorAll('[data-contact-line]');[].forEach.call(c,function(el){
    var h=[];if(C.email)h.push('<a href="mailto:'+esc(C.email)+'">'+esc(C.email)+'</a>');
    if(/^\d{6,15}$/.test(C.whatsapp||''))h.push('<a href="https://wa.me/'+C.whatsapp+'" rel="noopener">WhatsApp</a>');
    if(C.responseTime)h.push('Usually replies '+esc(C.responseTime));
    if(h.length)el.innerHTML=h.join(' · ');else el.hidden=true});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mount);else mount();
})();
