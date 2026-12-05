# Specs for the new tool pages. Each runs entirely in the browser.
CATEGORY_NAMES = {
    'calculators': 'Calculators', 'business': 'Business', 'finance': 'Loans & Cards', 'developer': 'Developer',
    'website': 'Website Tools', 'qa': 'QA & Testing', 'career': 'Career', 'islamic': 'Islamic', 'create': 'Create & Learn'}

SPECS = []

# ---------------------------------------------------------------- Date calculator
SPECS.append(dict(
    slug='date-calculator', cat='calculators', name='Date Calculator',
    title='Date Calculator: Days Between Dates, Add or Subtract Time',
    h1='Date Calculator',
    desc='Find the number of days between two dates, or add and subtract days, weeks, months and years from a date. Free, instant and private.',
    lede='Count the days between two dates, or add and subtract time from a date.',
    ui=r'''<div class="toggle-row" id="mode"><button type="button" data-m="diff" class="active">Between two dates</button><button type="button" data-m="add">Add or subtract</button></div>
<div id="p-diff">
  <div class="field-row"><div class="field"><label for="d1">Start date</label><input id="d1" type="date"></div><div class="field"><label for="d2">End date</label><input id="d2" type="date"></div></div>
  <div class="action-row"><button type="button" class="secondary-btn" id="swap">Swap dates</button><button type="button" class="secondary-btn" id="today1">Start = today</button></div>
</div>
<div id="p-add" hidden>
  <div class="field"><label for="d3">Start date</label><input id="d3" type="date"></div>
  <div class="field-row"><div class="field"><label for="op">Operation</label><select id="op"><option value="1">Add</option><option value="-1">Subtract</option></select></div><div class="field"><label for="amt">Amount</label><input id="amt" type="number" value="30" min="0" step="1" inputmode="numeric"></div></div>
  <div class="field"><label for="unit">Unit</label><select id="unit"><option value="d">Days</option><option value="w">Weeks</option><option value="m">Months</option><option value="y">Years</option></select></div>
</div>
<div class="result"><div id="out" aria-live="polite"></div><div class="err" id="err" role="alert"></div></div>''',
    js=r'''
const pad=n=>String(n).padStart(2,'0');
const isoLocal=d=>d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate());
const parse=v=>{const m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(v||'');return m?new Date(Date.UTC(+m[1],+m[2]-1,+m[3])):null};
const dim=(y,m)=>new Date(Date.UTC(y,m+1,0)).getUTCDate();
const longDate=d=>d.toLocaleDateString(undefined,{weekday:'long',year:'numeric',month:'long',day:'numeric',timeZone:'UTC'});
function ymd(a,b){let y=b.getUTCFullYear()-a.getUTCFullYear(),m=b.getUTCMonth()-a.getUTCMonth(),d=b.getUTCDate()-a.getUTCDate();
  if(d<0){m--;const pm=b.getUTCMonth()===0?11:b.getUTCMonth()-1,py=b.getUTCMonth()===0?b.getUTCFullYear()-1:b.getUTCFullYear();d+=dim(py,pm)}
  if(m<0){y--;m+=12}return{y,m,d}}
function weekdays(a,b){let n=0;for(let t=a.getTime();t<b.getTime();t+=864e5){const w=new Date(t).getUTCDay();if(w!==0&&w!==6)n++}return n}
function addMonths(d,n){const y=d.getUTCFullYear(),m=d.getUTCMonth()+n,day=d.getUTCDate();const ty=y+Math.floor(m/12),tm=((m%12)+12)%12;return new Date(Date.UTC(ty,tm,Math.min(day,dim(ty,tm))))}
let mode='diff';
function stat(v,l){return '<div class="stat"><b>'+v+'</b><span>'+l+'</span></div>'}
function calc(){
  const out=$('out'),err=$('err');err.textContent='';out.innerHTML='';
  if(mode==='diff'){
    let a=parse($('d1').value),b=parse($('d2').value);
    if(!a||!b){err.textContent='Choose both dates.';return}
    let note='';if(b<a){[a,b]=[b,a];note='The end date is before the start date, so the dates were swapped for the calculation.'}
    const days=Math.round((b-a)/864e5),r=ymd(a,b),w=Math.floor(days/7);
    out.innerHTML='<div class="result-row primary"><span class="label">Difference</span><span class="value">'+r.y+'y '+r.m+'m '+r.d+'d</span></div><div class="stat-grid">'+
      stat(days.toLocaleString(),'total days')+stat(w+' wk '+(days%7)+' d','weeks and days')+stat(weekdays(a,b).toLocaleString(),'weekdays (Mon–Fri)')+stat((r.y*12+r.m)+' mo '+r.d+' d','months and days')+'</div>'+
      (note?'<p class="mini-note">'+note+'</p>':'')+'<p class="mini-note">Weekdays count the start date and exclude the end date. Public holidays are not removed.</p>';
  }else{
    const s=parse($('d3').value),n=parseInt($('amt').value,10);
    if(!s){err.textContent='Choose a start date.';return}
    if(!Number.isFinite(n)||n<0){err.textContent='Enter a whole number of 0 or more.';return}
    const sign=+$('op').value,u=$('unit').value;let r;
    if(u==='d'||u==='w')r=new Date(s.getTime()+sign*n*(u==='w'?7:1)*864e5);else r=addMonths(s,sign*n*(u==='y'?12:1));
    out.innerHTML='<div class="result-row primary"><span class="label">'+(sign>0?'Result':'Result')+'</span><span class="value" id="res">'+longDate(r)+'</span></div><p class="mini-note">'+r.toISOString().slice(0,10)+'. When a month is shorter, the date moves to its last day (31 Jan + 1 month = end of February).</p>';
  }
}
document.querySelectorAll('#mode button').forEach(b=>b.onclick=()=>{mode=b.dataset.m;document.querySelectorAll('#mode button').forEach(x=>x.classList.toggle('active',x===b));$('p-diff').hidden=mode!=='diff';$('p-add').hidden=mode!=='add';calc()});
['d1','d2','d3','op','amt','unit'].forEach(id=>$(id).addEventListener('input',calc));
$('swap').onclick=()=>{const t=$('d1').value;$('d1').value=$('d2').value;$('d2').value=t;calc()};
$('today1').onclick=()=>{$('d1').value=isoLocal(new Date());calc()};
const now=new Date(),later=new Date(now.getTime()+30*864e5);
$('d1').value=isoLocal(now);$('d2').value=isoLocal(later);$('d3').value=isoLocal(now);calc();
''',
    about='''<p>For the gap between two dates, the calculator works out whole years, then whole months, then the days left over, and also shows the total number of days. Dates are handled as calendar dates, so daylight saving changes never add or remove a day.</p>
<p>When you add or subtract months or years, the day of the month is kept where possible. If the target month is shorter, the result moves to that month's last day.</p>''',
    faq=[('Does the calculator include the end date?', 'The total days figure is the difference between the two dates, so 1 January to 2 January is 1 day. The weekday count includes the start date and excludes the end date.'),
         ('Does it remove public holidays?', 'No. Weekdays are Monday to Friday only, because holidays differ by country and region.'),
         ('Are my dates sent anywhere?', 'No. The calculation runs in your browser and nothing is uploaded.')]))

