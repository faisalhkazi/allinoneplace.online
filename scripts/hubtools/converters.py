from tool_specs import SPECS

# ------------------------------------------------------------ Number to words
SPECS.append(dict(
    slug='number-to-words-converter', cat='converters', name='Number to Words Converter (Indian System)',
    title='Number to Words Converter: Lakhs & Crores, Cheque Format',
    h1='Number to Words Converter (Indian System)',
    desc='Convert numbers to words in the Indian system (lakhs and crores) or the international system (millions and billions), with a cheque-writing format that adds Rupees and Only.',
    lede='Type a number and get it written in words. Use the Indian system for lakhs and crores, or the international system for millions and billions, and switch on cheque format for rupee amounts.',
    ui=r'''<div class="field"><label for="num">Number</label><input id="num" type="text" inputmode="decimal" autocomplete="off" value="150000" placeholder="e.g. 1,50,000 or 12345.67"></div>
<div class="field-row">
<div class="field"><label for="sys">Number system</label><select id="sys"><option value="in">Indian (lakh, crore)</option><option value="intl">International (million, billion)</option></select></div>
<div class="field"><label for="cur">Cheque / currency format</label><select id="cur"><option value="none">Plain words</option><option value="inr">Cheque: Rupees ... Only</option><option value="usd">Cheque: Dollars ... Only</option></select></div>
</div>
<div class="field"><label for="cs">Letter case</label><select id="cs"><option value="title">Title Case</option><option value="upper">UPPER CASE</option><option value="lower">lower case</option></select></div>
<div class="result"><div id="out" aria-live="polite"></div><div class="err" id="err" role="alert"></div></div>
<div class="action-row"><button type="button" class="primary-btn" id="cp">Copy words</button></div>''',
    js=r'''
const ONES=['','One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten','Eleven','Twelve','Thirteen','Fourteen','Fifteen','Sixteen','Seventeen','Eighteen','Nineteen'];
const TENS=['','','Twenty','Thirty','Forty','Fifty','Sixty','Seventy','Eighty','Ninety'];
const two=n=>n<20?ONES[n]:TENS[Math.floor(n/10)]+(n%10?' '+ONES[n%10]:'');
const three=n=>{const h=Math.floor(n/100),r=n%100;return (h?ONES[h]+' Hundred'+(r?' ':''):'')+(r?two(r):'')};
function indian(n){ /* n is a BigInt */
  if(n===0n)return 'Zero';
  const p=[],cr=n/10000000n,rem=n%10000000n,lk=Number(rem/100000n),th=Number((rem/1000n)%100n),h=Number(rem%1000n);
  if(cr>0n)p.push(indian(cr)+' Crore');
  if(lk)p.push(two(lk)+' Lakh');if(th)p.push(two(th)+' Thousand');if(h)p.push(three(h));
  return p.join(' ');
}
function intl(n){
  if(n===0n)return 'Zero';
  const S=['','Thousand','Million','Billion','Trillion','Quadrillion'],p=[];let i=0;
  while(n>0n){const g=Number(n%1000n);if(g)p.unshift(three(g)+(S[i]?' '+S[i]:''));n/=1000n;i++}
  return p.join(' ');
}
const grp=(s,sys)=>sys==='in'?(s.length>3?s.slice(0,-3).replace(/\B(?=(\d{2})+(?!\d))/g,',')+','+s.slice(-3):s):s.replace(/\B(?=(\d{3})+(?!\d))/g,',');
const CUR={inr:['Rupees','Paise'],usd:['Dollars','Cents']};
function styleCase(s){const c=$('cs').value;return c==='upper'?s.toUpperCase():c==='lower'?s.toLowerCase():s}
function convert(){
  const err=$('err'),out=$('out');err.textContent='';out.innerHTML='';
  let raw=$('num').value.replace(/[,\s₹$]/g,'');
  if(raw===''){err.textContent='Enter a number.';return}
  const m=/^(-?)(\d+)(?:\.(\d+))?$/.exec(raw);
  if(!m){err.textContent='Use digits only, with an optional decimal point. Commas are fine.';return}
  const neg=m[1]==='-',ip=m[2].replace(/^0+(?=\d)/,''),fr=m[3]||'';
  if(ip.length>15){err.textContent='This tool supports numbers up to 15 digits.';return}
  const sys=$('sys').value,cur=$('cur').value,f=sys==='in'?indian:intl;
  let whole=BigInt(ip),text,sub='';
  if(cur==='none'){
    text=f(whole);
    if(fr)text+=' Point '+[...fr].map(d=>d==='0'?'Zero':ONES[+d]).join(' ');
  }else{
    let cents=fr?parseInt((fr+'00').slice(0,2),10):0;
    if(fr.length>2&&+fr[2]>=5){cents++;if(cents===100){cents=0;whole+=1n}}
    text=CUR[cur][0]+' '+f(whole)+(cents?' and '+two(cents)+' '+CUR[cur][1]:'')+' Only';
    sub=cents?'':'';
  }
  if(neg&&(whole>0n||fr))text='Minus '+text;
  text=styleCase(text);
  out.innerHTML='<div class="result-row primary" style="display:block"><span class="value" id="words" style="font-size:clamp(20px,3.4vw,28px);line-height:1.35;word-break:break-word">'+esc(text)+'</span></div>'+
   '<div class="stat-grid"><div class="stat"><b>'+(neg?'-':'')+grp(ip,'in')+(fr?'.'+esc(fr):'')+'</b><span>Indian grouping</span></div><div class="stat"><b>'+(neg?'-':'')+grp(ip,'intl')+(fr?'.'+esc(fr):'')+'</b><span>International grouping</span></div></div>';
}
['num','sys','cur','cs'].forEach(i=>$(i).addEventListener('input',convert));
$('cp').addEventListener('click',()=>{const w=$('words');if(w)copyText(w.textContent,$('cp'))});
convert();
''',
    about='''<p>The Indian numbering system groups digits as 3, then 2, then 2: 1,50,000 is one lakh fifty thousand, and 1,00,00,000 is one crore. The international system groups every three digits: 1,500,000 is one million five hundred thousand. Pick the system you need and the words update as you type.</p>
<p>Turn on <strong>cheque format</strong> to write an amount the way it is written on a cheque or invoice: the currency first, an &ldquo;and&rdquo; before the paise, and the word Only at the end, for example &ldquo;Rupees One Lakh Fifty Thousand Only&rdquo;. Amounts with more than two decimal places are rounded to the nearest paisa. Always read the words back against the figures before you sign or send a document.</p>''',
    faq=[('How do I write 1,50,000 in words?', 'One Lakh Fifty Thousand. In cheque format it is Rupees One Lakh Fifty Thousand Only.'),
         ('What is the difference between a lakh and a million?', 'One lakh is 1,00,000 (a hundred thousand) and one crore is 1,00,00,000 (ten million). One million is 10 lakh.'),
         ('How are paise written?', 'In cheque format paise are added after &ldquo;and&rdquo;, for example 1,234.50 becomes Rupees One Thousand Two Hundred Thirty Four and Fifty Paise Only.'),
         ('How large a number can I convert?', 'Up to 15 digits, which is far beyond any cheque amount.'),
         ('Is my number sent anywhere?', 'No. The conversion runs in your browser.')]))

