from playwright.sync_api import sync_playwright
fails=[]
def check(n,c,i=''):
    print(('PASS ' if c else 'FAIL ')+n+('' if c else ' -> '+str(i)))
    if not c: fails.append(n)
H='http://127.0.0.1:8765/'
SNIP='adsbygoogle.js?client=ca-pub-4992792502210826'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']); errs=[]
    pg=b.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
    for u in ['','markup-calculator.html','tools/uuid-generator/','tools/certificate-maker/','privacy-policy.html','contact.html','teacher-toolkit/','tools/learning-games/','business-calculators.html']:
        r=pg.goto(H+u); pg.wait_for_timeout(300)
        check('google snippet in head: '+(u or 'home'),pg.locator('head script[src*="%s"]'%SNIP).count()==1)
    check('no old consent banner',pg.locator('#aop-consent').count()==0)
    check('ads.txt matches publisher id','pub-4992792502210826' in b.new_page().goto(H+'ads.txt').text())
    pg.goto(H+'ai-tools-advice.html'); pg.wait_for_timeout(400)
    check('no dead affiliate buttons',pg.locator('text=not added yet').count()==0 and pg.locator('text=Affiliate setup').count()==0)
    check('no js errors',not errs,errs)
    b.close()
print('FAILS',fails)