# ---------------------------------------------------------------- Discount calculator
SPECS.append(dict(
    slug='discount-calculator', cat='calculators', name='Discount Calculator',
    title='Discount Calculator: Sale Price, Savings and Percent Off',
    h1='Discount Calculator',
    desc='Work out the sale price after one or two discounts, add tax, or find the percentage off from an original and sale price.',
    lede='See your final price and how much you save, or work out the percent off.',
    ui=r'''<div class="toggle-row" id="mode"><button type="button" data-m="price" class="active">Find the sale price</button><button type="button" data-m="pct">Find the percent off</button></div>
<div id="p-price">
  <div class="field-row"><div class="field"><label for="orig">Original price</label><input id="orig" type="number" value="200" min="0" step="any" inputmode="decimal"></div><div class="field"><label for="d1">Discount (%)</label><input id="d1" type="number" value="25" min="0" max="100" step="any" inputmode="decimal"></div></div>
  <div class="field-row"><div class="field"><label for="d2">Extra discount (%) <small>optional</small></label><input id="d2" type="number" value="" min="0" max="100" step="any" inputmode="decimal" placeholder="0"></div><div class="field"><label for="tax">Sales tax (%) <small>optional</small></label><input id="tax" type="number" value="" min="0" step="any" inputmode="decimal" placeholder="0"></div></div>
</div>
<div id="p-pct" hidden><div class="field-row"><div class="field"><label for="o2">Original price</label><input id="o2" type="number" value="80" min="0" step="any" inputmode="decimal"></div><div class="field"><label for="s2">Sale price</label><input id="s2" type="number" value="60" min="0" step="any" inputmode="decimal"></div></div></div>
<div class="result"><div id="out" aria-live="polite"></div><div class="err" id="err" role="alert"></div></div>''',
    js=r'''
let mode='price';
const num=id=>{const v=parseFloat($(id).value);return Number.isFinite(v)?v:0};
const row=(l,v,p)=>'<div class="result-row'+(p?' primary':'')+'"><span class="label">'+l+'</span><span class="value">'+v+'</span></div>';
function calc(){
  const out=$('out'),err=$('err');err.textContent='';out.innerHTML='';
  if(mode==='price'){
    const o=num('orig'),a=num('d1'),b=num('d2'),t=num('tax');
    if(o<0||a<0||b<0||t<0||a>100||b>100){err.textContent='Enter a price of 0 or more and discounts between 0 and 100.';return}
    const after=o*(1-a/100)*(1-b/100),save=o-after,eff=o?save/o*100:0,total=after*(1+t/100);
    out.innerHTML=row('Price after discount',fmt(after),true)+row('You save',fmt(save)+' ('+fmt(eff)+'%)')+(t?row('Tax',fmt(after*t/100))+row('Total with tax',fmt(total)):'');
  }else{
    const o=num('o2'),s=num('s2');
    if(o<=0){err.textContent='Original price must be more than 0.';return}
    if(s<0){err.textContent='Sale price cannot be negative.';return}
    const save=o-s,pct=save/o*100;
    out.innerHTML=row(pct>=0?'Percent off':'Price increase',fmt(Math.abs(pct))+'%',true)+row(pct>=0?'You save':'Extra cost',fmt(Math.abs(save)));
  }
}
document.querySelectorAll('#mode button').forEach(b=>b.onclick=()=>{mode=b.dataset.m;document.querySelectorAll('#mode button').forEach(x=>x.classList.toggle('active',x===b));$('p-price').hidden=mode!=='price';$('p-pct').hidden=mode!=='pct';calc()});
['orig','d1','d2','tax','o2','s2'].forEach(id=>$(id).addEventListener('input',calc));calc();
''',
    about='''<p>A discount of <strong>d%</strong> leaves you paying <strong>price × (1 − d/100)</strong>. When there is an extra discount, the second percentage applies to the already reduced price, so 25% followed by 10% is a 32.5% saving, not 35%.</p>
<p>To find the percent off from two prices, divide the difference by the original price: <strong>(original − sale) ÷ original × 100</strong>.</p>''',
    faq=[('Why is 25% plus 10% not 35% off?', 'The second discount is taken from the reduced price. 200 becomes 150 after 25%, then 135 after another 10%, which is 32.5% off overall.'),
         ('Is tax added before or after the discount?', 'Most shops apply tax to the discounted price, which is how this calculator does it. Check your local rules if you need to be exact.'),
         ('Can I use it for price increases?', 'Yes. In the percent mode, a sale price higher than the original shows as a price increase.')]))

# ---------------------------------------------------------------- Salary calculator
SPECS.append(dict(
    slug='salary-calculator', cat='calculators', name='Salary Calculator',
    title='Salary Calculator: Hourly, Daily, Weekly, Monthly and Yearly Pay',
    h1='Salary Calculator',
    desc='Convert any pay rate between hourly, daily, weekly, bi-weekly, monthly and annual. Set your own hours and weeks. Free and private.',
    lede='Turn one pay figure into every other pay period, using your own working hours.',
    ui=r'''<div class="field-row"><div class="field"><label for="amount">Pay amount</label><input id="amount" type="number" value="25" min="0" step="any" inputmode="decimal"></div><div class="field"><label for="per">Paid per</label><select id="per"><option value="hour">Hour</option><option value="day">Day</option><option value="week">Week</option><option value="biweek">Two weeks</option><option value="month">Month</option><option value="year">Year</option></select></div></div>
<div class="field-row"><div class="field"><label for="hpw">Hours per week</label><input id="hpw" type="number" value="40" min="1" max="168" step="any" inputmode="decimal"></div><div class="field"><label for="dpw">Days per week</label><input id="dpw" type="number" value="5" min="1" max="7" step="any" inputmode="decimal"></div></div>
<div class="field-row"><div class="field"><label for="wpy">Paid weeks per year</label><input id="wpy" type="number" value="52" min="1" max="53" step="any" inputmode="decimal"></div><div class="field"><label for="cur">Currency symbol <small>optional</small></label><input id="cur" type="text" value="" maxlength="4" placeholder="$"></div></div>
<div class="result"><div id="out" aria-live="polite"></div><div class="err" id="err" role="alert"></div></div>''',
    js=r'''
const g=id=>parseFloat($(id).value);
function calc(){
  const err=$('err'),out=$('out');err.textContent='';out.innerHTML='';
  const a=g('amount'),hpw=g('hpw'),dpw=g('dpw'),wpy=g('wpy'),per=$('per').value,c=$('cur').value.trim();
  if(![a,hpw,dpw,wpy].every(Number.isFinite)||a<0||hpw<=0||dpw<=0||wpy<=0){err.textContent='Enter positive numbers for hours, days and weeks, and a pay amount of 0 or more.';return}
  const toYear={hour:hpw*wpy,day:dpw*wpy,week:wpy,biweek:wpy/2,month:12,year:1}[per];
  const year=a*toYear,hour=year/(hpw*wpy),rows=[['Hourly',hour],['Daily',hour*hpw/dpw],['Weekly',year/wpy],['Every two weeks',year/wpy*2],['Monthly',year/12],['Annual',year]];
  out.innerHTML=rows.map((r,i)=>'<div class="result-row'+(i===5?' primary':'')+'"><span class="label">'+r[0]+'</span><span class="value">'+esc(c)+fmt(r[1])+'</span></div>').join('')+
   '<p class="mini-note">These are gross figures before tax and deductions. Monthly pay is the annual amount divided by 12.</p>';
}
['amount','per','hpw','dpw','wpy','cur'].forEach(id=>$(id).addEventListener('input',calc));calc();
''',
    about='''<p>Your pay is first converted to a yearly figure using the hours, days and paid weeks you enter, then that yearly figure is divided back into every other period. For example, 25 per hour at 40 hours a week for 52 weeks is 52,000 a year, 4,333.33 a month and 1,000 a week.</p>
<p>Change the hours or weeks to match part-time work, unpaid holidays or a four-day week. The results are gross pay. For take-home pay, use the income tax calculator with your own tax brackets.</p>''',
    faq=[('Is this gross or net pay?', 'Gross. Tax, insurance and other deductions are not subtracted. The income tax calculator can estimate tax from brackets you enter.'),
         ('Why is monthly pay not weekly pay times four?', 'A year has about 4.33 weeks per month, not 4. This calculator uses annual pay divided by 12.'),
         ('Can I use another currency?', 'Yes. The numbers are the same in any currency; the symbol box only adds a label to the results.')]))

