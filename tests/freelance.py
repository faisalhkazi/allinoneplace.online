from playwright.sync_api import sync_playwright
import json
H='http://127.0.0.1:8765/'
fails=[]
def check(n,c,i=''):
    print(('PASS ' if c else 'FAIL ')+n+('' if c else ' -> '+str(i)))
    if not c: fails.append(n)
def patched(ctx,email='',endpoint='',wa=''):
    def r(route):
        resp=route.fetch(); b=resp.text()
        b=b.replace("email: 'faisaltech.kazi@gmail.com',","email: '%s',"%email,1).replace("formEndpoint: '',","formEndpoint: '%s',"%endpoint,1).replace("whatsapp: '',","whatsapp: '%s',"%wa,1)
        route.fulfill(response=resp,body=b)
    ctx.route('**/site-content.js',r)
FILL=lambda pg,root: (pg.fill(root+' [name=name]','Test User'),pg.fill(root+' [name=email]','test@example.com'),pg.select_option(root+' [name=type]',index=1),pg.fill(root+' [name=description]','I need a custom invoicing dashboard for my small business.'),pg.check(root+' [name=consent]'))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']); errs=[]
    # 1 unconfigured
    ctx0=b.new_context(viewport={'width':1200,'height':900}); patched(ctx0); pg=ctx0.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(H); pg.wait_for_timeout(500)
    check('home mission heading','Built to Make Your Digital Life Easier' in pg.inner_text('#missionH'))
    check('home tagline','Free tools. Real value.' in pg.inner_text('.tagline'))
    check('default theme is the navy dark one',pg.evaluate("getComputedStyle(document.body).backgroundColor")=='rgb(15, 28, 53)',pg.evaluate("getComputedStyle(document.body).backgroundColor"))
    check('popular tools compact list',pg.locator('#popGrid .prow').count()==8)
    pg.click('#aopTheme'); pg.wait_for_timeout(300)
    check('toggle switches to light',pg.evaluate("document.documentElement.getAttribute('data-theme')")=='light' and pg.evaluate("getComputedStyle(document.body).backgroundColor")=='rgb(234, 240, 248)')
    pg.reload(); pg.wait_for_timeout(500); check('light choice is remembered',pg.evaluate("getComputedStyle(document.body).backgroundColor")=='rgb(234, 240, 248)')
    pg.evaluate("localStorage.removeItem('aop-theme')"); pg.reload(); pg.wait_for_timeout(500)
    check('home stays short',pg.evaluate('document.documentElement.scrollHeight')<4300,pg.evaluate('document.documentElement.scrollHeight'))
    check('browse hidden until asked',pg.locator('#browse').is_hidden())
    pg.click('#showAll'); pg.wait_for_timeout(300); check('browse opens on demand',pg.locator('#browse').is_visible() and pg.locator('#browseGrid .prow').count()==12)
    pg.click('#browseMore'); check('show all expands',pg.locator('#browseGrid .prow').count()>20)
    pg.goto(H); pg.wait_for_timeout(500); pg.click('.tile[data-cat=qa]'); pg.wait_for_timeout(900); check('clicking a category tile opens its tools',pg.locator('#browse').is_visible() and pg.locator('#chips .chip[aria-pressed=true]').inner_text()=='QA & Testing' and '?c=qa' in pg.url)
    pg.goto(H+'?c=qa'); pg.wait_for_timeout(500); check('category link opens browse',pg.locator('#browse').is_visible())
    pg.goto(H); pg.wait_for_timeout(400)
    check('home CTA buttons',pg.locator('[data-open-enquiry]').is_visible() and pg.locator('.band a[href="/hire-me/"]').is_visible())
    check('contact line hidden when empty',pg.locator('[data-contact-line]').first.is_hidden())
    pg.click('[data-open-enquiry]'); pg.wait_for_timeout(300)
    check('modal opens',pg.locator('dialog.enq-dialog[open]').count()==1)
    check('unconfigured: submit disabled + honest note',pg.locator('dialog button[type=submit]').is_disabled() and 'not switched on' in pg.inner_text('dialog .enq-note'))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200); check('modal closes with Esc',pg.locator('dialog[open]').count()==0)
    pg.goto(H+'hire-me/'); pg.wait_for_timeout(500)
    check('founder monogram on hire-me',pg.locator('.mono-av').count()==1 and pg.locator('.founder img').count()==0)
    check('hire-me sections',all(pg.locator(s).count()>0 for s in ['#services .svc','[data-problems] .card','[data-skills] li','[data-projects] .proj','[data-process] li','[data-enquiry] form','[data-faq] details']))
    check('hire-me one h1',pg.locator('h1').count()==1)
    check('hire-me no ads/consent',pg.locator('#aop-consent').count()==0)
    # 2 tool page hint
    pg.goto(H+'tools/hash-generator/'); pg.wait_for_timeout(500); check('tool page custom hint',pg.locator('.custom-hint a[href="/hire-me/"]').count()==1)
    pg.goto(H+'tools/date-calculator/'); pg.wait_for_timeout(500); check('calc page hint',pg.locator('.custom-hint').count()==1)
    # 3 endpoint mode, mocked server
    ctx=b.new_context(viewport={'width':1200,'height':900}); patched(ctx,email='biz@example.com',endpoint='http://127.0.0.1:8765/__enq'); pg=ctx.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
    hits=[]; mode={'status':200}
    def api(route):
        hits.append(json.loads(route.request.post_data)); route.fulfill(status=mode['status'],content_type='application/json',body='{"ok":true}')
    ctx.route('**/__enq',api)
    pg.goto(H+'hire-me/'); pg.wait_for_timeout(4000)
    check('contact line shows email',pg.locator('[data-contact-line] a[href^="mailto:"]').count()>=1)
    R='#enquire'
    pg.click(R+' button[type=submit]'); check('empty form -> validation message','name' in pg.inner_text(R+' .enq-msg').lower())
    FILL(pg,R); pg.fill(R+' [name=description]','short'); pg.click(R+' button[type=submit]'); check('short description rejected','20' in pg.inner_text(R+' .enq-msg') and not hits)
    pg.fill(R+' [name=description]','I need a custom invoicing dashboard for my small business.'); pg.fill(R+' [name=email]','bad'); pg.click(R+' button[type=submit]'); check('bad email rejected',not hits and 'valid email' in pg.inner_text(R+' .enq-msg'))
    pg.fill(R+' [name=email]','test@example.com'); pg.uncheck(R+' [name=consent]'); pg.click(R+' button[type=submit]'); check('consent required',not hits and 'privacy' in pg.inner_text(R+' .enq-msg').lower())
    pg.check(R+' [name=consent]'); pg.evaluate("document.querySelector('#enquire [name=website]').value='http://spam.example'"); pg.click(R+' button[type=submit]'); pg.wait_for_timeout(300); check('honeypot blocks send',not hits)
    pg.evaluate("document.querySelector('#enquire [name=website]').value=''")
    mode['status']=500; pg.click(R+' button[type=submit]'); pg.wait_for_timeout(500)
    check('server error is NOT shown as success',len(hits)==1 and 'could not be sent' in pg.inner_text(R+' .enq-msg') and 'Thank you' not in pg.inner_text(R+' .enq-msg'),pg.inner_text(R+' .enq-msg'))
    check('form kept after failure',pg.input_value(R+' [name=name]')=='Test User')
    mode['status']=200; pg.click(R+' button[type=submit]'); pg.wait_for_timeout(500)
    check('success only after 2xx',len(hits)==2 and 'Thank you' in pg.inner_text(R+' .enq-msg'))
    check('payload fields',hits[1]['name']=='Test User' and hits[1]['email']=='test@example.com' and hits[1]['type'] and 'invoicing' in hits[1]['description'])
    pg.fill(R+' [name=name]','Again'); FILL(pg,R); pg.click(R+' button[type=submit]'); pg.wait_for_timeout(300); check('rate limit second send',len(hits)==2 and 'wait' in pg.inner_text(R+' .enq-msg'))
    # 4 mailto mode
    ctx2=b.new_context(); patched(ctx2,email='biz@example.com'); pg=ctx2.new_page(); pg.goto(H+'hire-me/'); pg.wait_for_timeout(4000)
    check('mailto mode note',pg.locator('#enquire .enq-note').count()==1 and 'Nothing is sent' in pg.inner_text('#enquire .enq-note'))
    # 5 whatsapp
    ctx3=b.new_context(); patched(ctx3,email='biz@example.com',wa='15551234567'); pg=ctx3.new_page(); pg.goto(H); pg.wait_for_timeout(500); check('whatsapp link',pg.locator('a[href="https://wa.me/15551234567"]').count()>=1)
    # 6 mobile overflow + dark
    ctx4=b.new_context(viewport={'width':375,'height':800},color_scheme='dark'); pg=ctx4.new_page()
    for u in ['','hire-me/']:
        pg.goto(H+u); pg.wait_for_timeout(500); check('no h-scroll '+(u or 'home'),pg.evaluate("document.documentElement.scrollWidth<=window.innerWidth+1"))
    # 7 admin page against a mocked API
    ctx5=b.new_context(); patched(ctx5,endpoint='http://127.0.0.1:8765/api/enquiry'); pg=ctx5.new_page(); calls=[]
    def adm(route):
        rq=route.request; calls.append((rq.method,rq.url,rq.headers.get('authorization')))
        if rq.headers.get('authorization')!='Bearer secret-token-secret-token':
            return route.fulfill(status=401,content_type='application/json',body='{"ok":false,"error":"unauthorized"}')
        if rq.method=='PATCH': return route.fulfill(status=200,content_type='application/json',body='{"ok":true}')
        route.fulfill(status=200,content_type='application/json',body=json.dumps({"ok":True,"enquiries":[{"id":7,"created_at":"2026-12-05T10:00:00Z","name":"<b>Ann</b>","email":"ann@example.com","project_type":"Websites","description":"Need a site","budget":"","timeline":"","source_page":"/","status":"New","notes":""}]}))
    ctx5.route('**/api/admin/**',adm)
    pg.goto(H+'admin/'); pg.wait_for_timeout(400)
    check('admin noindex',pg.locator('meta[name=robots][content*=noindex]').count()==1)
    pg.fill('#tok','wrong'); pg.click('#go'); pg.wait_for_timeout(500); check('wrong token rejected',pg.locator('#login').is_visible() and 'unauthorized' in pg.inner_text('#err'))
    pg.fill('#tok','secret-token-secret-token'); pg.click('#go'); pg.wait_for_timeout(500); check('lead list shown, html escaped',pg.locator('.lead').count()==1 and '<b>Ann</b>' in pg.inner_text('.lead h3'))
    pg.select_option('.lead .st','Contacted'); pg.fill('.lead .nt','called'); pg.click('.lead .sv'); pg.wait_for_timeout(400); check('status saved',any(c[0]=='PATCH' for c in calls) and 'Saved' in pg.inner_text('.lead .msg'))
    pg.click('#out'); check('lock hides list',pg.locator('#app').is_hidden())
    check('no js errors',not errs,errs); b.close()
print('FAILS',fails)
