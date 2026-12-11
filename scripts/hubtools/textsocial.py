import json
from tool_specs import SPECS

def _spec(slug):
    return next(s for s in SPECS if s['slug'] == slug)

# ------------------------------------------------------------ Case converter and text cleaner
SPECS.append(dict(
    slug='case-converter-text-cleaner', cat='text', name='Case Converter & Text Cleaner',
    title='Case Converter & Text Cleaner: Title, UPPER, camelCase, snake_case',
    h1='Case Converter & Text Cleaner',
    desc='Convert text to Title Case, UPPERCASE, lowercase, Sentence case, camelCase, snake_case or kebab-case, and clean it by removing extra spaces, blank lines, duplicate lines or HTML tags.',
    lede='Paste your text, click a button, and copy the result. Change the letter case or clean up messy text without leaving your browser.',
    ui=r'''<div class="field"><label for="inp">Your text</label><textarea id="inp" rows="7" placeholder="Paste or type your text here..."></textarea></div>
<h2 style="font-size:18px;margin:14px 0 8px">Change case</h2>
<div class="toggle-row" id="cases">
<button type="button" data-a="title">Title Case</button><button type="button" data-a="upper">UPPER CASE</button><button type="button" data-a="lower">lower case</button><button type="button" data-a="sentence">Sentence case</button><button type="button" data-a="camel">camelCase</button><button type="button" data-a="pascal">PascalCase</button><button type="button" data-a="snake">snake_case</button><button type="button" data-a="kebab">kebab-case</button><button type="button" data-a="constant">CONSTANT_CASE</button>
</div>
<h2 style="font-size:18px;margin:14px 0 8px">Clean up</h2>
<div class="toggle-row" id="clean">
<button type="button" data-a="spaces">Remove extra spaces</button><button type="button" data-a="blank">Remove blank lines</button><button type="button" data-a="dupes">Remove duplicate lines</button><button type="button" data-a="html">Remove HTML tags</button><button type="button" data-a="breaks">Join into one line</button>
</div>
<div class="field"><label for="outp">Result</label><textarea id="outp" rows="7" readonly></textarea></div>
<div class="mini-note" id="msg" role="status"></div>
<div class="action-row"><button type="button" class="primary-btn" id="cp">Copy result</button><button type="button" class="secondary-btn" id="use">Use result as input</button><button type="button" class="secondary-btn" id="clr">Clear</button></div>''',
    js=r'''
const SMALL=new Set('a an and as at but by for in nor of on or per the to vs via'.split(' '));
const cap=w=>w.replace(/^([^\p{L}\p{N}]*)(\p{L})/u,(m,a,b)=>a+b.toUpperCase());
function title(s){
  const parts=s.split(/(\s+)/),idx=parts.map((p,i)=>/\S/.test(p)?i:-1).filter(i=>i>=0),first=idx[0],last=idx[idx.length-1];
  return parts.map((p,i)=>{
    if(!/\S/.test(p))return p;const l=p.toLowerCase();
    if(i!==first&&i!==last&&SMALL.has(l))return l;
    return l.split('-').map(cap).join('-');
  }).join('');
}
const WORDRE=/\p{Lu}?\p{Ll}+|\p{Lu}+(?!\p{Ll})|\p{N}+/gu;
const words=line=>line.match(WORDRE)||[];
const perLine=(s,f)=>s.split('\n').map(f).join('\n');
const ACT={
  upper:s=>s.toUpperCase(),lower:s=>s.toLowerCase(),title,
  sentence:s=>s.toLowerCase().replace(/(^|[.!?]\s+|\n\s*)(\p{L})/gu,(m,a,b)=>a+b.toUpperCase()).replace(/\bi\b/g,'I'),
  camel:s=>perLine(s,l=>words(l).map((w,i)=>i?cap(w.toLowerCase()):w.toLowerCase()).join('')),
  pascal:s=>perLine(s,l=>words(l).map(w=>cap(w.toLowerCase())).join('')),
  snake:s=>perLine(s,l=>words(l).map(w=>w.toLowerCase()).join('_')),
  kebab:s=>perLine(s,l=>words(l).map(w=>w.toLowerCase()).join('-')),
  constant:s=>perLine(s,l=>words(l).map(w=>w.toUpperCase()).join('_')),
  spaces:s=>perLine(s,l=>l.replace(/[ \t\u00a0]+/g,' ').trim()),
  blank:s=>s.split('\n').filter(l=>l.trim()!=='').join('\n'),
  dupes:s=>{const seen=new Set();return s.split('\n').filter(l=>{if(seen.has(l))return false;seen.add(l);return true}).join('\n')},
  breaks:s=>s.split(/\s*\n\s*/).filter(x=>x!=='').join(' '),
  html:s=>{const d=new DOMParser().parseFromString(s.replace(/<(script|style)[\s\S]*?<\/\1>/gi,'').replace(/<br\s*\/?>/gi,'\n').replace(/<\/(p|div|li|h[1-6]|tr)>/gi,'\n'),'text/html');return d.body.textContent.replace(/\n{3,}/g,'\n\n').trim()}
};
const NOTE={blank:'blank lines',dupes:'duplicate lines'};
function apply(a){
  const s=$('inp').value;if(!s){$('msg').textContent='Type or paste some text first.';$('outp').value='';return}
  const r=ACT[a](s);$('outp').value=r;
  let m='Done.';
  if(a==='blank'||a==='dupes'){const d=s.split('\n').length-(r?r.split('\n').length:0);m='Removed '+d+' '+NOTE[a]+'.'}
  else if(a==='spaces'||a==='html'||a==='breaks')m='Removed '+Math.max(0,[...s].length-[...r].length)+' characters.';
  $('msg').textContent=m;
}
document.querySelectorAll('#cases button,#clean button').forEach(b=>b.addEventListener('click',()=>apply(b.dataset.a)));
$('cp').addEventListener('click',()=>copyText($('outp').value,$('cp')));
$('use').addEventListener('click',()=>{if($('outp').value){$('inp').value=$('outp').value;$('outp').value='';$('msg').textContent='Result moved to the input box.'}});
$('clr').addEventListener('click',()=>{$('inp').value='';$('outp').value='';$('msg').textContent='';$('inp').focus()});
''',
    about='''<p>Type or paste text, then click the case or clean-up button you want. The converted text appears in the result box, and your original text stays untouched until you choose Use result as input, which lets you chain steps such as removing blank lines and then converting to Title Case.</p>
<p><strong>Title Case</strong> capitalises every word except short joining words such as a, an, the, of and in, unless they are the first or last word. <strong>Sentence case</strong> capitalises the first letter of each sentence. <strong>camelCase, PascalCase, snake_case, kebab-case</strong> and <strong>CONSTANT_CASE</strong> are the naming styles used in code. They split text at spaces, punctuation and capital letters and work on each line separately, so you can convert a whole list of names at once.</p>''',
    faq=[('Does Title Case follow a style guide?', 'It uses a common rule: capitalise all words except short articles, conjunctions and prepositions, with the first and last word always capitalised. Style guides differ slightly, so check names and brands after converting.'),
         ('Can I convert many lines at once?', 'Yes. The code case buttons (camelCase, snake_case and so on) convert each line on its own, which makes it easy to rename a list of variables or column names.'),
         ('How does Remove HTML tags work?', 'It reads your text as HTML in a safe, inert way and keeps only the visible text. Scripts and styles are dropped and the page is never run.'),
         ('Is my text uploaded?', 'No. Everything happens in your browser and nothing is stored or sent.')]))