# ------------------------------------------------------------ CGPA to percentage
SPECS.append(dict(
    slug='cgpa-to-percentage-converter', cat='converters', name='CGPA to Percentage Converter',
    title='CGPA to Percentage Converter: CBSE, VTU, Mumbai University, Anna, SPPU',
    h1='CGPA to Percentage Converter',
    desc='Convert CGPA to percentage and percentage to CGPA with presets for CBSE, VTU, Mumbai University, Anna University and SPPU, or use your own multiplier. Free and private.',
    lede='Convert your CGPA on a 10-point scale to a percentage, or work backwards from a percentage. Choose your board or university, or enter your own formula.',
    ui=r'''<div class="toggle-row" id="mode" role="group" aria-label="Direction"><button type="button" data-m="c2p" class="active" aria-pressed="true">CGPA to percentage</button><button type="button" data-m="p2c" aria-pressed="false">Percentage to CGPA</button></div>
<div class="field-row">
<div class="field"><label for="uni">Board or university</label><select id="uni"><option value="cbse">CBSE (CGPA &times; 9.5)</option><option value="vtu">VTU ((CGPA &minus; 0.75) &times; 10)</option><option value="mu">Mumbai University, engineering (CGPA &times; 7.1 + 11)</option><option value="anna">Anna University (CGPA &times; 10)</option><option value="sppu">SPPU ((CGPA &minus; 0.75) &times; 10)</option><option value="custom">Custom formula</option></select></div>
<div class="field"><label for="val" id="vall">Your CGPA (out of 10)</label><input id="val" type="number" min="0" step="any" value="8.2" inputmode="decimal"></div>
</div>
<div id="cust" hidden class="field-row">
<div class="field"><label for="mul">Multiplier (a)</label><input id="mul" type="number" step="any" value="9.5" inputmode="decimal"></div>
<div class="field"><label for="off">Add or subtract (b)</label><input id="off" type="number" step="any" value="0" inputmode="decimal"></div>
</div>
<div class="result"><div id="out" aria-live="polite"></div><div class="err" id="err" role="alert"></div></div>''',
    js=r'''
const F={cbse:[9.5,0,'Percentage = CGPA × 9.5'],vtu:[10,-7.5,'Percentage = (CGPA − 0.75) × 10'],mu:[7.1,11,'Percentage = 7.1 × CGPA + 11'],anna:[10,0,'Percentage = CGPA × 10'],sppu:[10,-7.5,'Percentage = (CGPA − 0.75) × 10']};
const NOTE={cbse:'CBSE publishes 9.5 as the multiplier for its 10-point CGPA.',vtu:'VTU uses (CGPA − 0.75) × 10 for its 10-point CGPA.',mu:'This is the commonly used formula for Mumbai University engineering. Other schemes and years use different formulas, so confirm yours.',anna:'Anna University regulations are commonly quoted as CGPA × 10, but some institutes and employers use 9.5. Confirm which one you need.',sppu:'Sources differ on the SPPU formula. This preset uses (CGPA − 0.75) × 10. Confirm with your university notice.',custom:'Your own formula: percentage = a × CGPA + b.'};
let mode='c2p';
const n=id=>parseFloat($(id).value);
function run(){
  const err=$('err'),out=$('out');err.textContent='';out.innerHTML='';
  const u=$('uni').value;$('cust').hidden=u!=='custom';
  $('vall').textContent=mode==='c2p'?'Your CGPA (out of 10)':'Your percentage';
  let a,b,form;
  if(u==='custom'){a=n('mul');b=n('off')||0;if(!Number.isFinite(a)||a===0){err.textContent='Enter a multiplier other than 0.';return}form='Percentage = '+a+' × CGPA '+(b<0?'− '+(-b):'+ '+b)}
  else[a,b,form]=F[u];
  const v=n('val');
  if(!Number.isFinite(v)||v<0){err.textContent='Enter a value of 0 or more.';return}
  let res,lab;
  if(mode==='c2p'){
    if(v>10){err.textContent='CGPA on a 10-point scale cannot be more than 10.';return}
    res=a*v+b;lab='Percentage';
    out.innerHTML='<div class="result-row primary"><span class="label">'+lab+'</span><span class="value">'+res.toFixed(2)+'%</span></div>';
    if(res<0||res>100)out.innerHTML+='<p class="mini-note">This formula gives a value outside 0 to 100 for that CGPA, so it is not meaningful here.</p>';
  }else{
    if(v>100){err.textContent='Percentage cannot be more than 100.';return}
    res=(v-b)/a;lab='CGPA';
    out.innerHTML='<div class="result-row primary"><span class="label">'+lab+' (out of 10)</span><span class="value">'+res.toFixed(2)+'</span></div>';
    if(res<0||res>10)out.innerHTML+='<p class="mini-note">This formula gives a CGPA outside 0 to 10 for that percentage, so it is not meaningful here.</p>';
  }
  out.innerHTML+='<p class="mini-note">Formula: '+form+(mode==='p2c'?' (worked backwards)':'')+'. '+NOTE[u]+' Colleges and employers differ, so check the rule on your university notice or the recruiter\'s form before you submit.</p>';
}
document.querySelectorAll('#mode button').forEach(b=>b.addEventListener('click',()=>{mode=b.dataset.m;document.querySelectorAll('#mode button').forEach(x=>{x.classList.toggle('active',x===b);x.setAttribute('aria-pressed',String(x===b))});
  $('val').value=mode==='c2p'?'8.2':'78';run()}));
document.querySelectorAll('.tool-panel input,.tool-panel select').forEach(el=>el.addEventListener('input',run));
run();
''',
    about='''<p>CGPA is a grade point average out of 10 (or sometimes 4 or 7). Employers and forms often ask for a percentage, and each board or university publishes its own rule to convert one to the other. CBSE multiplies CGPA by 9.5. VTU subtracts 0.75 and multiplies by 10. Mumbai University's engineering scheme multiplies by 7.1 and adds 11. This converter has a preset for each one and a custom box for any other rule of the form percentage = a &times; CGPA + b.</p>
<p>Switch to Percentage to CGPA to go the other way: the formula is reversed, so 78% under CBSE gives about 8.21. Formulas can change from one scheme or year to the next and sources sometimes disagree, so use the result as an estimate and rely on the official statement from your university when a precise figure is needed.</p>''',
    faq=[('How do I convert CGPA to percentage for CBSE?', 'Multiply your CGPA by 9.5. For example, 8.2 CGPA is 77.9%.'),
         ('What is the VTU formula?', 'Percentage = (CGPA minus 0.75) times 10. For example, 8.2 CGPA is 74.5%.'),
         ('Why do universities use different formulas?', 'Each university sets its own grading scale and conversion rule. A CGPA of 8 can map to different percentages in different places.'),
         ('Is the converted percentage official?', 'No. Only your university or board can issue an official equivalence. Use this for quick estimates and forms that accept a formula-based conversion.'),
         ('Can I use my own multiplier?', 'Yes. Choose Custom formula and enter a multiplier and, if needed, a number to add or subtract.')]))

