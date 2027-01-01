#!/usr/bin/env python3
"""Builds the Gaming Utility & Skill Lab: gaming/<slug>/index.html from scripts/gaming/<slug>.html,
plus the hub page gaming/index.html. Specs live in scripts/gaming/specs.py. Run from the repo root."""
import html, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'gaming'))
from specs import SPECS, CATS
SITE = 'https://freetoolhubs.in'
T = open('scripts/gaming/_template.html', encoding='utf-8').read()
e = html.escape
DESKTOP = '<p class="gm-note">Best on a desktop or laptop with a mouse%s. It also works on touch screens, but the measurements are most useful with the hardware you play on.</p>'

for s in SPECS:
    frag = open('scripts/gaming/%s.html' % s['slug'], encoding='utf-8').read()
    body, _, script = frag.partition('<!--SCRIPT-->')
    faq = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in s['faq'])
    steps = ''.join('<li>%s</li>' % x for x in s['how'])
    url = '%s/gaming/%s/' % (SITE, s['slug'])
    others = [r for r in SPECS if r['slug'] != s['slug']]
    others.sort(key=lambda r: (r['cat'] != s['cat']))
    games = [r for r in SPECS if r.get('game')]
    if s.get('game'):
        # three neighbouring games (so every game gets linked) plus two non-game gaming tools
        gi = games.index(s)
        nb = [games[(gi + k) % len(games)] for k in (1, 2, 3)]
        extra = [r for r in SPECS if r['slug'] in ('aim-trainer', 'reaction-time-test')]
        others = nb + extra
    else:
        others = others[:3] + [games[SPECS.index(s) % len(games)]]
    related = ''.join('<a class="gm-rel" href="/gaming/%s/"><b>%s</b><span>%s</span></a>' % (r['slug'], e(r['name']), e(r['short']))
                      for r in others[:5])
    app = {"@context": "https://schema.org", "@type": "WebApplication", "name": s['name'], "url": url,
           "applicationCategory": "GameApplication" if s.get('game') else "UtilitiesApplication", "operatingSystem": "Any", "browserRequirements": "Requires JavaScript",
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    faqld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s['faq']]}
    out = T
    for k, v in {'{{SLUG}}': s['slug'], '{{NAME}}': e(s['name']), '{{TITLE}}': e(s['title']), '{{PRIVACY}}': '<p class="tt-priv"><strong>Privacy:</strong> %s</p>' % s.get('privacy', 'this tool runs entirely in your browser. Nothing you enter is uploaded. Settings and personal bests are saved only on this device.'), '{{DESC}}': e(s['desc'], quote=True),
                 '{{INTRO}}': s['intro'], '{{URL}}': url, '{{BODY}}': body, '{{SCRIPT}}': script, '{{FAQ}}': faq, '{{HOW}}': steps,
                 '{{RELATED}}': related, '{{DESKTOP}}': (DESKTOP % (' or keyboard' if 'keyboard' in s['slug'] else '')) if s.get('desktop') else '',
                 '{{HOWH}}': s.get('how_title', 'How to use it'), '{{EXTRAJS}}': '<script src="/gmgame.js" defer></script>' if s.get('game') else '',
                 '{{APPLD}}': json.dumps(app), '{{FAQLD}}': json.dumps(faqld)}.items():
        out = out.replace(k, v)
    os.makedirs('gaming/' + s['slug'], exist_ok=True)
    open('gaming/%s/index.html' % s['slug'], 'w', encoding='utf-8').write(out)
    print('built', s['slug'])

# ---- hub page ----
used = [c for c in CATS if any(s['cat'] == c for s in SPECS)]
chips = ''
if len(used) > 1:
    chips = '<div class="gm-chips" role="group" aria-label="Filter by category"><button type="button" class="gm-chip" data-c="all" aria-pressed="true">All tools</button>' + \
        ''.join('<button type="button" class="gm-chip" data-c="%s" aria-pressed="false">%s</button>' % (c, e(CATS[c])) for c in used) + '</div>'
cards = ''.join('<a class="gm-card" data-c="%s" href="/gaming/%s/"><span class="gm-cat">%s</span><h3>%s</h3><p>%s</p><span class="gm-go">Open tool &rarr;</span></a>'
                % (s['cat'], s['slug'], e(CATS[s['cat']]), e(s['name']), e(s['short'])) for s in SPECS)
