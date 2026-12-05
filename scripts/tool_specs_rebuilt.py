# Rebuilt versions of the weak tools. All run in the browser; QR/barcode use vendored libraries (no third-party requests).
from tool_specs import SPECS

SPECS.append(dict(
    slug='qr-code-generator', cat='website', name='QR Code Generator',
    title='QR Code Generator: Free, Private, PNG & SVG',
    h1='QR Code Generator',
    desc='Create a QR code for any link or text and download it as PNG or SVG. Generated entirely in your browser, nothing is sent to a server.',
    lede='Make a QR code for a link, text, Wi-Fi details or anything else. It is created on your device and never uploaded.',
    libs=['/vendor/qrcode.min.js'],
    ui=r'''<div class="field"><label for="txt">Text or URL</label><textarea id="txt" rows="3" placeholder="https://example.com"></textarea></div>
<div class="field-row">
<div class="field"><label for="ec">Error correction</label><select id="ec"><option value="L">Low (7%)</option><option value="M" selected>Medium (15%)</option><option value="Q">Quartile (25%)</option><option value="H">High (30%)</option></select></div>
<div class="field"><label for="size">Size (px)</label><input id="size" type="number" min="128" max="2048" step="16" value="512"></div>
</div>
<div class="field-row">
<div class="field"><label for="fg">Foreground</label><input id="fg" type="color" value="#000000"></div>
<div class="field"><label for="bg">Background</label><input id="bg" type="color" value="#ffffff"></div>
</div>
<div class="result"><canvas id="cv" width="256" height="256" style="max-width:100%;height:auto;border-radius:12px;background:#fff" aria-label="QR code preview"></canvas><div class="err" id="err" role="alert"></div></div>
<div class="action-row"><button type="button" class="primary-btn" id="dlpng">Download PNG</button><button type="button" class="secondary-btn" id="dlsvg">Download SVG</button></div>
<p class="mini-note">For best scanning keep strong contrast between the two colours and leave the white margin in place.</p>''',
    js=r'''
qrcode.stringToBytes=qrcode.stringToBytesFuncs['UTF-8'];
let qr=null;
function build(){
  const t=$('txt').value, err=$('err'), cv=$('cv'); err.textContent='';
  const ctx=cv.getContext('2d'); ctx.clearRect(0,0,cv.width,cv.height); qr=null;
  if(!t){err.textContent='Enter some text or a URL.';return}
  try{qr=qrcode(0,$('ec').value);qr.addData(t);qr.make()}catch(e){err.textContent='That is too long for a QR code at this error-correction level. Shorten it or choose Low.';qr=null;return}
  draw(cv,Math.max(128,Math.min(2048,+$('size').value||512)));
  cv.style.width=Math.min(cv.width,320)+'px';
}
function draw(cv,px){
  const n=qr.getModuleCount(),m=4,cell=Math.floor(px/(n+2*m))||1,full=cell*(n+2*m);
  cv.width=full;cv.height=full;const c=cv.getContext('2d');
  c.fillStyle=$('bg').value;c.fillRect(0,0,full,full);c.fillStyle=$('fg').value;
  for(let r=0;r<n;r++)for(let q=0;q<n;q++)if(qr.isDark(r,q))c.fillRect((q+m)*cell,(r+m)*cell,cell,cell);
}
function svg(){
  const n=qr.getModuleCount(),m=4,s=n+2*m;let d='';
  for(let r=0;r<n;r++)for(let q=0;q<n;q++)if(qr.isDark(r,q))d+='M'+(q+m)+','+(r+m)+'h1v1h-1z';
  return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+s+' '+s+'" shape-rendering="crispEdges"><rect width="'+s+'" height="'+s+'" fill="'+$('bg').value+'"/><path d="'+d+'" fill="'+$('fg').value+'"/></svg>';
}
['txt','ec','size','fg','bg'].forEach(i=>$(i).addEventListener('input',build));
$('dlpng').onclick=()=>{if(!qr)return;const cv=document.createElement('canvas');draw(cv,Math.max(128,Math.min(2048,+$('size').value||512)));cv.toBlob(b=>{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='qr-code.png';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),500)})};
$('dlsvg').onclick=()=>{if(qr)download('qr-code.svg',svg(),'image/svg+xml')};
$('txt').value='https://allinoneplace.online';build();
''',
    about='<p>Type or paste any text, press nothing, and the code updates as you type. Pick an error-correction level (higher levels survive more damage but need a denser pattern), choose colours and a size, then download a PNG for screens and print or an SVG that scales to any size.</p><p>The code is produced by a small open-source library (qrcode-generator, MIT) served from this site. Your text is never sent anywhere, which makes it safe for private links and Wi-Fi details.</p>',
    faq=[('Is my text uploaded?','No. The QR code is drawn in your browser and nothing leaves your device.'),
         ('Do the codes expire?','No. These are static codes: the data is stored in the pattern itself, so they work forever and have no tracking or redirect.'),
         ('Which error-correction level should I use?','Medium suits most uses. Choose High if the code will be printed small or may get scuffed, or if you plan to add a logo over the centre.')]))

