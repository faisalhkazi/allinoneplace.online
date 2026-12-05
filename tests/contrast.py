"""Contrast + layout sweep over every page in sitemap.xml, in dark (default) and light themes.
Flags text with contrast < 3:1 against its effective solid background, console errors and horizontal overflow."""
import re, sys
from playwright.sync_api import sync_playwright
urls = re.findall(r'<loc>https://allinoneplace.online(/[^<]*)</loc>', open('sitemap.xml').read())
JS = r'''()=>{
 function parse(c){const m=c.match(/rgba?\(([^)]+)\)/);if(!m)return null;const p=m[1].split(',').map(x=>parseFloat(x));return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1}}
 function lum(c){const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c.r)+.7152*f(c.g)+.0722*f(c.b)}
 function bgOf(el){let layers=[];let n=el;while(n&&n.nodeType===1){const cs=getComputedStyle(n);if(cs.backgroundImage&&cs.backgroundImage!=='none')return null;const c=parse(cs.backgroundColor);if(c&&c.a>0){layers.push(c);if(c.a>=.99)break}n=n.parentElement}
  let base={r:255,g:255,b:255,a:1};if(!layers.length||layers[layers.length-1].a<.99){const root=getComputedStyle(document.body);const rb=parse(root.backgroundColor);if(rb&&rb.a>0)base=rb;else{const hb=parse(getComputedStyle(document.documentElement).backgroundColor);if(hb&&hb.a>0)base=hb}}
  else base=layers.pop();
  while(layers.length){const t=layers.pop();base={r:t.r*t.a+base.r*(1-t.a),g:t.g*t.a+base.g*(1-t.a),b:t.b*t.a+base.b*(1-t.a),a:1}}return base}
 const out=[],seen=new Set();
 const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let t;
 while(t=w.nextNode()){const txt=t.nodeValue.trim();if(!txt)continue;const el=t.parentElement;if(!el||['SCRIPT','STYLE','NOSCRIPT'].includes(el.tagName))continue;
  const r=el.getBoundingClientRect();if(r.width<2||r.height<2)continue;const cs=getComputedStyle(el);if(cs.visibility==='hidden'||cs.display==='none'||parseFloat(cs.opacity)<.05)continue;
  let hid=false,a=el;while(a){if(a.hidden||getComputedStyle(a).display==='none'){hid=true;break}a=a.parentElement}if(hid)continue;
  const fg=parse(cs.color),bg=bgOf(el);if(!fg||!bg)continue;
  const op=parseFloat(cs.opacity);const fgb={r:fg.r*fg.a+bg.r*(1-fg.a),g:fg.g*fg.a+bg.g*(1-fg.a),b:fg.b*fg.a+bg.b*(1-fg.a)};
  const L1=lum(fgb),L2=lum(bg),ratio=(Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);
  if(ratio<3){const key=el.tagName+'.'+el.className+'|'+txt.slice(0,20);if(seen.has(key))continue;seen.add(key);out.push({sel:el.tagName.toLowerCase()+(el.id?'#'+el.id:'')+(el.className&&typeof el.className==='string'?'.'+el.className.trim().split(/\s+/).join('.'):''),txt:txt.slice(0,24),ratio:Math.round(ratio*100)/100})}}
 document.querySelectorAll('input:not([type=hidden]):not([type=checkbox]):not([type=radio]):not([type=range]):not([type=file]):not([type=color]),select,textarea').forEach(el=>{
  const r=el.getBoundingClientRect();if(r.width<2||r.height<2)return;const cs=getComputedStyle(el);const fg=parse(cs.color),bg=bgOf(el);if(!fg||!bg)return;
  const L1=lum(fg),L2=lum(bg),ratio=(Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);
  if(ratio<3)out.push({sel:'FIELD '+el.tagName.toLowerCase()+(el.id?'#'+el.id:''),txt:'(input text)',ratio:Math.round(ratio*100)/100})});
 return out.slice(0,12)}''' 
res = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    for theme, vw in (('dark', 1200), ('light', 1200), ('dark', 390)):
        ctx = b.new_context(viewport={'width': vw, 'height': 900})
        ctx.add_init_script("try{localStorage.setItem('aop-theme','\"%s\"');localStorage.setItem('aop-consent','declined')}catch(e){}" % theme)
        pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        for u in urls:
            errs.clear()
            try: pg.goto('http://127.0.0.1:8765' + u, wait_until='load'); pg.wait_for_timeout(450)
            except Exception as e: res[(theme + str(vw), u)] = ['LOAD ' + str(e)[:80]]; continue
            f = pg.evaluate(JS); ov = pg.evaluate('document.documentElement.scrollWidth>innerWidth+2')
            iss = ['%s "%s" %.2f' % (x['sel'], x['txt'], x['ratio']) for x in f] + (['H-OVERFLOW'] if ov else []) + ['JSERR ' + e[:80] for e in errs]
            if iss: res[(theme + str(vw), u)] = iss
        ctx.close()
    b.close()
for (th, u), iss in sorted(res.items()):
    print(th, u)
    for i in iss: print('   ', i)
print('PAGES', len(urls), 'WITH ISSUES', len(res))