# ------------------------------------------------------------ Time zone converter
SPECS.append(dict(
    slug='time-zone-converter', cat='converters', name='Time Zone Converter',
    title='Time Zone Converter: IST to EST, PST, GMT/UTC, Dubai (GST)',
    h1='Time Zone Converter',
    desc='Convert time between any two time zones with presets for IST to EST, IST to PST, IST to GMT/UTC and IST to Dubai (GST). Handles daylight saving and includes a meeting time slider.',
    lede='Pick a date and time, choose two time zones, and see the converted time instantly. Use a preset for IST to EST, PST, UTC or Dubai, and drag the slider to find a meeting time that works for both sides.',
    ui=r'''<div class="toggle-row" id="presets" role="group" aria-label="Popular conversions"><button type="button" data-p="Asia/Kolkata|America/New_York">IST to EST</button><button type="button" data-p="Asia/Kolkata|America/Los_Angeles">IST to PST</button><button type="button" data-p="Asia/Kolkata|UTC">IST to GMT/UTC</button><button type="button" data-p="Asia/Kolkata|Asia/Dubai">IST to Dubai (GST)</button></div>
<div class="field-row">
<div class="field"><label for="from">From</label><select id="from"></select></div>
<div class="field"><label for="to">To</label><select id="to"></select></div>
</div>
<div class="field-row">
<div class="field"><label for="date">Date</label><input id="date" type="date"></div>
<div class="field"><label for="time">Time</label><input id="time" type="time" value="10:00"></div>
</div>
<div class="field"><label for="slider">Meeting time slider (time in the From zone)</label><input id="slider" type="range" min="0" max="1425" step="15" value="600" style="width:100%"></div>
<div class="action-row"><button type="button" class="secondary-btn" id="now">Use current time</button><button type="button" class="secondary-btn" id="swap">Swap zones</button><label style="display:flex;gap:8px;align-items:center;margin:0 0 0 8px"><input type="checkbox" id="h24" checked> 24-hour time</label></div>
<div class="result"><div id="out" aria-live="polite"></div><div class="err" id="err" role="alert"></div></div>''',
    js=r'''
const COMMON=[['Asia/Kolkata','India (IST)'],['America/New_York','US Eastern (EST/EDT)'],['America/Chicago','US Central (CST/CDT)'],['America/Denver','US Mountain (MST/MDT)'],['America/Los_Angeles','US Pacific (PST/PDT)'],['UTC','UTC / GMT'],['Europe/London','London (GMT/BST)'],['Europe/Paris','Paris, Berlin (CET/CEST)'],['Asia/Dubai','Dubai (GST)'],['Asia/Karachi','Pakistan (PKT)'],['Asia/Dhaka','Bangladesh (BST)'],['Asia/Singapore','Singapore (SGT)'],['Asia/Hong_Kong','Hong Kong (HKT)'],['Asia/Tokyo','Tokyo (JST)'],['Australia/Sydney','Sydney (AEST/AEDT)'],['Pacific/Auckland','Auckland (NZST/NZDT)'],['America/Toronto','Toronto (ET)'],['Africa/Johannesburg','Johannesburg (SAST)'],['Asia/Riyadh','Riyadh (AST)']];
let ALL=[];try{ALL=Intl.supportedValuesOf('timeZone')}catch(e){}
const common=new Set(COMMON.map(c=>c[0]));
function fill(sel){
  sel.innerHTML='<optgroup label="Popular">'+COMMON.map(c=>'<option value="'+c[0]+'">'+c[1]+'</option>').join('')+'</optgroup>'+(ALL.length?'<optgroup label="All time zones">'+ALL.filter(z=>!common.has(z)).map(z=>'<option value="'+z+'">'+z.replace(/_/g,' ')+'</option>').join('')+'</optgroup>':'');
}
fill($('from'));fill($('to'));
function parts(ms,zone){const f=new Intl.DateTimeFormat('en-US',{timeZone:zone,hourCycle:'h23',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',second:'2-digit'}),o={};f.formatToParts(ms).forEach(p=>o[p.type]=p.value);return o}
function offsetMin(zone,ms){const o=parts(ms,zone),u=Date.UTC(+o.year,+o.month-1,+o.day,+o.hour%24,+o.minute,+o.second);return (u-Math.floor(ms/1000)*1000)/60000}
function toUtc(y,m,d,h,mi,zone){const g=Date.UTC(y,m-1,d,h,mi);let o=offsetMin(zone,g),u=g-o*60000;const o2=offsetMin(zone,u);if(o2!==o)u=g-o2*60000;return u}
const offLabel=m=>'UTC'+(m>=0?'+':'−')+Math.floor(Math.abs(m)/60)+(Math.abs(m)%60?':'+String(Math.abs(m)%60).padStart(2,'0'):'');
function fmtZ(ms,zone){
  const h24=$('h24').checked,o=parts(ms,zone);
  const t=new Intl.DateTimeFormat('en-GB',{timeZone:zone,hourCycle:h24?'h23':'h12',hour:'2-digit',minute:'2-digit'}).format(ms).toUpperCase();
  const d=new Intl.DateTimeFormat('en-GB',{timeZone:zone,weekday:'short',day:'numeric',month:'short',year:'numeric'}).format(ms);
  return {t:t,d:d,key:o.year+'-'+o.month+'-'+o.day,hour:+o.hour%24,off:offsetMin(zone,ms)};
}
function name(z){const c=COMMON.filter(c=>c[0]===z)[0];return c?c[1]:z.replace(/_/g,' ')}
function run(){
  const err=$('err'),out=$('out');err.textContent='';
  const dv=$('date').value,tv=$('time').value;
  if(!dv||!tv){out.innerHTML='';err.textContent='Choose a date and a time.';return}
  const [y,m,d]=dv.split('-').map(Number),[h,mi]=tv.split(':').map(Number),f=$('from').value,t=$('to').value;
  const utc=toUtc(y,m,d,h,mi,f),a=fmtZ(utc,f),b=fmtZ(utc,t);
  const dayDiff=Math.round((Date.UTC(...b.key.split('-').map((v,i)=>i===1?v-1:+v))-Date.UTC(...a.key.split('-').map((v,i)=>i===1?v-1:+v)))/86400000);
  const diff=b.off-a.off,dh=Math.floor(Math.abs(diff)/60),dm=Math.abs(diff)%60;
  const work=x=>x.hour>=9&&x.hour<18;
  out.innerHTML='<div class="result-row primary"><span class="label">'+esc(name(t))+'</span><span class="value" id="res">'+b.t+'</span></div>'+
   '<p style="margin:4px 0 10px;font-size:17px"><strong>'+esc(b.d)+'</strong>'+(dayDiff===0?'':' <span style="color:var(--accent)">('+(dayDiff<0?'previous day':'next day')+')</span>')+' &middot; '+offLabel(b.off)+'</p>'+
   '<div style="overflow:auto"><table class="tbl num"><thead><tr><th>Zone</th><th>Date</th><th>Time</th><th>Offset</th></tr></thead><tbody>'+
   '<tr><td>'+esc(name(f))+'</td><td>'+esc(a.d)+'</td><td>'+a.t+'</td><td>'+offLabel(a.off)+'</td></tr>'+
   '<tr class="primary"><td>'+esc(name(t))+'</td><td>'+esc(b.d)+'</td><td>'+b.t+'</td><td>'+offLabel(b.off)+'</td></tr></tbody></table></div>'+
   '<p class="mini-note">'+(diff===0?'Both zones are on the same time.':esc(name(t))+' is '+dh+' h'+(dm?' '+dm+' min':'')+(diff<0?' behind ':' ahead of ')+esc(name(f))+' on this date.')+' Meeting check (9:00 to 18:00): '+esc(name(f))+' '+(work(a)?'is within':'is outside')+' working hours, '+esc(name(t))+' '+(work(b)?'is within':'is outside')+'. Daylight saving time is applied for the date you choose.</p>';
}
function setTime(min){$('time').value=String(Math.floor(min/60)).padStart(2,'0')+':'+String(min%60).padStart(2,'0')}
$('slider').addEventListener('input',()=>{setTime(+$('slider').value);run()});
$('time').addEventListener('input',()=>{const [h,m]=$('time').value.split(':').map(Number);if(Number.isFinite(h))$('slider').value=Math.round((h*60+m)/15)*15;run()});
['from','to','date','h24'].forEach(i=>$(i).addEventListener('input',run));
document.querySelectorAll('#presets button').forEach(b=>b.addEventListener('click',()=>{const [f,t]=b.dataset.p.split('|');$('from').value=f;$('to').value=t;run()}));
$('swap').addEventListener('click',()=>{const f=$('from').value;$('from').value=$('to').value;$('to').value=f;run()});
$('now').addEventListener('click',()=>{const now=Date.now(),p=parts(now,$('from').value);$('date').value=p.year+'-'+p.month+'-'+p.day;setTime(+p.hour%24*60+(+p.minute));$('slider').value=Math.round((+p.hour*60+ +p.minute)/15)*15;run()});
const PAIRS={'ist-to-est':['Asia/Kolkata','America/New_York'],'ist-to-pst':['Asia/Kolkata','America/Los_Angeles'],'ist-to-utc':['Asia/Kolkata','UTC'],'ist-to-gmt':['Asia/Kolkata','UTC'],'ist-to-dubai':['Asia/Kolkata','Asia/Dubai'],'ist-to-gst':['Asia/Kolkata','Asia/Dubai']};
const pr=PAIRS[new URLSearchParams(location.search).get('pair')]||PAIRS['ist-to-est'];
$('from').value=pr[0];$('to').value=pr[1];
(function(){const p=parts(Date.now(),pr[0]);$('date').value=p.year+'-'+p.month+'-'+p.day})();
run();
''',
    about='''<p>Choose the date and time in the zone you are starting from, pick the zone you want, and the converted time appears straight away, with the day change if there is one. The popular buttons set the most common pairs for India: IST to EST (US Eastern), IST to PST (US Pacific), IST to GMT/UTC and IST to Dubai (GST).</p>
<p>India uses a single time zone, IST, which is UTC+5:30 all year with no daylight saving. The US zones change by an hour twice a year, so the gap between India and New York is 10 hours 30 minutes in winter (EST) and 9 hours 30 minutes in summer (EDT). This converter uses the real rules for the date you pick, so the answer is right in either season. Drag the meeting slider to try different start times in the From zone and see whether both sides land inside normal working hours.</p>''',
    faq=[('What is the time difference between IST and EST?', 'India is 10 hours 30 minutes ahead of US Eastern Standard Time (winter) and 9 hours 30 minutes ahead of Eastern Daylight Time (summer).'),
         ('What is the difference between IST and PST?', 'India is 13 hours 30 minutes ahead of Pacific Standard Time and 12 hours 30 minutes ahead of Pacific Daylight Time.'),
         ('What is the time difference between IST and UTC or GMT?', 'IST is UTC+5:30, so India is 5 hours 30 minutes ahead of UTC and of GMT.'),
         ('What is the time difference between India and Dubai?', 'Dubai (Gulf Standard Time) is UTC+4 all year, so it is 1 hour 30 minutes behind India.'),
         ('Does this handle daylight saving time?', 'Yes. The browser\'s time zone data decides whether daylight saving applies on the date you choose.')]))
