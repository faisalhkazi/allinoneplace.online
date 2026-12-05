"""Generic stress pass over every tool page: fill every visible field with plausible values, press every button
(except downloads/navigation/destructive), then fail on JS errors or NaN/undefined/Infinity in the visible page text."""
import re, sys
from playwright.sync_api import sync_playwright
urls = [u for u in re.findall(r'<loc>https://allinoneplace.online(/[^<]*)</loc>', open('sitemap.xml').read())
        if u.startswith('/tools/') or u in ('/calculator.html','/emi-calculator.html','/age-calculator.html','/bmi-calculator.html','/percentage-calculator.html','/tip-calculator.html','/gst-calculator.html','/invoice-calculator.html','/home-loan.html','/car-loan.html','/personal-loan.html','/education-loan.html','/resume-builder.html','/website-monitor.html','/website-builder.html','/file-converter.html')]
SKIP = re.compile(r'clear|reset|delete|remove|download|export|print|pdf|theme|menu|search|accept|decline|install|upload|choose|favorite|history|copy|share|enquir|subscribe|youtube', re.I)
BAD = re.compile(r'\bNaN\b|\bundefined\b|\bInfinity\b|\[object Object\]|\bnull\b')
fails = []
with sync_playwright() as p:
    b = p.chromium.launch(); c = b.new_context(viewport={'width': 1200, 'height': 900}, accept_downloads=True)
    c.add_init_script("localStorage.setItem('aop-consent','declined')")
    for u in urls:
        pg = c.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:100])); pg.on('dialog', lambda d: d.dismiss())
        try: pg.goto('http://127.0.0.1:8765' + u, wait_until='load'); pg.wait_for_timeout(400)
        except Exception as e: fails.append((u, 'load ' + str(e)[:60])); pg.close(); continue
        main = pg.locator('main')
        for el in main.locator('input:visible, textarea:visible, select:visible').all():
            try:
                t = (el.get_attribute('type') or 'text').lower(); tag = el.evaluate('e=>e.tagName')
                if t in ('checkbox', 'radio', 'file', 'hidden', 'color', 'range', 'submit', 'button'): continue
                if tag == 'SELECT': continue
                if t == 'number':
                    mn = el.get_attribute('min'); mx = el.get_attribute('max')
                    v = '100'
                    if mn and float(mn) > 100: v = mn
                    if mx and float(mx) < 100: v = mx
                    el.fill(v)
                elif t == 'date': el.fill('2000-05-15')
                elif t == 'time': el.fill('10:30')
                elif t == 'email': el.fill('a@b.co')
                elif t == 'url': el.fill('https://example.com')
                elif tag == 'TEXTAREA': el.fill('{"a":1,"b":[1,2,3]}\nhello world, test sample.')
                elif not el.input_value(): el.fill('example')
            except Exception: pass
        for bt in main.locator('button:visible, a.btn:visible, input[type=submit]:visible').all()[:25]:
            try:
                txt = (bt.inner_text() or bt.get_attribute('aria-label') or '').strip()
                if SKIP.search(txt) or SKIP.search(bt.get_attribute('id') or '') or bt.get_attribute('href'): continue
                bt.click(timeout=800); pg.wait_for_timeout(60)
            except Exception: pass
        pg.wait_for_timeout(300)
        body = pg.evaluate("document.querySelector('main').innerText")
        bad = BAD.findall(body)
        if errs or bad: fails.append((u, ('JS: ' + '; '.join(errs)) if errs else 'text: ' + ','.join(sorted(set(bad)))))
        pg.close()
    b.close()
for f in fails: print('FAIL', *f)
print('checked', len(urls), 'pages;', len(fails), 'problems')
