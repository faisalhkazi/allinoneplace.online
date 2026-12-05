import json
from playwright.sync_api import sync_playwright
H='http://127.0.0.1:8765'
fails=[]
def check(n,c,i=''):
    print(('PASS ' if c else 'FAIL ')+n+('' if c else ' -> '+str(i)))
    if not c: fails.append(n)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']); ctx=b.new_context(viewport={'width':1200,'height':900},accept_downloads=True); pg=ctx.new_page()
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(H+'/dashboard/'); pg.wait_for_timeout(300)
    check('empty favorites msg',pg.is_visible('#favEmpty')); check('popular fallback',pg.locator('#sugGrid .prow-wrap').count()==4 and 'Popular' in pg.inner_text('#sugNote'))
    pg.goto(H+'/tools/hash-generator/'); pg.wait_for_timeout(300)
    check('favorite+share buttons present',pg.is_visible('#favPage') and pg.is_visible('#sharePage'))
    pg.click('#favPage'); check('fav button toggles','Favorited' in pg.inner_text('#favPage'))
    pg.goto(H+'/tools/word-counter/'); pg.wait_for_timeout(300)
    pg.goto(H+'/'); pg.wait_for_timeout(400)
    check('homepage recs visible',pg.is_visible('#recs')); recs=pg.locator('#recsGrid .pn').all_inner_texts(); check('recs from same category, not saved ones','Hash Generator' not in recs and 'URL Encoder / Decoder' in recs or 'JSON Formatter' in recs,recs)
    check('for-you shows favorite first',pg.locator('#foryouGrid .pn').first.inner_text()=='Hash Generator')
    pg.goto(H+'/dashboard/'); pg.wait_for_timeout(400)
    check('dashboard favorite',pg.locator('#favGrid .pn').all_inner_texts()==['Hash Generator'],pg.locator('#favGrid .pn').all_inner_texts())
    rec=pg.locator('#recGrid .pn').all_inner_texts(); check('recent order',rec[:2]==['Word Counter','Hash Generator'],rec)
    hist=pg.locator('#hisList a').all_inner_texts(); check('history entries','Hash Generator' in hist and 'Word Counter' in hist,hist)
    # unfavorite on dashboard updates live
    pg.click('#favGrid [data-fav]'); pg.wait_for_timeout(200); check('unfavorite live update',pg.is_visible('#favEmpty'))
    pg.click('#favGrid [data-fav]') if pg.locator('#favGrid [data-fav]').count() else None
    # favorite via recent card
    pg.click('#recGrid [data-fav] >> nth=0'); pg.wait_for_timeout(200); check('favorite from recents',pg.locator('#favGrid .prow-wrap').count()==1)
    # export / clear / import
    with pg.expect_download() as d: pg.click('#export')
    path=d.value.path(); data=json.load(open(path)); check('export content',data['app']=='allinoneplace' and len(data['favs'])==1 and len(data['history'])>=2,data)
    pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(300); check('cleared',pg.is_visible('#favEmpty'))
    pg.set_input_files('#import',path); pg.wait_for_timeout(300); check('import restores',pg.locator('#favGrid .prow-wrap').count()==1 and 'Imported' in pg.inner_text('#dataMsg'),pg.inner_text('#dataMsg'))
    open('/tmp/bad.json','w').write(json.dumps({'app':'other'})); pg.set_input_files('#import','/tmp/bad.json'); pg.wait_for_timeout(200); check('bad import rejected','not an All in One Place export' in pg.inner_text('#dataMsg'))
    open('/tmp/evil.json','w').write(json.dumps({'app':'allinoneplace','version':1,'favs':['<img src=x onerror=alert(1)>','tools-hash-generator'],'recents':[],'history':[{'id':'nope','t':1}],'theme':'javascript:1'})); pg.set_input_files('#import','/tmp/evil.json'); pg.wait_for_timeout(500); print('evil msg:',pg.inner_text('#dataMsg'),'| favs:',pg.locator('#favGrid .pn').all_inner_texts())
    check('import sanitises unknown ids',pg.locator('#favGrid .prow-wrap').count()==1 and pg.evaluate("localStorage.getItem('aop-theme')")!='"javascript:1"')
    # theme
    pg.click('#themeRow button[data-t=dark]'); check('theme dark applied',pg.evaluate("document.documentElement.getAttribute('data-theme')")=='dark')
    pg.click('#themeRow button[data-t=system]'); check('theme system clears',pg.evaluate("document.documentElement.getAttribute('data-theme')")is None)
    # clear history
    check('evil history entry dropped (history empty)',pg.is_visible('#hisEmpty'))
    # shortcuts
    pg.goto(H+'/'); pg.wait_for_timeout(300); pg.keyboard.press('g'); pg.keyboard.press('d'); pg.wait_for_timeout(600); check('g d -> dashboard',pg.url.endswith('/dashboard/'),pg.url)
    pg.keyboard.press('g'); pg.keyboard.press('h'); pg.wait_for_timeout(600); check('g h -> home',pg.url==H+'/',pg.url)
    pg.keyboard.press('t'); pg.wait_for_timeout(200); check('t toggles theme',pg.evaluate("document.documentElement.getAttribute('data-theme')") in ('dark','light'))
    pg.click('a[aria-label^="Your dashboard"]'); pg.wait_for_timeout(500); check('header dashboard link',pg.url.endswith('/dashboard/'))
    check('no page errors',not errs,errs); b.close()
print('FAILS',fails)