SPECS.append(dict(
    slug='barcode-generator', cat='website', name='Barcode Generator',
    title='Barcode Generator: Code 128, EAN, UPC, Code 39',
    h1='Barcode Generator',
    desc='Generate Code 128, EAN-13, UPC-A, Code 39 and ITF-14 barcodes and download them as SVG or PNG. Runs in your browser with no uploads.',
    lede='Create a barcode for labels, shelves or inventory. Everything is generated in your browser.',
    libs=['/vendor/JsBarcode.all.min.js'],
    ui=r'''<div class="field-row">
<div class="field"><label for="fmt">Format</label><select id="fmt"><option value="CODE128">Code 128 (any text)</option><option value="EAN13">EAN-13 (12 or 13 digits)</option><option value="UPC">UPC-A (11 or 12 digits)</option><option value="CODE39">Code 39 (A-Z, 0-9, - . space)</option><option value="ITF14">ITF-14 (13 or 14 digits)</option></select></div>
<div class="field"><label for="val">Value</label><input id="val" value="AOP-12345" autocomplete="off"></div>
</div>
<div class="field-row">
<div class="field"><label for="bw">Bar width</label><input id="bw" type="number" min="1" max="6" value="2"></div>
<div class="field"><label for="bh">Height</label><input id="bh" type="number" min="30" max="300" value="100"></div>
</div>
<label class="check"><input id="dv" type="checkbox" checked> Show the value under the bars</label>
<div class="result"><div style="background:#fff;border-radius:12px;padding:12px;overflow:auto"><svg id="bc" role="img" aria-label="Barcode preview"></svg></div><div class="err" id="err" role="alert"></div></div>
<div class="action-row"><button type="button" class="primary-btn" id="dlsvg">Download SVG</button><button type="button" class="secondary-btn" id="dlpng">Download PNG</button></div>''',
    js=r'''
let ok=false;
function build(){
  const err=$('err');err.textContent='';ok=false;const s=$('bc');s.innerHTML='';
  const v=$('val').value;if(!v){err.textContent='Enter a value.';return}
  try{JsBarcode(s,v,{format:$('fmt').value,width:+$('bw').value||2,height:+$('bh').value||100,displayValue:$('dv').checked,margin:10,background:'#ffffff',lineColor:'#000000',valid:function(g){ok=g;}});
    if(!ok)throw new Error('invalid')}
  catch(e){s.innerHTML='';ok=false;err.textContent='That value is not valid for '+$('fmt').selectedOptions[0].textContent+'. Check the allowed characters and length.'}
}
['fmt','val','bw','bh','dv'].forEach(i=>$(i).addEventListener('input',build));
function svgText(){const s=$('bc').cloneNode(true);s.setAttribute('xmlns','http://www.w3.org/2000/svg');return new XMLSerializer().serializeToString(s)}
$('dlsvg').onclick=()=>{if(ok)download('barcode.svg',svgText(),'image/svg+xml')};
$('dlpng').onclick=()=>{if(!ok)return;const img=new Image();img.onload=()=>{const c=document.createElement('canvas');c.width=img.width*2;c.height=img.height*2;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.drawImage(img,0,0,c.width,c.height);c.toBlob(b=>{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='barcode.png';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),500)})};
  const s=$('bc');const w=s.getAttribute('width'),h=s.getAttribute('height');img.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svgText())};
build();
''',
    about='<p>Pick a format, type the value and the barcode appears instantly. Code 128 accepts most text and is a good default for internal labels and inventory. EAN-13 and UPC-A are retail product formats and expect numeric values; the check digit is added for you when you enter one digit fewer than the full length.</p><p>Bars are drawn by the open-source JsBarcode library (MIT) served from this site. Nothing is sent to a server.</p>',
    faq=[('Can I use these for retail products?','Retail barcodes need a registered company prefix (GS1). This tool draws any valid number but cannot register it for you.'),
         ('Why does it say my value is invalid?','Each format has strict rules: EAN-13 needs digits only and a correct length, Code 39 only allows capitals, digits and a few symbols.'),
         ('Which format should I choose?','Code 128 for general labels, EAN-13 or UPC-A for retail, Code 39 for legacy systems and ITF-14 for shipping cartons.')]))

