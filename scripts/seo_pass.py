#!/usr/bin/env python3
"""One-off, idempotent SEO pass over the hand-written root pages:
og:image, large twitter card, BreadcrumbList / WebApplication JSON-LD, visible breadcrumbs, title fixes.
Run from the repo root: python3 scripts/seo_pass.py"""
import glob, html, json, re
SITE = 'https://allinoneplace.online'
reg = {}
t = open('tools-data.js', encoding='utf-8').read()
for m in re.finditer(r"\{n:'([^']+)'.*?c:'([a-z]+)', u:'([^']+)'", t):
    reg[m.group(3)] = (m.group(1), m.group(2))
CAT = {m.group(1): m.group(2) for m in re.finditer(r"\{id:'([a-z]+)',\s*name:'([^']+)'", t)}
HUB = {'website-tools.html': 'website', 'api-tools.html': 'developer', 'testing-tools.html': 'qa', 'career-tools.html': 'career',
       'islamic-tools.html': 'islamic', 'business-calculators.html': 'business', 'loans.html': 'finance'}
APPS = {'calculator.html', 'percentage-calculator.html', 'emi-calculator.html', 'bmi-calculator.html', 'age-calculator.html', 'tip-calculator.html',
        'gst-calculator.html', 'profit-margin-calculator.html', 'markup-calculator.html', 'break-even-calculator.html', 'invoice-calculator.html',
        'file-converter.html', 'website-monitor.html', 'resume-builder.html', 'website-builder.html'}
SKIP = {'index.html', '404.html'}
TITLES = {'bmi-calculator.html': 'BMI Calculator: Metric and Imperial | All in One Place',
          'education.html': 'Live Test and Marks Sheet Tool | All in One Place',
          'emi-calculator.html': 'Loan EMI Calculator: Monthly Payment | All in One Place',
          'resume-builder.html': 'ATS Resume Builder: Free Resume Maker | All in One Place'}
DESCS = {'break-even-calculator.html': 'Find the number of units and the revenue you need to sell to cover your fixed costs and break even. Free and instant.'}
IMG = SITE + '/assets/og-default.png'

def clean_name(f, s):
    if f in reg: return reg[f][0]
    t = re.search(r'<title>(.*?)</title>', s, re.S).group(1)
    t = html.unescape(t).split(' | ')[0]
    return re.split(r'\s[—:]\s', t)[0].strip()

for f in sorted(glob.glob('*.html')):
    if f in SKIP: continue
    s = open(f, encoding='utf-8').read()
    if 'data-seo="1"' in s: continue
    if f in TITLES: s = re.sub(r'<title>.*?</title>', '<title>' + html.escape(TITLES[f], quote=False) + '</title>', s, count=1, flags=re.S)
    if f in DESCS: s = re.sub(r'(<meta name="description" content=")[^"]*(")', r'\g<1>' + DESCS[f] + r'\2', s, count=1)
    name = clean_name(f, s)
    url = SITE + '/' + f
    cat = HUB.get(f) or (reg.get(f) or (None, None))[1]
    crumbs = [('Home', SITE + '/')]
    if cat and HUB.get(f) == cat: crumbs.append((CAT[cat], url))
    else:
        if cat: crumbs.append((CAT[cat], SITE + '/loans.html' if cat == 'finance' else '%s/?c=%s' % (SITE, cat)))
        crumbs.append((name, url))
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}]
    if f in APPS:
        d = re.search(r'<meta name="description" content="([^"]*)"', s)
        ld.append({"@context": "https://schema.org", "@type": "WebApplication", "name": name, "url": url,
                   "description": html.unescape(d.group(1)) if d else name, "applicationCategory": "UtilitiesApplication",
                   "operatingSystem": "Any", "browserRequirements": "Requires JavaScript", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}})
    ldtag = ''.join('<script type="application/ld+json">%s</script>' % json.dumps(x) for x in ld)
    # og:image + large twitter card
    extra = '<meta property="og:image" content="%s"><meta name="twitter:image" content="%s">' % (IMG, IMG)
    s = re.sub(r'<meta name="twitter:card" content="summary">', '<meta name="twitter:card" content="summary_large_image">', s)
    if 'twitter:card' not in s: extra = '<meta name="twitter:card" content="summary_large_image">' + extra
    s = s.replace('</head>', extra + ldtag + '\n</head>', 1)
    # visible breadcrumbs
    items = ''.join('<li><a href="%s">%s</a></li>' % (u.replace(SITE, '') or '/', html.escape(n)) for n, u in crumbs[:-1]) + '<li aria-current="page">%s</li>' % html.escape(crumbs[-1][0])
    nav = '<ol class="crumbs" aria-label="Breadcrumb">%s</ol>' % items
    s, n1 = re.subn(r'<a class="back-link"[^>]*>.*?</a>', nav, s, count=1, flags=re.S)
    if not n1:
        s, n1 = re.subn(r'(<section class="hero">)', nav + r'\1', s, count=1)
    if not n1:
        s, n1 = re.subn(r'(<h1[ >])', nav + r'\1', s, count=1)
    s = s.replace('<body class="ds', '<body data-seo="1" class="ds', 1)
    open(f, 'w', encoding='utf-8').write(s)
    print(f, '|', ' > '.join(n for n, _ in crumbs), '| crumbs inserted' if n1 else '| NO CRUMBS')