# ---------------------------------------------------------------- Income tax calculator
SPECS.append(dict(
    slug='income-tax-calculator', cat='calculators', name='Income Tax Calculator',
    title='Income Tax Calculator with Your Own Brackets',
    h1='Income Tax Calculator',
    desc='Estimate progressive income tax from any set of tax brackets. Enter your own slabs, see tax per bracket, effective rate and take-home pay.',
    lede='Enter your country’s tax brackets and your income to see tax by slab, your effective rate and take-home pay.',
    ui=r'''<div class="field-row"><div class="field"><label for="inc">Annual income</label><input id="inc" type="number" value="100000" min="0" step="any" inputmode="decimal"></div><div class="field"><label for="ded">Deduction or allowance <small>optional</small></label><input id="ded" type="number" value="0" min="0" step="any" inputmode="decimal"></div></div>
<p class="mini-note" style="margin:0 0 8px"><strong>The brackets below are an example only.</strong> Replace them with the current slabs for your country and tax year.</p>
<table class="tbl" id="brk"><thead><tr><th>Income up to</th><th>Rate (%)</th><th></th></tr></thead><tbody></tbody></table>
<div class="action-row"><button type="button" class="secondary-btn" id="add">Add bracket</button><button type="button" class="secondary-btn" id="reset">Reset example</button></div>
<div class="result"><div id="out" aria-live="polite"></div><div class="err" id="err" role="alert"></div></div>''',
    js=r'''
const EX=[[10000,0],[40000,10],[90000,20],[null,30]];
function addRow(up,rate){const tr=document.createElement('tr');tr.innerHTML='<td><input class="up" type="number" min="0" step="any" inputmode="decimal" placeholder="No limit" aria-label="Income up to"></td><td><input class="rt" type="number" min="0" max="100" step="any" inputmode="decimal" aria-label="Rate percent"></td><td><button type="button" class="secondary-btn rm" aria-label="Remove bracket">×</button></td>';
  tr.querySelector('.up').value=up==null?'':up;tr.querySelector('.rt').value=rate;tr.querySelector('.rm').onclick=()=>{tr.remove();calc()};tr.addEventListener('input',calc);$('brk').tBodies[0].appendChild(tr)}
function load(){$('brk').tBodies[0].innerHTML='';EX.forEach(r=>addRow(r[0],r[1]))}
function calc(){
  const err=$('err'),out=$('out');err.textContent='';out.innerHTML='';
  const inc=parseFloat($('inc').value),ded=parseFloat($('ded').value)||0;
  if(!Number.isFinite(inc)||inc<0){err.textContent='Enter an income of 0 or more.';return}
  const rows=[...$('brk').tBodies[0].rows].map(r=>({up:r.querySelector('.up').value===''?Infinity:parseFloat(r.querySelector('.up').value),rate:parseFloat(r.querySelector('.rt').value)}));
  if(!rows.length){err.textContent='Add at least one bracket.';return}
  if(rows.some(r=>!Number.isFinite(r.rate)||r.rate<0||r.rate>100||Number.isNaN(r.up))){err.textContent='Every bracket needs a rate between 0 and 100.';return}
  for(let i=1;i<rows.length;i++)if(!(rows[i].up>rows[i-1].up)){err.textContent='Brackets must go from lowest to highest, and only the last can have no limit.';return}
  const ti=Math.max(0,inc-ded);let prev=0,tax=0,marg=rows[0].rate,lines=[];
  rows.forEach(r=>{const part=Math.max(0,Math.min(ti,r.up)-prev);if(part>0){marg=r.rate}tax+=part*r.rate/100;lines.push('<tr><td>'+fmt(prev,0)+' – '+(r.up===Infinity?'no limit':fmt(r.up,0))+'</td><td>'+fmt(r.rate)+'%</td><td>'+fmt(part)+'</td><td>'+fmt(part*r.rate/100)+'</td></tr>');prev=r.up});
  out.innerHTML='<div class="result-row primary"><span class="label">Estimated tax</span><span class="value" id="tax">'+fmt(tax)+'</span></div>'+
   '<div class="result-row"><span class="label">Take-home pay</span><span class="value" id="net">'+fmt(inc-tax)+'</span></div>'+
   '<div class="result-row"><span class="label">Taxable income</span><span class="value">'+fmt(ti)+'</span></div>'+
   '<div class="result-row"><span class="label">Effective tax rate</span><span class="value" id="eff">'+fmt(inc?tax/inc*100:0)+'%</span></div>'+
   '<div class="result-row"><span class="label">Marginal rate</span><span class="value">'+fmt(marg)+'%</span></div>'+
   '<table class="tbl" style="margin-top:16px"><thead><tr><th>Bracket</th><th>Rate</th><th>Taxed amount</th><th>Tax</th></tr></thead><tbody>'+lines.join('')+'</tbody></table>'+
   '<p class="mini-note">Only the part of income inside each bracket is taxed at that bracket’s rate. This is an estimate and ignores credits, surcharges and other rules.</p>';
}
$('add').onclick=()=>{addRow(null,0);calc()};$('reset').onclick=()=>{load();calc()};['inc','ded'].forEach(id=>$(id).addEventListener('input',calc));
load();calc();
''',
    about='''<p>Most countries use progressive tax: income is split into slices, and each slice is taxed at its own rate. Enter the upper limit of each slice and its rate. Leave the last limit empty for “no limit”. The calculator taxes only the part of your income that falls in each slice, adds them up, and reports your effective rate (total tax divided by income) and marginal rate (the rate on your next unit of income).</p>
<p>Tax rules change every year and differ by country, so this tool does not ship with official slabs. Copy the current brackets from your tax authority’s website. The pre-filled brackets are only an example.</p>''',
    faq=[('Why are no official tax slabs included?', 'Slabs change each year and vary by country, state and filing status. Entering your own keeps the result accurate and avoids showing outdated rates.'),
         ('What is the difference between effective and marginal rate?', 'The effective rate is your total tax as a share of income. The marginal rate is the rate charged on the last slice of your income.'),
         ('Does it include tax credits or social contributions?', 'No. It estimates tax from brackets and one optional deduction. For a filing, use official tools or an accountant.')]))