SPECS.append(dict(
    slug='sql-query-builder', cat='qa', name='SQL Query Builder',
    title='SQL Query Builder: SELECT, INSERT, UPDATE, DELETE',
    h1='SQL Query Builder',
    desc='Build SELECT, INSERT, UPDATE and DELETE statements from a form with safe identifier checks, value escaping and warnings for missing WHERE clauses.',
    lede='Fill in a table, columns and conditions and get a ready-to-run SQL statement. It validates names and warns about risky queries.',
    ui=r'''<div class="field-row">
<div class="field"><label for="kind">Statement</label><select id="kind"><option>SELECT</option><option>INSERT</option><option>UPDATE</option><option>DELETE</option></select></div>
<div class="field"><label for="tbl">Table</label><input id="tbl" value="users" autocomplete="off"></div>
</div>
<div class="field" id="f-cols"><label for="cols" id="cols-l">Columns (comma separated, blank for all)</label><input id="cols" value="id, name, email" autocomplete="off"></div>
<div class="field" id="f-vals" hidden><label for="vals">Values (comma separated, same order as columns)</label><input id="vals" placeholder="Ada, ada@example.com, 30" autocomplete="off"></div>
<div id="sec-where"><label style="font-weight:600">Conditions</label><div id="wh"></div><div class="action-row"><button type="button" class="secondary-btn" id="addw">Add condition</button></div></div>
<div id="sec-sel">
<div class="field-row"><div class="field"><label for="ord">Order by</label><input id="ord" placeholder="created_at" autocomplete="off"></div>
<div class="field"><label for="dir">Direction</label><select id="dir"><option>ASC</option><option>DESC</option></select></div>
<div class="field"><label for="lim">Limit</label><input id="lim" type="number" min="1" placeholder="100"></div></div></div>
<div class="result"><div class="err" id="err" role="alert"></div><div class="mini-note" id="warn" role="status"></div><pre class="output-box mono" id="out"></pre><div class="action-row"><button type="button" class="primary-btn" data-copy="out">Copy SQL</button></div></div>''',
    js=r'''
const ID=/^[A-Za-z_][A-Za-z0-9_$]*(\.[A-Za-z_][A-Za-z0-9_$]*)*$/;
const OPS=['=','!=','<','>','<=','>=','LIKE','IN','BETWEEN','IS NULL','IS NOT NULL'];
let nw=0;
function addWhere(c,o,v,j){
  const d=document.createElement('div');d.className='field-row';d.style.alignItems='end';
  d.innerHTML='<div class="field" style="max-width:90px"><label>Join</label><select class="wj" aria-label="Join"><option>AND</option><option>OR</option></select></div><div class="field"><label>Column</label><input class="wc" aria-label="Condition column" autocomplete="off"></div><div class="field"><label>Operator</label><select class="wo" aria-label="Operator">'+OPS.map(x=>'<option>'+x+'</option>').join('')+'</select></div><div class="field"><label>Value</label><input class="wv" aria-label="Condition value" autocomplete="off" placeholder="IN: a, b, c · BETWEEN: 1, 10"></div><button type="button" class="secondary-btn rm" aria-label="Remove condition">×</button>';
  if(c)d.querySelector('.wc').value=c;if(o)d.querySelector('.wo').value=o;if(v)d.querySelector('.wv').value=v;if(j)d.querySelector('.wj').value=j;
  d.querySelector('.rm').onclick=()=>{d.remove();gen()};d.addEventListener('input',gen);$('wh').appendChild(d);nw++;
}
const split=s=>s.split(',').map(x=>x.trim()).filter(x=>x.length);
function lit(v){v=String(v).trim();if(/^null$/i.test(v))return 'NULL';if(/^(true|false)$/i.test(v))return v.toUpperCase();if(/^-?\d+(\.\d+)?$/.test(v))return v;return "'"+v.replace(/'/g,"''")+"'"}
function gen(){
  const err=$('err'),warn=$('warn'),out=$('out');err.textContent='';warn.textContent='';out.textContent='';
  const k=$('kind').value,t=$('tbl').value.trim();
  $('f-vals').hidden=!(k==='INSERT'||k==='UPDATE');$('sec-where').hidden=(k==='INSERT');$('sec-sel').hidden=(k!=='SELECT');
  $('cols-l').textContent=k==='SELECT'?'Columns (comma separated, blank for all)':'Columns (comma separated)';
  if(!ID.test(t)){err.textContent='Table name must be letters, digits, underscores or dots, and cannot start with a digit.';return}
  const cols=split($('cols').value);for(const c of cols){if(c!=='*'&&!ID.test(c)){err.textContent='Invalid column name: '+c;return}}
  let where='',warns=[];
  const rows=[...document.querySelectorAll('#wh .field-row')];const parts=[];
  for(const r of rows){const c=r.querySelector('.wc').value.trim(),o=r.querySelector('.wo').value,v=r.querySelector('.wv').value;if(!c&&!v)continue;
    if(!ID.test(c)){err.textContent='Invalid condition column: '+c;return}
    let e;if(o==='IS NULL'||o==='IS NOT NULL')e=c+' '+o;
    else if(o==='IN'){const l=split(v);if(!l.length){err.textContent='IN needs at least one value.';return}e=c+' IN ('+l.map(lit).join(', ')+')'}
    else if(o==='BETWEEN'){const l=split(v);if(l.length!==2){err.textContent='BETWEEN needs exactly two values separated by a comma.';return}e=c+' BETWEEN '+lit(l[0])+' AND '+lit(l[1])}
    else{if(v==='' ){err.textContent='Enter a value for '+c;return}e=c+' '+o+' '+lit(v)}
    parts.push((parts.length?r.querySelector('.wj').value+' ':'')+e)}
  if(parts.length)where='\nWHERE '+parts.join('\n  ');
  let sql;
  if(k==='SELECT'){sql='SELECT '+(cols.length?cols.join(', '):'*')+'\nFROM '+t+where;
    const o=$('ord').value.trim();if(o){if(!ID.test(o)){err.textContent='Invalid ORDER BY column.';return}sql+='\nORDER BY '+o+' '+$('dir').value}
    const l=parseInt($('lim').value,10);if(l>0)sql+='\nLIMIT '+l;
    if(!cols.length)warns.push('SELECT * returns every column. Name the columns you need for faster, more predictable queries.')}
  else{
    const vals=split($('vals').value);
    if(!cols.length){err.textContent='List the columns to '+(k==='INSERT'?'insert into.':'set.');return}
    if(k==='INSERT'){if(vals.length!==cols.length){err.textContent='Provide '+cols.length+' value(s) to match the columns (you gave '+vals.length+').';return}
      sql='INSERT INTO '+t+' ('+cols.join(', ')+')\nVALUES ('+vals.map(lit).join(', ')+');'}
    else if(k==='UPDATE'){if(vals.length!==cols.length){err.textContent='Provide '+cols.length+' value(s) to match the columns (you gave '+vals.length+').';return}
      sql='UPDATE '+t+'\nSET '+cols.map((c,i)=>c+' = '+lit(vals[i])).join(', ')+where;
      if(!parts.length)warns.push('No WHERE clause: this will update every row in the table.')}
    else{sql='DELETE FROM '+t+where;if(!parts.length)warns.push('No WHERE clause: this will delete every row in the table.')}}
  if(k!=='INSERT'&&k!=='SELECT'&&!/;$/.test(sql))sql+=';';else if(k==='SELECT')sql+=';';
  out.textContent=sql;warn.textContent=warns.join(' ');
  if(warns.length)warn.style.color='var(--danger,#c0392b)';
}
['kind','tbl','cols','vals','ord','dir','lim'].forEach(i=>$(i).addEventListener('input',gen));
$('addw').onclick=()=>{addWhere();gen()};
addWhere('id','=','1');gen();
''',
    about='<p>Choose a statement type, name your table and columns, then add conditions. For UPDATE and INSERT enter values in the same order as the columns. Text values are quoted and any single quote is doubled, numbers, true/false and NULL are left as literals.</p><p>Table and column names must be plain identifiers, which stops accidental or malicious fragments from slipping into the query. The tool warns when an UPDATE or DELETE has no WHERE clause. It builds standard SQL that works in MySQL, PostgreSQL and SQLite for common cases; always use parameterised queries in application code rather than pasting generated values.</p>',
    faq=[('Is the SQL safe to run?','Values are escaped, but the best practice in real applications is parameterised queries. Treat this as a drafting aid and review the statement before running it on important data.'),
         ('Does it support JOINs or GROUP BY?','Not yet. It covers single-table SELECT, INSERT, UPDATE and DELETE.'),
         ('Which database does it target?','Standard SQL that works on MySQL, PostgreSQL and SQLite for these statement types.')]))

