#!/usr/bin/env python3
"""Builds /guides/ (index) and /guides/<slug>/index.html from scripts/guides_data.py. Run from repo root."""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from guides_data import GUIDES
SITE = 'https://allinoneplace.online'
UPDATED = '2026-12-10'
SNIP = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4992792502210826" crossorigin="anonymous"></script>'
FOOT = '<footer id="aop-footer"><nav aria-label="Footer"><a href="/">Home</a> · <a href="/about.html">About</a> · <a href="/contact.html">Contact</a> · <a href="/privacy-policy.html">Privacy Policy</a> · <a href="/terms.html">Terms</a> · <a href="/disclaimer.html">Disclaimer</a> · <a href="/affiliate-disclosure.html">Affiliate Disclosure</a></nav></footer>'
E_ = html.escape

def head(title, desc, url, ld):
    return '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>%s | All in One Place</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
<meta property="og:type" content="article">
<meta property="og:title" content="%s | All in One Place">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:site_name" content="All in One Place">
<meta property="og:image" content="https://allinoneplace.online/assets/og-share.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://allinoneplace.online/assets/og-share.jpg">
<meta name="google-adsense-account" content="ca-pub-4992792502210826">
<script>try{var t=JSON.parse(localStorage.getItem("aop-theme"));if(t==="light"||t==="dark")document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>
<link rel="stylesheet" href="/ds.css"><link rel="stylesheet" href="/ds-pages.css">
<script src="/tools-data.js" defer></script><script src="/ds.js" defer></script>
<script type="application/ld+json">%s</script>
%s</head>
''' % (E_(title), E_(desc), url, E_(title), E_(desc), url, json.dumps(ld), SNIP)

def crumbs(items):
    return '<ol class="crumbs" aria-label="Breadcrumb">' + ''.join(
        '<li><a href="%s">%s</a></li>' % (u, E_(n)) if u else '<li aria-current="page">%s</li>' % E_(n) for n, u in items) + '</ol>'

def article(g):
    url = '%s/guides/%s/' % (SITE, g['slug'])
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": g['title'], "description": g['desc'],
           "dateModified": UPDATED, "datePublished": UPDATED, "mainEntityOfPage": url,
           "publisher": {"@type": "Organization", "name": "All in One Place", "url": SITE}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
           {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
           {"@type": "ListItem", "position": 2, "name": "Guides", "item": SITE + "/guides/"},
           {"@type": "ListItem", "position": 3, "name": g['title'], "item": url}]}]
    tools = ''.join('<li><a href="%s">%s</a></li>' % (u, E_(n)) for n, u in g['tools'])
    others = [o for o in GUIDES if o['slug'] != g['slug']]
    i = [o['slug'] for o in GUIDES].index(g['slug'])
    more = [GUIDES[(i + k) % len(GUIDES)] for k in (1, 2, 3)]
    morehtml = ''.join('<li><a href="/guides/%s/">%s</a></li>' % (o['slug'], E_(o['title'])) for o in more)
    return head(g['title'], g['desc'], url, ld) + '''<body class="ds" data-page="guides">
<a class="sr-only" href="#main">Skip to content</a>
<header id="aop-header"></header>
<main id="main"><div class="wrap narrow">
%s
<article class="guide">
<p class="eyebrow">%s guide</p>
<h1>%s</h1>
<p class="lede">%s</p>
<p class="guide-meta">By the All in One Place team &middot; Updated %s</p>
%s
<section class="guide-tools"><h2>Try the tools</h2><ul>%s</ul></section>
<section class="guide-more"><h2>More guides</h2><ul>%s</ul><p><a href="/guides/">See all guides &rarr;</a></p></section>
</article>
</div></main>
%s
</body>
</html>
''' % (crumbs([('Home', '/'), ('Guides', '/guides/'), (g['title'], None)]), E_(g['cat']), E_(g['title']), E_(g['desc']), 'December 10, 2026', g['body'], tools, morehtml, FOOT)

def index():
    url = SITE + '/guides/'
    desc = 'Practical, original guides on loans and EMI, GST, pricing, health numbers, resumes, report cards, JSON and password safety, written to go with our free tools.'
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Guides", "description": desc, "url": url}]
    cards = ''.join('<a class="collection-card" href="/guides/%s/"><span class="tile-pill-s">%s</span><h2 class="h3s">%s</h2><p>%s</p></a>' % (
        g['slug'], E_(g['cat']), E_(g['title']), E_(g['desc'])) for g in GUIDES)
    return head('Guides', desc, url, ld).replace('og:type" content="article"', 'og:type" content="website"') + '''<body class="ds" data-page="guides" data-no-ads>
<a class="sr-only" href="#main">Skip to content</a>
<header id="aop-header"></header>
<main id="main"><div class="wrap">
%s
<div class="hero"><h1>Guides</h1><p class="lede">%s</p></div>
<div class="collection-grid">%s</div>
</div></main>
%s
</body>
</html>
''' % (crumbs([('Home', '/'), ('Guides', None)]), E_(desc), cards, FOOT)

LINKS = {
 'how-emi-is-calculated': ['emi-calculator.html','home-loan.html','personal-loan.html','car-loan.html','bike-loan.html','education-loan.html'],
 'gst-explained-for-small-businesses': ['gst-calculator.html','invoice-calculator.html','tools/invoice-generator/index.html'],
 'markup-vs-margin': ['markup-calculator.html','profit-margin-calculator.html','break-even-calculator.html'],
 'understanding-your-bmi': ['bmi-calculator.html'],
 'how-to-write-a-resume-for-freshers': ['resume-builder.html','tools/resume-job-match-analyzer/index.html'],
 'how-to-make-report-cards-for-a-whole-class': ['tools/report-card-maker/index.html','tools/marks-grade-calculator/index.html','tools/student-progress-tracker/index.html'],
 'json-for-beginners': ['tools/json-formatter/index.html','tools/json-validator/index.html','tools/json-compare/index.html'],
 'how-to-create-strong-passwords': ['tools/password-generator/index.html','tools/hash-generator/index.html'],
}

def link_tools():
    # Adds a static 'Read our guide' box to each related tool page. Idempotent. Run AFTER build_tools.py / build_teacher.py.
    titles = {g['slug']: g['title'] for g in GUIDES}
    n = 0
    for slug, pages in LINKS.items():
        for f in pages:
            if not os.path.exists(f): print('missing', f); continue
            t = open(f, encoding='utf-8').read()
            if 'data-guide-link' in t or '</main>' not in t: continue
            box = '<div class="wrap narrow"><aside class="guide-link" data-guide-link><strong>Read our guide:</strong> <a href="/guides/%s/">%s</a></aside></div>' % (slug, E_(titles[slug]))
            open(f, 'w', encoding='utf-8').write(t.replace('</main>', box + '</main>', 1)); n += 1
    print('guide links added to', n, 'pages')

def main():
    os.makedirs('guides', exist_ok=True)
    open('guides/index.html', 'w', encoding='utf-8').write(index())
    for g in GUIDES:
        os.makedirs('guides/' + g['slug'], exist_ok=True)
        open('guides/%s/index.html' % g['slug'], 'w', encoding='utf-8').write(article(g))
    print('built', len(GUIDES) + 1, 'pages')
main()
link_tools()
