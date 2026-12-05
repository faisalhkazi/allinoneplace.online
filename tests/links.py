"""Static pre-release checks: internal links resolve, sitemap URLs exist, canonicals match, JSON-LD parses, no leftover placeholders."""
import glob, json, os, re, sys
from urllib.parse import urlparse
SITE = 'https://allinoneplace.online'
root = os.path.join(os.path.dirname(__file__), '..'); os.chdir(root)
pages = glob.glob('*.html') + glob.glob('tools/*/index.html') + glob.glob('dashboard/index.html') + glob.glob('templates/**/*.html', recursive=True)
bad = []
def exists(path):
    path = path.split('#')[0].split('?')[0]
    if path in ('', '/'): return True
    p = path.lstrip('/')
    return os.path.isfile(p) or os.path.isfile(os.path.join(p, 'index.html'))
for f in pages:
    s = open(f, encoding='utf-8').read()
    base = os.path.dirname(f)
    body = re.sub(r'<script(?![^>]*src=)[^>]*>.*?</script>|<code>.*?</code>|<pre.*?</pre>|<textarea.*?</textarea>', '', s, flags=re.S)
    for h in re.findall(r'(?:href|src)="([^"]+)"', body):
        if re.match(r'(https?:|mailto:|tel:|data:|#|javascript:|\$|%%)', h) or '${' in h or h.startswith('//'): continue
        target = h if h.startswith('/') else os.path.normpath(os.path.join(base, h))
        if not exists(target): bad.append('%s -> %s' % (f, h))
    if not f.startswith('templates/'):
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            try: json.loads(m)
            except Exception as e: bad.append('%s bad JSON-LD' % f)
        if re.search(r'PASTE_[A-Z_]+_HERE|REPLACE_ME|lorem ipsum|TODO', s, re.I) and 'data-ai-key' not in s: bad.append('%s placeholder text' % f)
        c = re.search(r'<link rel="canonical" href="([^"]+)"', s)
        if c and f != '404.html':
            u = urlparse(c.group(1)); 
            if not exists(u.path): bad.append('%s canonical target missing %s' % (f, u.path))
for loc in re.findall(r'<loc>([^<]+)</loc>', open('sitemap.xml').read()):
    if not loc.startswith(SITE) or not exists(loc[len(SITE):]): bad.append('sitemap: ' + loc)
t = open('tools-data.js').read()
for u in re.findall(r"u:'([^']+)'", t):
    if not exists('/' + u): bad.append('registry: ' + u)
for f in glob.glob('*.js') + glob.glob('*.html'):
    if re.search(r'localhost|127\.0\.0\.1|192\.168\.', open(f, encoding='utf-8').read()) and f not in ('file-converter.html',): bad.append('local address in ' + f)
open_cname = open('CNAME').read().strip()
if open_cname != 'allinoneplace.online': bad.append('CNAME changed: ' + open_cname)
print('\n'.join(bad) if bad else 'links ok', '\nFAILS %s' % (bad if bad else '[]'))
sys.exit(1 if bad else 0)
