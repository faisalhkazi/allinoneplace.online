"""Learning Games: every class opens, a game starts, no console errors; info page renders."""
from playwright.sync_api import sync_playwright
fails = []; errs = []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.on('pageerror', lambda e: errs.append(str(e)))
    base = 'http://127.0.0.1:8765/learning-games/play/'
    for g in range(1, 11):
        pg.goto(base + '#/g%d' % g); pg.wait_for_timeout(300)
        n = pg.locator("a[href*='/play/']").count()
        if n < 10: fails.append('class %d has %d games' % (g, n))
    pg.goto(base + '#/g5'); pg.wait_for_timeout(300)
    pg.locator("a[href*='/play/']").first.click(); pg.wait_for_timeout(300)
    if 'How to play' not in pg.inner_text('body'): fails.append('no instructions')
    pg.click('text=Start the game'); pg.wait_for_timeout(600)
    if pg.locator('button').count() < 2: fails.append('game did not start')
    pg.goto('http://127.0.0.1:8765/tools/learning-games/'); pg.wait_for_timeout(600)
    t = pg.inner_text('body')
    for k in ('Teacher app', 'student app', 'How to play', 'Class 10'):
        if k.lower() not in t.lower(): fails.append('info page missing ' + k)
    hrefs = pg.evaluate("[].map.call(document.querySelectorAll('.lg-b'),a=>a.getAttribute('href'))")
    if len(hrefs) != 4: fails.append('expected 4 download buttons, got %d' % len(hrefs))
    for h in hrefs:
        if '_installers' in h: fails.append('dev link left in page: ' + h)
        if h.startswith('/'):
            r = pg.request.head('http://127.0.0.1:8765' + h)
            if r.status != 200: fails.append('missing file ' + h)
    b.close()
if errs: fails.append('js errors: %s' % errs[:2])
print('FAILS:', fails) if fails else print('done')