SPECS.append(dict(
    slug='test-data-generator', cat='qa', name='Test Data Generator',
    title='Test Data Generator: Fake CSV & JSON Rows',
    h1='Test Data Generator',
    desc='Define columns and generate realistic fake test data as CSV or JSON: names, emails, phones, UUIDs, dates, numbers and custom lists. Optional seed for repeatable data.',
    lede='Design a schema, choose how many rows you need and download CSV or JSON. Add a seed to get the same data every time.',
    ui=r'''<div id="cols"></div>
<div class="action-row"><button type="button" class="secondary-btn" id="addc">Add column</button></div>
<div class="field-row">
<div class="field"><label for="n">Rows</label><input id="n" type="number" min="1" max="5000" value="10"></div>
<div class="field"><label for="fmt">Format</label><select id="fmt"><option value="csv">CSV</option><option value="json">JSON</option></select></div>
<div class="field"><label for="seed">Seed (optional)</label><input id="seed" placeholder="e.g. 42" autocomplete="off"></div>
</div>
<div class="action-row"><button type="button" class="primary-btn" id="go">Generate</button><button type="button" class="secondary-btn" data-copy="out">Copy</button><button type="button" class="secondary-btn" id="dl">Download</button></div>
<div class="result"><div class="err" id="err" role="alert"></div><textarea id="out" class="output-box mono" rows="12" readonly aria-label="Generated data"></textarea></div>
<p class="mini-note">All values are fictional. Emails use the reserved example.com domain and phone numbers use fictional ranges.</p>''',
    js=r'''
const FN=['Ava','Liam','Noah','Emma','Olivia','Ethan','Mia','Lucas','Amara','Omar','Fatima','Yusuf','Aisha','Zain','Sofia','Mateo','Hana','Ravi','Priya','Chen','Mei','Kenji','Ines','Leila','Daniel','Grace','Samuel','Nora','Ibrahim','Layla'];
const LN=['Smith','Johnson','Khan','Patel','Garcia','Nguyen','Ahmed','Brown','Lee','Martin','Silva','Ali','Wilson','Kumar','Rossi','Tanaka','Hassan','Clark','Lopez','Anderson','Shah','Ortiz','Walker','Hussain','Moore','Young','Cohen','Sato','Ivanov','Baker'];
const CITY=['London','Toronto','Dubai','Karachi','Mumbai','Berlin','Sydney','Austin','Singapore','Cairo','Madrid','Seattle','Nairobi','Lisbon','Doha','Chicago','Auckland','Paris'];
const COUNTRY=['United Kingdom','Canada','United Arab Emirates','Pakistan','India','Germany','Australia','United States','Singapore','Egypt','Spain','Kenya','Portugal','Qatar','New Zealand','France'];
const COMP=['Northwind','Bluepeak','Greenfield','Ironleaf','Brightwave','Stonebridge','Silverline','Oakridge','Cloudnine','Redwood'],CSFX=['Labs','Group','Systems','Studio','Partners','Works','Holdings'];
const STREET=['Maple','Oak','Cedar','Park','High','Station','Lake','Hill','Church','Mill'],STT=['Street','Avenue','Road','Lane','Drive'];
const TYPES={
 id:['Sequential ID','Start at (default 1)'],first:['First name',''],last:['Last name',''],full:['Full name',''],email:['Email',''],phone:['Phone',''],
 uuid:['UUID',''],int:['Integer','min,max (default 0,100)'],dec:['Decimal','min,max (default 0,100)'],bool:['Boolean',''],
 date:['Date','from,to as YYYY-MM-DD'],city:['City',''],country:['Country',''],company:['Company',''],address:['Street address',''],list:['Pick from list','a, b, c']};
function rng(seedStr){let h=1779033703^seedStr.length;for(let i=0;i<seedStr.length;i++){h=Math.imul(h^seedStr.charCodeAt(i),3432918353);h=h<<13|h>>>19}
  let a=(h^h>>>16)>>>0;return function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function addCol(name,type,arg){
  const d=document.createElement('div');d.className='field-row';d.style.alignItems='end';
  d.innerHTML='<div class="field"><label>Column name</label><input class="cn" aria-label="Column name" autocomplete="off"></div><div class="field"><label>Type</label><select class="ct" aria-label="Column type">'+Object.keys(TYPES).map(k=>'<option value="'+k+'">'+TYPES[k][0]+'</option>').join('')+'</select></div><div class="field"><label>Options</label><input class="ca" aria-label="Column options" autocomplete="off"></div><button type="button" class="secondary-btn rm" aria-label="Remove column">×</button>';
  d.querySelector('.cn').value=name||'';d.querySelector('.ct').value=type||'first';d.querySelector('.ca').value=arg||'';
  const hint=()=>{d.querySelector('.ca').placeholder=TYPES[d.querySelector('.ct').value][1]};hint();d.querySelector('.ct').onchange=hint;
  d.querySelector('.rm').onclick=()=>d.remove();$('cols').appendChild(d);
}
const csvCell=v=>{v=String(v);return /[",\n\r]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v};
function gen(){
  const err=$('err');err.textContent='';$('out').value='';
  const cols=[...document.querySelectorAll('#cols .field-row')].map(r=>({n:r.querySelector('.cn').value.trim(),t:r.querySelector('.ct').value,a:r.querySelector('.ca').value.trim()}));
  if(!cols.length){err.textContent='Add at least one column.';return}
  const names=new Set();for(const c of cols){if(!c.n){err.textContent='Every column needs a name.';return}if(names.has(c.n)){err.textContent='Duplicate column name: '+c.n;return}names.add(c.n)}
  const n=Math.max(1,Math.min(5000,parseInt($('n').value,10)||10));
  const seed=$('seed').value.trim();const r=seed?rng(seed):Math.random;
  const pick=a=>a[Math.floor(r()*a.length)],ri=(a,b)=>Math.floor(r()*(b-a+1))+a;
  const args=c=>c.a.split(',').map(x=>x.trim());
  for(const c of cols){if(c.t==='list'&&!c.a){err.textContent='Column "'+c.n+'" needs a comma-separated list of options.';return}
    if(c.t==='int'||c.t==='dec'){const a=c.a?args(c).map(Number):[0,100];if(a.length!==2||a.some(isNaN)||a[0]>a[1]){err.textContent='Column "'+c.n+'": options must be "min,max" with min ≤ max.';return}}
    if(c.t==='date'&&c.a){const a=args(c);if(a.length!==2||a.some(x=>isNaN(Date.parse(x)))||Date.parse(a[0])>Date.parse(a[1])){err.textContent='Column "'+c.n+'": dates must be "from,to" as YYYY-MM-DD.';return}}}
  const uuid=()=>{const h=()=>Math.floor(r()*16).toString(16);let s='';for(let i=0;i<32;i++)s+=h();return s.slice(0,8)+'-'+s.slice(8,12)+'-4'+s.slice(13,16)+'-'+'89ab'[Math.floor(r()*4)]+s.slice(17,20)+'-'+s.slice(20)};
  const rows=[];
  for(let i=0;i<n;i++){const o={};let f=null,l=null;
    for(const c of cols){let v;
      switch(c.t){
        case 'id':v=(parseInt(c.a,10)||1)+i;break;
        case 'first':v=pick(FN);break;case 'last':v=pick(LN);break;
        case 'full':v=pick(FN)+' '+pick(LN);break;
        case 'email':f=pick(FN);l=pick(LN);v=(f+'.'+l+ri(1,99)).toLowerCase()+'@example.com';break;
        case 'phone':v='+1-555-01'+String(ri(0,99)).padStart(2,'0')+'-'+String(ri(0,9999)).padStart(4,'0');break;
        case 'uuid':v=uuid();break;
        case 'int':{const a=c.a?args(c).map(Number):[0,100];v=ri(a[0],a[1]);break}
        case 'dec':{const a=c.a?args(c).map(Number):[0,100];v=(a[0]+r()*(a[1]-a[0])).toFixed(2);break}
        case 'bool':v=r()<0.5;break;
        case 'date':{const a=c.a?args(c).map(Date.parse):[Date.parse('2020-01-01'),Date.parse('2025-12-31')];v=new Date(a[0]+Math.floor(r()*(a[1]-a[0]+1))).toISOString().slice(0,10);break}
        case 'city':v=pick(CITY);break;case 'country':v=pick(COUNTRY);break;
        case 'company':v=pick(COMP)+' '+pick(CSFX);break;
        case 'address':v=ri(1,999)+' '+pick(STREET)+' '+pick(STT);break;
        case 'list':{const a=args(c).filter(x=>x.length);v=pick(a);break}
      }
      o[c.n]=v}
    rows.push(o)}
  let text;
  if($('fmt').value==='json')text=JSON.stringify(rows,null,2);
  else text=[cols.map(c=>csvCell(c.n)).join(',')].concat(rows.map(o=>cols.map(c=>csvCell(o[c.n])).join(','))).join('\n');
  $('out').value=text;
}
$('addc').onclick=()=>addCol('','first','');
$('go').onclick=gen;
$('dl').onclick=()=>{const t=$('out').value;if(!t)return;const j=$('fmt').value==='json';download('test-data.'+(j?'json':'csv'),t,j?'application/json':'text/csv')};
addCol('id','id','1');addCol('name','full','');addCol('email','email','');addCol('city','city','');addCol('age','int','18,65');gen();
''',
    about='<p>Build a schema by adding columns, each with a name, a type and optional settings (for example <code>18,65</code> for an integer range or <code>red, green, blue</code> for a pick-from-list column). Choose how many rows you need, then generate CSV for spreadsheets and imports or JSON for API mocks and fixtures.</p><p>Enter a seed to make the output repeatable: the same schema, row count and seed always produce the same data, which is useful for stable automated tests. Without a seed every run is different. Generated names, addresses and numbers are fictional; emails always use <code>example.com</code>, which is reserved for documentation.</p>',
    faq=[('Is this data real?','No. Every value is randomly assembled from fictional lists and is safe to use in test environments.'),
         ('How do I get the same data each time?','Type any value in the seed box. The same seed with the same columns and row count gives identical output.'),
         ('What is the row limit?','Up to 5,000 rows per run, generated in your browser.')]))

