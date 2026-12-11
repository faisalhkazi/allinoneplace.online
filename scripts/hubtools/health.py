from tool_specs import SPECS

# ------------------------------------------------------------ TDEE / calories / macros
SPECS.append(dict(
    slug='tdee-calorie-macro-calculator', cat='health', name='TDEE, Calorie & Macro Calculator',
    title='TDEE, Calorie & Macro Calculator: BMR and Daily Calories',
    h1='TDEE, Calorie & Macro Calculator',
    desc='Work out your BMR, TDEE and daily calories for fat loss, maintenance or muscle gain, with a custom protein, carb and fat split in grams. Free and private.',
    lede='Find how many calories your body burns each day, then get a calorie target and a protein, carb and fat plan for fat loss, maintenance or muscle gain.',
    ui=r'''<div class="field-row">
<div class="field"><label for="units">Units</label><select id="units"><option value="m">Metric (kg, cm)</option><option value="i">Imperial (lb, ft and in)</option></select></div>
<div class="field"><label for="sex">Sex</label><select id="sex"><option value="m">Male</option><option value="f">Female</option></select></div>
</div>
<div class="field-row">
<div class="field"><label for="age">Age (years)</label><input id="age" type="number" min="15" max="100" value="30" inputmode="numeric"></div>
<div class="field"><label for="wt" id="wtl">Weight (kg)</label><input id="wt" type="number" min="20" step="any" value="70" inputmode="decimal"></div>
</div>
<div class="field-row">
<div class="field" id="hm"><label for="ht">Height (cm)</label><input id="ht" type="number" min="100" max="250" step="any" value="170" inputmode="decimal"></div>
<div class="field" id="hi" hidden><label for="hft">Height (feet and inches)</label><div style="display:flex;gap:8px"><input id="hft" type="number" min="3" max="8" value="5" inputmode="numeric" aria-label="Feet"><input id="hin" type="number" min="0" max="11" step="any" value="7" inputmode="decimal" aria-label="Inches"></div></div>
<div class="field"><label for="act">Activity level</label><select id="act"><option value="1.2">Sedentary: desk job, little exercise</option><option value="1.375">Light: exercise 1 to 3 days a week</option><option value="1.55" selected>Moderate: exercise 3 to 5 days a week</option><option value="1.725">Very active: hard exercise 6 to 7 days</option><option value="1.9">Extra active: physical job and training</option></select></div>
</div>
<div class="field-row">
<div class="field"><label for="goal">Goal</label><select id="goal"><option value="loss">Fat loss (about 20% below TDEE)</option><option value="keep" selected>Maintenance</option><option value="gain">Muscle gain (about 10% above TDEE)</option></select></div>
<div class="field"><label for="split">Macro split (protein / carbs / fat)</label><select id="split"><option value="30,40,30">Balanced 30 / 40 / 30</option><option value="35,40,25">High protein 35 / 40 / 25</option><option value="40,30,30">Very high protein 40 / 30 / 30</option><option value="30,25,45">Lower carb 30 / 25 / 45</option><option value="custom">Custom</option></select></div>
</div>
<div id="cust" hidden class="field-row">
<div class="field"><label for="cp">Protein %</label><input id="cp" type="number" min="0" max="100" value="30" inputmode="numeric"></div>
<div class="field"><label for="cc">Carbs %</label><input id="cc" type="number" min="0" max="100" value="40" inputmode="numeric"></div>
<div class="field"><label for="cf">Fat %</label><input id="cf" type="number" min="0" max="100" value="30" inputmode="numeric"></div>
</div>
<div class="result"><div id="out" aria-live="polite"></div><div class="err" id="err" role="alert"></div></div>''',
    js=r'''
const n=id=>parseFloat($(id).value);
const f0=x=>Math.round(x).toLocaleString('en-IN');
function run(){
  const imp=$('units').value==='i';
  $('wtl').textContent=imp?'Weight (lb)':'Weight (kg)';$('hm').hidden=imp;$('hi').hidden=!imp;$('cust').hidden=$('split').value!=='custom';
  const err=$('err'),out=$('out');err.textContent='';out.innerHTML='';
  const age=n('age');let w=n('wt'),h=imp?n('hft')*30.48+n('hin')*2.54:n('ht');if(imp)w=w*0.45359237;
  if(!(age>=15&&age<=100)||!(w>=20&&w<=400)||!(h>=100&&h<=250)){err.textContent='Enter an age of 15 to 100, a weight, and a height between 100 and 250 cm (3 ft 3 in to 8 ft 2 in).';return}
  const bmr=10*w+6.25*h-5*age+($('sex').value==='m'?5:-161),tdee=bmr*parseFloat($('act').value);
  const t={loss:tdee*.8,keep:tdee,gain:tdee*1.1},g=$('goal').value;
  let p,c,fa;
  if($('split').value==='custom'){p=n('cp')||0;c=n('cc')||0;fa=n('cf')||0;if(Math.round(p+c+fa)!==100){err.textContent='Protein, carbs and fat must add up to 100%. Now: '+(p+c+fa)+'%.';return}}
  else[p,c,fa]=$('split').value.split(',').map(Number);
  const cal=t[g],gp=cal*p/100/4,gc=cal*c/100/4,gf=cal*fa/100/9;
  let warn='';if(cal<bmr)warn='<p class="mini-note"><strong>Heads up:</strong> this target is below your BMR. Very low calorie intake should be supervised by a doctor or dietitian.</p>';
  else if(cal<1200)warn='<p class="mini-note"><strong>Heads up:</strong> targets under about 1,200 calories a day are hard to sustain safely without professional advice.</p>';
  out.innerHTML='<div class="result-row primary"><span class="label">Daily calorie target</span><span class="value">'+f0(cal)+' kcal</span></div>'+
   '<div class="stat-grid"><div class="stat"><b>'+f0(bmr)+'</b><span>BMR (kcal a day at rest)</span></div><div class="stat"><b>'+f0(tdee)+'</b><span>TDEE (kcal a day)</span></div></div>'+warn+
   '<div style="overflow:auto"><table class="tbl num" style="margin-top:14px"><thead><tr><th>Goal</th><th>Calories a day</th><th>Per week</th></tr></thead><tbody>'+
   '<tr><td>Fat loss (-20%)</td><td>'+f0(t.loss)+'</td><td>about '+(Math.round((tdee-t.loss)*7/7700*100)/100)+' kg lost</td></tr>'+
   '<tr><td>Maintenance</td><td>'+f0(t.keep)+'</td><td>weight stays steady</td></tr>'+
   '<tr><td>Muscle gain (+10%)</td><td>'+f0(t.gain)+'</td><td>about '+(Math.round((t.gain-tdee)*7/7700*100)/100)+' kg gained</td></tr></tbody></table></div>'+
   '<h2 style="margin-top:18px;font-size:20px">Macros for your target</h2>'+
   '<div class="stat-grid"><div class="stat"><b>'+f0(gp)+' g</b><span>Protein ('+p+'%)</span></div><div class="stat"><b>'+f0(gc)+' g</b><span>Carbs ('+c+'%)</span></div><div class="stat"><b>'+f0(gf)+' g</b><span>Fat ('+fa+'%)</span></div></div>'+
   '<p class="mini-note">Protein is about '+(gp/w).toFixed(1)+' g per kg of body weight. Estimates only. They do not replace advice from a doctor or dietitian.</p>';
}
document.querySelectorAll('.tool-panel input,.tool-panel select').forEach(el=>el.addEventListener('input',run));
$('units').addEventListener('change',()=>{ /* convert the visible values so the person stays the same */
  const imp=$('units').value==='i',w=n('wt'),h=n('ht');
  if(imp){$('wt').value=Math.round(w/0.45359237*10)/10;const inch=(h||170)/2.54;$('hft').value=Math.floor(inch/12);$('hin').value=Math.round((inch%12)*10)/10}
  else{$('wt').value=Math.round(n('wt')*0.45359237*10)/10;$('ht').value=Math.round((n('hft')*30.48+n('hin')*2.54)*10)/10}
  run();
});
run();
''',
    about='''<p>Your <strong>BMR</strong> (basal metabolic rate) is the energy your body uses at rest. It is estimated here with the Mifflin-St Jeor equation, which is widely used for healthy adults. Multiplying BMR by an activity factor gives your <strong>TDEE</strong> (total daily energy expenditure), the calories you burn in a typical day. Eating around your TDEE keeps your weight steady, eating less leads to fat loss over time, and eating more supports muscle gain when you train.</p>
<p>The calorie targets use a 20% deficit for fat loss and a 10% surplus for muscle gain, which are moderate, sustainable steps. Macros convert your target into grams using 4 calories per gram of protein and carbs and 9 per gram of fat. Pick a preset split or set your own percentages.</p>''',
    faq=[('How accurate is the TDEE estimate?', 'It is a starting point, usually within about 10% for healthy adults. Track your weight for two to three weeks while eating at the estimate, then adjust up or down by 100 to 200 calories.'),
         ('How much protein should I eat?', 'Common guidance for active people is roughly 1.4 to 2.2 g per kg of body weight. The page shows your protein per kg so you can compare.'),
         ('Why is my target below my BMR?', 'A 20% deficit from a low TDEE can land below BMR. Very low intakes are not recommended without medical supervision.'),
         ('Is this medical advice?', 'No. It is a general estimate for healthy adults. If you are pregnant, under 18, or have a medical condition, speak to a doctor or dietitian first.'),
         ('Is my data stored?', 'No. All calculations happen in your browser and nothing is uploaded.')]))

