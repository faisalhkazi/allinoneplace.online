from tool_specs import SPECS

# ------------------------------------------------------------ CTC to in-hand salary (India)
SPECS.append(dict(
    slug='ctc-to-in-hand-salary-calculator', cat='career', name='CTC to In-Hand Salary Calculator',
    title='CTC to In-Hand Salary Calculator India (FY 2026-27)',
    h1='CTC to In-Hand Salary Calculator (India)',
    desc='Convert your annual CTC to monthly in-hand salary. See Basic, HRA, PF, professional tax and income tax under the New or Old Tax Regime for FY 2026-27. Free and private.',
    lede='Enter your annual CTC and see your monthly take-home pay with a full breakdown of Basic, HRA, PF, professional tax and income tax. Compare the New and Old tax regimes side by side.',
    ui=r'''<div class="field-row">
<div class="field"><label for="ctc">Annual CTC (&#8377;)</label><input id="ctc" type="number" min="0" step="any" value="1200000" inputmode="decimal"></div>
<div class="field"><label for="var">Variable / bonus (&#8377; per year, part of CTC)</label><input id="var" type="number" min="0" step="any" value="0" inputmode="decimal"></div>
</div>
<div class="field-row">
<div class="field"><label for="basicp">Basic pay (% of fixed pay)</label><input id="basicp" type="number" min="1" max="100" step="any" value="40" inputmode="decimal"></div>
<div class="field"><label for="hrap">HRA (% of basic)</label><input id="hrap" type="number" min="0" max="100" step="any" value="50" inputmode="decimal"></div>
</div>
<div class="field-row">
<div class="field"><label for="pf">Provident Fund</label><select id="pf"><option value="cap">12% of basic, capped at &#8377;15,000 wage ceiling (&#8377;1,800 a month)</option><option value="full">12% of full basic</option><option value="none">No PF</option></select></div>
<div class="field"><label for="pt">Professional tax</label><select id="pt"><option value="2500">Maharashtra, Tamil Nadu (about &#8377;2,500 a year)</option><option value="2400">Karnataka, Telangana, Andhra Pradesh, Gujarat, West Bengal (about &#8377;2,400)</option><option value="0">None (Delhi, UP, Haryana, Rajasthan, etc.)</option><option value="custom">Custom amount</option></select></div>
</div>
<div class="field" id="ptc" hidden><label for="ptcv">Professional tax per year (&#8377;)</label><input id="ptcv" type="number" min="0" step="any" value="2400" inputmode="decimal"></div>
<div class="toggle-row" id="reg" role="group" aria-label="Tax regime"><button type="button" data-r="new" class="active" aria-pressed="true">New Tax Regime</button><button type="button" data-r="old" aria-pressed="false">Old Tax Regime</button></div>
<div id="oldbox" hidden>
<p class="mini-note">Old regime only: enter the deductions you will claim. The New regime ignores these.</p>
<div class="field-row">
<div class="field"><label for="rent">Rent paid (&#8377; per month)</label><input id="rent" type="number" min="0" step="any" value="0" inputmode="decimal"></div>
<div class="field"><label for="metro">City for HRA</label><select id="metro"><option value="0.5">Metro: Delhi, Mumbai, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad (50%)</option><option value="0.4">Other cities (40%)</option></select></div>
</div>
<div class="field-row">
<div class="field"><label for="c80">80C investments other than PF (&#8377; per year)</label><input id="c80" type="number" min="0" step="any" value="0" inputmode="decimal"></div>
<div class="field"><label for="d80">Health insurance, 80D (&#8377;)</label><input id="d80" type="number" min="0" step="any" value="0" inputmode="decimal"></div>
</div>
<div class="field-row">
<div class="field"><label for="hl">Home loan interest, self-occupied (&#8377;, max 2,00,000)</label><input id="hl" type="number" min="0" step="any" value="0" inputmode="decimal"></div>
<div class="field"><label for="oth">Other deductions, e.g. NPS 80CCD(1B) (&#8377;)</label><input id="oth" type="number" min="0" step="any" value="0" inputmode="decimal"></div>
</div>
</div>
<div class="result"><div id="out" aria-live="polite"></div><div class="err" id="err" role="alert"></div></div>''',
    js=r'''
const num=id=>{const v=parseFloat($(id).value);return Number.isFinite(v)&&v>0?v:0};
const inr=n=>'₹'+Math.round(n).toLocaleString('en-IN');
let regime='new';
const NEW=[[400000,0],[800000,.05],[1200000,.10],[1600000,.15],[2000000,.20],[2400000,.25],[Infinity,.30]];
const OLD=[[250000,0],[500000,.05],[1000000,.20],[Infinity,.30]];
function slabTax(inc,slabs){let t=0,prev=0;for(const [lim,r] of slabs){if(inc>prev)t+=(Math.min(inc,lim)-prev)*r;prev=lim;if(inc<=lim)break}return t}
const SUR=[[5e6,.10],[1e7,.15],[2e7,.25],[5e7,.37]];
function baseTax(ti,rg){
  let t=slabTax(ti,rg==='new'?NEW:OLD);
  if(rg==='new'){if(ti<=1200000)t=0;else t=Math.min(t,ti-1200000)}
  else if(ti<=500000)t=0;
  return t;
}
function totalTax(ti,rg){
  if(ti<=0)return 0;
  const cap=rg==='new'?.25:.37,rate=th=>{let r=0;for(const [l,s] of SUR)if(th>l)r=Math.min(s,cap);return r};
  const t=baseTax(ti,rg);let r=rate(ti),total=t*(1+r);
  if(r>0){let th=0;for(const [l] of SUR)if(ti>l)th=l;const rb=rate(th);total=Math.min(total,baseTax(th,rg)*(1+rb)+(ti-th))}
  return total*1.04;
}
function compute(rg,o){
  const fixed=o.ctc-o.vr,basic=fixed*o.basicp/100,hra=basic*o.hrap/100;
  let epf=0;if(o.pf==='cap')epf=Math.min(basic/12,15000)*.12*12;else if(o.pf==='full')epf=basic*.12;
  const special=fixed-basic-hra-epf,grossFixed=fixed-epf;
  const taxable=g=>{
    let ti=g;
    if(rg==='new')return Math.max(0,ti-75000);
    const hraEx=Math.max(0,Math.min(hra,o.rent*12-.1*basic,o.metro*basic));
    const c80=Math.min(150000,epf+o.c80);
    return Math.max(0,ti-50000-o.pt-hraEx-c80-o.d80-Math.min(200000,o.hl)-o.oth);
  };
  const tFixed=totalTax(taxable(grossFixed),rg),tAll=totalTax(taxable(grossFixed+o.vr),rg);
  const hraEx=rg==='old'?Math.max(0,Math.min(hra,o.rent*12-.1*basic,o.metro*basic)):0;
  const fixedNet=grossFixed-epf-o.pt-tFixed,varNet=o.vr-(tAll-tFixed);
  return {fixed,basic,hra,epf,special,grossFixed,tFixed,tAll,fixedNet,varNet,annual:fixedNet+varNet,hraEx,ti:taxable(grossFixed+o.vr),pt:o.pt,vr:o.vr};
}
function read(){
  const ptSel=$('pt').value,pt=ptSel==='custom'?num('ptcv'):parseFloat(ptSel);
  return {ctc:num('ctc'),vr:num('var'),basicp:num('basicp'),hrap:num('hrap'),pf:$('pf').value,pt:pt,rent:num('rent'),metro:parseFloat($('metro').value),c80:num('c80'),d80:num('d80'),hl:num('hl'),oth:num('oth')};
}
function run(){
  const err=$('err'),out=$('out');err.textContent='';out.innerHTML='';
  $('ptc').hidden=$('pt').value!=='custom';$('oldbox').hidden=regime!=='old';
  const o=read();
  if(o.ctc<=0){err.textContent='Enter your annual CTC.';return}
  if(o.vr>o.ctc){err.textContent='Variable pay cannot be more than the CTC.';return}
  if(o.basicp<=0||o.basicp>100){err.textContent='Basic pay percentage must be between 1 and 100.';return}
  const r=compute(regime,o),other=compute(regime==='new'?'old':'new',o);
  if(r.special<0){err.textContent='Basic, HRA and employer PF add up to more than your fixed pay. Lower the basic or HRA percentage.';return}
  const m=x=>inr(x/12),row=(l,a,cls)=>'<tr'+(cls?' class="'+cls+'"':'')+'><td>'+l+'</td><td>'+m(a)+'</td><td>'+inr(a)+'</td></tr>';
  const diff=(other.fixedNet-r.fixedNet)/12,on=regime==='new'?'Old':'New';
  out.innerHTML='<div class="result-row primary"><span class="label">Monthly in-hand salary</span><span class="value">'+m(r.fixedNet)+'</span></div>'+
   (r.vr>0?'<p class="mini-note">From fixed pay, before your variable. Your variable pay after tax is about '+inr(r.varNet)+' a year. Spread over 12 months, your average take-home is '+m(r.annual)+'.</p>':'')+
   '<div style="overflow:auto"><table class="tbl num" style="margin-top:14px"><thead><tr><th>Component</th><th>Monthly</th><th>Annual</th></tr></thead><tbody>'+
   row('Basic salary',r.basic)+row('HRA',r.hra)+row('Special allowance (balancing)',r.special)+row('Employer PF (part of CTC)',r.epf)+
   (r.vr>0?row('Variable / bonus',r.vr):'')+
   row('Total CTC',o.ctc,'primary')+
   row('Less: employer PF',-r.epf)+row('Less: employee PF',-r.epf)+row('Less: professional tax',-r.pt)+row('Less: income tax on fixed pay (TDS)',-r.tFixed)+
   row('In-hand from fixed pay',r.fixedNet,'primary')+
   (r.vr>0?row('Variable after tax',r.varNet)+row('Total take-home incl. variable',r.annual,'primary'):'')+
   '</tbody></table></div>'+
   '<div class="stat-grid"><div class="stat"><b>'+inr(r.ti)+'</b><span>Taxable income ('+(regime==='new'?'New':'Old')+' regime)</span></div><div class="stat"><b>'+inr(r.tAll)+'</b><span>Total income tax with 4% cess</span></div>'+(regime==='old'&&r.hraEx>0?'<div class="stat"><b>'+inr(r.hraEx)+'</b><span>HRA exemption</span></div>':'')+'</div>'+
   '<p class="mini-note">Under the '+on+' regime your monthly in-hand would be '+m(other.fixedNet)+' ('+(diff>=0?'+':'-')+inr(Math.abs(diff))+' a month '+(diff>=0?'more':'less')+').</p>'+
   '<p class="mini-note">An estimate for a salaried individual under age 60, FY 2026-27. Real payslips can differ because of employer gratuity, insurance and other CTC items, rounding and TDS timing.</p>';
}
document.querySelectorAll('#reg button').forEach(b=>b.addEventListener('click',()=>{regime=b.dataset.r;document.querySelectorAll('#reg button').forEach(x=>{x.classList.toggle('active',x===b);x.setAttribute('aria-pressed',String(x===b))});run()}));
document.querySelectorAll('.tool-panel input,.tool-panel select').forEach(el=>el.addEventListener('input',run));
run();
''',
    about='''<p>Your CTC (cost to company) is not what lands in your bank account. Your employer's PF contribution is part of the CTC, your own PF and professional tax are deducted from your salary, and income tax is deducted as TDS. This calculator works from the fixed part of your CTC: it splits it into Basic, HRA and a balancing special allowance, subtracts PF, professional tax and tax, and shows what is left each month.</p>
<p>Tax is worked out for FY 2026-27 (assessment year 2027-28) with the 4% health and education cess and the standard deduction (&#8377;75,000 in the New regime, &#8377;50,000 in the Old regime). The New regime uses slabs of 0, 5, 10, 15, 20, 25 and 30 percent in steps of &#8377;4 lakh and a Section 87A rebate that makes income up to &#8377;12 lakh tax free. The Old regime uses 0, 5, 20 and 30 percent slabs and lets you claim HRA, 80C, 80D and home loan interest, which you can enter above. Variable pay is taxed in the year you receive it, so the calculator shows it separately.</p>''',
    faq=[('Is the New or Old Tax Regime better for me?', 'The page shows your in-hand salary under both. The Old regime usually wins only when your deductions (HRA, 80C, home loan interest, 80D and others) are large. For many people with modest deductions the New regime gives more take-home pay.'),
         ('What is the PF wage ceiling?', 'Many employers calculate PF on a wage ceiling of &#8377;15,000 a month, so PF is &#8377;1,800 a month. Others contribute 12% of the full basic. Pick the option that matches your offer letter.'),
         ('Why is my real payslip different?', 'Employers differ in how they split the CTC, and may include gratuity, insurance, meal cards or NPS. Tax deducted each month also depends on declarations and when variable pay is paid. Treat this as a close estimate.'),
         ('Does this handle surcharge?', 'Yes. Surcharge for income above &#8377;50 lakh is included with marginal relief, and the New regime surcharge is capped at 25%.'),
         ('Is my salary data stored or uploaded?', 'No. Everything is calculated in your browser and nothing is sent anywhere.')]))