# ------------------------------------------------------------ Word counter (upgrade of the existing tool)
_w = _spec('word-counter')
_w['cat'] = 'text'
_w['title'] = 'Word Counter: Words, Characters, Reading Time & Social Limits'
_w['desc'] = 'Count words, characters, sentences and paragraphs, see reading and speaking time, and check live character limits for Instagram, X, LinkedIn and YouTube. Free and private.'
_w['lede'] = 'Paste or type your text to count words and characters, see how long it takes to read, and check it against the character limits of Instagram, X, LinkedIn and YouTube.'
_w['ui'] = _w['ui'].replace('<div id="kw"></div>', '<h2 style="font-size:18px;margin:22px 0 4px">Social media character limits</h2><div id="lim"></div>\n<div id="kw"></div>')
_w['js'] = _w['js'].replace('<h2 class="h3s" style="margin-top:22px">Most used words</h3>', '<h2 style="font-size:18px;margin:22px 0 4px">Most used words</h2>') + r'''
const LIMITS=[['Instagram caption',2200],['Instagram bio',150],['X (Twitter) post',280],['LinkedIn post',3000],['YouTube title',100],['YouTube description',5000]];
function xLen(t){return [...t.replace(/https?:\/\/\S+/g,'x'.repeat(23))].length}
function limits(){
  const t=$('txt').value;
  $('lim').innerHTML=LIMITS.map(([n,m],i)=>{
    const c=n.indexOf('X ')===0?xLen(t):[...t].length,p=Math.min(100,c/m*100),over=c>m,warn=c>m*.9;
    return '<div class="lim-row" style="margin:10px 0"><div style="display:flex;justify-content:space-between;font-size:14px"><span>'+n+'</span><span style="color:'+(over?'#ef4444':'var(--text-2)')+'">'+c.toLocaleString()+' / '+m.toLocaleString()+(over?' ('+(c-m).toLocaleString()+' over)':'')+'</span></div><div role="progressbar" aria-label="'+n+' limit used" aria-valuemin="0" aria-valuemax="'+m+'" aria-valuenow="'+Math.min(c,m)+'" style="height:8px;border-radius:6px;background:var(--bg-alt);overflow:hidden;margin-top:5px"><div style="width:'+p+'%;height:100%;background:'+(over?'#ef4444':warn?'#f59e0b':'#22c55e')+'"></div></div></div>';
  }).join('')+'<p class="mini-note">X counts every link as 23 characters, which is applied above. Platforms can change their limits, and some count emoji or non-Latin letters as more than one character.</p>';
}
$('txt').addEventListener('input',limits);$('clr').addEventListener('click',limits);limits();
'''
_w['about'] = _w['about'] + '''<p>The social media bars compare your text with the usual limits: Instagram captions 2,200 characters and bios 150, X posts 280, LinkedIn posts 3,000, YouTube titles 100 and YouTube descriptions 5,000. Each bar turns amber above 90% and red once you go over.</p>'''
_w['faq'] = list(_w['faq']) + [('What are the character limits for social media?', 'Instagram captions allow 2,200 characters and bios 150. X posts allow 280. LinkedIn posts allow 3,000. YouTube titles allow 100 characters and descriptions 5,000. Limits can change, so check the app if a post is rejected.')]

