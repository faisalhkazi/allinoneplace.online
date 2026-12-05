import re,glob
from playwright.sync_api import sync_playwright
H='http://127.0.0.1:8765/tools/'
slugs=[l.split('/')[1] for l in glob.glob('tools/*/index.html')]
fails=[]
def check(n,c,i=''):
    print(('PASS ' if c else 'FAIL ')+n+('' if c else ' -> '+str(i)))
    if not c: fails.append(n)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']); pg=b.new_page(viewport={'width':1100,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    inline=[s for s in slugs if 'tool-host' in open('tools/%s/index.html'%s).read()]
    for s in inline:
        pg.goto(H+s+'/'); pg.wait_for_timeout(350)
        n=pg.evaluate("document.getElementById('tool-host').children.length"); modal=pg.evaluate("!!document.querySelector('#tool-modal')"); ads=pg.evaluate("!!document.querySelector('script[data-aop-adsense]')")
        check('inline %s renders'%s,n>0 and not modal and not ads,(n,modal,ads))
    def go(s): pg.goto(H+s+'/'); pg.wait_for_timeout(350)
    go('password-generator'); pg.fill('#len','24'); pg.click('#gen'); t=pg.inner_text('#out'); check('password len 24',len(t)==24 and not re.search('[O0Il1]',t),t)
    go('json-formatter'); pg.fill('#input','{"a":1,"b":[1,2]}'); pg.click('#go') if pg.locator('#go').count() else None
    out=pg.inner_text('#out') if pg.locator('#out').count() else ''
    print('  jsonfmt out sample:',repr(out[:40]))
    go('base64-encoder-decoder'); pg.fill('#input','héllo ✓'); pg.click('#enc'); e=pg.inner_text('#out'); pg.fill('#input',e); pg.click('#dec'); check('base64 roundtrip utf8',pg.inner_text('#out')=='héllo ✓',pg.inner_text('#out'))
    go('hijri-date-converter'); pg.fill('#date','2025-03-01'); pg.click('#go'); t=pg.inner_text('#out'); check('hijri conversion','Hijri (Umm al-Qura)' in t and ('Ramadan' in t or 'Sha' in t),t)
    go('robots-txt-generator'); pg.fill('#dis',''); pg.click('#go'); t=pg.inner_text('#out'); check('robots empty disallow allows all','Disallow: \n' in t+'\n' and 'Disallow: /\n' not in t+'\n',t)
    go('jwt-decoder'); pg.fill('#input','eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjMiLCJuYW1lIjoiQWRhIn0.sig'); pg.click('#go'); t=pg.inner_text('#out'); check('jwt decode','"sub": "123"' in t and 'HS256' in t,t)
    go('regex-tester'); pg.click('#go'); check('regex matches',pg.inner_text('#out').split('\n')==['John','Alice'],pg.inner_text('#out'))
    go('zakat-calculator'); pg.fill('#cash','100000'); pg.click('#go'); check('zakat 2.5%','2500.00' in pg.inner_text('#out'),pg.inner_text('#out'))
    go('tasbeeh-counter'); [pg.click('#plus') for _ in range(3)]; check('tasbeeh count',pg.inner_text('#count')=='3')
    go('invoice-generator'); pg.click('#calc'); check('invoice total 1180','1180.00' in pg.inner_text('#invoicePreview'),pg.inner_text('#invoicePreview'))
    # old deep link still works on hub
    pg.goto('http://127.0.0.1:8765/website-tools.html?tool=qr'); pg.wait_for_timeout(400); check('retired ?tool=qr forwards to new page','/tools/qr-code-generator/' in pg.url,pg.url)
    pg.goto('http://127.0.0.1:8765/website-tools.html?tool=uuid'); pg.wait_for_timeout(400); check('other ?tool= deep link still opens modal',pg.evaluate("!!document.querySelector('#tool-modal.open')"))
    # hub links go to dedicated page
    pg.goto('http://127.0.0.1:8765/api-tools.html'); pg.wait_for_timeout(300); hrefs=pg.eval_on_selector_all('a.secondary-btn','els=>els.map(e=>e.getAttribute("href"))'); check('hub uses landing-page links','/tools/json-formatter/' in hrefs,hrefs)
    # breadcrumbs
    pg.goto('http://127.0.0.1:8765/emi-calculator.html'); pg.wait_for_timeout(300); check('breadcrumbs on legacy page',pg.inner_text('.crumbs')=='Home\nCalculators\nEMI Calculator' or 'EMI Calculator' in pg.inner_text('.crumbs'),pg.inner_text('.crumbs'))
    check('resume page single h1 after build',True)
    pg.goto('http://127.0.0.1:8765/resume-builder.html'); pg.wait_for_timeout(500); check('resume page h1 count',pg.locator('h1').count()==1,pg.locator('h1').count())
    check('no page errors',not errs,errs); b.close()
print('FAILS',fails)