SPECS.append(dict(
    slug='test-case-generator', cat='qa', name='Test Case Generator',
    title='Test Case Generator: Positive, Negative & Boundary Cases',
    h1='Test Case Generator',
    desc='Describe your form fields and get positive, negative and boundary test cases with inputs and expected results. Export as CSV.',
    lede='List the fields on a form or API and generate positive, negative and boundary test cases for each, ready to export.',
    ui=r'''<div class="field"><label for="feat">Feature or screen name</label><input id="feat" value="Sign-up form" autocomplete="off"></div>
<div id="fl"></div>
<div class="action-row"><button type="button" class="secondary-btn" id="addf">Add field</button></div>
<div class="action-row"><button type="button" class="primary-btn" id="go">Generate test cases</button><button type="button" class="secondary-btn" id="csv">Download CSV</button><button type="button" class="secondary-btn" data-copy="plain">Copy as text</button></div>
<div class="result"><div class="err" id="err" role="alert"></div><div id="sum" class="mini-note"></div><div style="overflow:auto"><table class="tbl" id="tb"></table></div><textarea id="plain" hidden></textarea></div>''',
    js=r'''
const KINDS={text:'Text',email:'Email',number:'Number',password:'Password',date:'Date',select:'Dropdown'};
function addField(n,k,req,min,max){
  const d=document.createElement('div');d.className='field-row';d.style.alignItems='end';
  d.innerHTML='<div class="field"><label>Field name</label><input class="fn" aria-label="Field name" autocomplete="off"></div><div class="field"><label>Type</label><select class="fk" aria-label="Field type">'+Object.keys(KINDS).map(x=>'<option value="'+x+'">'+KINDS[x]+'</option>').join('')+'</select></div><div class="field" style="max-width:110px"><label class="lmin">Min length</label><input class="fmin" aria-label="Minimum" type="number" min="0"></div><div class="field" style="max-width:110px"><label class="lmax">Max length</label><input class="fmax" aria-label="Maximum" type="number" min="0"></div><label class="check"><input class="fr" type="checkbox" aria-label="Required"> Required</label><button type="button" class="secondary-btn rm" aria-label="Remove field">×</button>';
  d.querySelector('.fn').value=n||'';d.querySelector('.fk').value=k||'text';d.querySelector('.fr').checked=!!req;d.querySelector('.fmin').value=min==null?'':min;d.querySelector('.fmax').value=max==null?'':max;
  const lab=()=>{const num=d.querySelector('.fk').value==='number';d.querySelector('.lmin').textContent=num?'Min value':'Min length';d.querySelector('.lmax').textContent=num?'Max value':'Max length'};lab();d.querySelector('.fk').onchange=lab;
  d.querySelector('.rm').onclick=()=>d.remove();$('fl').appendChild(d);
}
let cases=[];
function gen(){
  const err=$('err');err.textContent='';cases=[];
  const feat=$('feat').value.trim()||'Feature';
  const fields=[...document.querySelectorAll('#fl .field-row')].map(r=>({n:r.querySelector('.fn').value.trim(),k:r.querySelector('.fk').value,req:r.querySelector('.fr').checked,min:r.querySelector('.fmin').value===''?null:+r.querySelector('.fmin').value,max:r.querySelector('.fmax').value===''?null:+r.querySelector('.fmax').value}));
  if(!fields.length){err.textContent='Add at least one field.';return}
  for(const f of fields){if(!f.n){err.textContent='Every field needs a name.';return}if(f.min!=null&&f.max!=null&&f.min>f.max){err.textContent='Field "'+f.n+'": min cannot be greater than max.';return}}
  const add=(f,type,scenario,input,expected)=>cases.push({id:'TC-'+String(cases.length+1).padStart(3,'0'),field:f.n,type:type,scenario:scenario,input:input,expected:expected});
  const rep=(c,n)=>new Array(n+1).join(c);
  for(const f of fields){
    const N=f.n;
    if(f.req){add(f,'Negative','Leave '+N+' empty','(empty)','Validation error shown: '+N+' is required; form not submitted');
      add(f,'Negative',N+' contains only spaces','"   "','Treated as empty; required error shown')}
    else add(f,'Positive',N+' left empty (optional)','(empty)','Form accepted; no error for '+N);
    if(f.k==='text'||f.k==='password'){
      add(f,'Positive','Valid '+N,f.k==='password'?'Str0ng!Passw0rd':'Sample value','Accepted');
      if(f.min!=null&&f.min>0){add(f,'Boundary',N+' exactly at minimum length ('+f.min+')',rep('a',f.min),'Accepted');if(f.min>1)add(f,'Boundary',N+' one below minimum ('+(f.min-1)+')',rep('a',f.min-1),'Validation error: minimum length is '+f.min)}
      if(f.max!=null){add(f,'Boundary',N+' exactly at maximum length ('+f.max+')',rep('a',f.max),'Accepted');add(f,'Boundary',N+' one above maximum ('+(f.max+1)+')',rep('a',f.max+1),'Rejected or truncated; error shown for maximum length '+f.max)}
      add(f,'Negative',N+' with HTML/script characters','<scr'+'ipt>alert(1)<'+'/scr'+'ipt>','Input escaped or rejected; no script executes');
      add(f,'Negative',N+' with SQL metacharacters',"' OR '1'='1",'Treated as plain text; no query error or data exposure');
      add(f,'Edge',N+' with Unicode and emoji','Zoë 李 😀','Handled correctly (accepted or clear message), stored and displayed intact');
      if(f.k==='password'){add(f,'Negative',N+' too weak','12345','Strength/validation message shown');add(f,'Edge',N+' is masked on screen','(typed value)','Characters hidden; no value in URL or logs')}}
    if(f.k==='email'){
      add(f,'Positive','Valid '+N,'user@example.com','Accepted');add(f,'Positive',N+' with plus tag and subdomain','user+tag@mail.example.co.uk','Accepted');
      ['plainaddress','user@','@example.com','user@@example.com','user@example','user name@example.com'].forEach(v=>add(f,'Negative','Invalid '+N+' format',v,'Validation error: enter a valid email'));
      add(f,'Edge',N+' with leading/trailing spaces','  user@example.com  ','Trimmed and accepted, or clear error');add(f,'Edge',N+' in upper case','USER@EXAMPLE.COM','Accepted; treated case-insensitively')}
    if(f.k==='number'){
      add(f,'Positive','Valid '+N,f.min!=null&&f.max!=null?String(Math.round((f.min+f.max)/2)):'10','Accepted');
      if(f.min!=null){add(f,'Boundary',N+' at minimum ('+f.min+')',String(f.min),'Accepted');add(f,'Boundary',N+' below minimum ('+(f.min-1)+')',String(f.min-1),'Validation error: minimum is '+f.min)}
      if(f.max!=null){add(f,'Boundary',N+' at maximum ('+f.max+')',String(f.max),'Accepted');add(f,'Boundary',N+' above maximum ('+(f.max+1)+')',String(f.max+1),'Validation error: maximum is '+f.max)}
      add(f,'Negative',N+' with letters','abc','Rejected: numbers only');add(f,'Edge',N+' is zero','0','Accepted or rejected according to rules');add(f,'Edge',N+' negative','-1','Accepted or rejected according to rules');add(f,'Edge',N+' decimal','1.5','Accepted or rejected according to rules');add(f,'Edge',N+' very large','99999999999999999999','Handled without error or overflow')}
    if(f.k==='date'){
      add(f,'Positive','Valid '+N,'2025-06-15','Accepted');add(f,'Negative','Impossible date','2025-02-30','Validation error');add(f,'Negative','Wrong format','15/6/25xx','Validation error');
      add(f,'Boundary','Leap day','2024-02-29','Accepted');add(f,'Boundary','Non-leap Feb 29','2025-02-29','Validation error');add(f,'Edge','Date in the past','1900-01-01','Accepted or rejected according to rules');add(f,'Edge','Date in the far future','2999-12-31','Accepted or rejected according to rules')}
    if(f.k==='select'){
      add(f,'Positive','Choose each valid option for '+N,'(each option in turn)','Accepted; correct value saved');add(f,'Negative','Submit default placeholder for '+N,'(Select…)',f.req?'Validation error: choose an option':'Accepted as empty');add(f,'Negative','Tampered value for '+N,'(value not in list)','Rejected server-side')}
  }
  add({n:'(form)'},'Positive','Submit '+feat+' with all fields valid','(all valid)','Success confirmation; data saved once');
  add({n:'(form)'},'Negative','Submit '+feat+' with every field empty','(all empty)','Errors for each required field; nothing saved');
  add({n:'(form)'},'Edge','Double-click Submit','(valid data, two quick clicks)','Only one record created');
  add({n:'(form)'},'Edge','Press Enter key to submit','(valid data)','Behaves same as clicking Submit');
  add({n:'(form)'},'Edge','Keyboard-only: tab through all fields','(Tab / Shift+Tab)','Logical focus order, visible focus, labels read by screen reader');
  render(feat);
}
function render(feat){
  const tb=$('tb');tb.innerHTML='<thead><tr><th>ID</th><th>Field</th><th>Type</th><th>Scenario</th><th>Input</th><th>Expected result</th></tr></thead><tbody>'+cases.map(c=>'<tr><td>'+esc(c.id)+'</td><td>'+esc(c.field)+'</td><td>'+c.type+'</td><td>'+esc(c.scenario)+'</td><td class="mono">'+esc(c.input)+'</td><td>'+esc(c.expected)+'</td></tr>').join('')+'</tbody>';
  const cnt={};cases.forEach(c=>cnt[c.type]=(cnt[c.type]||0)+1);
  $('sum').textContent=cases.length+' test cases for “'+feat+'”: '+Object.keys(cnt).map(k=>cnt[k]+' '+k.toLowerCase()).join(', ')+'.';
  $('plain').value=cases.map(c=>c.id+' ['+c.type+'] '+c.scenario+'\n  Input: '+c.input+'\n  Expected: '+c.expected).join('\n\n');
}
const cc=v=>{v=String(v);return /[",\n\r]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v};
$('csv').onclick=()=>{if(!cases.length)return;download('test-cases.csv',['ID,Field,Type,Scenario,Input,Expected result'].concat(cases.map(c=>[c.id,c.field,c.type,c.scenario,c.input,c.expected].map(cc).join(','))).join('\n'),'text/csv')};
$('addf').onclick=()=>addField('','text',false);$('go').onclick=gen;
addField('Full name','text',true,2,50);addField('Email','email',true);addField('Password','password',true,8,64);addField('Age','number',false,18,99);gen();
''',
    about='<p>Add each input on the form or API request and say what type it is, whether it is required and its limits. The generator produces positive cases (should work), negative cases (should be rejected), boundary cases at and just beyond each limit, and edge cases such as Unicode input, SQL and script characters, and keyboard use.</p><p>The list is a starting point built from common testing techniques (boundary value analysis and equivalence partitioning). Remove cases that do not apply and add the business rules only you know. Export it as CSV for a test-management tool or spreadsheet.</p>',
    faq=[('Does it understand my application?','No. It applies standard testing patterns to the field types and limits you enter, so review and extend the list with your own business rules.'),
         ('Can I import the cases elsewhere?','Yes. Download the CSV and import it into a spreadsheet or test-management tool.'),
         ('Is anything sent to a server?','No. Cases are generated in your browser.')]))