# ---------------------------------------------------------------- Business expense calculator
SPECS.append(dict(
    slug='business-expense-calculator', cat='business', name='Business Expense Calculator',
    title='Business Expense Calculator: Monthly, Annual and One-Time Costs',
    h1='Business Expense Calculator',
    desc='List your business expenses, mark them monthly, yearly or one-time, and see monthly cost, annual cost, first-year total and a category breakdown. Export to CSV.',
    lede='Add your costs and see what your business spends per month, per year and in its first year.',
    ui=r'''<table class="tbl" id="exp"><thead><tr><th>Expense</th><th>Category</th><th>Amount</th><th>Frequency</th><th></th></tr></thead><tbody></tbody></table>
<datalist id="cats"><option>Rent</option><option>Software</option><option>Equipment</option><option>Marketing</option><option>Salaries</option><option>Utilities</option><option>Travel</option><option>Professional fees</option></datalist>
<div class="action-row"><button type="button" class="secondary-btn" id="add">Add expense</button><button type="button" class="secondary-btn" id="csv">Download CSV</button><button type="button" class="secondary-btn" id="clear">Clear all</button></div>
<div class="result"><div id="out" aria-live="polite"></div><div class="err" id="err" role="alert"></div></div>''',
    js=r'''
function addRow(n,c,a,f){const tr=document.createElement('tr');tr.innerHTML='<td><input class="n" type="text" placeholder="e.g. Office rent" aria-label="Expense"></td><td><input class="c" type="text" list="cats" placeholder="Category" aria-label="Category"></td><td><input class="a" type="number" min="0" step="any" inputmode="decimal" aria-label="Amount"></td><td><select class="f" aria-label="Frequency"><option value="m">Monthly</option><option value="y">Yearly</option><option value="o">One-time</option></select></td><td><button type="button" class="secondary-btn rm" aria-label="Remove expense">×</button></td>';
  tr.querySelector('.n').value=n||'';tr.querySelector('.c').value=c||'';tr.querySelector('.a').value=a==null?'':a;tr.querySelector('.f').value=f||'m';
  tr.querySelector('.rm').onclick=()=>{tr.remove();calc()};tr.addEventListener('input',calc);$('exp').tBodies[0].appendChild(tr)}
function data(){return [...$('exp').tBodies[0].rows].map(r=>({n:r.querySelector('.n').value.trim(),c:r.querySelector('.c').value.trim()||'Uncategorised',a:parseFloat(r.querySelector('.a').value),f:r.querySelector('.f').value})).filter(x=>Number.isFinite(x.a))}
function calc(){
  const err=$('err'),out=$('out');err.textContent='';out.innerHTML='';
  const d=data();if(d.some(x=>x.a<0)){err.textContent='Amounts cannot be negative.';return}
  let mo=0,one=0;const by={};
  d.forEach(x=>{if(x.f==='o'){one+=x.a;by[x.c]=(by[x.c]||0)+x.a}else{const m=x.f==='y'?x.a/12:x.a;mo+=m;by[x.c]=(by[x.c]||0)+m*12}});
  const yr=mo*12,total=yr+one;
  if(!d.length){out.innerHTML='<p class="mini-note">Add an expense with an amount to see totals.</p>';return}
  out.innerHTML='<div class="result-row primary"><span class="label">Monthly recurring cost</span><span class="value" id="mo">'+fmt(mo)+'</span></div>'+
   '<div class="result-row"><span class="label">Annual recurring cost</span><span class="value" id="yr">'+fmt(yr)+'</span></div>'+
   '<div class="result-row"><span class="label">One-time costs</span><span class="value" id="one">'+fmt(one)+'</span></div>'+
   '<div class="result-row"><span class="label">First-year total</span><span class="value" id="fy">'+fmt(total)+'</span></div>'+
   '<table class="tbl" style="margin-top:16px"><thead><tr><th>Category</th><th>First-year cost</th><th>Share</th></tr></thead><tbody>'+
   Object.keys(by).sort((a,b)=>by[b]-by[a]).map(k=>'<tr><td>'+esc(k)+'</td><td>'+fmt(by[k])+'</td><td>'+fmt(total?by[k]/total*100:0,1)+'%</td></tr>').join('')+'</tbody></table>';
}
$('add').onclick=()=>{addRow();calc()};
$('clear').onclick=()=>{$('exp').tBodies[0].innerHTML='';calc()};
$('csv').onclick=()=>{const d=data();if(!d.length){$('err').textContent='Nothing to export yet.';return}
  const q=s=>'"'+String(s).replace(/"/g,'""')+'"';download('business-expenses.csv',['Expense,Category,Amount,Frequency'].concat(d.map(x=>[q(x.n),q(x.c),x.a,{m:'Monthly',y:'Yearly',o:'One-time'}[x.f]].join(','))).join('\n'),'text/csv')};
addRow('Office rent','Rent',1200,'m');addRow('Software subscriptions','Software',240,'y');addRow('Laptop','Equipment',1500,'o');calc();
''',
    about='''<p>Monthly expenses count as they are. Yearly expenses are divided by 12 to get a monthly equivalent. One-time costs are kept apart, so they do not inflate your regular monthly figure. The first-year total is twelve months of recurring cost plus every one-time cost.</p>
<p>Use the category column to see where the money goes. The table ranks categories by their first-year cost and share of the total. Your list is not stored anywhere; download the CSV if you want to keep it.</p>''',
    faq=[('Is my expense list saved?', 'No. Everything stays on the page and disappears when you close it. Use Download CSV to keep a copy.'),
         ('Why are one-time costs separate?', 'A laptop or a licence fee is not a monthly cost. Keeping it separate shows your true running cost, while the first-year total still includes it.'),
         ('Can I use any currency?', 'Yes. The calculator only adds numbers, so the currency is up to you.')]))

# ---------------------------------------------------------------- URL encoder / decoder
SPECS.append(dict(
    slug='url-encoder-decoder', cat='developer', name='URL Encoder / Decoder',
    title='URL Encoder and Decoder: Percent-Encode Text Online',
    h1='URL Encoder / Decoder',
    desc='Encode or decode URLs and query strings with percent-encoding. Choose component or full-URL mode. Runs in your browser.',
    lede='Percent-encode text for safe use in a URL, or decode an encoded string back to readable text.',
    ui=r'''<div class="field"><label for="inp">Input</label><textarea id="inp" class="mono" spellcheck="false">https://example.com/search?q=café & tea&lang=en</textarea></div>
<div class="action-row"><button type="button" class="primary-btn" id="enc">Encode component</button><button type="button" class="secondary-btn" id="dec">Decode component</button><button type="button" class="secondary-btn" id="encu">Encode full URL</button><button type="button" class="secondary-btn" id="decu">Decode full URL</button></div>
<div class="field" style="margin-top:18px"><label for="res">Result</label><textarea id="res" class="mono" readonly spellcheck="false"></textarea></div>
<div class="action-row"><button type="button" class="secondary-btn" data-copy="res">Copy result</button><button type="button" class="secondary-btn" id="use">Use result as input</button><button type="button" class="secondary-btn" id="clr">Clear</button></div>
<div class="err" id="err" role="alert"></div>''',
    js=r'''
function run(fn){const err=$('err');err.textContent='';try{$('res').value=fn($('inp').value)}catch(e){$('res').value='';err.textContent='This text is not valid percent-encoding (a % sign is not followed by two hex digits, or the bytes are not valid UTF-8).'}}
$('enc').onclick=()=>run(encodeURIComponent);$('dec').onclick=()=>run(decodeURIComponent);
$('encu').onclick=()=>run(encodeURI);$('decu').onclick=()=>run(decodeURI);
$('use').onclick=()=>{$('inp').value=$('res').value;$('res').value=''};$('clr').onclick=()=>{$('inp').value='';$('res').value='';$('err').textContent=''};
''',
    about='''<p>URLs can only contain a limited set of characters. Anything else, such as spaces, accents or symbols, is replaced by a percent sign and the character’s UTF-8 bytes in hex. A space becomes <code>%20</code>, and “é” becomes <code>%C3%A9</code>.</p>
<p><strong>Component</strong> mode encodes everything except letters, digits and <code>- _ . ! ~ * ' ( )</code>, which is right for a single query value or path segment. <strong>Full URL</strong> mode leaves characters that give a URL its structure (<code>: / ? # &amp; =</code>) alone, so use it on a whole address.</p>''',
    faq=[('Which mode should I use for a query parameter value?', 'Component mode. It also encodes &amp;, = and ?, which would otherwise break the query string.'),
         ('Why does decoding show an error?', 'The text contains a % that is not followed by two hex digits, or the encoded bytes are not valid UTF-8.'),
         ('Is a plus sign a space?', 'Only in form-encoded data. Percent-encoding uses %20 for a space, and this tool does not treat + as a space.')]))

