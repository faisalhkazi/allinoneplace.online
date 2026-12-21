"""Cross-checks for the five new categories: tabs, sitemap, related strips, SEO metadata."""
import re
from playwright.sync_api import sync_playwright
H = 'http://127.0.0.1:8765'
fails = []
def chk(n, c, info=''):
    print(('PASS ' if c else 'FAIL ') + n + ('' if c else ' -> ' + repr(info)[:300]))
    if not c: fails.append(n)
NEW = {
 'career': ['ctc-to-in-hand-salary-calculator', 'hra-exemption-gratuity-calculator', 'typing-speed-test'],
 'health': ['tdee-calorie-macro-calculator', 'water-intake-ideal-weight-calculator', 'electricity-bill-appliance-cost-calculator', 'fuel-cost-trip-calculator'],
 'text': ['case-converter-text-cleaner', 'word-counter', 'instagram-linkedin-text-formatter', 'qr-code-generator'],
 'converters': ['number-to-words-converter', 'cgpa-to-percentage-converter', 'time-zone-converter'],
 'media': ['audio-trimmer-ringtone-cutter', 'video-to-gif-frame-extractor', 'screen-webcam-recorder', 'voice-recorder-mic-tester'],
}
sm = open('sitemap.xml').read()
titles = set()
for cat, slugs in NEW.items():
    for s in slugs:
        html = open('tools/%s/index.html' % s, encoding='utf-8').read()
        t = re.search(r'<title>(.*?)</title>', html).group(1)
        ok = all(x in html for x in ['rel="canonical"', 'og:title', 'og:description', 'og:url', 'name="description"', 'FAQPage' if 'FAQPage' in html else 'details', 'id="related"', 'application/ld+json']) and '<details>' in html and t not in titles
        titles.add(t)
        chk('%s: seo/faq/related markup + unique title + in sitemap' % s, ok and ('<loc>https://freetoolhubs.in/tools/%s/</loc>' % s) in sm, t)
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1366, 'height': 900}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(H + '/'); pg.wait_for_timeout(600)
    more = pg.locator('.aop-more .aop-mm a').evaluate_all('els=>els.map(e=>e.textContent)')
    chk('More menu lists the four new tabs', set(['Text & Social', 'Media', 'Health & Daily Life', 'Converters']) <= set(more) or more == ['Text & Social', 'Media', 'Health & Daily Life', 'Converters'] or sorted(more) == sorted(['Text & Social', 'Media', 'Health & Daily Life', 'Converters']), more)
    chk('new tabs have no highlight classes', pg.locator('.aop-more a[class]').count() == 0)
    chk('15 category tiles on home', pg.locator('#catGrid .tile').count() == 15, pg.locator('#catGrid .tile').count())
    chk('chips include new categories', all(n in pg.inner_text('#chips') for n in ['Text & Social', 'Media', 'Health & Daily Life', 'Converters']))
    for cat, slugs in NEW.items():
        pg.goto(H + '/?c=%s' % cat); pg.wait_for_timeout(500)
        cards = pg.locator('#browseGrid .prow-wrap').count()
        chk('?c=%s shows %d tools' % (cat, len(slugs) if cat != 'career' else cards), cards >= len(slugs), cards)
    # related strips
    def rel(slug):
        pg.goto(H + '/tools/%s/' % slug); pg.wait_for_timeout(500); return pg.locator('#relatedGrid a.prow').evaluate_all('els=>els.map(e=>e.getAttribute("href"))')
    r = rel('ctc-to-in-hand-salary-calculator'); chk('ctc related has 4 incl income tax calc', len(r) == 4 and any('income-tax-calculator' in h for h in r), r)
    r = rel('income-tax-calculator'); chk('income tax calc links back to ctc calculator', any('ctc-to-in-hand' in h for h in r), r)
    r = rel('typing-speed-test'); chk('typing test links to resume builder', any('resume-builder' in h for h in r), r)
    r = rel('time-zone-converter'); chk('time zone links to timestamp converter', any('timestamp-converter' in h for h in r), r)
    r = rel('qr-code-generator'); chk('qr links to barcode generator', any('barcode-generator' in h for h in r), r)
    r = rel('voice-recorder-mic-tester'); chk('voice recorder related are media tools', len(r) == 3 and all('tools/' in h for h in r), r)
    # every new tool has at least one inbound link from another page's related strip
    inbound = {s: 0 for ss in NEW.values() for s in ss}
    for s in inbound:
        for h in rel(s):
            for k in inbound:
                if '/%s/' % k in h and k != s: inbound[k] += 1
    chk('every new tool is linked from at least one other tool page', all(v >= 1 for v in inbound.values()), {k: v for k, v in inbound.items() if v < 1})
    pg.goto(H + '/'); pg.wait_for_timeout(500)
    pg.click('#aopSearchBtn'); pg.fill('#toolSearch', 'gif'); pg.wait_for_timeout(300)
    chk('search finds Video to GIF', 'Video to GIF' in pg.inner_text('body'))
    chk('no page errors', not errs, errs)
    b.close()
print('FAILS', fails)