# ------------------------------------------------------------ Instagram and LinkedIn formatter
_STYLES = {
 'Bold': {'U': 0x1D5D4, 'l': 0x1D5EE, 'd': 0x1D7EC},
 'Italic': {'U': 0x1D608, 'l': 0x1D622},
 'Bold italic': {'U': 0x1D63C, 'l': 0x1D656},
 'Serif bold': {'U': 0x1D400, 'l': 0x1D41A, 'd': 0x1D7CE},
 'Serif italic': {'U': 0x1D434, 'l': 0x1D44E, 'x': {'h': 0x210E}},
 'Monospace': {'U': 0x1D670, 'l': 0x1D68A, 'd': 0x1D7F6},
 'Script': {'U': 0x1D49C, 'l': 0x1D4B6, 'x': {'B': 0x212C, 'E': 0x2130, 'F': 0x2131, 'H': 0x210B, 'I': 0x2110, 'L': 0x2112, 'M': 0x2133, 'R': 0x211B, 'e': 0x212F, 'g': 0x210A, 'o': 0x2134}},
 'Double-struck': {'U': 0x1D538, 'l': 0x1D552, 'd': 0x1D7D8, 'x': {'C': 0x2102, 'H': 0x210D, 'N': 0x2115, 'P': 0x2119, 'Q': 0x211A, 'R': 0x211D, 'Z': 0x2124}},
 'Circled': {'U': 0x24B6, 'l': 0x24D0},
}
SPECS.append(dict(
    slug='instagram-linkedin-text-formatter', cat='text', name='Instagram & LinkedIn Formatter',
    title='Instagram Caption Line Break Fixer & LinkedIn Bold Text Generator',
    h1='Instagram & LinkedIn Text Formatter',
    desc='Keep line breaks and blank lines in Instagram captions with an invisible spacer, and make bold, italic and stylish Unicode text for LinkedIn posts and social bios. Free and private.',
    lede='Fix the spacing of Instagram captions and make bold, italic and fancy text for LinkedIn posts and bios. Copy the result and paste it straight into the app.',
    ui=r'''<div class="toggle-row" id="mode" role="group" aria-label="Formatter"><button type="button" data-m="ig" class="active" aria-pressed="true">Instagram line breaks</button><button type="button" data-m="st" aria-pressed="false">Bold &amp; stylish text</button></div>
<div id="p-ig">
<div class="field"><label for="igin">Your caption</label><textarea id="igin" rows="8" placeholder="Write or paste your caption. Leave blank lines where you want gaps."></textarea></div>
<div class="field"><label for="sp">Spacer for blank lines</label><select id="sp"><option value="2800">Invisible Braille blank (recommended)</option><option value="3164">Hangul filler</option><option value="00B7">Small dot (visible)</option></select></div>
<div class="field"><label for="igout">Formatted caption</label><textarea id="igout" rows="8" readonly></textarea></div>
<div class="stat-grid"><div class="stat"><b id="igc">0</b><span>characters (limit 2,200)</span></div><div class="stat"><b id="igl">0</b><span>blank lines kept</span></div></div>
<div class="action-row"><button type="button" class="primary-btn" id="igcp">Copy caption</button></div>
</div>
<div id="p-st" hidden>
<div class="field"><label for="stin">Your text</label><textarea id="stin" rows="3" placeholder="Type your headline, bio or sentence">Open to work</textarea></div>
<div id="styles"></div>
</div>
<div class="err" id="err" role="alert"></div>''',
    js=r'''
const STY=__STYLES__;
const ORD={A:65,a:97,'0':48};
function conv(s,st){
  return [...s].map(ch=>{
    if(st.x&&st.x[ch])return String.fromCodePoint(st.x[ch]);
    if(ch>='A'&&ch<='Z')return String.fromCodePoint(st.U+ch.charCodeAt(0)-65);
    if(ch>='a'&&ch<='z')return String.fromCodePoint(st.l+ch.charCodeAt(0)-97);
    if(ch>='0'&&ch<='9'){if(st.d)return String.fromCodePoint(st.d+ch.charCodeAt(0)-48);if(st.name==='Circled')return ch==='0'?'\u24ea':String.fromCodePoint(0x2460+ch.charCodeAt(0)-49)}
    return ch;
  }).join('');
}
Object.keys(STY).forEach(k=>STY[k].name=k);
const combine=(s,c)=>[...s].map(ch=>/\s/.test(ch)?ch:ch+c).join('');
function allStyles(t){
  const r=Object.keys(STY).map(k=>[k,conv(t,STY[k])]);
  r.push(['Underline',combine(t,'\u0332')],['Strikethrough',combine(t,'\u0336')]);
  return r;
}
let mode='ig';
function ig(){
  const sp=String.fromCodePoint(parseInt($('sp').value,16)),t=$('igin').value.replace(/\r\n?/g,'\n');
  let blanks=0;
  const out=t.split('\n').map(l=>{if(l.trim()===''){blanks++;return sp}return l}).join('\n');
  $('igout').value=t?out:'';$('igc').textContent=[...(t?out:'')].length.toLocaleString();$('igl').textContent=blanks;
}
function st(){
  const t=$('stin').value,box=$('styles');
  if(!t.trim()){box.innerHTML='<p class="mini-note">Type some text to see the styles.</p>';return}
  box.innerHTML=allStyles(t).map((r,i)=>'<div class="result-row" style="align-items:center;gap:10px"><span class="label" style="min-width:110px">'+esc(r[0])+'</span><span class="value" style="font-size:18px;font-weight:500;flex:1;word-break:break-word;text-align:left" data-s="'+i+'">'+esc(r[1])+'</span><button type="button" class="secondary-btn" data-c="'+i+'" style="padding:4px 12px">Copy</button></div>').join('')+
   '<p class="mini-note">These are special Unicode letters, not a font. Use them in short headlines and bios. Screen readers may read them badly and they are not searchable, so avoid them for whole posts. Digits and some symbols may stay plain in certain styles.</p>';
}
function run(){
  $('p-ig').hidden=mode!=='ig';$('p-st').hidden=mode!=='st';
  if(mode==='ig')ig();else st();
}
$('styles').addEventListener('click',e=>{const b=e.target.closest('[data-c]');if(b)copyText(allStyles($('stin').value)[+b.dataset.c][1],b)});
$('igcp').addEventListener('click',()=>copyText($('igout').value,$('igcp')));
document.querySelectorAll('#mode button').forEach(b=>b.addEventListener('click',()=>{mode=b.dataset.m;document.querySelectorAll('#mode button').forEach(x=>{x.classList.toggle('active',x===b);x.setAttribute('aria-pressed',String(x===b))});run()}));
['igin','sp','stin'].forEach(i=>$(i).addEventListener('input',run));
run();
'''.replace('__STYLES__', json.dumps(_STYLES)),
    about='''<p><strong>Instagram line breaks.</strong> When you paste a caption into Instagram, blank lines between paragraphs are often squashed together. A common fix is to put an invisible character on each blank line so the app sees it as content and keeps the gap. This tool adds that spacer for you. Write your caption with normal blank lines, copy the result, and paste it into Instagram. The default invisible character is the Braille blank (U+2800). If it ever shows as a small box on your device, try the Hangul filler or the visible dot.</p>
<p><strong>Bold and stylish text.</strong> LinkedIn and Instagram bios do not offer bold or italic. This tool swaps your letters for look-alike characters from the Unicode standard, so the styling travels with the text when you paste it. It works for A to Z and, where the style supports it, 0 to 9. It does not change accents or other alphabets.</p>''',
    faq=[('Why do Instagram captions lose blank lines?', 'Instagram trims empty lines in some situations, especially when text is pasted from another app. A line that contains an invisible character is not empty, so the gap is kept.'),
         ('Is the invisible character safe?', 'Yes. It is a normal Unicode character that shows as blank. It counts toward the 2,200 character caption limit, and the counter above includes it.'),
         ('Will bold text work everywhere?', 'It works anywhere that shows Unicode text, including LinkedIn, Instagram, X and WhatsApp. Very old devices or fonts may show empty boxes. Test a short line first.'),
         ('Is fancy text bad for accessibility or search?', 'Screen readers may read each character by name and search does not match it with plain text. Use it sparingly for headlines and bios, never for important links or whole posts.'),
         ('Is my text uploaded?', 'No. Everything is converted in your browser and nothing is stored or sent.')]))

