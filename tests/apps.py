from playwright.sync_api import sync_playwright
H='http://127.0.0.1:8765'; F=[]
def chk(n,c,d=''):
    if not c: F.append(n); print('FAIL',n,d)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1280,'height':800}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(H+'/'); pg.wait_for_timeout(500)
    chk('header has Premium Apps tab', pg.locator('.aop-nav a.aop-ap').get_attribute('href')=='/apps/')
    pg.goto(H+'/apps/'); pg.wait_for_selector('.app-card')
    a=pg.locator('.app-btn').first
    chk('buy link is Payhip', a.get_attribute('href')=='https://payhip.com/b/LGeTg' and a.get_attribute('target')=='_blank' and 'noopener' in a.get_attribute('rel'))
    chk('one h1', pg.locator('h1').count()==1)
    chk('no overflow', pg.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    chk('no errors', not errs, errs)
    b.close()
print('FAILS',F)