# ---------------------------------------------------------------- Hash generator
SPECS.append(dict(
    slug='hash-generator', cat='developer', name='Hash Generator',
    title='Hash Generator: MD5, SHA-1, SHA-256, SHA-512 Online',
    h1='Hash Generator',
    desc='Generate MD5, SHA-1, SHA-256, SHA-384 and SHA-512 hashes of any text instantly. Your text never leaves your browser.',
    lede='Type or paste text to get its MD5, SHA-1, SHA-256, SHA-384 and SHA-512 hashes.',
    ui=r'''<div class="field"><label for="inp">Text to hash</label><textarea id="inp" class="mono" spellcheck="false">abc</textarea></div>
<label style="display:flex;gap:8px;align-items:center;margin-bottom:6px"><input type="checkbox" id="upper"> Uppercase hex</label>
<div id="out"></div>
<p class="mini-note">MD5 and SHA-1 are broken for security use. Use them only for checksums and compatibility. Prefer SHA-256 or stronger.</p>''',
    js=r'''
const hex=b=>Array.from(b,x=>x.toString(16).padStart(2,'0')).join('');
function md5(bytes){const S=[7,12,17,22,7,12,17,22,7,12,17,22,7,12,17,22,5,9,14,20,5,9,14,20,5,9,14,20,5,9,14,20,4,11,16,23,4,11,16,23,4,11,16,23,4,11,16,23,6,10,15,21,6,10,15,21,6,10,15,21,6,10,15,21],K=[];
  for(let i=0;i<64;i++)K[i]=Math.floor(Math.abs(Math.sin(i+1))*4294967296)>>>0;
  let a0=0x67452301,b0=0xefcdab89,c0=0x98badcfe,d0=0x10325476;const l=bytes.length,n=((l+8)>>6)+1,buf=new Uint8Array(n*64);buf.set(bytes);buf[l]=0x80;
  const dv=new DataView(buf.buffer);dv.setUint32(n*64-8,(l*8)>>>0,true);dv.setUint32(n*64-4,Math.floor(l*8/4294967296),true);
  for(let i=0;i<n;i++){const M=[];for(let j=0;j<16;j++)M[j]=dv.getUint32(i*64+j*4,true);let A=a0,B=b0,C=c0,D=d0;
    for(let j=0;j<64;j++){let F,g;if(j<16){F=(B&C)|(~B&D);g=j}else if(j<32){F=(D&B)|(~D&C);g=(5*j+1)%16}else if(j<48){F=B^C^D;g=(3*j+5)%16}else{F=C^(B|~D);g=(7*j)%16}
      F=(F+A+K[j]+M[g])>>>0;A=D;D=C;C=B;B=(B+((F<<S[j])|(F>>>(32-S[j]))))>>>0}
    a0=(a0+A)>>>0;b0=(b0+B)>>>0;c0=(c0+C)>>>0;d0=(d0+D)>>>0}
  const o=new DataView(new ArrayBuffer(16));[a0,b0,c0,d0].forEach((v,i)=>o.setUint32(i*4,v,true));return hex(new Uint8Array(o.buffer))}
function sha1(bytes){const l=bytes.length,n=((l+8)>>6)+1,buf=new Uint8Array(n*64);buf.set(bytes);buf[l]=0x80;const dv=new DataView(buf.buffer);dv.setUint32(n*64-8,Math.floor(l*8/4294967296));dv.setUint32(n*64-4,(l*8)>>>0);
  let h0=0x67452301,h1=0xEFCDAB89,h2=0x98BADCFE,h3=0x10325476,h4=0xC3D2E1F0;const w=new Array(80);
  for(let i=0;i<n;i++){for(let t=0;t<16;t++)w[t]=dv.getUint32(i*64+t*4);for(let t=16;t<80;t++){const x=w[t-3]^w[t-8]^w[t-14]^w[t-16];w[t]=(x<<1)|(x>>>31)}
    let a=h0,b=h1,c=h2,d=h3,e=h4;for(let t=0;t<80;t++){let f,k;if(t<20){f=(b&c)|(~b&d);k=0x5A827999}else if(t<40){f=b^c^d;k=0x6ED9EBA1}else if(t<60){f=(b&c)|(b&d)|(c&d);k=0x8F1BBCDC}else{f=b^c^d;k=0xCA62C1D6}
      const tmp=(((a<<5)|(a>>>27))+f+e+k+w[t])>>>0;e=d;d=c;c=(b<<30)|(b>>>2);b=a;a=tmp}
    h0=(h0+a)>>>0;h1=(h1+b)>>>0;h2=(h2+c)>>>0;h3=(h3+d)>>>0;h4=(h4+e)>>>0}
  return [h0,h1,h2,h3,h4].map(v=>v.toString(16).padStart(8,'0')).join('')}
const P=[];for(let n=2;P.length<64;n++)if(P.every(p=>n%p))P.push(n);
const K256=P.map(p=>Math.floor((Math.cbrt(p)%1)*4294967296)>>>0),H256=P.slice(0,8).map(p=>Math.floor((Math.sqrt(p)%1)*4294967296)>>>0);
function sha256(bytes){const l=bytes.length,n=((l+8)>>6)+1,buf=new Uint8Array(n*64);buf.set(bytes);buf[l]=0x80;const dv=new DataView(buf.buffer);dv.setUint32(n*64-8,Math.floor(l*8/4294967296));dv.setUint32(n*64-4,(l*8)>>>0);
  const H=H256.slice(),w=new Array(64),rr=(x,s)=>(x>>>s)|(x<<(32-s));
  for(let i=0;i<n;i++){for(let t=0;t<16;t++)w[t]=dv.getUint32(i*64+t*4);for(let t=16;t<64;t++){const s0=rr(w[t-15],7)^rr(w[t-15],18)^(w[t-15]>>>3),s1=rr(w[t-2],17)^rr(w[t-2],19)^(w[t-2]>>>10);w[t]=(w[t-16]+s0+w[t-7]+s1)>>>0}
    let[a,b,c,d,e,f,g,h]=H;for(let t=0;t<64;t++){const S1=rr(e,6)^rr(e,11)^rr(e,25),ch=(e&f)^(~e&g),t1=(h+S1+ch+K256[t]+w[t])>>>0,S0=rr(a,2)^rr(a,13)^rr(a,22),mj=(a&b)^(a&c)^(b&c),t2=(S0+mj)>>>0;h=g;g=f;f=e;e=(d+t1)>>>0;d=c;c=b;b=a;a=(t1+t2)>>>0}
    [a,b,c,d,e,f,g,h].forEach((v,j)=>H[j]=(H[j]+v)>>>0)}
  return H.map(v=>v.toString(16).padStart(8,'0')).join('')}
const enc=new TextEncoder(),canSubtle=!!(window.crypto&&crypto.subtle);
async function digest(alg,bytes){return hex(new Uint8Array(await crypto.subtle.digest(alg,bytes)))}
async function render(){
  const bytes=enc.encode($('inp').value),up=$('upper').checked,f=s=>up?s.toUpperCase():s;
  const rows=[['MD5',md5(bytes)],['SHA-1',sha1(bytes)],['SHA-256',sha256(bytes)]];
  if(canSubtle){rows.push(['SHA-384',await digest('SHA-384',bytes)],['SHA-512',await digest('SHA-512',bytes)])}
  $('out').innerHTML=rows.map((r,i)=>'<div style="margin-top:12px"><label>'+r[0]+'</label><div class="copy-row"><code id="h'+i+'">'+f(r[1])+'</code><button type="button" class="secondary-btn" data-copy="h'+i+'">Copy</button></div></div>').join('')+(canSubtle?'':'<p class="mini-note">SHA-384 and SHA-512 need a secure (HTTPS) page, so they are hidden here.</p>');
}
$('inp').addEventListener('input',render);$('upper').addEventListener('change',render);render();
''',
    about='''<p>A hash function turns any input into a fixed-length fingerprint. The same text always gives the same hash, and even a tiny change gives a completely different one. Hashes are one-way: you cannot recover the text from the hash.</p>
<p>Your text is converted to UTF-8 bytes and hashed in your browser. Nothing is sent to a server. Use hashes to check that two files or strings match, to create cache keys, or to compare against a published checksum. Do not use plain MD5 or SHA-1 to store passwords.</p>''',
    faq=[('Is my text uploaded?', 'No. All hashing happens in your browser.'),
         ('Why are MD5 and SHA-1 marked as weak?', 'Attackers can create different inputs with the same MD5 or SHA-1 hash, so they should not be used for signatures or security. They are still fine for non-security checksums.'),
         ('Can I hash a file?', 'This tool hashes text only. Trailing spaces and line breaks count, so check them if your hash differs from another tool.')]))