SPECS.append(dict(
    slug='business-name-generator', cat='business', name='Business Name Generator',
    title='Business Name Generator: Brandable Name Ideas',
    h1='Business Name Generator',
    desc='Turn your keywords into brandable business name ideas using blends, suffixes, prefixes and short invented words. Includes domain-style handles. Runs in your browser.',
    lede='Enter a few words that describe your business and get dozens of name ideas built from your own keywords.',
    ui=r'''<div class="field"><label for="kw">Keywords (comma separated)</label><input id="kw" value="coffee, morning" autocomplete="off"></div>
<div class="field-row">
<div class="field"><label for="style">Style</label><select id="style"><option value="all">Mix of everything</option><option value="blend">Blends</option><option value="suffix">Keyword + suffix</option><option value="prefix">Prefix + keyword</option><option value="invent">Short invented words</option></select></div>
<div class="field"><label for="maxl">Max length</label><input id="maxl" type="number" min="4" max="30" value="14"></div>
</div>
<div class="action-row"><button type="button" class="primary-btn" id="go">Generate names</button></div>
<div class="result"><div class="err" id="err" role="alert"></div><div id="res" class="grid" style="grid-template-columns:repeat(auto-fill,minmax(200px,1fr))"></div></div>
<p class="mini-note">Ideas only. This tool does not check trademarks or whether a domain is available, so search both before you commit.</p>''',
    js=r'''
const SUF=['ly','ify','hub','lab','works','nest','base','wise','craft','ora','io','ful','ster','ville','point','loop','spot','stack','forge','mate'];
const PRE=['go','my','the','pure','true','bright','nova','neo','prime','alpha','blue','swift','urban','evergreen','micro','one','next','open','smart','daily'];
const VOW='aeiou',CON='bcdfghjklmnprstvz';
let seen=null;
function clean(w){return w.toLowerCase().replace(/[^a-z0-9]/g,'')}
function cap(w){return w.charAt(0).toUpperCase()+w.slice(1)}
function blend(a,b){const ia=Math.max(2,Math.ceil(a.length*0.6)),ib=Math.floor(b.length*0.4);return a.slice(0,ia)+b.slice(ib)}
function shuffle(a){for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));const t=a[i];a[i]=a[j];a[j]=t}return a}
function gen(){
  const err=$('err');err.textContent='';const res=$('res');res.innerHTML='';
  const kws=$('kw').value.split(',').map(clean).filter(Boolean);
  if(!kws.length){err.textContent='Enter at least one keyword.';return}
  const maxl=Math.max(4,Math.min(30,+$('maxl').value||14)),st=$('style').value;
  const set=new Set(),want=st==='all'?['blend','suffix','prefix','invent']:[st];
  const out=[];const add=(n,t)=>{const k=n.toLowerCase();if(n.length>=3&&n.length<=maxl&&!set.has(k)&&!kws.includes(k)){set.add(k);out.push({n:n,t:t})}};
  if(want.includes('suffix'))kws.forEach(k=>shuffle(SUF.slice()).slice(0,6).forEach(s=>add(cap(k)+s,'Keyword + suffix')));
  if(want.includes('prefix'))kws.forEach(k=>shuffle(PRE.slice()).slice(0,5).forEach(p=>add(cap(p)+k,'Prefix + keyword')));
  if(want.includes('blend')){kws.forEach(a=>kws.forEach(b=>{if(a!==b){add(cap(blend(a,b)),'Blend');add(cap(a)+cap(b),'Compound')}}));
    if(kws.length===1)shuffle(SUF.slice()).slice(0,4).forEach(s=>add(cap(blend(kws[0],s)),'Blend'))}
  if(want.includes('invent'))kws.forEach(k=>{const base=k.replace(/[aeiou]+$/,'');for(let i=0;i<6;i++){const tail=VOW[Math.floor(Math.random()*5)]+CON[Math.floor(Math.random()*CON.length)]+VOW[Math.floor(Math.random()*5)];add(cap(base.slice(0,Math.max(2,Math.min(5,base.length)))+tail),'Invented')}});
  if(!out.length){err.textContent='No names fit the length limit. Raise the max length or use shorter keywords.';return}
  shuffle(out).slice(0,36).forEach(o=>{const d=document.createElement('div');d.className='item';d.style.cssText='padding:12px;border:1px solid var(--line,#d2d2d7);border-radius:12px';
    d.innerHTML='<b style="font-size:1.1rem">'+esc(o.n)+'</b><div class="mini-note">'+o.t+' · '+esc(o.n.toLowerCase())+'.com</div><button type="button" class="secondary-btn" style="margin-top:8px">Copy</button>';
    d.querySelector('button').onclick=function(){copyText(o.n,this)};res.appendChild(d)});
}
$('go').onclick=gen;$('kw').addEventListener('keydown',e=>{if(e.key==='Enter')gen()});gen();
''',
    about='<p>Names are assembled from your own keywords using four methods: blends that merge two words, keyword plus a common suffix (such as <em>-ly</em> or <em>-hub</em>), a prefix in front of a keyword, and short invented words built from the start of a keyword. Press Generate again for a fresh set.</p><p>The domain-style handle shown under each name is a formatting suggestion only. Always check trademark databases and domain registrars before choosing a name.</p>',
    faq=[('Does it check if the domain is free?','No. It works fully in your browser and makes no lookups, so check availability at a registrar.'),
         ('Why do I get different results each time?','Blends and affixes are picked at random on every run, so generate again for more options.'),
         ('Can I use more than one keyword?','Yes. Separate keywords with commas and the tool will also combine them with each other.')]))

