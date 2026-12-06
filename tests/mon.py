from playwright.sync_api import sync_playwright
fails=[]
def check(n,c,i=''):
    print(('PASS ' if c else 'FAIL ')+n+('' if c else ' -> '+str(i)))
    if not c: fails.append(n)
H='http://127.0.0.1:8765/'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    # 1 default: ads configured but no consent yet
    pg=b.new_page(); errs=[]; ext=[]
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('request',lambda r: ext.append(r.url) if 'google' in r.url else None)
    pg.goto(H+'markup-calculator.html'); pg.wait_for_timeout(500)
    check('default: banner shown, nothing accepted yet',pg.locator('#aop-consent').is_visible())
    check('default ad-slot hidden',all(not e.is_visible() for e in pg.locator('.ad-slot').all()))
    check('default ad choices link visible',pg.locator('#adChoices').is_visible())
    check('default no google requests before consent',not ext,ext)
    pg.goto(H+'ai-tools-advice.html'); pg.wait_for_timeout(400)
    check('no dead affiliate buttons',pg.locator('text=not added yet').count()==0 and pg.locator('text=Affiliate setup').count()==0)
    # 2 configured
    def cfg(ctx):
        def r(route):
            resp=route.fetch(); body=resp.text().replace("ca-pub-4992792502210826","ca-pub-1234567890123456").replace("adSlots: {}","adSlots: {middle:'1111111111'}")
            route.fulfill(response=resp,body=body)
        ctx.route('**/tools-data.js',r)
        ctx.route('https://pagead2.googlesyndication.com/**',lambda rt: rt.fulfill(status=200,content_type='application/javascript',body='window.__gotAds=1;'))
    ctx=b.new_context(); cfg(ctx); pg=ctx.new_page(); ext=[]; pg.on('request',lambda r: ext.append(r.url) if 'googlesyndication' in r.url else None); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(H+'markup-calculator.html'); pg.wait_for_timeout(700)
    check('banner shown',pg.locator('#aop-consent').is_visible())
    check('no google before consent',not ext,ext)
    pg.click('#aop-consent button[data-v=denied]'); pg.wait_for_timeout(300)
    check('declined: banner gone, no google',pg.locator('#aop-consent').count()==0 and not ext)
    pg.reload(); pg.wait_for_timeout(600); check('declined persists',pg.locator('#aop-consent').count()==0 and not ext)
    pg.click('#adChoices'); pg.wait_for_timeout(200); check('ad choices reopens banner',pg.locator('#aop-consent').is_visible())
    pg.click('#aop-consent button[data-v=granted]'); pg.wait_for_timeout(700)
    check('granted loads script',any('client=ca-pub-1234567890123456' in u for u in ext),ext)
    check('slot filled',pg.locator('.ad-slot.live ins.adsbygoogle').count()>=1)
    check('ad slot visible',pg.locator('.ad-slot.live').first.is_visible())
    pg.goto(H+'tools/qr-code-generator/'); pg.wait_for_timeout(600); check('tool page: no ad slots live',pg.locator('.ad-slot.live').count()==0)
    check('no js errors',not errs,errs)
    b.close()
print('FAILS',fails)