# ---------------------------------------------------------------- Word counter
SPECS.append(dict(
    slug='word-counter', cat='website', name='Word Counter',
    title='Word Counter: Count Words, Characters, Sentences and Reading Time',
    h1='Word Counter',
    desc='Count words, characters, sentences, paragraphs and lines as you type. See reading time, speaking time and the most used words.',
    lede='Paste or type your text to count words and characters, and see how long it takes to read.',
    ui=r'''<div class="field"><label for="txt">Your text</label><textarea id="txt" style="min-height:220px" placeholder="Start typing or paste your text here…"></textarea></div>
<div class="stat-grid" id="stats"></div>
<div id="kw"></div>
<div class="action-row"><button type="button" class="secondary-btn" data-copy="txt">Copy text</button><button type="button" class="secondary-btn" id="clr">Clear</button></div>''',
    js=r'''
const STOP=new Set('a an and are as at be but by for from had has have he her his i if in into is it its me my not of on or our she so that the their them they this to us was we were what when which who will with you your'.split(' '));
function render(){
  const t=$('txt').value,words=t.match(/[\p{L}\p{N}][\p{L}\p{N}'’-]*/gu)||[];
  const chars=[...t].length,noSp=[...t.replace(/\s/g,'')].length,sent=(t.match(/[^.!?]+[.!?]+(\s|$)|[^.!?]+$/g)||[]).filter(s=>/[\p{L}\p{N}]/u.test(s)).length;
  const paras=t.split(/\n\s*\n/).filter(p=>p.trim()).length,lines=t?t.split('\n').length:0;
  const mins=n=>n<1?'under 1 min':Math.round(n)+' min';
  const S=(v,l,id)=>'<div class="stat"><b'+(id?' id="'+id+'"':'')+'>'+v+'</b><span>'+l+'</span></div>';
  $('stats').innerHTML=S(words.length.toLocaleString(),'words','s-words')+S(chars.toLocaleString(),'characters','s-chars')+S(noSp.toLocaleString(),'characters, no spaces','s-nosp')+S(sent,'sentences','s-sent')+S(paras,'paragraphs','s-para')+S(lines,'lines','s-lines')+S(words.length?mins(words.length/200):'0 min','reading time','s-read')+S(words.length?mins(words.length/130):'0 min','speaking time','s-speak');
  const f={};words.forEach(w=>{const k=w.toLowerCase().replace(/^['’-]+|['’-]+$/g,'');if(k.length>2&&!STOP.has(k)&&!/^\d+$/.test(k))f[k]=(f[k]||0)+1});
  const top=Object.keys(f).sort((a,b)=>f[b]-f[a]||a.localeCompare(b)).slice(0,8);
  $('kw').innerHTML=top.length?'<h3 style="margin-top:22px">Most used words</h3><table class="tbl"><thead><tr><th>Word</th><th>Count</th><th>Density</th></tr></thead><tbody>'+top.map(k=>'<tr><td>'+esc(k)+'</td><td>'+f[k]+'</td><td>'+fmt(f[k]/words.length*100,1)+'%</td></tr>').join('')+'</tbody></table><p class="mini-note">Common filler words are left out.</p>':'';
}
$('txt').addEventListener('input',render);$('clr').onclick=()=>{$('txt').value='';render();$('txt').focus()};render();
''',
    about='''<p>A word is a run of letters or numbers, so “well-known” and “don’t” each count as one word. Characters are counted as visible symbols, with and without spaces. A sentence ends at a full stop, question mark or exclamation mark, and a paragraph is a block of text separated by a blank line.</p>
<p>Reading time assumes about 200 words per minute and speaking time about 130, which suit typical adult readers and a clear speaking pace. Your text is counted in your browser and is never uploaded.</p>''',
    faq=[('Is my text saved or sent anywhere?', 'No. The count runs in your browser and nothing is stored.'),
         ('How is reading time worked out?', 'Words divided by 200 words per minute. Speaking time uses 130 words per minute.'),
         ('Does it count words in any language?', 'It counts runs of letters and numbers in most languages. Languages written without spaces, such as Chinese or Japanese, will show lower word counts but accurate character counts.')]))

