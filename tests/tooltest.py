from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8765/tools/'
fails=[]
def check(name,cond,info=''):
    print(('PASS ' if cond else 'FAIL ')+name+('' if cond else ' -> '+str(info)))
    if not cond: fails.append(name)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']); pg=b.new_page(viewport={'width':1100,'height':900})
    errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
    def go(slug): pg.goto(B+slug+'/'); pg.wait_for_timeout(300)
    txt=lambda sel: pg.inner_text(sel)
    # date
    go('date-calculator'); pg.fill('#d1','2000-02-29'); pg.fill('#d2','2024-02-29'); pg.dispatch_event('#d2','input')
    t=txt('#out'); check('date diff 24y',('24y 0m 0d' in t) and '8,766' in t,t)
    pg.fill('#d1','2024-01-01'); pg.fill('#d2','2024-03-01'); pg.dispatch_event('#d2','input'); t=txt('#out'); check('date diff 2m/60d','0y 2m 0d' in t and '60' in t,t)
    pg.fill('#d1','2024-03-01'); pg.fill('#d2','2024-01-01'); pg.dispatch_event('#d2','input'); check('date swap note','swapped' in txt('#out'))
    pg.click('#mode button[data-m=add]'); pg.fill('#d3','2024-01-31'); pg.select_option('#unit','m'); pg.fill('#amt','1'); pg.dispatch_event('#amt','input')
    t=txt('#out'); check('date +1 month clamps','2024-02-29' in t,t)
    pg.fill('#d3','2024-03-10'); pg.select_option('#op','-1'); pg.select_option('#unit','d'); pg.fill('#amt','10'); pg.dispatch_event('#amt','input'); check('date -10d','2024-02-29' in txt('#out'),txt('#out'))
    # discount
    go('discount-calculator'); pg.fill('#d2','10'); pg.dispatch_event('#d2','input'); t=txt('#out'); check('discount 25+10','135.00' in t and '32.50%' in t,t)
    pg.fill('#d2',''); pg.fill('#tax','10'); pg.dispatch_event('#tax','input'); t=txt('#out'); check('discount tax','165.00' in t,t)
    pg.click('#mode button[data-m=pct]'); t=txt('#out'); check('percent off 80->60','25.00%' in t,t)
    # salary
    go('salary-calculator'); t=txt('#out'); check('salary 25/h',all(x in t for x in ['52,000.00','4,333.33','1,000.00','2,000.00','200.00']),t)
    pg.select_option('#per','year'); pg.fill('#amount','52000'); pg.dispatch_event('#amount','input'); check('salary year->hour','25.00' in txt('#out'),txt('#out'))
    # tax
    go('income-tax-calculator'); check('tax 16000',txt('#tax')=='16,000.00' and txt('#eff')=='16.00%',txt('#out')); check('tax net','84,000.00' in txt('#net'))
    pg.fill('#brk tbody tr:nth-child(2) .up','5000'); pg.dispatch_event('#inc','input'); pg.fill('#brk tbody tr:nth-child(2) .up','5000'); pg.dispatch_event('#brk tbody tr:nth-child(2) .up','input'); check('tax bad order error','lowest to highest' in txt('#err'),txt('#err'))
    # expenses
    go('business-expense-calculator'); check('exp monthly',txt('#mo')=='1,220.00' and txt('#yr')=='14,640.00' and txt('#one')=='1,500.00' and txt('#fy')=='16,140.00',txt('#out'))
    # url
    go('url-encoder-decoder'); pg.fill('#inp','a b&c=d/é'); pg.click('#enc'); check('url encode',pg.input_value('#res')=='a%20b%26c%3Dd%2F%C3%A9',pg.input_value('#res'))
    pg.fill('#inp','%E0%A4%A'); pg.click('#dec'); check('url decode error','not valid' in txt('#err'))
    pg.fill('#inp','a%20b%26c'); pg.click('#dec'); check('url decode',pg.input_value('#res')=='a b&c')
    # hash
    go('hash-generator'); pg.fill('#inp','abc'); pg.wait_for_timeout(200)
    h=[txt('#h%d'%i) for i in range(3)]
    check('md5 abc',h[0]=='900150983cd24fb0d6963f7d28e17f72',h[0]); check('sha1 abc',h[1]=='a9993e364706816aba3e25717850c26c9cd0d89d',h[1]); check('sha256 abc',h[2]=='ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad',h[2])
    pg.fill('#inp',''); pg.wait_for_timeout(200); check('md5 empty',txt('#h0')=='d41d8cd98f00b204e9800998ecf8427e',txt('#h0')); check('sha256 empty',txt('#h2')=='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',txt('#h2'))
    pg.fill('#inp','a'*100); pg.wait_for_timeout(200); check('sha1 100a (multi-block)',txt('#h1')=='7f9000257a4918d7072655ea468540cdcbd42e0c',txt('#h1'))
    # word counter
    go('word-counter'); pg.fill('#txt',"Hello world. This is a test!\n\nSecond paragraph here."); pg.dispatch_event('#txt','input')
    check('wc words',txt('#s-words')=='9' ,txt('#s-words')); check('wc sentences',txt('#s-sent')=='3',txt('#s-sent')); check('wc paras',txt('#s-para')=='2',txt('#s-para'))
    # json compare
    go('json-compare'); check('json counts',txt('#n-add')=='2' and txt('#n-del')=='0' and txt('#n-chg')=='2',txt('#out'))
    pg.fill('#a','{bad'); pg.click('#go'); check('json invalid msg','Original JSON is not valid' in txt('#err'))
    pg.fill('#a','{"x":1}'); pg.fill('#b','{"x":1}'); pg.click('#go'); check('json identical','identical' in txt('#same'))
    # xpath
    go('xpath-tester'); check('xpath 1 match','1 match' in txt('#count'),txt('#out'))
    pg.fill('#xp','count(//li)'); pg.click('#go'); check('xpath count','Number: 3' in txt('#res'),txt('#res'))
    pg.fill('#xp','//li['); pg.click('#go'); check('xpath invalid','Invalid XPath' in txt('#err'),txt('#err'))
    # http builder
    go('http-request-builder'); pg.select_option('#method','POST'); pg.dispatch_event('#method','input')
    c=txt('#o-curl'); check('curl post',"-X POST 'https://api.example.com/users'" in c and "-H 'Accept: application/json'" in c and '-d \'{"name":"Ada"}\'' in c,c)
    check('fetch code','method: "POST"' in txt('#o-fetch') and 'body:' in txt('#o-fetch'))
    pg.fill('#body',"it's"); check('curl quote escape',"'it'\\''s'" in txt('#o-curl'),txt('#o-curl'))
    pg.fill('#url','nope'); check('http bad url','full URL' in txt('#err'))
    check('no page errors',not errs,errs)
    b.close()
print('FAILS:',fails)