# ------------------------------------------------------------ QR generator (upgrade of the existing tool)
_q = _spec('qr-code-generator')
_q['cat'] = 'text'
_q['title'] = 'QR Code Generator: URL, Wi-Fi, vCard & UPI Payment QR (PNG, SVG)'
_q['desc'] = 'Create QR codes for links, Wi-Fi login, contact vCards and UPI payments. Custom colours, optional centre logo, and PNG or SVG download. Generated in your browser, nothing is uploaded.'
_q['lede'] = 'Make a QR code for a link, Wi-Fi network, contact card or UPI payment. Pick your colours, add a logo if you like, and download it as PNG or SVG. It is created on your device and never uploaded.'
_q['ui'] = r'''<div class="toggle-row" id="tabs" role="group" aria-label="QR type"><button type="button" data-t="url" class="active" aria-pressed="true">URL / Text</button><button type="button" data-t="wifi" aria-pressed="false">Wi-Fi</button><button type="button" data-t="vcard" aria-pressed="false">vCard</button><button type="button" data-t="upi" aria-pressed="false">UPI payment</button></div>
<div id="t-url"><div class="field"><label for="txt">Text or URL</label><textarea id="txt" rows="3" placeholder="https://example.com"></textarea></div></div>
<div id="t-wifi" hidden>
<div class="field-row"><div class="field"><label for="ws">Network name (SSID)</label><input id="ws" autocomplete="off"></div><div class="field"><label for="wp">Password</label><input id="wp" autocomplete="off"></div></div>
<div class="field-row"><div class="field"><label for="wt">Security</label><select id="wt"><option value="WPA">WPA / WPA2 / WPA3</option><option value="WEP">WEP</option><option value="nopass">No password</option></select></div><div class="field"><label for="wh">Hidden network</label><select id="wh"><option value="">No</option><option value="true">Yes</option></select></div></div>
</div>
<div id="t-vcard" hidden>
<div class="field-row"><div class="field"><label for="vf">First name</label><input id="vf" autocomplete="off"></div><div class="field"><label for="vl">Last name</label><input id="vl" autocomplete="off"></div></div>
<div class="field-row"><div class="field"><label for="vo">Company</label><input id="vo" autocomplete="off"></div><div class="field"><label for="vt">Job title</label><input id="vt" autocomplete="off"></div></div>
<div class="field-row"><div class="field"><label for="vp">Phone</label><input id="vp" type="tel" autocomplete="off"></div><div class="field"><label for="ve">Email</label><input id="ve" type="email" autocomplete="off"></div></div>
<div class="field"><label for="vw">Website</label><input id="vw" type="url" autocomplete="off" placeholder="https://"></div>
</div>
<div id="t-upi" hidden>
<div class="field-row"><div class="field"><label for="ua">UPI ID</label><input id="ua" autocomplete="off" placeholder="name@bank"></div><div class="field"><label for="un">Payee name</label><input id="un" autocomplete="off"></div></div>
<div class="field-row"><div class="field"><label for="um">Amount in &#8377; (optional)</label><input id="um" type="number" min="0" step="0.01" inputmode="decimal"></div><div class="field"><label for="uo">Note (optional)</label><input id="uo" maxlength="50" autocomplete="off"></div></div>
<p class="mini-note">This makes a standard UPI payment QR that opens in any UPI app. It does not move money. Scan it with your own UPI app and check the name before sharing it.</p>
</div>
<div class="field-row">
<div class="field"><label for="ec">Error correction</label><select id="ec"><option value="L">Low (7%)</option><option value="M" selected>Medium (15%)</option><option value="Q">Quartile (25%)</option><option value="H">High (30%)</option></select></div>
<div class="field"><label for="size">Size (px)</label><input id="size" type="number" min="128" max="2048" step="16" value="512"></div>
</div>
<div class="field-row">
<div class="field"><label for="fg">Foreground</label><input id="fg" type="color" value="#000000"></div>
<div class="field"><label for="bg">Background</label><input id="bg" type="color" value="#ffffff"></div>
</div>
<div class="field"><label for="logo">Centre logo (optional, PNG, JPG or SVG)</label><input id="logo" type="file" accept="image/*"><button type="button" class="secondary-btn" id="nologo" hidden style="margin-top:6px">Remove logo</button></div>
<div class="result"><canvas id="cv" width="256" height="256" style="max-width:100%;height:auto;border-radius:12px;background:#fff" aria-label="QR code preview"></canvas><div class="err" id="err" role="alert"></div><div class="mini-note" id="warn" role="status"></div></div>
<div class="action-row"><button type="button" class="primary-btn" id="dlpng">Download PNG</button><button type="button" class="secondary-btn" id="dlsvg">Download SVG</button></div>
<p class="mini-note">For best scanning keep strong contrast, a dark code on a light background, and leave the white margin in place. Always test the finished code with your phone.</p>'''
_q['js'] = r'''
qrcode.stringToBytes=qrcode.stringToBytesFuncs['UTF-8'];
let qr=null,tab='url',logoImg=null,logoURL='';
const V=id=>$(id).value.trim();
const wesc=s=>s.replace(/([\;,:"])/g,'\\$1');
const vesc=s=>s.replace(/\\/g,'\\\\').replace(/\n/g,'\\n').replace(/([;,])/g,'\\$1');
function payload(){
  $('err').textContent='';
  if(tab==='url'){if(!$('txt').value){$('err').textContent='Enter some text or a URL.';return null}return $('txt').value}
  if(tab==='wifi'){
    if(!V('ws')){$('err').textContent='Enter the network name.';return null}
    const sec=$('wt').value;if(sec!=='nopass'&&!$('wp').value){$('err').textContent='Enter the Wi-Fi password, or choose No password.';return null}
    return 'WIFI:T:'+sec+';S:'+wesc($('ws').value)+';'+(sec!=='nopass'?'P:'+wesc($('wp').value)+';':'')+($('wh').value?'H:true;':'')+';';
  }
  if(tab==='vcard'){
    if(!V('vf')&&!V('vl')&&!V('vo')){$('err').textContent='Enter at least a name or a company.';return null}
    const L=['BEGIN:VCARD','VERSION:3.0','N:'+vesc(V('vl'))+';'+vesc(V('vf'))+';;;','FN:'+vesc((V('vf')+' '+V('vl')).trim()||V('vo'))];
    if(V('vo'))L.push('ORG:'+vesc(V('vo')));if(V('vt'))L.push('TITLE:'+vesc(V('vt')));
    if(V('vp'))L.push('TEL;TYPE=CELL:'+vesc(V('vp')));if(V('ve'))L.push('EMAIL:'+vesc(V('ve')));if(V('vw'))L.push('URL:'+V('vw'));
    L.push('END:VCARD');return L.join('\n');
  }
  const id=V('ua'),nm=V('un'),am=V('um');
  if(!/^[A-Za-z0-9._-]{2,}@[A-Za-z][A-Za-z0-9.-]{1,}$/.test(id)){$('err').textContent='Enter a valid UPI ID such as name@bank.';return null}
  if(am!==''&&!(parseFloat(am)>0&&/^\d+(\.\d{1,2})?$/.test(am))){$('err').textContent='Enter an amount above 0 with at most two decimals, or leave it blank.';return null}
  let u='upi://pay?pa='+encodeURIComponent(id).replace('%40','@');if(nm)u+='&pn='+encodeURIComponent(nm);if(am!=='')u+='&am='+parseFloat(am).toFixed(2);u+='&cu=INR';if(V('uo'))u+='&tn='+encodeURIComponent(V('uo'));
  return u;
}
function lum(h){const c=[1,3,5].map(i=>parseInt(h.substr(i,2),16)/255).map(v=>v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4));return .2126*c[0]+.7152*c[1]+.0722*c[2]}
function build(){
  const cv=$('cv'),warn=$('warn');warn.textContent='';qr=null;
  const t=payload();cv.getContext('2d').clearRect(0,0,cv.width,cv.height);if(t===null)return;
  let ec=$('ec').value;if(logoImg&&ec!=='H'){ec='H';warn.textContent='Error correction was set to High so the code still scans with a logo in the middle.'}
  try{qr=qrcode(0,ec);qr.addData(t);qr.make()}catch(e){$('err').textContent='That is too long for a QR code at this error-correction level. Shorten it or choose Low.';qr=null;return}
  draw(cv,Math.max(128,Math.min(2048,+$('size').value||512)));cv.style.width=Math.min(cv.width,320)+'px';
  const a=lum($('fg').value),b=lum($('bg').value),r=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);
  if(r<3)warn.textContent='Low contrast between the colours. This code may not scan. Use a darker foreground on a lighter background.';
  else if(a>b)warn.textContent=(warn.textContent?warn.textContent+' ':'')+'Light code on a dark background does not scan on some older apps.';
}
function logoBox(full){const s=full*.22;return {s:s,x:(full-s)/2,y:(full-s)/2}}
function draw(cv,px){
  const n=qr.getModuleCount(),m=4,cell=Math.floor(px/(n+2*m))||1,full=cell*(n+2*m);
  cv.width=full;cv.height=full;const c=cv.getContext('2d');
  c.fillStyle=$('bg').value;c.fillRect(0,0,full,full);c.fillStyle=$('fg').value;
  for(let r=0;r<n;r++)for(let q=0;q<n;q++)if(qr.isDark(r,q))c.fillRect((q+m)*cell,(r+m)*cell,cell,cell);
  if(logoImg){const b=logoBox(full),pad=b.s*.12;c.fillStyle=$('bg').value;c.fillRect(b.x-pad,b.y-pad,b.s+2*pad,b.s+2*pad);
    const k=Math.min(b.s/logoImg.width,b.s/logoImg.height),w=logoImg.width*k,h=logoImg.height*k;c.drawImage(logoImg,b.x+(b.s-w)/2,b.y+(b.s-h)/2,w,h)}
}
function svg(){
  const n=qr.getModuleCount(),m=4,s=n+2*m;let d='';
  for(let r=0;r<n;r++)for(let q=0;q<n;q++)if(qr.isDark(r,q))d+='M'+(q+m)+','+(r+m)+'h1v1h-1z';
  let logo='';
  if(logoImg){const b=logoBox(s),pad=b.s*.12,k=Math.min(b.s/logoImg.width,b.s/logoImg.height),w=logoImg.width*k,h=logoImg.height*k;
    logo='<rect x="'+(b.x-pad)+'" y="'+(b.y-pad)+'" width="'+(b.s+2*pad)+'" height="'+(b.s+2*pad)+'" fill="'+$('bg').value+'"/><image href="'+logoURL+'" x="'+(b.x+(b.s-w)/2)+'" y="'+(b.y+(b.s-h)/2)+'" width="'+w+'" height="'+h+'"/>'}
  return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+s+' '+s+'" shape-rendering="crispEdges"><rect width="'+s+'" height="'+s+'" fill="'+$('bg').value+'"/><path d="'+d+'" fill="'+$('fg').value+'"/>'+logo+'</svg>';
}
document.querySelectorAll('#tabs button').forEach(b=>b.addEventListener('click',()=>{
  tab=b.dataset.t;document.querySelectorAll('#tabs button').forEach(x=>{x.classList.toggle('active',x===b);x.setAttribute('aria-pressed',String(x===b))});
  ['url','wifi','vcard','upi'].forEach(t=>$('t-'+t).hidden=t!==tab);build();
}));
document.querySelector('.tool-panel').addEventListener('input',e=>{if(e.target.id!=='logo')build()});
$('logo').addEventListener('change',()=>{
  const f=$('logo').files[0];if(!f)return;
  if(!/^image\//.test(f.type)){$('err').textContent='Choose an image file.';return}
  if(f.size>2*1024*1024){$('err').textContent='Choose a logo smaller than 2 MB.';return}
  const r=new FileReader();r.onload=()=>{const im=new Image();im.onload=()=>{logoImg=im;logoURL=r.result;$('nologo').hidden=false;build()};im.onerror=()=>{$('err').textContent='That image could not be read.'};im.src=r.result};r.readAsDataURL(f);
});
$('nologo').addEventListener('click',()=>{logoImg=null;logoURL='';$('logo').value='';$('nologo').hidden=true;build()});
$('dlpng').onclick=()=>{if(!qr)return;const cv=document.createElement('canvas');draw(cv,Math.max(128,Math.min(2048,+$('size').value||512)));cv.toBlob(b=>{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='qr-code.png';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),500)})};
$('dlsvg').onclick=()=>{if(qr)download('qr-code.svg',svg(),'image/svg+xml')};
$('txt').value='https://freetoolhubs.in';build();
'''
_q['about'] = '''<p>Pick what the code should contain: a link or text, Wi-Fi login details, a contact card (vCard), or a UPI payment request. The code updates as you type. Choose an error-correction level (higher levels survive more damage but need a denser pattern), set the colours and size, optionally add a logo, and download it as PNG or SVG.</p>
<p>A Wi-Fi code lets guests join your network by scanning it. A vCard code saves your contact details to their phone. A UPI code opens a payment screen in any UPI app with your UPI ID, name and optional amount filled in. A logo covers part of the middle of the code, so the page switches error correction to High to keep it scannable. Always test the finished code with a phone before you print it.</p>'''
_q['faq'] = [('Is my text, Wi-Fi password or UPI ID uploaded?', 'No. The QR code is drawn in your browser and nothing leaves your device.'),
             ('Do the codes expire?', 'No. These are static codes: the data is stored in the pattern itself, so they work forever and have no tracking or redirect.'),
             ('Does the UPI QR work with every UPI app?', 'It uses the standard UPI payment link that apps such as Google Pay, PhonePe and Paytm read. Test it with your own app and confirm the payee name before sharing it. Merchant accepting-payments QR codes issued by a bank or payment provider may carry extra fields that this generator does not add.'),
             ('Will my logo block scanning?', 'A small logo in the middle is fine because the code has built-in error correction. This tool keeps the logo to about a fifth of the width and uses High error correction. Test it before printing.'),
             ('Which error-correction level should I use?', 'Medium suits most uses. High is used automatically with a logo, and is also best if the code will be printed small or may get scuffed.')]