# ------------------------------------------------------------ HRA exemption and gratuity
SPECS.append(dict(
    slug='hra-exemption-gratuity-calculator', cat='career', name='HRA Exemption & Gratuity Calculator',
    title='HRA Exemption & Gratuity Calculator India',
    h1='HRA Exemption & Gratuity Calculator',
    desc='Calculate your HRA tax exemption (metro or non-metro) and your gratuity payout from years of service, last drawn basic and DA. Free, private and instant.',
    lede='Two Indian salary calculators in one place: the HRA exemption you can claim on rent, and the gratuity you will receive when you leave a job.',
    ui=r'''<div class="toggle-row" id="mode" role="group" aria-label="Calculator"><button type="button" data-m="hra" class="active" aria-pressed="true">HRA exemption</button><button type="button" data-m="grat" aria-pressed="false">Gratuity</button></div>
<div id="p-hra">
<div class="field-row">
<div class="field"><label for="hb">Basic salary + DA (&#8377; per month)</label><input id="hb" type="number" min="0" step="any" value="50000" inputmode="decimal"></div>
<div class="field"><label for="hh">HRA received (&#8377; per month)</label><input id="hh" type="number" min="0" step="any" value="20000" inputmode="decimal"></div>
</div>
<div class="field-row">
<div class="field"><label for="hr">Rent paid (&#8377; per month)</label><input id="hr" type="number" min="0" step="any" value="18000" inputmode="decimal"></div>
<div class="field"><label for="hc">City</label><select id="hc"><option value="0.5">Metro (50%): Delhi, Mumbai, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad</option><option value="0.4">Non-metro (40%): every other city</option></select></div>
</div>
</div>
<div id="p-grat" hidden>
<div class="field-row">
<div class="field"><label for="gb">Last drawn basic + DA (&#8377; per month)</label><input id="gb" type="number" min="0" step="any" value="50000" inputmode="decimal"></div>
<div class="field"><label for="gc">Employer covered by the Gratuity Act?</label><select id="gc"><option value="yes">Yes (formula: 15 / 26)</option><option value="no">No (formula: 15 / 30)</option></select></div>
</div>
<div class="field-row">
<div class="field"><label for="gy">Years of service</label><input id="gy" type="number" min="0" max="60" step="1" value="8" inputmode="numeric"></div>
<div class="field"><label for="gm">Extra months</label><input id="gm" type="number" min="0" max="11" step="1" value="3" inputmode="numeric"></div>
</div>
<label style="display:flex;gap:8px;align-items:center;margin:4px 0"><input type="checkbox" id="gx"> Fixed-term employee, or leaving because of death or disability (no five-year minimum)</label>
</div>
<div class="result"><div id="out" aria-live="polite"></div><div class="err" id="err" role="alert"></div></div>''',
    js=r'''
const num=id=>{const v=parseFloat($(id).value);return Number.isFinite(v)&&v>0?v:0};
const inr=n=>'₹'+Math.round(n).toLocaleString('en-IN');
let mode='hra';
function hra(){
  const b=num('hb'),h=num('hh'),r=num('hr'),f=parseFloat($('hc').value);
  const a=h,c=Math.max(0,r-.1*b),d=f*b,ex=Math.min(a,c,d),tx=h-ex;
  const lim=ex===a?'the HRA you actually receive':(ex===c?'rent paid minus 10% of basic':(f===.5?'50% of basic (metro)':'40% of basic (non-metro)'));
  return '<div class="result-row primary"><span class="label">HRA exemption per month</span><span class="value">'+inr(ex)+'</span></div>'+
   '<div class="result-row"><span class="label">Exempt per year</span><span class="value">'+inr(ex*12)+'</span></div>'+
   '<div class="result-row"><span class="label">Taxable HRA per year</span><span class="value">'+inr(tx*12)+'</span></div>'+
   '<div style="overflow:auto"><table class="tbl num" style="margin-top:12px"><thead><tr><th>Rule (the lowest applies)</th><th>Monthly</th><th>Annual</th></tr></thead><tbody>'+
   '<tr><td>1. Actual HRA received</td><td>'+inr(a)+'</td><td>'+inr(a*12)+'</td></tr>'+
   '<tr><td>2. Rent paid minus 10% of basic + DA</td><td>'+inr(c)+'</td><td>'+inr(c*12)+'</td></tr>'+
   '<tr><td>3. '+(f===.5?'50%':'40%')+' of basic + DA</td><td>'+inr(d)+'</td><td>'+inr(d*12)+'</td></tr></tbody></table></div>'+
   '<p class="mini-note">The exemption is limited by '+lim+'.'+(r*12>100000?' Rent above &#8377;1,00,000 a year needs your landlord\'s PAN.':'')+' HRA exemption is available only under the Old tax regime.</p>';
}
function grat(){
  const b=num('gb'),y=Math.floor(num('gy')),mo=Math.floor(num('gm')),cov=$('gc').value==='yes',ex=$('gx').checked;
  const totalMonths=y*12+mo;
  let yrs=cov?(mo>6?y+1:y):y;
  const amt=cov?b*15/26*yrs:b*15/30*yrs,CAP=2000000,pay=Math.min(amt,CAP);
  const elig=ex||y>=5;
  let h='<div class="result-row primary"><span class="label">Gratuity payable</span><span class="value">'+(elig?inr(pay):'Not yet eligible')+'</span></div>';
  if(!elig)h+='<p class="mini-note">The usual condition is five years of continuous service. On the formula alone you would be due '+inr(pay)+' if you were eligible.</p>';
  h+='<div class="result-row"><span class="label">Years counted</span><span class="value">'+yrs+(cov&&mo>6?' (rounded up)':'')+'</span></div>'+
   '<div class="result-row"><span class="label">Formula</span><span class="value" style="font-size:15px">'+inr(b)+' &times; 15 &divide; '+(cov?'26':'30')+' &times; '+yrs+'</span></div>';
  if(amt>CAP)h+='<p class="mini-note">The formula gives '+inr(amt)+', but the statutory ceiling is '+inr(CAP)+'.</p>';
  h+='<p class="mini-note">'+(cov?'For an employer covered by the Act, service of more than six months in the last year counts as a full year. ':'Only completed years of service count when the Act does not apply. ')+'Gratuity received on retirement or leaving is exempt from tax up to &#8377;20 lakh for private-sector employees.</p>';
  return h;
}
function run(){
  $('err').textContent='';$('p-hra').hidden=mode!=='hra';$('p-grat').hidden=mode!=='grat';
  if(mode==='hra'&&num('hb')<=0){$('out').innerHTML='';$('err').textContent='Enter your basic salary.';return}
  if(mode==='grat'&&num('gb')<=0){$('out').innerHTML='';$('err').textContent='Enter your last drawn basic salary.';return}
  $('out').innerHTML=mode==='hra'?hra():grat();
}
document.querySelectorAll('#mode button').forEach(b=>b.addEventListener('click',()=>{mode=b.dataset.m;document.querySelectorAll('#mode button').forEach(x=>{x.classList.toggle('active',x===b);x.setAttribute('aria-pressed',String(x===b))});run()}));
document.querySelectorAll('.tool-panel input,.tool-panel select').forEach(el=>el.addEventListener('input',run));
run();
''',
    about='''<p><strong>HRA exemption.</strong> If you pay rent and receive HRA, the exempt part is the lowest of three amounts: the HRA you actually receive, your rent minus 10% of basic salary plus DA, and 50% of basic plus DA in a metro or 40% in other cities. Whatever is left of your HRA is taxed as salary. The 50% rate applies to Delhi, Mumbai, Kolkata and Chennai, and from FY 2026-27 also to Bengaluru, Hyderabad, Pune and Ahmedabad under the Income-tax Rules, 2026. HRA exemption can be claimed only under the Old tax regime.</p>
<p><strong>Gratuity.</strong> For an employer covered by the Payment of Gratuity Act, gratuity is last drawn basic plus DA, times 15, divided by 26, times the years of service (more than six months in the final year rounds up). Where the Act does not apply, the divisor is 30 and only completed years count. Gratuity is normally payable after five years of continuous service, and the statutory ceiling is &#8377;20 lakh. Under the new labour codes, fixed-term employees can become eligible after one year.</p>''',
    faq=[('Do I need rent receipts for HRA?', 'Keep rent receipts or a rent agreement, and your landlord\'s PAN if you pay more than &#8377;1,00,000 rent in a year. Your employer may ask for proof when you declare your investments.'),
         ('Is HRA exemption available in the New Tax Regime?', 'No. HRA exemption, 80C and most other deductions are available only under the Old tax regime.'),
         ('Which salary counts for gratuity?', 'Last drawn basic salary plus dearness allowance. HRA, bonus and other allowances are not included under the traditional definition. Check with your employer how the new labour codes affect your wage definition.'),
         ('Why does this say I am not eligible for gratuity?', 'Gratuity normally needs five years of continuous service. The exceptions are death or disability, and fixed-term employment, where a shorter period can qualify. Tick the box if one of these applies.'),
         ('Is my data sent anywhere?', 'No. Both calculators run in your browser and nothing is stored or uploaded.')]))

