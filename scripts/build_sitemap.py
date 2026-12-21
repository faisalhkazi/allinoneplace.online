#!/usr/bin/env python3
"""Regenerates sitemap.xml from the pages that exist. Run from the repo root."""
import datetime, glob, os, re
SITE = 'https://freetoolhubs.in'
EXCLUDE = {'404.html'}
today = datetime.date.today().isoformat()
urls = [SITE + '/']
for f in sorted(glob.glob('*.html')):
    if f in ('index.html',) or f in EXCLUDE: continue
    s = open(f, encoding='utf-8').read()
    if re.search(r'<meta name="robots" content="[^"]*noindex', s): continue
    urls.append('%s/%s' % (SITE, f))
for f in sorted(glob.glob('guides/index.html') + glob.glob('guides/*/index.html') + glob.glob('tools/*/index.html') + glob.glob('gaming/index.html') + glob.glob('gaming/*/index.html') + ['hire-me/index.html','apps/index.html','teacher-toolkit/index.html','learning-games/play/index.html']):
    urls.append('%s/%s/' % (SITE, os.path.dirname(f)))
out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    out.append('  <url><loc>%s</loc><lastmod>%s</lastmod></url>' % (u, today))
out.append('</urlset>')
open('sitemap.xml', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(urls), 'URLs written')
