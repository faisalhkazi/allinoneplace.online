import re,sys,json
from playwright.sync_api import sync_playwright
H='http://127.0.0.1:8765/'
urls=[l.split('<loc>')[1].split('</loc>')[0].replace('https://allinoneplace.online/','') for l in open('/home/faisal/website/sitemap.xml') if '<loc>' in l]
JS=r'''()=>{
const o=[];const vis=e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width>0&&r.height>0&&s.visibility!=='hidden'&&s.display!=='none'};
if(!document.documentElement.lang)o.push('no html lang');
if(!document.title||document.title.length<10)o.push('weak title');
if(!document.querySelector('meta[name=description]'))o.push('no meta description');
const h1=[...document.querySelectorAll('h1')].filter(vis);if(h1.length!==1)o.push('h1 count '+h1.length);
let last=0;[...document.querySelectorAll('h1,h2,h3,h4')].filter(vis).forEach(h=>{const n=+h.tagName[1];if(last&&n>last+1)o.push('heading skip h'+last+'→h'+n+' "'+h.textContent.trim().slice(0,30)+'"');last=n});
if(!document.querySelector('main'))o.push('no <main>');
const ids={};document.querySelectorAll('[id]').forEach(e=>{ids[e.id]=(ids[e.id]||0)+1});Object.keys(ids).filter(k=>ids[k]>1).forEach(k=>o.push('dup id '+k));
document.querySelectorAll('img').forEach(i=>{if(!i.hasAttribute('alt'))o.push('img no alt '+i.src.slice(-30))});
const name=e=>(e.getAttribute('aria-label')||e.getAttribute('aria-labelledby')||e.textContent.trim()||e.getAttribute('title')||(e.querySelector('img[alt]')||{}).alt||'');
document.querySelectorAll('button,a[href]').forEach(e=>{if(vis(e)&&!name(e))o.push('no name: '+e.outerHTML.slice(0,70))});
document.querySelectorAll('input:not([type=hidden]):not([type=submit]):not([type=button]),select,textarea').forEach(e=>{if(!vis(e))return;const l=e.id&&document.querySelector('label[for="'+e.id+'"]');if(!l&&!e.closest('label')&&!e.getAttribute('aria-label')&&!e.getAttribute('aria-labelledby')&&!e.title)o.push('unlabeled field '+(e.id||e.name||e.className))});
document.querySelectorAll('a[href]').forEach(a=>{const t=a.textContent.trim().toLowerCase();if(['click here','here','link'].includes(t))o.push('vague link text')});
return o}'''
res={}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']);pg=b.new_page(viewport={'width':1100,'height':900})
    for u in urls:
        pg.goto(H+u);pg.wait_for_timeout(350)
        r=pg.evaluate(JS)
        if r:res[u]=r
    b.close()
for u,r in res.items():print(u,'::',' | '.join(r[:6]))
print(len(urls),'pages,',len(res),'with findings')