# ------------------------------------------------------------ Typing speed test
PASSAGES = [
 "Every morning the market opens before the sun is fully up. Vendors arrange fruit in neat pyramids, shopkeepers sweep the steps, and the smell of fresh bread drifts down the lane. By nine o'clock the street is crowded, and the noise of bargaining rises like a wave. Those who arrive early get the best prices, and the patient ones usually leave with a smile.",
 "A good habit is built slowly, one small action at a time. You do not need a perfect plan or a large amount of free time. Choose something simple, do it at the same hour each day, and keep a record of your progress. After a few weeks the habit starts to feel natural, and you will wonder why it ever seemed difficult.",
 "The library on our street is old, but it has a calm that no new building can match. Tall shelves stand in straight rows, and the wooden tables are worn smooth by many years of homework. Students come in after school, open their books, and slowly forget the world outside. When the lamps are switched on at dusk, the whole room glows like a lantern.",
 "Technology has changed the way we learn, work and stay in touch with each other. A student can now watch a lecture from another country, and a small shop can reach customers in distant cities. Yet the basics remain the same: curiosity, practice and honest effort. Tools can save time, but they cannot replace the habit of paying attention.",
 "When the monsoon arrives, the city changes its mood. Dust settles, the air turns cool, and children run outside to jump in the first puddles. Traffic slows down, umbrellas bloom on every corner, and tea stalls are suddenly the busiest places in town. For a few weeks, everything seems greener and a little more patient.",
 "Typing is a skill that rewards regular practice. At first you look at the keys and move slowly, but with time your fingers learn where each letter lives. Keep your wrists relaxed, sit with a straight back, and look at the screen instead of the keyboard. Accuracy comes first, and speed follows naturally once the mistakes become rare.",
 "A train journey across the country is a lesson in patience and in watching. Fields roll past in shades of green and gold, small stations appear and vanish, and strangers share food as if they were old friends. By the time the train reaches its final stop, the passengers have traded stories, addresses and a few recipes.",
 "Good communication begins with listening. Before you reply to a message, read it twice and think about what the other person really needs. Keep your sentences short, use simple words, and check your spelling before you send. A clear message saves time for everyone and prevents small misunderstandings from growing larger.",
 "The village well was once the centre of daily life. Women gathered there in the early hours to draw water and exchange news, and children waited their turn with brass pots almost as big as themselves. Today there are taps in every home, but older residents still remember the sound of the rope sliding over the wooden beam.",
 "Planning a budget does not have to be complicated. Write down what you earn, list what you must spend each month, and set aside a small amount for savings before anything else. Review the numbers every week, adjust where you can, and celebrate when you reach a goal. Small, steady steps are better than sudden, drastic changes.",
]
WORDS = "the of and to in is you that it he was for on are as with his they at be this from have or by one had not but what all were when we there can an your which their said if do will each about how up out them then she many some so these would other into has more her two like him see time could no make than first been its who now people my made over did down only way find use may water long little very after words called just where most know get through back much before go good new write our me man too any day same right look think also around another came come work three word must because does part even place well such here take why help put different away again off went old number great tell men say small every found still between name should home big give air line set own under read last never us left end along while might next sound below saw something thought both few those always show large often together asked house don't world going want school important until form food keep children feet land side without boy once animal life enough took sometimes four head above kind began almost live page got earth need far hand high year mother light country father let night picture being study second soon story since white ever paper hard near sentence better best across during today however sure knew try told young sun thing whole hear example heard several change answer room sea against top turned learn point city play toward five using himself usually".split()
import json

