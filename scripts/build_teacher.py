#!/usr/bin/env python3
"""Builds the Teacher Toolkit tool pages: tools/<slug>/index.html from scripts/teacher/<slug>.html.
Each fragment holds the page body, then a <script> with the tool logic. Specs live in scripts/teacher/specs.py.
Run from the repo root."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'teacher'))
from specs import SPECS
SITE = 'https://allinoneplace.online'
T = open('scripts/teacher/_template.html', encoding='utf-8').read()
for s in SPECS:
    frag = open('scripts/teacher/%s.html' % s['slug'], encoding='utf-8').read()
    body, _, script = frag.partition('<!--SCRIPT-->')
    faq = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in s['faq'])
    steps = ''.join('<li>%s</li>' % x for x in s['how'])
    url = '%s/tools/%s/' % (SITE, s['slug'])
    app = {"@context": "https://schema.org", "@type": "WebApplication", "name": s['name'], "url": url,
           "applicationCategory": "EducationalApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    faqld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s['faq']]}
    out = T
    for k, v in {'{{SLUG}}': s['slug'], '{{NAME}}': s['name'], '{{TITLE}}': s['title'], '{{DESC}}': s['desc'], '{{INTRO}}': s['intro'],
                 '{{URL}}': url, '{{BODY}}': body, '{{SCRIPT}}': script, '{{FAQ}}': faq, '{{HOW}}': steps,
                 '{{APPLD}}': json.dumps(app), '{{FAQLD}}': json.dumps(faqld)}.items():
        out = out.replace(k, v)
    os.makedirs('tools/' + s['slug'], exist_ok=True)
    open('tools/%s/index.html' % s['slug'], 'w', encoding='utf-8').write(out)
    print('built', s['slug'])