# ---------------------------------------------------------------- JSON compare
SPECS.append(dict(
    slug='json-compare', cat='developer', name='JSON Compare',
    title='JSON Compare: Find Differences Between Two JSON Documents',
    h1='JSON Compare',
    desc='Compare two JSON documents and see every added, removed and changed value with its path. Key order is ignored. Runs in your browser.',
    lede='Paste two JSON documents to see exactly what was added, removed or changed.',
    ui=r'''<div class="field-row"><div class="field"><label for="a">Original JSON</label><textarea id="a" class="mono" style="min-height:200px" spellcheck="false">{"name":"Ada","age":36,"tags":["math","code"],"address":{"city":"London"}}</textarea></div>
<div class="field"><label for="b">Changed JSON</label><textarea id="b" class="mono" style="min-height:200px" spellcheck="false">{"name":"Ada","age":37,"tags":["math","code","poet"],"address":{"city":"Paris","zip":"75001"}}</textarea></div></div>
<div class="action-row"><button type="button" class="primary-btn" id="go">Compare</button><button type="button" class="secondary-btn" id="swap">Swap sides</button></div>
<div class="err" id="err" role="alert"></div><div id="out" aria-live="polite"></div>''',
    js=r'''
const kind=v=>v===null?'null':Array.isArray(v)?'array':typeof v;
const path=(p,k)=>typeof k==='number'?p+'['+k+']':(/^[A-Za-z_$][\w$]*$/.test(k)?p+'.'+k:p+'['+JSON.stringify(k)+']');
function diff(a,b,p,o){const ka=kind(a),kb=kind(b);
  if(ka!==kb){o.push(['chg',p,a,b]);return}
  if(ka==='object'){const keys=[...new Set([...Object.keys(a),...Object.keys(b)])];keys.forEach(k=>{const q=path(p,k);if(!(k in a))o.push(['add',q,undefined,b[k]]);else if(!(k in b))o.push(['del',q,a[k],undefined]);else diff(a[k],b[k],q,o)})}
  else if(ka==='array'){const n=Math.max(a.length,b.length);for(let i=0;i<n;i++){const q=path(p,i);if(i>=a.length)o.push(['add',q,undefined,b[i]]);else if(i>=b.length)o.push(['del',q,a[i],undefined]);else diff(a[i],b[i],q,o)}}
  else if(a!==b)o.push(['chg',p,a,b])}
const show=v=>esc(JSON.stringify(v));
function run(){
  const err=$('err'),out=$('out');err.textContent='';out.innerHTML='';let a,b;
  try{a=JSON.parse($('a').value)}catch(e){err.textContent='Original JSON is not valid: '+e.message;return}
  try{b=JSON.parse($('b').value)}catch(e){err.textContent='Changed JSON is not valid: '+e.message;return}
  const o=[];diff(a,b,'$',o);
  if(!o.length){out.innerHTML='<div class="output-box" id="same">The two documents are identical.</div>';return}
  const c={add:0,del:0,chg:0};o.forEach(x=>c[x[0]]++);
  out.innerHTML='<div class="stat-grid"><div class="stat"><b class="diff-add" id="n-add">'+c.add+'</b><span>added</span></div><div class="stat"><b class="diff-del" id="n-del">'+c.del+'</b><span>removed</span></div><div class="stat"><b class="diff-chg" id="n-chg">'+c.chg+'</b><span>changed</span></div></div><div class="output-box" id="lines">'+
   o.map(x=>x[0]==='add'?'<span class="diff-add">+ '+esc(x[1])+': '+show(x[3])+'</span>':x[0]==='del'?'<span class="diff-del">− '+esc(x[1])+': '+show(x[2])+'</span>':'<span class="diff-chg">~ '+esc(x[1])+': '+show(x[2])+' → '+show(x[3])+'</span>').join('\n')+'</div>';
}
$('go').onclick=run;$('swap').onclick=()=>{const t=$('a').value;$('a').value=$('b').value;$('b').value=t;run()};run();
''',
    about='''<p>Both documents are parsed and compared value by value. Objects are matched by key, so the order of keys does not matter. Arrays are compared position by position, so inserting an item near the start will show later items as changed.</p>
<p>Each difference is listed with a path such as <code>$.address.city</code> or <code>$.tags[2]</code>, where <code>$</code> is the top level. A value is “added” if only the changed document has it, “removed” if only the original has it, and “changed” if both have it with different values or types.</p>''',
    faq=[('Does key order matter?', 'No. {"a":1,"b":2} and {"b":2,"a":1} are identical.'),
         ('How are arrays compared?', 'Item by item at the same position. If your arrays are lists where order does not matter, sort them first.'),
         ('Is my JSON uploaded?', 'No. Both documents are compared in your browser.')]))

# ---------------------------------------------------------------- XPath tester
SPECS.append(dict(
    slug='xpath-tester', cat='qa', name='XPath Tester',
    title='XPath Tester: Evaluate XPath Expressions on HTML or XML',
    h1='XPath Tester',
    desc='Paste HTML or XML, type an XPath expression and see the matching nodes instantly. Useful for test automation and scraping. Runs in your browser.',
    lede='Test XPath expressions against HTML or XML and see exactly which nodes match.',
    ui=r'''<div class="toggle-row" id="mode"><button type="button" data-m="html" class="active">HTML</button><button type="button" data-m="xml">XML</button></div>
<div class="field"><label for="src">Document</label><textarea id="src" class="mono" style="min-height:180px" spellcheck="false"><ul id="menu">
  <li class="item active">Home</li>
  <li class="item">About</li>
  <li class="item"><a href="/contact">Contact</a></li>
</ul></textarea></div>
<div class="field"><label for="xp">XPath expression</label><input id="xp" class="mono" type="text" value="//li[@class='item active']" spellcheck="false" autocomplete="off"></div>
<div class="action-row"><button type="button" class="primary-btn" id="go">Evaluate</button></div>
<div class="err" id="err" role="alert"></div><div id="out" aria-live="polite"></div>''',
    js=r'''
let mode='html';
const NT={1:'element',2:'attribute',3:'text',4:'cdata',7:'processing instruction',8:'comment',9:'document'};
function run(){
  const err=$('err'),out=$('out');err.textContent='';out.innerHTML='';
  const xp=$('xp').value.trim();if(!xp){err.textContent='Enter an XPath expression.';return}
  const doc=new DOMParser().parseFromString($('src').value,mode==='html'?'text/html':'application/xml');
  const pe=doc.querySelector('parsererror');if(mode==='xml'&&pe){err.textContent='The XML is not well-formed: '+pe.textContent.split('\n')[0].slice(0,200);return}
  let r;try{r=doc.evaluate(xp,doc,null,XPathResult.ANY_TYPE,null)}catch(e){err.textContent='Invalid XPath: '+e.message.replace(/^.*?:\s*/,'').slice(0,200);return}
  const ser=new XMLSerializer();
  if(r.resultType===XPathResult.NUMBER_TYPE){out.innerHTML='<div class="output-box" id="res">Number: '+esc(r.numberValue)+'</div>';return}
  if(r.resultType===XPathResult.STRING_TYPE){out.innerHTML='<div class="output-box" id="res">String: '+esc(r.stringValue)+'</div>';return}
  if(r.resultType===XPathResult.BOOLEAN_TYPE){out.innerHTML='<div class="output-box" id="res">Boolean: '+r.booleanValue+'</div>';return}
  const nodes=[];let n;while((n=r.iterateNext())&&nodes.length<200)nodes.push(n);
  const items=nodes.map((n,i)=>'<div style="margin-top:8px"><b>#'+(i+1)+' '+NT[n.nodeType]+'</b>\n'+esc(n.nodeType===2?n.name+'="'+n.value+'"':n.nodeType===1?(mode==='html'?n.outerHTML:ser.serializeToString(n)):n.textContent)+'</div>').join('');
  out.innerHTML='<p class="mini-note" id="count"><strong>'+nodes.length+(nodes.length===200?'+':'')+' match'+(nodes.length===1?'':'es')+'</strong></p>'+(nodes.length?'<div class="output-box" id="res">'+items+'</div>':'');
}
document.querySelectorAll('#mode button').forEach(b=>b.onclick=()=>{mode=b.dataset.m;document.querySelectorAll('#mode button').forEach(x=>x.classList.toggle('active',x===b));run()});
$('go').onclick=run;$('xp').addEventListener('keydown',e=>{if(e.key==='Enter')run()});run();
''',
    about='''<p>XPath is a query language for picking nodes out of HTML or XML. It is widely used in test automation tools such as Selenium and Playwright, and in scraping. Pick HTML or XML, paste your document, type an expression and press Evaluate.</p>
<p>Node results show the node type and its content. Expressions that return a value, such as <code>count(//li)</code> or <code>string(//a/@href)</code>, show a number, string or true/false. Use XML mode for well-formed XML, which reports errors if the document is malformed.</p>''',
    faq=[('Why does my XPath work here but not in my test tool?', 'Your page may be built with JavaScript after loading, so the live DOM differs from the HTML you pasted. Copy the rendered HTML from your browser’s inspector.'),
         ('Which XPath version is supported?', 'XPath 1.0, which is what browsers implement. Functions added in XPath 2.0 or 3.0 are not available.'),
         ('Is my document uploaded?', 'No. Parsing and evaluation happen in your browser.')]))