_TYPING_JS = r'''
const PASSAGES=__PASSAGES__,WORDS=__WORDS__;
const KEY='aop-typing-v1';
let st={dur:60,type:'passages',exam:false,lock:true,target:35,allow:5};
try{Object.assign(st,JSON.parse(localStorage.getItem(KEY)||'{}').s||{})}catch(e){}
let best={};try{best=JSON.parse(localStorage.getItem(KEY)||'{}').b||{}}catch(e){}
function save(){try{localStorage.setItem(KEY,JSON.stringify({s:st,b:best}))}catch(e){}}
let ref=[],started=false,done=false,t0=0,timer=0,left=0;
const shuffle=a=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
function makeText(){
  const need=Math.max(200,st.dur/60*160);let out=[];
  if(st.type==='passages'){while(out.length<need){shuffle(PASSAGES.slice()).forEach(p=>{if(out.length<need)out=out.concat(p.split(' '))})}}
  else{let last='';while(out.length<need){let w=WORDS[Math.floor(Math.random()*WORDS.length)];if(w!==last){out.push(w);last=w}}}
  return out;
}
function norm(w){return w.toLowerCase().replace(/[^a-z0-9]/g,'')}
function judge(typed,exp){ /* 0 right, 1 half mistake (case or punctuation only), 2 full mistake */
  if(typed===exp)return 0;
  if(st.exam&&norm(typed)===norm(exp)&&norm(exp)!=='')return 1;
  return 2;
}
function typedWords(){const v=$('inp').value;return v===''?[]:v.split(' ')}
function render(){
  const tw=typedWords(),cur=Math.max(0,tw.length-1),box=$('words');let h='';
  for(let i=0;i<ref.length;i++){
    let c='tw';
    if(i<cur)c+=judge(tw[i],ref[i])===0?' ok':' bad';
    else if(i===cur){c+=' cur';if(tw[i]!==undefined&&tw[i]!==''&&ref[i].indexOf(tw[i])!==0)c+=' bad'}
    h+='<span class="'+c+'">'+esc(ref[i])+'</span> ';
  }
  box.innerHTML=h;
  const el=box.querySelector('.cur');if(el){const top=el.offsetTop;if(top>box.clientHeight-60||top<box.scrollTop)box.scrollTop=Math.max(0,top-34)}
}
function stats(mins){
  const tw=typedWords(),total=tw.length;let full=0,half=0,corr=0,typed=0,wrongs=[];
  tw.forEach((w,i)=>{
    const last=i===tw.length-1;typed+=w.length+(last?0:1);
    if(w===''&&last)return;
    const j=judge(w,ref[i]||'');
    if(j===0)corr+=w.length+(last?0:1);else{wrongs.push([ref[i]||'',w]);if(j===1)half++;else full++;
      for(let k=0;k<Math.min(w.length,(ref[i]||'').length);k++)if(w[k]===ref[i][k])corr++}
  });
  const words=tw.filter(w=>w!=='').length,pen=full+half*.5;
  const gross=typed/5/mins,net=Math.max(0,gross-pen/mins),acc=typed?Math.max(0,Math.min(100,corr/typed*100)):0;
  return {gross,net,acc,full,half,pen,words,wrongs,mist:words?pen/words*100:0,typed};
}
function liveStats(){
  const el=(performance.now()-t0)/1000,mins=Math.max(el,1)/60,s=stats(mins);
  $('lwpm').textContent=Math.round(s.net);$('lacc').textContent=Math.round(s.acc)+'%';
}
function tick(){
  left=st.dur-(performance.now()-t0)/1000;
  $('ltime').textContent=Math.max(0,Math.ceil(left))+'s';
  if(left<=0){finish();return}
  liveStats();
}
function finish(){
  if(done)return;done=true;clearInterval(timer);$('inp').disabled=true;
  const s=stats(st.dur/60),k=st.dur+(st.exam?'x':'');
  const isBest=!(best[k]>=Math.round(s.net));if(isBest&&s.words>0){best[k]=Math.round(s.net);save()}
  let h='<div class="result-row primary"><span class="label">Net speed</span><span class="value">'+s.net.toFixed(1)+' WPM</span></div>'+
   '<div class="stat-grid"><div class="stat"><b>'+s.gross.toFixed(1)+'</b><span>Gross WPM</span></div><div class="stat"><b>'+s.acc.toFixed(1)+'%</b><span>Accuracy</span></div><div class="stat"><b>'+(st.exam?s.pen:s.full)+'</b><span>'+(st.exam?'Error penalty (words)':'Wrong words')+'</span></div><div class="stat"><b>'+s.words+'</b><span>Words typed</span></div></div>';
  if(st.exam){
    const ok=s.net>=st.target&&s.mist<=st.allow;
    h+='<p class="mini-note"><strong>'+(ok?'Pass':'Not yet')+'</strong> against your targets: '+st.target+' net WPM and at most '+st.allow+'% mistakes. You made '+s.full+' full and '+s.half+' half mistakes ('+s.mist.toFixed(1)+'% of words).</p>';
  }
  if(s.wrongs.length)h+='<details><summary>Show wrong words ('+s.wrongs.length+')</summary><p>'+s.wrongs.slice(0,40).map(w=>'<code>'+esc(w[0])+'</code> &rarr; <code>'+esc(w[1]||'(blank)')+'</code>').join(' &nbsp; ')+'</p></details>';
  h+='<p class="mini-note">Your best for '+Math.round(st.dur/60)+' min'+(st.exam?' exam mode':'')+': '+(best[k]||0)+' WPM'+(isBest&&s.words>0?' (new best!)':'')+'.</p>';
  $('out').innerHTML=h;$('ltime').textContent='0s';
}
function reset(newText){
  clearInterval(timer);started=false;done=false;
  if(newText!==false||!ref.length)ref=makeText();
  $('inp').value='';$('inp').disabled=false;$('out').innerHTML='';
  $('ltime').textContent=st.dur+'s';$('lwpm').textContent='0';$('lacc').textContent='100%';
  $('words').scrollTop=0;render();
}
function begin(){if(started)return;started=true;t0=performance.now();timer=setInterval(tick,200)}
function sync(){
  $('dur').value=String(st.dur);$('type').value=st.type;$('exam').checked=st.exam;$('exbox').hidden=!st.exam;
  $('lock').checked=st.lock;$('target').value=st.target;$('allow').value=st.allow;
  const b=best[st.dur+(st.exam?'x':'')];$('best').textContent=b?('Your best: '+b+' WPM'):'';
}
$('dur').addEventListener('change',()=>{st.dur=+$('dur').value;save();sync();reset(true)});
$('type').addEventListener('change',()=>{st.type=$('type').value;save();reset(true)});
$('exam').addEventListener('change',()=>{st.exam=$('exam').checked;save();sync();reset(false)});
$('lock').addEventListener('change',()=>{st.lock=$('lock').checked;save()});
$('target').addEventListener('input',()=>{st.target=Math.max(1,+$('target').value||35);save()});
$('allow').addEventListener('input',()=>{st.allow=Math.max(0,+$('allow').value||0);save()});
$('again').addEventListener('click',()=>{reset(false);$('inp').focus()});
$('fresh').addEventListener('click',()=>{reset(true);$('inp').focus()});
const inp=$('inp');
inp.addEventListener('keydown',e=>{
  if(done)return;
  const lock=st.exam&&st.lock;
  if(lock&&inp.selectionStart!==inp.value.length){inp.setSelectionRange(inp.value.length,inp.value.length)}
  if(e.key==='Enter'){e.preventDefault();return}
  if(e.key===' '&&(inp.value===''||inp.value.slice(-1)===' ')){e.preventDefault();return}
  if(lock&&e.key==='Backspace'){const v=inp.value;if(v===''||v.slice(-1)===' '){e.preventDefault();return}}
  if(lock&&(e.key==='Delete'||((e.ctrlKey||e.metaKey)&&(e.key==='z'||e.key==='x')))){e.preventDefault();return}
});
['paste','cut','drop'].forEach(n=>inp.addEventListener(n,e=>e.preventDefault()));
inp.addEventListener('input',()=>{
  if(done)return;
  inp.value=inp.value.replace(/\s+/g,' ').replace(/^ /,'');
  if(!started&&inp.value!=='')begin();
  render();
  if(started&&typedWords().length>=ref.length){finish()}
});
$('words').addEventListener('click',()=>inp.focus());
sync();reset(true);
'''.replace('__PASSAGES__', json.dumps(PASSAGES)).replace('__WORDS__', json.dumps(WORDS))

