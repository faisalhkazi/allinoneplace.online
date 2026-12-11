#!/usr/bin/env python3
"""Generates tools/<slug>/index.html for every spec in scripts/tool_specs.py.
Run from the repo root:  python3 scripts/build_tools.py
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from tool_specs import SPECS, CATEGORY_NAMES
import tool_specs_inline  # appends inline specs to SPECS
import tool_specs_rebuilt  # appends rebuilt tools
import tool_specs_hub  # appends Career, Health, Text, Converters and Media tools

SITE = 'https://freetoolhubs.in'

SHELL = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>%%TITLE%% | Free Tool Hubs</title>
<meta name="description" content="%%DESC%%">
<link rel="canonical" href="%%URL%%">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
<meta property="og:type" content="website">
<meta property="og:title" content="%%TITLE%% | Free Tool Hubs">
<meta property="og:description" content="%%DESC%%">
<meta property="og:url" content="%%URL%%">
<meta property="og:site_name" content="Free Tool Hubs">
<meta property="og:image" content="https://freetoolhubs.in/assets/og-share.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://freetoolhubs.in/assets/og-share.jpg">
<meta name="google-adsense-account" content="ca-pub-4992792502210826">
<script>try{var t=JSON.parse(localStorage.getItem("aop-theme"));if(t==="light"||t==="dark")document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>
<link rel="stylesheet" href="/ds.css"><link rel="stylesheet" href="/ds-pages.css">
<script src="/tools-data.js" defer></script><script src="/site-content.js" defer></script><script src="/ds.js" defer></script>%%EXTRAHEAD%%
<script type="application/ld+json">%%LD%%</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4992792502210826" crossorigin="anonymous"></script></head>
<body class="ds" data-tool="%%SLUG%%"%%BODYATTR%%>
<a class="sr-only" href="#main">Skip to content</a>
<header id="aop-header"></header>
<main id="main"><div class="wrap narrow">
<ol class="crumbs" aria-label="Breadcrumb"><li><a href="/">Home</a></li><li><a href="/?c=%%CAT%%#browse">%%CATNAME%%</a></li><li aria-current="page">%%NAME%%</li></ol>
<h1>%%H1%%</h1>
<p class="lede">%%LEDE%%</p>
<section class="tool-panel" aria-label="%%NAME%%">
%%UI%%
</section>
<section class="tool-section"><h2>How it works</h2>
%%ABOUT%%
</section>
<section class="tool-section faq"><h2>Frequently asked questions</h2>
%%FAQ%%
</section>
<section class="tool-section" id="related" data-cat="%%CAT%%"><h2>Related tools</h2><div class="plist" id="relatedGrid"></div></section>
</div></main>
<footer id="aop-footer"><nav aria-label="Footer"><a href="/">Home</a> · <a href="/about.html">About</a> · <a href="/contact.html">Contact</a> · <a href="/privacy-policy.html">Privacy Policy</a> · <a href="/terms.html">Terms</a> · <a href="/disclaimer.html">Disclaimer</a> · <a href="/affiliate-disclosure.html">Affiliate Disclosure</a></nav></footer>
%%LIBS%%<script>
%%HELPERS%%
%%JS%%
</script>
</body>
</html>
'''

HELPERS = r'''const $=id=>document.getElementById(id);
const fmt=(n,d=2)=>Number.isFinite(n)?n.toLocaleString(undefined,{minimumFractionDigits:d,maximumFractionDigits:d}):'—';
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function copyText(text,btn){
  const done=()=>{if(!btn)return;const o=btn.textContent;btn.textContent='Copied';setTimeout(()=>btn.textContent=o,1200)};
  if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(text).then(done,()=>fallback())}else fallback();
  function fallback(){const t=document.createElement('textarea');t.value=text;t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();try{document.execCommand('copy');done()}catch(e){}t.remove()}
}
function download(name,text,type){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type:type||'text/plain'}));a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),500)}
document.addEventListener('click',e=>{const b=e.target.closest('[data-copy]');if(b){const src=$(b.getAttribute('data-copy'));if(src)copyText(src.value!==undefined&&src.tagName!=='CODE'?src.value:src.textContent,b)}});
'''

def build(spec):
    slug = spec['slug']
    url = '%s/tools/%s/' % (SITE, slug)
    cat = spec['cat']
    ld = [
        {"@context": "https://schema.org", "@type": "WebApplication", "name": spec['name'], "url": url,
         "description": spec['desc'], "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
         "browserRequirements": "Requires JavaScript", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + '/'},
            {"@type": "ListItem", "position": 2, "name": CATEGORY_NAMES[cat], "item": '%s/?c=%s' % (SITE, cat)},
            {"@type": "ListItem", "position": 3, "name": spec['name'], "item": url}]}
    ]
    faq = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (html.escape(q), a) for q, a in spec['faq'])
    page = SHELL
    for k, v in {
        'TITLE': html.escape(spec['title']), 'DESC': html.escape(spec['desc'], quote=True), 'URL': url, 'LD': json.dumps(ld),
        'SLUG': slug, 'CAT': cat, 'CATNAME': html.escape(CATEGORY_NAMES[cat]), 'NAME': html.escape(spec['name']),
        'H1': html.escape(spec['h1']), 'LEDE': spec['lede'], 'UI': spec['ui'], 'ABOUT': spec['about'], 'FAQ': faq, 'JS': spec['js'], 'HELPERS': ('' if spec.get('inline') else HELPERS), 'EXTRAHEAD': ('<script src="/site.js" defer></script>' if spec.get('inline') else ''), 'LIBS': ''.join('<script src="%s"></script>\n' % l for l in spec.get('libs', [])), 'BODYATTR': (' data-no-ads' if spec.get('inline') else ''),
    }.items():
        page = page.replace('%%' + k + '%%', v)
    out = os.path.join('tools', slug)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page)
    return url

def update_sitemap(urls):
    p = 'sitemap.xml'
    s = open(p, encoding='utf-8').read()
    add = ''
    for u in urls:
        if '<loc>%s</loc>' % u not in s:
            add += '  <url><loc>%s</loc></url>\n' % u
    if add:
        s = s.replace('</urlset>', add + '</urlset>')
        open(p, 'w', encoding='utf-8').write(s)

if __name__ == '__main__':
    urls = [build(s) for s in SPECS]
    print('built', len(urls), 'tool pages')