# ------------------------------------------------------------ Water intake and ideal weight
SPECS.append(dict(
    slug='water-intake-ideal-weight-calculator', cat='health', name='Water Intake & Ideal Weight Calculator',
    title='Water Intake & Ideal Weight Calculator (Devine, Robinson)',
    h1='Water Intake & Ideal Weight Calculator',
    desc='Find how much water to drink each day from your weight, activity and climate, and your ideal body weight with the Devine and Robinson formulas. Free and private.',
    lede='Two quick health calculators: a daily water target based on your weight, activity and climate, and your ideal body weight from your height.',
    ui=r'''<div class="toggle-row" id="mode" role="group" aria-label="Calculator"><button type="button" data-m="water" class="active" aria-pressed="true">Water intake</button><button type="button" data-m="ibw" aria-pressed="false">Ideal weight</button></div>
<div id="p-water">
<div class="field-row">
<div class="field"><label for="ww">Body weight (kg)</label><input id="ww" type="number" min="20" max="300" step="any" value="70" inputmode="decimal"></div>
<div class="field"><label for="wa">Exercise level</label><select id="wa"><option value="0">Little or none</option><option value="350">Light: about 30 minutes a day</option><option value="700" selected>Moderate: about 1 hour a day</option><option value="1100">Heavy: 2 hours or more</option></select></div>
</div>
<div class="field"><label for="wc">Climate</label><select id="wc"><option value="1">Cool or temperate</option><option value="1.1" selected>Warm</option><option value="1.2">Hot and humid</option></select></div>
</div>
<div id="p-ibw" hidden>
<div class="field-row">
<div class="field"><label for="is">Sex</label><select id="is"><option value="m">Male</option><option value="f">Female</option></select></div>
<div class="field"><label for="iu">Height unit</label><select id="iu"><option value="cm">Centimetres</option><option value="in">Feet and inches</option></select></div>
</div>
<div class="field" id="ihc"><label for="ih">Height (cm)</label><input id="ih" type="number" min="100" max="250" step="any" value="170" inputmode="decimal"></div>
<div class="field" id="ihf" hidden><label for="ift">Height (feet and inches)</label><div style="display:flex;gap:8px"><input id="ift" type="number" min="3" max="8" value="5" inputmode="numeric" aria-label="Feet"><input id="iin" type="number" min="0" max="11" step="any" value="7" inputmode="decimal" aria-label="Inches"></div></div>
</div>
<div class="result"><div id="out" aria-live="polite"></div><div class="err" id="err" role="alert"></div></div>''',
    js=r'''
const n=id=>parseFloat($(id).value);
let mode='water';
function water(){
  const w=n('ww');if(!(w>=20&&w<=300)){$('err').textContent='Enter a weight between 20 and 300 kg.';return ''}
  const base=w*33,total=(base+parseFloat($('wa').value))*parseFloat($('wc').value),l=total/1000;
  return '<div class="result-row primary"><span class="label">Daily water target</span><span class="value">'+l.toFixed(1)+' L</span></div>'+
   '<div class="stat-grid"><div class="stat"><b>'+Math.round(total/250)+'</b><span>glasses of 250 ml</span></div><div class="stat"><b>'+Math.round(total/500)+'</b><span>bottles of 500 ml</span></div></div>'+
   '<p class="mini-note">Base need is about 33 ml per kg of body weight ('+(base/1000).toFixed(1)+' L), plus extra for exercise and warm climate. Food and other drinks supply part of this. Drink more if your urine is dark. People with kidney, heart or liver conditions, or on fluid limits, should follow their doctor\'s advice.</p>';
}
function ibw(){
  let cm=$('iu').value==='cm'?n('ih'):n('ift')*30.48+n('iin')*2.54;
  if(!(cm>=100&&cm<=250)){$('err').textContent='Enter a height between 100 and 250 cm.';return ''}
  const inch=cm/2.54,over=Math.max(0,inch-60),m=$('is').value==='m';
  const dev=(m?50:45.5)+2.3*over,rob=(m?52:49)+(m?1.9:1.7)*over,avg=(dev+rob)/2;
  const lb=x=>(x*2.20462).toFixed(1);
  return '<div class="result-row primary"><span class="label">Ideal weight (average of both)</span><span class="value">'+avg.toFixed(1)+' kg</span></div>'+
   '<div style="overflow:auto"><table class="tbl num" style="margin-top:12px"><thead><tr><th>Formula</th><th>Kilograms</th><th>Pounds</th></tr></thead><tbody>'+
   '<tr><td>Devine (1974)</td><td>'+dev.toFixed(1)+' kg</td><td>'+lb(dev)+' lb</td></tr>'+
   '<tr><td>Robinson (1983)</td><td>'+rob.toFixed(1)+' kg</td><td>'+lb(rob)+' lb</td></tr></tbody></table></div>'+
   '<p class="mini-note">Both formulas start from a base weight at 5 feet and add a fixed amount for every inch above that. They ignore muscle, bone structure and age, so treat the result as a rough reference, not a target. For a fuller picture use BMI together with waist size and advice from your doctor.</p>';
}
function run(){
  $('err').textContent='';$('p-water').hidden=mode!=='water';$('p-ibw').hidden=mode!=='ibw';
  $('ihc').hidden=$('iu').value!=='cm';$('ihf').hidden=$('iu').value==='cm';
  $('out').innerHTML=mode==='water'?water():ibw();
}
document.querySelectorAll('#mode button').forEach(b=>b.addEventListener('click',()=>{mode=b.dataset.m;document.querySelectorAll('#mode button').forEach(x=>{x.classList.toggle('active',x===b);x.setAttribute('aria-pressed',String(x===b))});run()}));
document.querySelectorAll('.tool-panel input,.tool-panel select').forEach(el=>el.addEventListener('input',run));
run();
''',
    about='''<p><strong>Water intake.</strong> A common rule of thumb is about 30 to 35 ml of water per kilogram of body weight a day. This calculator uses 33 ml per kg, then adds water for exercise and scales it up for warm or hot weather, when you lose more fluid through sweat. Water from tea, milk, fruit and food counts toward the total.</p>
<p><strong>Ideal weight.</strong> The Devine formula gives 50 kg for men and 45.5 kg for women at 5 feet (152.4 cm), plus 2.3 kg per extra inch. The Robinson formula gives 52 kg for men and 49 kg for women, plus 1.9 kg (men) or 1.7 kg (women) per extra inch. The page shows both and their average. Healthy weight varies from person to person, so use the figure as a guide.</p>''',
    faq=[('Do I need 8 glasses a day?', 'The old eight-glass rule is only a rough guide. Your need depends on body size, activity, climate and diet. This calculator gives a personal estimate.'),
         ('Can I drink too much water?', 'Yes, though it is rare. Drinking very large amounts quickly can dilute blood sodium. Spread your water through the day and drink to thirst and urine colour.'),
         ('Why do the two ideal weight formulas differ?', 'They were developed from different data sets for dosing drugs. Both give a similar range, so the page shows each and the average.'),
         ('Is ideal weight the same as healthy weight?', 'No. A healthy range is wider and depends on muscle, frame and health. Use the BMI calculator and your doctor\'s advice alongside this.'),
         ('Is my data stored?', 'No. Everything is calculated in your browser.')]))