SPECS.append(dict(
    slug='typing-speed-test', cat='career', name='Typing Speed Test',
    title='Typing Speed Test: WPM & Accuracy (1, 3, 5 Minute + SSC Mode)',
    h1='Typing Speed Test',
    desc='Free typing speed test with live WPM and accuracy in 1, 3 and 5 minute tests. Includes an SSC and government exam mode with backspace lock and error-penalty scoring.',
    lede='Test your typing speed and accuracy in 1, 3 or 5 minutes. Wrong words are highlighted as you type, and Exam mode adds a backspace lock and error-penalty scoring for SSC-style typing tests.',
    extrahead='',
    ui=r'''<style>
.tw{padding:1px 2px;border-radius:4px}.tw.ok{color:#15803d}.tw.bad{color:#b91c1c;background:rgba(220,38,38,.12)}.tw.cur{background:rgba(59,130,246,.22);outline:1px solid rgba(59,130,246,.45)}
[data-theme=dark] .tw.ok{color:#4ade80}[data-theme=dark] .tw.bad{color:#fca5a5}
#words{text-align:left;position:relative;height:148px;overflow:hidden;border:1px solid var(--line-strong);border-radius:14px;padding:14px 16px;font-size:20px;line-height:2;background:var(--bg-alt);cursor:text;user-select:none}
.ty-stats{display:flex;gap:22px;flex-wrap:wrap;margin:12px 0;font-size:15px;color:var(--text-2)}.ty-stats b{font-size:24px;color:var(--text);margin-right:4px;font-variant-numeric:tabular-nums}
</style>
<div class="field-row">
<div class="field"><label for="dur">Test length</label><select id="dur"><option value="60">1 minute</option><option value="180">3 minutes</option><option value="300">5 minutes</option></select></div>
<div class="field"><label for="type">Text</label><select id="type"><option value="passages">Sentences and paragraphs</option><option value="words">Common words</option></select></div>
</div>
<label style="display:flex;gap:8px;align-items:center;margin-bottom:10px"><input type="checkbox" id="exam"> SSC / Govt Exam mode</label>
<div id="exbox" hidden>
<label style="display:flex;gap:8px;align-items:center;margin-bottom:10px"><input type="checkbox" id="lock" checked> Lock backspace (you cannot go back to fix an earlier word)</label>
<div class="field-row"><div class="field"><label for="target">Target net speed (WPM)</label><input id="target" type="number" min="1" max="200" value="35" inputmode="numeric"></div><div class="field"><label for="allow">Allowed mistakes (% of words)</label><input id="allow" type="number" min="0" max="100" step="any" value="5" inputmode="decimal"></div></div>
</div>
<div class="ty-stats" aria-live="off"><span><b id="ltime">60s</b>left</span><span><b id="lwpm">0</b>WPM</span><span><b id="lacc">100%</b>accuracy</span><span id="best"></span></div>
<div id="words" aria-label="Text to type"></div>
<div class="field" style="margin-top:12px"><label for="inp">Start typing here. The timer starts with your first key.</label><textarea id="inp" rows="3" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false"></textarea></div>
<div class="action-row"><button type="button" class="primary-btn" id="again">Restart</button><button type="button" class="secondary-btn" id="fresh">New text</button></div>
<div class="result"><div id="out" aria-live="polite"></div></div>''',
    js=_TYPING_JS,
    about='''<p>Type the words shown above into the box. A word counts as correct when it matches exactly, including capital letters and punctuation. <strong>Gross WPM</strong> is every character you typed divided by five, per minute. <strong>Net WPM</strong> is gross WPM minus the wrong words per minute, and <strong>accuracy</strong> is the share of typed characters that were correct.</p>
<p><strong>SSC / Govt Exam mode</strong> adds what government typing tests care about. The backspace lock stops you from going back to fix a finished word, the same way many exam software tools behave. Mistakes are split into full mistakes (a wrong, missing or extra word) and half mistakes (the right word with only a capital letter or punctuation wrong). A half mistake counts as 0.5 in the error penalty. You can set your own target speed and mistake limit, because exact rules change between exams and years. Always check the official notification for the exam you are taking.</p>''',
    faq=[('What is a good typing speed?', 'The average adult types around 40 words per minute. Office jobs often ask for 35 to 40, data entry roles 40 to 60, and professional typists type above 70, all with high accuracy.'),
         ('How is WPM calculated?', 'Every five characters, including spaces, count as one word. Gross WPM is characters typed divided by five, per minute. Net WPM subtracts the wrong words per minute, so accuracy matters as much as speed.'),
         ('Does Exam mode match the real SSC test?', 'It follows the common approach of a backspace lock, full and half mistakes, and a target speed with a mistake limit. Exact rules, passage style and key-depression counts differ by exam, so use the numbers as practice, not as a guarantee.'),
         ('Why can I not use backspace in Exam mode?', 'Backspace lock is on by default so that you practise like an exam where finished words cannot be corrected. You can still fix the word you are typing, and you can turn the lock off.'),
         ('Is my score saved?', 'Your settings and best score for each test length are saved only in your browser on this device. Nothing is uploaded.')]))
