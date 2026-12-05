import re,glob,json
from playwright.sync_api import sync_playwright
urls=set()
t=open('tools-data.js').read()
for m in re.findall(r"u:'([^']+)'",t): urls.add(m)
for f in glob.glob('*.html'): urls.add(f)
urls=sorted(urls)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    for name,vp,cs in [('desktop-light',(1280,900),'light'),('mobile-dark',(390,800),'dark')]:
        ctx=b.new_context(viewport={'width':vp[0],'height':vp[1]},color_scheme=cs); pg=ctx.new_page()
        for u in urls:
            errs=[]
            h1=lambda e: errs.append(str(e)); pg.on('pageerror',h1)
            try:
                pg.goto('http://127.0.0.1:8765/'+u,wait_until='load'); pg.wait_for_timeout(250)
                ov=pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
                modal=pg.evaluate("!!document.querySelector('#tool-modal.open')") if '?tool=' in u else None
                if errs or ov>2 or modal is False: print(name,u,'ERR',errs,'overflow',ov,'modal',modal)
            except Exception as e: print(name,u,'EXC',str(e)[:80])
            pg.remove_listener('pageerror',h1)
        ctx.close()
    b.close()
print('done',len(urls))