# ------------------------------------------------------------ Electricity bill and appliance cost
SPECS.append(dict(
    slug='electricity-bill-appliance-cost-calculator', cat='health', name='Electricity Bill & Appliance Cost Calculator (India)',
    title='Electricity Bill & Appliance Cost Calculator India (kWh, ₹ per unit)',
    h1='Electricity Bill & Appliance Cost Calculator (India)',
    desc='Add your appliances with watts, quantity and daily hours, set your rate per unit, and see the daily, monthly and yearly kWh and rupee cost. Presets for AC, cooler, fan, geyser, TV and fridge.',
    lede='List your appliances, set your tariff in rupees per unit, and see how many units each appliance uses and what it adds to your monthly electricity bill.',
    ui=r'''<div class="field-row">
<div class="field"><label for="rate">Electricity rate (&#8377; per unit / kWh)</label><input id="rate" type="number" min="0" step="any" value="8" inputmode="decimal"></div>
<div class="field"><label for="days">Days in the billing month</label><input id="days" type="number" min="1" max="31" value="30" inputmode="numeric"></div>
</div>
<div class="field"><label for="fixed">Fixed monthly charge (&#8377;, optional)</label><input id="fixed" type="number" min="0" step="any" value="0" inputmode="decimal"></div>
<p class="mini-note" style="margin-bottom:6px">Quick add:</p>
<div class="toggle-row" id="presets"></div>
<div style="overflow:auto"><table class="tbl num" id="tb"><thead><tr><th>Appliance</th><th>Watts</th><th>Qty</th><th>Hours/day</th><th>kWh/month</th><th>&#8377;/month</th><th></th></tr></thead><tbody></tbody></table></div>
<div class="action-row"><button type="button" class="secondary-btn" id="addrow">Add a blank row</button></div>
<div class="result"><div id="out" aria-live="polite"></div><div class="err" id="err" role="alert"></div></div>''',
    js=r'''
const PRE=[['AC (1.5 ton)',1500,1,8],['Cooler',200,1,8],['Ceiling fan',75,1,10],['Geyser',2000,1,1],['TV (LED)',100,1,5],['Fridge (running about 8 h)',150,1,8],['LED bulb',9,4,6],['Washing machine',500,1,1],['Laptop',65,1,8],['Iron',1000,1,0.5]];
const tb=document.querySelector('#tb tbody');
const inr=x=>'₹'+Math.round(x).toLocaleString('en-IN');
const nv=v=>{v=parseFloat(v);return Number.isFinite(v)&&v>0?v:0};
function addRow(name,w,q,h){
  const tr=document.createElement('tr');
  tr.innerHTML='<td><input type="text" class="nm" aria-label="Appliance name" value="'+esc(name||'')+'" style="min-width:130px"></td><td><input type="number" class="w" aria-label="Watts" min="0" step="any" value="'+(w||'')+'" style="width:84px"></td><td><input type="number" class="q" aria-label="Quantity" min="0" step="1" value="'+(q||1)+'" style="width:64px"></td><td><input type="number" class="h" aria-label="Hours per day" min="0" max="24" step="any" value="'+(h||'')+'" style="width:76px"></td><td class="kw">0</td><td class="rs">0</td><td><button type="button" class="secondary-btn rm" aria-label="Remove row" style="padding:4px 10px">&times;</button></td>';
  tb.appendChild(tr);run();
}
function run(){
  const rate=nv($('rate').value),days=Math.min(31,nv($('days').value)||30),fx=nv($('fixed').value);
  $('err').textContent='';let dk=0;
  tb.querySelectorAll('tr').forEach(tr=>{
    const w=nv(tr.querySelector('.w').value),q=nv(tr.querySelector('.q').value),h=Math.min(24,nv(tr.querySelector('.h').value));
    const day=w*q*h/1000;dk+=day;
    tr.querySelector('.kw').textContent=(day*days).toFixed(1);tr.querySelector('.rs').textContent=inr(day*days*rate);
  });
  const mk=dk*days,cost=mk*rate;
  if(!tb.children.length){$('out').innerHTML='<p class="mini-note">Add an appliance to see the cost.</p>';return}
  $('out').innerHTML='<div class="result-row primary"><span class="label">Estimated monthly bill</span><span class="value">'+inr(cost+fx)+'</span></div>'+
   '<div class="stat-grid"><div class="stat"><b>'+dk.toFixed(2)+' kWh</b><span>Per day ('+inr(dk*rate)+')</span></div><div class="stat"><b>'+mk.toFixed(1)+' kWh</b><span>Per month ('+inr(cost)+')</span></div><div class="stat"><b>'+(dk*365).toFixed(0)+' kWh</b><span>Per year ('+inr(dk*365*rate+fx*12)+')</span></div></div>'+
   (fx>0?'<p class="mini-note">Monthly total includes your fixed charge of '+inr(fx)+'.</p>':'')+
   '<p class="mini-note">Estimate from wattage and hours. Real use varies, for example an AC or fridge cycles on and off. Many states charge higher rates for higher slabs, so enter an average rate from your own bill.</p>';
}
PRE.forEach(p=>{const b=document.createElement('button');b.type='button';b.textContent='+ '+p[0].replace(/ \(.*/,'');b.addEventListener('click',()=>addRow(p[0],p[1],p[2],p[3]));$('presets').appendChild(b)});
$('addrow').addEventListener('click',()=>addRow('',0,1,0));
tb.addEventListener('click',e=>{if(e.target.closest('.rm')){e.target.closest('tr').remove();run()}});
document.querySelector('.tool-panel').addEventListener('input',run);
addRow(PRE[0][0],PRE[0][1],PRE[0][2],PRE[0][3]);addRow(PRE[2][0],PRE[2][1],PRE[2][2],PRE[2][3]);addRow(PRE[5][0],PRE[5][1],PRE[5][2],PRE[5][3]);
''',
    about='''<p>Electricity is billed in units, and one unit is one kilowatt-hour (kWh): a 1,000 watt appliance running for one hour. For each appliance this calculator multiplies watts by quantity and hours per day, divides by 1,000 to get kWh per day, and multiplies by the days in the month and your rate per unit.</p>
<p>Look at your last bill for the rate. Many states in India charge a lower rate for the first units and a higher rate as use rises, so a good estimate is your total bill (without fixed charges) divided by the units used. The wattage is printed on the appliance label or the star rating label. Heavy loads such as an air conditioner, geyser and iron usually make the biggest difference, so check those hours first.</p>''',
    faq=[('How many units does a 1.5 ton AC use?', 'A 1.5 ton AC draws roughly 1,200 to 1,800 watts while the compressor runs. At 8 hours a day that is about 12 kWh a day if it ran non-stop, but the compressor cycles, so real use is often lower. Use your own hours as an estimate.'),
         ('Why is the fridge at 8 hours?', 'A fridge is plugged in all day, but its compressor runs only part of the time. About 8 hours at 150 watts is a common estimate. You can change the hours.'),
         ('What rate should I enter?', 'Use the average rate from your bill: energy charges divided by units used. Slab rates and extra charges such as fuel adjustment make this differ by state and provider.'),
         ('Is this the exact bill?', 'No. It is an estimate from the wattage and hours you enter. Use it to compare appliances and find where your units go.'),
         ('Is my data stored?', 'No. Everything is calculated in your browser.')]))