# ---------------------------------------------------------------- HTTP request builder
SPECS.append(dict(
    slug='http-request-builder', cat='developer', name='HTTP Request Builder',
    title='HTTP Request Builder: Generate cURL, fetch and Python Code',
    h1='HTTP Request Builder',
    desc='Build an HTTP request and get ready-to-run cURL, JavaScript fetch and Python requests code. Nothing is sent. Runs in your browser.',
    lede='Describe a request once and copy it as cURL, JavaScript fetch or Python requests code.',
    ui=r'''<div class="field-row"><div class="field"><label for="method">Method</label><select id="method"><option>GET</option><option>POST</option><option>PUT</option><option>PATCH</option><option>DELETE</option><option>HEAD</option></select></div><div class="field"><label for="url">URL</label><input id="url" type="url" value="https://api.example.com/users" spellcheck="false"></div></div>
<div class="field"><label for="hdr">Headers <small>one per line, Name: value</small></label><textarea id="hdr" class="mono" spellcheck="false">Accept: application/json
Content-Type: application/json</textarea></div>
<div class="field"><label for="tok">Bearer token <small>optional, placeholder is fine</small></label><input id="tok" type="text" class="mono" placeholder="YOUR_TOKEN" spellcheck="false" autocomplete="off"></div>
<div class="field"><label for="body">Body <small>for POST, PUT and PATCH</small></label><textarea id="body" class="mono" spellcheck="false">{"name":"Ada"}</textarea></div>
<div class="err" id="err" role="alert"></div>
<h3 style="margin-top:22px">cURL</h3><div class="copy-row"><code id="o-curl" style="white-space:pre-wrap"></code><button type="button" class="secondary-btn" data-copy="o-curl">Copy</button></div>
<h3 style="margin-top:22px">JavaScript fetch</h3><div class="copy-row"><code id="o-fetch" style="white-space:pre-wrap"></code><button type="button" class="secondary-btn" data-copy="o-fetch">Copy</button></div>
<h3 style="margin-top:22px">Python requests</h3><div class="copy-row"><code id="o-py" style="white-space:pre-wrap"></code><button type="button" class="secondary-btn" data-copy="o-py">Copy</button></div>
<p class="mini-note">This tool only writes code. It never sends the request. Use placeholders instead of real secrets when sharing code.</p>''',
    js=r'''
const sq=s=>"'"+String(s).replace(/'/g,"'\\''")+"'";
function headers(){const h=[];$('hdr').value.split('\n').forEach(l=>{l=l.trim();if(!l)return;const i=l.indexOf(':');if(i>0)h.push([l.slice(0,i).trim(),l.slice(i+1).trim()])});
  const t=$('tok').value.trim();if(t&&!h.some(x=>x[0].toLowerCase()==='authorization'))h.push(['Authorization','Bearer '+t]);return h}
function build(){
  const err=$('err');err.textContent='';const m=$('method').value,u=$('url').value.trim(),h=headers(),hasBody=['POST','PUT','PATCH','DELETE'].includes(m)&&$('body').value.trim()!=='',b=$('body').value;
  if(!/^https?:\/\/\S+$/i.test(u)){err.textContent='Enter a full URL starting with http:// or https://.';['o-curl','o-fetch','o-py'].forEach(i=>$(i).textContent='');return}
  let curl='curl'+(m==='GET'?'':m==='HEAD'?' -I':' -X '+m)+' '+sq(u);h.forEach(x=>curl+=' \\\n  -H '+sq(x[0]+': '+x[1]));if(hasBody)curl+=' \\\n  -d '+sq(b);
  const ho=h.length?'  headers: {\n'+h.map(x=>'    '+JSON.stringify(x[0])+': '+JSON.stringify(x[1])).join(',\n')+'\n  }':'';
  const fo=['  method: '+JSON.stringify(m)];if(ho)fo.push(ho);if(hasBody)fo.push('  body: '+JSON.stringify(b));
  const f='const response = await fetch('+JSON.stringify(u)+', {\n'+fo.join(',\n')+'\n});\nconsole.log(response.status, await response.text());';
  const py='import requests\n\nresponse = requests.request(\n    '+JSON.stringify(m)+',\n    '+JSON.stringify(u)+',\n'+(h.length?'    headers={\n'+h.map(x=>'        '+JSON.stringify(x[0])+': '+JSON.stringify(x[1])).join(',\n')+',\n    },\n':'')+(hasBody?'    data='+JSON.stringify(b)+',\n':'')+')\nprint(response.status_code, response.text)';
  $('o-curl').textContent=curl;$('o-fetch').textContent=f;$('o-py').textContent=py;
}
['method','url','hdr','tok','body'].forEach(id=>$(id).addEventListener('input',build));build();
''',
    about='''<p>Fill in the method, URL, headers and body. The three code boxes update as you type, so you can copy a request straight into a terminal, a script or a bug report. Header lines use the form <code>Name: value</code>. A bearer token adds an <code>Authorization</code> header unless you already wrote one.</p>
<p>Nothing is sent from this page, so there is no cross-origin restriction and no risk of triggering a real API call. Bodies are included for POST, PUT, PATCH and DELETE when the body box is not empty.</p>''',
    faq=[('Does this send the request?', 'No. It only generates code. Run the code yourself to send a request.'),
         ('Is it safe to paste a real token?', 'The token stays in your browser, but use a placeholder if you will share the generated code.'),
         ('Why is the body missing for GET?', 'GET and HEAD requests normally carry no body, so the body box is ignored for them.')]))