SPECS.append(dict(
    slug='resume-job-match-analyzer', cat='career', name='Resume & Job Match Analyzer',
    title='Resume & Job Description Keyword Matcher',
    h1='Resume & Job Match Analyzer',
    desc='Paste a job description and your resume to see which keywords from the job appear in your resume and which are missing. Private, in your browser, for any role.',
    lede='Compare your resume with a job posting. See the keywords the posting emphasises, which ones you already cover and which you are missing.',
    ui=r'''<div class="field"><label for="jd">Job description</label><textarea id="jd" rows="8" placeholder="Paste the job posting here"></textarea></div>
<div class="field"><label for="cv">Your resume text (optional)</label><textarea id="cv" rows="8" placeholder="Paste your resume text to compare. Leave empty to only analyse the job description."></textarea></div>
<div class="action-row"><button type="button" class="primary-btn" id="go">Analyze</button><button type="button" class="secondary-btn" id="clr">Clear</button></div>
<div class="result"><div class="err" id="err" role="alert"></div><div id="out"></div></div>''',
    js=r'''
const STOP=new Set(('a able about above across after all also am an and any are as at be because been before being below between both but by can could did do does doing down during each either else etc few for from further had has have having he her here hers him his how i if in into is it its just may me might more most must my no nor not of off on once only or other our ours out over own per same she should so some such than that the their theirs them then there these they this those through to too under until up us very via was we were what when where which while who whom why will with within without would you your yours able including include includes ability candidate candidates role roles job jobs position work working works team teams company looking seeking join years year plus strong good great excellent required requirements preferred responsibilities responsible experience experienced skills skill knowledge using use used new well need needs must etc will across within ensure support help provide providing'.split(' ')));
function tok(t){return (t.toLowerCase().replace(/[^a-z0-9+#.\/\s-]/g,' ').replace(/(^|\s)[.\-\/]+|[.\-\/]+(?=\s|$)/g,' ').match(/[a-z0-9][a-z0-9+#.\/-]*/g)||[])}
function terms(text){
  const w=tok(text),f={};
  const ok=x=>x.length>1&&!STOP.has(x)&&!/^\d+$/.test(x);
  w.forEach(x=>{if(ok(x))f[x]=(f[x]||0)+1});
  for(let i=0;i<w.length-1;i++){const a=w[i],b=w[i+1];if(ok(a)&&ok(b)){const k=a+' '+b;f[k]=(f[k]||0)+1}}
  return f}
function has(cvTokens,cvText,term){return term.indexOf(' ')>-1?cvText.indexOf(term)>-1:cvTokens.has(term)}
function run(){
  const err=$('err'),out=$('out');err.textContent='';out.innerHTML='';
  const jd=$('jd').value.trim(),cv=$('cv').value.trim();
  if(jd.split(/\s+/).length<20){err.textContent='Paste a fuller job description (at least about 20 words).';return}
  const f=terms(jd);
  let list=Object.keys(f).map(k=>({t:k,c:f[k]}));
  const uni=list.filter(x=>x.t.indexOf(' ')<0&&(x.c>1||x.t.length>3));
  const bi=list.filter(x=>x.t.indexOf(' ')>-1&&x.c>1);
  let top=uni.sort((a,b)=>b.c-a.c||a.t.localeCompare(b.t)).slice(0,25).concat(bi.sort((a,b)=>b.c-a.c).slice(0,8));
  // drop unigrams that only appear as part of a chosen phrase with equal count
  top=top.filter(x=>x.t.indexOf(' ')>-1||!bi.some(b=>b.t.split(' ').indexOf(x.t)>-1&&b.c>=x.c&&top.indexOf(b)>-1&&b.c===x.c));
  if(!top.length){err.textContent='Not enough repeated terms to analyse. Paste a longer posting.';return}
  let html='';
  if(!cv){
    html+='<h3>Terms the posting emphasises</h3><p class="mini-note">Ranked by how often they appear. Paste your resume above to see which you cover.</p><div class="chips">'+top.map(x=>'<span class="chip">'+esc(x.t)+' <small>×'+x.c+'</small></span>').join(' ')+'</div>';
  } else {
    const cvl=cv.toLowerCase(),ct=new Set(tok(cv));
    const hit=top.filter(x=>has(ct,cvl,x.t)),miss=top.filter(x=>!has(ct,cvl,x.t));
    const pct=Math.round(hit.length/top.length*100);
    html+='<div class="stat-grid"><div class="stat"><b>'+pct+'%</b><span>of '+top.length+' key terms found</span></div><div class="stat"><b>'+hit.length+'</b><span>matched</span></div><div class="stat"><b>'+miss.length+'</b><span>missing</span></div></div>';
    html+='<h3>Missing from your resume</h3>'+(miss.length?'<div class="chips">'+miss.map(x=>'<span class="chip">'+esc(x.t)+' <small>×'+x.c+'</small></span>').join(' ')+'</div><p class="mini-note">Add a term only where it honestly describes your experience. Using the posting’s own wording where it is true helps both people and keyword-based screening.</p>':'<p>Nothing missing. Every key term appears in your resume.</p>');
    html+='<h3>Already covered</h3><div class="chips">'+hit.map(x=>'<span class="chip">'+esc(x.t)+'</span>').join(' ')+'</div>';
  }
  html+='<p class="mini-note">This measures keyword overlap only. It is not an applicant-tracking-system score, and real employers also look at experience, results and fit.</p>';
  out.innerHTML=html;
}
$('go').onclick=run;$('clr').onclick=()=>{$('jd').value='';$('cv').value='';$('out').innerHTML='';$('err').textContent=''};
''',
    about='<p>Paste the job posting, and optionally your resume. The tool finds the words and two-word phrases that the posting repeats most, ignoring filler such as “the” or “experience”, then checks which of them appear in your resume.</p><p>It works for any occupation: nurses, accountants, developers or designers. Nothing is uploaded; the comparison is simple text matching in your browser. Treat the result as a prompt to review your wording, not as a score a hiring system will assign.</p>',
    faq=[('Is my resume stored?','No. The text stays in your browser and is not sent anywhere.'),
         ('Is the percentage an ATS score?','No. It only shows how many of the posting’s most repeated terms appear in your text.'),
         ('Should I add every missing keyword?','No. Add only terms that truthfully describe your experience, and use them in context rather than as a list.')]))