hub_desc = 'Free gaming tools that run in your browser: sensitivity converter, crosshair generator, CPS and reaction tests, aim trainer, BGMI and Free Fire settings, name generator, tier list maker and mini games.'
itemlist = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
    {"@type": "ListItem", "position": i + 1, "name": s['name'], "url": '%s/gaming/%s/' % (SITE, s['slug'])} for i, s in enumerate(SPECS)]}
hub = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Gaming Tools: Sensitivity, Crosshair, CPS Test, Aim Trainer | Free Tool Hubs</title>
<meta name="description" content="%(d)s">
<link rel="canonical" href="%(site)s/gaming/">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
<meta property="og:type" content="website">
<meta property="og:title" content="Gaming Tools | Free Tool Hubs">
<meta property="og:description" content="%(d)s">
<meta property="og:url" content="%(site)s/gaming/">
<meta property="og:image" content="https://freetoolhubs.in/assets/og-share.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="google-adsense-account" content="ca-pub-4992792502210826">
<script>try{var t=JSON.parse(localStorage.getItem("aop-theme"));if(t==="light"||t==="dark")document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>
<link rel="stylesheet" href="/ds.css"><link rel="stylesheet" href="/ds-pages.css"><link rel="stylesheet" href="/tt.css"><link rel="stylesheet" href="/gm.css">
<script src="/tools-data.js" defer></script><script src="/site-content.js" defer></script><script src="/ds.js" defer></script>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://freetoolhubs.in/"},{"@type":"ListItem","position":2,"name":"Gaming Tools","item":"%(site)s/gaming/"}]}</script>
<script type="application/ld+json">%(il)s</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4992792502210826" crossorigin="anonymous"></script></head>
<body class="ds" data-page="gaming" data-no-ads>
<a class="sr-only" href="#main">Skip to content</a>
<header id="aop-header"></header>
<main id="main"><div class="wrap tt-wrap">
<ol class="crumbs" aria-label="Breadcrumb"><li><a href="/">Home</a></li><li aria-current="page">Gaming Tools</li></ol>
<section class="gm-hero">
  <p class="eyebrow" style="color:#d9ccff;margin:0">Gaming Utility &amp; Skill Lab</p>
  <h1>Gaming Tools</h1>
  <p>Practical tools for players: convert sensitivity between shooters, design a crosshair, test your click speed and reflexes, check your mouse and keyboard, train your aim, set up BGMI or Free Fire, make tier lists, and play quick mini games. Everything runs in your browser, so there is nothing to install and nothing to sign up for.</p>
  <ul class="gm-badges"><li>Free</li><li>No sign-up</li><li>Nothing uploaded</li></ul>
</section>
<h2 style="margin-top:30px">All gaming tools</h2>
%(chips)s
<div class="gm-grid" id="grid">%(cards)s</div>
<h2 style="margin-top:34px">About these tools</h2>
<p>Each tool is built to do one job well and to explain how it works, so you can trust the numbers and adjust them yourself. Sensitivity conversion is based on the way each game turns mouse movement into rotation. The crosshair generator gives you a live preview and the exact settings to enter in the game. The skill and hardware tests measure click speed, reaction time, mouse polling rate and keyboard rollover in your browser. The aim trainer, name generator, mobile sensitivity generator and tier list maker run in the browser too. The mini games (Snake, 2048 and more) are drawn from scratch with no downloads, keep your best scores on your device, and have optional sound with a mute button. Your last settings and personal bests are remembered on your own device only.</p>
</div></main>
<footer id="aop-footer"><nav aria-label="Footer"><a href="/">Home</a> · <a href="/about.html">About</a> · <a href="/contact.html">Contact</a> · <a href="/privacy-policy.html">Privacy Policy</a> · <a href="/terms.html">Terms</a> · <a href="/disclaimer.html">Disclaimer</a> · <a href="/affiliate-disclosure.html">Affiliate Disclosure</a></nav></footer>
<script>
document.addEventListener('DOMContentLoaded',function(){
  var chips=document.querySelectorAll('.gm-chip[data-c]'),cards=document.querySelectorAll('#grid .gm-card');
  chips.forEach(function(b){b.addEventListener('click',function(){
    var c=b.getAttribute('data-c');
    chips.forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});
    cards.forEach(function(k){k.hidden=!(c==='all'||k.getAttribute('data-c')===c)});
  })});
});
</script>
</body>
</html>
''' % {'d': e(hub_desc, quote=True), 'site': SITE, 'il': json.dumps(itemlist), 'chips': chips, 'cards': cards}
os.makedirs('gaming', exist_ok=True)
open('gaming/index.html', 'w', encoding='utf-8').write(hub)
print('built gaming hub')
