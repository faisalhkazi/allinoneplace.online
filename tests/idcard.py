"""Student ID Card Maker: import, photo matching, validation, sheets and ZIP of PDFs."""
import zipfile
from playwright.sync_api import sync_playwright
fails = []
def check(n, ok, d=''):
    print(('ok   ' if ok else 'FAIL ') + n, d if not ok else '')
    if not ok: fails.append(n)
PNG = bytes.fromhex('89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6360f8cf00000301010018dd8db00000000049454e44ae426082')
with sync_playwright() as p:
    b = p.chromium.launch(); c = b.new_context(accept_downloads=True, viewport={'width': 1280, 'height': 900}); c.add_init_script("localStorage.setItem('aop-consent','declined')")
    pg = c.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('http://127.0.0.1:8765/tools/student-id-card-maker/'); pg.wait_for_timeout(600); pg.evaluate('localStorage.clear()'); pg.reload(); pg.wait_for_timeout(600)
    check('h1 once', pg.locator('h1').count() == 1)
    check('6 designs', pg.locator('#layouts button').count() == 6)
    pg.fill('#sName', 'Sunrise Public School'); pg.click('#loadDemo'); pg.wait_for_timeout(500)
    check('6 students', pg.locator('#grid tbody tr').count() == 6)
    check('front preview', 'Aarav Sharma' in pg.inner_text('#prevBox'))
    check('qr image present', pg.locator('#prevBox .idc-qr').count() >= 1 and (pg.get_attribute('#prevBox .idc-qr', 'src') or '').startswith('data:image'))
    # photos matched by admission number
    pg.set_input_files('#photosFile', files=[{'name': 'A-1010.png', 'mimeType': 'image/png', 'buffer': PNG}, {'name': 'zzz.png', 'mimeType': 'image/png', 'buffer': PNG}]); pg.wait_for_timeout(900)
    check('photo matched', 'Matched 1 of 2' in pg.inner_text('#impMsg'), pg.inner_text('#impMsg'))
    # duplicate admission no
    pg.fill('#grid tbody tr:nth-child(2) input[data-k="adm"]', 'A-1010'); pg.wait_for_timeout(600)
    check('duplicate admission flagged', 'repeated' in pg.inner_text('#issues') and pg.is_disabled('#dlAll'))
    pg.fill('#grid tbody tr:nth-child(2) input[data-k="adm"]', 'A-1011'); pg.wait_for_timeout(600)
    check('cleared', not pg.is_disabled('#dlAll'))
    # csv import mapping
    csv = 'Student Name,Class,Admission,Mobile,Photo\nLina Fox,7,L-1,9999999999,lina.jpg\n'
    pg.set_input_files('#upFile', files=[{'name': 'x.csv', 'mimeType': 'text/csv', 'buffer': csv.encode()}]); pg.wait_for_timeout(400)
    check('map shown', pg.locator('#mapBox select[data-mi]').count() == 5)
    check('photo column detected', pg.input_value('#mapBox select[data-mi="4"]') == 'p')
    pg.click('#impGo'); pg.wait_for_timeout(500)
    check('imported', pg.locator('#grid tbody tr').count() == 1)
    pg.once('dialog', lambda d: d.accept()); pg.click('#loadDemo'); pg.wait_for_timeout(500)
    # every layout renders and fits
    for lay in ['classic', 'badge', 'strip', 'modern', 'bold', 'simple']:
        pg.click('[data-lay="%s"]' % lay); pg.wait_for_timeout(300)
        ok = pg.evaluate("""()=>{const c=document.querySelector('#prevBox .idc');const r=c.getBoundingClientRect();
          const kids=[...c.querySelectorAll('.idc-main,.idc-rows,.idc-name')];return kids.every(k=>{const q=k.getBoundingClientRect();return q.bottom<=r.bottom+1&&q.right<=r.right+1})}""")
        check('layout fits: ' + lay, ok)
    with pg.expect_download(timeout=90000) as d: pg.click('#dlZip')
    z = zipfile.ZipFile(d.value.path()); names = z.namelist()
    check('zip has 6 pdfs', len(names) == 6, names)
    pdf = z.read(names[0]); check('pdf two pages (front+back)', pdf.count(b'/Type /Page ') == 2, pdf.count(b'/Type /Page '))
    check('no js errors', not errs, errs)
    pg.set_viewport_size({'width': 390, 'height': 800}); pg.reload(); pg.wait_for_timeout(800)
    check('no overflow on mobile', pg.evaluate('document.documentElement.scrollWidth') <= 392, pg.evaluate('document.documentElement.scrollWidth'))
    b.close()
print('FAILS:', fails) if fails else print('done')