# ------------------------------------------------------------ Fuel cost and mileage trip
SPECS.append(dict(
    slug='fuel-cost-trip-calculator', cat='health', name='Fuel Cost & Mileage Trip Calculator',
    title='Fuel Cost & Mileage Trip Calculator India (Per Person Split)',
    h1='Fuel Cost & Mileage Trip Calculator',
    desc='Enter distance, mileage in km/L, fuel price in rupees per litre and passengers to get the fuel needed, total trip cost and each person\'s share. Free and private.',
    lede='Plan a road trip: see how much fuel you need, what it will cost, and how much each person should chip in.',
    ui=r'''<div class="field-row">
<div class="field"><label for="dist">Distance (km)</label><input id="dist" type="number" min="0" step="any" value="450" inputmode="decimal"></div>
<div class="field"><label for="mil">Vehicle mileage (km per litre)</label><input id="mil" type="number" min="0" step="any" value="15" inputmode="decimal"></div>
</div>
<div class="field-row">
<div class="field"><label for="price">Fuel price (&#8377; per litre)</label><input id="price" type="number" min="0" step="any" value="100" inputmode="decimal"></div>
<div class="field"><label for="pax">People sharing the cost (including the driver)</label><input id="pax" type="number" min="1" max="60" step="1" value="4" inputmode="numeric"></div>
</div>
<div class="field-row">
<div class="field"><label for="extra">Tolls and parking (&#8377;, optional)</label><input id="extra" type="number" min="0" step="any" value="0" inputmode="decimal"></div>
<div class="field"><label for="rt">Trip type</label><select id="rt"><option value="1">One way</option><option value="2">Round trip</option></select></div>
</div>
<div class="result"><div id="out" aria-live="polite"></div><div class="err" id="err" role="alert"></div></div>''',
    js=r'''
const n=id=>parseFloat($(id).value);
const inr=x=>'₹'+x.toLocaleString('en-IN',{minimumFractionDigits:2,maximumFractionDigits:2});
function run(){
  const err=$('err'),out=$('out');err.textContent='';out.innerHTML='';
  const d=n('dist')*parseFloat($('rt').value),m=n('mil'),p=n('price'),pax=Math.floor(n('pax')),ex=n('extra')||0;
  if(!(d>0)||!(m>0)||!(p>=0)||!(pax>=1)){err.textContent='Enter a distance, a mileage above 0, a fuel price and at least one person.';return}
  const l=d/m,fuel=l*p,total=fuel+ex;
  out.innerHTML='<div class="result-row primary"><span class="label">Total trip cost</span><span class="value">'+inr(total)+'</span></div>'+
   '<div class="stat-grid"><div class="stat"><b>'+l.toFixed(2)+' L</b><span>Fuel needed</span></div><div class="stat"><b>'+inr(fuel)+'</b><span>Fuel cost</span></div><div class="stat"><b>'+inr(total/pax)+'</b><span>Each person ('+pax+')</span></div><div class="stat"><b>'+inr(fuel/d)+'</b><span>Fuel cost per km</span></div></div>'+
   '<p class="mini-note">Distance counted: '+d.toLocaleString('en-IN')+' km'+($('rt').value==='2'?' (round trip)':'')+(ex>0?'. Tolls and parking of '+inr(ex)+' are included in the total and the split.':'')+'. Real mileage drops in traffic, with an AC on, or with a heavy load, so keep a small buffer.</p>';
}
document.querySelectorAll('.tool-panel input,.tool-panel select').forEach(el=>el.addEventListener('input',run));
run();
''',
    about='''<p>Fuel needed is the distance divided by your vehicle's mileage in kilometres per litre. Multiply that by the price per litre for the fuel cost, add tolls and parking, and divide by the number of people to get an equal share. Choose Round trip to double the distance.</p>
<p>For a real mileage figure, fill the tank, reset the trip meter, drive normally, then refill. Divide the kilometres driven by the litres added. Highway driving at steady speed usually gives better mileage than city traffic. For a CNG vehicle, enter km per kg and the CNG price per kg in the same boxes.</p>''',
    faq=[('Should the driver count as a person?', 'Yes, if everyone, including the driver, shares the cost. Enter the total number of people splitting the bill.'),
         ('How do I find my real mileage?', 'Fill the tank, note the trip meter, drive, and refill. Divide the distance by the litres you added. Repeat once or twice and average the results.'),
         ('Does this work for CNG, electric or diesel?', 'Yes. Use km per unit and price per unit for your fuel: km per litre for petrol and diesel, km per kg for CNG. For electric, use km per kWh and the price per kWh.'),
         ('Why is my real cost higher?', 'Traffic, AC, speed, tyre pressure, load and hills all lower mileage. Add a buffer of 10 to 15% for a safe estimate.'),
         ('Is my data stored?', 'No. Everything is calculated in your browser.')]))
